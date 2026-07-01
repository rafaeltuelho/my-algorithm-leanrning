def recursive_count(arr):
  if len(arr) == 0:
    return 0
  # arr.pop(0)
  return 1 + recursive_count(arr[1:])

arr1 = [1, 3, 9, 2, 5, 7, 8, 6, 0, 10] #10
print ('The count is: %s' % recursive_count(arr1))