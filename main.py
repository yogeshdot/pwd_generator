import random

print('WELCOME TO PASSWORD GENERATOR')
print('How many passwords do you want ?')

num=int(input())

length=int(input('What is the length of the password ?'))

chars='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*().,/?'

for pwd in range(num):
  password=''
  for c in range(length):
    password+=random.choice(chars)
  print(password)

        
