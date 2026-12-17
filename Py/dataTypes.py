# Data Types
a = "Hello World" 	                            #str
b = 20 	                                        #int
c = 20.5 	                                    #float
d = 1j 	                                        #complex
e = ["apple", "banana", "cherry"] 	            #list
f = ("apple", "banana", "cherry") 	            #tuple
g = range(6) 	                                #range
h = {"name" : "John", "age" : 36} 	            #dict
i = {"apple", "banana", "cherry"} 	            #set
j = frozenset({"apple", "banana", "cherry"}) 	#frozenset
k = True 	                                    #bool
l = b"Hello" 	                                #bytes
m = bytearray(5) 	                            #bytearray
n = memoryview(bytes(5)) 	                    #memoryview
o = None 	                                    #NoneType

#--------------------------------------------------------
print("str",a)
print("int",b)
print("float",c)
print("complex",d)
print("list",e)
print("tuple",f)
print("range",g)
print("dict",h)
print("set",i)
print("frozenset",j)
print("bool",k)
print("bytes",l)
print("bytearray",m)
print("memoryview",n)
print("none",o)
print("---------------------------------------------------------------------------------")

print("----------INTEGERS----------")
i1=10
i2=-50
i3=3.14
print(i1,type(i1))
print(i2,type(i2))
print(i3,type(i3),"int(3.14)=",int(i3),type(int(i3)))

print("----------COMPLEX----------")
c1=3j
print(c1)
c2=2+3j
print(c2)
c3=c1+c2
print(c3,type(c3))
c4=c2/c1
print(c4)

c5=3
print(c5,type(c5),"complex(c5)=",complex(c5))


