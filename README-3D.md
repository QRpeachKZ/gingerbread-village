# Gingerbread Village

Double-click **`village-3d.html`** to open the village in a modern browser with WebGL 2 enabled. The page works entirely offline: no server, installation, downloads, or companion files are needed.

One live lap takes **44 seconds**. The drone starts above Sugar Lane, glides up to the center bakehouse, then banks out to the east. It sweeps behind the village, descends beside the west cottage and curves home across the front of the clearing. It passes through the opening view in motion, not at a stop. If your device requests reduced motion, the page opens on a still view instead.

| Phase | Chapter | What to look for |
| --- | --- | --- |
| `0.00` | 01 The Approach | Three front gables, Sugar Lane and the moon in the upper-right sky |
| `0.18` | 01 The Approach | Slow glide across the grand house’s peppermint seal, lit windows and wreathed door |
| `0.35` | 02 Grand Flyaround | The pull-back opens onto the east dormer as the drone climbs above the sugar garden |
| `0.55` | 02 Grand Flyaround | Striped bake-shop hatch, buns, rear stepping stones and fairy-light fence |
| `0.81` | 03 West Cottage | A descending pass from the left, with the west dormer and glowing window beyond the foreground trees |
| `0.91` | 04 Homeward Arc | The candy cane and Sugar Lane sign slide past as the three gables come back into view |
| `1.00` | 01 The Approach | Exactly the opening pose, already moving into the next lap |

### Exploring the village

- **Play / Pause** starts or stops the tour.
- **Drag** to orbit, or **scroll** to zoom. Either leaves the flight path and levels the horizon.
- **Return to Flythrough** or **Play** eases the viewpoint, lens and roll back onto the moving tour.
- **Hide HUD** clears the title and controls. Use **Show HUD** in the lower-right corner to restore them.

### How it’s made

Both sides of each roof have thick icing and scalloped piping. The cottages have mullioned windows, snowy sills and lit back gables. Behind the grand bakehouse, a striped awning shelters a tray of buns and a jam jar. Warm window light spills onto the snow, and strings of sugar lamps mark the garden gate. Three rings of modeled pines follow rolling ridges around the entire clearing.

The scene uses vanilla JavaScript, WebGL 2 and custom GLSL shaders. Sixteen blocking marks define separate periodic curves for the drone, its gimbal target and the lens. A smooth time warp changes how quickly the camera travels between marks; there is **no constant-speed arc-length lookup**. It brakes for each cottage and carries more speed around the east and rear arc. The camera banks into the component of turning acceleration across the lens, with a soft roll limit and a level opening shot.

The curves match in position, velocity and acceleration across the join. The lens breath, falling snow, chimney smoke, twinkling stars, fairy lights and chapter fades all use the same wrapped phase. The moon stays in a fixed sky direction as the camera turns.

For a repeatable still, open `village-3d.html?t=0.55`. Add `&hud=0` for a clean capture; hover or keyboard-focus the lower-right Show HUD button to bring the controls back. Once `window.__sceneReady` is true, `window.__setFlythroughTime(t)` pauses and draws that phase immediately. Phases `0` and `1` render identically, including the HUD.

`window.__webglInfo` reports the graphics version, playback mode, phase and error count. Its `camera` object contains:

- `eye`, `at`: rendered eye and look-at coordinates, in world units. Up is +Y, east is +X, and the front of the village faces +Z.
- `fov`, `bankDeg`: rendered vertical field of view and signed roll, in degrees. Positive roll lowers the right side of the camera.
- `speed`: instantaneous flight-path speed in world units per second on the 44-second clock. Pausing a shot retains its flight-speed reading; manual orbit reads zero.

`window.__sampleFlythrough(t)` returns the scripted pose without moving the camera (its FOV is before narrow-screen compensation).

### Flight checks

In headless Chrome with SwiftShader WebGL 2, 16,384 evenly spaced phases gave a speed range of **1.180–4.365 units/s** (3.70×) and a peak absolute bank of **4.238°**. The 1280 × 720 HUD captures at phases 0 and 1 had the same PNG SHA-256: `831a501a58262d5ade3af9f006d724815f0eeb954e19d60003a3fdbd4e2dcbe1`.

Clearance was checked from 4,096 eye positions to the triangles in the actual GPU buffers, including porches, eaves, signboards, wires and ornaments. The closest solid was a gumdrop tree at **1.980 units**; terrain clearance was **3.510 units**. The rail’s derivative bounds travel from any intervening phase to its nearest sample to less than 0.054 units. That leaves **more than 1.92 units of clearance throughout the flight**, not just at the sample points.

To print the eye, target, field of view, bank and speed at all six views and the seam, without interrupting playback:

```js
console.table([0, .18, .35, .55, .81, .91, 1].map(t => {
  const { eye, at, fov, bankDeg, speed } = window.__sampleFlythrough(t);
  return { t, eye: eye.join(', '), at: at.join(', '), fov, bankDeg, speed };
}));
```

### Included previews

- [Hero image](village-3d-hero.png): the opening composition at 1280 × 720.
- [Animated flythrough](village-3d-flythrough.gif): one HUD-free 360° lap in **6.0 seconds** at **20 fps**, 512 × 288 (9.48 MiB). The 120 unique frames are sampled at `k/120` for `k = 0 … 119` and repeat forever, without a duplicated endpoint.
