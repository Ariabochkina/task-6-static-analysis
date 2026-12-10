import os
from pathlib import Path
from shutil import which
import socket

# The test starts the bundled Java server as a child process.
import subprocess  # nosec B404
import time
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


def _wait_for_api(url: str, process: subprocess.Popen) -> None:
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline and process.poll() is None:
        try:
            response = requests.post(
                f"{url}/account/balance",
                json={"login": "readiness-probe", "session": 0},
                timeout=0.5,
            )
            if response.ok:
                return
        except requests.RequestException:
            time.sleep(0.1)
            continue
        time.sleep(0.1)
    raise RuntimeError(f"Java API did not start at {url}")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_for_tests(self, tmp_path_factory):
        if server_url := os.getenv("SERVER_URL"):
            yield server_url
            return

        java = which("java")
        if java is None:
            pytest.fail("Install Java 17 or set SERVER_URL")
        java_path = Path(java).absolute()
        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        run_dir = tmp_path_factory.mktemp("java-server")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        url = f"http://127.0.0.1:{port}"

        with (run_dir / "server.log").open("w+b") as log:
            # Java and the JAR use absolute paths, and the port is generated locally.
            with subprocess.Popen(  # nosec B603
                [str(java_path), "-jar", str(jar), str(port)],
                cwd=run_dir,
                stdin=subprocess.PIPE,
                stdout=log,
                stderr=subprocess.STDOUT,
                text=True,
            ) as process:
                try:
                    _wait_for_api(url, process)
                    yield url
                except RuntimeError as exc:
                    log.seek(0)
                    pytest.fail(
                        f"{exc}\n{log.read().decode(errors='replace')}"
                    )
                finally:
                    if process.poll() is None:
                        try:
                            process.communicate("stop\n", timeout=5)
                        except subprocess.TimeoutExpired:
                            process.kill()
                            process.communicate()

    def test_client_register_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None
        assert client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_balance_round_trip(self, server_for_tests):
        client = Client(server_for_tests, None)
        account = client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None
        try:
            starting_balance = client.get_balance(account)
            assert client.deposit(account, 20.0) == starting_balance + 20.0
            assert client.withdraw(account, 5.0) == starting_balance + 15.0
            assert client.get_balance(account) == starting_balance + 15.0
        finally:
            client.logout(account)
