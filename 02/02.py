input_file = "02_input.txt"


def part1(scores: dict, path: str) -> int:
    key_len = len(scores)

    cursor = 0

    # path="vvvvvv"
    path_sum = 0
    for x in path:
        score = scores[x]
        print(f"score: {score} | cursor {cursor} | x: {x}")
        if score == cursor:
            print(f"score=cursor from {path_sum} travels {key_len}")
            path_sum += key_len
        elif score > cursor:
            path_sum += abs(score - cursor)
            print(
                f"score>cursor pathsum: {path_sum} travels {abs(score - cursor)} cursor:{cursor} score:{score}"
            )
            cursor = score
        else:
            print(
                f"score>cursor pathsum: {path_sum} travels {key_len - (cursor - score)} cursor:{cursor} score:{score}"
            )
            path_sum += key_len - (cursor - score)
            cursor -= cursor - score
        print(path_sum)

    return path_sum


def part2(key: str, scores: dict, path: str) -> str:
    count = {}
    newpath = []
    # override path for testing
    # path = "groovyyoyo"
    print(scores)
    for x in path:
        if x in scores:
            if x in count:
                count[x] += 1
            else:
                count[x] = 1

    # rotates every char in the key except for first char, so every char after is the one with highest difference in score
    key = (key[1::] + key[0])[::-1]
    for c in key:
        if c in count and c in scores:
            while count[c] > 0:
                count[c] -= 1
                newpath.append(c)

    print(f"count of rearanged step: {part1(scores, newpath)}")
    return "".join(newpath)


if __name__ == "__main__":
    key = "roygbv"
    scores = {x: i for i, x in enumerate(key)}

    with open(input_file, "r") as file:
        path = file.read()
        file.close()

    print(part1(scores, path))
    print(part2(key, scores, path))
