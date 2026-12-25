"""Exercise 01.02 Resurrection"""

def eliminate(lst, start):
    if start % 2:
        lst = lst[::-1][1::2]
        return lst[::-1]
    return lst[1::2]

def simulate(lst, start, end):
    if start == end:
        return lst
    return simulate(eliminate(lst, start), start + 1, end)

def main():
    n = int(input())
    people = list(map(int, input().split()))
    x = int(input())
    t = int(input())
    print(simulate(people, 0, x))

if __name__ == "__main__":
    main()
