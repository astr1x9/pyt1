
def cesar(mes, shift):
    new =""
    for c in mes:
        if c.isalpha():
            st=ord('a') if c.islower() else ord('A')
            new+=chr((ord(c)-st+shift)%26+st)
        else:
            new+=c
    return new


mes="To be, or not to be, that is the question!"
print(cesar(mes, 17))