username="mirsana"
passw=1234
i=1
while i<=3 :
 un=input("enter username:")
 pd=int(input("enter pass:"))
 if un == username and pd == passw :
      print("login success")
      break
 else :
      print("invalid login credentials")

 i+=1
