import matplotlib.pyplot as plt 
import matplotlib.animation as animation

arr = [5,1,4,2,8]

fig, ax = plt.subplots()
bars = ax.bar(range(len(arr)), arr)

ax.set_ylim(0, max(arr) + 1)

def update(frame):
    i, j = frame

    if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]

    for bar, val in zip(bars, arr):
        bar.set_height(val)

frames = []
n = len(arr)
for i in range(n):
    for j in range(0, n - i - 1):
        frames.append((i, j))

ani = animation.FuncAnimation(
    fig,
    update,
    frames=frames,
    interval=400,
    repeat=False
)



plt.show()