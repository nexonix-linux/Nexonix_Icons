# Progress notes

Facts for later sessions that the code does not show.

- The theme is drawn by `scripts/build.py` and checked only in renders: `rsvg-convert` in Debian (WSL) at 256 px, on a dark and a light background, at 32 and 16 px. It was not looked at in a GNOME session.
- The graphite tile `#0E0F10` is the same colour as the dark theme background, as in Nexonix Photos, so on a dark surface a tile shows only its glyph. Check this in the app grid.
- Adwaita 48 in Debian 13 has no `application-pdf` or `application-x-cd-image` file type icon; they are added here, together with `text-x-source`, `application-octet-stream` (a copy of `application-x-generic`) and `inode-directory` (a copy of `folder`).
- Application icon names were read from the `.desktop` files of the built ISO; the Help icon is `org.gnome.Yelp`, not `yelp`.
- Nexonix Welcome, Photos and Clipboard are not redrawn here: their own packages install their icons.
- The release pipeline has not run on GitHub. `scripts/ci.sh check` compares `Nexonix/` with a fresh drawing.
