"""Build the new root mobile app; leave elevation untouched."""
from pathlib import Path
import shutil
import subprocess
import sys
LIFF_REDIRECT = r"""<script>/* LINE（LIFF）從 liff.line.me/ID/elevation/ 進來時，交給 LIFF 轉到子路徑（例如 Claude 版立面圖） */
(function(){if(!/[?&]liff\.state=/.test(location.search))return;var d=document.documentElement;d.style.visibility='hidden';
setTimeout(function(){d.style.visibility=''},5000);var s=document.createElement('script');s.src='https://static.line-scdn.net/liff/edge/2/sdk.js';
s.onload=function(){window.liff.init({liffId:'2012849803-OzyAL2BU'}).catch(function(){d.style.visibility=''})};s.onerror=function(){d.style.visibility=''};document.head.appendChild(s)})();
</script>"""
root = Path(__file__).resolve().parents[1]
source = root / "mobile-source"
out = source / "dist"
out.mkdir(parents=True, exist_ok=True)
for name in ("icon-180.png", "icon-512.png"):
    shutil.copy2(root / name, out / name)
subprocess.run([sys.executable, str(source / "scripts" / "build.py")], check=True)
html = (out / "index.html").read_text(encoding="utf-8")
html = html.replace("?v=1", "?v=mobile-rulers-20261013")
assert "indexedDB.open('sc-mobile-cab',1)" in html
html = html.replace("<head>", "<head>\n" + LIFF_REDIRECT, 1)
(out / "index.html").write_text(html, encoding="utf-8")
for name in ("index.html", "logo.svg", "manifest.webmanifest", "icon-180.png", "icon-512.png"):
    shutil.copy2(out / name, root / name)
print("Updated root mobile app; elevation unchanged.")
