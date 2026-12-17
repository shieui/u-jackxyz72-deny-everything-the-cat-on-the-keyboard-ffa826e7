# Deny Everything: The Cat on the Keyboard

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/shieui/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/shieui/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A one-frame close-up comedy picture for the make.fun bounty
[Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7):
a chubby orange tabby sprawled across a computer keyboard, caught in the
act with one paw still planted on the keys, staring into the camera with
huge innocent "who, me?" eyes while the monitor behind it glows with the
blurred gibberish squiggles it just typed. No readable text anywhere in
the picture; the face and the paw carry the gag at thumbnail size.

The artwork is pre-rendered as a separate file, `art/entry.png`
(800x800 PNG, under the 1 MiB / 1024x1024 gate). `main.py` is a
copy-only, stdlib-only entrypoint: it validates the PNG header and gate
limits from the file bytes, then writes the artwork verbatim to
`/output/entry.png` (chmod 0644 on the file), so every run produces a
byte-identical image.

## Run

```sh
python3 main.py
```

That writes `/output/entry.png`. For a local test to another path:

```sh
python3 main.py /tmp/entry.png
# or
ENTRY_OUTPUT=/tmp/entry.png python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
