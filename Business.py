class Account:
    def __init__(self,account_number,holder_name,balance,account_type,is_active):
        self.__account_number=account_number
        self.__holder_name=holder_name
        self.__balance=balance
        self.__account_type=account_type
        self.__is_active=is_active


    def get_account_number(self):
        return self.__account_number


    def get_holder_name(self):
        return self.__holder_name


    def get_balance(self):
        return self.__balance


    def get_is_active(self):
        return self.__is_active


    def get_account_type(self):
        return self.__account_type


    def deposit(self,money):
        self.__balance+=money
        print(self.__balance)

    def withdraw(self, money):
        if self.__balance < money:
            print(f"Cannot withdraw. Available balance: {self.__balance}")
        else:
            self.__balance -= money
            print(f"Withdraw successful. New balance: {self.__balance}")


    def close_account(self):
        self.__is_active=False


    def display(self):
        print(f"{self.__account_number} and {self.__holder_name} and "
              f"{self.__balance} and {self.__account_type} and "
              f"{self.__is_active}")
class BankManager:
    def __init__(self):
        self.accounts=[]


    def add_account(self,account_number,holder_name,balance,account_type,is_active):
        self.accounts.append(Account(account_number,holder_name,balance,account_type,is_active))


    def deposit_money(self,acc_no,amount):
        account_no=self.search_account(acc_no)
        if account_no is not None:
            self.accounts[account_no].deposit(amount)
        else:
            print("account not found")

    def search_account(self,acc_no):
        for account in range(len(self.accounts)):
            if self.accounts[account].get_account_number()==acc_no:
                return account
        return None


    def withdraw_amount(self,acc_no,amount):
        account_no = self.search_account(acc_no)
        if account_no is not None:
            self.accounts[account_no].withdraw(amount)
        else:
            print("account not found")

    def display_all_accounts(self):
        for account in self.accounts:
            account.display()


    def show_riches_account(self):
        total_balance=self.accounts[0]
        for i in range(1,len(self.accounts)):
            if total_balance.get_balance()<self.accounts[i].get_balance():
                total_balance=self.accounts[i]
        return total_balance







def main():
    manager=BankManager()
    while True:
        print(f"1. Add Account\n2. Deposit\n3. With draw\n4. Display all accounts\n"
              f"5. Search account\n6. Show riches account\n7. Exit\n")
        print("Enter the choice")
        choice=int(input())
        if choice==1:
            print("Enter the account details")
            account_number=int(input())
            holder_name=input()
            balance=int(input())
            account_type=input()
            is_active=True
            manager.add_account(account_number,holder_name,balance,account_type,is_active)


        elif choice==2:
            print("\nenter amount and account number")
            amount=int(input())
            acc_no=int(input())
            manager.deposit_money(acc_no,amount)


        elif choice==3:
            print("\nenter amount and account number")
            amount=int(input())
            acc_no=int(input())
            manager.withdraw_amount(acc_no,amount)

        elif choice==4:
            manager.display_all_accounts()

        elif choice==6:
            account=manager.show_riches_account()
            account.display()
        elif choice==5:
            print("\nenter account number")
            acc_no=int(input())
            account=manager.search_account(acc_no)
            if account is not None:

                manager.accounts[account].display()
            else:
                print("not")


        elif choice==7:
            break

        else:
            print("Enter the right choice")

if __name__=="__main__":
    main()






