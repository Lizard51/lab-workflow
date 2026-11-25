# Локальная проверка

Из корня репозитория на Python 3.9 или новее выполните:

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
git diff --check
```

Проверка читает заголовок `SKILL.md`, метаданные интерфейса Codex и относительные ссылки в документации. Python и PyYAML для проверки структуры нужны сопровождающему пакета.

## Проверка DOCX

```sh
python skills/lab-workflow/scripts/check_docx.py "report.docx" --expected-images 4
```

Скрипт проверяет ZIP, XML, внутренние связи документа и запрошенное число ссылок на встроенные изображения. Открытие в Word, внешний вид страниц и соответствие методичке проверяют отдельно.
