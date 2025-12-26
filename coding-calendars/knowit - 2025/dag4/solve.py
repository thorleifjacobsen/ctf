track = open('track.txt', 'r').read().strip()
energy = 3000
usage = 5

energyLevels = []
steps = []

def getEnergyUsage(letter):
    if letter == 'S': # Lett snødekke, vanlig mengde energi
        return usage
    elif letter == 'B': # Busker, dobbel mengde energi
        return usage * 2
    elif letter == 'D': # Dype spor, tredobbelt mengde energi
        return usage * 3
    else: # Ukjent tegn
        return 0

for idx, c in enumerate(track):

    energy -= getEnergyUsage(c)

    if c == "P": # Pepperkake stasjon
        energy += getEnergyUsage(track[idx-1]) # Energien før de to siste
        energy += getEnergyUsage(track[idx-2]) # Energien før de to siste

    if energy < 0:
        break

    # Print how many steps in track we have passed + how much energy left
    print(c,"->", end=' ')
    print("{}m: ".format(len(energyLevels) * 10), end='')
    print("{} energy".format(energy))