import tkinter as tk
import globals

import math

from classes.elements.serverlisting import ServerListing

MAX_SERVERS_PER_PAGE = 6

class ServerList(tk.LabelFrame):
    instance = None

    def __init__(self, parent):
        super().__init__(
            parent,
            
            # borderwidth=4,
            # relief="groove"
            
            text="Server List",
            fg="#A0A0A0",
            
            borderwidth=2,
            relief="groove"
        )

        self.page = 0
        self.change_page(0)

        ServerList.instance:ServerList = self

    def populate(self):
        # clear potential existing listings
        for widget in self.winfo_children():
            widget.destroy()

        startidx = self.page * MAX_SERVERS_PER_PAGE
        stopidx = min(startidx + MAX_SERVERS_PER_PAGE, len(globals.SERVERS))

        for i in range(startidx, stopidx):
            newframe = ServerListing(self, i)
            newframe.place(relwidth=1,relheight=1/MAX_SERVERS_PER_PAGE,rely=(i%MAX_SERVERS_PER_PAGE)/MAX_SERVERS_PER_PAGE)

    def change_page(self, by):
        self.page += by
        if self.page < 0:
            self.page = self.maxpage
        if self.page > self.maxpage:
            self.page = 0

        globals.pager.config(text=f"{self.page+1}/{self.maxpage+1}")

        self.populate()

    def next_page(self):
        self.change_page(1)
    def last_page(self):
        self.change_page(-1)

    @property
    def maxpage(self):
        return math.ceil(len(globals.SERVERS) / MAX_SERVERS_PER_PAGE) - 1 # 0-indexed