import json
import random
import string
from pathlib import Path


class Bank:
    database = 'ks.json'
    data=[]

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs.read())
        else:
            print(" no such file exist")
    except Exception as err:
        print(f"an exception occurred as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w')as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod 
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num= random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return ''.join(id)



    def CreateAccount(self):
        info = {
            "name": input("enter your name: "),
            "age": int(input("enter your age: ")),
            "email": input("enter your email: "),
            "pin" : int(input("enter your 4 number pin: ")),
            "account_number": Bank.__accountgenerate(),
            "balance": 0
        }

        if info['age'] < 18 or len(str(info['pin']))!=4:
            print("you cannot create an account")
        else:
            print("account created successfully")
            for i in info:
                print(f"{i}: {info[i]}")
            print("please note down your account number ")

            Bank.data.append(info)

            Bank.__update()

    def DepositMoney(self):
        accnum = input("enter your account number: ")
        pin = int(input("enter your pin: "))

        userdata = [i for i in Bank.data if i['account_number']==accnum and i['pin']==pin]
        if userdata == False:
            print("invalid account number or pin")
        else:
            amount = int(input("enter the amount to be deposited: "))
            if amount > 10000 or amount < 0:
                print("sorry the amount is to much you can deposit max 10000 at a time")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("amount deposited successfully")

                
    def WithdrawMoney(self):
        accnum = input("enter your account number: ")
        pin = int(input("enter your pin: "))

        userdata = [i for i in Bank.data if i['account_number'] == accnum and i['pin'] == pin]
        if userdata == False:
            print("invalid account number or pin")
        else:
            amount = int(input("enter the amount to be withdrawn: "))
            if userdata[0]['balance'] < amount:
                print("insufficient balance")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("amount withdrawn successfully")

    def ShowDetails(self): 
        accnum = input("enter your account number: ")
        pin = int(input("enter your pin: "))

        userdata = [i for i in Bank.data if i['account_number'] == accnum and i['pin'] == pin] 
        print("your details are:  \n\n")  
        for i in userdata[0]: 
            print(f"{i}: {userdata[0][i]}" )

    def UpdateDetails(self):
        accnum = input("enter your account number: ")
        pin = int(input("enter your pin: "))

        userdata = [i for i in Bank.data if i['account_number'] == accnum and i['pin'] == pin]
        if userdata == False:
            print("invalid account number or pin")
        else:
            print("you cannot change the age ,account number and balance")

            print("fill the details for chnage or leave it empty if no change ")
            newdata ={
                "name":input("enter your new name: ") ,
                "email": input("enter your new email: "),
                "pin" : input("enter your new 4 number pin: ")
            }
            if newdata['name'] =="":
                newdata['name'] = userdata[0]['name']
            if newdata['email'] =="":
                newdata['email'] = userdata[0]['email']
            if newdata['pin'] =="":
                newdata['pin'] = userdata[0]['pin']

                newdata['age'] = userdata[0]['age']
                newdata['account_number'] = userdata[0]['account_number']
                newdata['balance'] = userdata[0]['balance']

                if type(newdata['pin'])== str:
                    newdata['pin'] = int(newdata['pin'])

                for i in newdata:
                    if newdata[i] == userdata[0][i]:
                            continue
                    else:
                            userdata[0][i] = newdata[i]   

                Bank.__update()
                print("details updated successfully")
    
    def DeleteAccount(self):
        accnum = input("enter your account number: ")
        pin = int(input("enter your pin: "))

        userdata = [i for i in Bank.data if i['account_number'] == accnum and i['pin'] == pin]
        if userdata == False:
            print("invalid account number or pin")
        else:
            check = input("press y or n if you really want to delete your account: ")
            if check == 'n' or check == 'N':
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully")
                Bank.__update()               

user = Bank()


print("press 1 for creating an account")
print("press 2 for depositing money in the bank")
print("press 3 for withdrawing money from the bank")
print("press 4 for detsails")
print("press 5 for updating the details")
print("press 6 for deleting ypur account")

check=int(input("tell your response: "))

if check==1:
    user.CreateAccount()

if check==2:
    user.DepositMoney() 
if check==3:   
    user.WithdrawMoney()
if check==4:
    user.ShowDetails()
if check==5:
    user.UpdateDetails()
if check==6:
    user.DeleteAccount()