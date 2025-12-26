
# Parse data
input = open('input.txt').read().strip().split('---')
time = int(input[0].strip().split('\n')[0].split('=')[1])
steps = {x.split(':')[0]: int(x.split(':')[1]) for x in input[0].strip().split('\n')[1:]}
cookies = {}
for line in input[1].strip().split('\n'):
    parts = line.split()
    name = parts[0]
    joy_points = int(parts[1])
    required_steps = parts[2:]
    cookies[name] = {
        'joy_points': joy_points,
        'required_steps': required_steps
    }
    
# --- Solution ---

# Map steps to bit positions
step_names = list(steps.keys())
step_to_i = {name: i for i, name in enumerate(step_names)}
step_cost = [steps[name] for name in step_names]
n = len(step_names)

# If n is too big, this approach gets heavy (2^n)
if n > 24:
    raise SystemExit(f"Too many steps ({n}) for 2^n bitmask solution in Python.")

size = 1 << n

# val[mask] = total joy of cookies with EXACT required step mask
val = [0] * size
cookie_mask = {}

for name, data in cookies.items():
    mask = 0
    for s in data['required_steps']:
        mask |= 1 << step_to_i[s]
    cookie_mask[name] = mask
    val[mask] += data['joy_points']

# Zeta transform: after this, val[S] = sum of joy for all cookies whose mask ⊆ S
for b in range(n):
    step = 1 << b
    jump = step << 1
    for base in range(0, size, jump):
        for m in range(base, base + step):
            val[m + step] += val[m]

# cost[mask] = total time of steps in mask
cost = [0] * size
bit_cost = [0] * size
for i, c in enumerate(step_cost):
    bit_cost[1 << i] = c

for m in range(1, size):
    lsb = m & -m
    cost[m] = cost[m ^ lsb] + bit_cost[lsb]

# Find best step-subset within time
best_mask = 0
best_pts = -1
best_cost = 10**18

for m in range(size):
    cst = cost[m]
    if cst > time:
        continue
    pts = val[m]
    if pts > best_pts or (pts == best_pts and cst < best_cost):
        best_pts = pts
        best_cost = cst
        best_mask = m

# Collect cookies that fit inside best_mask
chosen = [name for name, m in cookie_mask.items() if (m & ~best_mask) == 0]
chosen.sort()

print(str(best_pts) + ("," + ",".join(chosen) if chosen else ""))






