import os
from glob import glob
import markdown
from docx import Document

HR_DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'HR-Data-Blueprint')
DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'documents')

md_files = glob(os.path.join(HR_DOCS_DIR, '*.md'))

for md_path in md_files:
    with open(md_path, encoding='utf-8') as f:
        md_text = f.read()
    # Convert markdown to HTML
    html = markdown.markdown(md_text)
    # Create Word document
    doc = Document()
    doc.add_heading(os.path.basename(md_path), level=1)
    # Add HTML as plain text (for simplicity, not styled)
    for line in md_text.splitlines():
        doc.add_paragraph(line)
    # Save as .docx
    docx_path = os.path.join(DOCS_DIR, os.path.splitext(os.path.basename(md_path))[0] + '.docx')
    doc.save(docx_path)
    print(f"Saved {docx_path}")
