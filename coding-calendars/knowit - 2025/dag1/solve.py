
input = open('input.txt', 'r').read().strip().split("\n")
tasks = []
for line in input:
    line = line.split()
    command = line[0]
    param = line[1] if len(line) > 1 else None
    
    if command == "ADD":
        tasks.append(param)
    elif command == "PROCESS":
        # Pop the oldest task
        task = tasks.pop(0)
        print(task[0], end='')
        
    elif command == "COUNT":
        print(str(len(tasks))[-1], end='')
print()