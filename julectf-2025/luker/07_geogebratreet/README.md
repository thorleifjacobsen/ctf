# Geogebratreet

Nå har vi vasket gulvet, og vi har bært ved. Vi har satt opp fuglebånd, så det eneste som mangler er å pynte treet.

Jeg har satt opp noen skisser i GeoGebra om hvor på treet julekulene skal være, basert på flagget. Jeg har lagret posisjonen til julekulene i faktiske_julekuler.txt, men har mistet selve flagget. Heldigvis har jeg backup av testfilen min geogebratreet.ggb som viser hvordan posisjonen til julekulene regnes ut.

Kan du hjelpe meg med å få flagget tilbake?

OBS: Oppgaven er laget i Geogebra 5 Classic. Andre versjoner kan være at ikke er 100% kompatible

[⬇️ geogebratreet.ggb](./geogebratreet.ggb)
[⬇️ faktiske_julekuler.txt](./faktiske_julekuler.txt)

# Writeup

Tried using online versions of Geogebra, but something did not work properly or I'm just not a experienced user in it. I'm not interested in installing Geogebra 5 Classic locally, so I just gave ChatGPT the files to analyze.

After a while it spit out a pythonscript which spitted out the flag when run. Below is the script + chatgpt explanation of how the solution works.

[⬇️ solve.py](./solve.py)

# ChatGPT README

The flag is hidden as one large integer, then encoded into geometric positions using prime moduli and the Chinese Remainder Theorem (CRT).

## 1. Flag → One Integer
Each character of the flag is converted to a byte (UTF-8 / ASCII).  
All bytes are packed into a single integer F using base-256:

F = b₀·256⁰ + b₁·256¹ + b₂·256² + …

So the entire flag becomes one number F.

## 2. Tree as a Number Line
The file `geogebratreet.ggb` contains a polygon (A–O).  
From the vertex list:

• All edge lengths are computed  
• The polygon perimeter is normalized to [0, 1)  
• This defines a function `gåRundtJuletreet(t)` which maps a number t ∈ [0,1) to a point on the tree outline

## 3. Hiding the Flag in Julekuler
For each prime pᵢ:

rᵢ = F mod pᵢ  
tᵢ = rᵢ / pᵢ  
Pointᵢ = gåRundtJuletreet(tᵢ)

Each Christmas ball stores one modular equation:

F ≡ rᵢ (mod pᵢ)

All stored points are given in `faktiske_julekuler.txt`.

## 4. Reversing the Process
For every point in `faktiske_julekuler.txt`:

• Find which tree edge it lies on  
• Recover its parameter t  
• Compute r = t · p

This reconstructs all congruences F ≡ rᵢ (mod pᵢ).

## 5. Rebuilding F with CRT
Since all pᵢ are primes, the Chinese Remainder Theorem guarantees a unique solution for F.  
The solver incrementally reconstructs F using modular inverses.

## 6. Integer → Flag
The recovered integer F is converted back to text by repeated division by 256.  
Each remainder becomes one character.

This prints the final flag:

JUL{...}

## Key Idea
Text → Integer → Modular residues → Geometry  
Geometry → Modular residues → Integer → Text

The puzzle combines number theory, CRT, and coordinate geometry to hide the flag.


# Flag

```
JUL{så_gjør_v1_5å_når_vi_går_rundt_geogebratre3t}
```