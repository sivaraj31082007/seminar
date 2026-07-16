a=[]
n=int(input("Enter a size of value:"))
for i in range(n):
    a.append(int(input("Enter a number:")))
print("Unsorted array : ",a)

a.sort()
print("Sorted array : ",a)

key=int(input("Enter a number to search a element :"))

low=0
high=n-1

while(low<=high):
    mid=(low+high)//2
    if a[mid]==key :
        print("Element is found at position ",mid+1)
        break
    elif key<a[mid] :
        high=mid-1
    else:
        low=mid+1
else:
     print("Element is not found at given array")
