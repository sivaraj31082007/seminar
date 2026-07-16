def partition(a,l,h):
    privot=a[l]
    i=l
    j=h
    while i<j:
        while(i<=h && a[i]<=privot):
            i+=1
        while(j>=l && a[j]>=privot):
            j-=1
        if(i<j):
            a[i],a[j]=a[j],a[i]
    a[j],a[l]=a[l],a[j]
    
