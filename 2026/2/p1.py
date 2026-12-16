

def main():
    with open('in-1.txt') as f:
        pattern = 'roygbvroygbv'
        line = f.readline()
        steps = 0
        cur_index = 0
        for c in line:
            if c == '\n':
                continue
            index = pattern.find(c, cur_index + 1)
            steps += index - cur_index
            if index > 5:
                index -= 6
            cur_index = index
            # print(f"{c=}, {index=}, {steps=}, {cur_index=}")

        print(steps)

if __name__ == '__main__':
    main()
