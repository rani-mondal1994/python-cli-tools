#!/usr/bin/env python3
"""Simple BMI calculator."""


def calculate_bmi(weight_kg, height_m):
    # simple body mass index formula
    return weight_kg / (height_m ** 2)


def main():
    weight = 55
    height = 1.65
    bmi = calculate_bmi(weight, height)
    print("Weight:", weight, "kg")
    print("Height:", height, "m")
    print("BMI:", round(bmi, 1))


if __name__ == "__main__":
    main()
