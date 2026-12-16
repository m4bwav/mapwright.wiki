"""Render mapwright exports as 3D gallery pictures with matplotlib.

usage: python render3d.py WORLD_DIR CITY_DIR OUT_DIR
Needs numpy, Pillow and matplotlib. WORLD_DIR holds h257.png, h65.png, h49.png and
their .import.json from `mpw.py export --to godot`; CITY_DIR is a `mpw.py gen city` folder.
"""
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LightSource, LinearSegmentedColormap
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from PIL import Image

WORLD, CITY, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)


def heights(name):
    meta = json.load(open(os.path.join(WORLD, name + ".import.json")))
    v = np.array(Image.open(os.path.join(WORLD, name + ".png")), dtype=float)
    return meta["min_m"] + v * meta["metres_per_step"], meta


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)


TERRAIN = LinearSegmentedColormap.from_list("t", [
    (0.00, "#1d3557"), (0.27, "#457b9d"), (0.285, "#d9c89e"), (0.33, "#7fa06a"),
    (0.50, "#4f7a46"), (0.68, "#8c7b62"), (0.85, "#b9b0a6"), (1.00, "#ffffff")])


def raytraced():
    z, meta = heights("h257")
    z = np.flipud(z)
    land = np.maximum(z, 0)
    ls = LightSource(azdeg=315, altdeg=18)
    norm = (z - z.min()) / (z.max() - z.min())
    rgb = ls.shade_rgb(TERRAIN(norm)[..., :3], land, vert_exag=0.05, blend_mode="soft")
    fig = plt.figure(figsize=(12, 7.5), facecolor="#0e1116")
    ax = fig.add_subplot(projection="3d", facecolor="#0e1116")
    n = z.shape[0]
    x, y = np.meshgrid(np.arange(n), np.arange(n))
    ax.plot_surface(x, y, land * 1.5 / meta["metres_per_pixel"][0], facecolors=rgb, rstride=1, cstride=1,
                    linewidth=0, antialiased=True, shade=False)
    ax.view_init(elev=50, azim=-62)
    ax.set_box_aspect((1, 1, 0.22))
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "3d-raytraced-terrain.png")


def city():
    d = json.load(open(os.path.join(CITY, "features.geojson")))
    rng = np.random.default_rng(7)
    fig = plt.figure(figsize=(12, 7.5), facecolor="#f2e9dc")
    ax = fig.add_subplot(projection="3d", facecolor="#f2e9dc")
    polys, cols = [], []
    allpts = []
    for f in d["features"]:
        k = f["properties"]["kind"]
        if k not in ("building", "block", "plaza"):
            continue
        ring = f["geometry"]["coordinates"][0][:-1]
        allpts += ring
        if k != "building":
            polys.append([(x, y, 0) for x, y in ring])
            cols.append("#d8ccb8" if k == "block" else "#c9b48f")
            continue
        cx = np.mean([p[0] for p in ring]); cy = np.mean([p[1] for p in ring])
        r = math.hypot(cx, cy)
        h = max(8.0, 90 * math.exp(-r / 150) + rng.gamma(2, 4))
        top = [(x, y, h) for x, y in ring]
        polys.append(top); cols.append("#fbf7f0")
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            polys.append([(x1, y1, 0), (x2, y2, 0), (x2, y2, h), (x1, y1, h)])
            lit = 0.5 + 0.5 * math.cos(math.atan2(y2 - y1, x2 - x1) - math.radians(200))
            g = 0.55 + 0.35 * lit
            cols.append((g, g * 0.93, g * 0.86))
    pc = Poly3DCollection(polys, facecolors=cols, edgecolors="none")
    ax.add_collection3d(pc)
    a = np.array(allpts)
    ax.set_xlim(a[:, 0].min(), a[:, 0].max()); ax.set_ylim(a[:, 1].min(), a[:, 1].max()); ax.set_zlim(0, 220)
    ax.set_box_aspect((1, 1, 0.45), zoom=1.35)
    ax.view_init(elev=28, azim=-55)
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "3d-stylized-city.png")


def hexbin():
    w = json.load(open(os.path.join(WORLD, "w", "features.geojson")))
    pts = [f["geometry"]["coordinates"] for f in w["features"] if f["properties"].get("kind") == "settlement"]
    rank = {"city": 5, "town": 2, "village": 1}
    wts = [rank.get(f["properties"].get("rank"), 1) for f in w["features"] if f["properties"].get("kind") == "settlement"]
    z, meta = heights("h65")
    size = meta["ground_m"][0]
    R = size / 22
    hexes = {}
    for (x, y), wt in zip(pts, wts):
        q = (2 / 3 * x) / R
        r = (-x / 3 + math.sqrt(3) / 3 * y) / R
        cq, cr = round(q), round(r)
        hexes[(cq, cr)] = hexes.get((cq, cr), 0) + wt
    fig = plt.figure(figsize=(12, 7.5), facecolor="#101820")
    ax = fig.add_subplot(projection="3d", facecolor="#101820")
    n = z.shape[0]
    land = np.flipud(z) > 0
    polys, cols = [], []
    for i in range(n):
        for j in range(n):
            if land[i, j]:
                x0, y0, s = j * size / n, i * size / n, size / n
                polys.append([(x0, y0, 0), (x0 + s, y0, 0), (x0 + s, y0 + s, 0), (x0, y0 + s, 0)])
                cols.append("#2b3a46")
    cmap = plt.get_cmap("plasma")
    top = max(hexes.values())
    for (q, r), v in sorted(hexes.items(), key=lambda t: -(t[0][0] + t[0][1])):
        cx = R * 1.5 * q
        cy = R * math.sqrt(3) * (r + q / 2)
        h = v / top * size * 0.35
        ring = [(cx + R * 0.92 * math.cos(math.radians(60 * k)), cy + R * 0.92 * math.sin(math.radians(60 * k)))
                for k in range(6)]
        c = cmap(0.15 + 0.8 * v / top)
        polys.append([(x, y, h) for x, y in ring]); cols.append(c)
        for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
            polys.append([(x1, y1, 0), (x2, y2, 0), (x2, y2, h), (x1, y1, h)])
            f = 0.55 + 0.3 * (0.5 + 0.5 * math.cos(math.atan2(y2 - y1, x2 - x1) - math.radians(200)))
            cols.append((c[0] * f, c[1] * f, c[2] * f))
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))
    ax.set_xlim(0, size); ax.set_ylim(0, size); ax.set_zlim(0, size * 0.35)
    ax.set_box_aspect((1, 1, 0.35))
    ax.view_init(elev=32, azim=-60)
    ax.set_axis_off()
    fig.text(0.03, 0.94, "Settlement weight per hexagon (city 5, town 2, village 1)", color="#e8e8e8", fontsize=13)
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "3d-extruded-hexbin.png")


def voxel():
    z, meta = heights("h49")
    z = np.flipud(z)
    step = 400.0
    lv = np.where(z > 0, np.floor(z / step).astype(int) + 1, 0)
    n = z.shape[0]
    filled = np.zeros((n, n, lv.max() + 1), dtype=bool)
    colors = np.empty(filled.shape, dtype=object)
    for i in range(n):
        for j in range(n):
            if lv[i, j] == 0:
                filled[j, i, 0] = True
                colors[j, i, 0] = "#3a86c8"
                continue
            for k in range(lv[i, j] + 1):
                filled[j, i, k] = True
                hh = k * step
                colors[j, i, k] = ("#e3d39a" if hh < 200 else "#6ab04c" if hh < 1600 else
                                   "#8d7b68" if hh < 3200 else "#f4f4f4")
    fig = plt.figure(figsize=(12, 7.5), facecolor="#cfe8f5")
    ax = fig.add_subplot(projection="3d", facecolor="#cfe8f5")
    ax.voxels(filled, facecolors=colors, edgecolor=(0, 0, 0, 0.18), linewidth=0.3, shade=True,
              lightsource=LightSource(azdeg=315, altdeg=40))
    ax.set_box_aspect((1, 1, filled.shape[2] / n * 1.2))
    ax.view_init(elev=35, azim=-58)
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "3d-voxel.png")


def lowpoly():
    z, meta = heights("h65")
    z = np.flipud(z)
    n = z.shape[0]
    zs = np.maximum(z, 0) * 3 / meta["metres_per_pixel"][0]
    norm = (z - z.min()) / (z.max() - z.min())
    ls = np.array([-1, 1, 1.3]); ls = ls / np.linalg.norm(ls)
    polys, cols = [], []
    for i in range(n - 1):
        for j in range(n - 1):
            p = [(j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)]
            for tri in ((p[0], p[1], p[2]), (p[0], p[2], p[3])) if (i + j) % 2 else ((p[0], p[1], p[3]), (p[1], p[2], p[3])):
                v = np.array([(x, y, zs[y, x]) for x, y in tri])
                nrm = np.cross(v[1] - v[0], v[2] - v[0]); nrm = nrm / (np.linalg.norm(nrm) or 1)
                if nrm[2] < 0:
                    nrm = -nrm
                lit = 0.45 + 0.55 * max(0, float(nrm @ ls))
                c = np.array(TERRAIN(np.mean([norm[y, x] for x, y in tri]))[:3]) * lit
                polys.append(v); cols.append(np.clip(c, 0, 1))
    fig = plt.figure(figsize=(12, 7.5), facecolor="#f6e7d2")
    ax = fig.add_subplot(projection="3d", facecolor="#f6e7d2")
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors=cols, linewidths=0.2))
    ax.set_xlim(0, n); ax.set_ylim(0, n); ax.set_zlim(0, zs.max())
    ax.set_box_aspect((1, 1, 0.22))
    ax.view_init(elev=40, azim=-60)
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    save(fig, "3d-low-poly.png")


for fn in (raytraced, city, hexbin, voxel, lowpoly):
    fn()
    print("done", fn.__name__)
