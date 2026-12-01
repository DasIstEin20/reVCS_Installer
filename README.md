# reVCS Manager

<img src="site/assets/revcs-logo.png" alt="reVCS - Vice City Stories" width="420">

Install **reVCS Alpha 0.55** using your own Vice City Stories PS2 ISO or extracted disc folder.

[Download the bootstrap ZIP](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.16/reVCS-Manager-1.35.16-bootstrap.zip) · [Manager offline update](https://github.com/DasIstEin20/reVCS_Installer/releases/download/v1.35.17/reVCS-Manager-1.35.17-Update.zip) · [All Manager downloads](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v1.35.17) · [Website](https://dasistein20.github.io/reVCS_Installer/)

**Manager 1.35.17** — [Release notes](releases/CHANGELOG-1.35.17.md)

**Update 9.2.1** — [Release notes](releases/CHANGELOG-9.2.1.md) · [Game update](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v0.55-update9.2.1)

Requires **Windows 10 or 11, 64-bit**, and your own PS2 game files.

1. Download and extract the bootstrap ZIP into a writable folder.
2. Run `reVCS Manager.exe`, keep its included `tools` folder beside it, and use **Check Manager Updates** to update the bootstrap from 1.35.16 to 1.35.17.
3. Choose your PS2 ISO or extracted disc folder and a new or empty destination.
4. Fresh conversion uses the existing Update 8.10 converter. Use Check Game Updates to apply Update 8.11, then Update 9, Update 9.1, Update 9.2, and Update 9.2.1.
5. Launch native x64 Direct3D 11, or choose an available compatibility renderer.

For an **existing installation**, update Manager to 1.35.17 first. For an offline update, open the Manager ZIP in **Local Update**, then open the game ZIP. The feed retains the full path through Update 8.11, Update 9, Update 9.1, Update 9.2, and Update 9.2.1. Older 8/8.0-8.10 installations can reach 8.11 through its existing cumulative update.

The current release does not contain a new complete offline converter kit. The [previous 1.35.14 Full kit](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v1.35.14) remains available as an older conversion base; update Manager and apply the game update chain afterwards. Use the bootstrap for a fresh installation and the update ZIPs for an existing installation.

Update 9 resets game settings to defaults in the new revcs.set format. Existing saves and progress are unaffected. Selected texture packs and primary language are preserved.

Saves Manager now imports supported PS2 raw, PSU, CBS, MAX, NPO, PSV and ZIP saves and exports raw saves for compatible PCSX2 folder memory cards. Installation repair supports reviewed file recovery; failed operations provide local diagnostic ZIPs through Show logs.

Texture Packs accepts original ZIP/7z/RAR archives. Local crash reports are enabled by default; debug logging is independent. Reports are not uploaded automatically.

[Installation guide](releases/INSTALLATION-1.35.16.txt) · [Manager checksums](releases/SHA256SUMS-1.35.17.txt) · [Game update checksums](releases/SHA256SUMS-9.2.1.txt) · [Report an issue](https://github.com/DasIstEin20/reVCS_Installer/issues)

No PS2 disc image, complete original game resources or third-party replacement pack is included. reVCS is an alpha fan project, free and unaffiliated with Rockstar Games or Take-Two Interactive. See [NOTICE.md](NOTICE.md).
