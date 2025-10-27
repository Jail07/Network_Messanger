from commands import processUserCommands, processFlag
from imports import *
from network import netThrow
from server_client import Client, Server


def client_options_window(master):
    """Launches client options window for getting destination hostname
    and port.

    """
    top = Toplevel(master)
    top.title("Connection options")
    top.protocol("WM_DELETE_WINDOW", lambda: optionDelete(top))
    top.grab_set()
    Label(top, text="Server IP:").grid(row=0)
    location = Entry(top)
    location.grid(row=0, column=1)
    location.focus_set()
    Label(top, text="Port:").grid(row=1)
    port = Entry(top)
    port.grid(row=1, column=1)
    go = Button(top, text="Connect", command=lambda:
    client_options_go(location.get(), port.get(), top))
    go.grid(row=2, column=1)

def client_options_go(dest, port, window):
    "Processes the options entered by the user in the client options window."""
    if options_sanitation(port, dest):
        if not isCLI:
            window.destroy()
        Client(dest, int(port)).start()
    elif isCLI:
        sys.exit(1)

def server_options_window(master):
    """Launches server options window for getting port."""
    top = Toplevel(master)
    top.title("Connection options")
    top.grab_set()
    top.protocol("WM_DELETE_WINDOW", lambda: optionDelete(top))
    Label(top, text="Port:").grid(row=0)
    port = Entry(top)
    port.grid(row=0, column=1)
    port.focus_set()
    go = Button(top, text="Launch", command=lambda:
                server_options_go(port.get(), top))
    go.grid(row=1, column=1)


def server_options_go(port, window):
    """Processes the options entered by the user in the
    server options window.

    """
    if options_sanitation(port):
        if not isCLI:
            window.destroy()
        Server(int(port)).start()
    elif isCLI:
        sys.exit(1)


def username_options_window(master):
    """Launches username options window for setting username."""
    top = Toplevel(master)
    top.title("Username options")
    top.grab_set()
    Label(top, text="Username:").grid(row=0)
    name = Entry(top)
    name.focus_set()
    name.grid(row=0, column=1)
    go = Button(top, text="Change", command=lambda:
    username_options_go(name.get(), top))
    go.grid(row=1, column=1)


def username_options_go(name, window):
    """Processes the options entered by the user in the
    server options window.

    """
    processUserCommands("nick", [name])
    window.destroy()





def optionDelete(window):
    from main import connecter
    connecter.config(state=NORMAL)
    window.destroy()


# places the text from the text bar on to the screen and sends it to
# everyone this program is connected to
def placeText(text):
    """Places the text from the text bar on to the screen and sends it to
    everyone this program is connected to.

    """
    global conn_array
    global secret_array
    global username
    writeToScreen(text, username)
    for person in conn_array:
        netThrow(person, secret_array[person], text)





def processUserText(event):
    """Takes text from text bar input and calls processUserCommands if it
    begins with '/'.

    """
    from main import text_input
    data = text_input.get()
    if data[0] != "/":  # is not a command
        placeText(data)
    else:
        if data.find(" ") == -1:
            command = data[1:]
        else:
            command = data[1:data.find(" ")]
        params = data[data.find(" ") + 1:].split(" ")
        processUserCommands(command, params)
    text_input.delete(0, END)


def processUserTextHighlight(event):
    """Takes text from text bar input and highlights entry if it
    begins with '/'.

    """
    global is_hinted
    from main import text_input
    data = text_input.get()
    if len(data) > 0:
        if data[0] != "/":  # is not a command
            text_input.config(background="#ffffff")
        else:
            text_input.config(background="#ffdfcf")
    else:  # there is no any text
        text_input.config(background="#ffffff")
    if len(data) == 1 and not is_hinted:
        if data[0] == "/":  # is not a command
            showCommandHint()
            is_hinted = True
    if len(data) == 0:
        is_hinted = False


def showCommandHint():
    """When this function invoked a popup will have shown to user
    that contains list of commands

    """
    try:
        from main import popup
        from main import text_input
        popup.tk_popup(text_input.winfo_rootx(), text_input.winfo_rooty())
    finally:
        popup.grab_release()


def complete(index, array):
    from main import text_input
    text_input.insert(1, array[index])


def processUserInput(text):
    """ClI version of processUserText."""
    if text[0] != "/":
        placeText(text)
    else:
        if text.find(" ") == -1:
            command = text[1:]
        else:
            command = text[1:text.find(" ")]
        params = text[text.find(" ") + 1:].split(" ")
        processUserCommands(command, params)







# def connects(clientType):
#     global conn_array
#     from main import connecter
#     connecter.config(state=DISABLED)
#     if len(conn_array) == 0:
#         if clientType == 0:
#             from main import root
#             client_options_window(root)
#         if clientType == 1:
#             server_options_window(root)
#     else:
#         # connecter.config(state=NORMAL)
#         for connection in conn_array:
#             connection.send("-001".encode())
#         processFlag("-001")


def build_ui(commands, toOne, toTwo, connects):
    root = Window(themename="darkly")
    root.title("Chat Messenger")
    root.geometry("720x520")

    # ---------- Верхняя панель ----------
    top_frame = ttk.Frame(root)
    top_frame.pack(fill=X, padx=10, pady=8)

    ttk.Label(top_frame, text="You", font=("Segoe UI", 12, "bold")).pack(side="left")
    ttk.Button(top_frame, text="Connect", bootstyle=PRIMARY).pack(side="right", padx=5)

    # ---------- Основное тело ----------
    chat_frame = ttk.Frame(root)
    chat_frame.pack(fill=BOTH, expand=True, padx=10, pady=(0, 10))

    chat_box = tk.Text(
        chat_frame,
        wrap="word",
        bg="#1e1e1e",
        fg="#ffffff",
        insertbackground="#ffffff",
        relief="flat",
        font=("Segoe UI", 11),
        state="disabled",
    )
    chat_box.pack(fill=BOTH, expand=True, side="left", padx=(0, 10))

    scrollbar = ttk.Scrollbar(chat_frame, command=chat_box.yview)
    scrollbar.pack(side="right", fill="y")
    chat_box.config(yscrollcommand=scrollbar.set)

    # ---------- Поле ввода ----------
    bottom_frame = ttk.Frame(root)
    bottom_frame.pack(fill=X, padx=10, pady=(0, 10))

    message_var = tk.StringVar()
    entry = ttk.Entry(bottom_frame, textvariable=message_var, font=("Segoe UI", 11))
    entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

    ttk.Button(bottom_frame, text="Send", bootstyle=SUCCESS).pack(side="right")

    # ---------- Всплывающее меню команд ----------
    popup = tk.Menu(root, tearoff=0, bg="#2b2b2b", fg="#ffffff")
    for cmd in commands:
        popup.add_command(label=f"/{cmd}", command=lambda c=cmd: entry.insert("end", f"/{c} "))
    chat_box.bind("<Button-3>", lambda e: popup.tk_popup(e.x_root, e.y_root))

    # ---------- Радиокнопки ----------
    statusConnect = StringVar()
    statusConnect.set("Connect")
    clientType = tk.IntVar(value=1)
    ttk.Radiobutton(root, text="Client", variable=clientType, value=0, command=toOne).pack(anchor=E)
    ttk.Radiobutton(root, text="Server", variable=clientType, value=1, command=toTwo).pack(anchor=E)
    ttk.Button(root, textvariable=statusConnect, bootstyle=INFO,
               command=lambda: connects(clientType)).pack()

    return root, chat_box, entry, popup