import os
import ast


def get_python_files(repo_path, max_files=5):
    python_files = []

    excluded_folders = {
        "tests",
        "test",
        "docs",
        "docs_src",
        "__pycache__",
        ".git",
        "venv",
        "examples",
        "example",
        ".github"
    }

    excluded_files = {
        "setup.py",
        "conftest.py"
    }

    for root, dirs, files in os.walk(repo_path):

        dirs[:] = [d for d in dirs if d not in excluded_folders]

        for file in files:
            if file.endswith(".py") and file not in excluded_files:
                full_path = os.path.join(root, file)
                python_files.append(full_path)

    return python_files[:max_files]

def parse_python_file(file_path):
    """
    Parse Python file using AST.
    """

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            code = file.read()

        tree = ast.parse(code)

        functions = []
        classes = []
        imports = []

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)

            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)

            elif isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)

        return {
            "file": file_path,
            "functions": functions,
            "classes": classes,
            "imports": imports
        }

    except Exception as e:
        return {
            "file": file_path,
            "error": str(e)
        }