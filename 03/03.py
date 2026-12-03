from pathlib import Path

input_file = Path(__file__).parent / "03_input.txt"


def main() -> int:
    forest = {}
    lines = []
    max_ind = 0
    with open(input_file, "r") as file:
        for line_index, line in enumerate(file):
            lines.append(line)
            forest[line_index] = []
            for c, cx in enumerate(line):
                if cx == "#":
                    forest[line_index].append(c)
                    max_ind = max(max_ind, line_index)

    count = 0
    for x in forest:
        xchild = forest[x]
        l = len(xchild)
        if l >= 2:
            y0 = 0
            while y0 < l - 1:
                y1 = y0 + 1
                while y1 < l:
                    xa = xchild[y0]
                    xb = xchild[y1]
                    print(f"{x + (xb - xa)} because xa:{xa} xb{xb} x{x} len:{max_ind}")
                    if (
                        x + (xb - xa) <= max_ind
                        and xa in forest[x + (xb - xa)]
                        and xb in forest[x + (xb - xa)]
                    ):
                        count += 1

                        print(
                            f"found in ({x + (xb - xa)}) {forest[x + (xb - xa)]}: {xa} & {xb} "
                        )

                    y1 += 1
                y0 += 1

    return count




if __name__ == "__main__":
    print(main())
