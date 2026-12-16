

def main():
    with open('in-2.txt') as f:
        pattern = 'roygbv'
        line = f.readline()
        steps = 0
        d = dict()
        for c in line:
            if c == '\n':
                continue
            d[c] = d.get(c, 0) + 1

        while len(d.keys()) > 0:
            for i in range(0, -6, -1):
                cur = d.get(pattern[i], 0)
                #print(f"{pattern[i]}: {cur}")
                if cur == 0:
                    continue

                steps += (i + 6)
                if cur > 1:
                    steps += 6 * (cur - 1)
                #print(f"{steps} steps")
                #print(f"{pattern[i]}: REMOVED")
                del d[pattern[i]]
                pattern = pattern[5 + i+1:] + pattern[0:5 + i+1]
                #print(f"{pattern=}")
                break

        print(steps)

if __name__ == '__main__':
    main()
