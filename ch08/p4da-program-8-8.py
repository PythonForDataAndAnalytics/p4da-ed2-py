# Password checking – using any() and map()
password = input('Enter a password: ')
if len(password) < 8:
   print('Password must be at least 8 characters')
else:
   if not any(map(str.isdigit, password)):
      print('Password must contain at least 1 digit')
   else:
      print('Password valid')
