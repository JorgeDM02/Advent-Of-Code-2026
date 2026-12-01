input_file = "./01_input.txt"


def main() -> int:
    nums = {}
    top1 = top2 = top3 = 0
    with open(input_file, "r") as file:
        for x in file:
            if "\n" in x:
                x = x[0:-1]
            if x in nums:
                nums[x] += 1
                if top1 not in nums or nums[x] > nums[top1]:
                    top3 = top2
                    top2 = top1
                    top1 = x
                elif top2 not in nums or nums[x] > nums[top2]:
                    top3 = top2
                    top2 = x
                elif top3 not in nums or nums[x] > nums[top3]:
                    top3 = x
            else:
                nums[x] = 1
        file.close()
        print(f"tops: {top1} : {top2} : {top3}")
    return int(top1) * int(top2) * int(top3)


if __name__ == "__main__":
    print(main())