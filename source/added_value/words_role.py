from docutils import nodes

from added_value.importer import ObjectReferenceError, resolve_reference
from added_value.number_words import to_words
from added_value.pyobj_role import report_problem


def words_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    """Include an integer from a Python object, rendering it as English words.

    Returns 2 part tuple containing list of nodes to insert into the
    document and a list of system messages.  Both are allowed to be
    empty.

    :param name: The role name used in the document.
    :param rawtext: The entire markup snippet, with role.
    :param text: The text marked with the role.
    :param lineno: The line number where rawtext appears in the input.
    :param inliner: The inliner instance that called us.
    :param options: Directive options for customization.
    :param content: The directive content for customization.
    """
    try:
        obj, _, _, _ = resolve_reference(text)
    except ObjectReferenceError as e:
        return report_problem(inliner, rawtext, str(e), lineno)

    try:
        words = to_words(obj)
    except (TypeError, ValueError) as e:
        return report_problem(inliner, rawtext, f"Format error in {text}: {e}", lineno)

    return [nodes.Text(words)], []
