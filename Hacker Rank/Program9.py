## Find the Runner-Up Score!

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    
    largest = max(arr)
    result = []
    t = len(arr)
    
    for i in range(t):
        if arr[i] < largest:
            result.append(arr[i])
            
    print (max(result))
