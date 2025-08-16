#1

for a in range (1,21,1):
    print(a)
    if a==15:
     break

#2

for name in range(5):
   name= int(input (f" {name+1}soni krit:  "))
   if name >0:
      print(name)
   else: 
    continue
   
   #3

c=input("Matnni kriting:")
v="qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM"
for qol in c:
  if qol in v:
    print (qol)
  else:
    continue  



#4

a=int(input("Son kiriting: "))
for name1 in range(a, -1,-1):
    if name1 % 7 == 0:
        print(name1)
        break


#5

a=[1,3,1,2,7,4,34,-0,-888,-786,6756,-9345,]
for b in a:
    if b>0:
        print(b)
    else:
        continue