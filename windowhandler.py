import globals

from server import Server, ServerStatus

import tkinter as tk
from tkinter import font as tkfont

WIDTH = 800
HEIGHT = 600

def makeconfigpopup():
    pass

def makeaddserverpopup():
    pass

def makeserverframe(parent, idx:int) -> tk.Frame:
    server = globals.SERVERS[idx]

    frame = tk.Frame(
        parent, 

        borderwidth=2,
        relief="groove"
    )
    setattr(frame, "serveridx", idx)

    label = tk.Label(
        frame,

        text=server.title,
        font=("Segoe UI", 20),
        justify="left",
        anchor="w"
    )
    label.place(
        relx=0,
        rely=0,

        relwidth=.2,
        relheight=1
    )

    status = tk.Label(
        frame,
        text=server.detail
    )
    status.place(
        relx=.2,
        rely=0,

        relwidth=.3,
        relheight=1
    )
    server.detaillistener = status

    controlsframe = tk.Frame(
        frame
    )
    controlsframe.place(
        relx=.5,
        rely=0,

        relwidth=.5,
        relheight=1
    )

    startstopbutton = tk.Button(
        controlsframe,

        text="start",
        width=40,
        height=3
    )
    startstopbutton.pack(side="right", padx=5)

    def startstopclick():
        if server.status == ServerStatus.STOPPED:
            server.start()
            startstopbutton.config(text="stop")
        elif server.status == ServerStatus.RUNNING:
            server.stop()
            startstopbutton.config(text="start")
    startstopbutton.config(command=startstopclick)

    configbutton = tk.Button(
        controlsframe,
    
        text="config"
    )
    configbutton.pack(side="right", padx=5)

    return frame

def makewindow():
    window = tk.Tk()
    window.title("AWESOME SERVER MANAGER 900")
    window.update_idletasks()

    # change the font
    font = tkfont.nametofont("TkDefaultFont")
    font.configure(
        family="Segoe UI"
    )

    # center
    swid = window.winfo_screenwidth()
    shei = window.winfo_screenheight()

    posx = (swid - WIDTH) // 2
    posy = (shei - HEIGHT) // 2

    # size + apply position
    window.geometry(f"{WIDTH}x{HEIGHT}+{posx}+{posy}")

    # apply padding to the entire thing
    window.config(padx=5,pady=5)

    frame = tk.LabelFrame(
        window,

        # borderwidth=4,
        # relief="groove"

        text="Server List",
        fg="#A0A0A0",

        borderwidth=2,
        relief="groove"
    )
    frame.place(relwidth=1, relheight=.8)

    for i, srv in enumerate(globals.SERVERS):
        newframe = makeserverframe(frame, i)
        newframe.place(relwidth=1,relheight=1/5,rely=(i%5)/5)

    panicbutton = tk.Button(
        window,

        text="PANIC DELETE ALL UPNP MAPPINGS AND SHUTDOWN ALL SERVERS",
        command=globals.PANIC_DELETE_ALL_MAPPINGS,

        borderwidth=3,
        relief="raised"
    )
    panicbutton.place(
        relwidth=.6,
        relheight=.1,

        relx=.5,
        rely=.9,

        anchor="center"
    )

    leftbutton = tk.Button(
        window,

        text="<",

        borderwidth=3,
        relief="raised"
    )
    leftbutton.place(
        relx=.1,
        rely=.9,

        width=32,
        height=32,

        anchor="center"
    )

    rightbutton = tk.Button(
        window,

        text=">",

        borderwidth=3,
        relief="raised"
    )
    rightbutton.place(
        relx=.9,
        rely=.9,

        width=32,
        height=32,

        anchor="center"
    )

    return window