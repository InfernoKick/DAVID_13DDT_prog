import linecache

def update():
        cash_complete = False
        while cash_complete == False:
          cash = int(input("Enter amount of cash\n"))
          if cash == ValueError:
              print("Please enter an appropriate value")
          else:
              cash_complete = True
        with open('stats.txt', 'r') as file:
           data = file.readlines()
        
        if linecache.getline("stats.txt", 1) == "" or linecache.getline("stats.txt", 1) == ValueError:
               data[0] = "0"
               with open('stats.txt', 'w') as file:
                  file.writelines(data)

        data[0] = (int((linecache.getline("stats.txt", 1)).strip('[]\n')) + cash)
        print("Your total amount of cash is " + str(data[0]) + "!")
        data[0] = str(data[0]) + "\n"
        with open('stats.txt', 'w') as file:
           file.writelines(data)