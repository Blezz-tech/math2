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
        textcomp=False,
        lmodern=False,
        # lastpage=False
    )

    doc.packages.append(NoEscape(rf'\usepackage{{settings}}'))

    # Вставляем команду \include{./answers/1} как raw LaTeX
    doc.append(NoEscape(rf'\input{{tasks/{task_id}}}'))
    doc.append(NoEscape(rf'\input{{answers/{task_id}}}'))


    # Генерируем PDF или .tex-файл
    doc.generate_pdf(
        f"task_{task_id}",
        clean_tex=False,
        compiler='latexmk',
        compiler_args=['-lualatex', '-outdir=build']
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
