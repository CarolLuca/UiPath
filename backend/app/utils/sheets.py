import re
from typing import Any, Dict, List, Tuple

CELL_RE = re.compile(r"^([A-Z]+)([0-9]+)$")


def column_to_index(col: str) -> int:
    """Convert column letters (A, B, AA) to 1-based index."""
    result = 0
    for char in col:
        result = result * 26 + (ord(char) - ord("A") + 1)
    return result


def index_to_column(index: int) -> str:
    """Convert 1-based column index to column letters."""
    result = ""
    while index > 0:
        index, remainder = divmod(index - 1, 26)
        result = chr(65 + remainder) + result
    return result


def parse_a1_range(a1_range: str) -> Tuple[int, int, int, int]:
    """Parse ranges like A1:C3 into start_row, start_col, end_row, end_col."""
    start, end = a1_range.split(":") if ":" in a1_range else (a1_range, a1_range)
    s_col, s_row = CELL_RE.match(start).groups()
    e_col, e_row = CELL_RE.match(end).groups()
    return int(s_row), column_to_index(s_col), int(e_row), column_to_index(e_col)


def read_range(cells: Dict[str, Dict[str, Any]], a1_range: str) -> List[List[Any]]:
    """Return a 2D list of values for the given range."""
    start_row, start_col, end_row, end_col = parse_a1_range(a1_range)
    rows = []
    for r in range(start_row, end_row + 1):
        row = []
        for c in range(start_col, end_col + 1):
            key = f"{index_to_column(c)}{r}"
            row.append(cells.get(key, {}).get("v"))
        rows.append(row)
    return rows


def write_range(
    cells: Dict[str, Dict[str, Any]],
    a1_range: str,
    values: List[List[Any]],
) -> Dict[str, Dict[str, Any]]:
    """Write values into the provided range and return updated cells mapping."""
    start_row, start_col, end_row, end_col = parse_a1_range(a1_range)
    target_rows = end_row - start_row + 1
    target_cols = end_col - start_col + 1
    if len(values) != target_rows or any(len(row) != target_cols for row in values):
        raise ValueError("Value matrix shape does not match target range")

    for r_offset, row_values in enumerate(values):
        for c_offset, value in enumerate(row_values):
            row_idx = start_row + r_offset
            col_idx = start_col + c_offset
            key = f"{index_to_column(col_idx)}{row_idx}"
            cells[key] = {"v": value, "f": None}
    return cells

