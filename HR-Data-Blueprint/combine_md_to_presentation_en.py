import os
from glob import glob
from docx import Document

HR_DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'HR-Data-Blueprint')
DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'documents')
OUTPUT_DOCX = os.path.join(DOCS_DIR, 'HR_Data_Presentation_English.docx')
TABLE_DICT_DIR = os.path.join(HR_DOCS_DIR, '09_Table_Dictionary')

# Section order and titles
section_order = [
    ('01_Project_Overview.md', 'Introduction & Project Overview'),
    ('02_Data_Lineage.md', 'Data Lineage & Flow'),
    ('03_Sources.md', 'Data Sources'),
    ('04_Staging_Tables.md', 'Staging Tables'),
    ('05_Marts.md', 'Mart Tables'),
    ('06_Macros.md', 'Macros & Reusable Logic'),
    ('07_Data_Quality.md', 'Data Quality Checks'),
    ('08_Transformations.md', 'Transformations'),
    ('dbt_catalog.md', 'Data Journey Catalog'),
]

def clean_line(line):
    # Remove non-English or Turkish text, fix spacing
    return line.replace('\r', '').replace('\n', '\n').strip()

# Gather main sections
presentation_sections = []
for fname, section_title in section_order:
    fpath = os.path.join(HR_DOCS_DIR, fname)
    if os.path.exists(fpath):
        with open(fpath, encoding='utf-8') as f:
            md_text = f.read()
        presentation_sections.append((section_title, md_text))

# Gather all table dictionary files
table_dict_files = glob(os.path.join(TABLE_DICT_DIR, '*.md'))
table_dict_sections = []
for fpath in table_dict_files:
    with open(fpath, encoding='utf-8') as f:
        md_text = f.read()
    # Use filename as section title
    section_title = os.path.splitext(os.path.basename(fpath))[0].replace('_', ' ').upper()
    table_dict_sections.append((section_title, md_text))

# Create Word document
doc = Document()
doc.add_heading('HR Data Blueprint Presentation', 0)
doc.add_paragraph('This document presents the HR data processing project, its structure, lineage, and quality logic. Each section builds on the previous, providing a comprehensive overview for stakeholders. All content is in English and formatted for clarity.')
for section_title, md_text in presentation_sections:
    doc.add_heading(section_title, level=1)
    for line in md_text.splitlines():
        if line.startswith('# '):
            continue  # skip markdown top-level headings
        elif line.startswith('## '):
            doc.add_heading(clean_line(line[3:]), level=2)
        elif line.startswith('### '):
            doc.add_heading(clean_line(line[4:]), level=3)
        elif line.strip() == '---':
            doc.add_page_break()
        elif line.strip():
            doc.add_paragraph(clean_line(line))
    doc.add_paragraph('')

# Add Table Dictionary Section
doc.add_page_break()
doc.add_heading('Table Dictionary', level=1)
for section_title, md_text in table_dict_sections:
    doc.add_heading(section_title, level=2)
    for line in md_text.splitlines():
        if line.startswith('# '):
            continue
        elif line.startswith('## '):
            doc.add_heading(clean_line(line[3:]), level=3)
        elif line.startswith('### '):
            doc.add_heading(clean_line(line[4:]), level=4)
        elif line.strip() == '---':
            doc.add_page_break()
        elif line.strip():
            doc.add_paragraph(clean_line(line))
    doc.add_paragraph('')

doc.save(OUTPUT_DOCX)
print(f"English presentation saved as {OUTPUT_DOCX}")
