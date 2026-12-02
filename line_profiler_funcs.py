"""مولّد تلقائياً — مكتبة line_profiler لـ APL.

قياس أداء الأسطر.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية line_profiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINE_PROFILER_FUNCS = {
    "لاين_بروفايلر_اوتوبروفيل_است_بروفيل_ترانسفورمير_است_إنشاء_بروفيل_نود": "line_profiler.autoprofile.ast_profile_transformer.ast_create_profile_node",
    "لاين_بروفايلر_اوتوبروفيل_است_بروفيل_ترانسفورمير_است_بروفيل_ترانسفورمير": "line_profiler.autoprofile.ast_profile_transformer.AstProfileTransformer",
    "لاين_بروفايلر_اوتوبروفيل_است_بروفيل_ترانسفورمير_است_بروفيل_ترانسفورمير_فيسيت_اسينك_فونكتيون_ديف": "line_profiler.autoprofile.ast_profile_transformer.AstProfileTransformer.visit_AsyncFunctionDef",
    "لاين_بروفايلر_اوتوبروفيل_است_بروفيل_ترانسفورمير_است_بروفيل_ترانسفورمير_فيسيت_يمبورت": "line_profiler.autoprofile.ast_profile_transformer.AstProfileTransformer.visit_Import",
    "لاين_بروفايلر_اوتوبروفيل_است_بروفيل_ترانسفورمير_است_بروفيل_ترانسفورمير_فيسيت_يمبورت_فروم": "line_profiler.autoprofile.ast_profile_transformer.AstProfileTransformer.visit_ImportFrom",
    "لاين_بروفايلر_اوتوبروفيل_است_تري_بروفيلير_است_تري_بروفيلير": "line_profiler.autoprofile.ast_tree_profiler.AstTreeProfiler",
    "لاين_بروفايلر_اوتوبروفيل_است_تري_بروفيلير_است_تري_بروفيلير_بروفيل": "line_profiler.autoprofile.ast_tree_profiler.AstTreeProfiler.profile",
    "لاين_بروفايلر_اوتوبروفيل_اوتوبروفيل_شغّل": "line_profiler.autoprofile.autoprofile.run",
    "لاين_بروفايلر_اوتوبروفيل_بروفمود_يكستراكتور_بروفمود_يكستراكتور": "line_profiler.autoprofile.profmod_extractor.ProfmodExtractor",
    "لاين_بروفايلر_اوتوبروفيل_بروفمود_يكستراكتور_بروفمود_يكستراكتور_شغّل": "line_profiler.autoprofile.profmod_extractor.ProfmodExtractor.run",
    "لاين_بروفايلر_اوتوبروفيل_بروفمود_يكستراكتور_بروفمود_يكستراكتور_يكستراكت_كل": "line_profiler.autoprofile.profmod_extractor.ProfmodExtractor.extract_all",
    "لاين_بروفايلر_اوتوبروفيل_سطر_بروفيلير_وتيلس_أضف_يمبورتيد_فونكتيون_ور_مودول": "line_profiler.autoprofile.line_profiler_utils.add_imported_function_or_module",
    "لاين_بروفايلر_اوتوبروفيل_شغّل_مودول_است_تري_مودول_بروفيلير": "line_profiler.autoprofile.run_module.AstTreeModuleProfiler",
    "لاين_بروفايلر_اوتوبروفيل_شغّل_مودول_جلب_مودول_فروم_يمبورتفروم": "line_profiler.autoprofile.run_module.get_module_from_importfrom",
    "لاين_بروفايلر_اوتوبروفيل_شغّل_مودول_يمبورت_فروم_ترانسفورمير": "line_profiler.autoprofile.run_module.ImportFromTransformer",
    "لاين_بروفايلر_اوتوبروفيل_شغّل_مودول_يمبورت_فروم_ترانسفورمير_فيسيت_يمبورت_فروم": "line_profiler.autoprofile.run_module.ImportFromTransformer.visit_ImportFrom",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_باكاج_مودباثس": "line_profiler.autoprofile.util_static.package_modpaths",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_قسّم_مودباث": "line_profiler.autoprofile.util_static.split_modpath",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_مودباث_إلى_مودنام": "line_profiler.autoprofile.util_static.modpath_to_modname",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_مودنام_إلى_مودباث": "line_profiler.autoprofile.util_static.modname_to_modpath",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_نورماليز_مودباث": "line_profiler.autoprofile.util_static.normalize_modpath",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_اكتب_يجير_يمبورت_مودول": "line_profiler.autoprofile.eager_preimports.write_eager_import_module",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_بروبوس_ناميس": "line_profiler.autoprofile.eager_preimports.propose_names",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_جلب_يكسبريسيون": "line_profiler.autoprofile.eager_preimports.get_expression",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_ريسولف_بروفيلينج_تارجيتس": "line_profiler.autoprofile.eager_preimports.resolve_profiling_targets",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_ريسولفيد_نتيجة": "line_profiler.autoprofile.eager_preimports.ResolvedResult",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_ستريب": "line_profiler.autoprofile.eager_preimports.strip",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_قسّم_دوتيد_مسار": "line_profiler.autoprofile.eager_preimports.split_dotted_path",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_لوديد_اسم_فيندير": "line_profiler.autoprofile.eager_preimports.LoadedNameFinder",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_لوديد_اسم_فيندير_جد": "line_profiler.autoprofile.eager_preimports.LoadedNameFinder.find",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_لوديد_اسم_فيندير_فيسيت_اسم": "line_profiler.autoprofile.eager_preimports.LoadedNameFinder.visit_Name",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_لوديد_اسم_فيندير_فيسيت_اسينك_فونكتيون_ديف": "line_profiler.autoprofile.eager_preimports.LoadedNameFinder.visit_AsyncFunctionDef",
    "لاين_بروفايلر_اوتوبروفيل_يجير_بريمبورتس_يس_دوتيد_مسار": "line_profiler.autoprofile.eager_preimports.is_dotted_path",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين": "line_profiler.profiler_mixin.ByCountProfilerMixin",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_جلب_ونديرلينج_فونكتيونس": "line_profiler.profiler_mixin.ByCountProfilerMixin.get_underlying_functions",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_ديسابل_حسب_عدد": "line_profiler.profiler_mixin.ByCountProfilerMixin.disable_by_count",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_رونكال": "line_profiler.profiler_mixin.ByCountProfilerMixin.runcall",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_رونكتكس": "line_profiler.profiler_mixin.ByCountProfilerMixin.runctx",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_شغّل": "line_profiler.profiler_mixin.ByCountProfilerMixin.run",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_اسينك_جينيراتور": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_async_generator",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_بارتيال": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_partial",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_باوندميثود": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_boundmethod",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_بروبيرتي": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_property",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_جينيراتور": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_generator",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_فونكتيون": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_function",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_كالابل": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_callable",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_كلاس": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_class",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_كلاسميثود": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_classmethod",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_كوراوتين": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_coroutine",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_وراب_مخزّن_بروبيرتي": "line_profiler.profiler_mixin.ByCountProfilerMixin.wrap_cached_property",
    "لاين_بروفايلر_بروفيلير_ميكسين_حسب_عدد_بروفيلير_ميكسين_ينابل_حسب_عدد": "line_profiler.profiler_mixin.ByCountProfilerMixin.enable_by_count",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_بارتيال": "line_profiler.profiler_mixin.is_partial",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_بارتيالميثود": "line_profiler.profiler_mixin.is_partialmethod",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_باوندميثود": "line_profiler.profiler_mixin.is_boundmethod",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_بروبيرتي": "line_profiler.profiler_mixin.is_property",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_ستاتيكميثود": "line_profiler.profiler_mixin.is_staticmethod",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_سيثون_كالابل": "line_profiler.profiler_mixin.is_cython_callable",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_ك_ليفيل_كالابل": "line_profiler.profiler_mixin.is_c_level_callable",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_كلاسميثود": "line_profiler.profiler_mixin.is_classmethod",
    "لاين_بروفايلر_بروفيلير_ميكسين_يس_مخزّن_بروبيرتي": "line_profiler.profiler_mixin.is_cached_property",
    "لاين_بروفايلر_تومل_إعداد_إعداد_ساورك": "line_profiler.toml_config.ConfigSource",
    "لاين_بروفايلر_تومل_إعداد_إعداد_ساورك_انسخ": "line_profiler.toml_config.ConfigSource.copy",
    "لاين_بروفايلر_تومل_إعداد_إعداد_ساورك_جلب_سوبكونفيج": "line_profiler.toml_config.ConfigSource.get_subconfig",
    "لاين_بروفايلر_تومل_إعداد_إعداد_ساورك_فروم_إعداد": "line_profiler.toml_config.ConfigSource.from_config",
    "لاين_بروفايلر_تومل_إعداد_إعداد_ساورك_فروم_افتراضي": "line_profiler.toml_config.ConfigSource.from_default",
    "لاين_بروفايلر_تومل_إعداد_جد_اند_اقرأ_إعداد_ملف": "line_profiler.toml_config.find_and_read_config_file",
    "لاين_بروفايلر_تومل_إعداد_جلب_سوبتابل": "line_profiler.toml_config.get_subtable",
    "لاين_بروفايلر_تومل_إعداد_جلب_هيديرس": "line_profiler.toml_config.get_headers",
    "لاين_بروفايلر_سطر_بروفيلير_جلب_كود_بلوك": "line_profiler.line_profiler.get_code_block",
    "لاين_بروفايلر_سطر_بروفيلير_حمّل_يبيثون_يكستينسيون": "line_profiler.line_profiler.load_ipython_extension",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_إحصاءات": "line_profiler.line_profiler.LineStats",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_إحصاءات_إلى_ملف": "line_profiler.line_profiler.LineStats.to_file",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_إحصاءات_برينت": "line_profiler.line_profiler.LineStats.print",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_إحصاءات_فروم_إحصاءات_وبجيكتس": "line_profiler.line_profiler.LineStats.from_stats_objects",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_إحصاءات_فروم_فيليس": "line_profiler.line_profiler.LineStats.from_files",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير": "line_profiler.line_profiler.LineProfiler",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_أضف_كالابل": "line_profiler.line_profiler.LineProfiler.add_callable",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_أضف_كلاس": "line_profiler.line_profiler.LineProfiler.add_class",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_أضف_مودول": "line_profiler.line_profiler.LineProfiler.add_module",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_برينت_إحصاءات": "line_profiler.line_profiler.LineProfiler.print_stats",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_جلب_إحصاءات": "line_profiler.line_profiler.LineProfiler.get_stats",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_فرّغ_إحصاءات": "line_profiler.line_profiler.LineProfiler.dump_stats",
    "لاين_بروفايلر_سطر_بروفيلير_سطر_بروفيلير_وراب_كالابل": "line_profiler.line_profiler.LineProfiler.wrap_callable",
    "لاين_بروفايلر_سطر_بروفيلير_شو_فونك": "line_profiler.line_profiler.show_func",
    "لاين_بروفايلر_سطر_بروفيلير_شو_نص": "line_profiler.line_profiler.show_text",
    "لاين_بروفايلر_سطر_بروفيلير_مين": "line_profiler.line_profiler.main",
    "لاين_بروفايلر_سطر_بروفيلير_وتيلس_ريستور": "line_profiler.line_profiler_utils.restore",
    "لاين_بروفايلر_سطر_بروفيلير_وتيلس_ريستور_تسلسل": "line_profiler.line_profiler_utils.restore.sequence",
    "لاين_بروفايلر_سطر_بروفيلير_وتيلس_ريستور_مابينج": "line_profiler.line_profiler_utils.restore.mapping",
    "لاين_بروفايلر_سطر_بروفيلير_وتيلس_ريستور_ينستانك_قاموس": "line_profiler.line_profiler_utils.restore.instance_dict",
    "لاين_بروفايلر_سطر_بروفيلير_وتيلس_نص_ينوم": "line_profiler.line_profiler_utils.StringEnum",
    "لاين_بروفايلر_سطر_بروفيلير_يس_جينيراتيد_كود": "line_profiler.line_profiler.is_generated_code",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي": "line_profiler.scoping_policy.ScopingPolicy",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_إلى_بوليسيس": "line_profiler.scoping_policy.ScopingPolicy.to_policies",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_جلب_صفّي": "line_profiler.scoping_policy.ScopingPolicy.get_filter",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_قاموس": "line_profiler.scoping_policy.ScopingPolicyDict",
    "لاين_بروفايلر_كلي_وتيلس_أضف_ارجومينت": "line_profiler.cli_utils.add_argument",
    "لاين_بروفايلر_كلي_وتيلس_بوسيتيف_عشري": "line_profiler.cli_utils.positive_float",
    "لاين_بروفايلر_كلي_وتيلس_بولين": "line_profiler.cli_utils.boolean",
    "لاين_بروفايلر_كلي_وتيلس_جلب_بيثون_يكسيكوتابل": "line_profiler.cli_utils.get_python_executable",
    "لاين_بروفايلر_كلي_وتيلس_جلب_كلي_إعداد": "line_profiler.cli_utils.get_cli_config",
    "لاين_بروفايلر_كلي_وتيلس_شورت_نص_مسار": "line_profiler.cli_utils.short_string_path",
    "لاين_بروفايلر_يبيثون_يكستينسيون_سطر_بروفيلير_ماجيكس": "line_profiler.ipython_extension.LineProfilerMagics",
    "لاين_بروفايلر_يبيثون_يكستينسيون_سطر_بروفيلير_ماجيكس_لبرون": "line_profiler.ipython_extension.LineProfilerMagics.lprun",
    "لاين_بروفايلر_يبيثون_يكستينسيون_سطر_بروفيلير_ماجيكس_لبرون_كل": "line_profiler.ipython_extension.LineProfilerMagics.lprun_all",
    "لاين_بروفايلر_يكسبليسيت_بروفيلير_جلوبال_بروفيلير": "line_profiler.explicit_profiler.GlobalProfiler",
    "لاين_بروفايلر_يكسبليسيت_بروفيلير_جلوبال_بروفيلير_ديسابل": "line_profiler.explicit_profiler.GlobalProfiler.disable",
    "لاين_بروفايلر_يكسبليسيت_بروفيلير_جلوبال_بروفيلير_شو": "line_profiler.explicit_profiler.GlobalProfiler.show",
    "لاين_بروفايلر_يكسبليسيت_بروفيلير_جلوبال_بروفيلير_ينابل": "line_profiler.explicit_profiler.GlobalProfiler.enable",
    "لاين_بروفايلر_يكسبليسيت_بروفيلير_يس_مب_بوتستراب": "line_profiler.explicit_profiler.is_mp_bootstrap",
}

LINE_PROFILER_CONSTS = {
    "لاين_بروفايلر_اوتوبروفيل_اوتوبروفيل_بروفيلير_لوكالس_NAME": "line_profiler.autoprofile.autoprofile.PROFILER_LOCALS_NAME",
    "لاين_بروفايلر_اوتوبروفيل_سطر_بروفيلير_وتيلس_TYPE_تشيكينج": "line_profiler.autoprofile.line_profiler_utils.TYPE_CHECKING",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_IS_PY_GE_308": "line_profiler.autoprofile.util_static.IS_PY_GE_308",
    "لاين_بروفايلر_اوتوبروفيل_وتيل_ستاتيك_IS_PY_LT_314": "line_profiler.autoprofile.util_static.IS_PY_LT_314",
    "لاين_بروفايلر_بروفيلير_ميكسين_TYPE_تشيكينج": "line_profiler.profiler_mixin.TYPE_CHECKING",
    "لاين_بروفايلر_تومل_إعداد_ENV_VAR": "line_profiler.toml_config.ENV_VAR",
    "لاين_بروفايلر_سطر_بروفيلير_TYPE_تشيكينج": "line_profiler.line_profiler.TYPE_CHECKING",
    "لاين_بروفايلر_سطر_بروفيلير_وتيلس_TYPE_تشيكينج": "line_profiler.line_profiler_utils.TYPE_CHECKING",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_EXACT": "line_profiler.scoping_policy.ScopingPolicy.EXACT",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_NONE": "line_profiler.scoping_policy.ScopingPolicy.NONE",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_تشيلدرين": "line_profiler.scoping_policy.ScopingPolicy.CHILDREN",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_ديسيندانتس": "line_profiler.scoping_policy.ScopingPolicy.DESCENDANTS",
    "لاين_بروفايلر_سكوبينج_بوليسي_سكوبينج_بوليسي_سيبلينجس": "line_profiler.scoping_policy.ScopingPolicy.SIBLINGS",
    "لاين_بروفايلر_يبيثون_يكستينسيون_TYPE_تشيكينج": "line_profiler.ipython_extension.TYPE_CHECKING",
}

IMPORT_MODULES = ['line_profiler', 'line_profiler.autoprofile.ast_profile_transformer', 'line_profiler.autoprofile.ast_tree_profiler', 'line_profiler.autoprofile.autoprofile', 'line_profiler.autoprofile.eager_preimports', 'line_profiler.autoprofile.line_profiler_utils', 'line_profiler.autoprofile.profmod_extractor', 'line_profiler.autoprofile.run_module', 'line_profiler.autoprofile.util_static', 'line_profiler.cli_utils', 'line_profiler.explicit_profiler', 'line_profiler.ipython_extension', 'line_profiler.line_profiler', 'line_profiler.line_profiler_utils', 'line_profiler.profiler_mixin', 'line_profiler.scoping_policy', 'line_profiler.toml_config']
IMPORT_CHECK = r"(?<![\w.])(?:line_profiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINE_PROFILER_HELP = [
    "# line_profiler - قياس أداء الأسطر",
]

_LINE_PROFILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _line_profiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINE_PROFILER_CONSTS:
        return LINE_PROFILER_CONSTS[word]
    if word in LINE_PROFILER_FUNCS:
        return LINE_PROFILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINE_PROFILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINE_PROFILER_TOKEN.sub(_line_profiler_replace, text)
