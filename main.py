from pylatex import Document, NoEscape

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
task_id = 1
doc.append(NoEscape(rf'\include{{./answers/{task_id}}}'))


# Генерируем PDF или .tex-файл
doc.generate_pdf(
    'main',
    clean_tex=False,
    compiler='lualatex'
    )
