from __future__ import annotations
from typing import TYPE_CHECKING

import json
import tkinter as tk

import os
from pathlib import Path
import platformdirs

if TYPE_CHECKING:
    from classes.elements.serverlist import ServerList
    from classes.upnp_wrapper import UPnPMapping
    from classes.server import Server

    from classes.elements.serverlisting import ServerListing

MAPPINGS:list[UPnPMapping] = []
SERVERS:list[Server] = []
SERVER_LISTINGS:list[ServerListing] = []

window:tk.Tk = None
pager:tk.Label = None

serverlist = []

externaddr = None

data_folder = platformdirs.user_data_path("UPnP-Server-Manager", "ms_kaylaa")
if not os.path.exists("./portable"):
    data_folder.mkdir(parents=True, exist_ok=True)
else:
    data_folder = Path.cwd()

config = data_folder / "config.json"

def saveserverlist():
    serverlist = []
    for server in SERVERS:
        serverlist.append(server.serialize())

    with open(config, 'w') as f:
        json.dump(serverlist, f, indent=4)

def PANIC_DELETE_ALL_MAPPINGS():
    # really should shut down servers first
    for server in [srv for srv in SERVERS if srv.running]:
        print(f"stopped server {server.title}")
        
        server.stop()

    # stopping a server closes its upnp mapping.
    # therefore, this runs for any remaining mapping
    # e.g. ones orphaned by a bug

    # if there's a mapping that the previous loop over servers missed, this'd kill it
    # i'm not the best programmer so this is like a little necessary

    for mapping in MAPPINGS:
        print(f"found orphaned mapping: {mapping!r}")
        
        mapping.delete()

    print("finished panicking")
        