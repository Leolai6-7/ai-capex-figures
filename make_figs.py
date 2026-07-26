#!/usr/bin/env python3
"""Generate figures 2-4 as standalone SVG. Palette = dataviz reference instance."""
import math, os

OUT = os.environ.get("FIG_OUT", os.path.dirname(os.path.abspath(__file__)))
FONT = "system-ui, -apple-system, 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"
SURFACE, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BLUE, ORANGE = "#2a78d6", "#eb6834"
RAMP = ["#cde2fb", "#b7d3f6", "#9ec5f4", "#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#104281"]
LIGHT_ON = 4          # ramp index < this  -> dark text; >= -> white text


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def head(w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n'
            f'  <rect width="{w}" height="{h}" fill="{SURFACE}"/>\n')


def title(t, sub, y=42):
    s = f'  <text x="48" y="{y}" font-size="19" font-weight="600" fill="{INK}">{esc(t)}</text>\n'
    if sub:
        s += f'  <text x="48" y="{y+24}" font-size="13.5" fill="{INK2}">{esc(sub)}</text>\n'
    return s


def src(w, h, text):
    return f'  <text x="{w-48}" y="{h-16}" font-size="11.5" fill="{MUTED}" text-anchor="end">{esc(text)}</text>\n'


# ---------------------------------------------------------------- figure 2
def fig2():
    W, H = 880, 400
    x0, x1 = 150, 800
    vmax = 2200
    def X(v): return x0 + v / vmax * (x1 - x0)
    rows = [
        ("Amazon",    2000, None, None),
        ("Google",    2000, (1950, 2050), None),
        ("Microsoft", 1900, None, (1200, 700)),
        ("Meta",      1250, (1150, 1350), None),
    ]
    s = head(W, H)
    s += title("2026 年四大雲端資本支出（各家公司指引）",
               "單位：億美元。四大加總約 7,150（2025 約 4,100）。Microsoft 為含融資租賃之總資本支出口徑。")
    # gridlines
    for v in (0, 500, 1000, 1500, 2000):
        s += f'  <line x1="{X(v):.1f}" y1="100" x2="{X(v):.1f}" y2="316" stroke="{GRID}" stroke-width="1"/>\n'
    y = 116
    for name, mid, rng, split in rows:
        bh = 30
        if split:
            cash, lease = split
            s += (f'  <rect x="{X(0):.1f}" y="{y}" width="{X(cash)-X(0):.1f}" height="{bh}" rx="4" fill="{BLUE}"/>\n'
                  f'  <rect x="{X(cash)+2:.1f}" y="{y}" width="{X(cash+lease)-X(cash)-2:.1f}" height="{bh}" rx="4" fill="{RAMP[3]}"/>\n')
            s += (f'  <text x="{(X(0)+X(cash))/2:.1f}" y="{y+bh/2:.1f}" font-size="12" fill="#ffffff" '
                  f'text-anchor="middle" dominant-baseline="middle">現金口徑 1,200</text>\n')
            s += (f'  <text x="{(X(cash)+X(cash+lease))/2:.1f}" y="{y+bh/2:.1f}" font-size="12" fill="{INK}" '
                  f'text-anchor="middle" dominant-baseline="middle">融資租賃等 700</text>\n')
        else:
            s += f'  <rect x="{X(0):.1f}" y="{y}" width="{X(mid)-X(0):.1f}" height="{bh}" rx="4" fill="{BLUE}"/>\n'
        if rng:
            lo, hi = rng
            cy = y + bh / 2
            s += (f'  <line x1="{X(lo):.1f}" y1="{cy:.1f}" x2="{X(hi):.1f}" y2="{cy:.1f}" stroke="{INK}" stroke-width="2"/>\n'
                  f'  <line x1="{X(lo):.1f}" y1="{cy-6:.1f}" x2="{X(lo):.1f}" y2="{cy+6:.1f}" stroke="{INK}" stroke-width="2"/>\n'
                  f'  <line x1="{X(hi):.1f}" y1="{cy-6:.1f}" x2="{X(hi):.1f}" y2="{cy+6:.1f}" stroke="{INK}" stroke-width="2"/>\n')
            lab = f"{lo:,}–{hi:,}"
        else:
            lab = f"{mid:,}"
        s += f'  <text x="138" y="{y+bh/2:.1f}" font-size="13.5" fill="{INK}" text-anchor="end" dominant-baseline="middle">{name}</text>\n'
        s += f'  <text x="{X(max(mid, rng[1] if rng else mid))+14:.1f}" y="{y+bh/2:.1f}" font-size="13" font-weight="600" fill="{INK}" dominant-baseline="middle">{lab}</text>\n'
        y += 50
    s += f'  <line x1="{X(0):.1f}" y1="316" x2="{x1}" y2="316" stroke="{AXIS}" stroke-width="1"/>\n'
    for v in (0, 500, 1000, 1500, 2000):
        s += f'  <text x="{X(v):.1f}" y="336" font-size="12" fill="{MUTED}" text-anchor="middle">{v:,}</text>\n'
    # legend
    s += (f'  <rect x="150" y="356" width="11" height="11" rx="2" fill="{BLUE}"/>\n'
          f'  <text x="168" y="366" font-size="12.5" fill="{INK2}">現金支付 PP&amp;E 口徑</text>\n'
          f'  <rect x="330" y="356" width="11" height="11" rx="2" fill="{RAMP[3]}"/>\n'
          f'  <text x="348" y="366" font-size="12.5" fill="{INK2}">融資租賃等差額（僅 Microsoft 揭露）</text>\n'
          f'  <line x1="620" y1="361" x2="646" y2="361" stroke="{INK}" stroke-width="2"/>\n'
          f'  <text x="654" y="366" font-size="12.5" fill="{INK2}">指引區間</text>\n')
    s += src(W, H, "來源：各公司指引彙編，見 §4.2 與來源 [8][9]")
    return s + "</svg>\n"


# ---------------------------------------------------------------- figure 3
def fig3():
    Ks = [350, 400, 450, 500, 550, 600, 650]
    ss = [0.12, 0.10, 0.08, 0.06, 0.04]
    vals = [[2 * K * (0.2 + sv) for K in Ks] for sv in ss]
    flat = [v for row in vals for v in row]
    lo, hi = min(flat), max(flat)
    cw, ch = 82, 46
    x0, y0 = 150, 108
    W = x0 + cw * len(Ks) + 60
    H = y0 + ch * len(ss) + 126
    s = head(W, H)
    s += title("每 GW 年所需收入 R 之敏感度：capex(K) × 營運成本率(s)",
               "R = (K/L + sK)/(1−m)，固定 L=5 年、m=50% ⇒ R = 2K(0.2+s)。單位：億美元／GW／年。")
    for j, sv in enumerate(ss):
        for i, K in enumerate(Ks):
            v = vals[j][i]
            idx = min(len(RAMP) - 1, int((v - lo) / (hi - lo) * len(RAMP)))
            x, y = x0 + i * cw, y0 + j * ch
            tc = "#ffffff" if idx >= LIGHT_ON else INK
            s += (f'  <rect x="{x+1}" y="{y+1}" width="{cw-2}" height="{ch-2}" rx="3" fill="{RAMP[idx]}"/>\n'
                  f'  <text x="{x+cw/2:.0f}" y="{y+ch/2:.0f}" font-size="13" font-weight="600" fill="{tc}" '
                  f'text-anchor="middle" dominant-baseline="middle">{v:,.0f}</text>\n')
        s += (f'  <text x="{x0-14}" y="{y0+j*ch+ch/2:.0f}" font-size="13" fill="{INK}" text-anchor="end" '
              f'dominant-baseline="middle">{sv*100:.0f}%</text>\n')
    for i, K in enumerate(Ks):
        s += (f'  <text x="{x0+i*cw+cw/2:.0f}" y="{y0+len(ss)*ch+22}" font-size="13" fill="{INK}" '
              f'text-anchor="middle">{K:,}</text>\n')
    s += (f'  <text x="{x0+len(Ks)*cw/2:.0f}" y="{y0+len(ss)*ch+46}" font-size="12.5" fill="{INK2}" '
          f'text-anchor="middle">每 GW capex　K（億美元）</text>\n')
    s += (f'  <text x="{x0-14}" y="{y0-14}" font-size="12.5" fill="{INK2}" text-anchor="end">s</text>\n')
    s += (f'  <text x="48" y="{H-62}" font-size="12.5" fill="{INK2}">'
          f'§4.3 交叉檢核區間 190–300 為左上（低 K、高 s）至右下（高 K、低 s）之對角帶。</text>\n'
          f'  <text x="48" y="{H-42}" font-size="12.5" fill="{INK2}">'
          f'常見引用之 300 億需 K≈600 且 s≈5%，或 K≈500 且 s≈10%，屬偏高成本情境。</text>\n')
    s += src(W, H, "來源：本文每 GW 模型，見 §4.3 與附錄 C")
    return s + "</svg>\n"


# ---------------------------------------------------------------- figure 4
def fig4():
    W, H = 880, 284
    x0, x1 = 90, 800
    lo, hi = 5.0, 1200.0
    def X(v): return x0 + (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)
    s = head(W, H)
    s += title("同級能力 token 價格的年下降倍率：各里程碑差異極大",
               "Epoch AI 對六項 benchmark 的實測。單位：每年下降倍率（對數軸）。")
    band_y, band_h = 132, 30
    s += (f'  <rect x="{X(9):.1f}" y="{band_y}" width="{X(900)-X(9):.1f}" height="{band_h}" rx="4" '
          f'fill="{BLUE}" opacity="0.22"/>\n')
    for v in (10, 100, 1000):
        s += f'  <line x1="{X(v):.1f}" y1="112" x2="{X(v):.1f}" y2="186" stroke="{GRID}" stroke-width="1"/>\n'
    pts = [(9, "9x", "最慢里程碑", -1), (40, "40x", "GPQA Diamond", 1),
           (50, "50x", "全期中位", -1), (200, "200x", "2024/01 後中位", 1), (900, "900x", "最快里程碑", -1)]
    for v, lab, note, side in pts:
        cx = X(v)
        s += (f'  <line x1="{cx:.1f}" y1="{band_y-6}" x2="{cx:.1f}" y2="{band_y+band_h+6}" stroke="{ORANGE}" stroke-width="2"/>\n'
              f'  <circle cx="{cx:.1f}" cy="{band_y+band_h/2:.1f}" r="5" fill="{ORANGE}" stroke="{SURFACE}" stroke-width="2"/>\n')
        ly = band_y - 16 if side < 0 else band_y + band_h + 30
        s += f'  <text x="{cx:.1f}" y="{ly}" font-size="13" font-weight="600" fill="{INK}" text-anchor="middle">{lab}</text>\n'
        s += f'  <text x="{cx:.1f}" y="{ly + (-16 if side<0 else 16)}" font-size="11.5" fill="{INK2}" text-anchor="middle">{note}</text>\n'
    s += f'  <line x1="{x0}" y1="212" x2="{x1}" y2="212" stroke="{AXIS}" stroke-width="1"/>\n'
    for v, lab in ((10, "10x"), (100, "100x"), (1000, "1000x")):
        s += f'  <text x="{X(v):.1f}" y="232" font-size="12" fill="{MUTED}" text-anchor="middle">{lab}</text>\n'
    s += src(W, H, "資料：Epoch AI, LLM inference price trends（CC-BY）")
    return s + "</svg>\n"


os.makedirs(OUT, exist_ok=True)
for name, fn in (("fig2-hyperscaler-capex-2026.svg", fig2),
                 ("fig3-per-gw-sensitivity.svg", fig3),
                 ("fig1-token-price-decline.svg", fig4)):
    p = os.path.join(OUT, name)
    open(p, "w").write(fn())
    print("wrote", p)
