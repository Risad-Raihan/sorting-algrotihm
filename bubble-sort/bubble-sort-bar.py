import time 

def visualize(arr):
    for x in arr:
        print("█" * x)
    print("-" * 20)

def bubble_sort_visual(arr):
    n= len(arr)

    for i in range (n):
        for j in range(0, n - i - 1):
            visualize(arr)
            time.sleep(0.4)

            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    visualize(arr)

data = [5, 1, 4, 2, 8]
bubble_sort_visual(data)    