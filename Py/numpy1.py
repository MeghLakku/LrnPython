import numpy as np
try:
    a = np.array(42)
    b = np.array([1, 2, 3, 4, 5])
    c = np.array([[1, 2, 3,2], [4, 5, 6,4]])
    d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

    print(a.ndim)
    print(b.ndim)
    print(c.ndim)
    print(d.ndim)

    arr=np.array([40,1,2,4  ],ndmin=5)
    print(arr,type(arr))

    arr=np.array([1,2,4,5,6,7,8,9,10])
    print(b[2])


    arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

    print('2nd element on 1st row: ', arr[2, 2])


except:
      print("excxetion")

finally:
      print("do nothing")