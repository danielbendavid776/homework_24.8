powers = {}
value = 1
for i in range(33):
    powers[value] = i
    value = value * 2
n = int(input("Enter a number: "))
p = powers.get(n)
if p is not None:
    print('yes 2 power ', p)
else:
    print('no')
