"""Video de ~70 s sin audio (todo en texto): aviso antes del primer mensaje → respuesta marcada → escalamiento → panel.
Captura el sitio servido en local. Uso: python scripts/video_demo.py → web/demo.mp4"""
from __future__ import annotations

import functools
import shutil
import subprocess
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PORT = 4413
FONT, FONT_B = "C\\:/Windows/Fonts/segoeui.ttf", "C\\:/Windows/Fonts/segoeuib.ttf"


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def plano(tmp: Path, n: int, img: Path | None, t1: str, t2: str, dur: float) -> Path:
    (tmp / f"a{n}.txt").write_text(t1, encoding="utf-8")
    (tmp / f"b{n}.txt").write_text(t2, encoding="utf-8")
    out = tmp / f"p{n}.mp4"
    texto = (f"drawtext=fontfile='{FONT_B}':textfile=a{n}.txt:fontcolor=0xffd866:fontsize=38:x=(w-tw)/2:y=h-116,"
             f"drawtext=fontfile='{FONT}':textfile=b{n}.txt:fontcolor=0xf2f4fa:fontsize=30:x=(w-tw)/2:y=h-62")
    fade = f"fade=in:0:12,fade=out:st={dur - 0.5}:d=0.5"
    if img:
        cmd = ["-loop", "1", "-t", f"{dur}", "-i", str(img), "-vf", f"scale=1280:580:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:16:color=0x0b1a3d,{texto},{fade}"]
    else:
        cmd = ["-f", "lavfi", "-i", f"color=c=0x0b1a3d:s=1280x720:r=25:d={dur}", "-vf",
               f"drawtext=fontfile='{FONT_B}':textfile=a{n}.txt:fontcolor=0xffd866:fontsize=50:x=(w-tw)/2:y=h/2-60,"
               f"drawtext=fontfile='{FONT}':textfile=b{n}.txt:fontcolor=0xf2f4fa:fontsize=32:x=(w-tw)/2:y=h/2+20,{fade}"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *cmd, "-r", "25", "-c:v", "libx264", "-pix_fmt", "yuv420p", out.name], cwd=tmp, check=True)
    return out


def main():
    tmp = ROOT / "verificacion" / "_video"
    tmp.mkdir(parents=True, exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    B = f"http://127.0.0.1:{PORT}"
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 760})
        pg = ctx.new_page()
        pg.goto(B + "/ejemplo/")
        pg.click(".c50-lanzador")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(tmp / "1.png"))
        pg.fill(".c50-campo", "¿Envían a Lisboa?")
        pg.click(".c50-enviar")
        pg.wait_for_selector(".c50-ia")
        pg.screenshot(path=str(tmp / "2.png"))
        pg.fill(".c50-campo", "Quiero un reembolso de mi pedido")
        pg.click(".c50-enviar")
        pg.wait_for_selector(".c50-sistema")
        pg.screenshot(path=str(tmp / "3.png"))
        panel = ctx.new_page()
        panel.goto(B + "/panel/")
        panel.wait_for_selector(".pend")
        panel.screenshot(path=str(tmp / "4.png"))
        b.close()
    srv.shutdown()
    planos = [
        plano(tmp, 0, None, "Your chatbot talks to Europeans. Does it say it's an AI?", "AI Act, art. 50 · desde el 2 de agosto de 2026", 6),
        plano(tmp, 1, tmp / "1.png", "The AI notice appears before the first message.", "El aviso de IA aparece antes del primer mensaje.", 13),
        plano(tmp, 2, tmp / "2.png", "Every answer is logged in a hash chain and marked as AI.", "Cada respuesta queda en un registro encadenado y marcada como IA.", 13),
        plano(tmp, 3, tmp / "3.png", "Refunds and complaints wait for a person.", "Reembolsos y reclamaciones esperan a una persona.", 13),
        plano(tmp, 4, tmp / "4.png", "The person approves in the panel; the log can be exported.", "La persona aprueba en el panel; el registro se exporta.", 13),
        plano(tmp, 5, None, "pp08-kit-art50-chatbot.vercel.app", "Open source (MIT) · Código abierto · Jeremy López", 10),
    ]
    (tmp / "lista.txt").write_text("".join(f"file '{x.name}'\n" for x in planos), encoding="utf-8")
    dest = ROOT / "web" / "demo.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "lista.txt", "-c:v", "libx264", "-crf", "26", "-preset", "slow",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest)], cwd=tmp, check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(dest, f"{dest.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
