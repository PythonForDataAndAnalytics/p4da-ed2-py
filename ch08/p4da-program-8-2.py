# Initials from first and last names using find()
name = input('Enter first and last names separated by a space: ')
spacepos = name.find(' ')
if spacepos == -1:
   print('Error, space not found')
elif name.count(' ') > 1:
   print('Error, too many spaces')
else:
   initials = name[0] + name[spacepos+1]
   print(initials)
