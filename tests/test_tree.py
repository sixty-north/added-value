from pytest import mark, raises

from added_value.tree import format_tree


@mark.parametrize(
    "obj, expected",
    [
        ([], "."),
        ({}, "."),
        ({"empty": []}, ".\n└── empty"),
        (["first", b"last"], ".\n├── first\n└── b'last'"),
        ({"z": 0, "a": False}, ".\n├── z: 0\n└── a: False"),
        (["two\nlines"], ".\n└── two\\nlines"),
        (({"leaf": None},), ".\n└── [0]\n    └── leaf: None"),
        ({"path": [[1, 2]]}, ".\n└── path\n    └── [0]\n        ├── 1\n        └── 2"),
    ],
)
def test_tree(obj, expected):
    assert format_tree(obj) == expected


def test_shared_subtrees():
    files = ["main.py"]
    assert format_tree({"src": files, "copy": files}, root="project") == (
        "project\n├── src\n│   └── main.py\n└── copy\n    └── main.py"
    )


def test_indirect_cycle():
    items = []
    tree = {"items": items}
    items.append(tree)
    with raises(ValueError, match="cycle"):
        format_tree(tree)


def test_deeply_nested_tree():
    tree = "leaf"
    for _ in range(1100):
        tree = [tree]
    assert format_tree(tree).splitlines()[-1] == "    " * 1099 + "└── leaf"
