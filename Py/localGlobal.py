# program to understand local and global variables

x=10
y=20
z=0
print(x,y)


def add(x, y):
    print(x, y)
    z = x + y
    print(z)


add(x,y)
print(z)


x = 'awesome'
def myfunc():
  global x
  x= 'fantastic'
  print('Python is ' + x)
myfunc()
print('Python is ' + x)


