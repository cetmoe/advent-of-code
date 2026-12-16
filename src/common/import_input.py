import sys
from pathlib import Path

from common.utilities import line_by_line

# __file__ here is import_input.py itself, so use the script that was run (e.g. src/day2.py)
_script = Path(sys.argv[0]).resolve()
lines = ""
test_lines = ""

if (_script.parent.parent / "input" / f"{_script.stem}.txt").exists():
    _input = (
        (_script.parent.parent / "input" / f"{_script.stem}.txt")
        .read_text()
        .strip("\n")
    )

    full_line = _input
    lines = line_by_line(_input, _cast=False)

if (_script.parent.parent / "input" / f"{_script.stem}_test.txt").exists():
    _input_test = (
        (_script.parent.parent / "input" / f"{_script.stem}_test.txt")
        .read_text()
        .strip("\n")
    )
    test_lines = line_by_line(_input_test, _cast=False)
