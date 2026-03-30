marks=int(input(" enter marks 0-100 : "))

if marks > 100 :
     print("mark should be between 0 and 100")
elif marks < 0 :
    print("mark should not be negative")
else :
    if marks >= 90 :
        print("GRADE A")
    elif marks >= 75 :
        print("GRADE B")
    elif marks >= 50 :
        print("GRADE C")
    else :
     print("failed")