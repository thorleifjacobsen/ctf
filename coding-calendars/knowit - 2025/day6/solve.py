import time
route = open("perfeksjonsruten.txt", "r").read().strip()
routes = route.split(";")
walkable = [".", "S", "*"]

def makeRoute(route):
    return [list(line) for line in route.strip().split("\n")]

def getNode(node, map): # With bounds checking
    x, y = node
    return map[y][x] if 0 <= y < len(map) and 0 <= x < len(map[0]) else None

def printMap(arr):
    for line in arr:
        print("".join(line))

def findPositionOfCharacter(arr, char):
    for y in range(len(arr)):
        for x in range(len(arr[y])):
            if arr[y][x] == char:
                return (x, y)
    return None

def getNeighbors(node, map, excepted=None):
    neighbors = []
    x, y = node
    
    left = (x-1, y)
    right = (x+1, y)
    up = (x, y-1)
    down = (x, y+1)
    
    # Check left
    if getNode(left, map) in walkable and left not in excepted:
        neighbors.append(left)
    
    # Check right
    if getNode(right, map) in walkable and right not in excepted:
        neighbors.append(right)
        
    # Check up
    if getNode(up, map) in walkable and up not in excepted:
        neighbors.append(up)
        
    # Check down
    if getNode(down, map) in walkable and down not in excepted:
        neighbors.append(down)
        
    return neighbors

def manhattan(a, b):
    # Calculate Manhattan distance between two points
    # Take steps from a.y to b.y and a.x to b.x and sum them.
    # a.y - b.y = steps in vertical direction needed to reach b from a.
    # a.x - b.x = steps in horizontal direction needed to reach b from a.
    # Abs used just to get a positive number, so if it needs -2 steps its 2 total.
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def printDebug(current, arr, openList, closedList):
    print("\033[H\033[J") # Clear terminal
    print("Current node:", current, "f:", openList[current]["f"])
    
    # Copy map
    copyMap = [line.copy() for line in arr]
    
    # Mark openList nodes
    for key, p in openList.items():
        x, y = key
        if copyMap[y][x] != "S" and copyMap[y][x] != "*":
            copyMap[y][x] = "\033[32mo\033[0m" # Green o
            
    # Mark closedList nodes
    for key, p in closedList.items():
        x, y = key
        if copyMap[y][x] != "S" and copyMap[y][x] != "*":
            copyMap[y][x] = "\033[31mc\033[0m" # Red c
    # mark current node
    x, y = current
    if copyMap[y][x] != "S" and copyMap[y][x] != "*":
        copyMap[y][x] = "\033[34mX\033[0m" # Blue X
    else: # If start or end, just make it blue
        copyMap[y][x] = "\033[34m" + copyMap[y][x] + "\033[0m"
    printMap(copyMap)
    # sleep 1 second
    time.sleep(.1)

# Variable to hold total length of all routes
perfectionistRoute = 0
 
for i, r in enumerate(routes):
    arr = makeRoute(r)
    start = findPositionOfCharacter(arr, "S")
    end = findPositionOfCharacter(arr, "*")
    solvable = False
    
    if start is None or end is None:
        print("Route {}: Invalid start or end".format(i+1))
        # printMap(arr)
        continue
    
    # Generate dictionaries for open and closed list
    # Open list is nodes not fully evaluated
    # Closed list is nodes already evaluated
    openList = {}
    closedList = {}
    
    # A* Algorithm
    # Each node in openList and closedList will have:
    # g: Cost from start to this node, each node to pass is 1 cost
    # h: Estimated cost from this node to end (heuristic), manhatten distance to end from this node
    # f: Total cost (g + h)
    
    # Lets create the node for the start position
    openList[start] = {
        "g": 0, # Cost from start to start is 0
        "h": manhattan(start, end), # Estimated cost to reach end using manhattan
        "f": manhattan(start, end), # Score
        "parent": None
    }
    
    # While we have unevaluated nodes we loop
    while len(openList) > 0:
        # Find the lowest f (score) value in openList. 
        # Most likely to be the best path
        current = min(openList, key=lambda node: openList[node]["f"])
        
        # DEBUG - NOT PART OF THE CODE
        printDebug(current, arr, openList, closedList)
        
        # Remove this from openList and add to closedList as we now are processing it
        closedList[current] = openList.pop(current)
        
        # Check if we reached the end, we can stop now
        if current == end:
            solvable = True
            break

        # Find all neighbors of previous position that is walkable and not in closedList
        neighbors = getNeighbors(current, arr, closedList.keys())
        
        # Add neighbors to openList, potencial new paths
        for neighbor in neighbors:
            new_g_cost = closedList[current]["g"] + 1
            
            if neighbor not in openList:
                h = manhattan(neighbor, end)
                openList[neighbor] = {
                    "g": new_g_cost,
                    "h": h,
                    "f": new_g_cost + h,
                    "parent": current
                }
            elif new_g_cost < openList[neighbor]["g"]:
                # Found a better path to this neighbor
                openList[neighbor]["g"] = new_g_cost
                openList[neighbor]["f"] = new_g_cost + openList[neighbor]["h"]
                openList[neighbor]["parent"] = current

    # If we exit the loop without finding the end, no solution
    if not solvable:
        print("Route {}: No solution found".format(i+1))
        # printMap(arr)
        continue
    
    # Reconstruct path
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = closedList[node]["parent"]
    path.reverse()

    # Mark path on map
    for p in path:
        x, y = p
        if arr[y][x] != "S" and arr[y][x] != "*":
            arr[y][x] = "w"
    # printMap(arr) # Print the map with path
    
    # Mark all checked on map
    for key, p in closedList.items():
        x, y = key
        if arr[y][x] != "S" and arr[y][x] != "*" and arr[y][x] != "w":
            arr[y][x] = "X"
    printMap(arr) # Print the map with all checked nodes

    print("Route {}: Path length {}".format(i+1, len(path)-1))
    perfectionistRoute += len(path)-1
    
    
print("Perfectionist route total length:", perfectionistRoute)