import base64
import hashlib
import json
import os
import secrets
import socket
import ssl
import time

_P = 2**256 - 2**32 - 977
_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
_G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)
CHARSET = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
DEFAULT_RELAYS = (
    "wss://relay.damus.io",
    "wss://nos.lol",
    "wss://relay.nostr.band",
)
TAGS = [["t", "ai"], ["t", "automation"], ["t", "earning"]]


def _tagged_hash(tag: str, msg: bytes) -> bytes:
    tag_hash = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(tag_hash + tag_hash + msg).digest()


def _point_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    if p1[0] == p2[0] and p1[1] != p2[1]:
        return None
    if p1 == p2:
        lam = (3 * p1[0] * p1[0] * pow(2 * p1[1], _P - 2, _P)) % _P
    else:
        lam = ((p2[1] - p1[1]) * pow((p2[0] - p1[0]) % _P, _P - 2, _P)) % _P
    x = (lam * lam - p1[0] - p2[0]) % _P
    y = (lam * (p1[0] - x) - p1[1]) % _P
    return (x, y)


def _point_mul(p, n):
    result = None
    for i in range(256):
        if (n >> i) & 1:
            result = _point_add(result, p)
        p = _point_add(p, p)
    return result


def _lift_x(x: int):
    y_sq = (pow(x, 3, _P) + 7) % _P
    y = pow(y_sq, (_P + 1) // 4, _P)
    if pow(y, 2, _P) != y_sq:
        return None
    return (x, y if y % 2 == 0 else _P - y)


def _has_even_y(p) -> bool:
    return p[1] % 2 == 0


def pubkey_hex(sk_hex: str) -> str:
    d = int(sk_hex, 16)
    if not 1 <= d < _N:
        raise ValueError("private key range fail")
    return "%064x" % _point_mul(_G, d)[0]


def sign(msg: bytes, sk_hex: str) -> str:
    d0 = int(sk_hex, 16)
    if not 1 <= d0 < _N:
        raise ValueError("private key range fail")
    point = _point_mul(_G, d0)
    d = d0 if _has_even_y(point) else _N - d0
    pk = point[0].to_bytes(32, "big")
    aux = secrets.token_bytes(32)
    t = d ^ int.from_bytes(_tagged_hash("BIP0340/aux", aux), "big")
    rand = _tagged_hash("BIP0340/nonce", t.to_bytes(32, "big") + pk + msg)
    k0 = int.from_bytes(rand, "big") % _N
    if k0 == 0:
        raise ValueError("nonce fail")
    r_point = _point_mul(_G, k0)
    k = k0 if _has_even_y(r_point) else _N - k0
    e = int.from_bytes(
        _tagged_hash("BIP0340/challenge", r_point[0].to_bytes(32, "big") + pk + msg), "big"
    ) % _N
    sig = (k + e * d) % _N
    return (r_point[0].to_bytes(32, "big") + sig.to_bytes(32, "big")).hex()


def verify(msg: bytes, sig_hex: str, pk_hex: str) -> bool:
    r = int(sig_hex[:64], 16)
    s = int(sig_hex[64:], 16)
    if not 1 <= s < _N or r >= _P:
        return False
    point = _lift_x(int(pk_hex, 16))
    if point is None:
        return False
    e = int.from_bytes(
        _tagged_hash("BIP0340/challenge", r.to_bytes(32, "big") + bytes.fromhex(pk_hex) + msg),
        "big",
    ) % _N
    result = _point_add(_point_mul(_G, s), _point_mul(point, _N - e))
    if result is None or not _has_even_y(result) or result[0] != r:
        return False
    return True


def _bech32_polymod(values: list) -> int:
    gen = [0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3]
    chk = 1
    for value in values:
        top = chk >> 25
        chk = ((chk & 0x1FFFFFF) << 5) ^ value
        for i in range(5):
            if (top >> i) & 1:
                chk ^= gen[i]
    return chk


def _bech32_hrp_expand(hrp: str) -> list:
    return [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]


def _bech32_decode(bech: str):
    if any(ord(c) < 33 or ord(c) > 126 for c in bech):
        return None, None
    bech = bech.lower()
    pos = bech.rfind("1")
    if pos < 1 or pos + 7 > len(bech) or len(bech) > 90:
        return None, None
    hrp = bech[:pos]
    data = []
    for c in bech[pos + 1 :]:
        idx = CHARSET.find(c)
        if idx == -1:
            return None, None
        data.append(idx)
    if _bech32_polymod(_bech32_hrp_expand(hrp) + data) != 1:
        return None, None
    return hrp, data[:-6]


def _convert_bits(data: list, frombits: int = 5, tobits: int = 8) -> list:
    acc = 0
    bits = 0
    ret = []
    maxv = (1 << tobits) - 1
    for value in data:
        acc = (acc << frombits) | value
        bits += frombits
        while bits >= tobits:
            bits -= tobits
            ret.append((acc >> bits) & maxv)
    return ret


def normalize_sk(value: str = "") -> str:
    value = (value or "").strip()
    if not value:
        return secrets.token_bytes(32).hex()
    if value.startswith("nsec"):
        hrp, data = _bech32_decode(value)
        if hrp != "nsec":
            raise ValueError("nsec galat format")
        raw = _convert_bits(data)
        if len(raw) != 32:
            raise ValueError("nsec length galat")
        return bytes(raw).hex()
    if len(value) == 64 and all(c in "0123456789abcdefABCDEF" for c in value):
        return value.lower()
    raise ValueError("nostr key hex ya nsec hona chahiye")


def build_event(text: str, sk_hex: str) -> dict:
    pk = pubkey_hex(sk_hex)
    created = int(time.time())
    payload = json.dumps(
        [0, pk, created, 1, TAGS, text], separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    event_id = hashlib.sha256(payload).hexdigest()
    sig = sign(bytes.fromhex(event_id), sk_hex)
    return {
        "id": event_id,
        "pubkey": pk,
        "created_at": created,
        "kind": 1,
        "tags": TAGS,
        "content": text,
        "sig": sig,
    }


def _split_url(url: str) -> tuple:
    rest = url.split("wss://", 1)[1]
    host, _, path = rest.partition("/")
    return host, "/" + path


def _parse_frame(buffer: bytes):
    if len(buffer) < 2:
        return None
    opcode = buffer[0] & 0x0F
    masked = (buffer[1] & 0x80) != 0
    length = buffer[1] & 0x7F
    offset = 2
    if length == 126:
        if len(buffer) < 4:
            return None
        length = int.from_bytes(buffer[2:4], "big")
        offset = 4
    elif length == 127:
        if len(buffer) < 10:
            return None
        length = int.from_bytes(buffer[2:10], "big")
        offset = 10
    mask = b""
    if masked:
        if len(buffer) < offset + 4:
            return None
        mask = buffer[offset : offset + 4]
        offset += 4
    if len(buffer) < offset + length:
        return None
    payload = buffer[offset : offset + length]
    if mask:
        payload = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
    return payload, offset + length, opcode


class _Wss:
    def __init__(self, url: str, timeout: float = 10.0):
        host, path = _split_url(url)
        raw = socket.create_connection((host, 443), timeout=timeout)
        raw.settimeout(timeout)
        self.sock = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
        key = base64.b64encode(os.urandom(16)).decode()
        request = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(request.encode())
        response = b""
        while b"\r\n\r\n" not in response:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("handshake fail: relay ne band kar diya")
            response += chunk
        status = response.split(b"\r\n", 1)[0]
        if b"101" not in status:
            raise RuntimeError(f"handshake reject: {status[:60]!r}")

    def send_text(self, text: str) -> None:
        payload = text.encode("utf-8")
        mask = os.urandom(4)
        header = bytearray([0x81])
        n = len(payload)
        if n < 126:
            header.append(0x80 | n)
        elif n < 65536:
            header.append(0x80 | 126)
            header += n.to_bytes(2, "big")
        else:
            header.append(0x80 | 127)
            header += n.to_bytes(8, "big")
        header += mask
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(bytes(header) + masked)

    def _send_pong(self, payload: bytes) -> None:
        mask = os.urandom(4)
        header = bytearray([0x8A, 0x80 | len(payload)])
        header += mask
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        try:
            self.sock.sendall(bytes(header) + masked)
        except Exception:
            pass

    def recv_text(self, deadline: float) -> str:
        buffer = b""
        while time.time() < deadline:
            self.sock.settimeout(max(0.5, deadline - time.time()))
            try:
                chunk = self.sock.recv(4096)
            except (socket.timeout, TimeoutError):
                continue
            if not chunk:
                raise RuntimeError("relay ne connection band kiya")
            buffer += chunk
            while True:
                frame = _parse_frame(buffer)
                if frame is None:
                    break
                payload, consumed, opcode = frame
                buffer = buffer[consumed:]
                if opcode == 0x9:
                    self._send_pong(payload)
                    continue
                if opcode == 0x8:
                    raise RuntimeError("relay ne close bheja")
                if opcode in (0x1, 0x2):
                    return payload.decode("utf-8", "replace")
        raise TimeoutError("relay se jawab nahi aaya")

    def close(self) -> None:
        try:
            self.sock.close()
        except Exception:
            pass


def _relay_accept(relay: str, event: dict, wait: float) -> bool:
    ws = _Wss(relay, timeout=10.0)
    try:
        ws.send_text(json.dumps(["EVENT", event], separators=(",", ":")))
        deadline = time.time() + wait
        while time.time() < deadline:
            message = json.loads(ws.recv_text(deadline))
            if (
                isinstance(message, list)
                and message[:1] == ["OK"]
                and len(message) > 2
                and message[1] == event["id"]
            ):
                return bool(message[2])
        return False
    finally:
        ws.close()


def publish(text: str, sk_hex: str, relays=None, wait: float = 8.0) -> list:
    event = build_event(text, sk_hex)
    ok = []
    for relay in (relays or list(DEFAULT_RELAYS)):
        try:
            if _relay_accept(relay, event, wait):
                ok.append(relay)
        except Exception:
            continue
    return ok
