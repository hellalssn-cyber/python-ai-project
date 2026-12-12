import ast
from pathlib import Path


def test_main_file_exists():
    assert Path("main.py").exists()


def test_main_has_valid_python_syntax():
    source = Path("main.py").read_text(encoding="utf-8")
    ast.parse(source)


def test_main_defines_main_function():
    source = Path("main.py").read_text(encoding="utf-8")
    tree = ast.parse(source)

    functions = [
        node.name
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    ]

    assert "main" in functions
