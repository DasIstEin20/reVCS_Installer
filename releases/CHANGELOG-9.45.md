# reVCS 0.55 Alpha Update 9.45

Changes since public Update 9.4. This desktop release pairs the Bullet runtime with reVCS Manager 1.35.20.

## Choosing a package

| Package | Intended use | What it contains |
| --- | --- | --- |
| reVCS-Update-9.45.zip | Upgrade an existing 9.4 installation | The game update, matching Manager and signed release data |
| reVCS-9.45-Lightweight.zip | Start a new installation with internet access | Manager, configuration, release notes and signed catalog. Setup obtains missing conversion components and the cumulative game update as needed. |
| reVCS-9.45-Full-Offline.zip | Start a new installation without downloading the installation components | The same Manager with the 13 conversion components, the cumulative 9.45 game package and local setup tools |

For a new installation, extract the entire kit and select your own compatible game source in Manager. Keep the signed catalog alongside the application. For an existing 9.4 game, select the combined update ZIP in Manager. Back up your saves before transferring between formats.

## Missions and world streaming

- **O, Brothel, Where Art Thou?** Marty stays at ground level beside the trailer in the opening conversation. The first collision lookup can now distinguish the floor beneath a character from a roof directly above them.
- **Empire interiors.** Room selection considers overlapping exterior sectors. The game finishes loading the active room before drawing its first frame, so the furniture and characters no longer appear before the walls in the affected business interiors.
- **Got Protection?** The approach to the pink marker now takes the extent of the building into account when switching detail levels. The ramp at the base of the yellow building should appear on the drive in, before the cutscene. A cold arrival can request the nearest missing sector immediately.
- **Just Drive.** Lance maintains his speed through intermediate route points and carries more momentum onto both ramps. Chasing drivers take account of an obstacle's height, orientation and movement, including trucks crossing their route. The route still observes scripted limits and slows for corners.
- **Turismo.** Fixed a crash when paying to enter Escobar Run-Way on a bike. The script handler now accepts the car-only flag on a motorcycle without applying car behavior.
- **Concert sequence.** Phil keeps his staged pose on the stairs.
- Mission changes are handled in the runtime. The update preserves the installed regional MAIN.SCM and does not require every region to share a single script checksum.

## Driving, passengers and world objects

- Quad race opponents plan around the end of a trailer and account for nearby vehicles when approaching a gate. This addresses the pile-up that stopped all three rivals on the trailer park section.
- The quad passenger uses the mount animation for the side they approach from. Interrupting the animation releases the seat for another passenger.
- The passenger rides on the rear seat with the correct height, orientation and pose during acceleration, steering and braking. The driver keeps the front seat.
- Fixed left and right quad exits and the transition into a moving dismount. Rear-seat occupancy and vehicle tilt still matter.
- Fixed sideways boarding at the left rear ambulance door and right-side motorcycle mounting that carried the rider past the saddle.
- Pedalling on a BMX no longer triggers a horn or cancels an overlapping upper-body action.
- Adjusted vaulting over thin fences so the player is less likely to land back on the approach side.
- The two red airport parking arms can break free on a sufficiently strong impact. A detached arm remains visible, rotates and collides with the ground. Light contact leaves it in place.
- Added four debris variants to particle conversion, with a fallback for existing installations that use the older particle set.
- Vehicle impacts can damage the blue postbox. Corrected the street props near Malibu and the second police station so the original building collision does not remain in the way.

## Movement and animation

- Free melee follow-ups respond to the player's movement input. Releasing the key or stick stops the animation from carrying Vic forward through another step. Changing direction gives control back without waiting for a stale combat state to clear.
- Close to intact mission furniture, Vic can use an upper-body animation while keeping clearance from the object. This also covers the last part of the movement blend. Walking sideways or away remains possible, and the space opens up after the bed breaks.
- A quick second press during a free unarmed attack can queue the next action. Holding the button is handled separately.
- Aiming with a two-handed stance preserves the player's walking animation and horizontal movement.

## Camera, HUD and sound

- The standard camera blends position, angle, distance, height and field of view when moving between on-foot and vehicle views.
- Skipping a movie now covers the camera change with a fade while leaving the scripted audio and fade state intact.
- All shared MM:SS counters reserve space for four digits, the separator and a gap. The TIME label no longer covers the minutes or shifts across a minute boundary. Race position and lap stay on their own rows.
- Adjusted font transparency and glyph sampling to reduce stray pixels around mission subtitles, including text with accented characters.
- The police helicopter uses the police radio policy. Menu-only music stays out of the custom radio library.

## Graphics, loading and frame pacing

- Added Borderless Fullscreen alongside Windowed mode. The game positions the borderless window to cover the display.
- PS2 Corrected Lighting defaults to on for a new settings file. Previously saved choices are respected, including the legacy fallback for an older file with no lighting entry.
- Texture Quality, Texture Streaming Budget and Anisotropic Filtering use adjustable tracks. Adaptive Texture Streaming remains a separate switch. The active display tab is easier to distinguish and the slider track remains visible at lower resolutions.
- The Modern menu uses 12 new loading screens from the v4 set without a second logo over the artwork. Classic loading artwork remains separate.
- Added moving, depth-tested rain droplets and reduced the prominence of vertical ground splashes.
- Reused visible-sector references, level-of-detail work buffers and lookup indices. Streaming now prioritizes the next sectors before sorting outstanding work.
- On DX11 x64, compatible texture reads can reuse decoded data from the same archive and physical blocks. The game checks the header and requested detail level before sharing a resource.
- Shared texture levels count once against the adaptive budget and retain the highest detail needed by an owner. Editing a shared copy detaches it. Other formats still use the standard reader.
- These changes reduce repeated work without lowering the selected draw distance, simulation range or texture settings. Frame times still depend on the scene, hardware and settings.

## Languages and saves

- Added Brazilian Portuguese to the game language choices, including the two menu styles. The upgrade can register the translation as a separate pack while leaving existing language files in place.
- Expanded PS2 transfer handling for raw slots, supported save containers, memory card images and ZIP archives. A multi-slot source can be opened by selecting a specific save.
- Fixed a transfer failure involving a missing native-scene.log entry in a diagnostic archive. The transfer worker now carries the matching native runtime and diagnostic module.
- Improved handling of saved map waypoints, stored vehicle paint and radio metadata. Corrected the conversion startup sequence so it does not add income or elapsed play time to the incoming game.
- Native saves can be exported to a raw PS2 slot. Import and export are separate operations. Compatibility can vary by save, region and container.

## Desktop LAN multiplayer

- Open Extras → Multiplayer to host or join a local game for two to six players. Desktop builds include ENet and the course data. Use the same game build and port on each computer.
- All ten game types are available. They are Vice City Survivor, The Hit List, Street Rage, Taken for a Ride, Grand Theft Auto, Protection Racket, Might of the Hunter, Empire Takedown, VIP RIP and Tanks for the Memories.
- Both islands are available. Street Rage includes 12 circuits in both directions for 24 normal route choices, plus four Quadathlon courses. The arena catalog covers 92 embedded layouts.
- Hosts can choose a local network address, location and rules. Automatic Join follows the selected host's game type and race style.
- Team rooms assign newcomers to the smaller side and retain manual team changes. Corrected the opposing boat objectives on Starfish Island and added selectable Protection Racket scenarios.
- Swimming, drowning and respawn state are synchronized across the nine on-foot modes.

## Manager 1.35.20

- Refreshed Welcome, Quick and Extended views while retaining the existing setup and maintenance tools. The launch settings button sits over the right edge of Play and has its own click target.
- Choose a working folder on another drive under Advanced. You can also open the current installation in Explorer directly from Manager.
- Added Brazilian Portuguese as an interface language. The game and Manager can use different languages.
- The new Cheats page is available in both modes and in all eight interface languages. It includes 32 long codes and their 32 short aliases. Search by effect or code, filter among five categories and click an entry to copy it. The list includes the five weather choices and two custom PC extras.
- Fixed the texture pack editor restoring old selections during inspection. Applying a selection with no active PCSX2 packs now keeps those packs disabled when the editor is reopened. The retained source images remain available for later use.
- New installations can retrieve the matching cumulative game update during setup. The Manager checks the package size and SHA-256 against its signed release catalog before applying the update to the conversion directory.
- Main and pause menus can show a localized notice with the Manager download address if the companion application is missing or fails the release check. The check verifies the signed Manager and supports non-ASCII folder names.
