T = int(input())

for i in range(T):
    n = int(input())
    block = list(map(int, input().split()))

    left = 0
    right = n - 1

    last_cube = float('inf')

    while left <= right:
        if block[left] >= block[right] and block[left] <= last_cube:
            last_cube = block[left]
            left += 1

        elif block[right] <= last_cube:
            last_cube = block[right]
            right -= 1

        elif block[left] <= last_cube:
            last_cube = block[left]
            left += 1

        else:
            break

    if left > right:
        print("Yes")
    else:
        print("No")
