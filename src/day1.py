from functools import reduce
from pathlib import Path

from common.utilities import line_by_line

_input = (
    Path(f"{Path(__file__).parent.parent}/input/{Path(__file__).stem}.txt")
    .read_text()
    .strip("\n")
)

lines = line_by_line(_input, _cast=True)


def find_most_common_and_multiply(li):
    unique = set(li)
    counter = dict(zip(unique, [0 for _ in unique]))

    for line in li:
        counter[line] += 1

    return reduce(
        lambda x, y: x * y,
        [
            int(item)
            for item, _ in sorted(counter.items(), key=lambda item: (item[1], item[0]))[
                -3:
            ]
        ],
    )


print(find_most_common_and_multiply(lines))
