userInput = input('Please enter a number: ')
try:
   value = float(userInput)
   print('Your value was', value)
except:
   print('Error: non-numeric value entered')
finally:
   print('Program ends')