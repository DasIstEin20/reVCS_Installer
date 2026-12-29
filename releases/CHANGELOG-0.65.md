# reVCS 0.65 Alpha

## Changes since 0.55 Alpha Update 9.48

### Camera and controls

- Added Photo Mode to the single-player pause menu. Move the camera, adjust speed, field of view and roll, hide the interface and save a clean PNG.
- Kept the helicopter gunner view attached when target lock is released while covering Gonzalez.
- Added Raw Mouse Input on Windows. The game now keeps the first horizontal mouse movement after right-button transitions during gameplay.
- Reworked camera movement after death and arrest, including clearance under low ceilings and the return to gameplay.
- Smoothed camera movement between simulation steps and corrected cutscene framing, skip fades and playback timing. Cinematic scenes now respect a 60 FPS ceiling and lower player limits.

### Streets and vehicles

- Updated how drivers deal with turns, passing, merging, nearby riders, blocked lanes and changing road grades. Adjusted traffic signals and police responses.
- Improved vehicle and pedestrian placement at longer simulation ranges. Nearby traffic now uses final lane positions for visibility checks. Pedestrian groups, wheels and passengers fade in more consistently.
- Corrected the biplane’s acceleration and takeoff. Removed car headlight effects from the biplane and hovercraft.
- Fixed a cause of headlight flicker when several frames are drawn between simulation steps.
- Corrected vehicle Doppler pitch changes at high frame rates. Adjusted the Wintergreen siren, the FBI Rancher horn and siren, and Walton door sounds.

### Linux x86-64

- Updated the native OpenGL game to 0.65 Alpha. The Manager update includes SDL2, mpg123, OpenAL and their license notices.
- Manager checks the Linux executable against the signed game data before replacing files.

### Gameplay and presentation

- Preserved the robot display in Domo Arigato Domestoboto and removed the unrelated surveillance recording overlay.
- Improved melee contact, follow-up attacks, aiming transitions and passenger cleanup.
- Updated vehicle and area names, HUD elements, mission markers and the placement of Empire exits and defenders on raised entrances.
- Added independent GPS route and distance controls. Adjusted saved display preferences, texture streaming and water seams near the camera.
