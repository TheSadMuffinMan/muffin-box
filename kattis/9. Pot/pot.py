import sys

# https://open.kattis.com/problems/pot
# Use of `**`; AKA power symbol (no math import needed)
# Undefined end of input
# String slicing, https://python-reference.readthedocs.io/en/latest/docs/brackets/slicing.html
    # sequence [start:stop[:step]]
    #negatives are best thought of as logical "not"s (sideways L)

def main():
    data = sys.stdin.read().split() #`CTRL + D` to stop input, stored in list
    #print(type(data)) #list of strings

    total_sum = 0
    for x in data[1:]:
        # `x` is every element as a string
        power = int(x[-1:]) #can enforce int because guarenteed 1 char
        #print(power)

        #everything except last char
        base_str = x[:-1]
        #print(base)
        
        total_sum += int(base_str) ** power

    print(total_sum)

if __name__ == "__main__":
    main()

# Notes:
    #test_val = float(math.pow(125.0, 3.0))
