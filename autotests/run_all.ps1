# Запуск усіх прогонів для звіту ЛР 8 (Windows PowerShell, з папки autotests)
$env:SAUCE_USER="standard_user"
pytest -v --browser chromium --browser firefox --html=report_standard.html --self-contained-html
$env:SAUCE_USER="problem_user"
pytest -v --browser chromium --browser firefox --screenshot only-on-failure --tracing retain-on-failure --html=report_problem.html --self-contained-html
$env:SAUCE_USER=""
