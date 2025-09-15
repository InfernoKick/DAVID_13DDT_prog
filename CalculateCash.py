import sqlite3

connection = sqlite3.connect("timestorage.db")
cursor = connection.cursor()

def get_values(select):
  cursor.execute(f"SELECT {select} FROM timestorage")
  values = (str(cursor.fetchall()).strip("'()[],)"))
  return values


def check_multiplier(condition_a, condition_b, multiplier, wallet):
     if condition_a == condition_b:
          wallet = wallet * multiplier
          wallet = int(round(wallet, 0))
          return wallet

def calculate_cash(time):
 
 ### GET CASH AND STREAK FROM INVENTORY ###
 with open("stats.txt", "r") as read:
          line = read.readlines()   
 wallet = int(line[0].strip('\n'))
 streak = int(line[1].strip('\n'))          


 ### GET TOTAL AMOUNT OF TIME FROM TIME STORAGE ###
 total_time = get_values("total_minutes")



 cash_earnt = round((time / 60), 1)
 if time == total_time:
    cash_earnt = cash_earnt * 1.5
    streak += 1
 cash_earnt = int(round((cash_earnt * (1+(streak * 0.1))), 0))  

 ### EARNING CASH AND RETURING VALUES INTO FILES ###
 # ----------------------------------------------- #

 wallet += cash_earnt
 line[0] = str(wallet) + "\n"
 line[1] = str(streak) + "\n"
 with open('stats.txt', 'w') as file:
    file.writelines(line)


 return cash_earnt
 
 