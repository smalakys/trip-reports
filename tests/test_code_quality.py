"""Code standards that ruff and mypy do not check on their own."""

import ast
from pathlib import Path

SRC = Path(__file__).parent.parent / "src" / "tripreports"


def _undocumented(tree: ast.Module) -> list[str]:
    """Names of module-level and class-level functions and classes without a docstring."""
    missing = []

    def walk(node: ast.AST, prefix: str = "") -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
                if ast.get_docstring(child) is None:
                    missing.append(f"{prefix}{child.name}:{child.lineno}")
                if isinstance(child, ast.ClassDef):
                    walk(child, f"{prefix}{child.name}.")

    walk(tree)
    return missing


def test_every_module_class_and_function_has_a_docstring():
    """Private helpers too: ruff's pydocstyle rules only cover public names."""
    problems = []
    for path in sorted(SRC.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        if ast.get_docstring(tree) is None:
            problems.append(f"{path.name}: module")
        problems += [f"{path.name}: {name}" for name in _undocumented(tree)]
    assert problems == [], "add a docstring to: " + ", ".join(problems)
