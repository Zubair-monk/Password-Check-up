
print('this is a password check up project. the rules are the following:')
print('1. The password must contain at least 8 characters or more.')
print('2. The password must contain at least one numerical value as well as 1 alphabetic values.')
print('3. The password must contain at least contain 1 or more symbols')
print('4. any common names used in password will not be accepted ')
print('5. The password must contain at 1 upper case letter')
print('6. The password must contain at least 1 lower case letter')

common_names_males = ['james','john','robert','michael','david','william','richard','joseph','thomas','charles','daniel','matthew','anthony','christoper','josh']

common_names_females = ['susan','rosie','amanda','annie','sally','mandy','margarot','maggie','elena']

print('males common names:',common_names_males)

print('female common names:' ,common_names_females)

while True:
    password = input('please enter a password: ')
    if len(password) < 8:
       print('the password must contain at least 8 characters or more')

    elif not any(char.isdigit() for char in password):
         print('the password must contain at least one numerical value as well')

    elif not any(char.isalpha() for char in password):
        print('the password must contain at least one alphabetic value as well')

    elif not any(char in '!@#$%^&*()_+-=/?><,."£' for char in password):
        print('the password must contain at least one symbol')

    elif any(name in password.lower() for name in common_names_males):
        print('the password must not contain the common names listed in common_names_males')

    elif any(name in password.lower() for name in common_names_females):
         print('the password must not contain any common names listed in common_names_females')

    elif not any(char.isupper() for char in password):
        print('the password must contain at least one uppercase letter')

    elif not any(char.islower() for char in password):
        print('the password must contain at least one lowercase letter')

    else:
        print('the password is accepted and strong')
        break










