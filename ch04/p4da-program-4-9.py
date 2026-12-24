# Using for repetition, generate table of
# annual CD balances and interest

# get input parameters for the CD
initial = int(input('Initial investment ($): '))
years = int(input('Number of years: '))
interestRate = float(input('Interest rate (%): '))

# set up variables used in the loop
balance = initial
interestRateDecimal = interestRate / 100

print('\nyear', '   start', 'interest', '     end') # header for table

# for each year, calculate and display balances and interest earned
for year in range(1, years+1):
    interestEarned = int(balance * interestRateDecimal) # round down
    end = balance + interestEarned
    
    print(f'{year:4d} {balance:8,d} {interestEarned:8,d} {end:8,d}')
    
    balance = end # roll over balance from year end to next year start
