a=[]
n=int(input("Enter a size of value:"))
for i in range(n):
    a.append(int(input("Enter a number:")))
print("Unsorted array is ",a)

for i in range(1,n):
    j=i
    print("\nkey value is ",a[j])
    
    while j>0 and a[j-1]>a[j]:
        
        print(a[j],"is compare with ",a[j-1])
        
        a[j-1],a[j]=a[j],a[j-1]
        print(a[j-1],a[j],"swap it",a[j],a[j-1])
        j-=1
        print("change comparing value ",a[j])
        print(a)
        
    if i>n-1:
        print("changing key now",a[i+1])
print("\nSorted array is ",a)
