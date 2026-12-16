from collections import defaultdict


def main():
    d = defaultdict(int)

    with open('in-2.txt') as f:
        for line in f:
            number = int(line)
            d[number] = d[number] + 1

    top3 = sorted(d.items(), key=lambda x: x[1], reverse=False)[:3]
    print(top3[0][0] * top3[1][0] * top3[2][0])


if __name__ == '__main__':
    main()
