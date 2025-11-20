
percent = float(input("Enter a Percentage :"))
Score = float(input("Enter a Score :"))

if(percent>=90 and Score>=90):
    print("Admission in Elite program")

elif(percent>=80 and Score>=70):
    print("Admission in Standard Program")

elif(percent>=60 and Score>=50):
  print("Admission in Basic Program")

else:
    print("Not eligible")
