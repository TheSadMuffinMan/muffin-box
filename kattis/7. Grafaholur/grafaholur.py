import sys

# https://open.kattis.com/problems/grafaholur

def main():
    n = int(input()) #num workers
    h = int(input()) #take `h` hours
    x = int(input()) #to dig `x` cubic meters
    m = int(input()) # Now how long does it take for `m` workers (at same rate)
    y = int(input()) #to dig out `y` cubic meters? Linear assumptions

    # Need how much a worker digs / hour
    # indiv_rate = x / (n *h)
    # group_rate = y / (m * unknown)
    # s1: (x*m*U) = (y*n*h)
    # s2: U = (y*n*h) / (x*m)

    solution = (y*n*h) / (x*m)
    print(solution)
    #holy shit think I got it first try
    #I did LETS GOOOOOOOOOOOOOOOOOOOO

if __name__ == "__main__":
    main()


# Temp:
    # n = float(input())
    # h = float(input())
    # x = float(input())
    # m = float(input())
    # y = float(input())