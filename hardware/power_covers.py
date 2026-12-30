"""Terminal hoods for the Mean Well UHP-500-5 and a box for the AC inlet (PETG).

  hood_ac        slips over the supply's AC end (L, N, earth): covers the terminals and the
                 open strip of the case behind them, with one slot for the three AC wires
  hood_dc        the same over the DC end (two +V, two -V screws), longer for the 12 AWG
                 fork terminals, with a wide slot for the four feeds and the controller lead
  inlet_box      holds the switched, fused IEC C14 inlet on an end stile's inner side slot,
                 inlet facing down; two tabs take M5 (or M4) screws into T-nuts
  inlet_lid      closes the box's open side; 4 M3 screws
  inlet_fit_test a 2 mm plate with the inlet's cutout: print it first (10 minutes) and
                 check the inlet snaps in

The supply lies across two struts, 226 mm apart between centres, its base on their backs and
a screw in each of its four slots. Each hood drops straight down over one end once the wiring
is done: it's open underneath, and the wires leave through a slot in the end wall that's open
at the bottom; a zip tie through the slits beside it holds them and closes the slot. Two ears
screw into the strut under that end, in the same slot as the supply's own screws, with M4
screws and T-nuts, outside the case's sides, so a hood comes off without loosening the supply.

Hood axes: u along the supply, outward from its end face (u = 0); v across it; w up from
the base (w = 0 is the strut's back face).

    .tools/cad-venv/bin/python hardware/power_covers.py

Writes hardware/stl/{hood_ac,hood_dc,inlet_box,inlet_lid,inlet_fit_test}.stl and
docs/diagrams/power-covers.png.
"""
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold

from mounts import SEGMENTS, write_stl

ROOT = Path(__file__).resolve().parent

# The supply (Mean Well drawing, checked against the photos)
PSU_W = 81.0          # case width
PSU_H = 31.0          # case height

STRUT_W = 20.0        # the strut under each end
STRUT_C = 3.0         # strut centre inboard of the case end (the mounting slots' centres)

# Hoods
CLR = 0.5             # clearance each side and over the top
WALL = 2.4            # sides, top and end wall
OVERLAP = 26.0        # how far the hood reaches back over the case from its end. Covers the
                      # open strip behind each terminal block (about 14 mm on the AC end, 19 mm
                      # on the DC end) and stops on solid cover, short of the vent holes
                      # (25 mm of label on the AC end, about 29 mm on the DC end)
EAR_T = 4.0           # ear thickness
EAR_OUT = 13.0        # how far each ear reaches beyond the hood's side
EAR_HOLE = 4.5        # M4 clearance
EAR_HOLE_AT = 7.0     # hole centre beyond the hood's side
ZIP_FROM = 4.0        # zip-tie slits' bottom, above the base

HOODS = {
    # chamber beyond the end, wire slot width, slot top above the base
    "hood_ac": dict(reach=22.0, slot_w=10.0, slot_top=22.0),
    "hood_dc": dict(reach=32.0, slot_w=44.0, slot_top=24.0),
}

# The inlet (measured flange 47.2 x 28.8 mm)
CUT_W, CUT_H = 47.5, 28.0   # panel cutout, from test fits, with the body's keyed corners
KEY = 5.0             # switch-end chamfers: cut this much off each side of the width (the body's
                      # flat end measures about 17 mm, so the cutout's is 18)
KEY_ALONG = 4.5       # ...and run this far along the length
FLANGE_W, FLANGE_H = CUT_W + 3, CUT_H + 3   # estimated: the flange's lip is wider than the cutout
CUT_T = 2.0           # panel thickness at the cutout: the snap latches' range
INLET_DEPTH = 42.0    # body behind the panel plus the crimped spade connectors

# Inlet box. Axes: x out from the stile's inner side face, y up, z from the stile's front
# face toward the wall (the stile is 20 mm deep; the wall is about 65 mm from its front).
BOX_WALL = 2.5
MOUNT_T = 4.0         # the wall against the stile, and its tabs
IN_X = 42.0           # inside, across (the inlet's short side)
INLET_X = MOUNT_T + FLANGE_H / 2 + 1.0   # inlet centre: nearer the stile, clear of the lid bosses
IN_Z = 51.0           # inside, toward the wall (the inlet's long side): the box ends about 9 mm
                      # short of the wall
IN_Y = INLET_DEPTH + 6.0
TAB_L = 16.0          # each tab beyond the box, along the stile
TAB_HOLE = 5.5        # M5 clearance (M4 works too)
SLOT_Z = 10.0         # the stile's slot centreline
BOSS = 7.0            # lid screw bosses, square
BOSS_DEPTH = 8.0
PILOT = 2.6           # M3 screws thread straight into PETG
LID_T = 2.5
CORD_HOLE = 10.0      # wire exit in the top
ZIP_W, ZIP_L = 2.0, 5.0   # zip-tie slots (a 4.8 mm tie fits)


def box(x0, y0, z0, x1, y1, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def cyl(r, h, axis="z"):
    c = Manifold.cylinder(h, r, circular_segments=SEGMENTS)
    if axis == "x":
        c = c.rotate((0, 90, 0))
    elif axis == "y":
        c = c.rotate((-90, 0, 0))
    return c


# ---------------------------------------------------------------------------- hoods
def hood(reach, slot_w, slot_top):
    """In (u, v, w) as x, y, z. Open underneath, so it drops onto the supply after wiring."""
    iv = PSU_W / 2 + CLR              # inside half-width
    ov = iv + WALL                    # outside half-width
    top = PSU_H + CLR                 # inside height
    u0, u1 = -OVERLAP, reach + WALL   # the hood's ends
    shell = box(u0, -ov, 0, u1, ov, top + WALL)
    shell -= box(u0 - 1, -iv, -1, reach, iv, top)
    # Wire slot in the end wall, open at the bottom
    shell -= box(reach - 1, -slot_w / 2, -1, u1 + 1, slot_w / 2, slot_top)
    # Zip-tie slits either side of it: a tie round the wires also closes the slot's bottom
    for s in (-1, 1):
        zv = s * (slot_w / 2 + 3 + ZIP_W / 2)
        shell -= box(reach - 1, zv - ZIP_W / 2, ZIP_FROM, u1 + 1, zv + ZIP_W / 2, ZIP_FROM + ZIP_L)
    # Ears on the strut's centreline, outside the case's sides. Each is chamfered at 45
    # degrees on its outboard end, so the hood prints standing on its end wall without support.
    ec = -STRUT_C
    prof = CrossSection([[(ec - 10, 0), (ec + 12, 0), (ec + 12 - EAR_OUT, EAR_OUT), (ec - 10, EAR_OUT)]])
    ear = prof.extrude(EAR_T)         # x = u, y = distance beyond the side, z = w
    ear -= cyl(EAR_HOLE / 2, EAR_T + 2).translate((ec, EAR_HOLE_AT, -1))
    shell += ear.translate((0, ov, 0))
    shell += ear.mirror((0, 1, 0)).translate((0, -ov, 0))
    return shell


def hood_print_pose(m):
    """End wall down: the top and sides print as upright walls."""
    return m.rotate((0, 90, 0))


# ---------------------------------------------------------------------------- inlet box
def inlet_box():
    ox = MOUNT_T + IN_X               # open side (the lid goes here)
    oz = IN_Z + 2 * BOX_WALL
    oy = CUT_T + IN_Y + BOX_WALL
    b = box(0, 0, 0, ox, oy, oz)
    b -= box(MOUNT_T, CUT_T, BOX_WALL, ox + 1, oy - BOX_WALL, oz - BOX_WALL)
    # Tabs: the mounting wall carries on past the box, above and below, on the stile only
    for y0, y1, hy in ((-TAB_L, 0, -TAB_L / 2), (oy, oy + TAB_L, oy + TAB_L / 2)):
        b += box(0, y0, 0, MOUNT_T, y1, 20.0)
        b -= cyl(TAB_HOLE / 2, MOUNT_T + 2, "x").translate((-1, hy, SLOT_Z))
    # Gusset where the top tab meets the box (the bottom one would foul the inlet's flange)
    b += CrossSection([[(0, 0), (5, 0), (0, 5)]]).extrude(20.0).translate((MOUNT_T, oy, 0))
    # The inlet's keyed cutout in the floor, switch end toward the stile's front (z = 0)
    b -= cutout(CUT_T + 2).translate((INLET_X, -1, BOX_WALL + IN_Z / 2))
    # Lid screw bosses in the four corners of the open side
    pilots = []
    for y0 in (CUT_T, oy - BOX_WALL - BOSS):
        for z0 in (BOX_WALL, oz - BOX_WALL - BOSS):
            b += box(ox - BOSS_DEPTH, y0, z0, ox, y0 + BOSS, z0 + BOSS)
            pilots.append((y0 + BOSS / 2, z0 + BOSS / 2))
    for py, pz in pilots:
        b -= cyl(PILOT / 2, BOSS_DEPTH + 1, "x").translate((ox - BOSS_DEPTH, py, pz))
    # Wire exit in the top, with zip-tie slots beside it
    hx, hz = MOUNT_T + IN_X / 2, BOX_WALL + IN_Z / 2
    b -= cyl(CORD_HOLE / 2, BOX_WALL + 2, "y").translate((hx, oy - BOX_WALL - 1, hz))
    for s in (-1, 1):
        zz = hz + s * (CORD_HOLE / 2 + 5)
        b -= box(hx - ZIP_L / 2, oy - BOX_WALL - 1, zz - ZIP_W / 2, hx + ZIP_L / 2, oy + 1, zz + ZIP_W / 2)
    return b, pilots, (ox, oy, oz)


def inlet_lid(pilots, size):
    ox, oy, oz = size
    lid = box(0, 0, 0, LID_T, oy, oz)
    for py, pz in pilots:
        lid -= cyl(3.4 / 2, LID_T + 2, "x").translate((-1, py, pz))
    return lid


def cutout(h):
    """The keyed cutout, centred on x = z = 0, from y = 0 up to h: CUT_H across x, CUT_W along
    z, with the switch end's corners (low z) chamfered by KEY."""
    x0, x1, z0, z1 = -CUT_H / 2, CUT_H / 2, -CUT_W / 2, CUT_W / 2
    pts = [(x0, z0 + KEY_ALONG), (x0 + KEY, z0), (x1 - KEY, z0), (x1, z0 + KEY_ALONG), (x1, z1), (x0, z1)]
    # Drawn in (x, z), extruded along +Z, then turned so the extrusion runs along +y
    return CrossSection([pts]).extrude(h).rotate((-90, 0, 0)).mirror((0, 0, 1))


def inlet_fit_test():
    t = box(0, 0, 0, CUT_H + 12, CUT_T, CUT_W + 12)
    t -= cutout(CUT_T + 2).translate(((CUT_H + 12) / 2, -1, (CUT_W + 12) / 2))
    return t.rotate((-90, 0, 0))
    return t


# ---------------------------------------------------------------------------- checks
def check(name, m):
    assert m.genus() >= 0 and not m.is_empty(), name
    lo, hi = np.asarray(m.bounding_box()[:3]), np.asarray(m.bounding_box()[3:])
    return hi - lo


def _outline(ax, m, color, alpha):
    for poly in m.project().to_polygons():
        q = np.asarray(poly)
        ax.fill(np.r_[q[:, 0], q[0, 0]], np.r_[q[:, 1], q[0, 1]], color=color, alpha=alpha, lw=0.6,
                ec="0.2")


def preview(parts, path):
    """Orthographic views: each part looked at along each of its three axes."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    views = (("from above", (0, 0, 0)), ("from the end", (0, 90, 0)), ("from the side", (90, 0, 0)))
    fig, axes = plt.subplots(len(parts), 3, figsize=(13, 3.6 * len(parts)))
    for row, (title, m, names) in zip(axes, parts):
        for ax, (vname, rot), label in zip(row, views, names):
            v = m.rotate(rot)
            lo = np.asarray(v.bounding_box()[:3])
            v = v.translate(tuple(-lo))
            _outline(ax, v, "#8fb3d9", 0.9)
            hi = np.asarray(v.bounding_box()[3:])
            ax.set_title(f"{title}, {label}: {hi[0]:.0f} x {hi[1]:.0f} mm", fontsize=9)
            ax.set_aspect("equal"); ax.grid(alpha=0.3)
            ax.set_xlim(-5, max(hi[0], hi[1]) + 5); ax.set_ylim(-5, hi[1] + 5)
    fig.suptitle("UHP-500-5 terminal hoods and the AC inlet box (silhouettes, mm)", fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=100)
    plt.close(fig)


def main():
    out = ROOT / "stl"
    shown = []
    for name, p in HOODS.items():
        m = hood(**p)
        d = check(name, m)
        # The wire slot and its tie slits stay inside the case's width
        assert p["slot_w"] / 2 + 3 + ZIP_W < PSU_W / 2, name
        assert p["slot_top"] < PSU_H, name
        # The ears sit on the strut (20 mm wide, centred STRUT_C in from the case's end)
        assert EAR_HOLE / 2 + 3 < STRUT_W / 2, name
        write_stl(hood_print_pose(m), out / f"{name}.stl")
        print(f"{name}: {d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f} mm (u, v, w)")
        shown.append((name, m, ("top", "end wall (wire slot)", "side (ears at the bottom)")))
    b, pilots, size = inlet_box()
    lid = inlet_lid(pilots, size)
    for name, m in (("inlet_box", b), ("inlet_lid", lid), ("inlet_fit_test", inlet_fit_test())):
        d = check(name, m)
        write_stl(m.rotate((0, -90, 0)) if name != "inlet_fit_test" else m, out / f"{name}.stl")
        print(f"{name}: {d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f} mm")
    assert CUT_W < FLANGE_W - 1 and CUT_H < FLANGE_H - 1, "the flange must overlap the cutout"
    # The inlet's body (as wide as the cutout) clears the mounting wall and the lid bosses,
    # and its flange clears the bottom tab
    assert INLET_X - CUT_H / 2 > MOUNT_T + 1
    assert INLET_X + CUT_H / 2 < size[0] - BOSS_DEPTH - 1.5, (INLET_X + CUT_H / 2, size[0] - BOSS_DEPTH)
    assert INLET_X - FLANGE_H / 2 > MOUNT_T + 0.5
    assert IN_Z > CUT_W + 2 and size[2] <= 62, size
    shown.append(("inlet_box", b, ("stile face, tabs up/down", "from the open (lid) side", "top: wire exit and zip-tie slots")))
    preview(shown, ROOT.parent / "docs" / "diagrams" / "power-covers.png")


if __name__ == "__main__":
    main()
