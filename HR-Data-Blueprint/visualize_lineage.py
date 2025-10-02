
import os
import re
import yaml
from diagrams import Diagram, Cluster
from diagrams.custom import Custom
from pyvis.network import Network

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')
ICON_PATH = os.path.join(PROJECT_ROOT, 'HR-Data-Blueprint', 'assets', 'table_icon.png')
PNG_OUTPUT_PATH = os.path.join(PROJECT_ROOT, 'HR-Data-Blueprint', 'assets', 'data_journey_overview.png')
HTML_OUTPUT_PATH = os.path.join(PROJECT_ROOT, 'HR-Data-Blueprint', 'assets', 'data_journey_overview.html')
CATALOG_MD_PATH = os.path.join(PROJECT_ROOT, 'HR-Data-Blueprint', 'dbt_catalog.md')
TABLES_JSON_PATH = os.path.join(PROJECT_ROOT, 'HR-Data-Blueprint', 'tables.json')

def find_schema_files(root):
    schema_files = []
    for dirpath, _, filenames in os.walk(root):
        for f in filenames:
            if f == 'schema.yml':
                schema_files.append(os.path.join(dirpath, f))
    return schema_files

def extract_table_info(schema_files):
    tables = {}
    descriptions = {}
    for file in schema_files:
        try:
            with open(file, encoding='utf-8') as f:
                data = yaml.safe_load(f)
                for section in ['models', 'sources']:
                    if section in data:
                        for entry in data[section]:
                            name = entry.get('name')
                            if name:
                                columns = [col.get('name') for col in entry.get('columns', [])]
                                tables[name] = columns
                                descriptions[name] = entry.get('description', '')
        except Exception as e:
            print(f"Skipping {file}: {e}")
    return tables, descriptions

def extract_refs(models_dir, table_names):
    refs = {}
    for dirpath, _, filenames in os.walk(models_dir):
        for f in filenames:
            if f.endswith('.sql'):
                model_name = os.path.splitext(f)[0]
                refs[model_name] = set()
                with open(os.path.join(dirpath, f), encoding='utf-8') as file:
                    for line in file:
                        for match in re.findall(r"ref\(['\"](.*?)['\"]\)", line):
                            if match in table_names:
                                refs[model_name].add(match)
                        for match in re.findall(r"source\(['\"](.*?),['\"](.*?)['\"]\)", line):
                            src = f"source:{match[0]}.{match[1]}"
                            refs[model_name].add(src)
    return refs


# Load curated important tables
with open(TABLES_JSON_PATH, encoding='utf-8') as f:
    important_tables = yaml.safe_load(f)['necessary_tables']

schema_files = find_schema_files(MODELS_DIR)
tables, descriptions = extract_table_info(schema_files)
refs = extract_refs(MODELS_DIR, tables.keys())

# PNG Diagram
with Diagram("Data Journey Overview (No KPI)", show=False, outformat="png", filename=PNG_OUTPUT_PATH):
    table_nodes = {}
    for table in important_tables:
        cols = tables.get(table, [])
        with Cluster(table):
            col_nodes = [Custom(col, ICON_PATH) for col in cols[:8]]  # Limit columns for clarity
            table_nodes[table] = col_nodes[0] if col_nodes else Custom(table, ICON_PATH)
    # Draw dependencies
    for table in important_tables:
        for dep in refs.get(table, []):
            if dep in table_nodes:
                table_nodes[dep] >> table_nodes[table]

# HTML Interactive Diagram
net = Network(height='800px', width='100%', directed=True)
for table in important_tables:
    net.add_node(table, label=table, shape='box')
    for col in tables.get(table, []):
        net.add_node(f"{table}.{col}", label=col, shape='ellipse')
        net.add_edge(table, f"{table}.{col}")
for table in important_tables:
    for dep in refs.get(table, []):
        if dep in important_tables:
            net.add_edge(dep, table)
net.show(HTML_OUTPUT_PATH, notebook=False)

# Markdown Catalog
with open(CATALOG_MD_PATH, 'w', encoding='utf-8') as md:
    md.write(f"# Data Journey Catalog\n\n")
    for table in important_tables:
        md.write(f"## {table}\n")
        md.write(f"**Description:** {descriptions.get(table, '')}\n\n")
        md.write(f"**Columns:**\n")
        for col in tables.get(table, []):
            md.write(f"- {col}\n")
        md.write(f"\n**Upstream Dependencies:**\n")
        for dep in refs.get(table, []):
            if dep in important_tables:
                md.write(f"- {dep}\n")
        md.write(f"\n---\n\n")