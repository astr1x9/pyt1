import random
num=random.randint(1, 101)

print("Welcome")

def is_valid(n):
    if n.isdigit():
        n=int(n)
        if 1<=n<=100:
            return True
        else:
            return False
    else:
        return False





while True:
        a=input("put ")
        if not is_valid(a):
            print("digit")
            continue
        a=int(a)

        if a<num:
            print("mire")
        elif a>num:
            print("less")
        else:
            print("yes")
            break





