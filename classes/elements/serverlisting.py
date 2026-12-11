import globals
import tkinter as tk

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
            text=self.server.detail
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

            text="start",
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

        self.configbutton = tk.Button(
            self.controlsframe,
        
            text="config"
        )
        self.configbutton.pack(side="right", padx=5)

        def _makeconfigmodal():
            ConfigModal(globals.window, self.server)

        self.configbutton.config(command=_makeconfigmodal)

        globals.SERVER_LISTINGS.append(self)
        def _remove(e):
            globals.SERVER_LISTINGS.remove(self)
        self.bind("<Destroy>", _remove)

    def refresh(self):
        self.titlelabel.config(text=self.server.title)