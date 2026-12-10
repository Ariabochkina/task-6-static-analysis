"""Run the assignment checks in order and record their actual exit codes."""

import argparse
import os
from pathlib import Path
import shlex
import subprocess
import sys


def checks(baseline):
    whitelist = [] if baseline else ["vulture_whitelist.py"]
    black_paths = (
        ["src", "tests"]
        if baseline
        else ["src", "tests", "scripts", *whitelist]
    )
    commands = [
        (
            "Black",
            ["black", "--check", "--diff", "--workers", "1", *black_paths],
        ),
        ("Flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
        (
            "Когнитивная сложность",
            [
                "flake8",
                "src",
                "--max-cognitive-complexity=7",
                "--select=CCR001",
            ],
        ),
        ("Pyrefly", ["pyrefly", "check", "--config", "pyrefly.toml"]),
        ("Vulture", ["vulture", "src", *whitelist]),
        ("Bandit", ["bandit", "-r", "src"]),
        ("Pytest", ["pytest", "-q", "--tb=short"]),
    ]
    if baseline:
        commands.extend(
            [
                ("Vulture для тестов", ["vulture", "tests"]),
                ("Bandit для тестов", ["bandit", "-r", "tests"]),
            ]
        )
    else:
        commands.extend(
            [
                (
                    "Vulture для тестов",
                    ["vulture", "tests", "scripts/vulture_test_whitelist.py"],
                ),
                # Pytest assertions and dummy credentials are intentional in tests/.
                (
                    "Bandit для тестов",
                    ["bandit", "-r", "tests", "-s", "B101,B105"],
                ),
            ]
        )
    return commands


def run_check(name, args):
    print(f"\n--- {name} ---", flush=True)
    result = subprocess.run(
        [sys.executable, "-m", *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env={
            **os.environ,
            "PATH": os.pathsep.join(
                (str(Path(sys.executable).parent), os.environ.get("PATH", ""))
            ),
            "PYTHONIOENCODING": "utf-8",
            "NO_COLOR": "1",
        },
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    print(result.stdout, end="", flush=True)
    print(f"Код возврата: {result.returncode}", flush=True)
    return name, args, result.returncode, result.stdout


def write_report(destination, results):
    parts = [
        "# Фактический отчёт о проверках",
        f"Python {sys.version.split()[0]}",
    ]
    if run_url := os.environ.get("GITHUB_SERVER_URL"):
        repository = os.environ["GITHUB_REPOSITORY"]
        run_id = os.environ["GITHUB_RUN_ID"]
        commit = os.environ["GITHUB_SHA"]
        parts.append(
            f"[Запуск GitHub Actions]({run_url}/{repository}/actions/runs/{run_id})"
        )
        parts.append(f"Коммит `{commit}`")
    parts.append(
        "## Коды возврата\n\n"
        + "\n".join(
            f"{i}. {name} — `{code}`"
            for i, (name, _, code, _) in enumerate(results, 1)
        )
    )
    for i, (name, args, code, output) in enumerate(results, 1):
        # A diff or test can print Markdown fences. Pick a delimiter it cannot close.
        fence = "```"
        while fence in output:
            fence += "`"
        command = shlex.join(["python", "-m", *args])
        output = output.rstrip() or "(пустой вывод)"
        parts.append(
            f"## {i}. {name}\n\n{fence}text\n$ {command}\n{output}\n{fence}\n\nКод возврата `{code}`."
        )
    destination.write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--report", type=Path, default=Path("static-analysis-report.md")
    )
    parser.add_argument(
        "--baseline", action="store_true", help="Run before refactoring"
    )
    options = parser.parse_args()
    results = [
        run_check(name, args) for name, args in checks(options.baseline)
    ]
    write_report(options.report, results)
    return int(any(code != 0 for _, _, code, _ in results))


if __name__ == "__main__":
    sys.exit(main())
