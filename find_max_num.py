
def find_max(arr):
  if len(arr) == 0:
    return 0
  max_num = arr[0]
  for i in range(1, len(arr)):
    if arr[i] > max_num:
      max_num = arr[i]
  return max_num
  

arr1 = [1, 4, 9, 2, 5, 457, 8, 6, 0] #3456
print ('The max num is: %s' % find_max(arr1))