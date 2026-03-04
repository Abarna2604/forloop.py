print("NUMBERS FROM 1 TO 10:")
for i in range(1, 11):

    print(i)
print("EVEN NUMBERS FROM 1 TO 50:")
for i in range(1, 51):
    if i % 2 == 0:
       print(i)
print("ODD NUMBERS FROM 1 TO 50:")
for i in range(1, 51):
    if i % 2 != 0:
       print(i)
print("SUM OF NUMBERS FROM 1 TO 100:")
sum=0
for i in range(1, 101):
  sum=sum+i
print(sum)
print("MULTIPLICATION TABLE OF A NUMBER:")
multiply=1
for i in range(1,11):
    multiply=i*5
    print(multiply)
print("COUNT NUMBER IN A LIST:")
a=[1,2,3,4,5,6]
count=0
for i in a:
    count+=1
print(count)
print("ALL ELEMENT IN LIST:")
a=[1,2,3,4,5,6]
for i in a:
    print(i)
print("COUNT VOWELS IN A STRING:")
a="BESANT TECHNOLOGIES"
count=0
for ch in a:
    if(ch=="A"or ch=="E"or ch=="I"or ch=="O" or ch=="U"):
        count+=1
print(count)
print("REVERSE A NUMBER IN A LIST:")
for i in range(10,0,-1):
    print(i)
print("FACTORIAL OF A NUMBER")
n=int(input("Enter a number: "))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)
print("FIND LARGEST NUMBER:")
list=[1,34,68,44.56]
largest=list[0]
for i in list:
    if i>largest:
        largest=i
print(largest)
print("COUNT DIGITS IN A NUMBER:")
a="123456"
count=0
for i in a:
    count+=1
print(count)
print("SQUARE OF NUMBERS FROM 1 TO 10:")

for i in range(1, 11):
    square=i**2
    print(square)
print("CUBE OF NUMBERS FROM 1 TO 10:")

for i in range(1, 11):
    cube=i**3
    print(cube)
print("SUM OF ELEMENTS IN A LIST")
list=[1,2,3,4,5,6]
sum=0
for i in list:
    sum=sum+i
print(sum)
