# reVCS Manager

<img src="site/assets/revcs-logo.png" alt="reVCS - Vice City Stories" width="420">

**reVCS 0.65 Alpha Update 4** is available through **reVCS Manager 1.36.1** (Windows build 1.36.1.7). [Visit the project website](https://dasistein20.github.io/reVCS_Installer/) for installation help and screenshots.

Update 4 adds Russian and Vietnamese to the game and Manager, including hints for all 99 balloons. You can set the two languages independently. The [Russian](https://dasistein20.github.io/reVCS_Installer/ru/) and [Vietnamese](https://dasistein20.github.io/reVCS_Installer/vi/) guides cover installation and updates.

This update also fixes white rectangles in the DX11 Modern menu, improves the mission HUD and adds a concert audience to In the Air Tonight. Both players in a LAN game need Update 4 (protocol 54).

## Updating an existing installation

1. Open **reVCS Manager.exe** in the game folder. Accept the Manager update or select **Check Manager Updates**.
2. After Manager restarts, select **Check Game Updates**. Review the file list and select **Apply changes**. Large texture packs such as BlackHand HD can stay installed.
3. Choose **Play reVCS** and wait for the main menu on Windows to confirm the first launch. If Manager itself fails to open after replacement, use **reVCS Manager Recovery.exe** if present.

The [game update](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v0.65-alpha-update-4) is cumulative and includes the path from 0.55 Alpha Update 8.8. The game BIN is 532.91 MB. A clean download with no cached components takes about 804 MB including the [Manager and tools](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v1.36.1.7). Manager handles these downloads and verifies the files. A complete 0.65 Alpha installation can update without an ISO. If original data needs repair, Manager will ask for your PS2 source.

### Updating offline

Download both ZIPs for an existing installation. In Manager, open the [Manager update ZIP](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.36.1.7/reVCS-Manager-1.36.1.7.zip) as a local update. Let Manager restart, then open the [game update ZIP](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v0.65-alpha-update-4/reVCS-0.65-Alpha-Update-4.zip) the same way. Choose **Play reVCS** and wait for the main menu.

## Installing from your PS2 copy

| Download | Size | What it includes |
| --- | ---: | --- |
| [Lightweight](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.36.1/reVCS-0.65-Alpha-Manager-1.36.1-Lightweight.zip) | 12.87 MB | Manager downloads the components you need from GitHub. |
| [Full Offline](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.36.1/reVCS-0.65-Alpha-Manager-1.36.1-Full-Offline.zip) | 704.98 MB | Manager and all 13 components for the original 0.65 Alpha. Then install Update 4 online or with the two update ZIPs. |

Extract the whole ZIP, open **reVCS Manager.exe** and select your own Vice City Stories PS2 ISO or extracted disc folder. Choose an empty destination. Source files are read locally.

The current tools include the PS2 marker converter. If you have an older kit that stopped at marker conversion, keep your saves and use the latest Manager with online downloads enabled. [Installer kit checksums](releases/SHA256SUMS-1.36.1.txt)

## Platforms and resources

The installer requires Windows 10 or 11, 64-bit. The game includes Windows x86 and x64 builds for Direct3D 9 and 11.

Saves Manager now imports supported PS2 raw, PSU, CBS, MAX, NPO, PSV and ZIP saves and exports raw saves for compatible PCSX2 folder memory cards. Installation repair supports reviewed file recovery. Failed operations provide local diagnostic ZIPs through Show logs.

Texture Packs accepts original ZIP/7z/RAR archives. Local crash reports are enabled by default. Debug logging is independent. Reports are not uploaded automatically.

Thanks to the VCSRUSFAN 2.5.5 team for the Russian translation and Thắng Mr for the Vietnamese translation.

[Game changelog](releases/CHANGELOG-0.65-Update-4.md) · [Manager changelog](releases/CHANGELOG-1.36.1.7.md) · [Tools changelog](releases/CHANGELOG-Tools-1.36.1.8.md) · [Manager checksums](releases/SHA256SUMS-1.36.1.7.txt) · [Game checksums](releases/SHA256SUMS-0.65-Update-4.txt) · [Report an issue](https://github.com/DasIstEin20/reVCS_Installer/issues) · [Previous releases](https://github.com/DasIstEin20/reVCS_Installer/releases)

No PS2 disc image, complete original game resources or third-party replacement pack is included. reVCS is an alpha fan project, free and unaffiliated with Rockstar Games or Take-Two Interactive. See [NOTICE.md](NOTICE.md).
