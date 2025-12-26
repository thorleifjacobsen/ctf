input =  open('input.txt').read().strip().split('\n')
routes = {x[0]: (x[2], int(x[3].strip('()'))) for x in [line.split() for line in input]}

def find_cycle_time(current_node, start_node, visited, total_time):
    
    # Stop recursion if we revisit a node
    if current_node in visited:
        return False, None
    
    # Add this node to visited
    visited.add(current_node)
    
    next_node, time = routes[current_node]
    total_time += time
    
    # If we reached the start node, return total time
    if next_node == start_node:
        return total_time, visited
    
    # If not , continue to the next node
    return find_cycle_time(next_node, start_node, visited, total_time)

shortes_cycle = 999999
shortes_cycle_route = None
for route in routes:
    cycle_time, route = find_cycle_time(route, route, set(), 0)
    
    # Most likely a forever route
    if not cycle_time:
        continue
    
    if cycle_time < shortes_cycle:
        shortes_cycle = cycle_time
        shortes_cycle_route = route
       
# Sort route to start from lowest numbered node remember R in start
shortes_cycle_route = sorted(shortes_cycle_route, key=lambda x: int(x[1:]))
shortes_cycle_route = ' -> '.join(shortes_cycle_route)
print(f"{shortes_cycle_route} ({shortes_cycle})")