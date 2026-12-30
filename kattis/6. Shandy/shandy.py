import sys

# https://open.kattis.com/problems/shandy

def main():
    a = int(input())
    b = int(input())

    #whoops gotta consider the base input cases lol
    #print 2x the smaller num
    if (a >= b):
        b = 2*b
        print(b)
    else:
        a = 2*a
        print(a)

if __name__ == "__main__":
    main()