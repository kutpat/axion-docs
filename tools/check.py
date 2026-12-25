"""Finds what is wrong before a reader does.

    python tools/check.py

It runs on every push.
"""

import json
import re
import sys

from build import COPY, ROOT, error_kinds, pages

DOCS = ROOT / "docs"
OUR_OWN = {"axion_test_", "axion_live_", "curl", "curl.exe", "null"}
LINK = re.compile(r"\]\(([^)\s]+)(?: \"[^\"]*\")?\)")


def bare(text):
    """The words of a page, without code, links and the numbers of a list."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`]*`", "", text)
    text = re.sub(r"\]\([^)]*\)|https?://\S+", "", text)
    return re.sub(r"^\d+\. ", "", text, flags=re.M)


def anchors(text):
    """Where a link into this page can lead."""
    found = set(re.findall(r'id="([^"]+)"', text))
    for title in re.findall(r"^##+ (.+)$", text, flags=re.M):
        words = re.sub(r"<.*|[^\w\s-]", "", title.lower())
        found.add("-".join(words.split()))
    return found


def names(spec):
    """Every word a page may put in code because the API really uses it."""
    known = set(spec["paths"]) | set(error_kinds(spec)) | {"AXION_API_KEY", "Authorization"}
    for schema in spec["components"]["schemas"].values():
        for name, field in schema.get("properties", {}).items():
            known.add(name)
            known.update(re.findall(r"`([\w.]+)`", field.get("description", "")))
            for part in (field, field.get("items", {}), *field.get("anyOf", [])):
                known.update(str(word) for word in part.get("enum", []))
                known.add(str(part.get("const")))
    for path in spec["paths"].values():
        for asked in path["get"].get("parameters", []):
            known.add(asked["name"])
            known.update(re.findall(r"`(\w+)`", asked["description"]))
    return known


def answers(spec):
    """The errors each endpoint says it can give."""
    for path in spec["paths"].values():
        for status, answer in path["get"]["responses"].items():
            if status >= "400":
                yield from re.findall(r"`(\w+)`: ", answer["description"])


def fields(value):
    if isinstance(value, dict):
        for name, inner in value.items():
            yield name, inner
            yield from fields(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from fields(inner)


def check_page(name, text, spec):
    if not re.match(r"---\ndescription: .{1,200}\n---\n\n# .+\n", text):
        yield "does not begin with a description and a title"

    for target in LINK.findall(text):
        if target.startswith(("https://", "mailto:")):
            continue
        file, _, anchor = target.partition("#")
        page = (DOCS / name).parent / file if file else DOCS / name
        if not page.is_file():
            yield f"links to {target}, which does not exist"
        elif anchor and anchor not in anchors(page.read_text(encoding="utf-8")):
            yield f"links to {target}, but there is no such heading"

    known = names(spec) | OUR_OWN
    for block in re.findall(r"```json\n(.*?)```", text, flags=re.S):
        for field, value in fields(json.loads(block)):
            if field not in known:
                yield f"has the field {field} in an example, which the API doesn't know"
            if field == "id" and not re.match(r"TEST-|test-", value):
                yield f"has {value} in an example, which isn't test data"

    if name in pages(spec):
        return
    # Limits, days and counts belong in the API's description, or they go stale here.
    for figure in set(re.findall(r"\d[\d.]*", bare(text))):
        if name != "changes.md":
            yield f"has the figure {figure} in its text"
    code = re.sub(r"```(json|markdown)\n.*?```", "", text, flags=re.S)
    for path in re.findall(r"/v1/[\w{}./]*", code):
        if path.rstrip(".") not in spec["paths"]:
            yield f"names {path}, which the API doesn't have"
    named = re.findall(r"`([a-z_]+(?:\.[a-z_]+)?)`|simulate=(\w+)", code)
    for word in (one or other for one, other in named):
        if word not in known:
            yield f"names {word}, which the API doesn't know"


def check(spec):
    for name, text in pages(spec).items():
        if (DOCS / name).read_text(encoding="utf-8") != text:
            yield name, "is not what tools/build.py writes. Run it again"

    errors = (DOCS / "errors.md").read_text(encoding="utf-8")
    for code in sorted({*error_kinds(spec), *answers(spec)}):
        if errors.count(f'<a href="#{code}" id="{code}"></a>') != 1:
            yield "errors.md", f"needs one heading for {code}, because every error links to it"

    contents = (DOCS / "SUMMARY.md").read_text(encoding="utf-8")
    listed = set(LINK.findall(contents))
    written = {page.relative_to(DOCS).as_posix() for page in DOCS.rglob("*.md")} - {"SUMMARY.md"}
    for name in sorted(written ^ listed):
        yield "SUMMARY.md", f"and the pages differ about {name}"
    for name in sorted(written):
        for wrong in check_page(name, (DOCS / name).read_text(encoding="utf-8"), spec):
            yield name, wrong


def main():
    spec = json.loads(COPY.read_text(encoding="utf-8"))
    found = [f"{name} {wrong}." for name, wrong in check(spec)]
    print("\n".join(found) or "All good.")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
