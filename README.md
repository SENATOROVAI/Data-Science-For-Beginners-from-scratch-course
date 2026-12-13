# Data Science For Beginners 🚀

[![CI](https://github.com/aisulu-kanatova/Data-Science-For-Beginners-from-scratch-course/actions/workflows/pre-commit.yaml/badge.svg)](https://github.com/aisulu-kanatova/Data-Science-For-Beginners-from-scratch-course/actions)
[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Курс и практические материалы для изучения Data Science с нуля:
Python, математика, статистика и машинное обучение.

## Задания

| Задание | Issue | Файлы | Статус |
|---------|-------|-------|--------|
| Первый вклад в Open Source | [intro-cs#8](https://github.com/SENATOROVAI/intro-cs/issues/8) | [docs/github](docs/github) | ✅ выполнено |

## Быстрый старт

```bash
git clone https://github.com/aisulu-kanatova/Data-Science-For-Beginners-from-scratch-course.git
cd Data-Science-For-Beginners-from-scratch-course
conda create -n ds python=3.12 -y
conda activate ds
pip install pre-commit
pre-commit install
```

## Структура репозитория

```text
├── .github/
│   └── workflows/
│       ├── claude-routine.yml # пересылка PR на ревью
│       └── pre-commit.yaml    # CI-проверки
├── docs/
│   └── github/
│       ├── quiz.ipynb         # тест по GitHub
│       ├── quiz.py            # парный файл (jupytext)
│       ├── opensource.ipynb   # анализ open source проекта
│       └── opensource.py
├── .pre-commit-config.yaml    # линтеры и проверки
├── AUTHORS.md
├── CODEOWNERS
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

## Стандарты кода

- Стиль кода — PEP 8, проверка через Ruff, flake8, pylint и mypy.
- Ноутбуки синхронизируются с `.py` через jupytext.
- Коммиты — по [Conventional Commits](https://www.conventionalcommits.org/ru/).
- Перед коммитом запускается `pre-commit`.

## Участие в проекте

1. Создайте issue с описанием задачи.
2. Сделайте ветку `task/<номер issue>-<название>`.
3. Закоммитьте изменения, по одному файлу задачи на коммит.
4. Откройте pull request с `Closes #<номер>` в описании.

Правила участия — в [CONTRIBUTING.md](CONTRIBUTING.md).
Авторы и благодарности — в [AUTHORS.md](AUTHORS.md).
Правила поведения — в [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Как сообщить об уязвимости — в [SECURITY.md](SECURITY.md).
История изменений — в [CHANGELOG.md](CHANGELOG.md).

## Лицензия

Проект распространяется по лицензии MIT, см. [LICENSE](LICENSE).

См. также: [CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) · [CHANGELOG.md](CHANGELOG.md) · [AUTHORS.md](AUTHORS.md) · [LICENSE](LICENSE)
