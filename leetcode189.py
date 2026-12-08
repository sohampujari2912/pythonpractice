'''arr=[]
tempArr=[]
for i in range(r):
    tempArr.append(arr[1])
for i in range(0,len(arr)-r,1):

    arr[i]=arr[i+r])     
'''
#duplicate zeros
def shift_right( arr : list[int], k : int = 1):
    for i in range(len(arr) - 1, k - 1, -1):
        arr[i] = arr[i - k]

    for i in range(k):
        arr[i] = 0
    return arr

def duplicate_zeroes(arr):
    print("array         : ", arr)
    ptr = 0
    while ptr < len(arr):
        if arr[ptr] == 0:
            arr = arr[:ptr] + shift_right(arr[ptr:])
            ptr += 1
        ptr +=1
    print("modified array: ", arr)


duplicate_zeroes([1,2,0,3,4,0,5,0,9])