import sys
import math

# https://open.kattis.com/problems/flatbokuskortur

def main():
    x = int(input()) #large pizza diameter
    y = int(input()) #small pizza diameter
    z = int(input()) #num of replacement small pizzas

    large_area = float((0.5 * x)*(0.5 * x) * math.pi)
    small_area = float((0.5 * y)*(0.5 * y) * math.pi)

    replacement_area = z * small_area

    if (replacement_area >= large_area):
        print("Jebb") #acceptable
    else:
        print("Neibb") #not acceptable


if __name__ == "__main__":
    main()