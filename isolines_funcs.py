"""مولّد تلقائياً — مكتبة isolines لـ APL.

مكتبة isolines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية isolines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISOLINES_FUNCS = {
    "يسولينيس_ترانسفورم_اس_جيوترانسفورم": "isolines.transform.as_geotransform",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم": "isolines.transform.GeoTransform",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم_إلى_جدال": "isolines.transform.GeoTransform.to_gdal",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم_ابلي": "isolines.transform.GeoTransform.apply",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم_فروم_افين": "isolines.transform.GeoTransform.from_affine",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم_فروم_جدال": "isolines.transform.GeoTransform.from_gdal",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم_نورث_وب": "isolines.transform.GeoTransform.north_up",
    "يسولينيس_ترانسفورم_جيو_ترانسفورم_ينفيرت": "isolines.transform.GeoTransform.invert",
    "يسولينيس_جيوميتري_اسيمبل_بوليجونس": "isolines.geometry.assemble_polygons",
    "يسولينيس_جيوميتري_بوينت_ين_رينج": "isolines.geometry.point_in_ring",
    "يسولينيس_جيوميتري_تشيكين": "isolines.geometry.chaikin",
    "يسولينيس_جيوميتري_داوجلاس_بيوكير": "isolines.geometry.douglas_peucker",
    "يسولينيس_جيوميتري_ديدوب": "isolines.geometry.dedupe",
    "يسولينيس_جيوميتري_سطر_طول": "isolines.geometry.line_length",
    "يسولينيس_جيوميتري_سيجنيد_اري": "isolines.geometry.signed_area",
    "يسولينيس_جيوميتري_فاليدات_بوليجون": "isolines.geometry.validate_polygon",
    "يسولينيس_جيوميتري_ورينت_بوليجون": "isolines.geometry.orient_polygon",
    "يسولينيس_كلي_بويلد_بارسير": "isolines.cli.build_parser",
    "يسولينيس_كلي_مين": "isolines.cli.main",
    "يسولينيس_كونتاورس_فورمات_لابيل": "isolines.contours.format_label",
    "يسولينيس_كونتاورس_كونتاور_أسطر": "isolines.contours.contour_lines",
    "يسولينيس_كونتاورس_كونتاور_سطر": "isolines.contours.ContourLine",
    "يسولينيس_كونتاورس_كونتاور_سطر_إلى_فيتور": "isolines.contours.ContourLine.to_feature",
    "يسولينيس_كونتاورس_يسو_باند": "isolines.contours.IsoBand",
    "يسولينيس_كونتاورس_يسو_باند_إلى_فيتور": "isolines.contours.IsoBand.to_feature",
    "يسولينيس_كونتاورس_يسوباندس": "isolines.contours.isobands",
    "يسولينيس_ليفيلس_نيك_ليفيلس": "isolines.levels.nice_levels",
    "يسولينيس_ليفيلس_نيك_ينتيرفال": "isolines.levels.nice_interval",
    "يسولينيس_ليفيلس_ينتيرفال_ليفيلس": "isolines.levels.interval_levels",
    "يسولينيس_مارتشينج_سلسلة_رينجس": "isolines.marching.chain_rings",
    "يسولينيس_مارتشينج_سلسلة_سيجمينتس": "isolines.marching.chain_segments",
    "يسولينيس_مارتشينج_قسّم_لوبس": "isolines.marching.split_loops",
    "يسولينيس_مارتشينج_مارتشينج_جريد": "isolines.marching.MarchingGrid",
    "يسولينيس_مارتشينج_مارتشينج_جريد_باند_سيجمينتس": "isolines.marching.MarchingGrid.band_segments",
    "يسولينيس_مارتشينج_مارتشينج_جريد_بوردير_يدجيس": "isolines.marching.MarchingGrid.border_edges",
    "يسولينيس_مارتشينج_مارتشينج_جريد_ليفيل_سيجمينتس": "isolines.marching.MarchingGrid.level_segments",
    "يسولينيس_مارتشينج_مارتشينج_جريد_مفتاح_كوردس": "isolines.marching.MarchingGrid.key_coords",
    "يسولينيس_ينتيربولات_بوينتس_إلى_جريد": "isolines.interpolate.points_to_grid",
    "يسولينيس_ينتيربولات_جريد_سبيك": "isolines.interpolate.GridSpec",
    "يسولينيس_ينتيربولات_جريد_سبيك_اراوند": "isolines.interpolate.GridSpec.around",
    "يسولينيس_ينتيربولات_جريد_سبيك_سيل_سينتريس": "isolines.interpolate.GridSpec.cell_centres",
    "يسولينيس_ينتيربولات_لينير": "isolines.interpolate.linear",
    "يسولينيس_ينتيربولات_نيريست": "isolines.interpolate.nearest",
    "يسولينيس_ينتيربولات_يدو": "isolines.interpolate.idw",
    "يسولينيس_يو_إلى_جيوجسون": "isolines.io.to_geojson",
    "يسولينيس_يو_اقرأ_اسي_جريد": "isolines.io.read_ascii_grid",
    "يسولينيس_يو_اقرأ_بوينتس_كسف": "isolines.io.read_points_csv",
    "يسولينيس_يو_اقرأ_راستير": "isolines.io.read_raster",
    "يسولينيس_يو_اكتب_اسي_جريد": "isolines.io.write_ascii_grid",
    "يسولينيس_يو_اكتب_جيوجسون": "isolines.io.write_geojson",
    "يسولينيس_يو_حمّل_جريد": "isolines.io.load_grid",
    "يسولينيس_يو_راستير": "isolines.io.Raster",
}

ISOLINES_CONSTS = {
    "يسولينيس_مارتشينج_NODE": "isolines.marching.NODE",
    "يسولينيس_مارتشينج_T_EPS": "isolines.marching.T_EPS",
}

IMPORT_MODULES = ['isolines', 'isolines.cli', 'isolines.contours', 'isolines.geometry', 'isolines.interpolate', 'isolines.io', 'isolines.levels', 'isolines.marching', 'isolines.transform']
IMPORT_CHECK = r"(?<![\w.])(?:isolines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISOLINES_HELP = [
    "# isolines - مكتبة isolines للغة APL",
]

_ISOLINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _isolines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISOLINES_CONSTS:
        return ISOLINES_CONSTS[word]
    if word in ISOLINES_FUNCS:
        return ISOLINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISOLINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISOLINES_TOKEN.sub(_isolines_replace, text)
