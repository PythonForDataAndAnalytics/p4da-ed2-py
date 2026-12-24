# email validation
email = input('Enter email address: ')
if '@' not in email:
   print('missing @')
else:
   dotpos = email.rfind('.')
   if dotpos == -1 or dotpos < email.find('@'):
      print('missing . after @')
   else:
      print('ok')
