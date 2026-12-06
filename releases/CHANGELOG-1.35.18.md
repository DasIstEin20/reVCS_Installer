# reVCS Manager 1.35.18

Changes since the public [Manager 1.35.17](https://github.com/DasIstEin20/reVCS_Installer/releases/tag/v1.35.17).

- Added a first-run language chooser that cycles through greetings in all seven supported interface languages. Manager remembers the choice, and the language setup can be reopened in Settings.
- Replaced the inline Install page with an **Open Install Wizard** entry. The wizard runs in its own window and guides users through choosing their PS2 source, installation folder and options.
- Added **Classic** and **Modern** to Game Preferences. The selected style takes effect when the game restarts.
- Made the Launch Options and Advanced layouts more compact. Added an experimental custom worker count with a warning that non-default values can affect game behavior.
- Added a localized **Mods Manager** placeholder in Extended mode. It displays **Coming Soon** and does not install mods yet.
- Updated the welcome artwork and Manager branding. The portrait moved out of the welcome card and replaced the motorcycle illustration in the sidebar.
- Added support for the cumulative offline game update. Existing installations can go directly to 9.3, and the complete offline kit installs 9.3 from a supported PS2 source without separate patch downloads. The standard AppData working folder remains the default. The offline component BINs stay with the installation kit and are not copied into a fresh game folder.
