data = open("input.txt").read().strip()

for idx, letter in enumerate(data):
    
    # If digit its a lentil, skip it
    if letter.isdigit():
        continue
    
    # Consonants is lentils
    if letter in "bcdfghjklmnpqrstvwxz":
        # Except if the index 2 before and 2 after are digits
        if idx >= 2 and idx + 2 < len(data):
            if not data[idx-2].isdigit() or not data[idx+2].isdigit():
                continue
        else:
            continue
    print(letter, end='')
print()