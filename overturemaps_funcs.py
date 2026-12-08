"""مولّد تلقائياً — مكتبة overturemaps لـ APL.

مكتبة overturemaps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية overturemaps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OVERTUREMAPS_FUNCS = {
    "وفيرتوريمابس_تشانجيلوج_سوماريز_تشانجيلوج": "overturemaps.changelog.summarize_changelog",
    "وفيرتوريمابس_تشانجيلوج_كويري_تشانجيلوج_يدس": "overturemaps.changelog.query_changelog_ids",
    "وفيرتوريمابس_حالة_جلب_حالة_مسار": "overturemaps.state.get_state_path",
    "وفيرتوريمابس_حالة_حمّل_حالة": "overturemaps.state.load_state",
    "وفيرتوريمابس_حالة_ساف_حالة": "overturemaps.state.save_state",
    "وفيرتوريمابس_ريليسيس_جلب_التالي_ريليس": "overturemaps.releases.get_next_release",
    "وفيرتوريمابس_ريليسيس_جلب_لاتيست_ريليس": "overturemaps.releases.get_latest_release",
    "وفيرتوريمابس_ريليسيس_ريليس_يكسيستس": "overturemaps.releases.release_exists",
    "وفيرتوريمابس_ريليسيس_قائمة_ريليسيس": "overturemaps.releases.list_releases",
    "وفيرتوريمابس_كلي_بوكس_بارام_نوع": "overturemaps.cli.BboxParamType",
    "وفيرتوريمابس_كلي_بوكس_بارام_نوع_كونفيرت": "overturemaps.cli.BboxParamType.convert",
    "وفيرتوريمابس_كلي_فاليدات_جيرس_يد": "overturemaps.cli.validate_gers_id",
    "وفيرتوريمابس_كلي_فاليدات_ريليس": "overturemaps.cli.validate_release",
    "وفيرتوريمابس_كور_جلب_افيلابل_ريليسيس": "overturemaps.core.get_available_releases",
    "وفيرتوريمابس_كور_جلب_كل_وفيرتور_أنواع": "overturemaps.core.get_all_overture_types",
    "وفيرتوريمابس_كور_جلب_لاتيست_ريليس": "overturemaps.core.get_latest_release",
    "وفيرتوريمابس_كور_جيو_بيانات_فرام": "overturemaps.core.GeoDataFrame",
    "وفيرتوريمابس_كور_جيوداتافرام": "overturemaps.core.geodataframe",
    "وفيرتوريمابس_كور_جيورو_ستشيما_ادابتير": "overturemaps.core.geoarrow_schema_adapter",
    "وفيرتوريمابس_كور_ريكورد_باتش_ريدير": "overturemaps.core.record_batch_reader",
    "وفيرتوريمابس_كور_ريكورد_باتش_ريدير_فروم_جيرس": "overturemaps.core.record_batch_reader_from_gers",
    "وفيرتوريمابس_كور_ستاك_فهرس_وارنينج": "overturemaps.core.StacIndexWarning",
    "وفيرتوريمابس_كور_عدد_روس": "overturemaps.core.count_rows",
    "وفيرتوريمابس_كور_كويري_جيرس_ريجيستري": "overturemaps.core.query_gers_registry",
    "وفيرتوريمابس_موديلس_B_بوكس": "overturemaps.models.BBox",
    "وفيرتوريمابس_موديلس_B_بوكس_اس_صف": "overturemaps.models.BBox.as_tuple",
    "وفيرتوريمابس_موديلس_B_بوكس_اس_قاموس": "overturemaps.models.BBox.as_dict",
    "وفيرتوريمابس_موديلس_B_بوكس_فروم_قاموس": "overturemaps.models.BBox.from_dict",
    "وفيرتوريمابس_موديلس_باكيند": "overturemaps.models.Backend",
    "وفيرتوريمابس_موديلس_بيبيلين_حالة": "overturemaps.models.PipelineState",
    "وفيرتوريمابس_موديلس_بيبيلين_حالة_اس_قاموس": "overturemaps.models.PipelineState.as_dict",
    "وفيرتوريمابس_موديلس_بيبيلين_حالة_فروم_قاموس": "overturemaps.models.PipelineState.from_dict",
    "وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير": "overturemaps.writers.BaseGeoJSONWriter",
    "وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_أغلق": "overturemaps.writers.BaseGeoJSONWriter.close",
    "وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_اكتب_باتش": "overturemaps.writers.BaseGeoJSONWriter.write_batch",
    "وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_اكتب_فيتور": "overturemaps.writers.BaseGeoJSONWriter.write_feature",
    "وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_فيناليز": "overturemaps.writers.BaseGeoJSONWriter.finalize",
    "وفيرتوريمابس_وريتيرس_انسخ": "overturemaps.writers.copy",
    "وفيرتوريمابس_وريتيرس_جلب_وريتير": "overturemaps.writers.get_writer",
    "وفيرتوريمابس_وريتيرس_جيو_JSON_تسلسل_وريتير": "overturemaps.writers.GeoJSONSeqWriter",
    "وفيرتوريمابس_وريتيرس_جيو_JSON_تسلسل_وريتير_اكتب_فيتور": "overturemaps.writers.GeoJSONSeqWriter.write_feature",
    "وفيرتوريمابس_وريتيرس_جيو_JSON_تسلسل_وريتير_فيناليز": "overturemaps.writers.GeoJSONSeqWriter.finalize",
    "وفيرتوريمابس_وريتيرس_جيو_JSON_وريتير": "overturemaps.writers.GeoJSONWriter",
    "وفيرتوريمابس_وريتيرس_جيو_JSON_وريتير_اكتب_فيتور": "overturemaps.writers.GeoJSONWriter.write_feature",
    "وفيرتوريمابس_وريتيرس_جيو_JSON_وريتير_فيناليز": "overturemaps.writers.GeoJSONWriter.finalize",
}

OVERTUREMAPS_CONSTS = {
    "وفيرتوريمابس_تشانجيلوج_تشانجيلوج_S3_PATH_تيمبلات": "overturemaps.changelog.CHANGELOG_S3_PATH_TEMPLATE",
    "وفيرتوريمابس_كلي_EARTH_AREA_SQ_DEG": "overturemaps.cli.EARTH_AREA_SQ_DEG",
    "وفيرتوريمابس_كلي_LARGE_BBOX_ثريشولد": "overturemaps.cli.LARGE_BBOX_THRESHOLD",
    "وفيرتوريمابس_كور_HAS_جيوبانداس": "overturemaps.core.HAS_GEOPANDAS",
    "وفيرتوريمابس_كور_MAX_ريتريس": "overturemaps.core.MAX_RETRIES",
    "وفيرتوريمابس_كور_STAC_INDEX_URL_تيمبلات": "overturemaps.core.STAC_INDEX_URL_TEMPLATE",
    "وفيرتوريمابس_كور_STAC_كاتالوج_URL": "overturemaps.core.STAC_CATALOG_URL",
}

IMPORT_MODULES = ['overturemaps', 'overturemaps.changelog', 'overturemaps.cli', 'overturemaps.core', 'overturemaps.models', 'overturemaps.releases', 'overturemaps.state', 'overturemaps.writers']
IMPORT_CHECK = r"(?<![\w.])(?:overturemaps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OVERTUREMAPS_HELP = [
    "# overturemaps - مكتبة overturemaps للغة APL",
]

_OVERTUREMAPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _overturemaps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OVERTUREMAPS_CONSTS:
        return OVERTUREMAPS_CONSTS[word]
    if word in OVERTUREMAPS_FUNCS:
        return OVERTUREMAPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OVERTUREMAPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OVERTUREMAPS_TOKEN.sub(_overturemaps_replace, text)
