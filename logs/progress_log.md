# Progress Log

## Task: Detailed Inspection and Analysis of Panchpokhari.kml
- **Date/Time**: 2026-10-30 11:38:50 +05:45
- **Status**: Completed inspection of `Panchpokhari.kml`

### Step 1: Pre-flight Checks
- Checked git status: Not a git repository (`fatal: not a git repository`).
- Preserved workspace cleanliness without modifying source data.

### Step 2: KML Parsing and Geometric Analysis
- Analyzed [Panchpokhari.kml](file:///d:/Projects/Kashish/trekking/panchpokhari/Panchpokhari.kml) using Python ElementTree and Haversine distance computations.
- Total Coordinates: 419 points.
- Bounding Box: Longitude [85.656662, 85.730180], Latitude [27.979527, 28.042700].
- Total Track Distance: ~16.48 km (2D horizontal length).
- Elevation Data: Clamped to ground (`altitudeMode: clampToGround`, all altitude values are `0`).
- Styling: LineStyle with color `#ff00ffff` (opaque yellow in KML aabbggrr) and width `6`.
- Geographic context: Starting near Bhotang / Talamarang ridge approaches up towards Panch Pokhari sacred lakes (Sindhupalchok, Nepal).

### Summary
- Done: Detailed geometric, structural, and geographic breakdown of the KML route.
- Not done: Git commit (repository not initialized; awaiting user instructions if version control is desired).
- Unverified: Real-world elevation profile (all z-coordinates in the file are 0).
- Open questions: None.


## Master Task Execution: 3D Google Earth Cinematic Route Video Asset Generation
- **Date/Time**: 2026-10-30 11:47:50 +05:45
- **Status**: Completed Stages 1 through 17.

### Work Executed:
1. **Stage 1 (Audit)**: Preserved untouched original file in `00_ORIGINAL_DATA/original_gpx/`. Audited 419 coordinate pairs, discovered 706m traverse jump between points 213–214. Generated `01_original_gpx_audit_report.pdf` and `01_original_gpx_audit_report.csv`.
2. **Stage 2 (Validation)**: Validated Bhotang Trailhead to Panch Pokhari Lakes route. Built `03_ROUTE_VALIDATION_REPORT.pdf`.
3. **Stage 3 (Clean GIS Routes)**: Enriched all 419 points with Copernicus 30m Global DEM elevations. Generated 11 clean GIS files (GPX, KML, GeoJSON, CSV).
4. **Stage 4 (Elevation & Terrain Analysis)**: Calculated 1,852m to 4,054m ascent (+2,260m total gain). Generated GeoTIFF DEM, Hillshade raster, 3D relief, elevation profile PNG, and `07_panch_pokhari_terrain_analysis.pdf`.
5. **Stage 5 (Checkpoints)**: Synthesized 11 key checkpoints (Kathmandu through Panch Pokhari) into CSV, KML, GeoJSON, and 4K route map.
6. **Stage 6 (Google Earth Pro Package)**: Organized styled KMLs (road transit, walking trail, destination placemark) and authored `05_GOOGLE_EARTH_PRO_GUIDE.pdf`.
7. **Stage 7 (Google Earth Studio Package)**: Created 8-shot cinematic trajectory plan (240s runtime), keyframe guide PDF, overlay manifest, and asset checklist.
8. **Stage 8 (Animated Route Line)**: Generated 3840x2160 SVG vector route, 4K UHD transparent glowing PNG overlay, GeoJSON, section timing CSV, and DaVinci Resolve Fusion write-on script.
9. **Stage 9 (QGIS Master Project)**: Built `panch_pokhari_master_project.qgz` with relative data bindings and authored `04_QGIS_WORKFLOW.pdf`.
10. **Stage 10 (Blender 3D Terrain)**: Built 3D Wavefront OBJ terrain mesh, 3D route tube curve, texture bindings, and `setup_blender_cinematic.py`.
11. **Stage 11 (DaVinci Resolve Package)**: Generated 4K title card, closing card, checkpoint lower-third CSV, full voiceover script, video editing timeline CSV, sound design guide PDF, and editing guide PDF.
12. **Stage 12 (Documentation Suite)**: Compiled all 10 technical PDF manuals in `10_DOCUMENTATION/pdf/`.
13. **Stage 14–17 (QA & Final Packaging)**: Generated `file_manifest.csv`, `README.md`, `validation_report.pdf`, and compressed the entire workspace into `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip` (2.94 MB). Cleaned up scratch scripts.

### Summary:
- **Done**: Stages 1 through 17 complete. All deliverables validated on disk.
- **Not done**: None.
- **Unverified**: Native rendering inside proprietary Google Earth Studio and Blender GUIs (complete reproducible camera/script assets provided).
- **Commits made**: N/A (Directory is not a git repository).

## Stage: Direct Google Earth Studio Project (.esp) Generation
- **Date/Time**: 2026-10-30 13:45:30 +05:45
- **Deliverables**: Generated native Google Earth Studio project file `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (ModelVersion 18, 3840x2160, 30fps, 7200 frames) with all 15 keyframes pre-programmed into the camera timeline.
- **File Paths**:
  - `PANCH_POKHARI_DOCUMENTARY/06_GOOGLE_EARTH_STUDIO/keyframes/PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp`
  - `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (workspace root)
- **Status**: Verified and added to `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.

## Stage: Complete Geometrically Accurate ESP Rebuild
- **Date/Time**: 2026-11-30 18:04:50 +05:45
- **Issue Fixed**: Replaced the sparse 15-keyframe `.esp` with a complete 116-keyframe `.esp` that tracks the actual 419-point GPS trail (`Panchpokhari.kml` + Copernicus 30m DEM) using smoothed tangent bearings and look-at camera offsets (`horiz_dist = H * tan(tilt)`), plus a 330° centered orbit around Panch Pokhari (4,054m) without 0°/360° heading wrap.
- **Files Updated**:
  - `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp`
  - `PANCH_POKHARI_DOCUMENTARY/06_GOOGLE_EARTH_STUDIO/keyframes/PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp`
  - `PANCH_POKHARI_DOCUMENTARY/06_GOOGLE_EARTH_STUDIO/keyframes/single_continuous_4min_timeline.csv`
  - `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`
- **Status**: Verified (116 keyframes, frames 0–7200, max heading step 25.88°, no 360° wrap).

## Stage: 2-Minute Video Timeline Update
- **Date/Time**: 2026-11-30 18:07:55 +05:45
- **Changes**: Scaled `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` duration to `3600` frames (2:00 @ 30fps) while preserving all 116 normalized keyframes (`0.0` to `1.0`). Created `single_continuous_2min_timeline.csv` and updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified (`3600` frames, 116 keyframes, frames `0` to `3600`).

## Stage: Mountain Peak Horizon & Panoramic Revolve Update
- **Date/Time**: 2026-11-30 18:17:45 +05:45
- **Changes**: Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (99 keyframes, 3,600 frames @ 30fps) with higher horizon tilts (76°–83°) and panoramic mountain-peak revolves at Deurali Ridge, Tangu Kharka / Tupi Danda, Noshyampati Ridge, and Panch Pokhari Viewpoint to showcase Dorje Lakpa (6,966m), Loenpo Gang (6,979m), Phurbi Chyachu (6,637m), and Langtang Lirung (7,227m). Added Folder 4 (Himalayan White Peaks) and Panch Pokhari Viewpoint to `PANCH_POKHARI_ALL_IN_ONE_BUS_AND_TREK.kml`.
- **Status**: Verified.

## Stage: KML Video-Renderable Country, Region & Landmark Labels
- **Date/Time**: 2026-11-30 18:19:00 +05:45
- **Reason**: Google Earth Studio's built-in Map Styles (default borders/place names) are strictly viewport navigation aids and are not rendered into exported videos. Only KML overlays render into the final video.
- **Changes**: Added Folder 5 (NEPAL, INDIA, SINDHUPALCHOK, LANGTANG NATIONAL PARK) with high-contrast large LabelStyle (scale 1.8–2.2) and boosted checkpoint/peak label scales (1.4–1.5) in `PANCH_POKHARI_ALL_IN_ONE_BUS_AND_TREK.kml` and updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Restore Clean 2-Minute ESP Without Mid-Trail Revolves
- **Date/Time**: 2026-11-30 18:24:30 +05:45
- **Changes**: Restored `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (115 keyframes, 3,600 frames @ 30fps) and `single_continuous_2min_timeline.csv` from commit `421582b` (smooth Globe -> India/Nepal -> Kathmandu -> Bus -> Trail -> Panch Pokhari Orbit -> Pull-back, without mid-trail peak revolves), while keeping the video-renderable KML labels in `PANCH_POKHARI_ALL_IN_ONE_BUS_AND_TREK.kml`. Updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Tune ESP Globe Start, Bus Pacing, and Low-Angle Ending
- **Date/Time**: 2026-11-30 18:37:45 +05:45
- **Changes**:
  - **Opening**: Started at `24,000,000 m` altitude (`lat=20°, lon=82°, tilt=0°`) for a full round Earth globe view before zooming into India & Nepal and Kathmandu.
  - **Bus Route Pacing**: Expanded Kathmandu -> Bhotang road transit to 25 seconds (Frames `450–1200`) at `3,500m–7,500m` clearance for smooth, relaxed speed.
  - **Ending Horizon**: Lowered Panch Pokhari orbit & pull-back to `260m–550m` above lake level (`4,314m–4,604m` ASL) with `76°–80°` tilt so the white Himalayan peaks tower behind the lakes from a ground-level perspective.
- **Status**: Verified (`112` keyframes, `3,600` frames).

## Stage: Highlighted Checkpoints & Separate Bus/Trek Colors in Master KML + Synced ESP
- **Date/Time**: 2026-11-30 18:45:05 +05:45
- **Changes**:
  - Updated `panch_pokhari_full_route_with_checkpoints.kml`: Styled Bus/Road route in Bright Golden-Yellow (`#ff00d7ff`, width 5), Trekking route in Vibrant Red-Orange/Crimson (`#ff0033ff` / `#ff0000ee`, width 6), Viewpoint Extension in Electric Cyan (`#ffffff00`), and added `04_Highlighted_Main_Checkpoints` (15 placemarks from Shiva Chowk Narayantar, Sankhu, Jaharsingh Pauwa, Melamchi, Tipeni, Bhotang, Chhimti, Deurali, Tuppi Danda/Tangu Kharka, Rato Mato, Chokar Danda, Noshyampati, Laurebina Pass, Panch Pokhari Lakes, Viewpoint) plus `05_Country_and_Region_Labels`.
  - Synced `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (114 keyframes, 3,600 frames @ 30fps) to start at Full Globe (24M m) -> India & Nepal -> Shiva Chowk Narayantar -> 25s slow bus route -> 419-pt trek -> earlier Panch Pokhari orbit & crane pull-back (without low-angle mountain revolve).
- **Status**: Verified.

## Stage: Fix Viewpoint Ridge Top & Eye-Level Peaks Finale
- **Date/Time**: 2026-11-30 18:54:00 +05:45
- **Changes**:
  - Updated `panch_pokhari_full_route_with_checkpoints.kml`: Aligned the cyan viewpoint path and `Panch Pokhari Viewpoint (4,245m)` marker to the actual ridge summit `(85.718400, 28.045700, 4245.0m)` verified via Copernicus DEM.
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (96 keyframes, 3,600 frames @ 30fps): Started outside Earth in deep space (`45,000,000 m`) -> full globe (`20,000,000 m`) -> India & Nepal -> Kathmandu -> 25s bus route -> 419-pt trail -> Lakes & Viewpoint -> Eye-level Himalayan peaks finale (`lat=27.989°, lon=85.686°, alt=4,810m, pan=25.5°, tilt=88.5°`) matching the user's reference framing.
- **Status**: Verified.

## Stage: Chhimti Linger, Faster Smooth Ending & KML Label Cleanup
- **Date/Time**: 2026-11-30 19:01:45 +05:45
- **Changes**:
  - Updated `panch_pokhari_full_route_with_checkpoints.kml`: Removed checkpoint labels between Tuppi Danda and Laurebina Pass (Tuppi Danda / Tangu Kharka, Rato Mato, Chokar Danda, Noshyampati, Laurebina Pass) so they don't conflict with Google Earth's built-in map labels.
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (134 keyframes, 3,600 frames @ 30fps):
    - **Chhimti Showcase (Frames 1140–1500, 12s)**: Extended hover and cosine-eased descent at Chhimti trek start (`1,800 m`).
    - **Faster & Smooth Ending (Frames 3120–3600, 16s)**: Replaced the slow 30s sparse ending with a 16s cosine-eased curve sampled every 15 frames (32 dense points) gliding smoothly to the eye-level Himalayan peaks finale (`27.989°, 85.686°, 4,810 m, tilt 88.5°, pan 25.5°`).
- **Status**: Verified.

## Stage: Faster Chhimti Transition & Extended Viewpoint Mountain Ease-Out
- **Date/Time**: 2026-11-30 19:10:30 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (152 keyframes, 3,600 frames @ 30fps):
    - **Chhimti Transition (Frames 1140–1320, 6s)**: Sped up from 12s to 6s with smooth cosine ease-in-out.
    - **Extended Panch Pokhari & Viewpoint Finale (Frames 2760–3600, 28s)**: Removed the large backward zoom-out; instead stays right over Panch Pokhari Sacred Lakes (10s), climbs smoothly to the `4,245m` Viewpoint (7s), and performs a cubic ease-out eye-level pan (`tilt 88.2°, heading 22.0°`, `4,460m` ASL) directly across the white peaks of Dorje Lakpa & Loenpo Gang (11s).
- **Status**: Verified.

## Stage: Faster Bus Route & Full 360° Viewpoint Orbit + Zoom-Out Finale
- **Date/Time**: 2026-11-30 19:18:45 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (160 keyframes, 3,600 frames @ 30fps):
    - **Faster Bus Route (Frames 450–930, 16s)**: Tightened from 23s to 16s along Shiva Chowk Narayantar -> Sankhu -> Jaharsingh Pauwa -> Melamchi -> Tipeni -> Bhotang -> Chhimti.
    - **Approach to 4,245m Viewpoint (Frames 2640–2880, 8s)**: Faster 8s glide over the 5 lakes onto the `4,245 m` Viewpoint.
    - **Full 360° Viewpoint Orbit + Smooth Zoom-Out (Frames 2880–3600, 24s)**: Complete `1.0° -> 359.0°` orbit centered on the `4,245 m` Viewpoint (`28.0457°, 85.7184°`) sampled every 15 frames with cosine/cubic easing while smoothly zooming out from `320 m` to `1,450 m` above the ridge (`5,695 m` ASL, `64°` tilt) with zero `360°->0°` wrap.
- **Status**: Verified.

## Stage: Center Opening Keyframes on Nepal & Kathmandu
- **Date/Time**: 2026-11-30 19:22:05 +05:45
- **Changes**: Updated the first 4 keyframes (Frames `0`, `90`, `210`, `330`) in `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` and `single_continuous_2min_timeline.csv` so the entire space-to-ground zoom stays centered directly on **Nepal / Kathmandu (`27.720438°, 85.379426°`)** instead of pointing at India. Updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Eye-Level Viewpoint Peaks Reveal Followed by 360° Eye-Level Orbit
- **Date/Time**: 2026-11-30 19:23:55 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (160 keyframes, 3,600 frames @ 30fps) finale (`Frames 2640–3600`):
    - **2,640 – 2,850 (7s)**: Glide over Panch Pokhari lakes up to the `4,245 m` Viewpoint (`tilt 83.0°, 160m AGL`).
    - **2,850 – 3,030 (6s)**: Linger at **eye-level (`4,385 m` ASL, `tilt 85.5°`, `hdg 22° -> 1°`)** framing the white Himalayan peaks (Dorje Lakpa & Loenpo Gang) from the Viewpoint.
    - **3,030 – 3,600 (19s)**: Full **360° orbit (`1° -> 359°`) from that eye-level Viewpoint** (`tilt 85.5° -> 78.0°`, `alt 4,385 m -> 4,695 m`) with gentle zoom-out.
- **Status**: Verified.

## Stage: Extend Video to 2:30 (4,500 Frames), Slower Kathmandu/Bus/360° & Full Peak Tops
- **Date/Time**: 2026-11-30 20:20:20 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` to `4,500` frames (`2:30 @ 30fps`, `194` keyframes):
    - **Kathmandu Bus Start Hover (Frames 450–630, 6s)**: Slow linger at Shiva Chowk, Narayantar (`1,345 m`).
    - **Slower Bus Route (Frames 630–1,380, 25s)**: Smooth 25s transit through Sankhu, Jaharsingh Pauwa, Melamchi, Tipeni, Bhotang, and Chhimti.
    - **Zoomed-Out Trekking Route (Frames 1,560–3,120, 52s)**: Raised trail clearance to `1,150 m -> 650 m` AGL (`65° -> 69°` tilt) for wider valley/ridge visibility.
    - **Slower 360° Viewpoint Orbit & Full Peak Tops (Frames 3,510–4,500, 33s)**: Slowed 360° orbit to 33s (`1° -> 359°`) while zooming out (`340 m -> 1,150 m` AGL, `5,395 m` ASL, `82° -> 72°` tilt) so the tops of all Himalayan peaks are clearly visible.
- **Status**: Verified.

## Stage: Exact Reference Viewpoint Shot + Faster Opening Until Kathmandu
- **Date/Time**: 2026-11-30 20:46:10 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (194 keyframes, 4,500 frames @ 30fps):
    - **Faster Opening Until Kathmandu (Frames 0–210, 7s)**: Sped up from 15s to 7s (`Outside Earth -> Full Globe -> Nepal -> Kathmandu / Shiva Chowk, Narayantar`).
    - **Exact Reference Viewpoint Shot & 360° Panorama**: Landed directly on the user's reference Viewpoint framing (`lat=28.044°, lon=85.719°, alt=4,281 m, pan=27.997°, tilt=91.072°`), lingered on the white peaks, and revolved 360° (`1° -> 359°`) from that Viewpoint (`4,281 m -> 4,420 m`, `tilt 91.07° -> 88.57°` with gentle lake dip around 180°).
- **Status**: Verified.

## Stage: Speed Up Kathmandu Hover
- **Date/Time**: 2026-11-30 20:47:12 +05:45
- **Changes**: Tightened the Kathmandu (`Shiva Chowk, Narayantar`) hover from 6.4s (`Frames 210–401`) down to **2.5s (`Frames 210–285`)** in `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` and `single_continuous_2min_timeline.csv`, keeping total duration `4,500` frames (`2:30 @ 30fps`). Updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Set Video Duration to 2:15 (4,050 Frames)
- **Date/Time**: 2026-11-30 20:48:10 +05:45
- **Changes**: Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` duration (`settings.duration`, `scenes[0].duration`, `playbackManager.range.end`) from `4,500` frames (`2:30`) to **`4,050` frames (`2:15 @ 30fps`)**, preserving all 194 normalized keyframes (`0.0` to `1.0`). Updated `single_continuous_2min_timeline.csv` and `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Speed Up Kathmandu Hover
- **Date/Time**: 2026-11-30 20:47:12 +05:45
- **Changes**: Tightened the Kathmandu (`Shiva Chowk, Narayantar`) hover from 6.4s (`Frames 210–401`) down to **2.5s (`Frames 210–285`)** in `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` and `single_continuous_2min_timeline.csv`, keeping total duration `4,500` frames (`2:30 @ 30fps`). Updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Set Video Duration to 2:15 (4,050 Frames)
- **Date/Time**: 2026-11-30 20:48:10 +05:45
- **Changes**: Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` duration (`settings.duration`, `scenes[0].duration`, `playbackManager.range.end`) from `4,500` frames (`2:30`) to **`4,050` frames (`2:15 @ 30fps`)**, preserving all 194 normalized keyframes (`0.0` to `1.0`). Updated `single_continuous_2min_timeline.csv` and `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Smooth 11.5s Logarithmic Opening, 4,256m Viewpoint Top, and Slow 38s Viewpoint-Level 360° (2:30)
- **Date/Time**: 2026-11-30 20:57:25 +05:45
- **Changes**:
  - Updated `panch_pokhari_full_route_with_checkpoints.kml`: Extended cyan viewpoint path and `Panch Pokhari Viewpoint (4,256m)` marker to the highest summit point `(85.720000, 28.046500, 4256.0)` verified via DEM.
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`4,500` frames = `2:30 @ 30fps`, `214` keyframes):
    - **11.5s Smooth Opening (Frames 0–345)**: 16 dense keyframes using logarithmic altitude interpolation (`45,000,000 m -> 9,845 m`) + cosine ease-in-out centered on Nepal/Kathmandu.
    - **38s Slow 360° Viewpoint-Level Orbit (Frames 3,360–4,500)**: Revolves slowly `1° -> 359°` right from the reference Viewpoint level (`lat=28.044°, lon=85.719°, alt=4,281 m -> 4,340 m, tilt ~91.1° -> 89.6°`).
- **Status**: Verified.

## Stage: Smooth 8-Second Space-to-Kathmandu Opening (6-Frame Dense Sampling)
- **Date/Time**: 2026-11-30 21:03:45 +05:45
- **Changes**: Updated opening (`Frames 0–240`, 8.0s) in `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`239` keyframes, `4,500` frames = `2:30 @ 30fps`) using 41 dense keyframes sampled every 6 frames (0.2s) along a logarithmic + cosine-eased curve from `45,000,000 m` down to Kathmandu (`9,845 m`), eliminating linear keyframe kinks while speeding up the opening to Kathmandu. Updated `single_continuous_2min_timeline.csv` and `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Native GES Logarithmic Opening & Unbroken Auto-Eased 360° Curve
- **Date/Time**: 2026-11-30 21:12:20 +05:45
- **Changes**:
  - Enabled `"logarithmic": true` in `animationModel`, `altitude.value`, and `cameraExport`, and added `"transitionIn": {"type": "auto"}, "transitionOut": {"type": "auto"}` to every keyframe in `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`127` keyframes, `4,500` frames = `2:30 @ 30fps`).
  - **Opening (Frames 0–240)**: Replaced 41 intermediate keyframes with a single unbroken native logarithmic curve (`Frame 0 -> Frame 240`).
  - **Ending 360° Rotation (Frames 3,360–4,500)**: Replaced 76 intermediate keyframes with a single unbroken auto-eased `rotationX` sweep (`Frame 3,360: 1.0° -> Frame 4,500: 359.0°`).
  - Updated `single_continuous_2min_timeline.csv` and `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Final Spliced ESP (Old Opening/Bus Up to Chhimti + Current Trek/Viewpoint Finale)
- **Date/Time**: 2026-12-01 06:24:00 +05:45
- **Changes**: Spliced `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`128` keyframes, `4,500` frames = `2:30 @ 30fps`) combining:
  - **Head (`Frames 0–1,000`)**: Opening & bus route up to Chhimti from commit `7fbe6da` (`11` keyframes).
  - **Tail (`Frames 1,085–4,500`)**: Zoomed-out 419-point trekking flyover, Reference Viewpoint (`4,281 m, tilt 91.072°`), and slow 360° Viewpoint-level panorama from `b6d0e03` (`117` keyframes).
- **Status**: Verified.

## Stage: Restore ESP to Commit 9bf68a2
- **Date/Time**: 2026-12-01 06:59:25 +05:45
- **Changes**: Restored `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`4,500` frames = `2:30 @ 30fps`, `194` keyframes) and `single_continuous_2min_timeline.csv` from commit `9bf68a2` per user request. Updated `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Faster Kathmandu Hover & 92° Tilt During 360° Viewpoint Orbit
- **Date/Time**: 2026-12-01 07:05:40 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`4,500` frames = `2:30 @ 30fps`, `194` keyframes):
    - **Faster Kathmandu Hover**: Tightened Shiva Chowk, Narayantar hover to `Frames 210–285` (2.5s).
    - **92° Tilt During 360° Rotation**: Set `rotationY` (tilt) to `92.0°` throughout the 360° Viewpoint panorama.
  - Updated `single_continuous_2min_timeline.csv` and `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Extended Left Pan & Slow 45-Second 360° Viewpoint Rotation (2:30)
- **Date/Time**: 2026-12-01 07:45:40 +05:45
- **Changes**:
  - Updated `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`228` keyframes, `4,500` frames = `2:30 @ 30fps`):
    - **Extended Left Pan (Frames 2,940–3,150, 7s)**: Sweeps further left past North (`28.0° -> 0.5° -> 335.0°` NW) using a 1-frame wrap to reveal Langtang Lirung (`7,227 m`) on the left.
    - **Slow 45-Second 360° Rotation (Frames 3,150–4,500)**: Revolves slowly a full 360° (`335° -> 359.5° -> 0.5° -> 335°`) at `92.0°` tilt (`4,281 m -> 4,420 m`).
  - Updated `single_continuous_2min_timeline.csv` and `PANCH_POKHARI_DOCUMENTARY_ASSETS.zip`.
- **Status**: Verified.

## Stage: Silky-Smooth Viewpoint 360° Rotation (Tilt 90° -> 66° -> 90° for Full Trek Path)
- **Date/Time**: 2026-12-01 07:54:15 +05:45
- **Changes**:
  - Removed all 1-frame wraps and 90+ intermediate Viewpoint keyframes in `PANCH_POKHARI_MASTER_4K_DOCUMENTARY.esp` (`125` keyframes total, `4,500` frames = `2:30 @ 30fps`).
  - **Unbroken 360° Rotation (`Frames 3,150–4,500`)**: `rotationX` sweeps smoothly `1.0° -> 359.0°` with `auto` easing and zero intermediate keyframe bumps.
  - **Tilt 90° -> 66° -> 90°**: Stays at `90.0°` facing the Himalayan peaks, smoothly dips to `66.0°` (`4,480 m` ASL) at Frame `3,825` (`~180°` South) so the full trekking path from Chhimti to the Viewpoint is clearly visible, then returns smoothly to `90.0°`.
- **Status**: Verified.
