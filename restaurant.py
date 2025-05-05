tables = dict()

for a in range(20):
    tables[a] = 0
    
def add_account():
    table_no = int(input("Table No : "))
    balance = tables[table_no]
    fee_added = float(input("Fee be to added : "))
    current_balance = balance + fee_added
    tables[table_no] = current_balance
    print("Your transaction is completed.")
    
    
def pay_account():
    table_no = int(input("Table No :"))
    balance = tables[table_no]
    print("Account {} for table {}".format(balance,table_no))
    tables[table_no] = 0
    print("Account payed")

def file_control(file_name):
    try:
        file = open(file_name,"r",encoding="utf-8")
        data = file.read()
        data = data.split("\n")
        data.pop()
        file.close()
        for a in enumerate(data):
            tables[a[0]] = float(a[1])
    except FileNotFoundError:
        file = open(file_name,"w",encoding="utf-8")
        file.close()
        print("Created file")
        
def update_file(file_name):
    file = open(file_name,"w",encoding="utf-8")
    for a in range(20):
        balance = tables[a]
        balance = str(balance)
        file.write(balance+"\n")
    file.close()
        
def main_operations():
    file_control("balance.txt")
    while True:
        print("""
              Arzu Restaurant App
              
            1)View Tables
            2)Add Account
            3)Pay The Bill
            Q)Quit
              
              """)
        
        choise = input("Enter the action to be performed")
        if choise == "1":
            for a in range(20):
                print("Account {}$ for table {} ".format(tables[a],a))
        elif choise == "2": 
                 add_account()
        elif choise == "3":
                  pay_account()
        elif choise == "q" or choise == "Q":
            update_file("balance.txt")
            print("Quited,Have Nice Day")
            quit()
        else:
            print("wrong enter")
        
            input("Click enter to back to the main menu")
            
main_operations()