# Read data from data.py and put it into an array called arr
arr = []
with open('data.py', 'r') as file:
    for line in file:
        line = line.strip()
        if line:  # Skip empty lines
            arr.append(int(line))


comparison_count = 0


def quicksort(array):
    """
    QuickSort using last element as pivot.
    Returns a sorted copy of the array.
    """
    global comparison_count

    n = len(array)
    if n <= 1:
        return array

    # add (n-1) comparisons for this call
    comparison_count += n - 1

    # choose pivot = last element
    pivot = array[-1]

    # partition into two arrays
    left = []
    right = []
    for element in array[:-1]:
        if element < pivot:
            left.append(element)
        else:
            right.append(element)

    # recurse
    sorted_left = quicksort(left)
    sorted_right = quicksort(right)

    return sorted_left + [pivot] + sorted_right


# Sort and count
sorted_arr = quicksort(arr)

print(sorted_arr)
print(f"\nNumber of comparisons: {comparison_count}")
