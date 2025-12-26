input = open('input.txt', 'r').read().strip().split()
alphabet = "abcdefghijklmnopqrstuvwxyzæøå"
alphabet += alphabet.upper()
for idx, line in enumerate(input):
    idx = (idx * -1) - 1
    for char in line:
        print(alphabet[(alphabet.index(char) + idx) % len(alphabet)], end='')
print()