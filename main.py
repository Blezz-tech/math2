def gen_task(task_id=1):
    from pylatex import Document, NoEscape
    import os

    # Убедитесь, что папка build существует
    os.makedirs('build', exist_ok=True)

    # Создаем документ с нужным классом и опциями
    doc = Document(
        documentclass='standalone',
        document_options=[
            'tikz',
            'border=10pt',
            ]
        )

    # Добавляем необходимые пакеты и параметры
    doc.packages.append(NoEscape(r'\usepackage{pgfplots}'))
    doc.preamble.append(NoEscape(r'\pgfplotsset{compat=1.18}'))

    # Вставляем команду \include{./answers/1} как raw LaTeX
    doc.append(NoEscape(rf'\input{{../tasks/{task_id}}}'))
    doc.append(NoEscape(rf'\input{{../answers/{task_id}}}'))


    # Генерируем PDF или .tex-файл
    doc.generate_pdf(
        'build/main',
        clean_tex=False,
        compiler='lualatex'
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


gen_task(2)