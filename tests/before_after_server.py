"""The service started for the before/after comparison: free local port, empty data folder, no login, no price check. Nothing leaves the
machine: every connection elsewhere is refused in this process, background threads included. Prints its address once it answers."""
import os
import socket
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.getcwd())
with socket.socket() as s:
    s.bind(("127.0.0.1", 0))
    PORT = s.getsockname()[1]
os.environ.update(PORT=str(PORT), CHEMIN_DONNEES=tempfile.mkdtemp(), AUTH_DESACTIVEE="1", RELEVE_HEURES="0")


def local_only(event, args):
    """Refuses any name lookup or connection beyond this machine (the brand logos are fetched 30 s after the start, whatever the settings)."""
    host = args[1][0] if event == "socket.connect" and isinstance(args[1], tuple) else args[0] if event == "socket.getaddrinfo" else None
    if host not in (None, "127.0.0.1", "localhost", "0.0.0.0", "::", "::1", ""):
        raise PermissionError(f"before/after: no connection outside this machine ({host})")


sys.addaudithook(local_only)


def announce():
    for _ in range(200):
        try:
            socket.create_connection(("127.0.0.1", PORT), 1).close()
        except OSError:
            time.sleep(0.1)
        else:
            print(f"http://127.0.0.1:{PORT}", flush=True)
            return
    print("the service does not answer on its port", file=sys.stderr, flush=True)
    os._exit(1)


if __name__ == "__main__":
    from app import serveur
    threading.Thread(target=announce, daemon=True).start()
    serveur.main()
