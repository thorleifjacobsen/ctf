import re

# A variable containing key value pairs discovered in the file
kvPairs = {}

with open('powershell.zip', 'r') as file:
    data = file.read()


# Loop through all lines
for line in data.split('\n'):

    # Replace all %key% with value on this line
    for key, value in kvPairs.items():
        line = line.replace(f'%{key}%', value)

    # Check if line starts with `set`, if so learn the key and value for it e.g. `set abc=aer`
    match = re.match(r'set ([^\s=]+)=(.*)', line)
    if match:
        key, value = match.groups()
        kvPairs[key] = value

    # Check if it is set /a
    match = re.match(r'set /a (.*?)=(.*)', line)
    if match:
        key, value = match.groups()
        # Value is a mathematical expression we should solve
        value = value.replace('%%', '%')
        value = str(eval(value))
        kvPairs[key] = value

    # If line contains exit
    if 'cmd /c exit ' in line:
        # Get the exit code
        exitCode = line.split('exit ')[1]
        # Exitcode is a ascii number, lets convert it to a character:
        exitCodeAsAscii = chr(int(exitCode)) 
        print(exitCodeAsAscii)
        kvPairs['=exitcodeAscii'] = exitCodeAsAscii

        # Update data while it's fresh
        data = data.replace(f'%=exitcodeAscii%', exitCodeAsAscii)
    
# Update data 
for key, value in kvPairs.items():
    data = data.replace(f'%{key}%', value)
# Write the final data to a new file
with open('powershell.zip.bat', 'w') as file:
    file.write(data)