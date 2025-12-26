import re

game = open("game.js", encoding="utf-8").read()

pattern = r'new TextDecoder\(\)\.decode\(new Uint8Array\(\[([0-9,\s]+)\]\)\)'
text_pat = re.compile(r'(text:\s*")((?:\\.|[^"\\])*)(")', flags=re.MULTILINE)
name_pat = re.compile(r'(name:\s*")((?:\\.|[^"\\])*)(")', flags=re.MULTILINE)


def replace_match(match):
    numbers = match.group(1)
    byte_values = [int(num.strip()) for num in numbers.split(',') if num.strip()]
    ascii_string = ''.join(chr(b) for b in byte_values)
    return f'"{ascii_string}"'

def substitute_cipher(data: str, a: str, b: str) -> str:
    a = a.lower() + a.upper()
    b = b.lower() + b.upper()
    trans_table = str.maketrans(a + b, b + a)
    return data.translate(trans_table)

fixed_game = re.sub(pattern, replace_match, game)

def add_comment_for(pat, js_comment_prefix="/*", js_comment_suffix="*/"):
    def _repl(m: re.Match) -> str:
        raw = m.group(2)

        decoded = substitute_cipher(
            raw,
            "VLCWRYZINFHQEJPBSKUAOGDTXM",
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        )

        # keep any existing trailing comment if present; otherwise add one
        return f'{m.group(1)}{raw}{m.group(3)}  {js_comment_prefix} "{decoded}" {js_comment_suffix}'
    return lambda s: pat.sub(_repl, s)

fixed_game = add_comment_for(name_pat)(fixed_game)
fixed_game = add_comment_for(text_pat)(fixed_game)

with open("fixed_game.js", "w", encoding="utf-8") as f:
    f.write(fixed_game)
