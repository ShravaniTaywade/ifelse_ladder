temp = int(input("Mention Temperature : "))
 
if(temp<0):
    print("Freezing Cold")

elif(0<=temp<=10):
    print("Very Cold")

elif(11<=temp<=20):
    print("Cold")

elif(21<=temp<=30):
    print("Warm")

elif(31<=temp<=40):
    print("Hot")

else:
    print("Extreme Heat")


