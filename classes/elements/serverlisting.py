import globals
import tkinter as tk

from tkinter import messagebox
import pyperclip

from enums import ServerStatus

from classes.elements.modals.configmodal import ConfigModal

class ServerListing(tk.Frame):
    def __init__(self, parent, serveridx):
        super().__init__(
            parent,

            borderwidth=2,
            relief="groove"
        )

        self.serveridx = serveridx
        self.server = globals.SERVERS[serveridx]

        self.titlelabel = tk.Label(
            self,

            text=self.server.title,
            font=("Segoe UI", 20),
            justify="left",
            anchor="w"
        )
        self.titlelabel.place(
            relx=0,
            rely=0,

            relwidth=.2,
            relheight=1
        )

        self.statuslabel = tk.Label(
            self,
            text=self.server.detail.capitalize()
        )
        self.statuslabel.place(
            relx=.2,
            rely=0,
        
            relwidth=.3,
            relheight=1
        )

        self.controlsframe = tk.Frame(
            self
        )
        self.controlsframe.place(
            relx=.5,
            rely=0,

            relwidth=.5,
            relheight=1
        )

        self.startstopbutton = tk.Button(
            self.controlsframe,

            text="Start",
            width=40,
            height=3
        )
        self.startstopbutton.pack(side="right", padx=5)

        def startstopclick():
            if self.server.status == ServerStatus.STOPPED:
                self.server.start()
            elif self.server.status == ServerStatus.RUNNING:
                self.server.stop()
        self.startstopbutton.config(command=startstopclick)

        self.extrabuttonsframe = tk.Frame(
            self.controlsframe
        )
        self.extrabuttonsframe.pack(expand=True)

        self.configbutton = tk.Button(
            self.extrabuttonsframe,
        
            text="Config"
        )
        self.configbutton.pack(pady=5)

        def _makeconfigmodal():
            ConfigModal(globals.window, self.server)

        self.configbutton.config(command=_makeconfigmodal)

        self.copybutton = tk.Button(
            self.extrabuttonsframe,

            text="Copy IP:Port"
        )
        self.copybutton.pack(pady=5)

        def _copy():
            if not globals.externaddr:
                messagebox.showerror("Failed to copy", "External address has not been determined")
                return

            pyperclip.copy(str(globals.externaddr) + ":" + str(self.server.externalport))
            messagebox.showinfo("Success", "IP and port copied to clipboard!")

        self.copybutton.config(command=_copy)

        globals.SERVER_LISTINGS.append(self)
        def _remove(e):
            globals.SERVER_LISTINGS.remove(self)
        self.bind("<Destroy>", _remove)

    def refresh(self):
        self.titlelabel.config(text=self.server.title)