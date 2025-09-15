#######################################
from tkinter import *
from tkinter import ttk
import conform_box # importing code instantly activates it
import sqlite3

def st_timer(root):
    # For study timer
    hours = hours_entry.get()
    minutes = minutes_entry.get()
    
    if hours == 0 and minutes == 0:
      pass
    
    # For breaks
    break_amount = input_break_amount.get()
    break_length = input_break_length.get()

    if break_length == 0 and break_amount > 0:
      pass
    
    # Equation for time of each study period
    study_period = calculate_study_periods(hours, minutes, break_amount)
    study_amount = break_amount + 1

    # Converting minutes into seconds
    break_period_seconds = int(break_length * 60)
    study_period_seconds = int(study_period * 60)

    # Conforming the user's inputs.
    conform_box.conform_box(root, total_minutes, hours, minutes, study_period, break_amount, break_length, study_amount, break_period_seconds, study_period_seconds)



    
def calculate_study_periods(hours, minutes, amount): #ALLOWS THE USER TO CALCULATE THE LENGTH OF EACH STUDY PERIOD
    global total_minutes
    total_minutes = 0 #Sets the total amount of minutes to zero
    total_minutes += minutes #Adds the total amount of minutes by the amount of minute input by the user
    if hours != 0:
       for x in range(hours):
         total_minutes += 60   #This converts hours into the total minute count, which is used to calculate the study period between breaks.


    length_between_breaks = round(total_minutes / (amount + 1), 1) 
    return length_between_breaks
   



def timer():
   global hours_entry, minutes_entry, input_break_amount, input_break_length, connection, cursor
   connection = sqlite3.connect("timestorage.db")
   cursor = connection.cursor()
   ### WINDOW ###########################
   root = Tk()
   root.title("Timer Testing")
   root.geometry("475x260") 
   root.minsize(475,260)
   root.maxsize(475,260)
   ######################################

   #Entry Variables for Inputs
   hours_entry = IntVar() #Entry for Hours 
   hours_entry.set("1") #Sets Hours to "" (for the entry box)

   minutes_entry = IntVar() #Entry for Minutes
   minutes_entry.set("30") #Sets Minutes to "" (for the entry box)

   input_break_amount = IntVar() #Entry for the amount of breaks
   input_break_amount.set("3")

   input_break_length = IntVar() #Entry for the length of breaks
   input_break_length.set("5")

   ##########################################################################################################################

   ### Header text ###
   timer_text = ttk.Label(root, text= "* Set up your Study Session *", font = 30)
   timer_text.grid(row = 0, column = 0)


   ### Frame for Timer Configuration
   timer_box_frame = ttk.Frame(root)
   timer_box_frame.grid(row = 1, column = 0, pady = 10)

   ### Timer box for hours ###
   timer_box_h = Entry(timer_box_frame, textvariable = hours_entry)
   timer_box_h.grid(row = 0, column = 0, ipady = 35)

   ### Label for the symbol ":" ###
   timer_box_symbol = ttk.Label(timer_box_frame, text = ":", background= "white", border = 1, font = 30)
   timer_box_symbol.grid(row = 0, column = 1, ipady = 35)
   
   ### Timer box for minutes ###
   timer_box_m = Entry(timer_box_frame, textvariable = minutes_entry)
   timer_box_m.grid(row = 0, column = 2, ipady = 35)



   ### Frame for break box amount ###
   break_box_a_frame = Frame(root)
   break_box_a_frame.grid(row = 2, column = 0)

   ### Text for breaks output ###
   break_box_a_text = Label(break_box_a_frame, text= "Enter the amount of breaks periods:")
   break_box_a_text.grid(row = 0, column = 0)

   ### Entry Amount of Breaks ###
   break_box_a = Entry(break_box_a_frame, textvariable = input_break_amount) #Allows the user to input the amount of breaks they'll want to add to their study period.
   break_box_a.grid(row = 0, column = 1)



   ### Frame for break box length ###
   break_box_l_frame = Frame(root)
   break_box_l_frame.grid(row = 3, column = 0)  

   ### Text for breaks output ###
   break_box_l_text = Label(break_box_l_frame, text= "Enter the length of break periods:")
   break_box_l_text.grid(row = 0, column = 0)
  
   ### Entry Length of Breaks ###
   break_box_l = Entry(break_box_l_frame, textvariable = input_break_length) #Allows the user to input the amount of time each of their breaks in minutes
   break_box_l.grid(row = 0, column = 1)



   ### Begins the timer ###
   activetimer = ttk.Button(root, text= "Press to start timer", command= lambda: st_timer(root))
   activetimer.grid(row = 4, column = 0, pady = 15)
  
  
   root.mainloop()
   connection.close()

   




