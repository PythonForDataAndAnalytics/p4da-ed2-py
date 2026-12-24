# Using while repetition and a bool loop control variable,
# calculate BMIs for a height and different weights

height = float(input('Enter height (inches): '))
anotherWeight = True # this is the loop control variable

while anotherWeight:

   weight = float(input('\nEnter weight (pounds): '))

   bmi = weight / height**2 * 703
   print('BMI = ', round(bmi, 1))
    
   reply = input('Enter another weight (y/n)? ')
   anotherWeight = (reply == 'y')
