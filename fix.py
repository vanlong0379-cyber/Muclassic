from pathlib import Path

www = Path("app/src/main/assets/www")
js = www / "shell_login.js"
s = js.read_text(encoding="utf-8", errors="surrogateescape")

def sub(old, new):
    global s
    assert s.count(old) == 1, "Khong tim thay: " + old
    s = s.replace(old, new)

# Ve o do phan giai thap hon (cao khoang 480) de chu va giao dien to len
sub("var dpr = window.devicePixelRatio || 1;",
    "var dpr = Math.max(1, 480 / Math.max(1, window.innerHeight - 40));")
# Bo buoc cat net chu lam mat chu tren Android
sub("if ($7) {", "if (0) {")
js.write_text(s, encoding="utf-8", errors="surrogateescape")

# Xoa cache cu de ban va co hieu luc (khong dung toi du lieu nhan vat)
(www / "sw.js").write_text(
    "self.addEventListener('install', () => self.skipWaiting());\n"
    "self.addEventListener('activate', e => e.waitUntil(\n"
    "  caches.keys().then(k => Promise.all(k.map(n => caches.delete(n))))\n"
    "  .then(() => self.registration.unregister())));\n")
print("Da va xong")
