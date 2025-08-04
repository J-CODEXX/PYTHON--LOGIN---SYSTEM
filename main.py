import auth_system
print('''\n        1. Create a new account
        2. Login to an existing account
        3. Exit''')
while True:
    n = int(input('ENTER AN OPERATION (1-3): ').strip())

    if n == 1:
      auth_system.create()
    elif n == 2:
        auth_system.login()
    elif n == 3:
        break
    else:
        print('choose a number from 1 -3')

