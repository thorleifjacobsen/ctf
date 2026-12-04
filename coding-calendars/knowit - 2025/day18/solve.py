import sys
# Feil 1: 101421531661
# Feil 2: 10142153166110611071
holeCardWidth = 20
holeCardSpacing = 3

input = open('input.txt').read()
def parse_squares(text: str, sep: str = "   ", square_w: int = 20, square_h: int = 10):
    lines = text.splitlines()  
    print(f"Doing parse squares on {len(lines)} lines")
          
    b1, b2, b3 = "", "", ""
    curr_height = 0
    for line in lines:
        if line.strip() == "":
            continue
        b1 += line[0:square_w]
        b3 += line[2*(square_w+len(sep)) : 2*(square_w+len(sep))+square_w]
        b2 += line[square_w+len(sep) : square_w*2+len(sep)]
        curr_height += 1
        if curr_height % square_h == 0:
            print(f"B1: '{b1}'")
            print(f"B2: '{b2}'")
            print(f"B3: '{b3}'")
            print(len(b1))
            b1, b2, b3 = "", "", ""

    print(lines[0].encode().hex())
    
    sys.exit(0)
    assert len(lines) % square_h == 0, "Line count must be a multiple of square height"

    squares = []
    for base in range(0, len(lines), square_h):
        chunk = lines[base:base + square_h]

        split_lines = [ln.split(sep) for ln in chunk]
        ncols = max(len(parts) for parts in split_lines)

        # pad missing columns on short lines
        split_lines = [parts + [""] * (ncols - len(parts)) for parts in split_lines]

        # build blocks per column
        for c in range(ncols):
            block = [split_lines[r][c] for r in range(square_h)]
            # optional: normalize width so each row same length inside the block
            w = max(len(row) for row in block)
            block = [row.ljust(w) for row in block]
            squares.append(block)

    return squares

# usage:
squares = parse_squares(input)
print(len(squares))
print("\n".join(squares[0]))



# block = []
# for row in input:
#     currBlockLen = len(block)
#     block1 = ""
#     block2 = ""
#     block3 = ""
#     for code in row.splitlines():
#         print(f"Code: {code}")
#         block1 += code[0:holeCardWidth]
#         block2 += code[holeCardWidth+holeCardSpacing:2*holeCardWidth+holeCardSpacing]
#         block3 += code[2*holeCardWidth+2*holeCardSpacing:3*holeCardWidth+2*holeCardSpacing]
#         print(f"  B1: {block1}")
#         print(f"  B2: {block2}")
#         print(f"  B3: {block3}")
    
#     block.append(block1)
#     block.append(block2)
#     block.append(block3)

# code = ""
# for idx, card in enumerate(block):
#     if card in block[idx+1:]:
#         code += str(idx+1) + str(block[idx:].index(card)+1)
        
# print("Code:", code)
# # print(idx)