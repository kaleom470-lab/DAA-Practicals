
n = int(input("Enter number of elements: "))

arr = []

print("Enter elements in sorted order:")

for i in range(n):
    arr.append(int(input()))

key = int(input("Enter element to search: "))

low = 0
high = n - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == key:
        print("Element found at position", mid + 1)
        found = True
        break

    elif key < arr[mid]:
        high = mid - 1

    else:
        low = mid + 1

if not found:
    print("Element not found")
