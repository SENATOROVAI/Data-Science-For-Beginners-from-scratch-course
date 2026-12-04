# %% [markdown]
# # Виртуальное окружение (venv и conda)
#
# Ответы на вопросы задания [#7](https://github.com/SENATOROVAI/intro-cs/issues/7).

# %% [markdown]
# ## Создание и активация окружения
#
# **1. Что делает команда `python -m venv venv`?**
#
# Создаёт в текущей папке виртуальное окружение. Первое `venv` — имя модуля, второе — имя папки, его можно выбрать любым.

# %% [markdown]
# **2. Что делает каждая команда в списке ниже?**
#
# ```bash
# pip list
# pip freeze > requirements.txt   # 1
# pip install -r requirements.txt # 2
# ```
#
# - `pip list` — показывает таблицу всех пакетов, установленных в активном окружении, с их версиями.
# - **#1** `pip freeze > requirements.txt` — `pip freeze` выводит установленные пакеты в формате `имя==версия`, а `>` перенаправляет этот вывод в файл `requirements.txt` (файл перезаписывается). Так сохраняется точный список зависимостей проекта.
# - **#2** `pip install -r requirements.txt` — устанавливает все пакеты, перечисленные в файле (`-r` = read from file), с указанными версиями.

# %% [markdown]
# **3. Что делает каждая команда в списке ниже?**
#
# ```bash
# conda env list                          # 1
# conda create -n env_name python=3.5     # 2
# conda env update -n env_name -f file.yml # 3
# source activate env_name                # 4
# source deactivate                       # 5
#
# conda clean -a
# ```
#
# - **#1** `conda env list` — список всех conda-окружений и путей к ним; активное отмечено звёздочкой `*`.
# - **#2** `conda create -n env_name python=3.5` — создаёт новое окружение с именем `env_name` (`-n` = name) и устанавливает в него Python версии 3.5.
# - **#3** `conda env update -n env_name -f file.yml` — обновляет существующее окружение `env_name` по описанию из файла `file.yml`: доустанавливает и обновляет пакеты из файла. С флагом `--prune` ещё и удаляет пакеты, которых в файле нет.
# - **#4** `source activate env_name` — активирует окружение `env_name`. Это старый синтаксис, сейчас пишут `conda activate env_name`.
# - **#5** `source deactivate` — выключает активное окружение. Сейчас пишут `conda deactivate`.
# - `conda clean -a` — очищает всё лишнее (`-a` = all): кэш скачанных пакетов и архивов `.tar.bz2`/`.conda`, неиспользуемые пакеты и кэш индекса. Освобождает место на диске, окружения не затрагивает.

# %% [markdown]
# **4. Активируйте в терминале сначала окружение venv, затем окружение conda с названием `SENATOROV`.**
#
# Команды:
#
# ```bash
# python -m venv venv
# source venv/bin/activate
# deactivate
# conda create -p ./SENATOROV python=3.12 pandas
# conda activate ./SENATOROV
# ```

# %% [markdown]
# ![Снимок экрана 2026-12-04 в 2.41.29 PM.png](<attachment:Снимок экрана 2026-12-04 в 2.41.29 PM.png>)

# %% [markdown]
# ## Пакеты и зависимости
#
# **5. Как установить пакеты внутрь виртуального окружения venv и conda?**
#
# Сначала окружение нужно **активировать**, иначе пакет установится не туда.
#
# - **venv**: `source venv/bin/activate`, затем `pip install pandas`.
# - **conda**: `conda activate ./SENATOROV`, затем `conda install pandas` (или из канала conda-forge: `conda install -c conda-forge pandas`). Внутри conda-окружения можно использовать и `pip install`, если пакета нет в conda, но лучше сначала ставить всё, что есть, через conda.

# %% [markdown]
# **6. Что делают эти команды?**
#
# ```bash
# pip freeze > requirements.txt
# conda env export > environment.yml
# ```
#
# - `pip freeze > requirements.txt` — сохраняет в файл список pip-пакетов окружения с точными версиями (`pandas==2.2.3`).
# - `conda env export > environment.yml` — сохраняет в YAML-файл описание всего conda-окружения: имя (`name`), каналы (`channels`), все зависимости с версиями, включая версию самого Python

# %% [markdown]
# **7. Скриншот, на котором видны папка `venv` в репозитории и файлы зависимостей `requirements.txt` и `environment.yml`.**
#

# %% [markdown]
# ![Снимок экрана 2026-12-04 в 3.05.16 PM.png](<attachment:Снимок экрана 2026-12-04 в 3.05.16 PM.png>)

# %% [markdown]
# **8. Что делают эти команды?**
#
# ```bash
# pip install -r requirements.txt
# conda env create -f environment.yml
# ```
#
# - `pip install -r requirements.txt` — устанавливает в активное окружение все пакеты из `requirements.txt`.
# - `conda env create -f environment.yml` — создаёт **новое** conda-окружение по файлу: имя берётся из поля `name`, затем устанавливаются Python и все перечисленные пакеты. Так проект можно воспроизвести на другом компьютере.

# %% [markdown]
# **9. Что делают эти команды?**
#
# ```bash
# pip list
# pip show <название_пакета>
# conda list
# ```
#
# - `pip list` — список установленных pip-пакетов с версиями.
# - `pip show <название_пакета>` — подробная информация об одном пакете: версия, описание, автор, лицензия, путь установки (`Location`), от чего он зависит (`Requires`) и какие пакеты зависят от него (`Required-by`).
# - `conda list` — список всех пакетов в активном conda-окружении, включая установленные через pip; кроме версии показывает build и канал, из которого пакет установлен.

# %% [markdown]
# ## venv или conda
#
# **10. Где по умолчанию больше пакетов — в venv/pip или в conda? Почему data scientists используют conda?**
#
# По умолчанию больше пакетов в **conda**: новое venv-окружение почти пустое (только `pip`), а базовое окружение Anaconda сразу содержит сотни пакетов для анализа данных — numpy, pandas, scikit-learn, matplotlib, Jupyter и другие.
#
# Почему data scientists выбирают conda:
# - conda ставит не только Python-пакеты, но и системные библиотеки на C, C++ и Fortran (например, MKL, OpenBLAS, CUDA), уже скомпилированные под вашу систему, — ничего не нужно собирать вручную;
# - conda сама подбирает совместимые версии всех пакетов и решает конфликты зависимостей;
# - conda управляет и версией самого Python: в каждом окружении может быть свой Python;
# - окружение легко передать другому человеку через `environment.yml`.

# %% [markdown]
# ## Настройка проекта
#
# **11. Выберите интерпретатор Python из окружения conda в VS Code или Cursor.**
#
# `Cmd+Shift+P` → **Python: Select Interpreter** → интерпретатор из `SENATOROV`.
#

# %% [markdown]
# ![Снимок экрана 2026-12-04 в 3.20.55 PM.png](<attachment:Снимок экрана 2026-12-04 в 3.20.55 PM.png>)

# %% [markdown]
# **12. Добавьте папку `SENATOROV` в файл `.gitignore`.**
#
# В `.gitignore` добавлены строки:
#
# ```
# venv/
# SENATOROV/
# ```
#
# Папки окружений содержат тысячи файлов и зависят от операционной системы, поэтому в репозиторий их не кладут: вместо этого хранят `requirements.txt` и `environment.yml`.

# %% [markdown]
# ## Итоги
#
# **13. Зачем нужно виртуальное окружение?**
#
# - **Изоляция**: у каждого проекта свои пакеты и версии, и обновление библиотеки в одном проекте не ломает другой.
# - **Воспроизводимость**: список зависимостей можно сохранить в файл и точно повторить окружение на другом компьютере или сервере.
# - **Чистота системы**: системный Python и его пакеты остаются нетронутыми.
# - **Разные версии Python**: в conda для каждого проекта можно выбрать свою версию Python.

# %% [markdown]
# **14. Вы научились выгружать зависимости и работать с окружением?**
#
# Да. Я научилась создавать и активировать окружения venv и conda, устанавливать в них пакеты, выгружать зависимости в `requirements.txt` и `environment.yml`.

# %% [markdown]
# **15. Удалите папку `venv`.**
#
# Папка удалена командой:
#
# ```bash
# deactivate
# rm -rf venv
# ```
