
import sqlite3
import pygame

def get_values(cursor, select, tablename, column, equals):
  cursor.execute(f"SELECT {select} FROM {tablename} WHERE {column} = ?", (equals,))
  values = (str(cursor.fetchall()).strip("'()[],)"))
  return values

def get_self(cursor, select, tablename, type, numb):
   cursor.execute(f"SELECT {select} FROM {tablename} WHERE type = ? AND numb = ?", (type, numb,))
   values = (str(cursor.fetchall()).strip("'()[],)"))
   return values

def get_item(cursor, type):
   cursor.execute("SELECT filename FROM {} WHERE equipped = ? AND type = ?", ("EQUIPPED", type,))
   values = (str(cursor.fetchall()).strip("'()[],)"))
   return values
