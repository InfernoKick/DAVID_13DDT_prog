from tkinter import *
from tkinter import ttk
import sqlite3

connection = sqlite3.connect("timestorage.db")
cursor = connection.cursor()

def update(variable, value):
  cursor.execute("""UPDATE timestorage
                           SET {} = '{}'
                           WHERE id = 1;""".format(variable, value))


def conform_box(root, total_minutes, hours, minutes, study_periods, break_amount, break_length, study_amount, break_period_seconds, study_period_seconds):
     conform_box = Toplevel(root)
     conform_box.title("Conform")
     conform_box.geometry("320x130") 
     conform_box.minsize(320,130)
     conform_box.maxsize(320,130)

     # Total study time - Visual Output
     time_frame = Frame(conform_box)
     time_frame.grid(row = 0, column = 0)

     time_message = Label(time_frame, text = "You'll spend the amount of time studying for:")
     time_message.grid(row= 0, column = 0)

     if hours < 10:
       hours = str("0{}".format(hours))
     if hours == 0:
       hours = str("00")
     else:
       hours = str(hours)

     if minutes < 10:
       minutes = str("0{}".format(minutes))
     if minutes == 00:
       minutes = str("00")
     else:
       minutes = str(minutes)

     label_study = ("{}:{}".format(hours, minutes))

     time_message_amount = Label(time_frame, text = label_study)
     time_message_amount.grid(row = 0, column = 1)

     
     # Length of each study period - Visual Output
     study_period_frame = Frame(conform_box)
     study_period_frame.grid(row = 1, column = 0)
     
     study_period_label = Label(study_period_frame, text = "Each study period will have a length of: ")
     study_period_label.grid(column= 0, row = 0)

     study_period = str(study_periods)
     study_period_label_amount = Label(study_period_frame, text = study_period)
     study_period_label_amount.grid(row = 0, column = 1)



     # The amount of breaks - Visual Output
     break_frame = Frame(conform_box)
     break_frame.grid(row = 2, column = 0)

     break_label = Label(break_frame, text = "Your chosen amount of breaks is:")
     break_label.grid(column = 0, row = 0)

     break_amount = str(break_amount)
     break_label_amount = Label(break_frame, text = break_amount)
     break_label_amount.grid(column = 1, row = 0)

     
     
     # The length of breaks - Visual Output
     break_frame_2 = Frame(conform_box)
     break_frame_2.grid(row = 3, column = 0)

     break_label_2 = Label(break_frame_2, text = "Your chosen length of breaks is:")
     break_label_2.grid(column = 0, row = 0)

     break_length = str(break_length)
     break_label_amount_2 = Label(break_frame_2, text = break_length)
     break_label_amount_2.grid(column = 1, row = 0)




     # Button frame
     button_frame = Frame(conform_box)
     button_frame.grid(row = 4, column = 0)
     
     exit_button = Button(button_frame, text = "Cancel", command = conform_box.destroy)
     exit_button.grid(row = 0, column = 0)
     
     def conform(total_minutes, study_period_seconds, break_period_seconds, study_amount):
       update("mode", "ON")
       update("study_period", study_period_seconds)
       update("break_period", break_period_seconds)
       update("study_amount", study_amount)
       update("total_minutes", total_minutes)
       connection.commit()
       conform_box.destroy()
       root.destroy()
      
     conform_button = Button(button_frame, text = "Conform", command= lambda: conform(total_minutes, study_period_seconds, break_period_seconds, study_amount))
     conform_button.grid(row = 0, column = 1)

