prev = 167772150
now = 149848566
pieces = 2**24-1 # 2^24-1
chockWeight = prev // pieces
mockWeight = int(chockWeight / 100 * 30) # 30% less weight

# We know the difference is made up of the 30% weight loss on moculade
diff = prev - now
mockPieces = int(diff // mockWeight) # mock pieces inserted

hatches=[]
rem = mockPieces
for hatch in range(24, 0, -1):
    p = 2**(hatch-1) # Check if this hatch can fit rem pieces of mock
    if p <= rem: # It can, lets add them and remove from rem
        hatches.append(hatch)
        rem -= p

hatches.sort()

print(f"SjokoladeMg:{chockWeight},MockuladeMg:{mockWeight},AntallMockulader:{mockPieces},Luker:{','.join(map(str, hatches))}")

#SjokoladeMg:10,MockuladeMg:7,AntallMockulader:5974528,Luker:10,12,14,17,18,20,21,23
#SjokoladeMg:10,MockuladeMg:3,AntallMockulader:5974528,Luker:10,12,14,17,18,20,21,23