import sys


if not sys.hexversion > 0x03000000:
    version = 2
else:
    version = 3
if version == 3:
    from tkinter import *
    from tkinter.filedialog import asksaveasfilename
import tkinter as tk
from ttkbootstrap import *

import threading
import socket
import random
import math

if len(sys.argv) > 1 and sys.argv[1] == "-cli":
    print("Starting command line chat")
    isCLI = True
else:
    isCLI = False

# GLOBALS
commands = ["nick", "connect", "disconnect", "host"]
conn_array = []  # stores open sockets
secret_array = dict()  # key: the open sockets in conn_array,
# value: integers for encryption
username_array = dict()  # key: the open sockets in conn_array,
# value: usernames for the connection
contact_array = dict()  # key: ip address as a string, value: [port, username]

username = "Self"

location = 0
port = 0
top = ""

is_hinted = False

main_body_text = 0
# -GLOBALS-

# So,
#  x_encode your message with the key, then pass that to
#  refract to get a string out of it.
# To decrypt, pass the message back to x_encode, and then back to refract

def error_window(master, texty):
    """Launches a new window to display the message texty."""
    global isCLI
    if isCLI:
        from ui import writeToScreen
        writeToScreen(texty, "System")
    else:
        window = Toplevel(master)
        window.title("ERROR")
        window.grab_set()
        Label(window, text=texty).pack()
        go = Button(window, text="OK", command=window.destroy)
        go.pack()
        go.focus_set()

def options_sanitation(por, loc=""):
    """Checks to make sure the port and destination ip are both valid.
    Launches error windows if there are any issues.

    """
    from main import root
    if version == 2:
        from main import unicode
        por = unicode(por)
    if isCLI:
        root = 0
    if not por.isdigit():
        error_window(root, "Please input a port number.")
        return False
    if int(por) < 0 or 65555 < int(por):
        error_window(root, "Please input a port number between 0 and 65555")
        return False
    # if loc != "":
    #     from main import ip_process
    #     if not ip_process(loc.split(".")):
    #         error_window(root, "Please input a valid ip address.")
    #         return False
    return True

def writeToScreen(text, username=""):
    """Places text to main text body in format "username: text"."""
    global main_body_text
    global isCLI
    if isCLI:
        if username:
            print(username + ": " + text)
        else:
            print(text)
    else:
        main_body_text.config(state=NORMAL)
        main_body_text.insert(END, '\n')
        if username:
            main_body_text.insert(END, username + ": ")
        main_body_text.insert(END, text)
        main_body_text.yview(END)
        main_body_text.config(state=DISABLED)