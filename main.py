import random

def create_arr(type): # "data", "big_data", or "random"
    if type == "data":
        with open('data.py', 'r') as file:
            return [int(line.strip()) for line in file if line.strip()]
    elif type == "big_data":
        with open('big_data.py', 'r') as file:
            return [int(line.strip()) for line in file if line.strip()]
    elif type == "random":
        random.seed()
        return [random.randint(1, 1000) for _ in range(100)]
    else:
        raise ValueError("Unknown array type")


def quicksort_with_count(a, left, right, pivot_rule="last", debug=False):
    """
    Sorts a[left:right] in-place using QuickSort and counts comparisons.
    pivot_rule: "first", "last", "median3", or "median3random"
    Counting rule (Algorithms Illuminated): for a subarray of length n, add (n-1).
    No comparisons are counted for choosing median-of-3.
    """
    global comparison_count

    # length of current subarray
    n = right - left
    if n <= 1:
        return

    # add (n-1) comparisons for this partition
    comparison_count += n - 1

    # choose pivot index according to rule
    p = choose_pivot_index(a, left, right, pivot_rule)

    # move pivot to the beginning (standard partition scheme)
    a[left], a[p] = a[p], a[left]
    pivot = a[left]

    # Lomuto-style partition using i as boundary of < pivot region
    i = left + 1
    j = left + 1
    while j < right:
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
        j += 1

    # place pivot between < and >= regions
    a[left], a[i - 1] = a[i - 1], a[left]
    pivot_final = i - 1

    if debug:
        print(f"pivot={pivot} | left segment={a[left:pivot_final]} | "
              f"right segment={a[pivot_final+1:right]} | comparisons+={n-1}")

    # recurse on left and right partitions
    quicksort_with_count(a, left, pivot_final, pivot_rule, debug)
    quicksort_with_count(a, pivot_final + 1, right, pivot_rule, debug)


def choose_pivot_index(a, left, right, pivot_rule):
    """
    Returns an index in [left, right) for the pivot.
    - "first": left
    - "last": right-1
    - "median3": median of (a[left], a[mid], a[right-1]) by value
      (no comparisons counted toward comparison_count for this choice)
    - "median3random": median of 3 randomly chosen elements by value
      (no comparisons counted toward comparison_count for this choice)
    """
    if pivot_rule == "first":
        return left
    elif pivot_rule == "last":
        return right - 1
    elif pivot_rule == "median3":
        mid = left + (right - left - 1) // 2
        # gather (value, index) triples
        candidates = [(a[left], left), (a[mid], mid), (a[right - 1], right - 1)]
        # sort by value and pick the median value's index
        candidates.sort(key=lambda t: t[0])
        return candidates[1][1]
    elif pivot_rule == "median3random":
        # choose 3 random indices from the range [left, right)
        if right - left < 3:
            # if less than 3 elements, just use all available indices
            indices = list(range(left, right))
        else:
            # randomly sample 3 indices without replacement
            indices = random.sample(range(left, right), 3)
        
        # gather (value, index) pairs for the 3 random elements
        candidates = [(a[i], i) for i in indices]
        # sort by value and pick the median value's index
        candidates.sort(key=lambda t: t[0])
        return candidates[1][1]
    else:
        raise ValueError("pivot_rule must be 'first', 'last', 'median3', or 'median3random'.")


def compare_pivot_rules(data, debug=False):
    """
    runs quicksort_with_count for each pivot rule and returns the comparison count for each.
    
    Args:
        data: The array to sort (will be copied for each test)
        debug: Whether to print debug information during sorting
    
    Returns:
        dict: A dictionary with pivot rule names as keys and comparison counts as values
    """
    pivot_rules = ["first", "last", "median3", "median3random"]
    results = {}
    
    for rule in pivot_rules:
        # Reset global counter and make a copy of the data
        global comparison_count
        comparison_count = 0
        work = data[:]
        
        # Sort with the current pivot rule
        quicksort_with_count(work, 0, len(work), pivot_rule=rule, debug=debug)
        
        # Store the result
        results[rule] = comparison_count
        
        if debug:
            print(f"Pivot rule '{rule}': {comparison_count} comparisons")
            print(f"Array is sorted: {work == sorted(work)}\n")
    
    return results

def main():
    arr = create_arr("random") # "data", "big_data", or "random"
    

    print("="*75 + "\nNUMBER OF COMPARISONS IN QUICKSORT WITH DIFFERENT PIVOT RULES\n" + "="*75)
    pivot_results = compare_pivot_rules(arr, debug=False)
    for rule, count in pivot_results.items():
        print(f"{rule:15}: {count:,} comparisons")


if __name__ == "__main__":
    main()
