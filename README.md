# QA-тестування: лабораторні роботи

Юзков Дмитро Олександрович, група КН-25-2, 2 курс. Варіант № 13 (1).

Об'єкт тестування: Swag Labs (https://www.saucedemo.com) та API Restful Booker (https://restful-booker.herokuapp.com).

## Що є в репозиторії

- `Issues` - баг-репорти (ЛР 5, ЛР 6, ЛР 8)
- `postman/` - колекція Postman і оточення для API Restful Booker (ЛР 6)
- `autotests/` - автотести на Playwright + pytest (ЛР 8)
- `.github/workflows/smoke.yml` - запуск автотестів при кожному push

## Запуск автотестів

```
cd autotests
pip install -r requirements.txt
playwright install chromium firefox
pytest -v --browser chromium --browser firefox --html=report.html --self-contained-html
```

Під іншим користувачем: `SAUCE_USER=problem_user pytest -v` (у PowerShell `$env:SAUCE_USER="problem_user"`).

## Запуск колекції Postman

Імпортувати обидва файли з папки `postman` у Postman і запустити Collection Runner, або через консоль:

```
newman run postman/Restful_Booker_Yuzkov.postman_collection.json -e postman/Restful_Booker.postman_environment.json
```
