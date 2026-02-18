import nbformat
from nbconvert import PythonExporter

def convert_notebook_to_script(notebook_path, output_script_path):
    with open(notebook_path) as f:
        nb = nbformat.read(f, as_version=4)
    exporter = PythonExporter()
    script, _ = exporter.from_notebook_node(nb)
    with open(output_script_path, 'w') as f:
        f.write(script)

if __name__ == "__main__":
    convert_notebook_to_script("001_Basics.ipynb", "tests/001_Basics/basics.py")
