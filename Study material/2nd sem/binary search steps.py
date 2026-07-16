print("                                         BINARY SEARCH ")
a=[]

n=int(input("Enter a size of value:"))
for i in range(n):
    a.append(int(input("Enter a number:")))
print("Given array is ",a)

a.sort()
print("Sorted array is ",a)

k=int(input("Enter a number to search a element :"))

l=0
h=n-1
print("\nBegining low value is ",a[l],"\nBegining high value is ",a[h])
while(l<=h):
    for i in range(l,h+1):
        print(a[i],end=" ")  #to see only which list we  want to see
    mid=(l+h)//2
    print("\nMid value is :",a[mid])
    if a[mid]==k :
        print("\nMid value ",a[mid]," is equal to search element",k)
        print("\nElement is found at postion is ",mid+1)
        break
    elif k<a[mid] :
        print("\nMid value ",a[mid]," is not equal to search element",k)
        print("check if the mid value is greater than or smaller than mid value ")
        print("mid value is greater than search element")
        print("So,change high value from ",a[h],"to",a[mid-1])
        h=mid-1
    else:
        print("\nMid value ",a[mid]," is not equal to search element",k)
        print("check if the mid value is greater than or smaller than mid value ")
        print("mid value is smaller than search element")
        print("So,change low value from ",a[l],"to",a[mid+1])
        l=mid+1
    if(l<=h):  # i make it for doing error while i give a search element as out of range 
        print("\nNew low value is ",a[l],"\n","New high value is ",a[h])
else:
     print("Element is not found at given array")
