import globals

import tkinter as tk
from tkinter import font as tkfont

from classes.elements.serverlist import ServerList
from classes.elements.modals.newservermodal import NewServerModal

WIDTH = 800
HEIGHT = 600

def makewindow():
    window = tk.Tk()
    window.title("UPnP Server Manager")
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

    def _makeaddmodal():
        NewServerModal(window)
    panicbutton = tk.Button(
        window,

        # text="PANIC DELETE ALL UPNP MAPPINGS AND SHUTDOWN ALL SERVERS",
        # command=globals.PANIC_DELETE_ALL_MAPPINGS,

        text="Add server",
        command=_makeaddmodal,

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

    pager = tk.Label(
        window,

        fg="#A0A0A0",
        text="0/0",
        justify="center"
    )
    pager.place(
        relx=.5,
        rely=.95,

        anchor="n"
    )
    globals.pager = pager

    serverlist = ServerList(window)
    serverlist.place(relwidth=1, relheight=.8)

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
    leftbutton.config(command=serverlist.last_page)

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
    rightbutton.config(command=serverlist.next_page)

    return window