from tkinter import *
import linecache
import CalculateCash




def check_values(final):
      if final < 10:
                final = str("0{}".format(final)) 
      else:
                final = str(final)
      return final

def congrats(total_seconds):

        ## Reads the amount of lines in the file 
        with open('stats.txt', 'r') as file:
           data = file.readlines()
        
        ## Creates an placeholder integer on line No.2 in the textfile "Stats.txt" to prevent the program crashing
        if linecache.getline("stats.txt", 2) != 0 and linecache.getline("stats.txt", 2) != int():
               data[1] = "0"
               with open('stats.txt', 'w') as file:
                  file.writelines(data)

        ## Adds values into second line before returning it to the file.
        data[1] = (int((linecache.getline("stats.txt", 2)).strip('[]\n')) + total_seconds)
        data[1] = str(data[1]) + "\n"
        with open('stats.txt', 'w') as file:
           file.writelines(data)

        ## Window Setup
        celebration = Tk() 
        celebration.title("Congratulations")
        celebration.geometry("400x150")
        celebration.minsize(400,150)
        celebration.maxsize(400,150)
 
        # Calculate hours, minutes and seconds for the final output.
        final_hours = int(total_seconds / 3600)
        final_minutes = int(total_seconds / 60) % 60
        final_seconds = int(total_seconds % 60)
    
        final_hours = check_values(final_hours)
        final_minutes = check_values(final_minutes)
        final_seconds = check_values(final_seconds)

        # Creates the final message
        final_message = ("Congratulations, you have studied for:\n                     [{}:{}:{}]!!!".format(final_hours, final_minutes, final_seconds))
        celebrationmessage = Label(celebration, text = final_message, font = 20)
        celebrationmessage.pack()

        cashearnt_message = CalculateCash.calculate_cash(total_seconds)
        cashearntmessage = Label(celebration, text = "You have earnt {} coins!".format(cashearnt_message), font = 20)
        cashearntmessage.pack()

        
        
        def close():
             celebration.destroy()

        closemenu = Button(celebration, text = "Close", command = close)
        closemenu.pack()
        


        celebration.mainloop()
        
