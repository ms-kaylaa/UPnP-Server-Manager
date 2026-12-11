import globals
import validations
import tkinter as tk

from classes.server import Server
from tkinter import StringVar as SV, simpledialog, messagebox

class ConfigModal(tk.Toplevel):
    def __init__(self, parent:tk.Tk, server:Server):
        super().__init__(parent)
        self.resizable(False, False)
        self.title("Configure Server")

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
        self.columnconfigure(1, weight=1)

        self.server = server

        # take all the properties of the server for display later
        self.title = SV(value=server.title)
        self.runpath = SV(value=server.runpath)
        self.port = SV(value=server.port)
        self.externalport = SV(value=server.externalport)
        self.args = server.args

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

            text="Apply"
        )
        applybutton.config(command=self.apply)
        applybutton.place(
            relx=.025,
            rely=.975,

            relwidth=.45,

            anchor="sw"
        )

        deletebutton = tk.Button(
            self,

            text="Delete server",
            bg="#B10000",
            fg="#FFFFFF"
        )
        deletebutton.config(command=self.delete)
        deletebutton.place(
            relx=.975,
            rely=.975,

            relwidth=.45,

            anchor="se"
        )

        for row in range(grid.grid_size()[1]):
            grid.rowconfigure(row, pad=10)
        grid.columnconfigure(1,weight=1)
        

    def apply(self):
        # regurgitate all of the changed settings into the server
        self.server.title = self.title.get()
        self.server.runpath = self.runpath.get()
        self.server.port = int(self.port.get())
        self.server.externalport = int(self.externalport.get())
        self.server.args = self.args

        globals.saveserverlist()

        if self.server.serverentry:
            self.server.serverentry.refresh()

    def delete(self):
        if not messagebox.askyesno("Confirm", "Are you sure you want to delete this server?\nThis cannot be undone!"):
            return

        from classes.elements.serverlist import ServerList

        if self.server.running:
            self.server.stop()

        globals.SERVERS.remove(self.server)
        globals.saveserverlist()
        ServerList.instance.populate()

        self.destroy()