# Numerical Flag Checker

Attachments:

[⬇️ flag_checker.py](./flag_checker.py)

# Writeup

The flag checker is a small obfuscated python script using numpy, which runs the flag through a bunch of asserts:

![flag checker](image.png)

The flag is 20 characters and each character is converted to `ord(c) + 5` before it is checked. Instead of reversing all the math I printed the left and right side of each assert and changed one and one character until they matched. I wrote my notes as comments in the code while I went:

```python
import numpy as np
import sys

â = lambda å: ((81*å)%1024)>>2
# Requires 1 argument, that is flag
assert len(sys.argv) > 1
remote=np.array
i = sys.argv[1]
l = (remote([sum(f) for f in list(zip((ord(e) for e in i),[5]*len(i)))]))
# This just passes, not sure what this does but okey!
assert sum(l) < 145**len(l) 
sum = np.random.randint
# I saw that `l` is my input going through crappy transformation and converted to numpy array,
# I printed the right side and found out it seems to expect flag length to be 20 characters
# Flag is now wack{--------------} and passes the next assert
assert len(l) == 3*5+2**2+int((1j**4).real) 
bin= lambda k: k+bin(k-1) if k > 0 else 0
np.random.seed(l[0])
a = {"size":len(l)}
k = sum(0, 183, **a)
# This assert I solved by printing the left side and changing letters one by one until the print statement changed
# then I knew which letter to change to get the correct number, did just go a-z and got the `n`
# Flag is now wack{n-------------}
assert l[3:][k[:-3]%4==3][0]==115 # This checks if the first digit is `n`, tested by printing the left side of assert and changing one letter until the number changed
# This assert I solved by printing the left side and right side and changing letters one by one.
# Changing one by one to # whos me which letter it is and from there i do one by one to matche them up
# Flag is now wack{numpy_d----e--}
assert ((l[3:][k[:-3]%4==0])^-4 == remote([-116,-114,-119,-126,-104,-106])).all() 
# Printing left and right i replaced - with # on one by one so I could see which 4 characters I needed to change
# Flag is now wack{numpy_d--##e-#} # is the one which changes the numbers.
# I then bruted a-z on each of them until they matched the right side's output
# Flag is now: wack{numpy_d--w1e-D}
assert (â(l[3:][k[:-3]%4==2]) == remote([0o317, int(hex(105)[2:]), bin(19) + bin(3) +bin(2) - bin(1), 70+2])).all()
# Again printed left and right side, changed the remaining dashes and saw what index did change.
# Seems like the 3 are the 3 last in the arrays given. Modified brute to start checking one by one.
# Ended up with  wack{numpy_d5_w1erD}
# This fails and I see it is because of the `d` in the flag, if I change it i still get to this assert, so i put that 
# throug the brute and ended up with wack{numpy_15_w1erD}
assert (l[3:][k[:-3]%4==1]**3-2 == remote([int(a) for a in "20971503181584631574623195110399999831685157".split("3")])).all()
sys.stdout.write(f"{sys.argv[1]} is the correct flag\n")
```
[brute.py](./brute.py) is the small helper I used to run the checker and compare the printed left and right side, and [solve.py](./solve.py) is a cleaned up readable version of the checker which can be used to verify the flag:

```bash
$ python3 solve.py 'wack{numpy_15_w1erD}'
wack{numpy_15_w1erD} is the correct flag
```

# Flag

```
wack{numpy_15_w1erD}
```
