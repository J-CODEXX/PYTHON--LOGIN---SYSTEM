import json,os,hashlib
def hashl(password):
    return hashlib.sha256(password.encode()).hexdigest()
def load():
    if not os.path.exists("users.json"):
        return {}
    with open("users.json", "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def create():
        users = load()
        name = input('ENTER A USERNAME FOR YOUR ACCOUNT: ')
        if name in users:
            print('username already exists')
        else:
           pas = input('ENTER A PASSWORD: ')
           hashpas = hashl(pas)
           users[name] = hashpas
        with open("users.json", "w") as f:
         json.dump(users,f)
def login():
    with open("users.json", "r") as f:
        users = json.load(f)
        name = input('enter the username')
        pas = input('enter password')
        has = hashl(pas)

        if name in users and users[name] == has:
            print('login')
        else:
            print('failed')



