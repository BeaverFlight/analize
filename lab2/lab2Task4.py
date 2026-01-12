names = input().split()
n = int(input())

money = {name: 0. for name in names}

s = 0

for i in range (n):
    b = input().split()
    money[b[0]] += float(b[1])
    s += float(b[1])
print(s)
s = s / len(names)

arr = []

for name in names:
    arr.append([money[name] - s, name])


arr.sort(key= lambda x: x[0], reverse=True)

left = 0
right = len(arr) - 1

trans = []

while right != left:
    if arr[left][0] > 0:
        if arr[right][0] < 0:
            if arr[left][0] >= abs(arr[right][0]):
                arr[left][0] += arr[right][0]
                trans.append([arr[right][1], arr[left][1], abs(arr[right][0])])
                arr[right][0] = 0
                right -= 1
            else:
                arr[right][0] += arr[left][0]
                trans.append([arr[right][1], arr[left][1], abs(arr[left][0])])
                arr[left][0] = 0
                left += 1
        else:
            right -= 1
    else:
        left += 1


print(len(trans))
for i in trans:
    print(i[0], i[1], round(i[2], 2))

