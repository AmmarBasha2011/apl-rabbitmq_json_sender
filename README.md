Last updated: 2026-12-28

# مكتبة rabbitmq_json_sender للغة APL

مكتبة rabbitmq_json_sender للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rabbitmq_json_sender`.

## التثبيت

```
عمار مكتبة تحميل rabbitmq_json_sender
```

أو من داخل مشروعك:

```apl
استورد rabbitmq_json_sender
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rabbitmq_json_sender`، فلازم تكون متسطبة:

```
pip install rabbitmq-json-sender
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 57، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_حمّل_إعداد` | `rabbitmq_json_sender.config.load_config` | دالة |
| `مكتبة_بيانات_تزامن_ابي_إنشاء_إعداد_فروم_ينف` | `rabbitmq_json_sender.data_sync_api.create_config_from_env` | دالة |
| `مكتبة_بيانات_تزامن_ابي_بيانات_تزامن_API` | `rabbitmq_json_sender.data_sync_api.DataSyncAPI` | دالة |
| `مكتبة_بيانات_تزامن_ابي_بيانات_تزامن_API_تزامن_بيانات` | `rabbitmq_json_sender.data_sync_api.DataSyncAPI.sync_data` | دالة |
| `مكتبة_بيانات_تزامن_ابي_بيانات_تزامن_API_فاليدات_كونفيجوراتيون` | `rabbitmq_json_sender.data_sync_api.DataSyncAPI.validate_configuration` | دالة |
| `مكتبة_بيانات_تزامن_ابي_تزامن_إعداد` | `rabbitmq_json_sender.data_sync_api.SyncConfig` | دالة |
| `مكتبة_بيانات_تزامن_ابي_تزامن_بيانات_سيمبل` | `rabbitmq_json_sender.data_sync_api.sync_data_simple` | دالة |
| `مكتبة_بيانات_تزامن_ابي_تزامن_نتيجة` | `rabbitmq_json_sender.data_sync_api.SyncResult` | دالة |
| `مكتبة_ترانسفورم_ترانسفورم_باتش` | `rabbitmq_json_sender.transform.transform_batch` | دالة |
| `مكتبة_ترانسفورم_ترانسفورم_كومباني` | `rabbitmq_json_sender.transform.transform_company` | دالة |
| `مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت` | `rabbitmq_json_sender.rabbitmq_client.RabbitMQClient` | دالة |
| `مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_أغلق` | `rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.close` | دالة |
| `مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_بوبليش_باتش` | `rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.publish_batch` | دالة |
| `مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_ريكونيكت` | `rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.reconnect` | دالة |
| `مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_هل_كونيكتيد` | `rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.is_connected` | دالة |
| `مكتبة_رابيتمق_كلينت_ساف_جسون_دومبس` | `rabbitmq_json_sender.rabbitmq_client.safe_json_dumps` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_باتش_كولومن` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_batch_column` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_بريماري_مفتاح` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_primary_key` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_بيت_هاندلينج` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_byte_handling` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_تارجيت_فيلد` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_target_field` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_تاريخ_فورمات` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_date_format` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ريكويريد_اوتبوت_فيلدس` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_required_output_fields` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ساورك_تابل` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_source_table` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ساورك_فيلدس` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_source_fields` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_سكيب_ريكورد_كونديتيونس` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_skip_record_conditions` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_فيلد_فاليداتيون` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_field_validation` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_فيلد_مابينج` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_field_mapping` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_فيلد_نوع` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_field_type` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_وردير_حسب` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_order_by` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ينكودينج` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_encoding` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_ريلود_إعداد` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.reload_config` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_شاولد_احذف_نول_قيم` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.should_remove_null_values` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_شاولد_استثناء_يمبتي_سترينجس` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.should_exclude_empty_strings` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_شاولد_سجل_فاليداتيون_يرورس` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.should_log_validation_errors` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_فاليدات_ريكورد` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.validate_record` | دالة |
| `مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_هل_فيلد_ريكويريد` | `rabbitmq_json_sender.field_mapping.FieldMappingConfig.is_field_required` | دالة |
| `مكتبة_كليكهاوس_كلينت_كليك_هاوس_كلينت` | `rabbitmq_json_sender.clickhouse_client.ClickHouseClient` | دالة |
| `مكتبة_كليكهاوس_كلينت_كليك_هاوس_كلينت_جلب_إجمالي_كومبانيس_عدد` | `rabbitmq_json_sender.clickhouse_client.ClickHouseClient.get_total_companies_count` | دالة |
| `مكتبة_كليكهاوس_كلينت_كليك_هاوس_كلينت_فيتش_كومبانيس_باتش` | `rabbitmq_json_sender.clickhouse_client.ClickHouseClient.fetch_companies_batch` | دالة |
| `مكتبة_مين_بارس_ارجومينتس` | `rabbitmq_json_sender.main.parse_arguments` | دالة |
| `مكتبة_مين_بيانات_تزامن_اب` | `rabbitmq_json_sender.main.DataSyncApp` | دالة |
| `مكتبة_مين_بيانات_تزامن_اب_شغّل` | `rabbitmq_json_sender.main.DataSyncApp.run` | دالة |
| `مكتبة_مين_بيانات_تزامن_اب_كلينوب` | `rabbitmq_json_sender.main.DataSyncApp.cleanup` | دالة |
| `مكتبة_مين_مين` | `rabbitmq_json_sender.main.main` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_1_باسيك_وساج` | `rabbitmq_json_sender.usage_examples.example_1_basic_usage` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_2_فروم_ينف_ملف` | `rabbitmq_json_sender.usage_examples.example_2_from_env_file` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_3_سيمبل_فونكتيون` | `rabbitmq_json_sender.usage_examples.example_3_simple_function` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_4_فاليداتيون_اند_خطأ_هاندلينج` | `rabbitmq_json_sender.usage_examples.example_4_validation_and_error_handling` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_5_باتش_بروسيسينج` | `rabbitmq_json_sender.usage_examples.example_5_batch_processing` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_6_ينتيجراتيون_ين_ابليكاتيون` | `rabbitmq_json_sender.usage_examples.example_6_integration_in_application` | دالة |
| `مكتبة_وساج_يكسامبليس_يكسامبل_7_خطأ_ريكوفيري` | `rabbitmq_json_sender.usage_examples.example_7_error_recovery` | دالة |
| `مكتبة_ونيفيرسال_ترانسفورم_ترانسفورم_باتش` | `rabbitmq_json_sender.universal_transform.transform_batch` | دالة |
| `مكتبة_ونيفيرسال_ترانسفورم_ترانسفورم_كومباني` | `rabbitmq_json_sender.universal_transform.transform_company` | دالة |
| `مكتبة_ونيفيرسال_ترانسفورم_ونيفيرسال_ترانسفورمير` | `rabbitmq_json_sender.universal_transform.UniversalTransformer` | دالة |
| `مكتبة_ونيفيرسال_ترانسفورم_ونيفيرسال_ترانسفورمير_ترانسفورم_باتش` | `rabbitmq_json_sender.universal_transform.UniversalTransformer.transform_batch` | دالة |
| `مكتبة_ونيفيرسال_ترانسفورم_ونيفيرسال_ترانسفورمير_ترانسفورم_ريكورد` | `rabbitmq_json_sender.universal_transform.UniversalTransformer.transform_record` | دالة |
| `مكتبة_إعداد_BATCH_SIZE` | `rabbitmq_json_sender.config.BATCH_SIZE` | ثابت |
| `مكتبة_إعداد_FIELD_مابينج_إعداد_PATH` | `rabbitmq_json_sender.config.FIELD_MAPPING_CONFIG_PATH` | ثابت |
| `مكتبة_إعداد_MAX_ريتريس` | `rabbitmq_json_sender.config.MAX_RETRIES` | ثابت |
| `مكتبة_إعداد_بروسيس_LIMIT` | `rabbitmq_json_sender.config.PROCESS_LIMIT` | ثابت |
| `مكتبة_إعداد_رابيتمق_HOST` | `rabbitmq_json_sender.config.RABBITMQ_HOST` | ثابت |
| `مكتبة_إعداد_رابيتمق_PORT` | `rabbitmq_json_sender.config.RABBITMQ_PORT` | ثابت |
| `مكتبة_إعداد_رابيتمق_QUEUE` | `rabbitmq_json_sender.config.RABBITMQ_QUEUE` | ثابت |
| `مكتبة_إعداد_رابيتمق_USER` | `rabbitmq_json_sender.config.RABBITMQ_USER` | ثابت |
| `مكتبة_إعداد_رابيتمق_باسورد` | `rabbitmq_json_sender.config.RABBITMQ_PASSWORD` | ثابت |
| `مكتبة_إعداد_رابيتمق_راوتينج_KEY` | `rabbitmq_json_sender.config.RABBITMQ_ROUTING_KEY` | ثابت |
| `مكتبة_إعداد_رابيتمق_يكستشانج` | `rabbitmq_json_sender.config.RABBITMQ_EXCHANGE` | ثابت |
| `مكتبة_إعداد_رابيتمق_يكستشانج_TYPE` | `rabbitmq_json_sender.config.RABBITMQ_EXCHANGE_TYPE` | ثابت |
| `مكتبة_إعداد_كليكهاوس_HOST` | `rabbitmq_json_sender.config.CLICKHOUSE_HOST` | ثابت |
| `مكتبة_إعداد_كليكهاوس_PORT` | `rabbitmq_json_sender.config.CLICKHOUSE_PORT` | ثابت |
| `مكتبة_إعداد_كليكهاوس_TABLE` | `rabbitmq_json_sender.config.CLICKHOUSE_TABLE` | ثابت |
| `مكتبة_إعداد_كليكهاوس_USER` | `rabbitmq_json_sender.config.CLICKHOUSE_USER` | ثابت |
| `مكتبة_إعداد_كليكهاوس_باسورد` | `rabbitmq_json_sender.config.CLICKHOUSE_PASSWORD` | ثابت |
| `مكتبة_إعداد_كليكهاوس_داتاباس` | `rabbitmq_json_sender.config.CLICKHOUSE_DATABASE` | ثابت |
