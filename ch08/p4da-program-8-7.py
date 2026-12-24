# Password checking
password = input('Enter a password: ')
if len(password) < 8:
   print('Password must be at least 8 characters')
else:
   hasDigit = False
   for c in password:
      if c.isdigit():
         hasDigit = True
   if not hasDigit:
      print('Password must contain at least 1 digit')
   else:
      print('Password valid')
