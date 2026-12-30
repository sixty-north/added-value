from decimal import Decimal
from fractions import Fraction

from pytest import mark, raises

from added_value.number_words import MAX_MAGNITUDE, to_words


@mark.parametrize(
    "value, expected",
    [
        (0, "zero"),
        (1, "one"),
        (13, "thirteen"),
        (19, "nineteen"),
        (20, "twenty"),
        (21, "twenty-one"),
        (42, "forty-two"),
        (99, "ninety-nine"),
        (100, "one hundred"),
        (101, "one hundred and one"),
        (110, "one hundred and ten"),
        (115, "one hundred and fifteen"),
        (121, "one hundred and twenty-one"),
        (999, "nine hundred and ninety-nine"),
        (1_000, "one thousand"),
        (1_001, "one thousand and one"),
        (1_010, "one thousand and ten"),
        (1_100, "one thousand one hundred"),
        (1_101, "one thousand one hundred and one"),
        (10_000, "ten thousand"),
        (100_000, "one hundred thousand"),
        (1_000_000, "one million"),
        (1_000_001, "one million and one"),
        (1_000_100, "one million one hundred"),
        (1_000_101, "one million one hundred and one"),
        (1_001_000, "one million one thousand"),
        (1_001_001, "one million one thousand and one"),
        (
            1_234_567,
            "one million two hundred and thirty-four thousand "
            "five hundred and sixty-seven",
        ),
        (1_000_000_000, "one billion"),
        (1_000_000_000_000, "one trillion"),
        (
            MAX_MAGNITUDE,
            "nine hundred and ninety-nine trillion nine hundred and ninety-nine billion "
            "nine hundred and ninety-nine million nine hundred and ninety-nine thousand "
            "nine hundred and ninety-nine",
        ),
        (-1, "minus one"),
        (-42, "minus forty-two"),
        (-1_001, "minus one thousand and one"),
    ],
)
def test_to_words(value, expected):
    assert to_words(value) == expected


@mark.parametrize(
    "value",
    [True, False, 42.0, 42.5, "42", None, Fraction(4, 5), Decimal("42"), 42j],
)
def test_non_integers_are_rejected(value):
    with raises(TypeError, match="is not an integer"):
        to_words(value)


@mark.parametrize("value", [MAX_MAGNITUDE + 1, -MAX_MAGNITUDE - 1])
def test_too_large_magnitudes_are_rejected(value):
    with raises(ValueError, match="too large to render in words"):
        to_words(value)
