import globals

import subprocess
import threading
import os
import shlex
from pathlib import Path

import tkinter as tk

from upnp_wrapper import UPnPMapping

from enum import StrEnum
class ServerStatus(StrEnum):
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    STOPPED = "stopped"

class Server:
    def __init__(self, runpath, port, title, args=[]):
        self.runpath = runpath
        self.port = port
        self.title = title

        self.args = args

        self.status = ServerStatus.STOPPED
        self._detail = str(ServerStatus.STOPPED)

        self.runprocess:subprocess.Popen = None
        self.runthread:threading.Thread = None

        self.upnpmapping:UPnPMapping = None

        self._detaillistener:tk.Label | None = None

    @property
    def detail(self):
        return self._detail
    @detail.setter
    def detail(self, value):
        self._detail = value

        if self.detaillistener and self.detaillistener.winfo_exists():
            self.detaillistener.config(text=value)

    @property
    def detaillistener(self):
        return self._detaillistener
    @detaillistener.setter
    def detaillistener(self, value:tk.Label | None):
        self._detaillistener = value
        if not value:
            return

        def ondestroy(event):
            self.detaillistener = None

        value.bind("<Destroy>", ondestroy)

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
            self.upnpmapping = UPnPMapping(self.title, self.port)

            print(f"starting server with runpath {self.runpath}")
            print(f"runpath exists: {os.path.exists(self.runpath)}")
            
            # start the server!!
            cmd = f"\"{self.runpath}\" -console -port {self.port}"
            for arg in self.args:
                cmd += f" {arg}"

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