import globals
from server import Server

import windowhandler

import json
import os

if not os.path.exists("./config.json"):
    with open("config.json", 'w') as f:
        json.dump([], f, indent=4)

# load servers
with open("config.json") as f:
    globals.serverlist = json.load(f)

for server in globals.serverlist:
    globals.SERVERS.append(
        Server(server["runPath"], server["port"], server["title"], server["args"])
    )

print(globals.SERVERS)

window = windowhandler.makewindow()
window.mainloop()

globals.PANIC_DELETE_ALL_MAPPINGS() # JUUUUUST to make sure!