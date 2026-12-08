# مكتبة overturemaps للغة APL

مكتبة overturemaps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `overturemaps`.

## التثبيت

```
عمار مكتبة تحميل overturemaps
```

أو من داخل مشروعك:

```apl
استورد overturemaps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `overturemaps`، فلازم تكون متسطبة:

```
pip install overturemaps
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 45، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وفيرتوريمابس_تشانجيلوج_سوماريز_تشانجيلوج` | `overturemaps.changelog.summarize_changelog` | دالة |
| `وفيرتوريمابس_تشانجيلوج_كويري_تشانجيلوج_يدس` | `overturemaps.changelog.query_changelog_ids` | دالة |
| `وفيرتوريمابس_حالة_جلب_حالة_مسار` | `overturemaps.state.get_state_path` | دالة |
| `وفيرتوريمابس_حالة_حمّل_حالة` | `overturemaps.state.load_state` | دالة |
| `وفيرتوريمابس_حالة_ساف_حالة` | `overturemaps.state.save_state` | دالة |
| `وفيرتوريمابس_ريليسيس_جلب_التالي_ريليس` | `overturemaps.releases.get_next_release` | دالة |
| `وفيرتوريمابس_ريليسيس_جلب_لاتيست_ريليس` | `overturemaps.releases.get_latest_release` | دالة |
| `وفيرتوريمابس_ريليسيس_ريليس_يكسيستس` | `overturemaps.releases.release_exists` | دالة |
| `وفيرتوريمابس_ريليسيس_قائمة_ريليسيس` | `overturemaps.releases.list_releases` | دالة |
| `وفيرتوريمابس_كلي_بوكس_بارام_نوع` | `overturemaps.cli.BboxParamType` | دالة |
| `وفيرتوريمابس_كلي_بوكس_بارام_نوع_كونفيرت` | `overturemaps.cli.BboxParamType.convert` | دالة |
| `وفيرتوريمابس_كلي_فاليدات_جيرس_يد` | `overturemaps.cli.validate_gers_id` | دالة |
| `وفيرتوريمابس_كلي_فاليدات_ريليس` | `overturemaps.cli.validate_release` | دالة |
| `وفيرتوريمابس_كور_جلب_افيلابل_ريليسيس` | `overturemaps.core.get_available_releases` | دالة |
| `وفيرتوريمابس_كور_جلب_كل_وفيرتور_أنواع` | `overturemaps.core.get_all_overture_types` | دالة |
| `وفيرتوريمابس_كور_جلب_لاتيست_ريليس` | `overturemaps.core.get_latest_release` | دالة |
| `وفيرتوريمابس_كور_جيو_بيانات_فرام` | `overturemaps.core.GeoDataFrame` | دالة |
| `وفيرتوريمابس_كور_جيوداتافرام` | `overturemaps.core.geodataframe` | دالة |
| `وفيرتوريمابس_كور_جيورو_ستشيما_ادابتير` | `overturemaps.core.geoarrow_schema_adapter` | دالة |
| `وفيرتوريمابس_كور_ريكورد_باتش_ريدير` | `overturemaps.core.record_batch_reader` | دالة |
| `وفيرتوريمابس_كور_ريكورد_باتش_ريدير_فروم_جيرس` | `overturemaps.core.record_batch_reader_from_gers` | دالة |
| `وفيرتوريمابس_كور_ستاك_فهرس_وارنينج` | `overturemaps.core.StacIndexWarning` | دالة |
| `وفيرتوريمابس_كور_عدد_روس` | `overturemaps.core.count_rows` | دالة |
| `وفيرتوريمابس_كور_كويري_جيرس_ريجيستري` | `overturemaps.core.query_gers_registry` | دالة |
| `وفيرتوريمابس_موديلس_B_بوكس` | `overturemaps.models.BBox` | دالة |
| `وفيرتوريمابس_موديلس_B_بوكس_اس_صف` | `overturemaps.models.BBox.as_tuple` | دالة |
| `وفيرتوريمابس_موديلس_B_بوكس_اس_قاموس` | `overturemaps.models.BBox.as_dict` | دالة |
| `وفيرتوريمابس_موديلس_B_بوكس_فروم_قاموس` | `overturemaps.models.BBox.from_dict` | دالة |
| `وفيرتوريمابس_موديلس_باكيند` | `overturemaps.models.Backend` | دالة |
| `وفيرتوريمابس_موديلس_بيبيلين_حالة` | `overturemaps.models.PipelineState` | دالة |
| `وفيرتوريمابس_موديلس_بيبيلين_حالة_اس_قاموس` | `overturemaps.models.PipelineState.as_dict` | دالة |
| `وفيرتوريمابس_موديلس_بيبيلين_حالة_فروم_قاموس` | `overturemaps.models.PipelineState.from_dict` | دالة |
| `وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير` | `overturemaps.writers.BaseGeoJSONWriter` | دالة |
| `وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_أغلق` | `overturemaps.writers.BaseGeoJSONWriter.close` | دالة |
| `وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_اكتب_باتش` | `overturemaps.writers.BaseGeoJSONWriter.write_batch` | دالة |
| `وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_اكتب_فيتور` | `overturemaps.writers.BaseGeoJSONWriter.write_feature` | دالة |
| `وفيرتوريمابس_وريتيرس_أساس_جيو_JSON_وريتير_فيناليز` | `overturemaps.writers.BaseGeoJSONWriter.finalize` | دالة |
| `وفيرتوريمابس_وريتيرس_انسخ` | `overturemaps.writers.copy` | دالة |
| `وفيرتوريمابس_وريتيرس_جلب_وريتير` | `overturemaps.writers.get_writer` | دالة |
| `وفيرتوريمابس_وريتيرس_جيو_JSON_تسلسل_وريتير` | `overturemaps.writers.GeoJSONSeqWriter` | دالة |
| `وفيرتوريمابس_وريتيرس_جيو_JSON_تسلسل_وريتير_اكتب_فيتور` | `overturemaps.writers.GeoJSONSeqWriter.write_feature` | دالة |
| `وفيرتوريمابس_وريتيرس_جيو_JSON_تسلسل_وريتير_فيناليز` | `overturemaps.writers.GeoJSONSeqWriter.finalize` | دالة |
| `وفيرتوريمابس_وريتيرس_جيو_JSON_وريتير` | `overturemaps.writers.GeoJSONWriter` | دالة |
| `وفيرتوريمابس_وريتيرس_جيو_JSON_وريتير_اكتب_فيتور` | `overturemaps.writers.GeoJSONWriter.write_feature` | دالة |
| `وفيرتوريمابس_وريتيرس_جيو_JSON_وريتير_فيناليز` | `overturemaps.writers.GeoJSONWriter.finalize` | دالة |
| `وفيرتوريمابس_تشانجيلوج_تشانجيلوج_S3_PATH_تيمبلات` | `overturemaps.changelog.CHANGELOG_S3_PATH_TEMPLATE` | ثابت |
| `وفيرتوريمابس_كلي_EARTH_AREA_SQ_DEG` | `overturemaps.cli.EARTH_AREA_SQ_DEG` | ثابت |
| `وفيرتوريمابس_كلي_LARGE_BBOX_ثريشولد` | `overturemaps.cli.LARGE_BBOX_THRESHOLD` | ثابت |
| `وفيرتوريمابس_كور_HAS_جيوبانداس` | `overturemaps.core.HAS_GEOPANDAS` | ثابت |
| `وفيرتوريمابس_كور_MAX_ريتريس` | `overturemaps.core.MAX_RETRIES` | ثابت |
| `وفيرتوريمابس_كور_STAC_INDEX_URL_تيمبلات` | `overturemaps.core.STAC_INDEX_URL_TEMPLATE` | ثابت |
| `وفيرتوريمابس_كور_STAC_كاتالوج_URL` | `overturemaps.core.STAC_CATALOG_URL` | ثابت |
