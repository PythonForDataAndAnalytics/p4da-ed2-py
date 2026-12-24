userInput = input('Please enter a number: ')
try:
   value = float(userInput)
   print('Your value was', value)
except ValueError:
   print('Error: non-numeric value entered')
except Exception as err:
   print('Error:', err)