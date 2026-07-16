a=[]
n=int(input("Enter a size of value:"))
for i in range(n):
    a.append(int(input("Enter a number:")))
print("Given array is ",a)

key=int(input("\nElement to be find :"))
print()

for i in range(n):
    print("comparing given key",key,"with",a[i],"have index value is",i)
    if key==a[i]:
        print("Compared element is matched ")
        print("Element is found at postion ",i+1)
        break
else:
    print("Not found at given array ")    
