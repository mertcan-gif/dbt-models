import os
from docx import Document

MD_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'documents', 'HR_Data_Presentation.md')
DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'documents')
OUTPUT_DOCX = os.path.join(DOCS_DIR, 'HR_Data_Presentation_Final.docx')

def clean_line(line):
    return line.replace('\r', '').replace('\n', '\n').strip()

doc = Document()
doc.add_heading('HR Data Blueprint Presentation', 0)

with open(MD_PATH, encoding='utf-8') as f:
    md_text = f.read()

for line in md_text.splitlines():
    if line.startswith('# '):
        doc.add_heading(clean_line(line[2:]), level=1)
    elif line.startswith('## '):
        doc.add_heading(clean_line(line[3:]), level=2)
    elif line.startswith('### '):
        doc.add_heading(clean_line(line[4:]), level=3)
    elif line.startswith('---'):
        doc.add_page_break()
    elif line.strip().startswith('|'):
        # Simple markdown table to Word table
        if 'table_rows' not in locals():
            table_rows = []
        table_rows.append([cell.strip() for cell in line.split('|')[1:-1]])
        if len(table_rows) > 1 and set(table_rows[0]) != set(table_rows[-1]):
            table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
            for i, row in enumerate(table_rows):
                for j, cell in enumerate(row):
                    table.cell(i, j).text = cell
            del table_rows
    elif line.strip():
        doc.add_paragraph(clean_line(line))
    else:
        doc.add_paragraph('')

doc.save(OUTPUT_DOCX)
print(f"Final Word presentation saved as {OUTPUT_DOCX}")
