import json
import math
from collections import OrderedDict
from pathlib import Path

the_answer = 42

project = {
    "source": {"package": ["__init__.py", "example.py"]},
    "tests": ["test_example.py"],
    "metadata": {"version": 1},
}

recursive_list = []
recursive_list.append(recursive_list)

avogadro_constant = 6.02214076e23

negative_number = -0.00012

the_question = "What is the answer to Life, the Universe, and Everything?"

tricolon = [
    'life',
    'the Universe',
    'everything',
]

flavors = [
    'cherry',
    'chocolate',
    'pear',
]

month_names = [
    'January',
    'February',
    'March',
    'April',
    'May',
    'June',
    'July',
    'August',
    'September',
    'October',
    'November',
    'December',
]

month_lengths = [
    ['January', 31],
    ['February', 28],
    ['March', 31],
    ['April', 30],
    ['May', 31],
    ['June', 30],
    ['July', 31],
    ['August', 31],
    ['September', 30],
    ['October', 31],
    ['November', 31],
    ['December', 31],
]

month_day_ranges = OrderedDict((name, list(range(1, length+1))) for name, length in month_lengths)

ABX = 'ABX'
ADCA = 'ADCA'
ADCB = 'ADCB'
ADDA = 'ADDA'
ADDB = 'ADDB'
ADDD = 'ADDD'
BNE = 'BNE'
BPL = 'BPL'
JMP = 'JMP'
JSR = 'JSR'
LBRA = 'LBRA'
LBNE = 'LBNE'
LDA = 'LDA'
LDB = 'LDB'
SUBB = 'SUBB'
SUBD = 'SUBD'
SWI = 'SWI'
SWI2 = 'SWI2'
SWI3 = 'SWI3'
SYNC = 'SYNC'
TFR = 'TFR'
TSTA = 'TSTA'
TSTB = 'TSTB'
TST = 'TST'

ORG = 'ORG'
FCB = 'FCB'

INH = "Inherent"
IMM = "Immediate"
DIR = "Direct"
IDX = "Indexed"
EXT = "Extended"
REL8 = "Relative8 8-bit"
REL16 = "Relative8 16-bit"



OPCODES =  {
    ABX:   { INH: 0x3A,                                                                     },
    ADCA:  {              IMM: 0x89,   DIR: 0x99,   IDX: 0xA9,   EXT: 0xB9,                 },
    ADCB:  {              IMM: 0xC9,   DIR: 0xD9,   IDX: 0xE9,   EXT: 0xF9,                 },
    ADDA:  {              IMM: 0x8B,   DIR: 0x9B,   IDX: 0xAB,   EXT: 0xBB,                 },
    ADDB:  {              IMM: 0xCB,   DIR: 0xDB,   IDX: 0xEB,   EXT: 0xFB,                 },
    ADDD:  {              IMM: 0xC3,   DIR: 0xD3,   IDX: 0xE3,   EXT: 0xF3,                 },
    BNE:   {                                                                   REL8: 0x26   },
    BPL:   {                                                                   REL8: 0x2A   },
    JMP:   {                           DIR: 0x0E,   IDX: 0x6E,   EXT: 0x7E,                 },
    JSR:   {                           DIR: 0x9D,   IDX: 0xAD,   EXT: 0xBD,                 },
    LBRA:  {                                                                  REL16: 0x16   },
    LBNE:  {                                                                  REL16: 0x1026 },
    LDA:   {              IMM: 0x86,   DIR: 0x96,   IDX: 0xA6,   EXT: 0xB6,                 },
    LDB:   {              IMM: 0xC6,   DIR: 0xD6,   IDX: 0xE6,   EXT: 0xF6,                 },
    SUBB:  {              IMM: 0xC0,   DIR: 0xD0,   IDX: 0xE0,   EXT: 0xF0,                 },
    SUBD:  {              IMM: 0x83,   DIR: 0x93,   IDX: 0xA3,   EXT: 0xB3,                 },
    SWI:   { INH: 0x3F,                                                                     },
    SWI2:  { INH: 0x103F,                                                                   },
    SWI3:  { INH: 0x113F,                                                                   },
    SYNC:  { INH: 0x13,                                                                     },
    TFR:   {              IMM: 0x1F,                                                        },
    TSTA:  { INH: 0x4D,                                                                     },
    TSTB:  { INH: 0x5D,                                                                     },
    TST:   {                           DIR: 0x0D,   IDX: 0x6D,   EXT: 0x7D,                 },
}

class MyClass:

    class_attribute = 89

    def method(self):
        return 978


def greatest_common_divisor(*args):
    """Return the greatest common divisor of the given integers."""
    return math.gcd(*args)


instance = MyClass()

json_month_lengths = json.dumps(month_lengths, indent=4)

document_image_filename = "document_swatch.svg"
relative_image_filepath = Path("document_swatch.svg")
absolute_image_filepath = Path(__file__).parent / "images" / "code swatch.svg"
image_url = "https://example.com/swatch.svg"


def image_filepath(filename):
    return Path(__file__).parent / "images" / filename

planets = {
    "Earth": {"radius": 6371.0, "moons": 1},
    "Mars": {"radius": 3389.5, "moons": 2},
}

# The last level has the same key beneath different headings.
regional_sales = {"tea": {"north": {"total": 1}, "south": {"total": 2}}}
