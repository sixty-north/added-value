from pytest import mark


@mark.parametrize(
    "markup, expected",
    [
        (":words:`values.the_answer`", "forty-two"),
        (":words:`values.greatest_common_divisor(54, 24)`", "six"),
    ],
)
def test_words(build_page, markup, expected):
    html, warnings = build_page(f"Before {markup} after.")
    assert f"Before {expected} after." in html
    assert warnings == ""


@mark.parametrize(
    "text, message",
    [
        ("values.the_question", "is not an integer"),
        ("values.avogadro_constant", "is not an integer"),
        ("values.a_boolean", "is not an integer"),
        ("values.a_huge_number", "too large to render in words"),
        ("values.no_such_attribute", "Could not locate Python object"),
    ],
)
def test_problems_are_reported(build_page, text, message):
    _, warnings = build_page(f":words:`{text}`")
    assert "ERROR" in warnings
    assert message in warnings
