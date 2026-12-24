# Initials from names using find()
name = input('Enter names separated by a space: ')
if len(name) == 0: # empty string
   print('Error, empty string')
else:
   initials = name[0]
   spacepos = name.find(' ')
   while spacepos != -1:
      if name[spacepos+1] != ' ':
         initials += name[spacepos+1]
      spacepos = name.find(' ', spacepos+1)
   print(initials)
