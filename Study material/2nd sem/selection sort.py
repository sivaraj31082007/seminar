a=[]

n=int(input("Enter a size of array :"))
for i in range(n):
    a.append(int(input("Enter a number :")))
    
for i in range(n-1):
    min=i
    
    for j in range(i+1,n):
        
        if a[min]>a[j]:
            min=j

    if(min!=i):
        a[i],a[min]=a[min],a[i]
    
print("Sorted array is",a)
