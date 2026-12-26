"""foto.py — «Фото» стилі: тауар фотоларынан жарнама видео (look: "foto").

Сахна өрістері: photo (жол) немесе photos (екі жол, жоғары/төмен), title,
sizes (өлшем тізімі), price, button; plan["cover"]: photo, title, price, note.
"""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import montazh as M

W, H = M.W, M.H
CREAM, DARK = (255, 248, 244), (74, 37, 50)
BAND = 1395  # субтитр ортасы


class Renderer:
    def __init__(self, plan, tl):
        self.plan, self.tl = plan, tl
        self.acc = M.hex2rgb(plan.get("theme", {}).get("accent", "#D9577F"))
        self.pt = M.Painter({"style": "taza", "accent": "#D9577F", "size": 60})
        self.cache = {}
        self.scenes = list(zip(plan["scenes"], tl["scenes"]))
        y = np.arange(H, dtype=np.float32)
        top = np.clip((860 - y) / 420, 0, 1) * 0.92
        self.veil = top[:, None, None]

    def memo(self, key, fn):
        if key not in self.cache:
            self.cache[key] = fn()
        return self.cache[key]

    # -------- фото
    def shot(self, path, w, h, k, cy=0.5):
        """Кадрды толтырып қию, k: 0..1 — баяу жақындау."""
        src = self.memo(path, lambda: cv2.imread(path))
        if src is None:
            M.die("фото жоқ: " + path)
        sh, sw = src.shape[:2]
        s = max(w / sw, h / sh) * (1 + 0.08 * k)
        cx, cyy = sw / 2, sh * cy
        cyy = min(max(cyy, h / 2 / s), sh - h / 2 / s)
        m = np.float32([[s, 0, w / 2 - cx * s], [0, s, h / 2 - cyy * s]])
        return cv2.warpAffine(src, m, (w, h), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_REPLICATE)

    def picture(self, sc, k):
        if sc.get("photos"):
            a, b = sc["photos"]
            fr = np.vstack([self.shot(a, W, H // 2, k, 0.52), self.shot(b, W, H // 2, k, 0.52)])
            fr[H // 2 - 5:H // 2 + 5] = CREAM[::-1]
            return fr
        fr = self.shot(sc["photo"], W, H, k)
        return (fr * (1 - self.veil) + np.array(CREAM[::-1], np.float32) * self.veil).astype(np.uint8)

    # -------- жазулар
    def text(self, txt, px, col, maxw=880, weight=800):
        f = self.pt.font(px, weight)
        while f.getlength(txt) > maxw:
            px -= 2
            f = self.pt.font(px, weight)
        im = Image.new("RGBA", (int(f.getlength(txt)) + 20, int(px * 1.35)), col + (0,))
        ImageDraw.Draw(im).text((10, px * 0.08), txt, font=f, fill=col + (255,))
        return im

    def pill(self, txt, px, fg, bg, padx=48, pady=26, maxw=880):
        t = self.text(txt, px, fg, maxw)
        l, top, r, b = t.getbbox()
        t = t.crop((l, top, r, b))
        # биіктік барлық жазуда бірдей болсын
        w, h = t.width + 2 * padx, int(px * 0.95) + 2 * pady
        S = 30
        im = Image.new("RGBA", (w + 2 * S, h + 2 * S), DARK + (0,))
        ImageDraw.Draw(im).rounded_rectangle((S, S + 6, S + w, S + h + 6), min(h // 2, 46), fill=DARK + (70,))
        im = im.filter(ImageFilter.GaussianBlur(11))
        big = Image.new("L", (w * 3, h * 3), 0)
        ImageDraw.Draw(big).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), min(h // 2, 46) * 3, fill=255)
        im.paste(Image.new("RGBA", (w, h), bg + (255,)), (S, S), big.resize((w, h), Image.LANCZOS))
        im.alpha_composite(t, (S + padx, S + (h - t.height) // 2))
        return im

    def put(self, fr, im, cx, cy, al=1.0, sc=1.0):
        if al <= 0.01:
            return
        if abs(sc - 1) > 0.003:
            im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
        a = np.asarray(im, np.float32)
        x, y = int(cx - im.width / 2), int(cy - im.height / 2)
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + im.width), min(H, y + im.height)
        a = a[y0 - y:y1 - y, x0 - x:x1 - x]
        m = a[:, :, 3:] / 255 * al
        fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - m) + a[:, :, 2::-1] * m).astype(np.uint8)

    def overlay(self, fr, i, sc, tl, t):
        q = t - tl["s"]
        e = M.ease((q + 0.05) / 0.4)
        lines = sc.get("title", "").split("\n") if sc.get("title") else []
        y0 = H // 2 if sc.get("photos") else 330
        for j, ln in enumerate(lines):
            ej = M.ease((q + 0.05 - 0.12 * j) / 0.4)
            if sc.get("photos"):
                im = self.memo((i, "t", j), lambda: self.pill(ln, 84, DARK, CREAM))
                self.put(fr, im, W / 2, y0, ej, 0.85 + 0.15 * ej)
            else:
                im = self.memo((i, "t", j), lambda: self.text(ln, 104, DARK if j == 0 else self.acc))
                self.put(fr, im, W / 2, y0 + j * 122 + (1 - ej) * 40, ej)
        if sc.get("sizes"):
            for j, z in enumerate(sc["sizes"]):
                ej = M.ease((q - 0.25 - 0.13 * j) / 0.28)
                im = self.memo((i, "z", j), lambda: self.pill(str(z), 58, CREAM, self.acc, 28, 26))
                self.put(fr, im, W / 2 + (j - (len(sc["sizes"]) - 1) / 2) * 146, 490, ej, 0.7 + 0.3 * ej)
        if sc.get("price"):
            ej = M.ease((q - 0.2) / 0.35)
            im = self.memo((i, "p"), lambda: self.pill(sc["price"], 132, CREAM, self.acc, 60, 34))
            self.put(fr, im, W / 2, 515, ej, (0.75 + 0.25 * ej) * (1 + 0.012 * np.sin(q * 5)))
        if sc.get("button"):
            ej = M.ease((q - 0.4) / 0.35)
            im = self.memo((i, "b"), lambda: self.pill(sc["button"], 66, CREAM, self.acc, 64, 38))
            self.put(fr, im, W / 2, 560, ej, 1 + 0.03 * np.sin(q * 6))

    @staticmethod
    def split(ws):
        """2–3 сөзден тең бөлу — жалғыз сөз қалмасын."""
        n = max(1, -(-len(ws) // 3))
        cut = [-(-len(ws) * j // n) for j in range(n + 1)]
        return [{"s": ws[a]["s"], "items": ws[a:b]} for a, b in zip(cut, cut[1:])]

    def subtitle(self, fr, i, tl, t):
        if self.plan["scenes"][i].get("photos"):
            return  # жазу ортада тұр, субтитр төменгі тауарды жаппасын
        chs = self.memo((i, "ch"), lambda: self.split(tl["words"]))
        for c, ch in enumerate(chs):
            end = chs[c + 1]["s"] if c + 1 < len(chs) else tl["e"] + 0.2
            if ch["s"] - 0.05 <= t < end - 0.05:
                txt = " ".join(w["w"] for w in ch["items"])
                im = self.memo((i, "s", c), lambda: self.pill(txt, 54, DARK, CREAM, 38, 24, 640))
                k = M.ease((t - ch["s"] + 0.05) / 0.15)
                self.put(fr, im, M.SUB_CX, BAND + (1 - k) * 14, k)

    def frame(self, t):
        idx = 0
        for k, (_, tl) in enumerate(self.scenes):
            if t >= tl["s"] - 0.2:
                idx = k
        sc, tl = self.scenes[idx]
        end = self.scenes[idx + 1][1]["s"] - 0.2 if idx + 1 < len(self.scenes) else self.tl["dur"]
        st = 0 if idx == 0 else tl["s"] - 0.2
        k = M.clamp((t - st) / max(0.1, end - st), 0, 1)
        fr = self.picture(sc, k)
        if idx and t - st < 0.25:  # жұмсақ ауысу
            m = M.ease((t - st) / 0.25)
            fr = cv2.addWeighted(fr, m, self.picture(self.scenes[idx - 1][0], 1.0), 1 - m, 0)
        self.overlay(fr, idx, sc, tl, t)
        self.subtitle(fr, idx, tl, t)
        return fr

    def cover(self):
        c = self.plan["cover"]
        fr = self.picture(c, 0.3)
        for j, ln in enumerate(c["title"].split("\n")):
            self.put(fr, self.text(ln, 124, DARK if j == 0 else self.acc), W / 2, 335 + j * 142)
        self.put(fr, self.pill(c["price"], 120, CREAM, self.acc, 60, 34), W / 2, 1345)
        if c.get("note"):
            self.put(fr, self.pill(c["note"], 46, DARK, CREAM, 36, 22), W / 2, 1500)
        return fr


def render_cover(plan, tl, out):
    cv2.imwrite(out, Renderer(plan, tl).cover(), [cv2.IMWRITE_JPEG_QUALITY, 93])
    return out
