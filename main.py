from imports import *
from ui import build_ui
from menu import create_menubar
from contacts import load_contacts, dump_contacts

commands = ["nick", "connect", "disconnect", "host"]
clientType = 1

def toOne():
    global clientType
    clientType = 0

def toTwo():
    global clientType
    clientType = 1

def connects(clientType):
    print("Connecting as", "Client" if clientType.get() == 0 else "Server")

if len(sys.argv) > 1 and sys.argv[1] == "-cli":
    print("Starting command line chat")
else:
    root, chat_box, entry, popup = build_ui(commands, toOne, toTwo, connects)
    create_menubar(root)
    load_contacts()
    root.mainloop()
    dump_contacts()
