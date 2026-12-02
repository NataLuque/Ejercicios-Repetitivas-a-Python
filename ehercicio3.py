'''
num = 1234567
print(f"{num:,}")

print(f"{num: ,}".replace(',','.'))
'''
'''
x = 0.1234
print(f"{x:.2%}")
'''
'''
texto = "Python"
print(texto[::-1])

nums = [1,2,3,4,5]
print(nums[::-1])

nums = [1, 2, 3, 4, 5]
print(nums[::2])
'''
'''
texto = "Python"
for i in texto[::-1]:
    print(i) 

for i in texto[::2]:
    print(i)
'''

for i in range(5, 0, -1):
    print(i)
