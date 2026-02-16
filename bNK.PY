
NamesOFClients = ['Jomhel Dulla', 'Benny Salde', 'Jeremy Eriman', 'Given Bariacto', 'Carlan Pelobello', 'Ryan Manaay', 'Daniel Bandiola']
ClientPins = ['0001', '0002', '0003', '0004', '0005', '0006', '0007']
ClientBalances = [10000, 20000, 30000, 40000, 50000, 60000, 70000]
print("************************************************************")
print("========== WELCOME TO ITSOURCE BANKING SYSTEM ==========")
print("************************************************************")
print("========== (a). Open New Client Account ============")
print("========== (b). The Client Withdraw a Money ============")
print("========== (c). The Client Deposit a Money ============")
print("========== (d). Check Clients & Balance ============")
print("========== (e). Quit ============")
print("************************************************************")
EnterLetter = input("Select a Letter from the Above Box menu: ")
if EnterLetter == "a":
   print("Letter a is Selected by the Client")
   NumberOfClient = eval(input("Number of Clients: "))
   for _ in range(NumberOfClient):
       name = input("Write Your Fullname: ")
       NamesOFClients.append(name)
       pin = str(input("Please Write a Pin to Secure your Account: "))
       ClientPins.append(pin)
     
       ClientBalance = eval(input("Please Insert a Money to Deposit to Start an Account: "))
       ClientBalances.append(ClientBalance)
       print(f"Name: {name}, Pin: {pin}, Balance: P{ClientBalance}")
   print("----New Client account created successfully!----")
elif EnterLetter == "b":
   name = input("Please Insert a name: ")
   pin = input("Please Insert a pin: ")
   if name in NamesOFClients and pin in ClientPins:
       index = NamesOFClients.index(name)
       if ClientPins[index] == pin:
           ClientBalance = ClientBalances[index]
           print(f"Your Current Balance: P{ClientBalance}")
           ClientWithdrawal = eval(input("Insert value to Withdraw: "))
           if ClientWithdrawal <= ClientBalance:
               ClientBalance -= ClientWithdrawal
               ClientBalances[index] = ClientBalance
               print(f"----Withdraw Successfully!----\nYour New Balance: P{ClientBalance}")
           else:
               print("Insufficient balance!")
       else:
           print("Incorrect PIN!")
   else:
       print("Account not found!")
elif EnterLetter == "c":
   name = input("Please Insert a name: ")
   pin = input("Please Insert a pin: ")
   if name in NamesOFClients and pin in ClientPins:
       index = NamesOFClients.index(name)
       if ClientPins[index] == pin:
           ClientBalance = ClientBalances[index]
           print(f"Your Current Balance: P{ClientBalance}")
           ClientDeposition = eval(input("Enter the value you want to deposit: "))
           ClientBalance += ClientDeposition
           ClientBalances[index] = ClientBalance
           print(f"----Deposition successful!----\nYour New Balance: P{ClientBalance}")
       else:
           print("Incorrect PIN!")
   else:
       print("Account not found!")
elif EnterLetter == "d":
   print("Client name list and balances mentioned below:")
   for name, balance in zip(NamesOFClients, ClientBalances):
       print(f"-> Customer: {name}, Balance: P{balance}")
elif EnterLetter == "e":
   print("Thank you for using our banking system!\nGod Bless")
else:
   print("Invalid option selected by the Client. Please Try again!")
   