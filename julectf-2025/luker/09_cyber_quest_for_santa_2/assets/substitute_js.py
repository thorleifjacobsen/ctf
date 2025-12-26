import re
game = open("game.js").read()
pattern = r'new TextDecoder\(\)\.decode\(new Uint8Array\(\[([0-9,\s]+)\]\)\)'
    
def replace_match(match):
    numbers = match.group(1)
    byte_values = [int(num.strip()) for num in numbers.split(',')]
    ascii_string = ''.join(chr(b) for b in byte_values)
    return f'"{ascii_string}"'

fixed_game = re.sub(pattern, replace_match, game)

with open("fixed_game.js", "w") as f:
    f.write(fixed_game)
