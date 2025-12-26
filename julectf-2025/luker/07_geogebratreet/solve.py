#!/usr/bin/env python3
from fractions import Fraction
from math import prod
import zipfile
import re

# ------------------------------------------------------------
# Helpers
# ------------------------------------------------------------

def parse_fraction(expr: str) -> Fraction:
    expr = expr.strip()
    if "/" in expr:
        a, b = expr.split("/")
        return Fraction(int(a), int(b))
    return Fraction(int(expr), 1)

def primes_up_to(n: int):
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            step = p
            sieve[p*p:n+1:step] = [False] * (((n - p*p)//step) + 1)
    return [i for i, v in enumerate(sieve) if v]

# ------------------------------------------------------------
# 1) Read faktiske_julekuler.txt  -> list of Fraction points
# ------------------------------------------------------------

with open("faktiske_julekuler.txt", encoding="utf-8") as f:
    txt = f.read()

inner = txt[txt.index("{")+1: txt.rindex("}")]
pairs = []
for part in inner.split("),"):
    part = part.replace("{", "").replace("}", "").replace("(", "").replace(")", "").strip()
    if not part:
        continue
    xs, ys = part.split(",")
    pairs.append((parse_fraction(xs), parse_fraction(ys)))

julekuler = pairs                 # [(x,y), ...]
n_points  = len(julekuler)

# ------------------------------------------------------------
# 2) Read geogebratreet.ggb  -> tree polygon vertices A..O
# ------------------------------------------------------------

with zipfile.ZipFile("geogebratreet.ggb") as zf:
    geo_xml = zf.read("geogebra.xml").decode("utf-8")

# extract point coords for labels A..O
vertices = {}
pattern = re.compile(
    r'<element type="point" label="([A-Z])">(.*?)</element>',
    re.S
)
for label, block in pattern.findall(geo_xml):
    m = re.search(r'<coords x="([^"]+)" y="([^"]+)"', block)
    if not m:
        continue
    x = Fraction(m.group(1))
    y = Fraction(m.group(2))
    vertices[label] = (x, y)

# hjørner := {A,B,...,O}
order = "ABCDEFGHIJKLMNO"
hjorners = [vertices[ch] for ch in order]

# ------------------------------------------------------------
# 3) Build normalized cumulative length fractions (andelLengde)
# ------------------------------------------------------------

edge_lengths = []
for i in range(len(hjorners)):
    (x1, y1) = hjorners[i]
    (x2, y2) = hjorners[(i + 1) % len(hjorners)]
    dx, dy = x2 - x1, y2 - y1
    # all edges are horizontal/vertical/45deg, so length^2 is integer
    length2 = dx * dx + dy * dy
    edge_lengths.append(Fraction(int(length2 ** 0.5), 1))

perimeter = sum(edge_lengths)
cum = [Fraction(0)]
s = Fraction(0)
for L in edge_lengths:
    s += L
    cum.append(s)

andel = [c / perimeter for c in cum]   # from 0 to 1

# ------------------------------------------------------------
# 4) Invert gåRundtJuletreet: point -> parameter t in [0,1)
# ------------------------------------------------------------

def invert_point(Q):
    xq, yq = Q
    for i in range(len(hjorners)):
        x1, y1 = hjorners[i]
        x2, y2 = hjorners[(i + 1) % len(hjorners)]
        dx, dy = x2 - x1, y2 - y1

        # collinearity check (cross product == 0)
        if (xq - x1) * dy - (yq - y1) * dx != 0:
            continue

        # inside segment bounds?
        if not (min(x1, x2) <= xq <= max(x1, x2) and
                min(y1, y2) <= yq <= max(y1, y2)):
            continue

        # parameter along segment
        if dx != 0:
            s = (xq - x1) / dx
        else:
            s = (yq - y1) / dy

        if s < 0 or s > 1:
            continue

        t = andel[i] + s * (andel[i + 1] - andel[i])
        return t

    raise ValueError(f"Point not on any edge: {Q}")

# ------------------------------------------------------------
# 5) Get residues F mod p for each prime p
#    t = frac(F/p) = (F mod p)/p  =>  r = F mod p = t * p
# ------------------------------------------------------------

primtall = primes_up_to(283)
assert len(primtall) == n_points

residues = []
for (x, y), p in zip(julekuler, primtall):
    t = invert_point((x, y))
    r = t * p
    assert r.denominator == 1
    residues.append(int(r))

# ------------------------------------------------------------
# 6) Chinese Remainder Theorem to reconstruct F
# ------------------------------------------------------------

F = 0
mod = 1
for p, r in zip(primtall, residues):
    inv = pow(mod, -1, p)         # modular inverse (mod and p are coprime)
    delta = (r - F) % p
    k = (delta * inv) % p
    F = F + k * mod
    mod *= p

# ------------------------------------------------------------
# 7) Decode F from base 256 back to text
#    F = Sum( flaggBytes[i] * 256^(i-1) ),
#    flaggBytes = Reverse(TextToUnicode(flagg))
# ------------------------------------------------------------

bytes_least_first = []
temp = F
while temp > 0:
    bytes_least_first.append(temp % 256)
    temp //= 256

# reverse to get original order
bytes_original = list(reversed(bytes_least_first))
flag = "".join(chr(b) for b in bytes_original)

print(flag)