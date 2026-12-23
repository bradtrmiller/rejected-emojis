# Rejected Emojis

Open emoji artwork for ideas the Unicode Consortium turned down, drawn from its public
[list of proposals](https://www.unicode.org/emoji/emoji-proposals-status.html).

![Preview](preview.png)

**1,491 emojis, every one with an editable file.** Together they cover all 1,582 declined names,
because the list repeats many ideas. The main set has 1,387. Another 104 are in [`extras/`](extras/):
brands, sensitive topics, US state flags, and names so vague that the drawing is a best guess.

**No strings attached.** Use them for anything, change them, sell them, no credit needed.
See [License](#license).

| Folder or file | What it holds |
|---|---|
| `svg/` | 1,283 editable vector files, drawn as clean shapes. These are the originals: edit these. |
| `svg-traced/` | 104 editable files that a computer traced from the PNGs. They work, but have many small shapes. |
| `png/` | The 1,387 main emojis at 1024x1024 with a transparent background |
| `extras/` | 104 more, kept separate, with their own `svg/`, `png/` and notes |
| `checklist.csv` | Every declined name, and the file that goes with it |
| `NEEDS-SVG.md` | The 104 traced emojis that would love a proper redraw |
| `tools/` | A script that turns SVGs into PNGs |
| `generators/` | The code that drew the first version |

Want to improve one? See [CONTRIBUTING.md](CONTRIBUTING.md). You don't need to code.

## License

Everything here is [CC0 1.0](LICENSE), which means it is given to the public domain as far as the
law allows. You can copy, change, share and sell the emojis and the code without asking and without
giving credit. There is no warranty.

A few emojis show real flags, symbols or objects. CC0 covers the drawings, not any separate rights
other people may hold in what they show. The Red Cross and Red Crescent in `extras/` have legal limits on
their use, so read the [notes](extras/README.md#before-you-use-these) first.

Flags, traditional dress and religious symbols are simplified, and some names on the list were open to
interpretation. If something from your culture looks wrong, please open an issue or fix it.

## Credits and notes

The first version was drawn with code written by Claude, an AI model made by Anthropic.
This project is not connected to Apple or the Unicode Consortium. The style is inspired by
phone emojis, and no Apple artwork is included.
