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
                
            else:
                nums[x] = 1
        file.close()
        for k in nums:
            if top1 ==0 or nums[k] < nums[top1]:
                top3 = top2
                top2 = top1
                top1 = k
            elif top2 ==0 or nums[k] < nums[top2]:
                top3 = top2
                top2 = k
            elif top3 ==0 or nums[k] < nums[top3]:
                top3 = k
        print(f"tops: {top1}({nums[top1]}) : {top2}({nums[top2]}) : {top3}({nums[top3]})")
    return int(top1) * int(top2) * int(top3)


if __name__ == "__main__":
    print(main())