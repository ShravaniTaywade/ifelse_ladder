angle1 = int(input("Enter a angle :"))
angle2 = int(input("Enter a angle :"))
angle3 = int(input("Enter a angle :"))

if(angle1 + angle2 + angle3 != 180):
        print("Inavlid Triangle")
else:
    if(angle1<90 and angle2<90 and angle3<90):
        print("Triangle is Acute")

    elif(angle1>90 or angle2>90 or angle3>90):
        print("Triangle is obtuse")

    else:
        print("Right angle triangle")
