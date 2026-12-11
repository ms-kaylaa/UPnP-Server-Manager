from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from classes.elements.serverlisting import ServerListing

import globals

import os
import shlex
import subprocess
import threading

from pathlib import Path
from tkinter import messagebox

from enums import ServerStatus
from classes.upnp_wrapper import UPnPMapping, UPnPNotReadyError

class Server:
    def __init__(self, runpath, port, externalport, title, args=[]):
        self.runpath = runpath
        self.port = port
        self.externalport = externalport
        self._title = title

        self.args:list[str] = args

        self._status = ServerStatus.STOPPED
        self._detail = str(ServerStatus.STOPPED)

        self.runprocess:subprocess.Popen = None
        self.runthread:threading.Thread = None

        self.upnpmapping:UPnPMapping = None

    @property
    def serverentry(self) -> ServerListing | None:
        for serverlisting in globals.SERVER_LISTINGS:
            if serverlisting.server == self:
                return serverlisting

        return None

    @property
    def title(self):
        return self._title
    @title.setter
    def title(self, value):
        self._title = value

        if self.serverentry:
            self.serverentry.titlelabel.config(text=value)

    @property
    def status(self):
        return self._status
    @status.setter
    def status(self, value):
        self._status = value

        if self.serverentry:
            if value == ServerStatus.RUNNING or value == ServerStatus.STARTING:
                self.serverentry.startstopbutton.config(text="stop")
            else:
                self.serverentry.startstopbutton.config(text="start")

    @property
    def detail(self):
        return self._detail
    @detail.setter
    def detail(self, value):
        self._detail = value

        if self.serverentry:
            self.serverentry.statuslabel.config(text=value.capitalize())

    def setstatus(self, status:ServerStatus, detail=""):
        self.status = status

        if detail != "":
            self.detail = detail
        else:
            self.detail = str(self.status)

    def start(self):
        if self.running:
            raise RuntimeError("Server is running")

        def _start():
            self.setstatus(ServerStatus.STARTING, "configuring upnp")
            try:
                self.upnpmapping = UPnPMapping(self.title, self.port, self.externalport)
            except UPnPNotReadyError:
                print("upnp not ready")
                messagebox.showerror("UPnP Not Ready", "UPnP has not finished discovery yet. Try again in a few seconds.")
                self.setstatus(ServerStatus.STOPPED)
                return

            print(f"starting server with runpath {self.runpath}")
            print(f"runpath exists: {os.path.exists(self.runpath)}")
            
            # start the server!!
            cmd = f"\"{self.runpath}\" -console"
            for arg in self.args:
                cmd += f" {arg.replace("{port}", str(self.port))}"

            shlexed = shlex.split(cmd)
            print(f"shlexed: {shlexed}")

            cwd = Path(self.runpath).parent
            print(f"cwd: {cwd}")

            self.runprocess = subprocess.Popen(
                shlexed,
                cwd=cwd,
                creationflags=subprocess.CREATE_NEW_CONSOLE
            )
            self.setstatus(ServerStatus.RUNNING)

            print(f"should be reachable on {globals.externaddr}:{self.upnpmapping.externalport}")
            print("waiting for process to end")
            self.runprocess.wait()

            print(f"return code: {self.runprocess.returncode}")

            self.setstatus(ServerStatus.STOPPING, "closing upnp mapping")
            self.upnpmapping.delete()

            print("done")
            self.setstatus(ServerStatus.STOPPED)

        self.runthread = threading.Thread(target=_start)
        self.runthread.start()

    def stop(self):
        if not self.running:
            raise RuntimeError("Server is not running")

        self.setstatus(ServerStatus.STOPPING, "terminating server process")
        self.runprocess.terminate()

    @property
    def running(self):
        return self.status == ServerStatus.RUNNING

    def serialize(self):
        return {
            "runPath": self.runpath,
            "port": self.port,
            "externalPort": self.externalport,
            "title": self.title,

            "args": self.args
        }