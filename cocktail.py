

def cocktail_sort_verbose(arr):

    n = len(arr)
    if n <= 1:
        print("data terlalu dikit/pendek, tidak ada yang perlu diurutkan.")
        return arr

    left = 0
    right = n - 1
    pass_no = 1

    print(f"data : {arr}\n")

    while left < right:
        swapped = False
        print(f"Pass {pass_no} - dari kanan ke kiri (index {right} ke {left}):")
        for i in range(right - 1, left - 1, -1):
            print(f"  bandingkan data[{i}]={arr[i]} dan data[{i+1}]={arr[i+1]}", end='')
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
                print(f" -> tertukar -> {arr}")
            else:
                print(" -> tidak tertukar")
        left += 1

        if not swapped:
            print("tidak ada tukar pada pass mundur, data sudah terurut.")
            break

        swapped = False
        print(f"\nPass {pass_no} - dari kiri ke kanan (index {left-1} ke {right}):")
        for i in range(left - 1, right):
            print(f"  bandingkan data[{i}]={arr[i]} dan data[{i+1}]={arr[i+1]}", end='')
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
                print(f" -> tertukar -> {arr}")
            else:
                print(" -> tidak tertukar")
        right -= 1

        if not swapped:
            print("tidak ada tukar pada pass maju, data sudah terurut.")
            break

        print("\nstatus sementara:", arr, "\n")
        pass_no += 1

    print(f"\nselesai. Hasil akhir: {arr}")
    return arr


if __name__ == '__main__':
    data = [5, 1, 4, 3, 2, 8]
    cocktail_sort_verbose(data)
