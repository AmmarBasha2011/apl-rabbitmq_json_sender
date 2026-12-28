"""مولّد تلقائياً — مكتبة rabbitmq_json_sender لـ APL.

مكتبة rabbitmq_json_sender للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rabbitmq_json_sender، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RABBITMQ_JSON_SENDER_FUNCS = {
    "مكتبة_إعداد_حمّل_إعداد": "rabbitmq_json_sender.config.load_config",
    "مكتبة_بيانات_تزامن_ابي_إنشاء_إعداد_فروم_ينف": "rabbitmq_json_sender.data_sync_api.create_config_from_env",
    "مكتبة_بيانات_تزامن_ابي_بيانات_تزامن_API": "rabbitmq_json_sender.data_sync_api.DataSyncAPI",
    "مكتبة_بيانات_تزامن_ابي_بيانات_تزامن_API_تزامن_بيانات": "rabbitmq_json_sender.data_sync_api.DataSyncAPI.sync_data",
    "مكتبة_بيانات_تزامن_ابي_بيانات_تزامن_API_فاليدات_كونفيجوراتيون": "rabbitmq_json_sender.data_sync_api.DataSyncAPI.validate_configuration",
    "مكتبة_بيانات_تزامن_ابي_تزامن_إعداد": "rabbitmq_json_sender.data_sync_api.SyncConfig",
    "مكتبة_بيانات_تزامن_ابي_تزامن_بيانات_سيمبل": "rabbitmq_json_sender.data_sync_api.sync_data_simple",
    "مكتبة_بيانات_تزامن_ابي_تزامن_نتيجة": "rabbitmq_json_sender.data_sync_api.SyncResult",
    "مكتبة_ترانسفورم_ترانسفورم_باتش": "rabbitmq_json_sender.transform.transform_batch",
    "مكتبة_ترانسفورم_ترانسفورم_كومباني": "rabbitmq_json_sender.transform.transform_company",
    "مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت": "rabbitmq_json_sender.rabbitmq_client.RabbitMQClient",
    "مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_أغلق": "rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.close",
    "مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_بوبليش_باتش": "rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.publish_batch",
    "مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_ريكونيكت": "rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.reconnect",
    "مكتبة_رابيتمق_كلينت_رابيت_MQ_كلينت_هل_كونيكتيد": "rabbitmq_json_sender.rabbitmq_client.RabbitMQClient.is_connected",
    "مكتبة_رابيتمق_كلينت_ساف_جسون_دومبس": "rabbitmq_json_sender.rabbitmq_client.safe_json_dumps",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد": "rabbitmq_json_sender.field_mapping.FieldMappingConfig",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_باتش_كولومن": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_batch_column",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_بريماري_مفتاح": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_primary_key",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_بيت_هاندلينج": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_byte_handling",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_تارجيت_فيلد": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_target_field",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_تاريخ_فورمات": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_date_format",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ريكويريد_اوتبوت_فيلدس": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_required_output_fields",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ساورك_تابل": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_source_table",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ساورك_فيلدس": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_source_fields",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_سكيب_ريكورد_كونديتيونس": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_skip_record_conditions",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_فيلد_فاليداتيون": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_field_validation",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_فيلد_مابينج": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_field_mapping",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_فيلد_نوع": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_field_type",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_وردير_حسب": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_order_by",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_جلب_ينكودينج": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.get_encoding",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_ريلود_إعداد": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.reload_config",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_شاولد_احذف_نول_قيم": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.should_remove_null_values",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_شاولد_استثناء_يمبتي_سترينجس": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.should_exclude_empty_strings",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_شاولد_سجل_فاليداتيون_يرورس": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.should_log_validation_errors",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_فاليدات_ريكورد": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.validate_record",
    "مكتبة_فيلد_مابينج_فيلد_مابينج_إعداد_هل_فيلد_ريكويريد": "rabbitmq_json_sender.field_mapping.FieldMappingConfig.is_field_required",
    "مكتبة_كليكهاوس_كلينت_كليك_هاوس_كلينت": "rabbitmq_json_sender.clickhouse_client.ClickHouseClient",
    "مكتبة_كليكهاوس_كلينت_كليك_هاوس_كلينت_جلب_إجمالي_كومبانيس_عدد": "rabbitmq_json_sender.clickhouse_client.ClickHouseClient.get_total_companies_count",
    "مكتبة_كليكهاوس_كلينت_كليك_هاوس_كلينت_فيتش_كومبانيس_باتش": "rabbitmq_json_sender.clickhouse_client.ClickHouseClient.fetch_companies_batch",
    "مكتبة_مين_بارس_ارجومينتس": "rabbitmq_json_sender.main.parse_arguments",
    "مكتبة_مين_بيانات_تزامن_اب": "rabbitmq_json_sender.main.DataSyncApp",
    "مكتبة_مين_بيانات_تزامن_اب_شغّل": "rabbitmq_json_sender.main.DataSyncApp.run",
    "مكتبة_مين_بيانات_تزامن_اب_كلينوب": "rabbitmq_json_sender.main.DataSyncApp.cleanup",
    "مكتبة_مين_مين": "rabbitmq_json_sender.main.main",
    "مكتبة_وساج_يكسامبليس_يكسامبل_1_باسيك_وساج": "rabbitmq_json_sender.usage_examples.example_1_basic_usage",
    "مكتبة_وساج_يكسامبليس_يكسامبل_2_فروم_ينف_ملف": "rabbitmq_json_sender.usage_examples.example_2_from_env_file",
    "مكتبة_وساج_يكسامبليس_يكسامبل_3_سيمبل_فونكتيون": "rabbitmq_json_sender.usage_examples.example_3_simple_function",
    "مكتبة_وساج_يكسامبليس_يكسامبل_4_فاليداتيون_اند_خطأ_هاندلينج": "rabbitmq_json_sender.usage_examples.example_4_validation_and_error_handling",
    "مكتبة_وساج_يكسامبليس_يكسامبل_5_باتش_بروسيسينج": "rabbitmq_json_sender.usage_examples.example_5_batch_processing",
    "مكتبة_وساج_يكسامبليس_يكسامبل_6_ينتيجراتيون_ين_ابليكاتيون": "rabbitmq_json_sender.usage_examples.example_6_integration_in_application",
    "مكتبة_وساج_يكسامبليس_يكسامبل_7_خطأ_ريكوفيري": "rabbitmq_json_sender.usage_examples.example_7_error_recovery",
    "مكتبة_ونيفيرسال_ترانسفورم_ترانسفورم_باتش": "rabbitmq_json_sender.universal_transform.transform_batch",
    "مكتبة_ونيفيرسال_ترانسفورم_ترانسفورم_كومباني": "rabbitmq_json_sender.universal_transform.transform_company",
    "مكتبة_ونيفيرسال_ترانسفورم_ونيفيرسال_ترانسفورمير": "rabbitmq_json_sender.universal_transform.UniversalTransformer",
    "مكتبة_ونيفيرسال_ترانسفورم_ونيفيرسال_ترانسفورمير_ترانسفورم_باتش": "rabbitmq_json_sender.universal_transform.UniversalTransformer.transform_batch",
    "مكتبة_ونيفيرسال_ترانسفورم_ونيفيرسال_ترانسفورمير_ترانسفورم_ريكورد": "rabbitmq_json_sender.universal_transform.UniversalTransformer.transform_record",
}

RABBITMQ_JSON_SENDER_CONSTS = {
    "مكتبة_إعداد_BATCH_SIZE": "rabbitmq_json_sender.config.BATCH_SIZE",
    "مكتبة_إعداد_FIELD_مابينج_إعداد_PATH": "rabbitmq_json_sender.config.FIELD_MAPPING_CONFIG_PATH",
    "مكتبة_إعداد_MAX_ريتريس": "rabbitmq_json_sender.config.MAX_RETRIES",
    "مكتبة_إعداد_بروسيس_LIMIT": "rabbitmq_json_sender.config.PROCESS_LIMIT",
    "مكتبة_إعداد_رابيتمق_HOST": "rabbitmq_json_sender.config.RABBITMQ_HOST",
    "مكتبة_إعداد_رابيتمق_PORT": "rabbitmq_json_sender.config.RABBITMQ_PORT",
    "مكتبة_إعداد_رابيتمق_QUEUE": "rabbitmq_json_sender.config.RABBITMQ_QUEUE",
    "مكتبة_إعداد_رابيتمق_USER": "rabbitmq_json_sender.config.RABBITMQ_USER",
    "مكتبة_إعداد_رابيتمق_باسورد": "rabbitmq_json_sender.config.RABBITMQ_PASSWORD",
    "مكتبة_إعداد_رابيتمق_راوتينج_KEY": "rabbitmq_json_sender.config.RABBITMQ_ROUTING_KEY",
    "مكتبة_إعداد_رابيتمق_يكستشانج": "rabbitmq_json_sender.config.RABBITMQ_EXCHANGE",
    "مكتبة_إعداد_رابيتمق_يكستشانج_TYPE": "rabbitmq_json_sender.config.RABBITMQ_EXCHANGE_TYPE",
    "مكتبة_إعداد_كليكهاوس_HOST": "rabbitmq_json_sender.config.CLICKHOUSE_HOST",
    "مكتبة_إعداد_كليكهاوس_PORT": "rabbitmq_json_sender.config.CLICKHOUSE_PORT",
    "مكتبة_إعداد_كليكهاوس_TABLE": "rabbitmq_json_sender.config.CLICKHOUSE_TABLE",
    "مكتبة_إعداد_كليكهاوس_USER": "rabbitmq_json_sender.config.CLICKHOUSE_USER",
    "مكتبة_إعداد_كليكهاوس_باسورد": "rabbitmq_json_sender.config.CLICKHOUSE_PASSWORD",
    "مكتبة_إعداد_كليكهاوس_داتاباس": "rabbitmq_json_sender.config.CLICKHOUSE_DATABASE",
}

IMPORT_MODULES = ['rabbitmq_json_sender', 'rabbitmq_json_sender.clickhouse_client', 'rabbitmq_json_sender.config', 'rabbitmq_json_sender.data_sync_api', 'rabbitmq_json_sender.field_mapping', 'rabbitmq_json_sender.main', 'rabbitmq_json_sender.rabbitmq_client', 'rabbitmq_json_sender.transform', 'rabbitmq_json_sender.universal_transform']
IMPORT_CHECK = r"(?<![\w.])(?:rabbitmq_json_sender)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RABBITMQ_JSON_SENDER_HELP = [
    "# rabbitmq_json_sender - مكتبة rabbitmq_json_sender للغة APL",
]

_RABBITMQ_JSON_SENDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rabbitmq_json_sender_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RABBITMQ_JSON_SENDER_CONSTS:
        return RABBITMQ_JSON_SENDER_CONSTS[word]
    if word in RABBITMQ_JSON_SENDER_FUNCS:
        return RABBITMQ_JSON_SENDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RABBITMQ_JSON_SENDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RABBITMQ_JSON_SENDER_TOKEN.sub(_rabbitmq_json_sender_replace, text)
