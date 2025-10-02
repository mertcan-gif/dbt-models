import os
from glob import glob
import markdown
from docx import Document

HR_DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'HR-Data-Blueprint')
DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'documents')
OUTPUT_DOCX = os.path.join(DOCS_DIR, 'HR_Data_Presentation.docx')

# Order and section mapping for presentation
section_order = [
    ('01_Project_Overview.md', 'Introduction & Project Overview'),
    ('03_Sources.md', 'Data Sources'),
    ('04_Staging_Tables.md', 'Staging Tables'),
    ('05_Marts.md', 'Mart Tables'),
    ('06_Macros.md', 'Macros & Reusable Logic'),
    ('07_Data_Quality.md', 'Data Quality Checks'),
    ('08_Transformations.md', 'Transformations'),
    ('data_lineage.md', 'Data Lineage'),
    ('dbt_catalog.md', 'Data Journey Catalog'),
]

# Gather all markdown content in order
presentation_sections = []
for fname, section_title in section_order:
    fpath = os.path.join(HR_DOCS_DIR, fname)
    if os.path.exists(fpath):
        with open(fpath, encoding='utf-8') as f:
            md_text = f.read()
        presentation_sections.append((section_title, md_text))

# Create Word document
doc = Document()
doc.add_heading('HR Data Blueprint Presentation', 0)
doc.add_paragraph('This document presents the HR data processing project, its structure, lineage, and quality logic. Each section builds on the previous, providing a comprehensive overview for stakeholders.')
for section_title, md_text in presentation_sections:
    doc.add_heading(section_title, level=1)
    for line in md_text.splitlines():
        if line.startswith('# '):
            continue  # skip markdown top-level headings
        elif line.startswith('## '):
            doc.add_heading(line[3:], level=2)
        elif line.startswith('### '):
            doc.add_heading(line[4:], level=3)
        elif line.strip() == '---':
            doc.add_page_break()
        else:
            doc.add_paragraph(line)
doc.save(OUTPUT_DOCX)
print(f"Presentation saved as {OUTPUT_DOCX}")
