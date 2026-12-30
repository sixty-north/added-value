=========
Changelog
=========

$(next-version) - Adds the words role for rendering integers as English words, for referring to
values in prose.

0.26.0 - Adds the sci and eng roles for scientific and engineering notation. Implements the
cell-formats option of the items-table directive, which was previously ignored, and allows its widths
option to contain * wildcards. Identical table headers are no longer merged if they are beneath
different headings. Unsuitable items-table options are now reported as errors, rather than ending the
build.

0.25.1 - Fixes the format roles for callables with more than one argument. References to
objects which can't be found or called are now reported as errors with the reason, rather than ending
the build. The literal-block directive no longer requires a language, and its emphasize-lines option
now works. No longer depends on six.

0.25.0 - Adds the image-ref directive for embedding images located by Python objects. Drops
support for Python 3.10 and earlier, and supports Python 3.11 to 3.15. The build system is now uv,
and the test, doc and dev extras are replaced by dependency groups. The documentation has moved to
https://sixty-north.github.io/added-value/. Fixes a problem which prevented the literal arguments of
callables from containing dots. All tables produced by the items-table directive now have the
items-table CSS class, thanks to littleghoul.

0.24.0 - The object specified for the directives can now be a callable with literal arguments.

0.23.0 - Allow referenced attributes to be callables with literal arguments.

0.22.2 - Refines the error reporting for directives with respect to import failures.

0.22.1 - Updates copyright notices.

0.22.0 - Minor fixes to the documentation.

0.21.5 - Build system updates

0.21.4 - Fixes a problem with literal-str which was erroneously quoting strings

0.21.3 - Resolving more packaging difficulties

0.21.2 - Resolving packaging difficulties

0.21.0 - Transition from TravisCI to GitHub actions build and support Python 3.10

0.20.0 - Adds a literal-repr, literal-str literal-format literal-any-items and
literal-all-items roles.

0.20.0 - Use a lightly modified ReadTheDocs theme for the documentation. Add the literal-block
directive.

0.15.0 - Adds support for the items-toc directive. Fixes formatting in README.rst.

0.14.2 – Adds missing implementation which prevented table titles from being displayed.

0.14.1 – Fixes a bug in display of table headers which affected the h-level-titles option.
Also minor fixes to the documentation.

0.14.0 – Adds support for class and name options on directives.

0.13.0 – Adds the items-list directive for rendering arbitrarily nested lists and
dictionaries as bullet lists, enumerated lists and definition lists.  This work is very new and
largely untested with little experience of whether it has the right combination of balance of
features.

0.11.0 - Fixed erroneous imports.

0.10.0 - Updated documentation.

0.9.1 - Improved deployment configuration.

0.9.0 - Improved deployment configuration.

0.8.0 - Adds the items-table directive.

0.6 - Adds the any-items and all-items roles.

0.5 - First useful version with repr role.
