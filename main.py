def gen_task(task_id=1):
    from pylatex import Document, NoEscape
    import os

    # Убедитесь, что папка build существует
    os.makedirs('build', exist_ok=True)

    # Создаем документ с нужным классом и опциями
    doc = Document(
        documentclass='article',
        # document_options=['tikz', 'border=10pt'],

        fontenc=None,
        inputenc=None,
        textcomp=False
    )

    # Polyglossia для языков
    doc.packages.append(NoEscape(r'\usepackage{polyglossia}'))
    doc.preamble.append(NoEscape(r'\setmainlanguage{russian}'))
    doc.preamble.append(NoEscape(r'\setotherlanguage{english}'))

    # Fontspec и настройка шрифтов для языков и математики
    doc.packages.append(NoEscape(r'\usepackage{fontspec}'))
    doc.preamble.append(NoEscape(r'\setmainfont{Noto Serif}'))  # основной текст — русский
    doc.preamble.append(NoEscape(r'\newfontfamily\englishfont{Latin Modern Roman}'))  # английский
    doc.preamble.append(NoEscape(r'\setmathfont{Latin Modern Math}'))  # математика

    # Добавляем необходимые пакеты и параметры
    doc.packages.append(NoEscape(r'\usepackage{amsmath}'))
    doc.packages.append(NoEscape(r'\usepackage{unicode-math}'))
    doc.packages.append(NoEscape(r'\usepackage{enumitem}'))
    doc.packages.append(NoEscape(r'\usepackage{paralist}'))
    doc.packages.append(NoEscape(r'\usepackage{pgfplots}'))
    doc.preamble.append(NoEscape(r'\pgfplotsset{compat=1.18}'))

    # Вставляем команду \include{./answers/1} как raw LaTeX
    doc.append(NoEscape(rf'\input{{../tasks/{task_id}}}'))
    doc.append(NoEscape(rf'\input{{../answers/{task_id}}}'))


    # Генерируем PDF или .tex-файл
    doc.generate_pdf(
        f"build/task_{task_id}",
        clean_tex=False,
        compiler='latexmk',
        compiler_args=['-lualatex']
    )


def test():
    x = [
        {
            "name": "ФПД?",
            "tasks": [
                2,3,4,5,6,7,8,9,10,11
            ]
        }
    ]


    import json

    # Сохраняем
    with open('collection.json', 'w') as f:
        json.dump(x, f, ensure_ascii=False)

    # Загружаем
    with open('collection.json', 'r') as f:
        x2: list[dict] = json.load(f)
        print(x2)


import sys
import subprocess

match len(sys.argv):
    case 1:
        print("Нет параметров")
    case 2:
        x = sys.argv[1]
        gen_task(x)
        subprocess.Popen(['xdg-open', f"./build/task_{x}.pdf"])
    case _:
        print("Слишком много параметров")
