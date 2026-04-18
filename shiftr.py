def cesar(mes, shift):
    new =""
    for c in mes:
        if c.isalpha():
            st=ord('a') if c.islower() else ord('A')
            new+=chr((ord(c)-shift-st)%26+st)
        else:
            new+=c
    return new


mes="Hawnj pk swhg xabkna ukq nqj"
print(cesar(mes, 22))