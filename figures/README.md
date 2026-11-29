# Worked guide

[Open the interactive guide](explore.html) in a local browser. The same worked example appears as an animated [GIF](guide.gif). Both are usable offline.

Regenerate both assets with Python 3 and Pillow:

    python3 make_guide.py --font '/path/to/Arial.ttf' --bold '/path/to/Arial Bold.ttf'

The generator reads stages.json. The exact frame pixels depend on the chosen fonts and Pillow version.

## Rotating coordinate model

The model illustrates Q3472; see the repo proof for the argument. The seat coordinates are schematic. Each horizontal layer is one assigned triple.

The HTML viewer is offline and embeds its coordinate data. The GIF is a full 48-frame azimuth rotation. Both use orthographic projection and the same numerical unit on every axis. Categorical and schematic axes are identified in the viewer. The point and edge coordinates and legend are in rotate-model.json.

To regenerate both files from this directory with Python and Pillow:

    python3 render_rotate.py --font '/path/to/Regular.ttf' --bold '/path/to/Bold.ttf'

Use a regular font with Greek and mathematical glyphs. Alternate fonts may change GIF bytes.
