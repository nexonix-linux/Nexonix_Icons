# TODO

## chore: first release

- [ ] chore: publish the repository and the first release
  - Do: create `nexonix-linux/Nexonix_Icons`, push `dev` and `main`, check that the pipeline releases `nexonix-icons` 0.1.0.
  - Done when: the release has the `.deb`.

- [ ] chore: add the package to the system
  - Do: add `nexonix-linux/Nexonix_Icons` to `Nexonix_Docs/apps.txt` and the site; in `Nexonix_Core` add `nexonix-icons` to the `Depends` of `nexonix-desktop` and `icon-theme='Nexonix'` to the gschema override of `nexonix-desktop-settings`; raise both versions. Edit the site in `dev` before releasing (see `../RELEASING.md`).
  - Done when: a fresh ISO shows the Nexonix icons in Files, the app grid and the dock without any manual step.
  - Check: boot the ISO in the VM and look at Files, Settings and the app grid.

## fix: what the first look in a real session shows

- [ ] fix: look at every icon in a running GNOME session and correct what does not hold
  - Do: check the app grid, Files (list and grid, sidebar), the dock and the Open With dialog in dark and light. Known questions: whether GNOME 48 Files uses these folder and file icons or its own symbolic ones at small sizes, and whether an app tile reads well on the overview background.

## feat: more icons

- [ ] feat: `nexonix-icons` for apps that do not exist yet
  - Do: when Nexonix Music, Video or Text exist, add their tiles (reuse the glyph of the matching GNOME app as the starting point).
