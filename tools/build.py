"""Writes the pages that come from the API's own description.

    python tools/build.py            from the copy in openapi/
    python tools/build.py <source>   takes a new copy first, from an address or a file

It writes docs/errors.md and docs/how-it-works.md. Never edit those two by hand.
"""

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPY = ROOT / "openapi" / "axion-api.json"

# Titles for the pages of the reference. A group without one here keeps its own name.
TITLES = {
    "Live": "Live",
    "What the analyst wrote": "Messages",
    "The signal as we read it": "Signals",
    "Around it": "Analysts, key and status",
}

# "Test it" waits for the end of an answer, and a stream has none.
NOT_IN_THE_BROWSER = ["/v1/stream"]


def take(source):
    """A new copy of the description, with the few extras GitBook reads."""
    if source.startswith(("http://", "https://")):
        asked = urllib.request.Request(source, headers={"User-Agent": "axion-docs"})
        with urllib.request.urlopen(asked, timeout=30) as answer:
            spec = json.load(answer)
    else:
        spec = json.loads(Path(source).read_text(encoding="utf-8"))
    spec["info"]["version"] = spec["info"]["version"].split("-")[0]
    for tag in spec["tags"]:
        tag["x-page-title"] = TITLES.get(tag["name"], tag["name"])
    for path in NOT_IN_THE_BROWSER:
        spec["paths"][path]["get"]["x-hideTryItPanel"] = True
    return spec


def flat(text):
    """Paragraphs and list items on one line each."""
    lines = []
    for line in text.strip().splitlines():
        line = line.rstrip()
        if line and lines and lines[-1] and not line.startswith("- "):
            lines[-1] += " " + line.strip()
        else:
            lines.append(line)
    return "\n".join(lines)


def link(text):
    """Turns plain addresses into links, except in code. The API's own stays an address."""

    def one(found):
        if found[1].startswith("api."):
            return f"`{found[0]}`"
        return f"[{found[1]}]({found[0]})"

    parts = re.split(r"(`[^`]*`)", text)
    parts[::2] = [re.sub(r"https://([^\s)]*[^\s).,:])", one, part) for part in parts[::2]]
    return "".join(parts)


def errors(spec):
    problem = spec["components"]["schemas"]["Problem"]
    examples = spec["components"]["examples"]
    fields = problem["properties"].items()
    kinds = [(code, examples[code]) for code in problem["properties"]["code"]["enum"]]
    about = next(text for name, text in sections(spec) if name == "Errors")

    page = [
        "# Errors",
        about,
        f"```json\n{example(examples['invalid_parameter']['value'])}\n```",
        listing((f"`{name}`", link(flat(field["description"]))) for name, field in fields),
        "## All errors",
        table(
            ("Code", "Status", "What happened", "`retry`"),
            [
                (
                    f"[`{code}`](#{code})",
                    kind["value"]["status"],
                    kind["summary"],
                    "true" if kind["value"]["retry"] else "false",
                )
                for code, kind in kinds
            ],
        ),
    ]
    for code, kind in kinds:
        error = kind["value"]
        page += [
            f'## {code} <a href="#{code}" id="{code}"></a>',
            f"**{error['title']}** ({error['status']})",
            link(flat(kind["description"])),
            f"**What to do:** {link(kind['x-what-to-do'])}",
        ]
    return join(page)


def example(value):
    return json.dumps(value, indent=2, ensure_ascii=False)


def sections(spec):
    """The description, cut where a paragraph begins with bold words.

    Bold words that end with a full stop are a heading. Without one they are also the
    beginning of the first sentence, so they stay in it.
    """
    found = [["", ""]]
    for paragraph in flat(spec["info"]["description"]).split("\n\n"):
        start = re.match(r"\*\*(.+?)\*\*", paragraph)
        if start:
            name = start[1]
            rest = paragraph[start.end() :]
            if name.endswith("."):
                name, rest = name[:-1], rest.strip()
            else:
                rest = name + rest
            found.append([name, rest])
        else:
            found[-1][1] += "\n\n" + paragraph
    return [(name, link(text.strip())) for name, text in found]


def how_it_works(spec):
    (_, about), *rest = sections(spec)
    server = spec["servers"][0]["url"]
    endpoints = [
        (f"`{method.upper()} {path}`", operation["summary"])
        for path, methods in spec["paths"].items()
        for method, operation in methods.items()
    ]
    page = [
        "# How the API works",
        about,
        "## Endpoints",
        f"They are all at `{server}`. "
        "Every parameter and field is in the [reference](reference/README.md).",
        listing(endpoints),
    ]
    for name, text in rest:
        page += [f"## {name}", text]
        if name == "Errors":
            page += ["[All errors](errors.md)"]
    return join(page)


def listing(rows):
    """For two columns. GitBook puts a search box over a table, which only the errors need."""
    return "\n".join(f"- {name}: {text}" for name, text in rows)


def table(head, rows):
    lines = [head, ["---"] * len(head), *rows]
    return "\n".join("| " + " | ".join(str(cell) for cell in line) + " |" for line in lines)


def join(page):
    return "\n\n".join(page) + "\n"


def described(text, page):
    """GitBook shows this line under the title."""
    return f"---\ndescription: {text}\n---\n\n{page}"


def pages(spec):
    return {
        "errors.md": described("What each one means, and what to do about it.", errors(spec)),
        "how-it-works.md": described(
            "The endpoints, the stream, limits and how to try every case.", how_it_works(spec)
        ),
    }


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    if len(sys.argv) > 1:
        write(COPY, example(take(sys.argv[1])) + "\n")
    spec = json.loads(COPY.read_text(encoding="utf-8"))
    for name, text in pages(spec).items():
        write(ROOT / "docs" / name, text)


if __name__ == "__main__":
    main()
