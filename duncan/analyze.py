import ast
from pathlib import Path


def find_imports(path):
    path = Path(path)
    findings = []

    try:
        tree = ast.parse(path.read_bytes(), filename=str(path))
    except (SyntaxError, ValueError) as e:
        return [{"rule": "parse-error", "detail": str(e), "file": str(path), "line": None}]

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                findings.append({
                    "rule": "import",
                    "detail": alias.name,
                    "file": str(path),
                    "line": node.lineno,
                })
        elif isinstance(node, ast.ImportFrom):
            prefix = "." * node.level
            module = f"{prefix}{node.module}" if node.module else (prefix or "<unknown>")
            for alias in node.names:
                findings.append({
                    "rule": "import-from",
                    "detail": f"{module}.{alias.name}" if node.module else f"{prefix}{alias.name}",
                    "file": str(path),
                    "line": node.lineno,
                })

    return findings


if __name__ == "__main__":
    print(find_imports("duncan\\download.py"))