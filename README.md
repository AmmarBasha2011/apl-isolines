Last updated: 2026-12-07

# مكتبة isolines للغة APL

مكتبة isolines للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `isolines`.

## التثبيت

```
عمار مكتبة تحميل isolines
```

أو من داخل مشروعك:

```apl
استورد isolines
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `isolines`، فلازم تكون متسطبة:

```
pip install isolines
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 52، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسولينيس_ترانسفورم_اس_جيوترانسفورم` | `isolines.transform.as_geotransform` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم` | `isolines.transform.GeoTransform` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم_إلى_جدال` | `isolines.transform.GeoTransform.to_gdal` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم_ابلي` | `isolines.transform.GeoTransform.apply` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم_فروم_افين` | `isolines.transform.GeoTransform.from_affine` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم_فروم_جدال` | `isolines.transform.GeoTransform.from_gdal` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم_نورث_وب` | `isolines.transform.GeoTransform.north_up` | دالة |
| `يسولينيس_ترانسفورم_جيو_ترانسفورم_ينفيرت` | `isolines.transform.GeoTransform.invert` | دالة |
| `يسولينيس_جيوميتري_اسيمبل_بوليجونس` | `isolines.geometry.assemble_polygons` | دالة |
| `يسولينيس_جيوميتري_بوينت_ين_رينج` | `isolines.geometry.point_in_ring` | دالة |
| `يسولينيس_جيوميتري_تشيكين` | `isolines.geometry.chaikin` | دالة |
| `يسولينيس_جيوميتري_داوجلاس_بيوكير` | `isolines.geometry.douglas_peucker` | دالة |
| `يسولينيس_جيوميتري_ديدوب` | `isolines.geometry.dedupe` | دالة |
| `يسولينيس_جيوميتري_سطر_طول` | `isolines.geometry.line_length` | دالة |
| `يسولينيس_جيوميتري_سيجنيد_اري` | `isolines.geometry.signed_area` | دالة |
| `يسولينيس_جيوميتري_فاليدات_بوليجون` | `isolines.geometry.validate_polygon` | دالة |
| `يسولينيس_جيوميتري_ورينت_بوليجون` | `isolines.geometry.orient_polygon` | دالة |
| `يسولينيس_كلي_بويلد_بارسير` | `isolines.cli.build_parser` | دالة |
| `يسولينيس_كلي_مين` | `isolines.cli.main` | دالة |
| `يسولينيس_كونتاورس_فورمات_لابيل` | `isolines.contours.format_label` | دالة |
| `يسولينيس_كونتاورس_كونتاور_أسطر` | `isolines.contours.contour_lines` | دالة |
| `يسولينيس_كونتاورس_كونتاور_سطر` | `isolines.contours.ContourLine` | دالة |
| `يسولينيس_كونتاورس_كونتاور_سطر_إلى_فيتور` | `isolines.contours.ContourLine.to_feature` | دالة |
| `يسولينيس_كونتاورس_يسو_باند` | `isolines.contours.IsoBand` | دالة |
| `يسولينيس_كونتاورس_يسو_باند_إلى_فيتور` | `isolines.contours.IsoBand.to_feature` | دالة |
| `يسولينيس_كونتاورس_يسوباندس` | `isolines.contours.isobands` | دالة |
| `يسولينيس_ليفيلس_نيك_ليفيلس` | `isolines.levels.nice_levels` | دالة |
| `يسولينيس_ليفيلس_نيك_ينتيرفال` | `isolines.levels.nice_interval` | دالة |
| `يسولينيس_ليفيلس_ينتيرفال_ليفيلس` | `isolines.levels.interval_levels` | دالة |
| `يسولينيس_مارتشينج_سلسلة_رينجس` | `isolines.marching.chain_rings` | دالة |
| `يسولينيس_مارتشينج_سلسلة_سيجمينتس` | `isolines.marching.chain_segments` | دالة |
| `يسولينيس_مارتشينج_قسّم_لوبس` | `isolines.marching.split_loops` | دالة |
| `يسولينيس_مارتشينج_مارتشينج_جريد` | `isolines.marching.MarchingGrid` | دالة |
| `يسولينيس_مارتشينج_مارتشينج_جريد_باند_سيجمينتس` | `isolines.marching.MarchingGrid.band_segments` | دالة |
| `يسولينيس_مارتشينج_مارتشينج_جريد_بوردير_يدجيس` | `isolines.marching.MarchingGrid.border_edges` | دالة |
| `يسولينيس_مارتشينج_مارتشينج_جريد_ليفيل_سيجمينتس` | `isolines.marching.MarchingGrid.level_segments` | دالة |
| `يسولينيس_مارتشينج_مارتشينج_جريد_مفتاح_كوردس` | `isolines.marching.MarchingGrid.key_coords` | دالة |
| `يسولينيس_ينتيربولات_بوينتس_إلى_جريد` | `isolines.interpolate.points_to_grid` | دالة |
| `يسولينيس_ينتيربولات_جريد_سبيك` | `isolines.interpolate.GridSpec` | دالة |
| `يسولينيس_ينتيربولات_جريد_سبيك_اراوند` | `isolines.interpolate.GridSpec.around` | دالة |
| `يسولينيس_ينتيربولات_جريد_سبيك_سيل_سينتريس` | `isolines.interpolate.GridSpec.cell_centres` | دالة |
| `يسولينيس_ينتيربولات_لينير` | `isolines.interpolate.linear` | دالة |
| `يسولينيس_ينتيربولات_نيريست` | `isolines.interpolate.nearest` | دالة |
| `يسولينيس_ينتيربولات_يدو` | `isolines.interpolate.idw` | دالة |
| `يسولينيس_يو_إلى_جيوجسون` | `isolines.io.to_geojson` | دالة |
| `يسولينيس_يو_اقرأ_اسي_جريد` | `isolines.io.read_ascii_grid` | دالة |
| `يسولينيس_يو_اقرأ_بوينتس_كسف` | `isolines.io.read_points_csv` | دالة |
| `يسولينيس_يو_اقرأ_راستير` | `isolines.io.read_raster` | دالة |
| `يسولينيس_يو_اكتب_اسي_جريد` | `isolines.io.write_ascii_grid` | دالة |
| `يسولينيس_يو_اكتب_جيوجسون` | `isolines.io.write_geojson` | دالة |
| `يسولينيس_يو_حمّل_جريد` | `isolines.io.load_grid` | دالة |
| `يسولينيس_يو_راستير` | `isolines.io.Raster` | دالة |
| `يسولينيس_مارتشينج_NODE` | `isolines.marching.NODE` | ثابت |
| `يسولينيس_مارتشينج_T_EPS` | `isolines.marching.T_EPS` | ثابت |
