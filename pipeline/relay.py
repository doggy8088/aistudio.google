"""Local CONNECT relay: Chromium won't send proxy auth preemptively, and the
egress proxy 403s unauthenticated CONNECTs instead of issuing a 407.
This relay accepts unauthenticated CONNECTs on 127.0.0.1 and forwards them
to the egress proxy with the Proxy-Authorization header injected.
Start it in-process (start_relay()) so it inherits the current env token.
"""
import base64
import os
import socket
import threading
from urllib.parse import urlparse

PORT = 18899


def _egress():
    u = urlparse(os.environ.get("https_proxy") or os.environ["HTTPS_PROXY"])
    auth = base64.b64encode(f"{u.username}:{u.password}".encode()).decode()
    return u.hostname, u.port, auth


def _pipe(a, b):
    try:
        while True:
            data = a.recv(65536)
            if not data:
                break
            b.sendall(data)
    except OSError:
        pass
    finally:
        for s in (a, b):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass


def _handle(client):
    try:
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = client.recv(4096)
            if not chunk:
                client.close()
                return
            buf += chunk
        head, rest = buf.split(b"\r\n\r\n", 1)
        line = head.split(b"\r\n")[0].decode("latin-1")
        method, target, _ = line.split(" ", 2)
        if method != "CONNECT":
            client.sendall(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n")
            client.close()
            return
        host, port, auth = _egress()
        upstream = None
        for fam, typ, proto, _, addr in socket.getaddrinfo(host, port, 0, socket.SOCK_STREAM):
            try:
                upstream = socket.socket(fam, typ, proto)
                upstream.connect(addr)
                break
            except OSError:
                if upstream:
                    upstream.close()
                upstream = None
        if upstream is None:
            client.sendall(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
            client.close()
            return
        req = (
            f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\n"
            f"Proxy-Authorization: Basic {auth}\r\n"
            "Proxy-Connection: keep-alive\r\n\r\n"
        ).encode()
        upstream.sendall(req)
        resp = b""
        while b"\r\n\r\n" not in resp:
            chunk = upstream.recv(4096)
            if not chunk:
                break
            resp += chunk
        status = resp.split(b"\r\n")[0]
        if b" 200 " not in status:
            client.sendall(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
            client.close()
            upstream.close()
            return
        client.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")
        if rest:
            upstream.sendall(rest)
        t = threading.Thread(target=_pipe, args=(client, upstream), daemon=True)
        t.start()
        _pipe(upstream, client)
    except OSError:
        try:
            client.close()
        except OSError:
            pass


_started = False


def start_relay():
    global _started
    if _started:
        return PORT
    _started = True
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", PORT))
    srv.listen(64)

    def serve():
        while True:
            try:
                c, _ = srv.accept()
            except OSError:
                return
            threading.Thread(target=_handle, args=(c,), daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()
    return PORT
