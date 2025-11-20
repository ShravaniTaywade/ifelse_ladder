units = int(input("Enter a number of units consumed :"))

if(units<=100):
    print("Total Bill : ",units*5)

elif(101<=units<=200):
    print("Total Bill : ",units*7)

elif(201<=units<=300):
    print("Total Bill : ",units*10)

else:
    print("Total Bill : ",units*15)


