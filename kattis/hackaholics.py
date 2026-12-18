import sys

# Input:
# Line 1: number of competitions, 1 - 100
# Line 2: money going to be spent on comps, 1 - 100,000
# Line 3: avg earned per comp, 1 - 20,000
# SOLUTION: line 1 x line 3 lol

def main():
    n = int(input("1: "))
    c = int(input("2: "))
    p = int(input("3: "))
    print(n * p)
    # return int(n * p)


# Singleton pattern lol
if __name__ == "__main__":
    main()