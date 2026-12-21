# Data Science For Beginners from Scratch

[![CI](https://github.com/SENATOROVAI/Data-Science-For-Beginners-from-scratch-course/actions/workflows/pre-commit.yaml/badge.svg)](https://github.com/SENATOROVAI/Data-Science-For-Beginners-from-scratch-course/actions/workflows/pre-commit.yaml)
[![Python](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Учебный репозиторий курса по Data Science с нуля: Python, математика и машинное обучение.

## Задания

| Задание | Issue | Файлы | Статус |
| ------- | ----- | ----- | ------ |
| Вклад в open source | [intro-cs#8](https://github.com/SENATOROVAI/intro-cs/issues/8) | [quiz](docs/github/quiz.ipynb), [opensource](docs/github/opensource.ipynb) | На ревью |

## Быстрый старт

```bash
git clone https://github.com/SENATOROVAI/Data-Science-For-Beginners-from-scratch-course.git
cd Data-Science-For-Beginners-from-scratch-course
python -m venv .venv
source .venv/bin/activate
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

## Структура репозитория

```text
.
├── docs/       # документация и ответы на задания
├── projects/   # учебные проекты
├── scripts/    # вспомогательные скрипты
└── tests/      # тесты
```

## Стандарты кода

- Проверки запускаются через pre-commit: ruff, flake8, pylint, mypy, codespell.
- Сообщения коммитов пишутся по [Conventional Commits](https://www.conventionalcommits.org/ru/).

## Участие в проекте

- [Как внести вклад](CONTRIBUTING.md)
- [Кодекс поведения](CODE_OF_CONDUCT.md)
- [Политика безопасности](SECURITY.md)
- [История изменений](CHANGELOG.md)
- [Авторы и благодарности](AUTHORS.md)

## Лицензия

Проект распространяется по лицензии [MIT](LICENSE).
