def recursive_sum(arr):
  if len(arr) == 0:
    return 0
  return arr.pop(0) + recursive_sum(arr)

arr1 = [1, 3, 9, 2, 5, 7, 8, 6, 0] #41
print ('The sum is: %s' % recursive_sum(arr1))