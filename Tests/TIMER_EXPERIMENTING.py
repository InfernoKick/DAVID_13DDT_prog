#######################################
from tkinter import *
from tkinter import ttk
import time
root = Tk()
import random
import time

#######################################

########## W I N D O W ################
root.title("Timer Testing")
root.geometry("560x775")
root.minsize(560,775)
root.maxsize(560,775)
#######################################

### S T O R I N G  V A R I B L E S ####
hours = 0
minutes = 0
seconds = 0
mode = "Inactive"
length_between_breaks = 0

#Entry Variables for Inputs
hours_entry = IntVar() #Entry for Hours 
minutes_entry = IntVar() #Entry for Minutes
hours_entry.set("0") #Sets Hours to "" (for the entry box)
minutes_entry.set("0") #Sets Minutes to "" (for the entry box)
current_time = StringVar() #String that allows you to view the amount of time within the timer
current_time.set("No Timer Yet") #Shows that there isn't any current timer on
input_break_amount = IntVar() #Entry for the amount of breaks
input_break_length = IntVar() #Entry for the length of breaks
input_break_amount.set("amount")
input_break_length.set("length")

hours_output = ""
minutes_output = ""
seconds_output = ""


active_study_amount = 0


####time_string = "Hours: {} \nMinutes: {}".format(hours, minutes) #Time string for viewing the inputs for your timer


active_output = "   {} \n[{}:{}:{}] Remaining".format(mode, hours, minutes, seconds)



#Total Minutes#
total_minutes = 0
total_seconds = 0

#Variables for Breaks
break_amount = 0
break_length = 0
break_string = "Break Length: {} \nBreak Amount: {}".format(input_break_length, input_break_amount)
current_break = StringVar()
current_break.set("No Breaks Yet")

#Total Amount of Time for Breaks #
break_time = 0

#The total amount of time (Including Breaks) #
total_amount_of_time = total_minutes + break_time


#The total amount of seconds during study periods. Used to record stats.
total_seconds = 0

################################




###### F U N C T I O N S #######
################################


def set_time(): # ALLOWS THE USER TO VIEW THE AMOUNT OF TIME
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
       current_time.set("Please enter a number in either hours or minutes")
    else:
       current_time.set("Hours: {} \nMinutes: {}".format(hours, minutes))




def set_breaks(): # ALLOWS THE USER TO VIEW THE LENGTH, AMOUNT AND THE TOTAL AMOUNT OF BREAK TIME DURING THIS STUDY PERIOD
    global break_amount, break_length, break_time, break_string

    break_amount = 0
    break_length = 0


    break_amount += input_break_amount.get()
    break_length += input_break_length.get()
    break_time = break_amount*break_length
    break_string = "Break length = {} \nAmount of Breaks = {} \nTotal Amount of Time in Breaks = {}".format(break_length, break_amount, break_time)
    current_break.set(break_string)
    print(break_string)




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


    return total_minutes / (break_amount + 1) #THERES AN ADDITIONAL VALUE IN BREAK AMOUNT TO MAKE SURE THERES THE CORRECT NUMBER OF BREAKS IN THE SESSION

def open_stats():
   stats = Toplevel()
   stats.title("T-TESTING")
   stats.geometry("150x150")



   stats_grid = Label(stats, text = active_output)
   stats_grid.grid(row = 0, column = 0)


def st_timer():
    global study_length, total_seconds, seconds, minutes, hours, mode, active_study_amount, hours_output, minutes_output, seconds_output

    open_stats()


    study_length = round(calculate_length_between_breaks(), 1) #Calculate the length between breaks, round up by one decimal point
    
    study_amount = int(break_amount+1)  #Calculates the amount of "study periods" during the study session.

    active_break_length = 0 #Acts as an placeholder for the total amount of seconds for breaks.

    active_study_length = 0 #Acts as an placeholder for the total amount of seconds for each study period

    active_study_amount = study_amount

    active_output = StringVar()

    while active_study_amount > 0: #During study time
         
         mode = "Study Time"  #Could use a define feature to carry out this code whenever mode switches to "study time"
         active_study_length = int(study_length * 60)
         for x in range(active_study_length, 0, -1):
                seconds = int(x % 60) #Current amount of seconds in the timer
                minutes = int(x / 60) % 60 #Current amount of minutes in the timer
                hours = int(x / 3600) #Current amount of hours in the timer
                total_seconds += 1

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

                active_output.set(("[{}:{}:{}]".format(hours_output,minutes_output,seconds_output)))

                print(active_output.get())
                root.after(1000) 
         active_study_amount -= 1
         if active_study_amount == 0:
             break
         
         mode = "Break Time"
         active_break_length = int(break_length * 60)
         for x in range(active_break_length, 0, -1):
             seconds = int(x % 60) #Seconds - Breaks
             minutes = int(x/60) % 60 #Minutes - Breaks
             hours = int(x/3600) #Hours - Breaks
             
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

             active_output.set("[{}:{}:{}]".format(hours,minutes,seconds))
             print(active_output.get())
             time.sleep(1)

 

    final_seconds = int(total_seconds % 60)
    final_minutes = int(total_seconds / 60) % 60
    final_hours = int(total_seconds / 3600)

    if final_hours < 10:
                final_hours = str("0{}".format(hours)) 
    else:
                hours_output = str(hours)
    if final_minutes < 10:
                final_minutes = str("0{}".format(minutes)) 
    else: 
                final_minutes = str(minutes)

    if final_seconds < 10:
                final_seconds = str("0{}".format(seconds)) 
    else:
                 final_seconds = str(seconds)


    print("Congratulations, you have studied for [{}:{}:{}]!!!".format(final_hours, final_minutes, final_seconds))
    mode = "Inactive"
    hours = 0
    minutes = 0




################################






### Timer box for hours ###
timer_box_h = Entry(root, textvariable = hours_entry)
timer_box_h.grid(row = 0, column = 0)

### Timer box for minutes ###
timer_box_m = Entry(root, textvariable = minutes_entry)
timer_box_m.grid(row = 0, column = 1)

### Label Frame ###
t_frame = LabelFrame(root)
t_frame.grid(row = 1, column = 0)

### Timer output ###
timer_output = Label(t_frame, textvariable = current_time)
timer_output.grid(columnspan = 50)

### Submit button for timer ###
submit_button = ttk.Button(root, text="Submit for Time", command=set_time)
submit_button.grid(row = 2, column = 0)



### Entry Length of Breaks ###
timer_box_l = Entry(root, textvariable = input_break_length) #Allows the user to input the amount of time each of their breaks in minutes
timer_box_l.grid(row = 3, column = 0)

### Entry Amount of Breaks ###
timer_box_a = Entry(root, textvariable = input_break_amount) #Allows the user to input the amount of breaks they'll want to add to their study period.
timer_box_a.grid(row = 3, column = 1)

### Submit button for breaks ###
submit_button_b = ttk.Button(root, text="Submit for Breaks", command=set_breaks) #Allows the user to input the values for their break periods.
submit_button_b.grid(row = 4, column = 0)


break_output = Label(root, textvariable = current_break) #Allows the user to view the statistics of their break periods.
break_output.grid(columnspan = 5, row = 5, column = 0)


### Begins the timer ###
activetimer = ttk.Button(root, text= "Press to start timer", command = st_timer)
activetimer.grid(row = 7, column = 0)

### Length between breaks ###
lengthbetweenbreaks = ttk.Button(root, text = length_between_breaks, command = calculate_length_between_breaks)
lengthbetweenbreaks.grid(row = 7, column = 2)


### View the Timer ###
timeroutput = ttk.Label(root, text = active_output)
timeroutput.grid(row = 8, column = 4)                        




root.mainloop()
