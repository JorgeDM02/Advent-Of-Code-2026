from pathlib import Path

input_file = Path(__file__).parent / "03_input.txt"

def main() -> int:
    forest_rows = {}
    forest_cols = {}
    lines = []
    max_ind = 0
    with open(input_file, "r") as file:
        for line_index, line in enumerate(file):
            lines.append(line)
            forest_rows[line_index] = []
            for c, cx in enumerate(line):
                if cx == "#":
                    forest_rows[line_index].append(c)
                    max_ind = max(max_ind, line_index)
                    if c in forest_cols:
                        forest_cols[c].append(line_index)
                    else:
                        forest_cols[c] = [line_index]

    count = 0
    print(forest_rows)
    print(forest_cols)

    for x1 in forest_rows:
        for y1 in forest_rows[x1]:
            # y1=forest_cols[x1]
            # print(x1)
            # print(forest_cols.keys())
            for y2 in forest_cols:
                if y2 > y1:
                    for x2 in forest_cols[y2]:
                        if x2 > x1:
                            dx = x2 - x1
                            dy = y2 - y1
                            x3 = x2 + dy
                            y3 = y2 - dx
                            x4 = x3 - dx
                            y4 = y3 - dy
                            if (
                                x3 in forest_rows
                                and y3 in forest_rows[x3]
                            ):
                                if (
                                    x4 in forest_rows
                                    and y4 in forest_rows[x4]
                                ):
                                    count += 1
                                    print(
                                        f"1:[{x1},{y1}] 2:[{x2},{y2}] 3:[{x3},{y3}] 4:[{x4},{y4}] "
                                    )

    return count


if __name__ == "__main__":
    #add with return value of 03.py to get full response 😴
    print(main())
