#Strings Module
a="hello world"
print(type(a),"a =",a)

b="megha"
c="syam"
print("str add:b+c=",b+c,b,c)
aa = "Lorem ipsum dolor sit amet,consectetur adipiscing elit,sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."""
print("Length:",len(aa),aa)

for i in aa:
    print(i)

print("check if 'euismod' exist in the string: ","eiusmod" in aa)

if "eiusmod" in aa:
    print("Present")
else:
    print("absent")

str=str("This is megha syam lakku")
print(str);
#looping through string
print("printing one char at a time")
j=0;
for i in str:
    j=j+1
    print(j," : ",i)

#accessing one element of a string
print(str[10])
resp="success"

if len(resp) >0:
    print("resp is success")

if "megha" in resp:
    print("ess is in resp")
