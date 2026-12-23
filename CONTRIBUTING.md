# How to help

You can fix an existing emoji, redraw a traced one as clean shapes, or improve a best guess.

Everything here is [CC0](LICENSE): no strings attached. By sending your work, you agree that it is
your own and that it is shared under CC0 too.

## Fix or improve an emoji

1. Open `svg/<name>.svg` in Inkscape (free), Illustrator, Figma or Affinity.
2. Make your change and save it as a plain SVG with the same file name.
3. Send it as a pull request with a before and after picture.

Faces have named groups such as `head`, `eyes`, `eyebrows`, `mouth` and `extras`.
The hands on 28 of the faces, the crown, and the food in the oven and microwave were traced, so they
are made of many small shapes. Cleaner redraws are welcome.
Many objects have named groups too, such as `lid`, `handle` or `label`.
People have groups like `hair`, `face`, `shoulders` and `near-arm`, so you can swap skin, hair or clothes.
Flags have a `design` group, with folds and edge shading in separate groups on top.

## Draw a new one

Pick one from `NEEDS-SVG.md`, or a best guess from [`extras/`](extras/README.md#best-guesses). New names that
Unicode adds to its list are welcome too.

- **File name:** lowercase with dashes, like `paper-boat.svg`
- **Canvas:** square, with the artwork centred and a little clear space at every edge
- **Background:** transparent
- **Skin:** classic yellow unless the idea calls for something else
- **Look:** soft light from above, rich colour, a slightly darker edge, readable at 20 pixels
- **Text:** convert it to outlines, so it looks the same on every computer
- **Effects:** avoid noise and texture filters. Apps draw them differently.
- **Original work only:** never trace or copy Apple's, Google's or anyone else's emojis

## Make the PNG

Optional. A maintainer can do it for you. You need [Node.js](https://nodejs.org):

```
npm install
npx playwright install chromium
node tools/render.js paper-boat
```

For one of the extras, use `node tools/render.js extras board`. It warns you if the artwork touches the edge.

## The generator code

`generators/` holds the Python that drew the first version. The SVGs are the originals now, so
running it never overwrites them: everything goes to `generators/build/`.

```
cd generators
pip install -r requirements.txt
python faceset1.py              # also faceset2 and faceset3
python shapes.py                # also shapes2 to shapes20 (19 and 20 are the extras)
python flags_svg.py build/flags
python flags_svg.py build/extra-flags extras
python state_flags.py <flat-flags> build/state-flags     # flat flags: see extras/FLAG-CREDITS.md
python goods2.py -p build/png acorn      # shaded objects; -p is a quick preview
python trace.py ../png build/traced acorn    # trace a PNG into shapes
```

`kit.py` has the short helpers used by the newer sets (shapes3 to shapes18). `hkit.py` builds hands from
simple fingers, and `pkit.py` builds people: portraits, and small figures posed with a list of joints.
To make a new pose, change the joint numbers in `shapes14.py`.

The code was run on Linux and expects the DejaVu and Liberation fonts in `/usr/share/fonts/truetype/`.
