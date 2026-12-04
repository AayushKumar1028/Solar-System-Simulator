# Orrery

A minimalist 2D solar system simulator in Python. Six real planetary systems,
smooth pan / zoom / rotation, selectable stars, planets and moons with data
cards, and procedurally generated art — no image, texture or font assets are
loaded from disk. Every planet surface, moon, star glow, ring band, asteroid
and background star is generated from seeded arrays at startup.

## Run

```bash
python -m pip install -r requirements.txt
python main.py
```

Requires Python 3.10+ and `pygame-ce` (imported as `pygame`).

## Systems

| System | Notes |
| --- | --- |
| Solar System | Sun, 8 planets, Pluto, 18 moons, asteroid + Kuiper belts |
| Alpha Centauri | G2V + K1V binary with two disputed planet candidates |
| Proxima Centauri | M5.5Ve flare star, planets d, b and c |
| TRAPPIST-1 | Ultracool dwarf with seven terrestrial planets |
| Kepler-90 | Eight planets, including the machine-learning discovery Kepler-90 i |
| 55 Cancri | Orange subgiant with a lava super-Earth and three gas giants |

Switch systems with the tabs or keys `1`–`6`.

## Controls

| Input | Action |
| --- | --- |
| Drag | Pan (with smooth momentum) |
| Scroll | Zoom toward the cursor |
| Right-drag, `Q` / `E` | Rotate the view |
| Click | Select a star, planet or moon |
| Double-click, `Enter` | Focus / follow the selected body |
| `F` | Toggle follow on the selection |
| `Tab` | Cycle through the bodies of the system |
| `Space` | Pause / resume |
| Drag the top slider | Set the time scale continuously |
| `[` `]` | Slower / faster time (same range as the slider) |
| `O` / `L` | Toggle orbit lines / body labels |
| `R` / `Home` | Reset rotation / whole view |
| `H` | Hide the interface |
| `Esc` | Deselect |

Moons appear as clickable chips in the info card of their planet. Selecting a
moon focuses its planet so the moon stays in frame.

## Notes on the model

- The view is a stylised, compressed top-down orrery: on-screen orbital radii
  follow a power-law compression so the inner and outer system both stay
  legible. Real semi-major axes are shown in the info card; the drawing is not
  to scale.
- Orbits use real semi-major axes, eccentricities and periods, solved with
  Kepler's equation, so relative orbital speeds are faithful. Bodies are
  treated as massless test particles on fixed ellipses (no N-body).
- Radius, mass, temperature and period figures are rounded from published
  values. Alpha Centauri Ab/Bb and Proxima c are flagged as unconfirmed or
  candidate planets in their cards.
- The time slider at the top of the screen spans 0.125x to 32x on a
  logarithmic scale, so a given drag distance changes the speed by the same
  *ratio* anywhere on the track: the low end gives fine control over slow
  systems, the high end fast-forwards outer planets. The slider and the
  `[` / `]` keys share the same limits.
- Moons orbit at exaggerated, screen-relative distances so they remain visible
  at every zoom level. Their animation is also time-compressed: a real moon
  period of a day to a month is mapped to roughly six seconds to a minute on
  screen, so the ordering of speeds is preserved but nothing blurs.

## Layout

```
main.py                 entry point
simulator/data.py       systems, bodies and facts
simulator/astro.py      Kepler solver + orbit geometry
simulator/scene.py      compressed layout and per-frame scene graph
simulator/textures.py   procedural surfaces, glows, ring bands
simulator/render.py     sky, orbits, belts, bodies, selection
simulator/camera.py     smooth pan / zoom / rotation camera
simulator/ui.py         minimalist HUD and info cards
simulator/style.py      palette, fonts, text helpers
```
