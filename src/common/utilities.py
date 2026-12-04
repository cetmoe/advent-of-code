def line_by_line(str, _cast):
    if _cast:
        return [int(line) for line in str.split("\n")]
    return str.split("\n")
