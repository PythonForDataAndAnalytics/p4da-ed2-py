# Determine phone number parts using string slicing
phone = input('Enter phone number as (xxx) yyy-zzzz : ')
areacode = phone[1:4]
prefix = phone[6:9]
suffix = phone[10:]
print('Area Code:', areacode)
print('Prefix:   ', prefix)
print('Suffix:   ', suffix)
