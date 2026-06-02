import json 
import random 
import string
from pathlib import Path
import sys

class Bank:
    database = "database.json"
    data = []

    if Path(database).exists():
        with open(database) as fs:
            data = json.loads(fs.read())
    

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data)) # type: ignore

    @classmethod
    def _accountgenerator(cls):
        alpha = random.choices(string.ascii_letters, k =8)
        num = random.choices(string.digits, k = 4)

        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)
    

    def create_user(self):
        info = {     # type: ignore
            "name":input("tell user name :- "),
            "age": int(input("tell user Age :- ")),
            "email":input("Tell user Email :- "),
            "AccountNo.": Bank._accountgenerator(),
            "pin": int(input("tell user pin :- ")),
            "balance": 0
        }

        if info['age'] < 12 or len(str(info["pin"])) != 4: # type: ignore
            print("sorry cannot create account")
        
        else:
            Bank.data.append(info) # type: ignore
            Bank.__update()

    def deposit_money(self):
        accon = input("tell your account number :- ")
        pin = int(input("tell your pin :- "))

        userdata = [i for i in Bank.data if i["AccountNo."] == accon and i["pin"]== pin] # type: ignore

        if userdata == False: # type: ignore
            print("sorry no such user exist")
        else:
            [amount] = int(input("mony :- ")) # type: ignore
            userdata[0]['balance'] += [amount]
            Bank.__update()
            print("balance added successfully")

    def withdraw_money(self):
        accon = input("tell your account number :- ")
        pin = int(input("tell your pin :- "))

        userdata = [i for i in Bank.data if i["AccountNo."] == accon and i["pin"]== pin] # type: ignore

        if userdata == False: # type: ignore
            print("sorry no such user exist")
        else:
            [amount] = int(input("mony :- ")) # type: ignore
            if [amount] > userdata [0]['balance']:
                print('insufficient balance')
            else:
                userdata[0]['balance'] -= [amount]
                Bank.__update()
                print("balance withdrawn successfully")

    def show_details(self):
        accno = input("tell your account no :-")
        pin = int(input("tell your pin :- "))

        userdata = [i for i in Bank.data if i['AccountNo.'] == accno and i['pin'] == pin] # type: ignore

        if not userdata:
            print('no data found !')
        else:
            for i in userdata[0]: # type: ignore
                print(f"{i} - {userdata[0][i]}")

    def update_details(self):
        accno = input("tell your account no :-") # type: ignore
        pin = int(input("tell your pin :- ")) # type: ignore

        userdata = [i for i in Bank.data if i['AccountNo.'] == accno and i['pin'] == pin] # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

        if not userdata:
            print('no user found')
        else:
            print("you cannot change bankbalance account number and")

            newdata = { 
                "name" : input("tell your new name or press enter to skip"),
                "email": input("tell your mail or press enter to skip"),
                "pin" : input("tell your pin or press to skip:-"),
            }
            
            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']
            if newdata['email'] == "":
                newdata['email'] = userdata[0]['email']
            if newdata['pin'] == "":
                newdata['pin'] = userdata[0]['pin']

            for i in userdata[0]: # type: ignore
                if i in newdata and i != "pin":
                    userdata[0][i] = newdata[i]
                elif i == "pin":
                    userdata[0][i] = int(newdata[i])
                
    def delete_details(self):
        accno = input("tell your account no :-")
        pin = int(input("tell your pin :- "))

        userdata = [i for i in Bank.data if i['AccountNo.'] == accno and i['pin'] == pin] # type: ignore

        if not userdata:
            print('no such user')
        else:            
            print("Are you sure you want to delete")
            check = input('press y (yes) or n (no) :')
            if check == 'y':
                index = Bank.data.index(userdata[0]) # type: ignore
                Bank.data.pop(index) # type: ignore

                Bank.__update()
            



bank = Bank()

print("press 1 for creating an account")
print("press 2 for depositing money ")
print("press 3 for withdrawing money ")
print("press 4 for details of a user ")
print("press 5 updating users details ")
print("press 6 for deleting user")
print("press 0 for exit")

res = int(input("tell your response :- "))

if res == 1:
    bank.create_user()
elif res == 2:
    bank.deposit_money()
elif res == 3:
    bank.withdraw_money()
elif res == 4:
    bank.show_details()
elif res == 5:
    bank.update_details()
elif res == 6:
    bank.delete_details()
elif res == 0:
    sys.exit()
else:
    print(" invalid input try again ")
