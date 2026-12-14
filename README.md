# reVCS Manager

<img src="site/assets/revcs-logo.png" alt="reVCS - Vice City Stories" width="420">

Install **reVCS 0.55 Alpha Update 9.45** using your own Vice City Stories PS2 ISO or extracted disc folder.

[Lightweight installer](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.20/reVCS-9.45-Lightweight.zip) · [Full offline installer](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.20/reVCS-9.45-Full-Offline.zip) · [Website](https://dasistein20.github.io/reVCS_Installer/)

For a **new installation**, extract an entire kit into a writable folder and keep the Tools folder beside `reVCS Manager.exe`. Select your PS2 source and an empty destination in the wizard. Both kits install 9.45. Lightweight downloads missing components. Full Offline includes the converter and game update.

For an **existing installation**, use Check Manager Updates and Check Game Updates, or select the appropriate ZIP in Local Update. Keep your original source available for older conversion steps.

| Installed version | Download | Notes |
| --- | --- | --- |
| Game 9.4 | [Update to 9.45](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.55-update9.45/reVCS-Update-9.45.zip) | [Game changelog](releases/CHANGELOG-9.45.md) |
| Supported game versions from 8 through 9.3 | [Cumulative update to 9.45](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.55-update9.45/reVCS-Update-9.45-Cumulative.zip) | [Cumulative checksum](releases/SHA256SUMS-9.45-Cumulative.txt) |
| Manager only | [Manager 1.35.20](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.20/reVCS-Manager-1.35.20-Update.zip) | [Manager changelog](releases/CHANGELOG-1.35.20.md) |

Previous releases include [9.4](releases/CHANGELOG-9.4.md), [9.3](releases/CHANGELOG-9.3.md) and [Manager 1.35.18](releases/CHANGELOG-1.35.18.md).

The installer requires Windows 10 or 11, 64-bit. The game includes Windows x86 and x64 builds for Direct3D 9 and 11. To play on Linux x64, convert the game with Manager on Windows and use `START_LINUX.sh` from the resulting game folder.

Saves Manager now imports supported PS2 raw, PSU, CBS, MAX, NPO, PSV and ZIP saves and exports raw saves for compatible PCSX2 folder memory cards. Installation repair supports reviewed file recovery; failed operations provide local diagnostic ZIPs through Show logs.

Texture Packs accepts original ZIP/7z/RAR archives. Local crash reports are enabled by default; debug logging is independent. Reports are not uploaded automatically.

[Installation guide](releases/INSTALLATION-9.45.txt) · [Manager checksums](releases/SHA256SUMS-1.35.20.txt) · [Game update checksums](releases/SHA256SUMS-9.45.txt) · [Report an issue](https://github.com/DasIstEin20/reVCS_Installer/issues)

No PS2 disc image, complete original game resources or third-party replacement pack is included. reVCS is an alpha fan project, free and unaffiliated with Rockstar Games or Take-Two Interactive. See [NOTICE.md](NOTICE.md).
