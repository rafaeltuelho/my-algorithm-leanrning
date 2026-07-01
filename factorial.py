def fact(x):
  if x == 1:
    return x
  else:
    return x * fact(x - 1)

x = int(input('Enter a integer number: '))
print( 'Factorial of %s is %s' % (x, fact(x)) )