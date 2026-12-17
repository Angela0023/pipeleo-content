"""Read or update the encrypted content of private.html.
The password is never stored here. Pass it in the environment:
  PRIVATE_PW=... python3 production/private_tab.py decrypt out.html
  PRIVATE_PW=... python3 production/private_tab.py encrypt in.html
Any other file (production/news_engine.enc holds the private video engine, a .tgz):
  PRIVATE_PW=... python3 production/private_tab.py open news_engine.enc out.tgz
  PRIVATE_PW=... python3 production/private_tab.py seal in.tgz news_engine.enc
Dashboard data: pdata/items.enc (and pdata/media/*.enc), same key as the page:
  PRIVATE_PW=... python3 production/private_tab.py get pdata/items.enc items.json
  PRIVATE_PW=... python3 production/private_tab.py put items.json pdata/items.enc
Saved statuses and approvals: GET /api/private returns {"i","c"} (base64 iv + ciphertext), same key.
Never commit the decrypted file: this repository is public.
"""
import base64, hashlib, json, os, pathlib, re, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
PAGE = pathlib.Path(__file__).resolve().parent.parent / "private.html"
B = lambda x: base64.b64encode(x).decode()
key = lambda salt, n: hashlib.pbkdf2_hmac("sha256", os.environ["PRIVATE_PW"].encode(), salt, n, 32)
mode, path = sys.argv[1:3]
if mode in ("get", "put"):  # files under pdata/ : iv + ciphertext, page key
    d = json.loads(re.search(r"^const D=(.*);$", PAGE.read_text(), re.M).group(1))
    k, src, dst = key(base64.b64decode(d["s"]), d["n"]), pathlib.Path(path).read_bytes(), pathlib.Path(sys.argv[3])
    if mode == "put":
        iv = os.urandom(12); dst.parent.mkdir(parents=True, exist_ok=True); dst.write_bytes(iv + AESGCM(k).encrypt(iv, src, None))
    else:
        dst.write_bytes(AESGCM(k).decrypt(src[:12], src[12:], None))
    sys.exit()
if mode in ("open", "seal"):
    src, dst = pathlib.Path(path).read_bytes(), pathlib.Path(sys.argv[3])
    if mode == "seal":
        salt, iv = os.urandom(16), os.urandom(12)
        dst.write_bytes(salt + iv + AESGCM(key(salt, 1_000_000)).encrypt(iv, src, None))
    else:
        dst.write_bytes(AESGCM(key(src[:16], 1_000_000)).decrypt(src[16:28], src[28:], None))
    sys.exit()
html = PAGE.read_text()
if mode == "decrypt":
    d = json.loads(re.search(r"^const D=(.*);$", html, re.M).group(1))
    pathlib.Path(path).write_bytes(AESGCM(key(base64.b64decode(d["s"]), d["n"])).decrypt(base64.b64decode(d["i"]), base64.b64decode(d["c"]), None))
else:
    old = json.loads(re.search(r"^const D=(.*);$", html, re.M).group(1))
    salt, iv, n = base64.b64decode(old["s"]), os.urandom(12), old["n"]  # same salt: pdata/ files use the same key
    c = AESGCM(key(salt, n)).encrypt(iv, pathlib.Path(path).read_bytes(), None)
    data = json.dumps({"s": B(salt), "i": B(iv), "n": n, "c": B(c)})
    PAGE.write_text(re.sub(r"^const D=.*;$", lambda m: f"const D={data};", html, count=1, flags=re.M))
