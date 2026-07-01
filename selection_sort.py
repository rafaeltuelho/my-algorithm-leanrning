def find_smallest(arr):
  smallest = arr[0]
  smallest_index = 0;
  for i in range(1, len(arr)):
    if arr[i] < smallest:
      smallest = arr[i]
      smallest_index = i;
  return smallest_index

def selection_sort(arr):
  new_arr = []
  for i in range(len(arr)):
    smallest_index = find_smallest(arr)
    print('smallest index is %s' % smallest_index)
    new_arr.append(arr.pop(smallest_index))
  return new_arr

arr1 = [7, 3, 10, 43, 11, 40, 2]
# print('Smallest is at index: %s' % find_smallest(arr1))
print('Sorted Array: %s' % selection_sort(arr1))