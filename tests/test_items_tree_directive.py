from pathlib import Path

from bs4 import BeautifulSoup
from pytest import mark


def test_items_tree(app):
    app.build()
    html = (Path(app.outdir) / "test_items_tree_directive.html").read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    tree = soup.select_one("#project-files.items-tree.example pre")
    assert tree.get_text().rstrip() == (
        "Project files\n"
        "├── source\n"
        "│   └── package\n"
        "│       ├── __init__.py\n"
        "│       └── example.py\n"
        "├── tests\n"
        "│   └── test_example.py\n"
        "└── metadata\n"
        "    └── version: 1"
    )


def test_callable_and_literal_text(build_page):
    html, warnings = build_page(""".. items-tree:: builtins.list(('<em>value</em>', '**leaf**'))""")
    tree = BeautifulSoup(html, "html.parser").select_one(".items-tree pre")
    assert tree.get_text().rstrip() == ".\n├── <em>value</em>\n└── **leaf**"
    assert not tree.find("em")
    assert warnings == ""


@mark.parametrize(
    "reference, message",
    [
        ("values.the_answer", "mapping or sequence"),
        ("values.the_question", "mapping or sequence"),
        ("values.recursive_list", "cycle"),
        ("values.no_such_attribute", "Could not locate Python object"),
    ],
)
def test_problems_are_reported(build_page, reference, message):
    html, warnings = build_page(f".. items-tree:: {reference}\n\nAfter the tree.")
    assert "ERROR" in warnings
    assert message in warnings
    assert "After the tree." in html
