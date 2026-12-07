"""مولّد تلقائياً — مكتبة minari لـ APL.

مكتبة minari للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minari، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINARI_FUNCS = {
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_بيانات_كوليكتور": "minari.data_collector.data_collector.DataCollector",
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_بيانات_كوليكتور_أضف_إلى_داتاسيت": "minari.data_collector.data_collector.DataCollector.add_to_dataset",
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_بيانات_كوليكتور_أغلق": "minari.data_collector.data_collector.DataCollector.close",
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_بيانات_كوليكتور_إنشاء_داتاسيت": "minari.data_collector.data_collector.DataCollector.create_dataset",
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_بيانات_كوليكتور_ريسيت": "minari.data_collector.data_collector.DataCollector.reset",
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_بيانات_كوليكتور_ستيب": "minari.data_collector.data_collector.DataCollector.step",
    "ميناري_بيانات_كوليكتور_كالباكس_ستيب_رد_نداء_ستيب_بيانات_رد_نداء": "minari.data_collector.callbacks.step_callback.StepDataCallback",
    "ميناري_بيانات_كوليكتور_كالباكس_يبيسود_ميتاداتا_يبيسود_ميتاداتا_رد_نداء": "minari.data_collector.callbacks.episode_metadata.EpisodeMetadataCallback",
    "ميناري_بيانات_كوليكتور_يبيسود_بوفير_يبيسود_بوفير": "minari.data_collector.episode_buffer.EpisodeBuffer",
    "ميناري_بيانات_كوليكتور_يبيسود_بوفير_يبيسود_بوفير_أضف_ستيب_بيانات": "minari.data_collector.episode_buffer.EpisodeBuffer.add_step_data",
    "ميناري_داتاسيت_ستيب_بيانات_ستيب_بيانات": "minari.dataset.step_data.StepData",
    "ميناري_داتاسيت_ميناري_داتاسيت_بارس_داتاسيت_يد": "minari.dataset.minari_dataset.parse_dataset_id",
    "ميناري_داتاسيت_ميناري_داتاسيت_جين_داتاسيت_يد": "minari.dataset.minari_dataset.gen_dataset_id",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت": "minari.dataset.minari_dataset.MinariDataset",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_حدّث_داتاسيت_فروم_بوفير": "minari.dataset.minari_dataset.MinariDataset.update_dataset_from_buffer",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_ريكوفير_ينفيرونمينت": "minari.dataset.minari_dataset.MinariDataset.recover_environment",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_سبيك": "minari.dataset.minari_dataset.MinariDatasetSpec",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_صفّي_يبيسوديس": "minari.dataset.minari_dataset.MinariDataset.filter_episodes",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_ضبط_سيد": "minari.dataset.minari_dataset.MinariDataset.set_seed",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_عينة_يبيسوديس": "minari.dataset.minari_dataset.MinariDataset.sample_episodes",
    "ميناري_داتاسيت_ميناري_داتاسيت_ميناري_داتاسيت_كرر_يبيسوديس": "minari.dataset.minari_dataset.MinariDataset.iterate_episodes",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج": "minari.dataset.minari_storage.MinariStorage",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_ابلي": "minari.dataset.minari_storage.MinariStorage.apply",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_اقرأ": "minari.dataset.minari_storage.MinariStorage.read",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_اقرأ_راو_ميتاداتا": "minari.dataset.minari_storage.MinariStorage.read_raw_metadata",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_جديد": "minari.dataset.minari_storage.MinariStorage.new",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_جلب_حجم": "minari.dataset.minari_storage.MinariStorage.get_size",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_جلب_يبيسود_ميتاداتا": "minari.dataset.minari_storage.MinariStorage.get_episode_metadata",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_جلب_يبيسوديس": "minari.dataset.minari_storage.MinariStorage.get_episodes",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_حدّث_فروم_ستوراج": "minari.dataset.minari_storage.MinariStorage.update_from_storage",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_حدّث_ميتاداتا": "minari.dataset.minari_storage.MinariStorage.update_metadata",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_حدّث_يبيسود_ميتاداتا": "minari.dataset.minari_storage.MinariStorage.update_episode_metadata",
    "ميناري_داتاسيت_ميناري_ستوراج_ميناري_ستوراج_حدّث_يبيسوديس": "minari.dataset.minari_storage.MinariStorage.update_episodes",
    "ميناري_داتاسيت_ميناري_ستوراج_هل_يماج_سباك": "minari.dataset.minari_storage.is_image_space",
    "ميناري_داتاسيت_يبيسود_بيانات_يبيسود_بيانات": "minari.dataset.episode_data.EpisodeData",
    "ميناري_ستوراج_داتاسيتس_روت_دير_جلب_داتاسيت_مسار": "minari.storage.datasets_root_dir.get_dataset_path",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج": "minari.storage.remotes.gcp.GCPStorage",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_جلب_داتاسيت_ميتاداتا": "minari.storage.remotes.gcp.GCPStorage.get_dataset_metadata",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_دونلود_داتاسيت": "minari.storage.remotes.gcp.GCPStorage.download_dataset",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_دونلود_ناميسباك_ميتاداتا": "minari.storage.remotes.gcp.GCPStorage.download_namespace_metadata",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_قائمة_داتاسيتس": "minari.storage.remotes.gcp.GCPStorage.list_datasets",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_قائمة_ناميسباسيس": "minari.storage.remotes.gcp.GCPStorage.list_namespaces",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_وبلود_داتاسيت": "minari.storage.remotes.gcp.GCPStorage.upload_dataset",
    "ميناري_ستوراج_ريموتيس_جكب_GCP_ستوراج_وبلود_ناميسباك": "minari.storage.remotes.gcp.GCPStorage.upload_namespace",
    "ميناري_ستوراج_ريموتيس_جلب_جكبس": "minari.storage.remotes.get_gcps",
    "ميناري_ستوراج_ريموتيس_جلب_كلاود_ستوراج": "minari.storage.remotes.get_cloud_storage",
    "ميناري_ستوراج_ريموتيس_جلب_هفس": "minari.storage.remotes.get_hfs",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج": "minari.storage.remotes.cloud_storage.CloudStorage",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_جلب_داتاسيت_ميتاداتا": "minari.storage.remotes.cloud_storage.CloudStorage.get_dataset_metadata",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_دونلود_داتاسيت": "minari.storage.remotes.cloud_storage.CloudStorage.download_dataset",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_دونلود_ناميسباك_ميتاداتا": "minari.storage.remotes.cloud_storage.CloudStorage.download_namespace_metadata",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_قائمة_داتاسيتس": "minari.storage.remotes.cloud_storage.CloudStorage.list_datasets",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_قائمة_ناميسباسيس": "minari.storage.remotes.cloud_storage.CloudStorage.list_namespaces",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_وبلود_داتاسيت": "minari.storage.remotes.cloud_storage.CloudStorage.upload_dataset",
    "ميناري_ستوراج_ريموتيس_كلاود_ستوراج_كلاود_ستوراج_وبلود_ناميسباك": "minari.storage.remotes.cloud_storage.CloudStorage.upload_namespace",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج": "minari.storage.remotes.huggingface.HuggingFaceStorage",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_جلب_داتاسيت_ميتاداتا": "minari.storage.remotes.huggingface.HuggingFaceStorage.get_dataset_metadata",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_دونلود_داتاسيت": "minari.storage.remotes.huggingface.HuggingFaceStorage.download_dataset",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_دونلود_ناميسباك_ميتاداتا": "minari.storage.remotes.huggingface.HuggingFaceStorage.download_namespace_metadata",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_قائمة_داتاسيتس": "minari.storage.remotes.huggingface.HuggingFaceStorage.list_datasets",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_قائمة_ناميسباسيس": "minari.storage.remotes.huggingface.HuggingFaceStorage.list_namespaces",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_وبلود_داتاسيت": "minari.storage.remotes.huggingface.HuggingFaceStorage.upload_dataset",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_هوجينج_فاك_ستوراج_وبلود_ناميسباك": "minari.storage.remotes.huggingface.HuggingFaceStorage.upload_namespace",
    "ميناري_ستوراج_لوكال_احذف_داتاسيت": "minari.storage.local.delete_dataset",
    "ميناري_ستوراج_لوكال_حمّل_داتاسيت": "minari.storage.local.load_dataset",
    "ميناري_ستوراج_لوكال_داتاسيت_يد_رتّب_مفتاح": "minari.storage.local.dataset_id_sort_key",
    "ميناري_ستوراج_لوكال_قائمة_لوكال_داتاسيتس": "minari.storage.local.list_local_datasets",
    "ميناري_ستوراج_لوكال_قائمة_نون_هيدين_ديرس": "minari.storage.local.list_non_hidden_dirs",
    "ميناري_ستوراج_هوستينج_دونلود_داتاسيت": "minari.storage.hosting.download_dataset",
    "ميناري_ستوراج_هوستينج_قائمة_ريموت_داتاسيتس": "minari.storage.hosting.list_remote_datasets",
    "ميناري_ستوراج_هوستينج_وبلود_داتاسيت": "minari.storage.hosting.upload_dataset",
    "ميناري_سيرياليزاتيون_سيرياليز_سباك": "minari.serialization.serialize_space",
    "ميناري_سيرياليزاتيون_نوع_قيمة_ديسباتش": "minari.serialization.type_value_dispatch",
    "ميناري_سيرياليزاتيون_نوع_قيمة_ديسباتش_ريجيستير": "minari.serialization.type_value_dispatch.register",
    "ميناري_كلي_احذف": "minari.cli.delete",
    "ميناري_كلي_تابل_تري": "minari.cli.TableTree",
    "ميناري_كلي_تابل_تري_إلى_رو": "minari.cli.TableTree.to_row",
    "ميناري_كلي_تابل_تري_برينت_حجم": "minari.cli.TableTree.print_size",
    "ميناري_كلي_تابل_تري_برينت_نوم": "minari.cli.TableTree.print_num",
    "ميناري_كلي_تابل_تري_حدّث": "minari.cli.TableTree.update",
    "ميناري_كلي_دونلود": "minari.cli.download",
    "ميناري_كلي_شو": "minari.cli.show",
    "ميناري_كلي_قائمة_كمد": "minari.cli.list_cmd",
    "ميناري_كلي_كومبين": "minari.cli.combine",
    "ميناري_كلي_كومون": "minari.cli.common",
    "ميناري_كلي_وبلود": "minari.cli.upload",
    "ميناري_ناميسباك_إنشاء_ناميسباك": "minari.namespace.create_namespace",
    "ميناري_ناميسباك_احذف_ناميسباك": "minari.namespace.delete_namespace",
    "ميناري_ناميسباك_جلب_ناميسباك_ميتاداتا": "minari.namespace.get_namespace_metadata",
    "ميناري_ناميسباك_حدّث_ناميسباك_ميتاداتا": "minari.namespace.update_namespace_metadata",
    "ميناري_ناميسباك_دونلود_ناميسباك_ميتاداتا": "minari.namespace.download_namespace_metadata",
    "ميناري_ناميسباك_فاليدات_ناميسباك": "minari.namespace.validate_namespace",
    "ميناري_ناميسباك_قائمة_ريموت_ناميسباسيس": "minari.namespace.list_remote_namespaces",
    "ميناري_ناميسباك_قائمة_لوكال_ناميسباسيس": "minari.namespace.list_local_namespaces",
    "ميناري_ناميسباك_ناميسباك_هيرارتشي": "minari.namespace.namespace_hierarchy",
    "ميناري_ناميسباك_وبلود_ناميسباك": "minari.namespace.upload_namespace",
    "ميناري_وتيلس_إنشاء_داتاسيت_فروم_بوفيرس": "minari.utils.create_dataset_from_buffers",
    "ميناري_وتيلس_جلب_داتاسيت_سبيك_قاموس": "minari.utils.get_dataset_spec_dict",
    "ميناري_وتيلس_جلب_متوسط_ريفيرينك_سكور": "minari.utils.get_average_reference_score",
    "ميناري_وتيلس_جلب_نورماليزيد_سكور": "minari.utils.get_normalized_score",
    "ميناري_وتيلس_جلب_ينف_سبيك_قاموس": "minari.utils.get_env_spec_dict",
    "ميناري_وتيلس_عشوائي_بوليسي": "minari.utils.RandomPolicy",
    "ميناري_وتيلس_فاليدات_داتاسيتس_إلى_كومبين": "minari.utils.validate_datasets_to_combine",
    "ميناري_وتيلس_قسّم_داتاسيت": "minari.utils.split_dataset",
    "ميناري_وتيلس_كومبين_داتاسيتس": "minari.utils.combine_datasets",
}

MINARI_CONSTS = {
    "ميناري_بيانات_كوليكتور_بيانات_كوليكتور_اوتوسيد_BIT_SIZE": "minari.data_collector.data_collector.AUTOSEED_BIT_SIZE",
    "ميناري_داتاسيت_ميناري_داتاسيت_داتاسيت_NAME_RE": "minari.dataset.minari_dataset.DATASET_NAME_RE",
    "ميناري_داتاسيت_ميناري_داتاسيت_فيرسيون_RE": "minari.dataset.minari_dataset.VERSION_RE",
    "ميناري_داتاسيت_ميناري_داتاسيت_ناميسباك_RE": "minari.dataset.minari_dataset.NAMESPACE_RE",
    "ميناري_داتاسيت_ميناري_ستوراج_ميتاداتا_FILE_NAME": "minari.dataset.minari_storage.METADATA_FILE_NAME",
    "ميناري_ستوراج_ريموتيس_افتراضي_ريموت": "minari.storage.remotes.DEFAULT_REMOTE",
    "ميناري_ستوراج_ريموتيس_جكب_ميتاداتا_FILE_NAME": "minari.storage.remotes.gcp.METADATA_FILE_NAME",
    "ميناري_ستوراج_ريموتيس_هوجينجفاك_ميتاداتا_FILE_NAME": "minari.storage.remotes.huggingface.METADATA_FILE_NAME",
    "ميناري_كلي_افتراضي_ريموت": "minari.cli.DEFAULT_REMOTE",
    "ميناري_ناميسباك_ناميسباك_ميتاداتا_فيلينام": "minari.namespace.NAMESPACE_METADATA_FILENAME",
}

IMPORT_MODULES = ['minari', 'minari.cli', 'minari.data_collector.callbacks.episode_metadata', 'minari.data_collector.callbacks.step_callback', 'minari.data_collector.data_collector', 'minari.data_collector.episode_buffer', 'minari.dataset.episode_data', 'minari.dataset.minari_dataset', 'minari.dataset.minari_storage', 'minari.dataset.step_data', 'minari.namespace', 'minari.serialization', 'minari.storage.datasets_root_dir', 'minari.storage.hosting', 'minari.storage.local', 'minari.storage.remotes', 'minari.storage.remotes.cloud_storage', 'minari.storage.remotes.gcp', 'minari.storage.remotes.huggingface', 'minari.utils']
IMPORT_CHECK = r"(?<![\w.])(?:minari)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINARI_HELP = [
    "# minari - مكتبة minari للغة APL",
]

_MINARI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minari_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINARI_CONSTS:
        return MINARI_CONSTS[word]
    if word in MINARI_FUNCS:
        return MINARI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINARI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINARI_TOKEN.sub(_minari_replace, text)
