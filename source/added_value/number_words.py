"""Render integers as English words, for referring to values in prose."""

_ONES = (
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
)

_TENS = (
    "",
    "",
    "twenty",
    "thirty",
    "forty",
    "fifty",
    "sixty",
    "seventy",
    "eighty",
    "ninety",
)

_SCALES = ("", "thousand", "million", "billion", "trillion")

# The largest magnitude which can be rendered, just below one quadrillion.
MAX_MAGNITUDE = 1000 ** len(_SCALES) - 1


def to_words(value):
    """Render an integer as English words.

    For example, 42 is rendered as "forty-two" and 101 as "one hundred and one", following
    British usage. Compound tens and units are hyphenated, and negative numbers are prefixed
    with "minus".

    Args:
        value: The integer. Booleans, floats and other non-integer types are not accepted, even
            when they have an integral value.

    Returns:
        The number in words, in lower case.

    Raises:
        TypeError: If the value is not an integer.
        ValueError: If the magnitude of the value is greater than MAX_MAGNITUDE.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{value!r} is not an integer")
    if abs(value) > MAX_MAGNITUDE:
        raise ValueError(f"{value!r} is too large to render in words")
    if value < 0:
        return f"minus {to_words(-value)}"
    if value == 0:
        return _ONES[0]

    groups = []
    remaining = value
    while remaining:
        remaining, group = divmod(remaining, 1000)
        groups.append(group)

    parts = []
    for index in range(len(groups) - 1, -1, -1):
        group = groups[index]
        if group == 0:
            continue
        words = _group_to_words(group)
        if _SCALES[index]:
            words = f"{words} {_SCALES[index]}"
        # British usage puts "and" before a final units group below one hundred, as in
        # "one thousand and one", but not before a final group of one hundred or more, as in
        # "one thousand one hundred".
        if index == 0 and group < 100 and parts:
            words = f"and {words}"
        parts.append(words)
    return " ".join(parts)


def _group_to_words(group):
    """Render a number from one to 999 in words."""
    hundreds, remainder = divmod(group, 100)
    parts = []
    if hundreds:
        parts.append(f"{_ONES[hundreds]} hundred")
    if remainder:
        if parts:
            parts.append("and")
        parts.append(_remainder_to_words(remainder))
    return " ".join(parts)


def _remainder_to_words(remainder):
    """Render a number from one to 99 in words."""
    if remainder < 20:
        return _ONES[remainder]
    tens, units = divmod(remainder, 10)
    if units == 0:
        return _TENS[tens]
    return f"{_TENS[tens]}-{_ONES[units]}"
