# Cyber Quest for Santa 2

Cyberoppdraget for å redde Cyberlandslagsnissen og julen fortsetter!

Nå begynner sammenhengen å tre tydelig frem. Utfordringene du har møtt i den digitale verdenen henger sammen, bundet av faste regler og mønstre som ikke er tilfeldige. Noen har designet dette systemet med vilje.

Denne gangen har reinsdyrene samlet seg for å holde vakt. De kan ikke gå videre uten å risikere å miste forbindelsen helt.

Derfor er det opp til deg. Bare du kan følge sporene som ligger skjult på øyene i den digitale verdenen – fragmenter av kode og logikk som peker dypere innover i systemet. Et sted der ute venter Cyberlandslagsnissen, og hvert spor du finner bringer deg nærmere sannheten.

Eventyret fortsetter.

[🔗 https://cyber-quest-for-santa-2.julec.tf](https://cyber-quest-for-santa-2.julec.tf)

# Writeup

First of all, we need to understand the code. I found a lot of `new TextDecoder().decode(new Uint8Array([67, 102, 112, 109, 101])` as with the previous challenge. This is just a way to obfuscate strings in JavaScript. So I wrote a small script to decode all these strings:

```python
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
```

And for good measure I run the whole script through a substitution decoder to read all the substituted text as well. From the last challenge we found out that A-Z is substituted to VLCWRYZINFHQEJPBSKUAOGDTXM.

![VLCWRYZINFHQEJPBSKUAOGDTXM](./assets/substitute.png)

So now I found the flag in `r`, which unsubstituted is the letter `e`. Looking for `" + e + "` in the code gave me this snippet:

```js
a.onCollide("lights", e => {
    var t = e.select === "red" ? "green" : e.select === "green" ? "blue" : "red";
    e.select = t,
        e.play(t);
    let r = l.filter(t => t.type === e.type)
        , s = c.find(t => t.type === e.type);
    if (Fl(r.map(e => e.select).join(``), Ll) === Rl[e.type])
        if (r.forEach(e => e.play(`loop` + e.select)),
            s.opacity = 1,
            a.play(`idle`),
            c.every(e => e.opacity === 1)) {
            i.activated = !0,
                i.opacity = 1,
                n.say([{
                    name: "Cfpme",
                    text: "Xkhq qmmzq xu pm xkm btqx uim... Bmx'q zmmx so dhxk Eswubok."
                }]);
            let e = Il(Pl, l.map(e => e.select).join(``));
            o.msg = [{
                name: "Eswubok",
                text: "Cfpme! Quzmxkhiv hicemwhpbm nsqx ktoomimw dkhbm fus dmem vuim."
            }, {
                name: "Eswubok",
                text: "T ouextb tcxhatxmw xkm zuzmix fus emxseimw, kszzhiv dhxk qxeuiv whvhxtb mimevf."
            }, {
                name: "Eswubok",
                text: "H cti jmmb hx... xktx ouextb bmtwq uim qxmo cbuqme xu Qtixt."
            }, {
                name: "Eswubok",
                text: "Pmjuem dm vu, xtrm xkhq jbtv: " + e + ". Hx zhvkx cuzm hi ktiwf tkmtw."
            }]
        } else
            n.say([{
                name: "Cfpme",
                text: "Vemtx. Xkhq cuzphitxhui qmmzq cueemcx."
            }]);
    else
        r.forEach(e => e.play(e.select)),
            s.opacity = 0
})
```

This shows me that there is something happening when colliding with lights which results in getting the flag. But what are those lights? I wanted to explore the island so I looked into how the game is built.

Saw some strings refering to `Kaplay` earlier and found this line adding the player sprite:

```js
a = d.add([d.sprite("player"), d.pos(375, 608), d.anchor("center"), d.scale(1), d.body(), d.area({scale: .5}), "player"])
```

Reading the [docs](https://kaplayjs.com/docs/api/ctx/body/) I found that the `body()` makes the object "solid" and affected by collisions. So removing that from the array and reloading made me able to walk through the island.

Going off the island shows that we have more islands with a few christmas lights, and once i walk through them they change color between `red`, `green` and `blue`. This is probably the lights mentioned in the code above.

![lights](./assets/lights.png)

So I guess I have to figure out that collision code, what is happening. I did brute a bit here adding `console.log` statements to see what is happening. After some trial and error I reversed it to this code which happens every time a player collides with a light:

```js
playerObject.onCollide("lights", currentLight => {
    // Select the next color and change to it
    var newColor = currentLight.select === "red" ? "green" : currentLight.select === "green" ? "blue" : "red";
    currentLight.select = newColor;
    currentLight.play(newColor);

    // Get all lights on this island + this islands object
    let lightsOnThisIsland = allLights.filter(t => t.type === currentLight.type)
    let thisIsland = allIslands.find(t => t.type === currentLight.type);

    // Check if the hash for all colors concatted + the salt 
    // is the same as the hash for this island
    if (md5Sum(lightsOnThisIsland.map(e => e.select).join(``), md5Salt) === islandMD5HashMap[currentLight.type]) {

        // We solved this islands color combination

        // Start a blinking animation for 
        // all lights on this island
        lightsOnThisIsland.forEach(e => e.play(`loop` + e.select));
        // Seems to turn on the light at the center 
        // island to mark this is completed
        thisIsland.opacity = 1; 
        playerObject.play(`idle`);

        // Now check all islands and see if that opacity is set to 1
        // If so, we solved all islands!
        if (allIslands.every(e => e.opacity === 1)) {
            portalObject.activated = true;
            portalObject.opacity = 1;

            dialogueManager.say([{
                name: "Cfpme",
                text: "Xkhq qmmzq xu pm xkm btqx uim... Bmx'q zmmx so dhxk Eswubok."
            }]);

            // Get the encrypted flag and decrypt it with the colors as key
            let flag = decryptAES(encryptedFlag, allLights.map(e => e.select).join(``));

            // Show the flag in the dialogue
            o.msg = [{
                name: "Eswubok",
                text: "Cfpme! Quzmxkhiv hicemwhpbm nsqx ktoomimw dkhbm fus dmem vuim."
            }, {
                name: "Eswubok",
                text: "T ouextb tcxhatxmw xkm zuzmix fus emxseimw, kszzhiv dhxk qxeuiv whvhxtb mimevf."
            }, {
                name: "Eswubok",
                text: "H cti jmmb hx... xktx ouextb bmtwq uim qxmo cbuqme xu Qtixt."
            }, {
                name: "Eswubok",
                text: "Pmjuem dm vu, xtrm xkhq jbtv: " + flag + ". Hx zhvkx cuzm hi ktiwf tkmtw."
            }]

        } else {
            // If not all islands are completed yet, just say that we solved this one
            dialogueManager.say([{
                name: "Cfpme",
                text: "Vemtx. Xkhq cuzphitxhui qmmzq cueemcx."
            }]);
        }
    }
    else {
        lightsOnThisIsland.forEach(e => e.play(e.select));
        thisIsland.opacity = 0;
    }
});
```

So basically it does this:

1. Check what then next color should be
2. Fetch the current island and all lights on that island
3. Check if the md5 hash og all colors + the hash is the same as the hash for that island (Funfact: Salt is Cyberlandslagsnissen through the substitution cipher)
4. If so, play the loop animation for all lights, set the island opacity to 1 (turn on the on the board), and check if all islands are turned on
5. [FALSE] If not all islands have opacity set to 1 then it will print the "Vmetx. Xkhq cuzphitxhui qmmzq cueemcx." which just says that it solved this combination.
6. [TRUE] If all islands are turned on it will decrypt the flag and show it in the dialogue

# Bruting the combinations!

We have 7 islands, each with a different size of light combinations. 

```javascript
let m = [
  { type: "island2", pos: [-1053, 274],  start: "red" },
  { type: "island2", pos: [-926, 242],   start: "red" },
  { type: "island2", pos: [-801, 278],   start: "red" },

  { type: "island3", pos: [-923, 1697],  start: "green" },
  { type: "island3", pos: [-842, 1610],  start: "green" },
  { type: "island3", pos: [-740, 1682],  start: "green" },
  { type: "island3", pos: [-687, 1594],  start: "green" },

  { type: "island4", pos: [632, 1975],   start: "blue" },
  { type: "island4", pos: [732, 1977],   start: "blue" },
  { type: "island4", pos: [832, 1985],   start: "blue" },
  { type: "island4", pos: [932, 1972],   start: "blue" },
  { type: "island4", pos: [1032, 1974],  start: "blue" },

  { type: "island5", pos: [2197, 1462],  start: "red" },
  { type: "island5", pos: [2299, 1480],  start: "red" },
  { type: "island5", pos: [2157, 1549],  start: "red" },
  { type: "island5", pos: [2263, 1566],  start: "red" },
  { type: "island5", pos: [2213, 1648],  start: "red" },

  { type: "island6", pos: [2526, 304],   start: "green" },
  { type: "island6", pos: [2626, 308],   start: "green" },
  { type: "island6", pos: [2726, 294],   start: "green" },
  { type: "island6", pos: [2826, 305],   start: "green" },
  { type: "island6", pos: [2926, 302],   start: "green" },

  { type: "island7", pos: [1619, -704],  start: "blue" },
  { type: "island7", pos: [1700, -786],  start: "blue" },
  { type: "island7", pos: [1727, -714],  start: "blue" },
  { type: "island7", pos: [1825, -814],  start: "blue" },

  { type: "island8", pos: [-145, -667],  start: "red" },
  { type: "island8", pos: [-32, -714],   start: "red" },
  { type: "island8", pos: [106, -672],   start: "red" }
];
```

This code shows us all the islands and how many lights each island has and we also have a list of hashes

```javascript
islandMD5HashMap = {
    island2: "88cf335b3e3d3c1b9bb6a0d063f59657",
    island3: "76998b2425c927aaba89eaeee6bf3814",
    island4: "9e7c55ae3233a9a17d9106e9b1a91f0f",
    island5: "ba49f14ef0faf4c3f38c87fb0bcdc607",
    island6: "d8512e1c7c36ea48e745172fce15fec5",
    island7: "f292f64f5238bba783297fb176a38ee6",
    island8: "1f5563ac27bc67f4607b14948fb6e8ed"
}
```

Now I can make a bruteforce script to find all the correct combinations for each island and get the flag!

So basically with the encrypted flag, the hashes and salt + the island light combinations I can brute force all the islands and get the flag.

```python
import itertools
import hashlib
import base64
from Crypto.Cipher import AES

def aes_decrypt(cipher_b64: str, password: str) -> str:
    raw = base64.b64decode(cipher_b64)
    salt = raw[8:16]
    data = raw[16:]

    d = b""
    prev = b""
    pw = password.encode()

    while len(d) < 48:  # 32 key + 16 iv (OpenSSL style)
        prev = hashlib.md5(prev + pw + salt).digest()
        d += prev

    key = d[:32]               # ECB ignores IV
    cipher = AES.new(key, AES.MODE_ECB)
    pt = cipher.decrypt(data)

    return pt[:-pt[-1]].decode()

def substitute_cipher(data: str, a: str, b: str) -> str:
    a = a.lower() + a.upper()
    b = b.lower() + b.upper()
    trans_table = str.maketrans(a + b, b + a)
    return data.translate(trans_table)

# Stolen from google
def md5Sum(s, salt):
    return hashlib.md5((s + salt).encode()).hexdigest()

flag_aes = "U2FsdGVkX1/A4CVLNIe1W8ClMhbZj4KfPwecI1SDodPne2PXecVMBgxLzZZYBuvQP4Pau5SyrSqlEHjH6ZRvdVqphn8fKVUU9DO8+2iwXLs="

color_combination_salt = "Cfpmebtiwqbtvqihqqmi"
color_combination_hashes = {
    "island2": "88cf335b3e3d3c1b9bb6a0d063f59657",
    "island3": "76998b2425c927aaba89eaeee6bf3814",
    "island4": "9e7c55ae3233a9a17d9106e9b1a91f0f",
    "island5": "ba49f14ef0faf4c3f38c87fb0bcdc607",
    "island6": "d8512e1c7c36ea48e745172fce15fec5",
    "island7": "f292f64f5238bba783297fb176a38ee6",
    "island8": "1f5563ac27bc67f4607b14948fb6e8ed",
}
number_of_combos = {"island2":3,"island3":4,"island4":5,"island5":5,"island6":5,"island7":4,"island8":3}
colors = ["red","green","blue"]

solutions = {}
for island, target in color_combination_hashes.items():
    count = number_of_combos[island]
    found = None
    for seq in itertools.product(colors, repeat=count):
        combo = "".join(seq)
        hash = md5Sum(combo, color_combination_salt)
        if hash == target:
            found = combo
            break
    solutions[island] = found
    
    print(f"{3**count} combinations tried for {island}, found: {found}")
    
# Key is all solution combined
aes_key = "".join(solutions[island] for island in sorted(solutions.keys()))

print(f"AES key: {aes_key}" )

flag_substituted = aes_decrypt(flag_aes, aes_key)
flag_cleartext = substitute_cipher(flag_substituted, "VLCWRYZINFHQEJPBSKUAOGDTXM", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")


print(f"Flag: {flag_cleartext}")
```

And voila we have the flag.

# Flag

```
JUL{th3_p0rt4l_0p3ns_wh3n_3v3ry_l1ght_r3m3mb3rs_chr1stm4s}
```