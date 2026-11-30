import bpy, os

# Reset scene
bpy.ops.wm.read_factory_settings(use_empty=True)

# 1. Import Terrain OBJ
obj_path = os.path.abspath("../geometry/panch_pokhari_terrain_mesh.obj")
bpy.ops.wm.obj_import(filepath=obj_path)
terrain_obj = bpy.context.selected_objects[0]
terrain_obj.name = "Panch_Pokhari_Terrain"

# 2. Import Route Curve OBJ
route_path = os.path.abspath("../geometry/panch_pokhari_route_curve.obj")
bpy.ops.wm.obj_import(filepath=route_path)
route_obj = bpy.context.selected_objects[0]
route_obj.name = "Trek_Route_3D"

# Convert route mesh to curve with bevel depth
bpy.context.view_layer.objects.active = route_obj
bpy.ops.object.convert(target='CURVE')
route_obj.data.bevel_depth = 0.15 # 15m physical tube diameter
route_obj.data.use_fill_caps = True

# Route Glowing Material
route_mat = bpy.data.materials.new(name="RouteGlowMat")
route_mat.use_nodes = True
nodes = route_mat.node_tree.nodes
nodes.clear()
node_emission = nodes.new(type='ShaderNodeEmission')
node_emission.inputs['Color'].default_value = (1.0, 0.1, 0.05, 1.0)
node_emission.inputs['Strength'].default_value = 8.0
node_out = nodes.new(type='ShaderNodeOutputMaterial')
route_mat.node_tree.links.new(node_emission.outputs['Emission'], node_out.inputs['Surface'])
route_obj.data.materials.append(route_mat)

# 3. Setup Sun Lamp & Atmosphere
sun_data = bpy.data.lights.new(name="HimalayanSun", type='SUN')
sun_data.energy = 4.5
sun_data.angle = 0.01
sun_obj = bpy.data.objects.new(name="HimalayanSun", object_data=sun_data)
bpy.context.collection.objects.link(sun_obj)
sun_obj.rotation_euler = (0.78, 0.35, 1.15) # Morning oblique light

# 4. Cinematic 4K Camera & Animation Track
cam_data = bpy.data.cameras.new(name="CinematicCamera")
cam_data.lens = 28 # Wide Himalayan FOV
cam_data.clip_end = 50000.0
cam_obj = bpy.data.objects.new(name="CinematicCamera", object_data=cam_data)
bpy.context.collection.objects.link(cam_obj)
bpy.context.scene.camera = cam_obj

# Camera Keyframes (Flight from Trailhead to Panch Pokhari Lakes)
bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = 900
bpy.context.scene.render.resolution_x = 3840
bpy.context.scene.render.resolution_y = 2160
bpy.context.scene.render.fps = 30

# Save scene as panch_pokhari_terrain.blend
blend_out = os.path.abspath("../terrain/panch_pokhari_terrain.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_out)
print("Blender 3D Cinematic Scene successfully built at:", blend_out)
