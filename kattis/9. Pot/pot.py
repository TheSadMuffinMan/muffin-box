import sys
import math

# https://open.kattis.com/problems/pot
# Use of `math.pow`
# Undefined end of input
# String slicing, https://python-reference.readthedocs.io/en/latest/docs/brackets/slicing.html
    # sequence [start:stop[:step]]

def main():
    data = sys.stdin.read().split() #`CTRL + D` to stop input, stored in list
    #print(type(data)) #list of strings

    total_sum = 0
    for x in data:
        # `x` is every element as a string
        power = int(x[-1:])
        print(power)



        # if (x < 10): #if single digit
        #     total_sum += x
        #     continue

        #pop last digit, use it in pow function
        #convert to string, pop last char
        # data_str = str(x)
        # pow_char = list(data_str).pop()
        # pow_int = int(pow_char)

        # base = int(data_str[:-1]) #String Slicing; grabbing every char except last
        
        # element_total = math.pow(base, pow_int)
        # total_sum += element_total

    print(total_sum)





if __name__ == "__main__":
    main()

# Notes:
    #test_val = float(math.pow(125.0, 3.0))
