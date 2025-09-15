###### I M P O R T S #######
from tkinter import *
from tkinter import *
from tkinter import ttk
import linecache
import time
root = Tk()
import random
import sys
import pygame





### FOR FUTURE USE ###

# import "filename" as "x"
# x."function"() 
# Activates the function
# Very useful for developing the timer


############################

### F I L E  L A Y O U T ###
root.title("Newts")
root.geometry("560x775")
root.minsize(560,775)
root.maxsize(560,775)
###########################


#### V A R I A B L E S ####
cash = int()
cash = 0

name = StringVar()
name = ""
time_amount = int()
study_amount = 0
total_seconds = 0

#resets time storage
with open("time_storage.txt", "w") as f:
    f.write("")
###########################


######  D E F I N E #######
def update_values():
     global study_length, study_length, hours, minutes, break_amount, break_length, total_minutes, active_break_length, active_study_length, timer_OK
     hours = 0
     minutes = 0
     break_amount = 0
     break_length = 0

     total_minutes = 0
     study_length = 0

     if hours_entry.get() == 0 and minutes_entry.get() == 0:
        pass
     else:
        if hours_entry.get() == 0:
          pass
        else:
          hours += hours_entry.get()

        if minutes_entry.get() == 0:
          pass
        else:  
          minutes += minutes_entry.get()

     

     if breakamount_entry.get() and breaklength_entry.get() == 0:
        pass
     else:
        if breakamount_entry.get() == 0:
           pass
        else:
           break_amount += breakamount_entry.get()

        if breaklength_entry.get() == 0:
           pass
        else:
           break_length += breaklength_entry.get()
      
     
     total_minutes += minutes
     if hours == 0:
        pass
     else:
        for x in range(hours):
            total_minutes += 60
   

     study_amount = break_amount + 1
     study_length = round(total_minutes / study_amount, 1)
     active_break_length = int(break_length * 60)
     active_study_length = int(study_length * 60)
     timer_OK = TRUE

     with open("time_storage.txt", "w") as f:
         b = "\n"
         f.write(str(active_study_length) + b + str(study_amount) + b + str(active_break_length))



#################### T I M E R ###
   
def start_timer():
      global active_study_amount, active_output, mode, cancel, active_study_length, active_break_length
      active_break_length = 0
      active_study_length = 0 

      active_study_amount = 0
      study_amount = int(linecache.getline("time_storage.txt", 2))
      active_study_amount = study_amount #Amount of study remaining

      active_output = ""

      #Calculates and sets the length of study and breaks.
      active_study_length = linecache.getline("time_storage.txt", 1)
      active_study_length = int(active_study_length)
      active_break_length = linecache.getline("time_storage.txt", 3)
      active_break_length = int(active_break_length)

      #Sets mode to study the Mode
      mode = "Study"
      cancel = False

      #Activates the timer loop
      timerloop()

def exit():
    global active_study_amount, time_remaining, time_remaining_b, cancel
    active_study_amount = -2
    time_remaining = -2
    time_remaining_b =-2
    cancel = True


########## T I M E R  L O O P #############
def timerloop():
     global time_remaining, time_remaining_b, mode
     if mode == "Study":
         time_remaining = active_study_length
         studyloop()

   # Activates break timer if break mode is activated
     if mode == "Break" and active_study_amount > 0: #While the active study amount is greater than zero AND the study period is completed 
        time_remaining_b = active_break_length #Sets time of breaks
        breakloop()


     if active_study_amount <= 0 or cancel == True:
        
        final_hours = int(total_seconds / 3600)
        final_minutes = int(total_seconds / 60) % 60
        final_seconds = int(total_seconds % 60)


        if final_hours < 10:
                final_hours = str("0{}".format(final_hours)) 
        else:
                final_hours = str(final_hours)
        if final_minutes < 10:
                final_minutes = str("0{}".format(final_minutes)) 
        else: 
                final_minutes = str(final_minutes)

        if final_seconds < 10:
                final_seconds = str("0{}".format(final_seconds)) 
        else:
                final_seconds = str(final_seconds)

        final_message = ("Congratulations, you have studied for:\n                     [{}:{}:{}]!!!".format(final_hours, final_minutes, final_seconds))
        


        ####   Celebration Window    ###
        celebration = Toplevel()
        celebration.title("Congratulations")
        celebration.geometry("400x150")
        celebrationmessage = ttk.Label(celebration, text = final_message, font = 20)
        celebrationmessage.pack()
        mode = "Inactive"
      
   
########## S T U D Y  L O O P #############
def studyloop():
      global total_seconds, mode, active_study_amount
      if time_remaining > -1:
          study()
          total_seconds += 1
          root.after(1000,studyloop)
   
      if cancel == True:
              pass
      
      else:
          active_study_amount -= 1
          mode = "Break"
          root.after(0, timerloop)


########## B R E A K  L O O P ##############
def breakloop(): 
      global mode

      breaktimer()

      if time_remaining_b > -1:
              root.after(1000, breakloop)
      
      if cancel == True:
          pass
      
      else:
          mode = "Study"
          root.after(1000, timerloop)


############### S T U D Y  T I M E R#################
def study():        
      global time_remaining, hours_output, minutes_output, seconds_output, hours, minutes, seconds                                                                                                                                #for x in range(active_study_length, 0, -1):
      seconds = int(time_remaining % 60) #Current amount of seconds in the timer
      minutes = int(time_remaining / 60) % 60 #Current amount of minutes in the timer
      hours = int(time_remaining / 3600) #Current amount of hours in the timer

      if hours < 10:
         hours_output = str("0{}".format(hours)) 
      else:
         hours_output = str(hours)
                    
      if minutes < 10:
         minutes_output = str("0{}".format(minutes)) 
      else: 
         minutes_output = str(minutes)

      if seconds < 10:
         seconds_output = str("0{}".format(seconds)) 
      else:
         seconds_output = str(seconds)

      active_output = ("    {} \n[{}:{}:{}]".format(mode,hours_output,minutes_output,seconds_output))
      timeroutput.configure(text = active_output)
      print(active_output)
      time_remaining -= 1


############# B R E A K  T I M E R ##################
def breaktimer():
      global time_remaining_b, hours_output, minutes_output, seconds_output, hours, minutes, seconds  

# Calculate the values to view on the timer
      seconds = int(time_remaining_b % 60) #Current amount of seconds in the break
      minutes = int(time_remaining_b / 60) % 60 #Current amount of minutes in the break
      hours = int(time_remaining_b / 3600) #Current amount of hours in the break


# Calculate if the values are in single-digits
      if hours < 10:
         hours_output = str("0{}".format(hours)) 
      else:
         hours_output = str(hours)
                    
      if minutes < 10:
         minutes_output = str("0{}".format(minutes)) 
      else: 
         minutes_output = str(minutes)

      if seconds < 10:
         seconds_output = str("0{}".format(seconds)) 
      else:
         seconds_output = str(seconds)

 # Prints output
      active_output = ("    {} \n[{}:{}:{}]".format(mode, hours_output, minutes_output, seconds_output))
      timeroutput.configure(text = active_output)
      print(active_output)
      time_remaining_b -= 1 


### O P E N  W I N D O W S ###
def open_dress():
   dress = Toplevel()
   dress.title(name + " Wardrobe")
   dress.geometry("150x150")


def open_market():
   market = Toplevel()
   market.title("Newts! Market")
   market.geometry("150x150")








def open_timer():
   global hours_entry, minutes_entry, breaklength_entry, breakamount_entry
   nt = Toplevel()
   nt.title("Newts! Timer")
   nt.geometry("400x150")

   hours_entry = IntVar()
   minutes_entry = IntVar()
   breaklength_entry = IntVar()
   breakamount_entry = IntVar()

   hours_entry.set("Enter Hours")
   minutes_entry.set("Enter Minutes")
   breaklength_entry.set("Enter Length")
   breakamount_entry.set("Enter Amount")


   ################### F R A M E ##########################################
   timer_box_border = LabelFrame(nt, fg = "black", borderwidth = 4)
   timer_box_border.grid(row = 0, column = 0)

   timer_box_h = Entry(timer_box_border, textvariable = hours_entry)
   timer_box_h.grid(row=0, column=0, padx=5, pady=3, sticky="N")
   
   timer_box_m = Entry(timer_box_border, textvariable= minutes_entry)
   timer_box_m.grid(row = 1, column = 0, padx = 5, pady=3, sticky = "N")


   #################### B R E A K S ########################################
   break_box_border = LabelFrame(nt, fg = "black", borderwidth = 4)
   break_box_border.grid(row = 0, column = 1)

   break_box_length = Entry(break_box_border, textvariable= breaklength_entry)
   break_box_length.grid(row = 0, column = 0, padx = 5, pady = 3, sticky = "N")

   break_box_amount = Entry(break_box_border, textvariable = breakamount_entry)
   break_box_amount.grid(row = 1, column = 0, padx = 5, pady=4)

   ################### V I E W  Y O U R  S T U D Y  S E S S I O N ###########
  
   update_values_button = Button(nt, textvariable="Set the Timer!", command = update_values)
   update_values_button.config(width= 10)
   update_values_button.grid(row = 2, column = 0, padx = 8)
   

   ### F U N C T I O N S ###########


   

   
  
     





   


def open_stats():
      stats = Toplevel()
      stats.title(name + " Stats")
      stats.geometry("150x150")


###########################


#### A P P  L A Y O U T ####

### B O T T O M  B O X ################################################################################################
bottom_box = Label(root, bg = "gray", fg = "white", borderwidth= 20, font = 9)
bottom_box.pack(side = "bottom", fill = X)

dress_text = Button(bottom_box, text = "Dress", bg = "gray", font = 9, fg = "white", command = open_dress)
dress_text.pack(padx = 0, anchor = NW, side = "left")

market_text = Button(bottom_box, text = "Market", bg = "gray", font = 9, fg = "white", command = open_market)
market_text.pack(padx= 40, anchor = NW, side = "left")

timer_text = Button(bottom_box, text = "Timer", bg = "gray", font = 9, fg = "white", command = open_timer)
timer_text.pack(side = "left", padx = 0)

stats_text = Button(bottom_box, text = "Stats", bg = "gray", font = 9, fg = "white", command = open_stats)
stats_text.pack(anchor = NE, padx = 42, side = "left")

timeroutput = Label(root, text= "No timer yet!", font = 15)
timeroutput.pack(anchor = N)

begin_timer_button = Button(textvariable= "Begin!", command = start_timer)
begin_timer_button.config(width = 29)
begin_timer_button.pack()

#Other windows will use .grid instead of .pack (E.G. Market will use .grid)
#####################################################################################################################


###### M O N E Y  B O X #############################################################################################

money_box = LabelFrame(root, font = 11, padx = 25, borderwidth = 4, fg = "black")
money_box.pack(side = "right", anchor = NE)

money_amount = Label(money_box, text = cash, fg = "black", font = 13)
money_amount.pack(side = "right")
####################################################################################################################

root.mainloop()









