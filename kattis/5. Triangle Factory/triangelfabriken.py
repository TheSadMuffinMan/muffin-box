import sys

# https://open.kattis.com/problems/triangelfabriken

def main():
    a = int(input())
    b = int(input())
    c = int(input())

    if (a > 90) or (b > 90) or(c > 90):
        print("Trubbig Triangel") #obtuse
    elif (a == 90) or (b == 90) or (c == 90):
        print("Ratvinklig Triangel") #right
    else:
        print("Spetsig Triangel") #acute

if __name__ == "__main__":
    main()


# Works
    # data = sys.stdin.read().split()
    # nums = [int(x) for x in data[:3]]

    # nums = set() # can't be invoked with "{}"
    # for i in range(3):
    #     nums.add(int(input()))
    # print(nums)

