import random
import math

def binary_search(list, item):
	low = 0
	high = len(list)-1
	steps=0	
	while low <= high:
		mid = int((low + high) / 2) #find the middle position on the list
		guess = list[mid]
		steps += 1
		
		if guess == item: #if the guess is exactly the item I'm searching for
			print('Took %s steps to find item "%s" in this list.' % (steps, item))
			return mid
		if guess > item:
			high = mid - 1 #ignore the second half of the list as the item is lower than our guess
		else:
		  low = mid + 1 #ignore the first half of the list

	print('%s was not found in the current list!' % item)
	
	return None #item is not present in the list

def recursive_binary_search(list, item):
  return nil


# console.clear()
list_size = input('Enter the number of elements for your list: ')
log_steps = math.log2(int(list_size))
low_range = 0;
high_range = 1_000;
search_list = []

for _ in range(int(list_size)):
	search_list.append(random.randint(low_range, high_range));

print('\n------')
print('List generated: \n%s' % search_list)
search_list.sort();
print('\n------')
print('List after sorting: \n%s' % search_list)
print('\n------')
print('Max # steps to find this item in the list is %d' % log_steps)

search_item = int(input('\n\nEnter a number to find between %d and %d: ' % (low_range, high_range)))

print('\titem found at position #%s' % binary_search(search_list, search_item))
#print(binary_search(my_list, -1))
#print(binary_search(my_list, 9))
