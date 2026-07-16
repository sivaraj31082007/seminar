a=[]
n=int(input("Enter a size of value:"))
for i in range(n):
    a.append(int(input("Enter a number:")))
print("Unsorted array is ",a)

for i in range(1,n):
    j=i

    while j>0 and a[j-1]>a[j]:
        a[j-1],a[j]=a[j],a[j-1]
        j-=1

print("Sorted array is",a)
