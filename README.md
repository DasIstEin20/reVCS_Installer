# reVCS Manager

<img src="site/assets/revcs-logo.png" alt="reVCS - Vice City Stories" width="420">

Install **reVCS Alpha 0.55 Update 9.3** using your own Vice City Stories PS2 ISO or extracted disc folder.

[Full offline installer](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.18/reVCS-9.3-Manager-1.35.18-Offline-Full.zip) · [Manager update](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.18/reVCS-Manager-1.35.18-Update.zip) · [Game update](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.55-update9.3/reVCS-Update-9.3.zip) · [Website](https://dasistein20.github.io/reVCS_Installer/)

**Manager 1.35.18** — [Release notes](releases/CHANGELOG-1.35.18.md)

**Update 9.4** — [Download](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.55-update9.4/reVCS-Update-9.4.zip) · [Release notes](releases/CHANGELOG-9.4.md) · [Checksums](releases/SHA256SUMS-9.4.txt)

In Manager 1.35.18, select **Check Game Updates**. Installations already on 9.3 receive the small 9.4 ZIP. Older supported versions receive the [cumulative ZIP](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.55-update9.4/reVCS-Update-9.4-Cumulative.zip), which applies 9.3 before 9.4. Both options are also available through **Choose local ZIP update**. The full offline installer still installs 9.3.

**Update 9.3** — [Release notes](releases/CHANGELOG-9.3.md)

For a **fresh installation**, extract the full offline ZIP to a writable folder. Keep the included BINs and game update ZIP beside `reVCS Manager.exe`. Open the Install Wizard, select your PS2 source and choose an empty game folder. The kit installs 9.3 without separate patch downloads.

For an **existing installation**, use Check Manager Updates or apply the Manager ZIP in Local Update first. Then use Check Game Updates or open the cumulative game ZIP in Manager 1.35.18. Have your PS2 source available if newly installed assets need conversion.

The installer requires Windows 10 or 11, 64-bit. The game includes Windows x86 and x64 builds for Direct3D 9 and 11. To play on Linux x64, convert the game with Manager on Windows and use `START_LINUX.sh` from the resulting game folder.

Saves Manager now imports supported PS2 raw, PSU, CBS, MAX, NPO, PSV and ZIP saves and exports raw saves for compatible PCSX2 folder memory cards. Installation repair supports reviewed file recovery; failed operations provide local diagnostic ZIPs through Show logs.

Texture Packs accepts original ZIP/7z/RAR archives. Local crash reports are enabled by default; debug logging is independent. Reports are not uploaded automatically.

[Installation guide](releases/INSTALLATION-9.3.txt) · [Manager checksums](releases/SHA256SUMS-1.35.18.txt) · [Game update checksums](releases/SHA256SUMS-9.3.txt) · [Report an issue](https://github.com/DasIstEin20/reVCS_Installer/issues)

No PS2 disc image, complete original game resources or third-party replacement pack is included. reVCS is an alpha fan project, free and unaffiliated with Rockstar Games or Take-Two Interactive. See [NOTICE.md](NOTICE.md).
