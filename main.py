#supposed to be a password manager
import pick as pick


def main_menu():
    title = '---Password Manager---\nWhat would you like to do?'
    options = [
        'Check Passwords',
        'Add Passwords',
        'Change Passwords',
        'Exit']
    option, index = pick.pick(options, title, indicator='=>', default_index=0)
    return index


def make_password():
    print('Please make a passkey to access all your passwords first')
    password = str(input('>'))
    return password


def load_passwords():
    websites = []
    passwords = []
    with open('Projects folder/Password manager/passwords.txt', 'r') as file:
        for line in file:
            parts = line.strip().split('|')
            websites.append(parts[0])
            passwords.append(parts[1])
        
    return websites,passwords     

def guess():
    print('Please enter the passkey aka master password.')
    guessed = str(input('>'))
    return guessed
def authorization():
    tries = []
    didhomiepass = None
    with open('Projects folder/Password manager/authorization.txt','r') as file:
        actual_passkey = file.read()


    while len(tries) < 3:
        guessed = guess()
        if guessed != actual_passkey:
            print(f'Wrong passkey,you have {2-len(tries)} tries left')
            tries.append('L')
        else:
            print('Correct pass key.')
            return True

    if len(tries) == 3:
        if didhomiepass == None:
            print('You have no more tries left.Goodbye.')
            quit()  


def check_passwords():
    websites,passwords = load_passwords()
    title = '---Password Manager---\nChoose a website to see the password' 
    option,index = pick.pick(websites,title,indicator='=>',default_index=0)
    if authorization() == True:
        print(f'The password to {websites[index] }is:')
        print(passwords[index])
        quit()


def add_passwords():
    print('Please enter the url of the website.')
    url = str(input('>'))
    print(f'Please enter the password for this url:{url}')
    password = str(input('>'))

    with open('Projects folder/Password manager/passwords.txt', 'a') as file:
        file.write(f'{url}|{password}\n')
        quit()


def change_passwords():
    websites,passwords = load_passwords()
    web_options = []
    for i in websites:
        web_options.append(f'{websites}|{passwords}')
    if authorization() == True:
        title = '---Password Manager---'
        options,findex = pick.pick(web_options,title,indicator='=>',default_index=0)
        title = '---Password Manager'
        options = [
            'Url',
            'Password'
        ]    
        options,index = pick.pick(options,title,indicator='=>',default_index=0)
        if index == 0:
            print(f'The current Url is:{websites[findex]}')
            print('What would you like to change it to?:')
            new_url = input('>').strip()
            with open('Projects folder/Password manager/passwords.txt', 'r')as file:
                lines = file.readlines()
                lines[findex] = f'{new_url}|{passwords[findex]}'
            with open('Projects folder/Password manager/passwords.txt', 'w')as file:
                file.writelines(lines)
        else:
            print(f'The current password of the url:{websites[findex]} is:{passwords[findex]}')
            print('What would you like to change it to?:')
            new_pass = input('>').strip()
            with open('Projects folder/Password manager/passwords.txt', 'r')as file:
                lines = file.readlines()
                lines[findex] = f'{websites[findex]}|{new_pass}'
            with open('Projects folder/Password manager/passwords.txt', 'w')as file:
                file.writelines(lines)
            


                
                
            
        
def main():
    try:
        with open('Projects folder/Password manager/authorization.txt','r') as firstauth:
            stripped = firstauth.read().strip()
    except FileNotFoundError:
            stripped = None
    if not stripped:
        passkey = make_password()
        with open('Projects folder/Password manager/authorization.txt', 'w') as skebob:
            skebob.write(f'{passkey}')
            pass
    else:
        pass
    chosen_action = main_menu()
    if chosen_action == 0:
        check_passwords()
    elif chosen_action == 1:
        add_passwords()
    elif chosen_action == 2:
        change_passwords()
    else:
        exit()
    
main()



    


        

    