import globals
import validations
import tkinter as tk

from classes.elements.serverlist import ServerList
from classes.server import Server
from tkinter import StringVar as SV, simpledialog

class NewServerModal(tk.Toplevel):
    def __init__(self, parent:tk.Tk):
        super().__init__(parent)
        self.resizable(False, False)
        self.title("Add Server")

        self.width = 400
        self.height = 500

        # center over parent
        wwid = parent.winfo_width()
        whei = parent.winfo_height()
        wx = parent.winfo_x()
        wy = parent.winfo_y()

        x = wx + (wwid - self.width) // 2
        y = wy + (whei - self.height) // 2

        self.geometry(f"{self.width}x{self.height}+{x}+{y}")

        self.title = SV()
        self.runpath = SV()
        self.port = SV()
        self.externalport = SV()
        self.args = []

        # make this window required and always-on-top
        self.transient(parent)
        self.grab_set()

        # build options
        grid = tk.Frame(self)
        grid.pack(fill="x", pady=10)

        font = ("Segoe UI", 16)
        titlelabel = tk.Label(
            grid,

            font=font,
            text="Title:"
        )
        titlelabel.grid(row=0,column=0)

        titleentry = tk.Entry(
            grid,

            font=font,
            textvariable=self.title
        )
        titleentry.grid(row=0,column=1,sticky="ew")

        runpathlabel = tk.Label(
            grid,

            font=font,
            text="Run path:"
        )
        runpathlabel.grid(row=1,column=0)

        runpathentry = tk.Entry(
            grid,

            textvariable=self.runpath
        )
        runpathentry.grid(row=1,column=1,sticky="ew")

        portlabel = tk.Label(
            grid,

            font=font,
            text="Internal Port:"
        )
        portlabel.grid(row=2,column=0)

        portentry = tk.Entry(
            grid,

            font=font,

            validate="key",
            validatecommand=(validations.numbersonly, "%S"),

            textvariable=self.port
        )
        portentry.grid(row=2,column=1,sticky="ew")

        extportlabel = tk.Label(
            grid,

            font=font,
            text="External Port:"
        )
        extportlabel.grid(row=3,column=0)

        extportentry = tk.Entry(
            grid,

            font=font,

            validate="key",
            validatecommand=(validations.numbersonly, "%S"),

            textvariable=self.externalport
        )
        extportentry.grid(row=3,column=1,sticky="ew")

        argslabelframe = tk.LabelFrame(
            self,

            fg="#A0A0A0",
            text="CLI Args"
        )
        argslabelframe.pack(fill="x")

        argslistbox = tk.Listbox(
            argslabelframe,

            selectmode="single"
        )
        argslistbox.pack(fill="both", expand=True)

        for arg in self.args:
            argslistbox.insert("end", arg)

        buttonsparent = tk.Frame(
            self
        )
        buttonsparent.pack()

        newargbutton = tk.Button(
            buttonsparent,

            text="Add argument"
        )
        newargbutton.pack(side="left")

        def _newarg():
            inp = simpledialog.askstring("Input Argument", "Enter your argument below\nYou can use {port} as a find-and-replace for the internal port.")
            if inp:
                self.args.append(inp)
                argslistbox.insert("end", inp)
        newargbutton.config(command=_newarg)

        delargbutton = tk.Button(
            buttonsparent,

            text="Delete selected argument"
        )
        delargbutton.pack(side="right")

        def _delarg():
            selected = list(argslistbox.curselection())
            if len(selected) == 0:
                return
            
            selected = selected[0]

            removing = argslistbox.get(selected)
            argslistbox.delete(selected)
            self.args.remove(removing)
        delargbutton.config(command=_delarg)

        applybutton = tk.Button(
            self,

            text="Create"
        )
        applybutton.config(command=self.create)
        applybutton.place(
            relx=.025,
            rely=.975,

            relwidth=.45,

            anchor="sw"
        )

        cancelbutton = tk.Button(
            self,

            text="Cancel"
        )
        cancelbutton.config(command=self.destroy)
        cancelbutton.place(
            relx=.975,
            rely=.975,

            relwidth=.45,

            anchor="se"
        )

        for row in range(grid.grid_size()[1]):
            grid.rowconfigure(row, pad=10)
        grid.columnconfigure(1,weight=1)
        

    def create(self):
        newserver = Server(
            self.runpath.get(),
            int(self.port.get()),
            int(self.externalport.get()),
            self.title.get(),
            self.args    
        )

        globals.SERVERS.append(newserver)
        globals.saveserverlist()
        ServerList.instance.populate()

        self.destroy()

