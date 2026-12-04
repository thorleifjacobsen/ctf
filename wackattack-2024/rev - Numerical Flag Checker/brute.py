import subprocess


for i in range(33, 150):
    char = chr(i)
    # Use Popen to capture both stdout and stderr
    process = subprocess.Popen(
        f"python3 flag_checker.py wack{{numpy_15_w1erD}}".split(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Communicate with the process and capture the output and error streams
    out, err = process.communicate()

    # Print both stdout and stderr
    prints = out.decode().replace("[", "").replace("]", "")
    prints = prints.split("\n")

    p_in = prints[0].split()
    p_ex = prints[1].split()

    if p_in[2] == p_ex[2]:
        print (f"Flag: wack{{numpy_15_w1erD}}")
        break