#######################################
from tkinter import *
from tkinter import ttk
import time
root = Tk()
import random
import time


########## W I N D O W ################
root.title("Timer Testing")
root.geometry("475x260")
root.minsize(475,260)
root.maxsize(475,260)
#######################################

### S T O R I N G  V A R I B L E S #####################################################################################

hours = 0
minutes = 0
seconds = 0
mode = "Inactive"
length_between_breaks = 0

#Entry Variables for Inputs
hours_entry = IntVar() #Entry for Hours 
hours_entry.set("hours") #Sets Hours to "" (for the entry box)

minutes_entry = IntVar() #Entry for Minutes
minutes_entry.set("minutes") #Sets Minutes to "" (for the entry box)

input_break_amount = IntVar() #Entry for the amount of breaks
input_break_amount.set("amount")

input_break_length = IntVar() #Entry for the length of breaks
input_break_length.set("length")

hours_output = "00"
minutes_output = "00" #Outputs for the timer
seconds_output = "00"

active_output = "   {} \n[{}:{}:{}] Remaining".format(mode, hours_output, minutes_output, seconds_output)

break_string = "Break Length: {} \nBreak Amount: {}".format(input_break_length, input_break_amount)


total_seconds = 0
study_amount = 0
time_remaining = 0
time_remaining_b = 0

##########################################################################################################################





################################
###### F U N C T I O N S #######
################################


######### C A L C U L A T E  T I M E R ###########
def st_timer():
    global study_length, seconds, minutes, hours, mode, active_study_amount, hours_output, minutes_output, seconds_output, active_study_length, active_output, active_break_length, cancel
    
    set_time()
    set_breaks()


    study_length = round(calculate_length_between_breaks(), 1) #Calculate the length between breaks, round up by one decimal point
    study_amount = int(break_amount+1)  #Calculates the amount of "study periods" during the study session.

    active_break_length = 0 #Acts as an placeholder for the total amount of seconds for breaks.
    active_study_length = 0 #Acts as an placeholder for the total amount of seconds for each study period

    active_study_amount = 0
    active_study_amount = study_amount #Amount of study remaining

    active_output = ""

    #Calculates and sets the length of study and breaks.
    active_break_length = int(break_length * 60)
    active_study_length = int(study_length * 60)
    
    #Sets mode to study the Mode
    mode = "Study"
    cancel = False
    #Activates the timer
    activatetimer()



########## S E T S  T I M E ##########
def set_time():
    global hours, minutes
    hours = 0
    minutes = 0


    if hours_entry.get() == 0:
       pass
    else:
       hours += hours_entry.get()

    if minutes_entry.get() == 0:
       pass
    else:  
       minutes += minutes_entry.get()



    if hours == 0 and minutes == 0:
        pass


########## S E T S  B R E A K S ###########
def set_breaks(): 
    global break_amount, break_length, break_string
    
    # Resets amount and length of breaks
    break_amount = 0
    break_length = 0
    
    # Adds the values from entrybox to breaks
    break_amount += input_break_amount.get()
    break_length += input_break_length.get()


    break_string = "Break length = {} \nAmount of Breaks = {} \n".format(break_length, break_amount)



########## A C T I V A T E  T I M E R #############
def activatetimer():
    global mode, time_remaining, active_study_amount, time_remaining_b, mode

   # Activate study timer if study mode is activated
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
       root.after(0, activatetimer)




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
       root.after(1000, activatetimer)




############### S T U D Y  T I M E R#################
def study():        
      global time_remaining                                                                                                                                #for x in range(active_study_length, 0, -1):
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
   global time_remaining_b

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
   active_output = ("    {} \n[{}:{}:{}]".format(mode,hours_output,minutes_output,seconds_output))
   timeroutput.configure(text = active_output)
   print(active_output)
   time_remaining_b -= 1   




######### C A L C U L A T E  O F  S T U D Y ############
def calculate_length_between_breaks(): #ALLOWS THE USER TO CALCULATE THE LENGTH OF EACH STUDY PERIOD
    global total_minutes, length_between_breaks
    
    total_minutes = 0 #Sets the total amount of minutes to zero

    total_minutes += minutes #Adds the total amount of minutes by the amount of minute input by the user

    if hours == 0: #To make sure the code works when there theres no value put in hours
        pass
    else:
        for x in range(hours):
            total_minutes += 60   #This converts hours into the total minute count, which is used to calculate the study period between breaks.


    length_between_breaks = total_minutes / (break_amount + 1) #Calculate the amount of time for each study study session
    print(length_between_breaks) 



    return length_between_breaks #THERES AN ADDITIONAL VALUE IN BREAK AMOUNT TO MAKE SURE THERES THE CORRECT NUMBER OF BREAKS IN THE SESSION

 

####### E X I T  B U T T O O N ############
def exit():
    global active_study_amount, time_remaining, time_remaining_b, cancel
    active_study_amount = -2
    time_remaining = -2
    time_remaining_b =-2
    cancel = True
    



# Application size = "475x260"


### Timer box for hours ###
timer_frame = ttk.Frame(root, borderwidth = 5)
timer_frame.grid(row = 0, column = 0)

timeroutput = ttk.Label(timer_frame, text = active_output, font = 50)
timeroutput.grid()        


### Timer box for hours ###
timer_box_h = Entry(root, textvariable = hours_entry)
timer_box_h.grid(row = 1, column = 0)

### Timer box for minutes ###
timer_box_m = Entry(root, textvariable = minutes_entry)
timer_box_m.grid(row = 1, column = 1)




### Entry Length of Breaks ###
timer_box_l = Entry(root, textvariable = input_break_length) #Allows the user to input the amount of time each of their breaks in minutes
timer_box_l.grid(row = 2, column = 0)

### Entry Amount of Breaks ###
timer_box_a = Entry(root, textvariable = input_break_amount) #Allows the user to input the amount of breaks they'll want to add to their study period.
timer_box_a.grid(row = 2, column = 1)


### Begins the timer ###
activetimer = ttk.Button(root, text= "Press to start timer", command = st_timer)
activetimer.grid(row = 3, column = 0)

cancelbutton = ttk.Button(root, text = "Cancel timer", command = exit)
cancelbutton.grid(row = 3, column = 1)


root.mainloop()
