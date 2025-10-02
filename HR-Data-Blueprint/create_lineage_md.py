import os
import re
import yaml
from glob import glob

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')
MACROS_DIR = os.path.join(PROJECT_ROOT, 'macros')
HR_DOCS_DIR = os.path.join(PROJECT_ROOT, 'HR-Data-Blueprint')
OUTPUT_MD = os.path.join(HR_DOCS_DIR, 'data_lineage.md')

# Helper to find all schema.yml files
def find_schema_files(root):
    return [y for y in glob(os.path.join(root, '**', 'schema.yml'), recursive=True)]

# Helper to extract table info from schema.yml
def extract_table_info(schema_files):
    tables = {}
    for file in schema_files:
        try:
            with open(file, encoding='utf-8') as f:
                data = yaml.safe_load(f)
                for section in ['models', 'sources']:
                    if section in data:
                        for entry in data[section]:
                            name = entry.get('name')
                            columns = [col.get('name') for col in entry.get('columns', [])]
                            desc = entry.get('description', '')
                            tables[name] = {'columns': columns, 'description': desc, 'file': file}
        except Exception as e:
            print(f"Skipping {file}: {e}")
    return tables

# Helper to extract refs from SQL files
def extract_refs(models_dir):
    refs = {}
    for dirpath, _, filenames in os.walk(models_dir):
        for f in filenames:
            if f.endswith('.sql'):
                model_name = os.path.splitext(f)[0]
                refs[model_name] = set()
                with open(os.path.join(dirpath, f), encoding='utf-8') as file:
                    for line in file:
                        for match in re.findall(r"ref\(['\"](.*?)['\"]\)", line):
                            refs[model_name].add(match)
                        for match in re.findall(r"source\(['\"](.*?),['\"](.*?)['\"]\)", line):
                            src = f"source:{match[0]}.{match[1]}"
                            refs[model_name].add(src)
    return refs

schema_files = find_schema_files(MODELS_DIR)
tables = extract_table_info(schema_files)
refs = extract_refs(MODELS_DIR)

with open(OUTPUT_MD, 'w', encoding='utf-8') as md:
    md.write(f"# Data Lineage Overview\n\n")
    for table, info in tables.items():
        md.write(f"## {table}\n")
        md.write(f"**Description:** {info['description']}\n\n")
        md.write(f"**Columns:**\n")
        for col in info['columns']:
            md.write(f"- {col}\n")
        md.write(f"\n**Upstream Dependencies:**\n")
        for dep in refs.get(table, []):
            md.write(f"- {dep}\n")
        md.write(f"\n---\n\n")
print(f"Lineage Markdown created at {OUTPUT_MD}")
