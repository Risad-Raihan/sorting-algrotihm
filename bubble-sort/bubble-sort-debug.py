def bubble_sort_debug(arr):
    n = len(arr)

    for i in range(n):
        print(f"\n pass {i+1}")
        print("Start:", arr)                                #print here

        for j in range(0, n - i -1):
            print(f"    Compare arr[{j}] = {arr[j]} and arr[{j+1}] = {arr[j+1]}")       #print here

            if arr[j] > arr[j+1]:
                print("    Swap!")                          #print here
                arr[j], arr[j+1] = arr[j+1], arr[j]         #print here: very important to understand

            else:
                print(f"    No Swap")

            print("    Currnet:", arr)

        print(f"end of pass {i+1}:", arr)

    return arr 

data = [5, 1, 4, 2, 8]
bubble_sort_debug(data)