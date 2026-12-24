# Use split() to determine product ID, count, and price
line = input('Enter product ID, count, and price (separated by commas): ')
fields = line.split(',')
if len(fields) != 3:
   print('Error, 3 fields required')
else:
   productid = fields[0]
   count = int(fields[1])
   price = float(fields[2])
   print('Product:', productid)
   print('Count:  ', count)
   print('Price:  ', price)
