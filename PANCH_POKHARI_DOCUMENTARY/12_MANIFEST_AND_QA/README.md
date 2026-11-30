# PANCH POKHARI — THE JOURNEY TO FIVE SACRED LAKES
### 3D Google Earth Cinematic Route Video Asset & Production Package

This repository contains the complete GIS, cartographic, elevation, animation, and editing asset suite for producing a 4K UHD documentary on the Panch Pokhari Trek in Sindhupalchok, Nepal.

## Directory Layout
- **`00_ORIGINAL_DATA/`**: Preserved untouched original GPS track (`Panchpokhari.kml` / `pachpokhari_sindhupalchok.kml.gpx`).
- **`01_GPS_AUDIT/`**: Audit report PDF and per-trackpoint metric CSV identifying route continuity and the 706m traverse step.
- **`02_CLEAN_ROUTE_DATA/`**: Cleaned, DEM-enriched GPX, KML, GeoJSON, and checkpoint CSV files.
- **`03_ELEVATION_AND_DEM/`**: Copernicus 30m DEM GeoTIFF, hillshade rasters, high-resolution elevation profile plots, and terrain analysis reports.
- **`04_QGIS_PROJECT/`**: Master QGIS project (`panch_pokhari_master_project.qgz`) pre-configured with local relative layers and cartographic styling.
- **`05_GOOGLE_EARTH_PRO/`**: KML package with styled overlays for road transit, walking path, milestones, and destination placemarks.
- **`06_GOOGLE_EARTH_STUDIO/`**: 8-shot cinematic trajectory plan, keyframe interpolation manual, overlay manifest, and production checklist.
- **`07_ANIMATED_ROUTE/`**: 4K UHD transparent PNG, SVG vector path, GeoJSON polyline, and DaVinci Resolve Fusion write-on automation guides.
- **`08_BLENDER/`**: 3D Wavefront OBJ terrain mesh, 3D route tube curve, texture bindings, and Blender Python script (`setup_blender_cinematic.py`).
- **`09_DAVINCI_RESOLVE/`**: 4K UHD title cards, full voiceover narration script, video editing timeline CSV, and sound design guide.
- **`10_DOCUMENTATION/`**: 10 comprehensive PDF production and engineering manuals.
- **`12_MANIFEST_AND_QA/`**: Complete asset manifest CSV, QA validation report PDF, and project overview.

## Quick Start
1. **Google Earth Pro**: Open files in `05_GOOGLE_EARTH_PRO/route_files/`.
2. **QGIS**: Launch `04_QGIS_PROJECT/project/panch_pokhari_master_project.qgz`.
3. **Google Earth Studio**: Import KMLs and follow `06_GOOGLE_EARTH_STUDIO/shot_plans/02_google_earth_studio_shot_list.csv`.
4. **DaVinci Resolve**: Import 4K titles, maps, and assemble using `09_DAVINCI_RESOLVE/timeline/09_video_editing_timeline.csv`.
