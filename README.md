# reVCS Manager

<img src="site/assets/revcs-logo.png" alt="reVCS - Vice City Stories" width="420">

**reVCS 0.65 Alpha** comes with **Manager 1.36.1** for Windows. [Visit the project website](https://dasistein20.github.io/reVCS_Installer/) for installation help, screenshots and credits.

| Download | Size | What it includes |
| --- | ---: | --- |
| [Lightweight](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.36.1/reVCS-0.65-Alpha-Manager-1.36.1-Lightweight.zip) | 12.87 MB | Manager downloads the components you need from GitHub. |
| [Full Offline](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.36.1/reVCS-0.65-Alpha-Manager-1.36.1-Full-Offline.zip) | 704.98 MB | Manager, all 13 components and the cumulative update for offline use. |
| [Cumulative Update](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.65-alpha/reVCS-0.65-Alpha-Manager-1.36.1-Cumulative-Update.zip) | 703.55 MB | Manager and an offline upgrade for existing installations from Update 8.8 onwards. This kit omits the full conversion tools. |

**PS2 marker conversion fix**

If installation stopped with `The PS2 marker conversion tool is missing`, close Manager. Download [tools 1.36.1.5](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.36.1/reVCS-tools-1.36.1.5.bin) and place the BIN beside `reVCS Manager.exe`. Reopen Manager and retry with your PS2 source and an empty destination. Lightweight now downloads the fixed component. The current Full Offline ZIP includes it. You can keep your saves and cached downloads.

## Updating an existing installation

Extract the entire ZIP into a new folder. Open **reVCS Manager.exe** there and select the installed game. Choose **Check Game Updates**. If prompted, update the Manager inside the game folder, then check for game updates again. Review the file list and any conflicts before continuing. Manager asks for your original PS2 source if required resources are missing or damaged.

Choose **Play** in Windows and wait for the main menu before removing any recovery files. If Manager itself fails to open after replacement, use **reVCS Manager Recovery.exe** if present.

## Installing from your PS2 copy

Use Lightweight or Full Offline. Extract the whole ZIP, open **reVCS Manager.exe** and select your own Vice City Stories PS2 ISO or extracted disc folder. Choose an empty destination. Source files are read locally.

**Known issue with full conversion**  
Malwarebytes has reported `Malware.Heuristic.2062` for `reVcsPs2SectorWriter.exe` and `reVcsStoriesConv.exe`. Our review found no signs of malicious behavior. The detection is unresolved and can interrupt installation or a complete rebuild. A clean installation from a US PS2 ISO completed with tools 1.36.1.5. If either tool is blocked, stop and keep protection enabled. Report the detection name and file hash to the project. Existing players can use the separate Cumulative Update ZIP above.

## Platforms and resources

The installer requires Windows 10 or 11, 64-bit. The game includes Windows x86 and x64 builds for Direct3D 9 and 11. To play on Linux x64, convert the game with Manager on Windows and use `START_LINUX.sh` from the resulting game folder.

Saves Manager now imports supported PS2 raw, PSU, CBS, MAX, NPO, PSV and ZIP saves and exports raw saves for compatible PCSX2 folder memory cards. Installation repair supports reviewed file recovery. Failed operations provide local diagnostic ZIPs through Show logs.

Texture Packs accepts original ZIP/7z/RAR archives. Local crash reports are enabled by default. Debug logging is independent. Reports are not uploaded automatically.

The Linux x86-64 build includes SDL2, mpg123 and OpenAL with their license notices. See `README_LINUX.txt` in the installed game folder.

[Game changelog](releases/CHANGELOG-0.65.md) · [Manager changelog](releases/CHANGELOG-1.36.1.md) · [Manager checksums](releases/SHA256SUMS-1.36.1.txt) · [Game checksums](releases/SHA256SUMS-0.65.txt) · [Report an issue](https://github.com/DasIstEin20/reVCS_Installer/issues) · [Previous releases](https://github.com/DasIstEin20/reVCS_Installer/releases)

No PS2 disc image, complete original game resources or third-party replacement pack is included. reVCS is an alpha fan project, free and unaffiliated with Rockstar Games or Take-Two Interactive. See [NOTICE.md](NOTICE.md).
