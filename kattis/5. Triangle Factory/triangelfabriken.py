import sys

# https://open.kattis.com/problems/triangelfabriken

def main():
    nums = set() # can't be invoked with "{}"

    for i in range(3):
        nums.add(int(input()))
    
    print(nums)


if __name__ == "__main__":
    main()


# Works
    # nums = []

    # for i in range(3):
    #     number = int(input())
    #     nums.append(number)
    # Collected
    #print(nums)
