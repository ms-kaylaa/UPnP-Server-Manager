import globals
from classes.server import Server

import windowhandler
import validations

import json
import os

if not globals.config.exists():
    with open(globals.config, 'w') as f:
        json.dump([], f, indent=4)

# load servers
with open(globals.config) as f:
    globals.serverlist = json.load(f)

for server in globals.serverlist:
    globals.SERVERS.append(
        Server(server["runPath"], server["port"], server["externalPort"] if "externalPort" in server else 44444, server["title"], server["args"])
    )

print(globals.SERVERS)

window = windowhandler.makewindow()
globals.window = window
validations.register(window)

window.mainloop()

globals.PANIC_DELETE_ALL_MAPPINGS() # JUUUUUST to make sure!