#a simple login page
names=[]
emails=[]
passwords=[]
    
print('='*50)



def correct_name(name):
    if name.isdigit():
        print('Name should not be in numbers!')
        return False
    
    if name != name.capitalize():
        print('Capitalize your name!')
        return False
    return True
#correct_name(name)



def correct_email(email):
   if email.endswith("@gmail.com"):
    return True
   else:
    print('Wrong email format!') 
    email=email.lower()
    
#correct_email(email)


def correct_password(password):
    if len(password)<8:
       print('Password should be more than 8 letters')
       return False
    return True
    
       
    
    
while True:
    name=input('Enter your name:')
    email=input('Enter your mail:')
    password=input('Create your password:')
    names.append(name)
    emails.append(email)
    passwords.append(password)
    def login(name,email,password):
        if correct_email(email) and correct_name(name) and correct_password(password):
            names.append(name)
            emails.append(email)
            passwords.append(password)
            print('WELCOME')
        else:
            print('Error')
    login(name,email,password)
else:
   print('Please Enter inputs!')
   print('='*50)

