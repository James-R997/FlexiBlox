#!/bin/python3
from datetime import date
import os

try:
    today           = date.today()
    formattedDate   = today.strftime("%b %d, %Y").upper()

    username    = os.getlogin()
    FILEPATH    = f"/home/{username}/Productivity/Score/myDailyScore.csv" 
    score       = input("Enter Your Score: ")
    note        = input("What happened today (Note, optional): ")


    with open(FILEPATH, "a") as f:
        if note != "":
            f.write(f"[{formattedDate}]: {score} | {note}\n")
        else: 
            f.write(f"[{formattedDate}]: {score}\n")
except KeyboardInterrupt:
    print("\n\nBye :)\n")


