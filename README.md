# Домашнее задание 6. Статический анализ и CI

Проект содержит Python-клиент, тесты с моками и системные сценарии с Java-сервером из исходного архива.

## Локальный запуск

Нужны Python 3.12 и Java 17. Команды для PowerShell выполняются из корня проекта.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-analysis.txt
.\.venv\Scripts\python.exe scripts/static_analysis.py
```

В Linux используйте `.venv/bin/python` вместо `.\.venv\Scripts\python.exe`. Системные тесты запускают JAR на свободном локальном порту с временной базой. Можно указать `SERVER_URL`, чтобы использовать уже запущенный тестовый сервер.

## CI и отчёт

Workflow запускается на `push` и `pull_request`. Порядок проверок совпадает с заданием: Black, Flake8, когнитивная сложность, Pyrefly, Vulture, Bandit, pytest. После основной цепочки Vulture и Bandit отдельно проверяют тесты. Файл `static-analysis-report.md` появляется в итогах запуска и в артефакте `static-analysis-report`.

В папке `отчет` лежат обе части для сдачи.

- Разбор замечаний, обоснование изменений и ссылки на логи до и после правок. [Аналитическая часть](отчет/Аналитическая.md)
- Копия автоматически сформированного артефакта из успешного запуска GitHub Actions. [Фактическая часть](отчет/Фактическая.md)

Адрес публичного репозитория указан в [GitHubURL.txt](GitHubURL.txt).
