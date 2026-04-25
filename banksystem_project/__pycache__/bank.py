import json
import random
import string
from pathlib import Path


class Bank:
    database = "database.json"

    def __init__(self):
        if Path(self.database).exists():
            with open(self.database, "r") as f:
                self.data = json.load(f)
        else:
            self.data = []

    def __save(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    def __generate_account(self):
        return "".join(random.choices(string.ascii_uppercase + string.digits, k=10))

    def create_account(self, name, age, email, pin):
        if age < 18 or len(str(pin)) != 4:
            return False, "Age must be 18+ and PIN must be 4 digits"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "account_number": self.__generate_account(),
            "balance": 0
        }

        self.data.append(account)
        self.__save()
        return True, account

    def authenticate(self, acc, pin):
        for user in self.data:
            if user["account_number"] == acc and user["pin"] == pin:
                return user
        return None

    def deposit(self, user, amount):
        if amount <= 0 or amount > 10000:
            return False
        user["balance"] += amount
        self.__save()
        return True

    def withdraw(self, user, amount):
        if amount <= 0 or amount > user["balance"]:
            return False
        user["balance"] -= amount
        self.__save()
        return True

    def delete_account(self, user):
        for u in self.data:
            if u["account_number"] == user["account_number"]:
                self.data.remove(u)
                print("Account deleted successfully")
                return

        print("Account not found")