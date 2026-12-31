# reVCS 0.65 Alpha Update 3

Open **reVCS Manager**, select **Check Manager Updates** and let Manager restart. Then select **Check Game Updates**. After installation, choose **Play** to confirm the first launch.

## Missions and stability

- **Lost and Found** — Fixed a crash that could occur on the Mission Passed screen when the mission script released objects still in use by the game world.
- **Farewell to Arms** — Fixed an issue that could leave Vic unable to fire the M249 after the airport cutscene while defending Gonzalez’s men at the entrance.
- **Domo Arigato Domestoboto** — Fixed a conflict between the robot’s handbrake and Vic’s aiming controls when right-clicking. Entering the safe keypad now requires a fresh input, so a button held while driving can no longer select a digit.
- Fixed cases where mission cleanup tried to use objects that had already been removed.

## Pedestrians and combat

- Fixed pedestrians getting stuck in groups on sidewalks, particularly near the barracks. Passing pedestrians can now walk around stationary groups and low obstacles.
- Reworked unarmed attacks and brass-knuckle combat using the PS2 version as a reference. Adjusted the opening jab, moving punches, uppercuts, blocking, combo timing and recovery.
- Improved how Vic turns and steps into attacks with fists, blades and clubs. Restored directional hit reactions and adjusted follow-up attacks against downed opponents.
- Improved front and rear grapples, including throws, follow-up strikes, escapes and voluntary releases. Restored hit, block and grapple sounds.
- Fixed breakable props moving before contact or missing hits during a swing. Loose objects now react to the direction and speed of the impact.

## Red balloons and shooting

- Fixed sniper shots failing to damage red balloons and other objects whose health is controlled by mission scripts. All 99 balloons were tested with a scoped rifle.
- Added short bullet trails without lingering smoke, bouncing shell casings and water impacts.

## Vehicles, water and audio

- Improved how engine pitch responds to wheelspin, drifting and leaning into turns on a bike. Adjusted low-rev sounds for the PCJ-600 and Sanchez.
- Boat wakes now follow the water surface. Restored spray around moving boats.
- Climbing out of the water now plays the correct movement sounds instead of repeating the splash.
- Restored pedestrian reactions to bumps and adjusted the timing of conversations.

## Display and graphics

- The menu cursor now scales with resolution, including at 800×600.
- New Windows configurations default to borderless fullscreen at the desktop resolution. Extended Streaming, Extended Render Distance and Extended Vehicle LOD are enabled by default.
- Improved vehicle paint reflections in Direct3D 11 and texture filtering on characters.

## LAN multiplayer

- Added password-protected rooms, guest readiness and a ready check for rematches.
- Added recent servers, saved host settings, measured lobby ping and live network statistics.
- Improved handling of port conflicts and lost connections. Room and network messages now use the selected game language.
- Joining a room now checks whether gameplay mods match the host’s configuration.

## Diagnostics and platforms

- Crash reports now include more detail about mission completion, nearby pedestrians and objects being removed when a failure occurs.
