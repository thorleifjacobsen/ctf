import numpy as np
import sys

def custom_transform(å):
    return ((81 * å) % 1024) >> 2

def binary_sum(k):
    return k + binary_sum(k - 1) if k > 0 else 0

def main():
    # Ensure the script has at least one argument (the flag to check)
    if len(sys.argv) <= 1:
        print("No flag provided.")
        return
    
    i = sys.argv[1]
    # Transform each character by adding 5 to its ASCII value
    transformed_flag = np.array([ord(e) + 5 for e in i])

    # Check sum of transformed flag
    if sum(transformed_flag) >= 145 ** len(transformed_flag):
        print("Invalid flag: sum check failed.")
        return

    # Check length condition (must equal 3 * 5 + 2**2 + 1)
    if len(transformed_flag) != 3 * 5 + 2 ** 2 + int((1j ** 4).real):
        print("Invalid flag: length check failed.")
        return

    # Initialize random generator with the first transformed element
    np.random.seed(transformed_flag[0])

    # Generate random values
    random_values = np.random.randint(0, 183, size=len(transformed_flag))

    # First specific assertion (modular condition)
    if transformed_flag[3:][random_values[:-3] % 4 == 3][0] != 115:
        print("Invalid flag: modular check failed.")
        return

    # Second specific assertion (negative bitwise check)
    if not ((transformed_flag[3:][random_values[:-3] % 4 == 0]) ^ -4 == np.array([-116, -114, -119, -126, -104, -106])).all():
        print("Invalid flag: bitwise check failed.")
        return

    # Third specific assertion (lambda transformation check)
    if not (custom_transform(transformed_flag[3:][random_values[:-3] % 4 == 2]) == np.array([0o317, int(hex(105)[2:]), binary_sum(19) + binary_sum(3) + binary_sum(2) - binary_sum(1), 70 + 2])).all():
        print("Invalid flag: lambda transformation check failed.")
        return

    # Fourth specific assertion (exponentiation check)
    if not (transformed_flag[3:][random_values[:-3] % 4 == 1] ** 3 - 2 == np.array([int(a) for a in "20971503181584631574623195110399999831685157".split("3")])).all():
        print("Invalid flag: exponentiation check failed.")
        return

    # If all checks pass
    print(f"{sys.argv[1]} is the correct flag")

if __name__ == "__main__":
    main()
