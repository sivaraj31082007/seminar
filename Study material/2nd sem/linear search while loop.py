def linear(a,key):
    pos=-1
    i=0
    while i<=len(a):
        if(a[i]==key):
            pos=i+1
            print("Element is found at postion ",pos)
            break
        i+=1
    if(pos==-1):
        print("Element is not found")
linear([1,2,3,4,5,6],6)
