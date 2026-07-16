a=[]
n=int(input("Enter a size of value:"))
for i in range(n):
    a.append(int(input("Enter a number:")))
print("Given array is ",a)

key=int(input("Element to be find :"))

for i in range(len(a)):
    if key==a[i]:
        print("Element is found at postion ",i+1)
        break
else:
    print("Not found at a given array")    
