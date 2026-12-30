# Power wiring and test guide

How to wire the twelve P5 panels with the two Mean Well LRS-100-5 supplies you have now,
how to measure what the wall really draws, and how to wire a single Mean Well UHP-500-5 if
you move to one.

> **Mains safety.** The supplies have exposed 120 V AC terminals. Do all wiring with the
> cord unplugged, cover the AC terminals before plugging in, and connect every earth (FG / ⏚)
> terminal. If you're not comfortable with mains wiring, have an electrician do the AC side;
> the 5 V side is low voltage but carries enough current to melt undersized wire.

## 1. Which panel is which

The full layout, with drawings, is in [`assembly-guide.md`](assembly-guide.md) section 2. In
short, numbered by chain position (1 = the panel the controller plugs into), **seen from the
front**:

```
          col 1     col 2     col 3     col 4
row 1   [  4  ] ← [  3  ] ← [  2  ] ← [  1  ]   upright      (controller on panel 1)
row 2   [  5  ] → [  6  ] → [  7  ] → [  8  ]   upside down
row 3   [ 12  ] ← [ 11  ] ← [ 10  ] ← [  9  ]   upright
```

With two supplies, **supply A powers panels 1 to 6 and supply B powers panels 7 to 12**,
seen from the front:

```
row 1   [ A ] [ A ] [ A ] [ A ]
row 2   [ A ] [ A ] [ B ] [ B ]
row 3   [ B ] [ B ] [ B ] [ B ]
```

Keep this split. With "Power supplies" set to 2 (Settings tab, the default), the power
limiter assumes exactly these panels on each supply (`web/power.js`). If you wire it
differently, the limiter protects the wrong supply.

## 2. Current per panel (what to plan for)

| Figure | Per panel | 6 panels (one LRS-100-5) | 12 panels |
| --- | --- | --- | --- |
| Full white, 100% (seller spec) | 4.9 A | 29.5 A | 59 A |
| Full white, 100% (Waveshare, PMD Way) | 4.0 A | 24 A | 48 A |
| LRS-100-5 rating | | **18 A** (firmware budget 15.3 A) | |

With the LRS-100-5s, all-white can't reach 100%. The firmware dims any frame that would pass
15.3 A on either supply. Section 5 measures where the real limit is.

## 3. Wiring with the two LRS-100-5 supplies

![Rear wiring, two supplies](diagrams/wall-rear-two-supplies.svg)

### Parts

| Part | Quantity | Notes |
| --- | --- | --- |
| Mean Well LRS-100-5 | 2 | You have these |
| IEC inlet with switch and fuse, plus a 3-prong cord | 1 or 2 | Or one switched power strip; one switch for the whole wall |
| Lever-terminal distribution block (a DIN-rail part, screwed to the frame's rail here), 2 in / 12 out as **two isolated 1-in / 6-out halves** (JANDECCN KV4212, 32 A, 28-12 AWG) | 2 | One for +5 V, one for GND. Orange half = supply A, blue half = supply B |
| M3 drop-in T-nuts for 2020 and M3 x 8 screws | 4 | The blocks onto the lower seam rail, through their 4 mm holes |
| 14 AWG stranded wire, red and black | about 1 m each | Supply to its half of each block |
| Inline blade fuse holder, 14 AWG, with 20 A fuse | 2 | On each supply's +V feed, close to the supply |
| 14 AWG black wire | 30 cm | Joins the two supplies' grounds (second −V screw to second −V screw) |
| 16 or 18 AWG red and black wire | about 6 m each | Extends the panels' own leads where they don't reach the blocks |
| 2 A inline fuse, 20 AWG red/black, M3 ring terminals | 1 set | Controller power lead |
| Ring or fork terminals for the supply screws | 1 pack | No bare stranded wire under a screw. The lever blocks take bare stranded wire |
| Terminal covers (bought or printed) | 2 | Over the AC terminals |
| Multimeter | 1 | DC volts |
| **DC-capable** clamp meter | 1 | Many clamp meters measure AC only. Check it says "DC A" |

The panels' own power leads (4-pin plug on one end, red and black wires on the other)
connect each panel to the blocks. Cut the fork terminals off and strip the ends for the lever
terminals. If yours are splitters with two plugs on one lead, one lead powers two
neighbouring panels: pair them 1+2, 3+4, 5+6, 7+8, 9+10, 11+12.

**Why the two blocks don't join the supplies.** Each KV4212 is two separate circuits in one
housing: the orange input feeds only the orange outputs, the blue input only the blue ones.
So one block carries both supplies' +5 V without connecting them. Check it before wiring:
with the meter on continuity, an orange output to a blue output on the + block must **not**
beep. If it beeps, don't use that block for +5 V; the two supplies must never be connected
on the + side.

### LRS-100-5 terminals

From Mean Well's datasheet (case 238A), left to right on the terminal block:

```
 [ 1 L ] [ 2 N ] [ 3 ⏚ ] [ 4 -V ] [ 5 -V ] [ 6 +V ] [ 7 +V ]   (V.ADJ knob next to them)
```

**There is no input voltage switch:** the LRS-100 is full-range (85 to 264 V AC) and gives
full output from 115 V up, so it runs from a US outlet as it comes.

### Steps

1. Mount both supplies as in [`assembly-guide.md`](assembly-guide.md) section 6: on their
   adapters on the back of the lower seam rail, with the gap behind the frame left open.
   Screw the two blocks to the rail between them and label them "+5 V" and "GND", and each
   half "A (panels 1-6)" and "B (panels 7-12)".
2. AC side, cord unplugged: black (hot) to L, white (neutral) to N, green to ⏚. Fit the
   terminal cover.
3. Each supply's feeds, 14 AWG: +V (terminal 6) through the 20 A fuse to its half's input on
   the +5 V block; −V (terminal 4) to its half's input on the GND block. Supply A feeds the
   orange halves, supply B the blue halves. Put the fuse close to the supply.
4. Each panel: plug its lead into the panel's 5 V socket, then push the red wire into a +5 V
   output and the black wire into a GND output, both on its supply's half (panels 1-6
   orange, 7-12 blue). Strip to the length marked on the block, twist the strands, push in
   fully, close the lever and tug the wire. Where a lead doesn't reach, extend it in 16 or
   18 AWG with a lever splice.
5. Join the grounds: a 14 AWG black wire from supply A's second −V screw (terminal 5) to
   supply B's (terminal 5). The data ribbon between panels 6 and 7 crosses from one supply
   to the other, so the grounds must be common. **Never connect supply A's +V to supply
   B's**, at the supplies or on the blocks.
6. Controller power (see [`assembly-guide.md`](assembly-guide.md) section 4): during testing,
   power the board from the laptop through its USB-C data port and leave the supply lead off.
   For the permanent install, run the 2 A-fused red/black lead from supply A's second
   terminals (+V terminal 7, −V terminal 5, with the ground join) to the board's two M3
   "screen power" terminals (5 V and GND). Don't connect both at once. With splitter leads,
   the blocks have spare outputs, and the lead can come from the orange halves instead.
7. HUB75 data: the board plugs straight onto panel 1's IN header; then OUT to IN along the
   chain, as in the drawing.

## 4. Wiring with one Mean Well UHP-500-5

### Mounting and cooling

The supply screws across the frame's middle two struts with four M4 x 8 screws and T-nuts
through its slots (`assembly-guide.md` section 6), with printed hoods over both ends
(`hardware/README.md`). Mean Well rates it for its full 80 A only when it's bolted to an
aluminium plate 450 × 450 × 3 mm; without the plate, at 115 V, it's good for about 60%
(48 A). This wall doesn't use a plate: the firmware setting below keeps it to about 41 A.

### Terminals (from the datasheet)

```
 AC input TB1:   1 = L    2 = N    3 = ⏚ earth             (torque 5 kgf·cm)
 DC output TB2/TB3:  1, 2 = −V     3, 4 = +V                (torque 8 kgf·cm)
```

Input is 90 to 264 V AC, full output from 110 V up, so no voltage switch to set.

### Parts (in addition to the cord, meters and connectors above)

| Part | Quantity | Notes |
| --- | --- | --- |
| The two lever blocks (+5 V and GND), as for two supplies | 2 | No bus bars needed |
| 12 AWG stranded pure-copper wire, red and black, about 0.5 m per feed | 2 of each | Supply to blocks, one wire per output screw. Not copper-clad aluminium |
| Fork terminals for 12-10 AWG | 4 | At the supply's screws; bare wire into the levers |
| Inline blade-fuse holder for 12 AWG, with a 25 A fuse | 2 | One on each +V wire, close to the supply. The 14 AWG holders are too light |
| 6.3 A slow-blow (T) fuse | 1 | In the inlet: the supply's cold inrush is about 30 A |

### Diagram

![Rear wiring, one supply](diagrams/wall-rear-single-supply.svg)

- **+5 V block:** one wire from each +V screw, each through its own 25 A fuse, one to the
  orange input and one to the blue. The halves aren't joined inside, so both wires are needed.
- **GND block:** one wire from each −V screw, unfused, to its orange and blue inputs.
- **Panels:** 1 to 6 on the orange halves, 7 to 12 on the blue, as with two supplies. No
  ground-join wire: the supply's −V screws are joined inside it.
- **Controller:** its 2 A-fused lead on one +V and one −V screw, beside the block wires.

Firmware: open the console's Settings tab and, under "Power supplies", set **Supplies: 2,
Amps each: 24, Budget %: 85**, then Save. It's one supply, but its two feeds work like two:
this keeps each half (its fuse and its block) under about 20 A, and the whole wall under about
41 A, inside the 48 A the supply gives without a plate. With Supplies at 1, one bright half
could draw nearly 30 A through one 25 A fuse. The same over the API:
`PUT /api/settings {"power": {"supplies": 2, "rated_a": 24, "budget_pct": 85}}`.

If you ever bolt it to the 450 × 450 × 3 mm plate, the supply is good for 80 A, but each feed's
25 A fuse and 12 AWG wire still limit its half: keep Amps each at 24. Going back to the two
LRS-100-5s, set Supplies: 2, Amps each: 18, Budget %: 85.

## 5. Tests

Do these in order. Record the numbers in the table at the end and send them over; they set
the firmware's power model to your real panels.

### Firmware builds you'll use

From the `firmware/` folder, with the board on USB-C:

```
# Panel order and orientation
PLATFORMIO_BUILD_FLAGS="-DWALL_TEST_PATTERN" ../.tools/pio-venv/bin/pio run -e display_dev -t upload

# Current measurements, 18 A supplies (brightness capped at 50% so a stray key can't trip them)
PLATFORMIO_BUILD_FLAGS="-DWALL_CALIBRATE -DWALL_CALIBRATE_MAX_PCT=50" ../.tools/pio-venv/bin/pio run -e display_dev -t upload

# Current measurements, UHP-500-5 without its plate (capped at 70%: about 41 A at full white)
PLATFORMIO_BUILD_FLAGS="-DWALL_CALIBRATE -DWALL_CALIBRATE_MAX_PCT=70" ../.tools/pio-venv/bin/pio run -e display_dev -t upload

# Serial monitor (keys are sent from here)
../.tools/pio-venv/bin/pio device monitor
```

In calibration mode the power limiter is off. Keys: `w` white, `h` mid grey, `r` `g` `b`
single colours, `k` off; `1` to `9` set 10 to 90% brightness, `0` sets 100%. It starts black
at 10%.

### Test 1: supplies alone (no panels connected)

1. Plug in, switch on. The supply's LED lights.
2. Measure +V to −V at the supply terminals: about 5.0 V.
3. Turn V.ADJ to **5.10 V**. (You'll fine-tune under load in test 5.)
4. Switch off and wait for the LED to go out before connecting anything.

### Test 2: one panel

Connect only panel 1 (power from the orange halves of the blocks; the board plugged onto its IN header). Flash the test pattern
build. Panel 1 shows "1", a border and an up arrow. If it's blank or noisy, rebuild with
`-DWALL_DRIVER_FM6126A` added. If the board reboots in a loop, see `README.md` (flash mode).

### Test 3: the whole chain

Connect all 12 panels. Each panel shows its chain number, in the layout of section 1, with
every arrow pointing up. A panel with the wrong number is in the wrong place in the chain;
an arrow pointing down means that panel is mounted the wrong way round. Note the refresh
rate printed in the serial log at boot.

### Test 4: current measurements

Flash the calibration build (capped at 50% on the LRS-100-5s). Clamp the DC clamp meter
around **that supply's +V feed** (the fused red wire from the supply to the +5 V block). Use
the +V side: the grounds are joined between the supplies, so return current can split
between them and the reading would be off. With the UHP-500-5, clamp each fused +V wire in
turn: the orange half's goes in the Supply A column, the blue half's in Supply B. Zero the
clamp meter (DC zero button) before each reading.

For each line in the table, set the pattern and brightness, wait 10 seconds, and read:

- the current for each supply
- the voltage at the **farthest panel** on each supply (meter probes on that panel's 5 V
  socket, + and −)

Watch for flicker or the wall blinking off and on: that's the supply's overload protection
("hiccup"). If it happens, press `k` at once and note which line it was.

### Test 5: heat soak (30 minutes)

- LRS-100-5s: white at 50%. UHP-500-5: white at 70%.
- After 30 minutes, check: no flicker; farthest-panel voltage still 4.8 V or more (if not,
  turn V.ADJ up a little, no higher than 5.3 V at the supply); the supply case is hot but
  you can keep a hand on it for a few seconds. With the UHP-500-5, the case must stay
  under 80 °C (an IR thermometer helps).

### Test 6: real content

Flash the normal firmware (`pio run -e wall -t upload`), set brightness to what you plan to
use, and measure each supply while the PR whiteboard, the logo slide and your brightest
photo or video are on screen.

### Results table

| Line | Pattern | Brightness | Supply A (A) | Supply B (A) | Farthest panel volts | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | off (`k`) | 10% | | | | baseline: board and idle panels |
| 2 | white | 20% | | | | |
| 3 | white | 30% | | | | |
| 4 | white | 50% | | | | |
| 5 | mid grey | 50% | | | | |
| 6 | red | 50% | | | | |
| 7 | white | 70% | | | | **UHP-500-5 only** |
| 8 | PR whiteboard | planned | | | | test 6 |
| 9 | brightest photo | planned | | | | test 6 |
| 10 | after 30 min soak | | | | | test 5 |

### Reading the results

- **Per-panel full-white current** ≈ line 4 (white at 50%) × 2 ÷ 6 for each LRS-100-5, or line
  7 ÷ 0.7 ÷ 6 for each half on the UHP-500-5. Lines 2 to 4 show whether current rises in a straight line with
  brightness. If line 4 isn't about 2.5 × line 2, the doubling is an estimate, so say so.
- **Keep the LRS-100-5s** if your real content (lines 8 and 9) at your planned brightness
  stays under about 15 A per supply. The limiter takes care of rare bright frames.
- **Upgrade** if lines 8 or 9 come close to 15 A, or if you want all-white at full brightness:
  white at 100% for 6 panels is roughly 2 × line 4.
- **Voltage** at the farthest panel under 4.8 V means a wire run is too thin or too long, or
  V.ADJ needs a small increase.

Send me the filled-in table. I'll set the per-panel figure (`PANEL_FULL_WHITE_A`) in the
firmware. The supply rating and budget are yours to set in Settings > Power supplies (one
or two supplies, amps each, budget %), so the limiter dims only when it has to.
