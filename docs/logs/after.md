# Локальный вывод после исправлений

Python 3.12.10

## Коды возврата

1. Black — `0`
2. Flake8 — `0`
3. Когнитивная сложность — `0`
4. Pyrefly — `0`
5. Vulture — `0`
6. Bandit — `0`
7. Pytest — `0`
8. Vulture для тестов — `0`
9. Bandit для тестов — `0`

## 1. Black

```text
$ python -m black --check --diff --workers 1 src tests scripts vulture_whitelist.py
All done! ✨ 🍰 ✨
20 files would be left unchanged.
```

Код возврата `0`.

## 2. Flake8

```text
$ python -m flake8 src --extend-ignore=CCR001
(пустой вывод)
```

Код возврата `0`.

## 3. Когнитивная сложность

```text
$ python -m flake8 src --max-cognitive-complexity=7 --select=CCR001
(пустой вывод)
```

Код возврата `0`.

## 4. Pyrefly

```text
$ python -m pyrefly check --config pyrefly.toml
 INFO Checking project configured at `<project>\pyrefly.toml`
 INFO 0 errors
```

Код возврата `0`.

## 5. Vulture

```text
$ python -m vulture src vulture_whitelist.py
(пустой вывод)
```

Код возврата `0`.

## 6. Bandit

```text
$ python -m bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-10 22:57:43.211420+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 536
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

Код возврата `0`.

## 7. Pytest

```text
$ python -m pytest -q --tb=short
........................................................................ [ 94%]
....                                                                     [100%]
76 passed in 8.10s
```

Код возврата `0`.

## 8. Vulture для тестов

```text
$ python -m vulture tests scripts/vulture_test_whitelist.py
(пустой вывод)
```

Код возврата `0`.

## 9. Bandit для тестов

```text
$ python -m bandit -r tests -s B101,B105
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: B101,B105
[main]	INFO	running on Python 3.12.10
Run started:2026-12-10 22:57:53.469206+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 1375
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

Код возврата `0`.
