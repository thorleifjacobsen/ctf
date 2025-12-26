input = open("input.txt", "r").read().strip().replace("\n", " ").split(" ")

def isPrime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def digitSum(n):
    return sum(int(digit) for digit in str(n))

def isOdd(n):
    return n % 2 == 1

count = 0
for numStr in input:
    num = int(numStr)
    num /= digitSum(num)
    
    if isOdd(num) and isPrime(num):
        count += 1
print(count)