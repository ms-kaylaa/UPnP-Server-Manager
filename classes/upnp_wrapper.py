import globals
import miniupnpc

upnp = miniupnpc.UPnP()
upnp.discoverdelay = 2000
print(f"upnp devices: {upnp.discover()}")
upnp.selectigd()

local_ip = upnp.lanaddr

print(f"lanaddr: {local_ip}")
print(f"external address: {upnp.externalipaddress()}")

globals.externaddr = upnp.externalipaddress()

class UPnPMapping:
    def __init__(self, title, port, externalport, method="UDP"):
        self.title = title
        self.port = port
        self.method = method
        self.externalport = externalport

        self.made = False

        print(f"checking that no mapping already exists for this port/method ({self.port}/{self.method})")
        existing = upnp.getspecificportmapping(self.port, self.method)

        print(f"existing: {existing!r}")
        print(f"local ip: {local_ip}")

        if existing:
            raise MappingAlreadyExistsError(self.port, self.method)

        self.mapping = None

        try:
            self.mapping = upnp.addportmapping(
                self.externalport,
                self.method,
                local_ip,
                self.port,
                self.title,
                "" # i literally do not know what this argument does
            )
        except Exception as e:
            raise UPnPError(
                f"Router rejected {self.method} port {self.port}: {e}"
            ) from e
            
        if not self.mapping:
            raise UPnPError("Router failed to confirm UPnP binding")

        self.made = True
        globals.MAPPINGS.append(self)

    def delete(self):
        if not self.made:
            raise UPnPError("Attempted to delete disconnected mapping")

        upnp.deleteportmapping(self.externalport, self.method)
        self.made = False

        print(f"closed external port {self.externalport}/{self.method}")

        globals.MAPPINGS.remove(self)


# exceptions
class UPnPError(Exception):
    def __init__(self, *args):
        super().__init__(*args)

class MappingAlreadyExistsError(UPnPError):
    def __init__(self, port, method, *args):
        self.port = port
        self.method = method

        super().__init__(*args)