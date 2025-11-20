num = int(input("Enter a number :"))

if(num%2==0 and num>0):
    print("Positive Even")

elif(num%2==0 and num<0):
    print("Negative Even")

elif(num%3==0 and num>0):
    print("Positive Odd")

elif(num%3==0 and num>0):
    print("Negative Even")

else:
    print("Zero")


