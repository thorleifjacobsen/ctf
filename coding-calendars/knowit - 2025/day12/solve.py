input = open("input.txt", "r").read().strip().split("\n")

type_map = {
    "01001010": "bamse",
    "01010010": "bamse",
    "01000010": "togsett",   
}

for product in input:
    print(product, end=": ")
    code = product
    if code not in type_map:
        code = code[::-1]
    print(type_map[code])