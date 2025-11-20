Income = int(input("Enter Your annual Income :"))

if(Income<=250000):
    print("Tax to be paid :  " ,"No Tax")

elif(250001<=Income<=500000):
    print("Tax to be paid :  " ,(Income - 250000)*0.05)

elif(Income<=1000000):
    print("Tax to be paid :  " ,(250000*0.05)+(Income-500000)*0.20)

else:
    print("Tax to be paid :  " ,(250000*0.05)+(500000*0.20) + (Income - 1000000) * 0.30)
