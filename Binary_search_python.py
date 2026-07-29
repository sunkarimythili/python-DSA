arr=[10,20,30,40,50,60,70]
key=int(input("Enter Element To Search: "))
low=0
high=len(arr)-1
while low<=high:
    mid=high+low//2
    if key==arr[mid]:
        print("key is found",mid)
        break
    elif key<arr[mid]:
        high=mid-1
    else:
        low=mid+1
else:
    print("Not Found")
