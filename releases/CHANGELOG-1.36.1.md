# reVCS Manager 1.36.1

## Changes since 1.35.21

- Check Game Updates can take an existing installation from Update 8.8 onwards to 0.65 Alpha in one cumulative update. Start from the new standalone Manager to update or repair the Manager inside an older installation.
- Review affected files before applying the update. Manager checks what can be reused and asks for your own PS2 disc when original resources are missing. A different region triggers a notice.
- Recover missing version information from verified game executables and rebuild damaged installation metadata.
- Keep a rollback copy until the first successful startup. If the game exits before the main menu, Manager can restore the previous files. The Manager has a separate recovery launcher for interrupted self-updates.
- Retry transient network failures and resume supported downloads.
- Recover animation data from the original disc and reuse verified split world archives after removal of an HD pack.
- Corrected a window closing error when a scan finishes during cancellation.
- Added an animated palm on the right of Manager buttons and preserved the overlapping layout.

## Known issue with full installation

Malwarebytes has reported Malware.Heuristic.2062 for the signed PS2 conversion
tools reVcsPs2SectorWriter.exe and reVcsStoriesConv.exe. A source and build
review found no malicious behavior. The detection is unresolved. A fresh
installation or a full rebuild can stop if either tool is blocked. Keep
your security settings enabled. If a tool is blocked, stop and report
the detection name and file hash to the project. Existing players can use
the separate Cumulative Update ZIP without either converter.
