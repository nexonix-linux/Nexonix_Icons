# Nexonix Icons

The icon theme of Nexonix Linux: applications, folders, file types and drives in one style.

## Overview

Nexonix Icons is a freedesktop icon theme named `Nexonix`. It draws the icons a user sees most: the folder family, the file types, the drives and the GNOME applications that ship with Nexonix Linux. Everything it does not draw is inherited from Adwaita, so a missing icon is never a blank square.

The style comes from Nexonix Photos: a pair of greens (mint on top, deep green below), a front plate cut at 14 degrees and lifted over the back one, and one soft shadow. Applications sit on a graphite tile, folders and drives are the cut plates themselves, and file types are light sheets with a mint band across the bottom. Third-party applications keep their own icons on purpose.

## Features

- 23 GNOME application icons (Files, Terminal, Settings, Software, Text Editor, Calculator, Calendar, Clocks, Weather, Contacts, Maps, Characters, Disks, System Monitor, Tweaks, Extensions, Videos, Document Viewer, Camera, Help, Logs, Font Viewer, Disk Usage Analyzer)
- 14 places: the folder, the home, desktop, documents, downloads, music, pictures, videos, templates, public share and remote folders, and the empty and full trash
- 18 file types: text, script, source, HTML, document, spreadsheet, presentation, PDF, image, audio, video, archive, executable, disk image, font and unknown
- 3 drives: hard disk, removable media and optical disc
- Scalable SVG only; symbolic icons come from Adwaita
- Debian package `nexonix-icons`

## Technologies Used

- [Python](https://www.python.org/) 3 standard library to draw the SVG files
- [freedesktop icon theme specification](https://specifications.freedesktop.org/icon-theme-spec/latest/)
- [Adwaita icon theme](https://gitlab.gnome.org/GNOME/adwaita-icon-theme) as the fallback
- Debian packaging for distribution

## Project Structure

```
scripts/build.py   draws every icon and writes Nexonix/ and preview.html
Nexonix/           the generated theme: index.theme and scalable/{apps,places,mimetypes,devices}
preview.html       all icons on a dark and a light background, at 96, 32 and 16 px
debian/            Debian packaging
docs/              TODO and PROGRESS
```

## Getting Started

1. Draw the icons (Python 3 only, no dependencies):

   `python3 scripts/build.py`

   The theme in `Nexonix/` and `preview.html` are committed; the command rewrites them. `python3 scripts/build.py --check` fails when they are out of date.

2. Open `preview.html` in a browser to look at the result.

3. Build the `.deb` package on Debian 13:

   `dpkg-buildpackage -b -us -uc`

## Usage

Install the package and choose the theme:

`gsettings set org.gnome.desktop.interface icon-theme Nexonix`

To add an icon, draw it in `scripts/build.py`, add it to the matching table (`APPS`, `PLACES`, `MIMES`) and run the script. Raise the version in `debian/changelog` to release it.

## License & Community Guidelines

- [License](LICENSE) — project license.
- [Code of Conduct](CODE_OF_CONDUCT.md) — expected behavior for contributors.
- [Contributing Guide](CONTRIBUTING.md) — how to help the project.
- [Security Policy](SECURITY.md) — reporting security issues.
