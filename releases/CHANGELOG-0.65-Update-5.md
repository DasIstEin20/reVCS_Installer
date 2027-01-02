# reVCS 0.65 Alpha Update 5

Choose **Check Manager Updates** first. After Manager restarts, select **Check Game Updates**, then **Play** to confirm the installation.

## Driving and missions

- Fixed a raised asphalt seam that could stop the car on the airport road in **Jive Drive**. Vehicle handling, traffic speeds and driver aggression are unchanged.
- Fixed a mission error when a script tried to seat a character who was already getting into the same empty seat. This affected the first Umberto Robina mission.
- Improved vehicle entry when the driver's door moves away as you approach it.
- Improved passenger drive-by animations. Passengers now blend between the window and over-the-roof poses, and the player's weapon follows the aiming reticle more closely.
- Preserved scripted fades when a vehicle or pedestrian updates in the same frame.
- Fixed cases where a new fire inherited the water resistance of an extinguished fire. Also fixed how scripts handle the fire limit.

## Performance and stability

- Spread some rendering preparation across frames when entering a new area or turning the camera.
- Reduced repeated work in traffic simulation, pedestrian spawning, vehicle physics and collision model lookup.
- Freed completed streaming jobs sooner and reduced temporary copies when reading game archives.
- Fixed crashes that could occur while loading a scene before the player was available.

## Interface and multiplayer

- Fixed small Russian text appearing above the pager. Messages now scale with the display and stay inside its margins.
- Restored stereo notification sounds and single button clicks in supported menus.
- You can now save your multiplayer nickname and character before hosting or joining a session. The game and Manager share these settings.
