"""Read or update the encrypted content of private.html.
The password is never stored here. Pass it in the environment:
  PRIVATE_PW=... python3 production/private_tab.py decrypt out.html
  PRIVATE_PW=... python3 production/private_tab.py encrypt in.html
Never commit the decrypted file: this repository is public.
"""
import base64, hashlib, json, os, pathlib, re, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
PAGE = pathlib.Path(__file__).resolve().parent.parent / "private.html"
B = lambda x: base64.b64encode(x).decode()
key = lambda salt, n: hashlib.pbkdf2_hmac("sha256", os.environ["PRIVATE_PW"].encode(), salt, n, 32)
mode, path = sys.argv[1:3]
html = PAGE.read_text()
if mode == "decrypt":
    d = json.loads(re.search(r"^const D=(.*);$", html, re.M).group(1))
    pathlib.Path(path).write_bytes(AESGCM(key(base64.b64decode(d["s"]), d["n"])).decrypt(base64.b64decode(d["i"]), base64.b64decode(d["c"]), None))
else:
    salt, iv, n = os.urandom(16), os.urandom(12), 1_000_000
    c = AESGCM(key(salt, n)).encrypt(iv, pathlib.Path(path).read_bytes(), None)
    data = json.dumps({"s": B(salt), "i": B(iv), "n": n, "c": B(c)})
    PAGE.write_text(re.sub(r"^const D=.*;$", lambda m: f"const D={data};", html, count=1, flags=re.M))
