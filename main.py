v1 = int(input("Enter first (smallest) number : "))
v2 = int(input("Enter second (largest) number : "))

smal = v1
larg = v2

while(smal):
    store = smal
    smal = larg % smal
    larg = store

num = larg

answer = (v1*v2)/num

print(f"{answer} is the lowest common multiple for both numbers")