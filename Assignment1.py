print("Electricity Bill Calculater")
print("-"*40)
print("Enter Details")
c_name=input("Enter Customer Name -- ")
u=int(input("Enter Units -- "))
print("-"*40)
mc=0
uc1=uc2=uc3=uc4=0
if u>=0 and u<=50:
    uc1=u
    mc=200
elif u>=51 and u<=150:
    uc1=50
    uc2=(u-50)
    mc=250
elif u>=151 and u<=250:
    uc1=50
    uc2=100
    uc3=(u-150)
    mc=300
elif u>=251:
    uc1=50
    uc2=100
    uc3=100
    uc4=(u-250)
    mc=400
print("-"*40)
print("Electericity Bill Calculator")
print("-"*40)
print(f"Customer Name -- {c_name}")
print(f"Units -- {u} Units")
print("-"*40)
print(f"Category 1({uc1}) @4.25 - Rs. {uc1*4.25}")
print(f"Category 2({uc2}) @5.75 - Rs. {uc2*5.75}")
print(f"Category 3({uc3}) @7.00 - Rs. {uc1*7.00}")
print(f"Category 4({uc4}) @8.25 - Rs. {uc1*8.25}")
print(f"\nMeter Charge @{u} -Rs. {mc}")
print("-"*40)
uc=(uc1*4.25)+(uc2*5.75)+(uc3*7.00)+(uc4*8.25)
print(f"Total Meter Unit Amount ,Unit @{u}and Charge Rs. {mc}")
print(f"Net Bill Amount -- Rs. {mc+uc}")
print(f"Net Bill Amount -- Rs. {round(mc+uc)}")


