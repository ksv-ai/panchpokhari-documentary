BLENDER 3D TERRAIN SETUP INSTRUCTIONS
======================================
This folder contains complete 3D Himalayan terrain geometry and Python automation scripts.
Files provided:
1. Geometry: 08_BLENDER/geometry/panch_pokhari_terrain_mesh.obj (3D elevation mesh)
2. Materials: 08_BLENDER/geometry/panch_pokhari_terrain_mesh.mtl
3. Texture: 08_BLENDER/textures/panch_pokhari_terrain_texture.tif
4. 3D Route Line: 08_BLENDER/geometry/panch_pokhari_route_curve.obj (Draped trail)
5. Automation Script: 08_BLENDER/scripts/setup_blender_cinematic.py

To assemble panch_pokhari_terrain.blend:
- If Blender is installed: Run `blender -b -P 08_BLENDER/scripts/setup_blender_cinematic.py`
- Or open Blender, go to File -> Import -> Wavefront (.obj) -> select panch_pokhari_terrain_mesh.obj.
