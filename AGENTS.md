# Nexonix Icons

Icon theme `Nexonix` for Nexonix Linux, drawn by a script and shipped as the Debian package `nexonix-icons`. Plan: docs/TODO.md, discoveries: docs/PROGRESS.md. Project-wide context: ../PRODUCT.md, ../ROADMAP.md and ../RELEASING.md (versions, releases, the website).

## Commands
- Draw the theme and the preview: `python3 scripts/build.py` (standard library only). `--check` fails when `Nexonix/` is stale.
- Render a look at the result: open `preview.html`; to rasterise one icon use `rsvg-convert -w 256 Nexonix/scalable/apps/org.gnome.Nautilus.svg -o out.png` in Debian (WSL).
- Package: `dpkg-buildpackage -b -us -uc` in Debian 13.

## Layout
- `scripts/build.py`: the only source of the icons. `Nexonix/` and `preview.html` are generated and committed; never edit them by hand.
- `debian/`: packaging. Version in `debian/changelog`.

## Style
- Canvas 1024. Green pair: mint `#B4F5D2` to `#5ED99E`, deep `#2FA474` to `#0E5742`. One light from the top. A front plate cut at 14 degrees is the signature.
- Applications: graphite tile `#0E0F10` (pre-rounded, rx 228, GNOME applies no mask), one glyph in mint, deep and light. Folders, drives and the trash: deep back plate and mint front plate. File types: light sheet, folded corner, mint band, glyph in `#17785A`.
- Every icon must read at 32 px and in a dark and a light theme. Strokes are at least 1/32 of the canvas.
- Third-party applications are not redrawn.

## Conventions
- `main` is merged only by the user, or when the user asks. Work happens on `type/description` branches cut from `dev` and merged back into `dev`.
- The only developer machine is Windows. Anything not seen in a real Nexonix session is recorded as unverified in docs/PROGRESS.md.
- Raise the version in `debian/changelog` in the change that should be released; `../RELEASING.md` has the rules.
- Code, docs and comments in English. Default: no comments.
