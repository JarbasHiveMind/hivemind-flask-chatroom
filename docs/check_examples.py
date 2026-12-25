#!/usr/bin/env python3
"""Compare the tables and names in the docs with the source, read as text."""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = (ROOT / "hivemind_chatroom" / "__main__.py").read_text(encoding="utf-8")
INIT = (ROOT / "hivemind_chatroom" / "__init__.py").read_text(encoding="utf-8")
HTML = (ROOT / "hivemind_chatroom" / "templates" / "room.html").read_text(encoding="utf-8")
TREE = ast.parse(MAIN)
errors = []


def doc(name):
    return (ROOT / name).read_text(encoding="utf-8")


def table(name, first_header):
    """Rows of the table whose first header cell is `first_header`."""
    rows, inside = [], False
    for line in doc(name).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif inside and not set(cells[0]) <= set(":- "):
            rows.append(cells)
        elif cells[0] == first_header:
            inside = True
    return rows


def compare(label, documented, source):
    print(f"{label}: {len(source)} in the source, {len(documented)} in the docs")
    if documented != source:
        errors.append(f"{label}: docs {documented} != source {source}")


def calls(attribute):
    return [n for n in ast.walk(TREE) if isinstance(n, ast.Call)
            and isinstance(n.func, ast.Attribute) and n.func.attr == attribute]


# command-line options and defaults
options = {}
for call in calls("add_argument"):
    default = next(k.value.value for k in call.keywords if k.arg == "default")
    options[call.args[0].value] = "none" if default is None else str(default)
compare("options", {r[0].strip("`"): r[1].strip("`")
                    for r in table("docs/configuration.md", "Option")}, options)

# routes
routes = set()
for call in calls("route"):
    for method in next(k.value for k in call.keywords if k.arg == "methods").elts:
        routes.add((method.value, call.args[0].value))
compare("routes", {(r[0].strip("`"), r[1].strip("`"))
                   for r in table("docs/http-api.md", "Method")}, routes)

# form fields, page labels and defaults
defaults = dict(re.findall(r"request\.form\['(\w+)'\] or \"([^\"]+)\"", MAIN))
labels = dict(re.findall(r'<label for="(\w+)"><strong>([^<]+)</strong>', HTML))
compare("fields", {r[0].strip("`"): (r[1], r[2].strip("`"))
                   for r in table("docs/usage.md", "Field")},
        {field: (labels[field], value) for field, value in defaults.items()})

# messages that the app subscribes to
compare("subscribed messages",
        {r[0].strip("`") for r in table("docs/usage.md", "Message")},
        {c.args[0].value for c in calls("on_mycroft")})

# MessageHandler signatures
signatures = {}
for node in ast.walk(TREE):
    if isinstance(node, ast.FunctionDef) and node.name in ("connect", "say"):
        args = node.args.args[1:]
        values = [None] * (len(args) - len(node.args.defaults)) + node.args.defaults
        parts = [a.arg if v is None else f"{a.arg}={ast.unparse(v)}"
                 for a, v in zip(args, values)]
        signatures[node.name] = f"{node.name}({', '.join(parts)})".replace("'", '"')
compare("signatures", {r[0].strip("`").split("(")[0]: r[0].strip("`")
                       for r in table("docs/http-api.md", "Call")}, signatures)

# exported names
exported = set(re.findall(r'^    "(\w+)",$', INIT, re.M))
sentence = re.search(r"exports (.*?)\. `app`", doc("docs/http-api.md"), re.S).group(1)
compare("exports", set(re.findall(r"`(\w+)`", sentence)), exported)

# workflow files and test files
compare("workflows",
        {r[0].strip("`") for r in table("docs/development.md", "Workflow file")},
        {p.name for p in (ROOT / ".github" / "workflows").glob("*.yml")})
compare("test files",
        {r[0].strip("`") for r in table("docs/development.md", "File")},
        {p.relative_to(ROOT).as_posix() for p in (ROOT / "tests").rglob("test_*.py")})

# names that the commands and examples in the pages rely on
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
app_name = re.search(r'NodeIdentity\(app_name="([^"]+)"\)', MAIN).group(1)
sent = re.search(r'Message\("([^"]+)"', MAIN).group(1)
platform = re.search(r'^platform = "([^"]+)"', MAIN, re.M).group(1)
site_id = re.search(r'def connect\(.*site_id: str = "(\w+)"', MAIN).group(1)
facts = {
    "README.md": [project["name"], next(iter(project["scripts"])), f"--app {app_name}",
                  f"--allow {sent}", f"localhost:{options['--port']}"],
    "docs/configuration.md": [f"hivemind/{app_name}/_identity.json", sent, f"`{site_id}`"],
    "docs/http-api.md": [sent, platform],
}
for name, values in facts.items():
    text = doc(name)
    for value in values:
        if value not in text:
            errors.append(f"{name}: no {value!r}")
    for app in re.findall(r"--app ([\w-]+)", text):
        if app != app_name:
            errors.append(f"{name}: --app {app}, the source says {app_name}")
print(f"facts: {sum(map(len, facts.values()))} strings looked for")

for error in errors:
    print("DIFF", error)
sys.exit(1 if errors else 0)
