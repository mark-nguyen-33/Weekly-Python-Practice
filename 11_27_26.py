# Problem: Write a function merge_intervals(intervals) that takes a list of (start, end) tuples 
# and merges all overlapping intervals. Return the merged intervals as a list of tuples, sorted by start. 
# Intervals that touch (one ends exactly where the next starts) count as overlapping.

def merge_intervals(intervals : list[tuple[int, int]]) -> list[tuple[int, int]]:
    def is_inside_interval(num : int, interval : tuple[int,int]) -> bool:
        start = interval[0]
        end = interval[1]
        if num >= start and num <= end: return True
        return False
    def intervals_overlap(first_interval : tuple[int,int], second_interval : tuple[int,int]) -> bool:
        start_1 = first_interval[0]
        end_1 = first_interval[1]
        start_2 = second_interval[0]
        end_2 = second_interval[1]
        if is_inside_interval(start_1, second_interval) or is_inside_interval(end_1, second_interval): return True
        if is_inside_interval(start_2, first_interval) or is_inside_interval(end_2, first_interval): return True
        return False
    def merge(first_interval : tuple[int,int], second_interval : tuple[int,int]) -> tuple[int,int]:
        bounds = [first_interval[0], first_interval[1], second_interval[0], second_interval[1]]
        return (min(bounds), max(bounds))
    
    def merge_into_list(new_interval : tuple[int,int], interval_list : list[tuple[int,int]]):
        list_length = len(interval_list)
        for i in range(list_length):
            current_interval = interval_list[i]
            if intervals_overlap(new_interval, current_interval): 
                interval_list.remove(current_interval)
                merged_interval = merge(current_interval, new_interval)
                merge_into_list(merged_interval, interval_list)
                return
        interval_list.append(new_interval)

    def sort_key(interval : tuple[int, int]) -> int:
        return interval[0]
    
    output : list[tuple[int,int]] = []
    for interval in intervals:
        merge_into_list(interval, output)
    output.sort(key=sort_key)
    return output

def total_covered(intervals : list[tuple[int,int]]) -> int:
    merged_list = merge_intervals(intervals)
    sum : int = 0
    for interval in merged_list:
        sum += interval[1] - interval[0]
    return sum

print("Spec examples")
print(merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]), "expected [(1, 6), (8, 10), (15, 18)]")
print(merge_intervals([(1, 4), (4, 5)]), "expected [(1, 5)]")
print(merge_intervals([(1, 4), (2, 3)]), "expected [(1, 4)]")
print(merge_intervals([(8, 10), (1, 3), (2, 6)]), "expected [(1, 6), (8, 10)]")
print(merge_intervals([]), "expected []")

print("Edge cases")
print(merge_intervals([(5, 6)]), "expected [(5, 6)]")
print(merge_intervals([(1, 2), (3, 4)]), "expected [(1, 2), (3, 4)]")
print(merge_intervals([(1, 10), (2, 3), (4, 5), (6, 7)]), "expected [(1, 10)]")
print(merge_intervals([(2, 3), (4, 5), (6, 7), (8, 9), (1, 10)]), "expected [(1, 10)]")
print(merge_intervals([(-5, -2), (-3, 1)]), "expected [(-5, 1)]")
print(merge_intervals([(1, 4), (0, 0)]), "expected [(0, 0), (1, 4)]")
print(merge_intervals([(1, 5), (1, 5)]), "expected [(1, 5)]")

print("Original list is unchanged")
original = [(8, 10), (1, 3), (2, 6)]
merge_intervals(original)
print(original, "expected [(8, 10), (1, 3), (2, 6)]")

print("Bonus: total_covered")
print(total_covered([(1, 3), (2, 6), (8, 10), (15, 18)]), "expected 10")
print(total_covered([(1, 3), (2, 6), (8, 10)]), "expected 7")
print(total_covered([]), "expected 0")
print(total_covered([(1, 4), (4, 5)]), "expected 4")
print(total_covered([(1, 2), (3, 4)]), "expected 2")