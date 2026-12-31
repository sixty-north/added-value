from typing import ClassVar

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective

from added_value.common_options import CLASS_OPTION, NAME_OPTION
from added_value.importer import import_object
from added_value.tree import format_tree


class ItemsTreeDirective(SphinxDirective):
    """Render a Python collection as a literal tree diagram."""

    required_arguments = 1
    final_argument_whitespace = True
    option_spec: ClassVar = {
        "root": directives.unchanged_required,
        CLASS_OPTION: directives.class_option,
        NAME_OPTION: directives.unchanged,
    }

    def run(self):
        obj, _ = import_object(self.arguments[0], context=self)
        try:
            text = format_tree(obj, root=self.options.get("root", "."))
        except (TypeError, ValueError) as e:
            raise self.error(f"{self.name}: {e}") from e

        block = nodes.literal_block(text, text, language="none")
        block["classes"] = ["items-tree", *self.options.get(CLASS_OPTION, [])]
        self.set_source_info(block)
        self.add_name(block)
        return [block]
