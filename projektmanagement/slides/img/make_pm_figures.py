"""Draw the figures for the Projektmanagement slides (all sessions).

Run from the Lectures folder: python projektmanagement/slides/img/make_pm_figures.py
Needs matplotlib. Colours from tools/theme.py (DHBW corporate design).
All figures are own illustrations; the running example is the fictional
project "LieferApp" of the fictional company Rheintal Logistik GmbH.
"""
import sys
from pathlib import Path

import logging

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
import theme  # noqa: E402

GREY, RED, TEXT = "#" + theme.COLORS["primary"], "#" + theme.COLORS["accent"], "#" + theme.COLORS["text"]
LIGHT, BORDER, MUTED = "#" + theme.COLORS["light"], "#" + theme.COLORS["border"], "#" + theme.COLORS["muted"]
GREEN, AMBER = "#3A8A4F", "#E5A50A"
plt.rcParams["font.family"] = ["Arial", "Liberation Sans", "DejaVu Sans"]
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h), dpi=200)
    ax.set_xlim(0, w * 10)
    ax.set_ylim(0, h * 10)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(HERE / name, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print("wrote", name)


def box(ax, x, y, w, h, text, fc="white", ec=GREY, tc=TEXT, size=12, bold=False, lw=1.8, round_=True):
    style = "round,pad=0,rounding_size=1.2" if round_ else "square,pad=0"
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=style, fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, color=tc,
            weight="bold" if bold else "normal", linespacing=1.25)


def arrow(ax, a, b, color=GREY, lw=1.6, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=14, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))


# --------------------------------------------------------------- Termin 1/2
def triangle():
    fig, ax = canvas(7, 4.6)
    pts = [(35, 42), (10, 4), (60, 4)]
    ax.add_patch(Polygon(pts, closed=True, fc=LIGHT, ec=GREY, lw=2.5))
    ax.text(35, 17, "Qualität", ha="center", va="center", fontsize=15, weight="bold", color=RED)
    for (x, y), lab, dy in zip(pts, ["Leistung / Umfang\n(Scope)", "Zeit\n(Termine)", "Kosten\n(Budget)"], [4, -2.5, -2.5]):
        ax.text(x, y + dy, lab, ha="center", va="bottom" if dy > 0 else "top", fontsize=14, weight="bold", color=GREY)
    ax.set_ylim(-6, 52)
    save(fig, "pm-dreieck.png")


def stakeholder_grid():
    fig, ax = canvas(7.5, 5.2)
    x0, y0, s = 10, 6, 21
    labels = [("Zufriedenstellen", 0, 1), ("Eng einbinden", 1, 1), ("Beobachten", 0, 0), ("Informieren", 1, 0)]
    for lab, i, j in labels:
        fc = "#FBE3E6" if (i, j) == (1, 1) else LIGHT
        ax.add_patch(Rectangle((x0 + i * s, y0 + j * s), s, s, fc=fc, ec="white", lw=3))
        ax.text(x0 + i * s + s / 2, y0 + j * s + 1.5, lab, ha="center", va="bottom", fontsize=12, weight="bold", color=GREY)
    pts = {"Geschäftsführung": (26, 38), "Betriebsrat": (5, 37), "Disponenten": (29, 32), "Fahrer": (33, 27),
           "Datenschutz": (9, 30), "Kunden": (31, 15), "IT-Betrieb": (25, 10), "TMS-Anbieter": (4, 14)}
    for name, (px, py) in pts.items():
        X, Y = x0 + px, y0 + py
        ax.plot(X, Y, "o", color=RED, ms=7)
        ax.text(X + 1, Y + 0.8, name, fontsize=9.5, color=TEXT)
    ax.annotate("", xy=(x0 + 2 * s + 2, y0), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.6))
    ax.annotate("", xy=(x0, y0 + 2 * s + 2), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1.6))
    ax.text(x0 + s, y0 - 3, "Interesse / Betroffenheit", ha="center", va="top", fontsize=12, color=GREY)
    ax.text(x0 - 3, y0 + s, "Einfluss / Macht", ha="right", va="center", fontsize=12, color=GREY, rotation=90)
    save(fig, "pm-stakeholder-matrix.png")


# --------------------------------------------------------------- Termin 3
def kano():
    import numpy as np
    fig, ax = plt.subplots(figsize=(6.6, 4.6), dpi=200)
    x = np.linspace(-1, 1, 200)
    ax.plot(x, x, color=GREY, lw=2.5, label="Leistungsmerkmal")
    basis = -1.05 * np.exp(-3.2 * (x + 1)) + 0.02
    begeist = 1.05 * np.exp(3.2 * (x - 1)) - 0.02
    ax.plot(x, basis, color=AMBER, lw=2.5, ls="--", label="Basismerkmal")
    ax.plot(x, begeist, color=RED, lw=2.5, label="Begeisterungsmerkmal")
    ax.axhline(0, color=BORDER, lw=1.2)
    ax.axvline(0, color=BORDER, lw=1.2)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xlabel("Erfüllungsgrad: nicht erfüllt  →  voll erfüllt", fontsize=11, color=GREY)
    ax.set_ylabel("Kundenzufriedenheit", fontsize=11, color=GREY)
    ax.legend(loc="upper left", frameon=False, fontsize=10)
    save(fig, "pm-kano.png")


# --------------------------------------------------------------- Termin 4
def org_forms():
    fig, ax = canvas(11.6, 3.6)

    def chart(ox, title, project_line):
        ax.text(ox + 14, 34, title, ha="center", fontsize=13, weight="bold", color=GREY)
        box(ax, ox + 8, 24, 12, 6, "GF", size=10)
        for i, d in enumerate(["A", "B", "C"]):
            box(ax, ox + i * 10, 13, 8, 6, d, size=10)
            ax.plot([ox + 14, ox + i * 10 + 4], [24, 19], color=GREY, lw=1.2)
            for k in range(2):
                ax.add_patch(Rectangle((ox + i * 10 + 1.5, 3 + k * 4.2), 5, 3, fc=LIGHT, ec=BORDER))
        project_line(ox)

    def einfluss(ox):
        box(ax, ox + 28, 24, 8, 6, "PL", fc="#FBE3E6", ec=RED, size=10)
        ax.plot([ox + 20, ox + 28], [27, 27], color=RED, lw=1.5, ls="--")

    def matrix(ox):
        box(ax, ox + 28, 24, 8, 6, "PL", fc="#FBE3E6", ec=RED, size=10)
        ax.plot([ox + 20, ox + 28], [27, 27], color=GREY, lw=1.2)
        ax.plot([ox - 1, ox + 32], [5.5, 5.5], color=RED, lw=2.2)
        ax.plot([ox + 32, ox + 32], [24, 5.5], color=RED, lw=2.2)

    def rein(ox):
        box(ax, ox + 28, 24, 8, 6, "PL", fc="#FBE3E6", ec=RED, size=10)
        ax.plot([ox + 20, ox + 28], [27, 27], color=GREY, lw=1.2)
        for k in range(3):
            ax.add_patch(Rectangle((ox + 29.5, 3 + k * 5), 5, 3.4, fc="#FBE3E6", ec=RED))
        ax.plot([ox + 32, ox + 32], [24, 13.4], color=RED, lw=1.2)

    chart(2, "Einfluss-/Stabs-PO", einfluss)
    chart(39, "Matrix-PO", matrix)
    chart(76, "Reine (autonome) PO", rein)
    save(fig, "pm-organisationsformen.png")


def tuckman():
    fig, ax = canvas(10, 3.2)
    phases = [("Forming", "Orientierung,\nHöflichkeit"), ("Storming", "Konflikte,\nMachtfragen"),
              ("Norming", "Regeln,\nZusammenhalt"), ("Performing", "Leistung,\nSelbststeuerung"),
              ("Adjourning", "Abschluss,\nAuflösung")]
    import numpy as np
    xs = np.linspace(4, 96, 200)
    curve = []
    for x in xs:
        if x < 22:
            v = 14 - (x - 4) * 0.15
        elif x < 40:
            v = 11.3 - (x - 22) * 0.25
        elif x < 60:
            v = 6.8 + (x - 40) * 0.6
        elif x < 80:
            v = 18.8 + (x - 60) * 0.25
        else:
            v = 23.8 - (x - 80) * 0.3
        curve.append(v)
    ax.plot(xs, curve, color=RED, lw=2.5)
    for i, (n, d) in enumerate(phases):
        x = 4 + i * 19
        ax.add_patch(Rectangle((x, 0), 17.5, 4.5, fc=GREY if i % 2 == 0 else MUTED, ec="none"))
        ax.text(x + 8.75, 2.25, n, ha="center", va="center", color="white", fontsize=12, weight="bold")
        ax.text(x + 8.75, 30.5, d, ha="center", va="top", color=TEXT, fontsize=10)
    ax.text(1, 16, "Leistung", rotation=90, ha="center", va="center", color=GREY, fontsize=10)
    ax.set_ylim(0, 32)
    save(fig, "pm-tuckman.png")


# --------------------------------------------------------------- Termin 5
def waterfall():
    fig, ax = canvas(9, 4.2)
    steps = ["Initialisierung", "Definition", "Planung", "Realisierung", "Test & Abnahme", "Abschluss"]
    for i, s in enumerate(steps):
        x, y = 2 + i * 14, 34 - i * 6
        box(ax, x, y, 17, 5, s, fc=GREY if i % 2 == 0 else RED, ec="none", tc="white", size=11, bold=True)
        if i < len(steps) - 1:
            arrow(ax, (x + 17, y + 2.5), (x + 18.5, y - 1.0), rad=-0.5)
    ax.set_ylim(2, 42)
    save(fig, "pm-wasserfall.png")


def vmodel():
    fig, ax = canvas(10, 4.6)
    left = ["Anforderungsdefinition", "Systementwurf", "Architektur / Grobentwurf", "Modul- / Feinentwurf"]
    right = ["Abnahmetest", "Systemtest", "Integrationstest", "Modul- / Unittest"]
    for i, (l, r) in enumerate(zip(left, right)):
        y = 38 - i * 8.5
        x = 2 + i * 6
        box(ax, x, y, 26, 5.5, l, fc=GREY, ec="none", tc="white", size=10.5, bold=True)
        box(ax, 98 - x - 26, y, 26, 5.5, r, fc=RED, ec="none", tc="white", size=10.5, bold=True)
        ax.annotate("", xy=(98 - x - 26, y + 2.75), xytext=(x + 26, y + 2.75),
                    arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.1, ls="--"))
    box(ax, 38, 4, 22, 5.5, "Implementierung", fc=LIGHT, ec=GREY, size=11, bold=True)
    ax.text(50, 46, "Spezifikation  ↘                                    ↗  Prüfung (Verifikation & Validierung)",
            ha="center", fontsize=10.5, color=MUTED)
    save(fig, "pm-vmodell.png")


def stacey():
    fig, ax = plt.subplots(figsize=(6.4, 4.8), dpi=200)
    import numpy as np
    t = np.linspace(0, np.pi / 2, 100)
    for r, c in [(1.0, "#E8EAEB"), (0.7, "#F2F3F4")]:
        pass
    ax.add_patch(Rectangle((0, 0), 1, 1, fc="#FBE3E6", ec="none"))
    ax.fill_between(np.cos(t) * 0.82, np.sin(t) * 0.82, color="#E8EAEB")
    ax.fill_between(np.cos(t) * 0.55, np.sin(t) * 0.55, color=LIGHT)
    ax.fill_between(np.cos(t) * 0.25, np.sin(t) * 0.25, color="white")
    ax.plot(np.cos(t) * 0.25, np.sin(t) * 0.25, color=GREY, lw=1)
    ax.plot(np.cos(t) * 0.55, np.sin(t) * 0.55, color=GREY, lw=1)
    ax.plot(np.cos(t) * 0.82, np.sin(t) * 0.82, color=GREY, lw=1)
    ax.text(0.08, 0.08, "einfach", fontsize=11, color=GREY, weight="bold")
    ax.text(0.27, 0.30, "kompliziert", fontsize=11, color=GREY, weight="bold")
    ax.text(0.50, 0.55, "komplex", fontsize=11, color=RED, weight="bold")
    ax.text(0.78, 0.88, "chaotisch", fontsize=11, color=GREY, weight="bold")
    ax.text(0.04, 0.18, "klassisch", fontsize=9, color=MUTED)
    ax.text(0.30, 0.22, "klassisch / hybrid", fontsize=9, color=MUTED)
    ax.text(0.52, 0.48, "agil", fontsize=9, color=MUTED)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([0.05, 0.95], ["bekannt", "unbekannt"])
    ax.set_yticks([0.05, 0.95], ["klar", "unklar"])
    ax.set_xlabel("Technologie / Lösungsweg (Wie?)", fontsize=11, color=GREY)
    ax.set_ylabel("Anforderungen (Was?)", fontsize=11, color=GREY)
    for sp in ax.spines.values():
        sp.set_color(BORDER)
    save(fig, "pm-stacey.png")


def scrum():
    fig, ax = canvas(10, 4.4)
    box(ax, 1, 17, 15, 9, "Product\nBacklog", fc=LIGHT, size=11, bold=True)
    box(ax, 22, 17, 15, 9, "Sprint\nPlanning", fc=GREY, ec="none", tc="white", size=11, bold=True)
    box(ax, 43, 17, 15, 9, "Sprint\nBacklog", fc=LIGHT, size=11, bold=True)
    ax.add_patch(plt.Circle((70, 21.5), 9.5, fc="none", ec=RED, lw=3))
    ax.text(70, 21.5, "Sprint\n1–4 Wochen", ha="center", va="center", fontsize=11, weight="bold", color=RED)
    ax.text(70, 33.5, "Daily Scrum (täglich, 15 min)", ha="center", fontsize=10, color=TEXT)
    box(ax, 84, 17, 15, 9, "Increment\n(Definition\nof Done)", fc=GREY, ec="none", tc="white", size=10, bold=True)
    for a, b in [((16, 21.5), (22, 21.5)), ((37, 21.5), (43, 21.5)), ((58, 21.5), (60.5, 21.5)), ((79.5, 21.5), (84, 21.5))]:
        arrow(ax, a, b)
    box(ax, 62, 2, 18, 6, "Sprint Review", fc=LIGHT, size=10)
    box(ax, 82, 2, 17, 6, "Retrospektive", fc=LIGHT, size=10)
    arrow(ax, (91, 17), (85, 8))
    arrow(ax, (62, 5), (8.5, 17), rad=-0.15, color=MUTED)
    ax.text(1, 3, "Feedback aus dem Review →\nProduct Backlog verfeinern (Refinement)", fontsize=9.5, color=MUTED)
    ax.text(1, 40, "Rollen: Product Owner · Scrum Master · Developers", fontsize=11, color=GREY, weight="bold")
    save(fig, "pm-scrum.png")


def kanban_board():
    fig, ax = canvas(9, 3.8)
    cols = [("Backlog", None), ("Analyse", 2), ("Entwicklung", 3), ("Test", 2), ("Fertig", None)]
    cards = {0: ["Offline-Modus", "Foto-Upload", "Push-Hinweis"], 1: ["Unterschrift"], 2: ["Login", "Tourliste", "Scanner"],
             3: ["Stammdaten"], 4: ["Prototyp", "Logo"]}
    for i, (c, wip) in enumerate(cols):
        x = 1 + i * 18
        ax.add_patch(Rectangle((x, 1), 17, 33, fc=LIGHT, ec=BORDER))
        ax.text(x + 8.5, 35.5, c + (f"  (WIP {wip})" if wip else ""), ha="center", fontsize=11, weight="bold",
                color=RED if wip and len(cards[i]) >= wip else GREY)
        for k, t in enumerate(cards[i]):
            box(ax, x + 1.5, 27 - k * 7, 14, 5.5, t, fc="white", ec=GREY, size=9.5, round_=False, lw=1)
    save(fig, "pm-kanban.png")


# --------------------------------------------------------------- Termin 6
def psp():
    fig, ax = canvas(10, 4.2)
    box(ax, 38, 34, 24, 6, "1 LieferApp", fc=GREY, ec="none", tc="white", size=12, bold=True)
    tps = [("1.1 Projekt-\nmanagement", ["1.1.1 Planung", "1.1.2 Steuerung", "1.1.3 Abschluss"]),
           ("1.2 Analyse &\nDesign", ["1.2.1 Anforderungen", "1.2.2 UX-Design"]),
           ("1.3 Entwicklung", ["1.3.1 Backend-API", "1.3.2 App", "1.3.3 TMS-Anbindung"]),
           ("1.4 Test &\nEinführung", ["1.4.1 Integrationstest", "1.4.2 Schulung", "1.4.3 Pilotbetrieb"])]
    for i, (tp, aps) in enumerate(tps):
        x = 1 + i * 25
        box(ax, x, 22, 22, 7, tp, fc=LIGHT, size=10.5, bold=True)
        ax.plot([50, 50, x + 11, x + 11], [34, 31.5, 31.5, 29], color=GREY, lw=1.3)
        for k, ap in enumerate(aps):
            box(ax, x + 3, 14 - k * 6.2, 19, 4.8, ap, size=9.5, round_=False, lw=1.2,
                ec=RED, fc="white")
            ax.plot([x + 1.5, x + 1.5, x + 3], [22, 16.4 - k * 6.2, 16.4 - k * 6.2], color=GREY, lw=1)
    ax.text(1, 40, "Teilprojekte / Teilaufgaben", fontsize=9.5, color=MUTED)
    ax.text(70, 0, "rot umrandet: Arbeitspakete (unterste Ebene)", fontsize=9.5, color=RED)
    save(fig, "pm-psp.png")


ACTS = [  # id, name, duration, predecessors, FAZ, FEZ, SAZ, SEZ, GP, FP
    ("A", "Anforderungen", 5, "–", 0, 5, 0, 5, 0, 0),
    ("B", "UX-Design", 4, "A", 5, 9, 5, 9, 0, 0),
    ("C", "Backend-API", 8, "A", 5, 13, 11, 19, 6, 6),
    ("D", "App entwickeln", 10, "B", 9, 19, 9, 19, 0, 0),
    ("E", "Integrationstest", 5, "C, D", 19, 24, 19, 24, 0, 0),
    ("F", "Schulung vorb.", 3, "B", 9, 12, 21, 24, 12, 12),
    ("G", "Pilotbetrieb", 5, "E, F", 24, 29, 24, 29, 0, 0),
]


def node(ax, x, y, a, w=16, h=10.5):
    crit = a[8] == 0
    ec = RED if crit else GREY
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec=ec, lw=2 if crit else 1.4))
    for yy in (y + 3.5, y + 7):
        ax.plot([x, x + w], [yy, yy], color=ec, lw=0.9)
    for xx in (x + w / 3, x + 2 * w / 3):
        ax.plot([xx, xx], [y + 7, y + h], color=ec, lw=0.9)
        ax.plot([xx, xx], [y, y + 3.5], color=ec, lw=0.9)
    c = [x + w / 6, x + w / 2, x + 5 * w / 6]
    for cx, v in zip(c, [a[4], a[2], a[5]]):
        ax.text(cx, y + 8.75, str(v), ha="center", va="center", fontsize=9.5)
    ax.text(x + w / 2, y + 5.25, f"{a[0]}  {a[1]}", ha="center", va="center", fontsize=9, weight="bold",
            color=RED if crit else TEXT)
    for cx, v in zip(c, [a[6], a[8], a[7]]):
        ax.text(cx, y + 1.75, str(v), ha="center", va="center", fontsize=9.5)


def netzplan():
    fig, ax = canvas(10.5, 4.2)
    pos = {"A": (1, 16), "B": (21, 29), "C": (23, 2), "D": (43, 29), "F": (50, 2), "E": (66, 29), "G": (86, 16)}
    w, h = 16, 10.5
    for a in ACTS:
        node(ax, *pos[a[0]], a, w, h)
    edges = [("A", "B"), ("A", "C"), ("B", "D"), ("B", "F"), ("C", "E"), ("D", "E"), ("E", "G"), ("F", "G")]
    crit = {a[0] for a in ACTS if a[8] == 0}
    for s, t in edges:
        (x1, y1), (x2, y2) = pos[s], pos[t]
        c = RED if s in crit and t in crit else GREY
        arrow(ax, (x1 + w, y1 + h / 2), (x2, y2 + h / 2), color=c, lw=1.8 if c == RED else 1.3)
    ax.set_ylim(0, 42)
    save(fig, "pm-netzplan.png")


def netzplan_legend():
    fig, ax = canvas(4.2, 2.2)
    w, h = 30, 16
    x, y = 6, 2
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec=GREY, lw=1.6))
    for yy in (y + h / 3, y + 2 * h / 3):
        ax.plot([x, x + w], [yy, yy], color=GREY, lw=1)
    for xx in (x + w / 3, x + 2 * w / 3):
        ax.plot([xx, xx], [y + 2 * h / 3, y + h], color=GREY, lw=1)
        ax.plot([xx, xx], [y, y + h / 3], color=GREY, lw=1)
    c = [x + w / 6, x + w / 2, x + 5 * w / 6]
    for cx, v in zip(c, ["FAZ", "D", "FEZ"]):
        ax.text(cx, y + 5 * h / 6, v, ha="center", va="center", fontsize=11, weight="bold", color=GREY)
    ax.text(x + w / 2, y + h / 2, "Nr.  Vorgang", ha="center", va="center", fontsize=11, weight="bold")
    for cx, v in zip(c, ["SAZ", "GP", "SEZ"]):
        ax.text(cx, y + h / 6, v, ha="center", va="center", fontsize=11, weight="bold", color=GREY)
    save(fig, "pm-netzplan-knoten.png")


def gantt():
    fig, ax = plt.subplots(figsize=(9.5, 3.8), dpi=200)
    for i, a in enumerate(ACTS):
        crit = a[8] == 0
        ax.barh(i, a[2], left=a[4], color=RED if crit else GREY, height=0.55)
        if a[8]:
            ax.barh(i, a[8], left=a[5], color="none", edgecolor=MUTED, hatch="///", height=0.55, lw=0.8)
    ax.plot(29, len(ACTS) - 0.0, "D", color=AMBER, ms=9)
    ax.text(29.4, len(ACTS) - 0.0, "Go-live", va="center", fontsize=9.5)
    ax.set_yticks(range(len(ACTS)), [f"{a[0]}  {a[1]}" for a in ACTS], fontsize=10)
    ax.set_ylim(len(ACTS) + 0.6, -0.6)
    ax.set_xlim(0, 32)
    ax.set_xlabel("Arbeitstage", fontsize=10, color=GREY)
    ax.grid(axis="x", color=BORDER, lw=0.8)
    ax.set_axisbelow(True)
    for sp in ["top", "right", "left"]:
        ax.spines[sp].set_visible(False)
    ax.set_title("rot: kritischer Pfad   ·   grau: unkritisch   ·   schraffiert: Gesamtpuffer", fontsize=9.5, color=MUTED, loc="left")
    save(fig, "pm-gantt.png")


# --------------------------------------------------------------- Termin 7
def amortisation():
    fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=200)
    years = [0, 1, 2, 3, 4]
    cum = [-120, -70, -20, 30, 80]
    ax.bar(years, cum, color=[RED if v < 0 else GREY for v in cum], width=0.55)
    ax.axhline(0, color=TEXT, lw=1)
    ax.axvline(2.4, color=AMBER, lw=2, ls="--")
    ax.text(2.45, 60, "Amortisation\nnach 2,4 Jahren", fontsize=10, color=TEXT, va="center")
    for x, v in zip(years, cum):
        ax.text(x, v + (5 if v >= 0 else -5), f"{v} T€", ha="center", va="bottom" if v >= 0 else "top", fontsize=9.5)
    ax.set_xticks(years, [f"Jahr {y}" for y in years])
    ax.set_ylabel("kumulierter Rückfluss (T€)", fontsize=10, color=GREY)
    ax.set_ylim(-145, 105)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    save(fig, "pm-amortisation.png")


RISKS = [("R1", 3, 4), ("R2", 4, 4), ("R3", 3, 5), ("R4", 2, 4), ("R5", 2, 2), ("R6", 4, 3)]


def risk_matrix():
    fig, ax = plt.subplots(figsize=(5.6, 4.6), dpi=200)
    for p in range(1, 6):
        for s in range(1, 6):
            v = p * s
            c = "#F7C6CC" if v >= 15 else ("#FCE8B2" if v >= 8 else "#D9EAD3")
            ax.add_patch(Rectangle((s - 0.5, p - 0.5), 1, 1, fc=c, ec="white", lw=2))
            ax.text(s + 0.36, p - 0.36, str(v), fontsize=7, color=MUTED, ha="right", va="bottom")
    offs = {}
    for r, p, s in RISKS:
        k = offs.get((p, s), 0)
        offs[(p, s)] = k + 1
        ax.plot(s - 0.15 + 0.3 * k, p + 0.05, "o", color=RED, ms=17)
        ax.text(s - 0.15 + 0.3 * k, p + 0.05, r, ha="center", va="center", color="white", fontsize=8, weight="bold")
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6), ["sehr\ngering", "gering", "mittel", "hoch", "sehr\nhoch"], fontsize=8.5)
    ax.set_yticks(range(1, 6), ["sehr gering", "gering", "mittel", "hoch", "sehr hoch"], fontsize=8.5)
    ax.set_xlabel("Schadensausmaß", fontsize=10, color=GREY)
    ax.set_ylabel("Eintrittswahrscheinlichkeit", fontsize=10, color=GREY)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    save(fig, "pm-risikomatrix.png")


# --------------------------------------------------------------- Termin 8
def mta():
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=200)
    reports = [0, 2, 4, 6, 8, 10]
    ms = {"M1 Design fertig": [4, 4, 4, None, None, None],
          "M2 App-Beta": [8, 8, 9, 9.5, 10, None],
          "M3 Go-live": [12, 12, 12, 13, 14, 14]}
    colors = [GREY, AMBER, RED]
    ax.plot([0, 15], [0, 15], color=BORDER, lw=1.5)
    for (name, vals), c in zip(ms.items(), colors):
        xs = [r for r, v in zip(reports, vals) if v is not None]
        ys = [v for v in vals if v is not None]
        ax.plot(xs, ys, "o-", color=c, lw=2, label=name)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 15)
    ax.set_xlabel("Berichtszeitpunkt (Woche)", fontsize=10, color=GREY)
    ax.set_ylabel("prognostizierter Termin (Woche)", fontsize=10, color=GREY)
    ax.legend(frameon=False, fontsize=9.5, loc="lower right")
    ax.text(10.5, 9.0, "Diagonale:\nMeilenstein erreicht", fontsize=8.5, color=MUTED)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    save(fig, "pm-mta.png")


def eva():
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=200)
    t = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    pv = [0, 10, 25, 45, 70, 100, 130, 155, 175, 190, 200]
    ev = [0, 8, 20, 36, 56, 80]
    ac = [0, 10, 24, 42, 68, 95]
    ax.plot(t, pv, color=GREY, lw=2.5, label="PV – Plankosten (geplanter Wert)")
    ax.plot(t[:6], ev, color=RED, lw=2.5, label="EV – Fertigstellungswert (Earned Value)")
    ax.plot(t[:6], ac, color=AMBER, lw=2.5, ls="--", label="AC – Istkosten (Actual Cost)")
    ax.axvline(5, color=BORDER, lw=1.2)
    ax.text(5.1, 185, "Stichtag", fontsize=9, color=MUTED)
    ax.annotate("", xy=(5.25, 80), xytext=(5.25, 100), arrowprops=dict(arrowstyle="<->", color=GREY))
    ax.text(5.4, 88, "SV = −20", fontsize=9)
    ax.annotate("", xy=(4.75, 80), xytext=(4.75, 95), arrowprops=dict(arrowstyle="<->", color=AMBER))
    ax.text(3.2, 86, "CV = −15", fontsize=9)
    ax.axhline(200, color=BORDER, lw=1, ls=":")
    ax.text(0.2, 203, "BAC = 200 T€", fontsize=9, color=MUTED)
    ax.set_xlabel("Projektmonat", fontsize=10, color=GREY)
    ax.set_ylabel("T€ (kumuliert)", fontsize=10, color=GREY)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 215)
    ax.legend(frameon=False, fontsize=9, loc="upper left", bbox_to_anchor=(0, 0.93))
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    save(fig, "pm-eva.png")


def burndown():
    fig, ax = plt.subplots(figsize=(6.6, 3.8), dpi=200)
    days = list(range(11))
    ideal = [40 - 4 * d for d in days]
    actual = [40, 40, 37, 34, 34, 29, 26, 21, 18]
    ax.plot(days, ideal, color=BORDER, lw=2, ls="--", label="ideal")
    ax.plot(days[:len(actual)], actual, "o-", color=RED, lw=2.2, label="verbleibende Story Points")
    ax.set_xticks(days)
    ax.set_xlabel("Sprint-Tag", fontsize=10, color=GREY)
    ax.set_ylabel("Story Points", fontsize=10, color=GREY)
    ax.legend(frameon=False, fontsize=9.5)
    for sp in ["top", "right"]:
        ax.spines[sp].set_visible(False)
    save(fig, "pm-burndown.png")


def regelkreis():
    fig, ax = canvas(9, 3.6)
    steps = [("Planen", "Soll festlegen"), ("Erfassen", "Ist messen"), ("Vergleichen", "Soll-Ist,\nPrognose"),
             ("Steuern", "Maßnahmen\nbeschließen")]
    pos = [(8, 20), (32, 20), (56, 20), (80, 20)]
    for (t, d), (x, y) in zip(steps, pos):
        box(ax, x - 9, y, 18, 8, t, fc=GREY if t != "Steuern" else RED, ec="none", tc="white", size=12, bold=True)
        ax.text(x, y - 2, d, ha="center", va="top", fontsize=10, color=TEXT)
    for i in range(3):
        arrow(ax, (pos[i][0] + 9, 24), (pos[i + 1][0] - 9, 24))
    arrow(ax, (80, 28), (8, 28), rad=0.25, color=RED)
    ax.set_ylim(0, 46)
    ax.text(44, 4, "Regelkreis: Abweichungen fließen in die Planung zurück", ha="center", fontsize=10, color=MUTED)
    save(fig, "pm-regelkreis.png")


if __name__ == "__main__":
    for f in [triangle, stakeholder_grid, kano, org_forms, tuckman, waterfall, vmodel, stacey, scrum, kanban_board,
              psp, netzplan, netzplan_legend, gantt, amortisation, risk_matrix, mta, eva, burndown, regelkreis]:
        f()
