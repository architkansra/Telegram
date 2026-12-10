import ast
import os
import sys

BOMB = "\U0001f4a3"


def _has_io(func) -> bool:
    for node in ast.walk(func):
        if isinstance(node, ast.Await):
            return True
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"open"}:
                return True
            if isinstance(node.func, ast.Attribute):
                mod = node.func.value.id if isinstance(node.func.value, ast.Name) else ""
                if mod in {"os", "yaml", "json", "subprocess"} and node.func.attr in {
                    "replace", "remove", "rename", "makedirs", "safe_load", "load", "getmtime", "listdir", "run", "Popen",
                }:
                    return True
    return False


SAFE_CALLEES = {"record_error", "record_event", "record_message", "load", "load_errors", "load_messages", "load_state", "getmtime"}


def _collect(files: list):
    io_funcs = set()
    has_try = set()
    calls = []
    for path in files:
        try:
            tree = ast.parse(open(path, encoding="utf-8").read())
        except SyntaxError as exc:
            print(f"SYNTAX ERROR {path}: {exc}")
            continue
        parents = {}
        for parent in ast.walk(tree):
            for child in ast.iter_child_nodes(parent):
                parents[child] = parent

        def in_try(node) -> bool:
            current = node
            while current in parents:
                current = parents[current]
                if isinstance(current, ast.Try):
                    return True
                if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Module)):
                    return False
            return False

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                key = (path, node.name)
                if _has_io(node):
                    io_funcs.add(key)
                if any(isinstance(n, ast.Try) for n in ast.walk(node)):
                    has_try.add(key)
            elif isinstance(node, ast.Call):
                target = None
                if isinstance(node.func, ast.Name):
                    target = node.func.id
                elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "self":
                    target = node.func.attr
                if target and target not in SAFE_CALLEES:
                    calls.append((path, target, node.lineno, in_try(node)))
    return io_funcs, has_try, calls


def main() -> int:
    files = [f for f in os.listdir(".") if f.endswith(".py") and f != "bomb_scan.py"]
    agents_dir = "agents"
    if os.path.isdir(agents_dir):
        files += [os.path.join(agents_dir, f) for f in os.listdir(agents_dir) if f.endswith(".py")]
    io_funcs, has_try, calls = _collect(sorted(files))
    problems = {}
    for path, name, lineno, in_try in calls:
        if in_try or (path, name) not in io_funcs or (path, name) in has_try:
            continue
        problems.setdefault((path, name), []).append(lineno)
    for (path, name), lines in sorted(problems.items()):
        print(f"{BOMB} {path}:{','.join(map(str, lines))} -> {name}() (I/O callee, no internal try, call site unprotected)")
    print(f"\nSCAN DONE: {len(problems)} risky call-targets")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
