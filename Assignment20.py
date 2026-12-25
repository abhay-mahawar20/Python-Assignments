import msvcrt as mv
import os
def binaryNumber():
    os.system("cls")
    print("Binary Number Converter\n")
    T = N = int(input("Enter a Decimal Number --"))
    S = ""
    while N > 0:
        S = str(N%2) + S
        N = N // 2
    print(f"Binary of {T} is -- {S}\n")

def HexaDecimalNumber():
    os.system("cls")
    print("HexaDecimal Number Converter\n")
    T = N = int(input("Enter a Decimal Number --"))
    S = ""
    while N > 0:
        X = N % 16
        Y = str(X) if X <= 9 else str (chr(55+X))
        S = Y +S
        N = N // 16
    print(f"HexaDecimal of {T} is -- {S}\n")

def MainModule():
    os.system("cls")
    print("Binary and HexaDecimal Number Converter\n")
    print("1. Binary Number Converter")
    print("2. HexaDecimal Number Converter")
    print("3. Exit")
    c = mv.getch().decode()
    if c == '1':
        binaryNumber()
    elif c == '2':
        HexaDecimalNumber()
    print("\nDo You Want to Continue ..  Press 1 else any key..")
    c = mv.getch().decode()
    if c == '1':
        MainModule()
MainModule()    