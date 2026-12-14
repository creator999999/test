import sys

a, b = map(int, sys.stdin.read().split())
a += 87
b %= 10

print(a)
print(b)