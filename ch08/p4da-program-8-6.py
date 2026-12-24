# Clean price
price = input('Enter price: ')
priceClean = price.replace(' ','').replace('$','').replace(',','')
priceNum = float(priceClean)
print(priceNum)
