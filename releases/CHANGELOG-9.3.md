# reVCS 0.55 Alpha Update 9.3

Changes since the public [Update 9.2.1](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v0.55-update9.2.1).

- Added **Classic**, a front end based on the original PS2 pause menu, alongside **Modern**. Classic keeps the original tab layout and loading artwork. Tabs that require an active game are disabled before entering gameplay. Changing styles takes effect after a restart.
- Restored the Classic map crosshair and brought over the higher-resolution map artwork without replacing the Classic map interface.
- Added keyboard and Xbox control legends in Classic, with separate layouts for driving and on-foot controls. Added a third controller preset with trigger-based throttle and braking, and an Exit Game option on the Game tab.
- Added a **None** option for main menu, pause and loading music in Modern. Menu music volume is separate from in-game music volume.
- Added a replay screen with control instructions and an option to enable shaders during replays in Extras.
- Added an **Attacked Empire** legend entry when attack highlighting is enabled, so the affected business is easier to locate and mark on the map.
- Added support for an experimental worker-count override. Updated the new menu and control labels across the supported game languages.
- Fixed loading saves through the Classic menu and corrected the Windows game title to **reVCS**.
- Removed the Nissan 350Z add-on. The cumulative updater also removes its old managed files, archive entries and traffic registrations where present.
- The update bundle includes the earlier patches and does not require separate intermediate downloads. It contains Direct3D 9 and Direct3D 11 builds for Windows x86 and x64, plus a native Linux x64 build.

**Known issue.** Some GPS waypoints may still fail to produce a route. GPS route calculation was investigated but was not changed in this update.
