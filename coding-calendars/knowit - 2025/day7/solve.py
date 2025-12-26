wordlist = open("ordliste.txt").read().splitlines()

import re
re_troll = re.compile(r"t.{1,5}r.{1,5}o.{1,5}l.{1,5}l", re.I)
re_nisse = re.compile(r"^(?!n)(?!.*e$).*n.{0,2}i.{0,2}s.{0,2}s.{0,2}e.*$", re.I)
troll = 0
nisse = 0
for w in wordlist:
    if re_troll.search(w):
        troll += 1
        print("Troll word:", w)
    if re_nisse.search(w):
        nisse += 1

print("Trolls:", troll)
print("Nisser:", nisse)
print("Total:", troll + nisse)
