cmds = open("commands.txt").read().strip().split("\n")
snowmen = []

for cmd in cmds:
    if cmd == "ROLL":
        snowmen.append("small")
    elif cmd == "ROLL ROLL":
        snowmen.append("medium")
    elif cmd == "ROLL ROLL ROLL":
        snowmen.append("large")
    elif cmd == "STACK":
        if "largemedium" in snowmen and "small" in snowmen:
            snowmen.remove("largemedium")
            snowmen.remove("small")
            snowmen.append("largemediumsmall")
        elif "large" in snowmen and "medium" in snowmen:
            snowmen.remove("large")
            snowmen.remove("medium")
            snowmen.append("largemedium")
    elif cmd == "HAT":
        if "largemediumsmallcarrot" in snowmen:
            snowmen.remove("largemediumsmallcarrot")
            snowmen.append("largemediumsmallcarrothat")
        elif "largemediumsmall" in snowmen:
            snowmen.remove("largemediumsmall")
            snowmen.append("largemediumsmallhat")
    elif cmd == "CARROT":
        if "largemediumsmallhat" in snowmen:
            snowmen.remove("largemediumsmallhat")
            snowmen.append("largemediumsmallcarrothat")
        elif "largemediumsmall" in snowmen:
            snowmen.remove("largemediumsmall")
            snowmen.append("largemediumsmallcarrot")
    
completed_snowmen = sum(1 for s in snowmen if s == "largemediumsmallcarrothat")
print(completed_snowmen)