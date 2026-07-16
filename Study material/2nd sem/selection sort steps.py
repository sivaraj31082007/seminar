a=[]
n=int(input("Enter a size of array :"))
for i in range(n):
    a.append(int(input("Enter a number :")))

print("Given array is ",a,"\n")
for i in range(n-1):
    min=i
    print(min+1,"Iteration\n minimum no.",a[min])
    for j in range(i+1,n):
        print(a[min],"of minimum number is comparing with ",a[j])
        if a[min]>a[j]:
            min=j
            print("change minimum number ",a[min])

    if(min!=i):
        a[i],a[min]=a[min],a[i]
        print("(",a[min],",",a[i],")","swap","(",a[i],",",a[min],")")
    else:
        print("No swap")
    print(a,"\n")
    

print("Sorted array is",a)
