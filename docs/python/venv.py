"""docs: add answer to virtual-environment question."""

# 1. Что делает команда python -m venv venv?
#
# Создаёт виртуальное окружение python

# 2. Что делает каждая команда в списке ниже?
# ![pict1.png](attachment:pict1.png)
#
# pip list - выводит список всех пакетов, установленных в текущем окружении (с версиями)
# pip freeze -> requirements.txt - создаёт файл c подключеными библиотеками в виртуальном окружении
# pip install -r requirements.txt - устанавливает в текущее окружение все пакеты из файла requirements.txt

# 3. Что делает каждая команда в списке ниже?
# ![pict2.png](attachment:pict2.png)
#
# conda env list — показывает все conda-окружения.
# conda create -n env_name python=3.5 — создаёт новое окружение с именем env_name и ставит в него Python 3.5.
# conda env update -n env_name -f file.yml — обновляет окружение env_name пакетами из файла file.yml.
# source activate env_name — активирует окружение: дальше python и pip берутся из него.
# source deactivate — выходит из окружения.
# conda clean -a — очищает кэш conda: скачанные архивы пакетов, неиспользуемые пакеты, индексы (-a — all).

# 4. Активируйте в терминале сначала окружение venv, затем окружение conda с названием SENATOROV. Вставьте скриншот терминала.
#
# ![conda.png](attachment:conda.png)

# # Пакеты и зависимости

# 5. Как установить пакеты внутрь виртуального окружения venv и conda?
#
# С помощью пакетного менеджера pip и conda

# 6. Что делают эти команды?
# pip freeze > requirements.txt
# conda env export > environment.yml
#
# Создаёт файл зависимостей в виртуальном окружении

# 7. Вставьте скриншот, на котором видны папка venv в вашем репозитории и файлы зависимостей requirements.txt и environment.yml. Файлы должны содержать список зависимостей.
#
# ![файл-зависимостей.png](attachment:файл-зависимостей.png)

# 8. Что делают эти команды?
# pip install -r requirements.txt
# conda env create -f environment.yml
#
# pip install -r requirements.txt - Устанавливает в текущее окружение все пакеты из файла requirements.txt
# conda env create -f environment.yml - Создаёт новое conda-окружение по описанию из файла environment.yml

# 9. Что делают эти команды?
# pip list
# pip show <название_пакета>
# conda list
#
# pip list - показывает все пакеты, установленные через pip в текущем окружении
# pip show <название_пакета> - выводит подробную информацию об одном пакете
# conda list - показывает все, установленые, пакеты в активном conda-окружении

# # venv или conda

# 10. Где по умолчанию больше пакетов — в venv/pip или в conda? Почему data scientists используют conda?
#
# В venv/pip больше пакетов. В Conda используются пакеты для data science, потому специалисты в этой области используют conda.

# # Настройка проекта

# 11. 📸 Выберите интерпретатор Python из окружения conda в VS Code или Cursor. Вставьте скриншот, на котором это видно.
#
# ![интерпретатор conda.png](<attachment:интерпретатор conda.png>)

# 12. Добавьте папку SENATOROV в файл .gitignore.
#
# ![gitignore.png](attachment:gitignore.png)

# # Итоги

# 13. Зачем нужно виртуальное окружение?
#
# Каждый проект получает свои версии Python и пакетов, они не мешают друг другу и легко переносятся на другой компьютер.

# 14. Вы научились выгружать зависимости и работать с окружением?
#
# Да.

# 15. Удалите папку venv — она больше не нужна. Для задач data science достаточно conda.
#
# Удалил.
