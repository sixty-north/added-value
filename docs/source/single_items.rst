======================
Embedding Single Items
======================

For the examples below, assume the existence of a Python module called ``elements`` with the
following contents:

.. literalinclude:: ../code/elements.py
   :lines: 1-4

Role: str – embed the string conversion of an object
----------------------------------------------------

Single values from Python code may be included in this documentation using the ``:str:`` role, like
this:

::

  The atomic weight of carbon-12 is :str:`elements.CARBON_WEIGHT`.

which gives:

  The atomic weight of carbon-12 is :str:`elements.CARBON_WEIGHT`.


The value here is a float, but any Python object which can be converted to a string using the built
string constructor ``str(obj)`` is suitable, which will ultimately invoke the ``__str__()`` special
method of the object being formatted.


Role: repr – embed the string representation of an object
---------------------------------------------------------

By using the ``:repr:`` role instead, the alternative Python string representation (usually intended
for consumption by developers) can be inserted:

::

  By passing the string key, such as :repr:`elements.SILICON_SYMBOL`, to the function the
  corresponding element name can be retrieved.

which gives:

  By passing the string key, such as :repr:`elements.SILICON_SYMBOL`, to the function the
  corresponding element name can be retrieved.

Note that the quotes now included in the string, as they are part of the representation of the
object returned by the built-in ``repr(obj)`` function, which will ultimately invoke the
``__repr__()`` special method of the object being embedded.


Role: format – embed a formatted string representation of an object
-------------------------------------------------------------------

By using the ``:format:`` role, you can gain control over the formatting of Python objects.

::

  The value of the mathematic constant *e* is :format:`math.e, .3f` to three decimal places.

which gives:

  The value of the mathematic constant *e* is :format:`math.e, .3f` to three decimal places.

The role accepts two items separated by a comma. The first is a reference to the object to be
embedded. The second is a format specifier. The object being embedded here is a float, but any
Python object which can be passed to the built-in ``format()`` function can be used. The allowable
values for the format specifier depend on the type of the object being formatted.


Role: sci – embed a number in scientific notation
-------------------------------------------------

The ``:sci:`` role displays a number as a power of ten. Given this code in ``physics.py``,

.. literalinclude:: ../code/physics.py

the role is used like this:

::

  The Avogadro constant is :sci:`physics.AVOGADRO_CONSTANT, 3` per mole, and the classical electron
  radius is :sci:`physics.ELECTRON_RADIUS, 2` metres.

which gives:

  The Avogadro constant is :sci:`physics.AVOGADRO_CONSTANT, 3` per mole, and the classical electron
  radius is :sci:`physics.ELECTRON_RADIUS, 2` metres.

The first item is a reference to the number. The second is the number of decimal places, which can be
omitted to include all of the digits. The power of ten is omitted if it would be ten to the power of
zero.


Role: eng – embed a number in engineering notation
--------------------------------------------------

The ``:eng:`` role is used in the same way as ``:sci:``, but the power of ten is always a multiple of
three:

::

  The resistance is :eng:`physics.RESISTANCE` ohms, rather than :sci:`physics.RESISTANCE` ohms.

which gives:

  The resistance is :eng:`physics.RESISTANCE` ohms, rather than :sci:`physics.RESISTANCE` ohms.


Role: words – embed an integer as English words
-----------------------------------------------

The ``:words:`` role displays an integer as English words, which is useful when referring to a
value in prose:

::

  The resistance is :words:`physics.RESISTANCE` ohms.

which gives:

  The resistance is :words:`physics.RESISTANCE` ohms.

British usage is followed, so 101 is rendered as "one hundred and one", and compound tens and
units are hyphenated, as in "forty-two". Negative numbers are prefixed with "minus". Only
integers are supported, up to just below one quadrillion; other types, including booleans and
floats with integral values, are reported as errors.


Role: literal-repr – embed the string representation of an object as a literal
------------------------------------------------------------------------------

By using the ``:literal-repr:`` role the alternative Python string representation (usually intended
for consumption by developers) can be inserted:

::

  By passing the string key, such as :literal-repr:`elements.SILICON_SYMBOL`, to the function the
  corresponding element name can be retrieved.

which gives:

  By passing the string key, such as :literal-repr:`elements.SILICON_SYMBOL`, to the function the
  corresponding element name can be retrieved.

Note that the quotes now included in the string, as they are part of the representation of the
object returned by the built-in ``repr(obj)`` function, which will ultimately invoke the
``__repr__()`` special method of the object being embedded.


Role: literal-str – embed the string conversion of an object as a literal
-------------------------------------------------------------------------

Single values from Python code may be included in this documentation as literals using the
``:literal-str:`` role, like this:

::

  The atomic weight of carbon-12 is :literal-str:`elements.CARBON_WEIGHT`.

which gives:

  The atomic weight of carbon-12 is :literal-str:`elements.CARBON_WEIGHT`.


The value here is a float, but any Python object which can be converted to a string using the built
string constructor ``str(obj)`` is suitable, which will ultimately invoke the ``__str__()`` special
method of the object being formatted.


Role: literal-format – embed a formatted string representation of an object
---------------------------------------------------------------------------

By using the ``:literal-format:`` role, you can gain control over the formatting of Python objects
included in the document as literals.

::

  The value of the mathematic constant *e* is :literal-format:`math.e, .3f` to three decimal places.

which gives:

  The value of the mathematic constant *e* is :literal-format:`math.e, .3f` to three decimal places.

The role accepts two items separated by a comma. The first is a reference to the object to be
embedded. The second is a format specifier. The object being embedded here is a float, but any
Python object which can be passed to the built-in ``format()`` function can be used. The allowable
values for the format specifier depend on the type of the object being formatted.
