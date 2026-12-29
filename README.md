Last updated: 2026-12-07

# مكتبة devpi_client للغة APL

مكتبة devpi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `devpi`.

## التثبيت

```
عمار مكتبة تحميل devpi_client
```

أو من داخل مشروعك:

```apl
استورد devpi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `devpi`، فلازم تكون متسطبة:

```
pip install devpi-client
```

## الكلمات اللي بتضيفها

**188 عنصراً عربياً** (الدوال: 186، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديفبي_بوش_بارس_تارجيت` | `devpi.push.parse_target` | دالة |
| `ديفبي_بوش_بي_PI_بوش` | `devpi.push.PyPIPush` | دالة |
| `ديفبي_بوش_بي_PI_بوش_يكسيكوت` | `devpi.push.PyPIPush.execute` | دالة |
| `ديفبي_بوش_ديفبي_بوش` | `devpi.push.DevpiPush` | دالة |
| `ديفبي_بوش_ديفبي_بوش_يكسيكوت` | `devpi.push.DevpiPush.execute` | دالة |
| `ديفبي_بوش_مين` | `devpi.push.main` | دالة |
| `ديفبي_بيبيرك_اوث` | `devpi.pypirc.Auth` | دالة |
| `ديفبي_بيبيرك_اوث_جلب_ورل_اوث` | `devpi.pypirc.Auth.get_url_auth` | دالة |
| `ديفبي_جيتجسون_مين` | `devpi.getjson.main` | دالة |
| `ديفبي_جيتجسون_مين_باتشجسون` | `devpi.getjson.main_patchjson` | دالة |
| `ديفبي_ريفريش_مين` | `devpi.refresh.main` | دالة |
| `ديفبي_فهرس_بارس_بوسارجس` | `devpi.index.parse_posargs` | دالة |
| `ديفبي_فهرس_جلب_كيفالويس_فهرس` | `devpi.index.get_keyvalues_index` | دالة |
| `ديفبي_فهرس_فهرس_إنشاء` | `devpi.index.index_create` | دالة |
| `ديفبي_فهرس_فهرس_احذف` | `devpi.index.index_delete` | دالة |
| `ديفبي_فهرس_فهرس_شو` | `devpi.index.index_show` | دالة |
| `ديفبي_فهرس_فهرس_قائمة` | `devpi.index.index_list` | دالة |
| `ديفبي_فهرس_فهرس_موديفي` | `devpi.index.index_modify` | دالة |
| `ديفبي_فهرس_مين` | `devpi.index.main` | دالة |
| `ديفبي_قائمة_احذف_أضف_فورك_علم` | `devpi.list_remove.add_force_flag` | دالة |
| `ديفبي_قائمة_احذف_اوت_بروجيكت` | `devpi.list_remove.out_project` | دالة |
| `ديفبي_قائمة_احذف_اوت_بروجيكت_فيرسيون_فيليس` | `devpi.list_remove.out_project_version_files` | دالة |
| `ديفبي_قائمة_احذف_اوت_فهرس` | `devpi.list_remove.out_index` | دالة |
| `ديفبي_قائمة_احذف_جلب_فيرسيونس_إلى_احذف` | `devpi.list_remove.get_versions_to_delete` | دالة |
| `ديفبي_قائمة_احذف_شو_تيست_ستاتوس` | `devpi.list_remove.show_test_status` | دالة |
| `ديفبي_قائمة_احذف_شو_كوماندس` | `devpi.list_remove.show_commands` | دالة |
| `ديفبي_قائمة_احذف_كونفيرم_احذف` | `devpi.list_remove.confirm_delete` | دالة |
| `ديفبي_قائمة_احذف_كونفيرم_احذف_ملف` | `devpi.list_remove.confirm_delete_file` | دالة |
| `ديفبي_قائمة_احذف_مين_احذف` | `devpi.list_remove.main_remove` | دالة |
| `ديفبي_قائمة_احذف_مين_قائمة` | `devpi.list_remove.main_list` | دالة |
| `ديفبي_لوجين_ديفبيكلينت_جلب_باسورد` | `devpi.login.devpiclient_get_password` | دالة |
| `ديفبي_لوجين_لوجوف` | `devpi.login.logoff` | دالة |
| `ديفبي_لوجين_مين` | `devpi.login.main` | دالة |
| `ديفبي_مين_HTTP_ريبلي` | `devpi.main.HTTPReply` | دالة |
| `ديفبي_مين_HTTP_ريبلي_جسون_جلب` | `devpi.main.HTTPReply.json_get` | دالة |
| `ديفبي_مين_HTTP_ريبلي_جلب_خطأ_ميساج` | `devpi.main.HTTPReply.get_error_message` | دالة |
| `ديفبي_مين_HTTP_ريبلي_هل_جسون` | `devpi.main.HTTPReply.is_json` | دالة |
| `ديفبي_مين_أضف_جينيريك_خيارات` | `devpi.main.add_generic_options` | دالة |
| `ديفبي_مين_أضف_سوبارسيرس` | `devpi.main.add_subparsers` | دالة |
| `ديفبي_مين_احذف` | `devpi.main.remove` | دالة |
| `ديفبي_مين_باتشجسون` | `devpi.main.patchjson` | دالة |
| `ديفبي_مين_بارس_ارجس` | `devpi.main.parse_args` | دالة |
| `ديفبي_مين_بارس_دوكسترينج` | `devpi.main.parse_docstring` | دالة |
| `ديفبي_مين_باسود` | `devpi.main.passwd` | دالة |
| `ديفبي_مين_برينت_فيرسيون` | `devpi.main.print_version` | دالة |
| `ديفبي_مين_بوش` | `devpi.main.push` | دالة |
| `ديفبي_مين_تري_ارجكومبليت` | `devpi.main.try_argcomplete` | دالة |
| `ديفبي_مين_تيست` | `devpi.main.test` | دالة |
| `ديفبي_مين_جلب_بلوجينماناجير` | `devpi.main.get_pluginmanager` | دالة |
| `ديفبي_مين_جيتباسيبارسير` | `devpi.main.getbaseparser` | دالة |
| `ديفبي_مين_جيتجسون` | `devpi.main.getjson` | دالة |
| `ديفبي_مين_ديفبيكلينت_سوبكوماندس` | `devpi.main.devpiclient_subcommands` | دالة |
| `ديفبي_مين_ريفريش` | `devpi.main.refresh` | دالة |
| `ديفبي_مين_ضبط_ديفبي_اوث_هيدير` | `devpi.main.set_devpi_auth_header` | دالة |
| `ديفبي_مين_فهرس` | `devpi.main.index` | دالة |
| `ديفبي_مين_فيريفي_ريبلي_فيرسيون` | `devpi.main.verify_reply_version` | دالة |
| `ديفبي_مين_قائمة` | `devpi.main.list_` | دالة |
| `ديفبي_مين_لوجاوت` | `devpi.main.logout` | دالة |
| `ديفبي_مين_لوجوف` | `devpi.main.logoff` | دالة |
| `ديفبي_مين_لوجين` | `devpi.main.login` | دالة |
| `ديفبي_مين_مي_ارجومينت_بارسير` | `devpi.main.MyArgumentParser` | دالة |
| `ديفبي_مين_مي_ارجومينت_بارسير_خطأ` | `devpi.main.MyArgumentParser.error` | دالة |
| `ديفبي_مين_مين` | `devpi.main.main` | دالة |
| `ديفبي_مين_هوب` | `devpi.main.Hub` | دالة |
| `ديفبي_مين_هوب_أغلق` | `devpi.main.Hub.close` | دالة |
| `ديفبي_مين_هوب_اسك_كونفيرم` | `devpi.main.Hub.ask_confirm` | دالة |
| `ديفبي_مين_هوب_اكتيف_فينف` | `devpi.main.Hub.active_venv` | دالة |
| `ديفبي_مين_هوب_اوت_جسون` | `devpi.main.Hub.out_json` | دالة |
| `ديفبي_مين_هوب_بوبين` | `devpi.main.Hub.popen` | دالة |
| `ديفبي_مين_هوب_بوبين_اوتبوت` | `devpi.main.Hub.popen_output` | دالة |
| `ديفبي_مين_هوب_بوبين_تشيك` | `devpi.main.Hub.popen_check` | دالة |
| `ديفبي_مين_هوب_جلب_كورينت` | `devpi.main.Hub.get_current` | دالة |
| `ديفبي_مين_هوب_جلب_يكسيستينج_ملف` | `devpi.main.Hub.get_existing_file` | دالة |
| `ديفبي_مين_هوب_خطأ` | `devpi.main.Hub.error` | دالة |
| `ديفبي_مين_هوب_ديبوج` | `devpi.main.Hub.debug` | دالة |
| `ديفبي_مين_هوب_ديريف_توكين` | `devpi.main.Hub.derive_token` | دالة |
| `ديفبي_مين_هوب_راو_ينبوت` | `devpi.main.Hub.raw_input` | دالة |
| `ديفبي_مين_هوب_ريبورت_بوبين` | `devpi.main.Hub.report_popen` | دالة |
| `ديفبي_مين_هوب_ريكوير_فاليد_كورينت_ويث_فهرس` | `devpi.main.Hub.require_valid_current_with_index` | دالة |
| `ديفبي_مين_هوب_ريكويريس_لوجين` | `devpi.main.Hub.requires_login` | دالة |
| `ديفبي_مين_هوب_سطر` | `devpi.main.Hub.line` | دالة |
| `ديفبي_مين_هوب_ضبط_كويت` | `devpi.main.Hub.set_quiet` | دالة |
| `ديفبي_مين_هوب_فاتال` | `devpi.main.Hub.fatal` | دالة |
| `ديفبي_مين_هوب_فاتال_كود` | `devpi.main.Hub.fatal_code` | دالة |
| `ديفبي_مين_هوب_فاليدات_فهرس_اكسيس` | `devpi.main.Hub.validate_index_access` | دالة |
| `ديفبي_مين_هوب_كورينت` | `devpi.main.Hub.current` | دالة |
| `ديفبي_مين_هوب_معلومات` | `devpi.main.Hub.info` | دالة |
| `ديفبي_مين_هوب_هتب_ابي` | `devpi.main.Hub.http_api` | دالة |
| `ديفبي_مين_هوب_وارن` | `devpi.main.Hub.warn` | دالة |
| `ديفبي_مين_هوب_وارنينج` | `devpi.main.Hub.warning` | دالة |
| `ديفبي_مين_هوب_وركدير` | `devpi.main.Hub.workdir` | دالة |
| `ديفبي_مين_وبلود` | `devpi.main.upload` | دالة |
| `ديفبي_مين_وس` | `devpi.main.use` | دالة |
| `ديفبي_مين_وسير` | `devpi.main.user` | دالة |
| `ديفبي_مين_ينستال` | `devpi.main.install` | دالة |
| `ديفبي_مين_ينيتمين` | `devpi.main.initmain` | دالة |
| `ديفبي_هوكسبيكس_ديفبيكلينت_جلب_باسورد` | `devpi.hookspecs.devpiclient_get_password` | دالة |
| `ديفبي_هوكسبيكس_ديفبيكلينت_سوبكوماندس` | `devpi.hookspecs.devpiclient_subcommands` | دالة |
| `ديفبي_وبلود_اقرأ_إعداد` | `devpi.upload.read_config` | دالة |
| `ديفبي_وبلود_اقرأ_بيبروجيكتومل` | `devpi.upload.read_pyprojecttoml` | دالة |
| `ديفبي_وبلود_اقرأ_سيتوبكفج` | `devpi.upload.read_setupcfg` | دالة |
| `ديفبي_وبلود_بي_بروجيكت_TOML` | `devpi.upload.PyProjectTOML` | دالة |
| `ديفبي_وبلود_تشيكاوت` | `devpi.upload.Checkout` | دالة |
| `ديفبي_وبلود_تشيكاوت_يكسبورت` | `devpi.upload.Checkout.export` | دالة |
| `ديفبي_وبلود_جد_بارينت_سوباث` | `devpi.upload.find_parent_subpath` | دالة |
| `ديفبي_وبلود_جلب_ارتشيف_فيليس` | `devpi.upload.get_archive_files` | دالة |
| `ديفبي_وبلود_جلب_اسم_فيرسيون_دوكزيب` | `devpi.upload.get_name_version_doczip` | دالة |
| `ديفبي_وبلود_جلب_بكجينفو` | `devpi.upload.get_pkginfo` | دالة |
| `ديفبي_وبلود_دوك_اضمم_ميتا` | `devpi.upload.DocZipMeta` | دالة |
| `ديفبي_وبلود_سترتوبول` | `devpi.upload.strtobool` | دالة |
| `ديفبي_وبلود_سديستفورمات` | `devpi.upload.sdistformat` | دالة |
| `ديفبي_وبلود_سيتوب_CFG` | `devpi.upload.SetupCFG` | دالة |
| `ديفبي_وبلود_صفّي_لاتيست` | `devpi.upload.filter_latest` | دالة |
| `ديفبي_وبلود_مين` | `devpi.upload.main` | دالة |
| `ديفبي_وبلود_مين_فرومفيليس` | `devpi.upload.main_fromfiles` | دالة |
| `ديفبي_وبلود_نول_CFG` | `devpi.upload.NullCFG` | دالة |
| `ديفبي_وبلود_وبلودير` | `devpi.upload.Uploader` | دالة |
| `ديفبي_وبلود_وبلودير_بوست` | `devpi.upload.Uploader.post` | دالة |
| `ديفبي_وبلود_وبلودير_دو_وبلود_باثس` | `devpi.upload.Uploader.do_upload_paths` | دالة |
| `ديفبي_وبلود_وبلودير_وبلود_دوك` | `devpi.upload.Uploader.upload_doc` | دالة |
| `ديفبي_وبلود_وبلودير_وبلود_ريليس_ملف` | `devpi.upload.Uploader.upload_release_file` | دالة |
| `ديفبي_وبلود_يكسبورتيد` | `devpi.upload.Exported` | دالة |
| `ديفبي_وبلود_يكسبورتيد_بريبار` | `devpi.upload.Exported.prepare` | دالة |
| `ديفبي_وبلود_يكسبورتيد_سجل_بويلد` | `devpi.upload.Exported.log_build` | دالة |
| `ديفبي_وبلود_يكسبورتيد_سيتوب_اسم_اند_فيرسيون` | `devpi.upload.Exported.setup_name_and_version` | دالة |
| `ديفبي_وبلود_يكسبورتيد_سيتوب_بويلد` | `devpi.upload.Exported.setup_build` | دالة |
| `ديفبي_وبلود_يكسبورتيد_سيتوب_بويلد_دوكس` | `devpi.upload.Exported.setup_build_docs` | دالة |
| `ديفبي_وبلود_يكسبورتيد_هل_افتراضي_سديست` | `devpi.upload.Exported.is_default_sdist` | دالة |
| `ديفبي_وس_أساس_كفج` | `devpi.use.BaseCfg` | دالة |
| `ديفبي_وس_أساس_كفج_اكتب_افتراضي` | `devpi.use.BaseCfg.write_default` | دالة |
| `ديفبي_وس_أساس_كفج_اكتب_ينديكسيرفير` | `devpi.use.BaseCfg.write_indexserver` | دالة |
| `ديفبي_وس_أساس_كفج_ماك_إعداد_ينديكسيرفير` | `devpi.use.BaseCfg.make_config_indexserver` | دالة |
| `ديفبي_وس_أساس_كفج_يكسيستس` | `devpi.use.BaseCfg.exists` | دالة |
| `ديفبي_وس_أساس_كفج_ينسور_باكوب_ملف` | `devpi.use.BaseCfg.ensure_backup_file` | دالة |
| `ديفبي_وس_اوت_فهرس_قائمة` | `devpi.use.out_index_list` | دالة |
| `ديفبي_وس_اوثبروبيرتي` | `devpi.use.authproperty` | دالة |
| `ديفبي_وس_باسيبروبيرتي` | `devpi.use.baseproperty` | دالة |
| `ديفبي_وس_بويلداوت_كفج` | `devpi.use.BuildoutCfg` | دالة |
| `ديفبي_وس_بيب_كفج` | `devpi.use.PipCfg` | دالة |
| `ديفبي_وس_بيب_كفج_ابديرس` | `devpi.use.PipCfg.appdirs` | دالة |
| `ديفبي_وس_بيب_كفج_اكتب_تروستيدهوست` | `devpi.use.PipCfg.write_trustedhost` | دالة |
| `ديفبي_وس_بيب_كفج_اكتب_سيرتشينديكسيرفير` | `devpi.use.PipCfg.write_searchindexserver` | دالة |
| `ديفبي_وس_بيب_كفج_امسح_تروستيدهوست` | `devpi.use.PipCfg.clear_trustedhost` | دالة |
| `ديفبي_وس_بيرسيستينت_كورينت` | `devpi.use.PersistentCurrent` | دالة |
| `ديفبي_وس_بيرسيستينت_كورينت_ريكونفيجور` | `devpi.use.PersistentCurrent.reconfigure` | دالة |
| `ديفبي_وس_بيرسيستينت_كورينت_يكسيستس` | `devpi.use.PersistentCurrent.exists` | دالة |
| `ديفبي_وس_جلب_كيفالويس` | `devpi.use.get_keyvalues` | دالة |
| `ديفبي_وس_ديستوتيلس_كفج` | `devpi.use.DistutilsCfg` | دالة |
| `ديفبي_وس_شو_واحد_كونف` | `devpi.use.show_one_conf` | دالة |
| `ديفبي_وس_كورينت` | `devpi.use.Current` | دالة |
| `ديفبي_وس_كورينت_أضف_اوث_إلى_ورل` | `devpi.use.Current.add_auth_to_url` | دالة |
| `ديفبي_وس_كورينت_جلب_اوث` | `devpi.use.Current.get_auth` | دالة |
| `ديفبي_وس_كورينت_جلب_اوث_وسير` | `devpi.use.Current.get_auth_user` | دالة |
| `ديفبي_وس_كورينت_جلب_باسيك_اوث` | `devpi.use.Current.get_basic_auth` | دالة |
| `ديفبي_وس_كورينت_جلب_بروجيكت_ورل` | `devpi.use.Current.get_project_url` | دالة |
| `ديفبي_وس_كورينت_جلب_سيمبليبروجيكت_ورل` | `devpi.use.Current.get_simpleproject_url` | دالة |
| `ديفبي_وس_كورينت_جلب_سيمبلينديكس_ورل` | `devpi.use.Current.get_simpleindex_url` | دالة |
| `ديفبي_وس_كورينت_جلب_فهرس_ورل` | `devpi.use.Current.get_index_url` | دالة |
| `ديفبي_وس_كورينت_جلب_كلينت_سيرت` | `devpi.use.Current.get_client_cert` | دالة |
| `ديفبي_وس_كورينت_جلب_وسير_ورل` | `devpi.use.Current.get_user_url` | دالة |
| `ديفبي_وس_كورينت_جيتفينفبين` | `devpi.use.Current.getvenvbin` | دالة |
| `ديفبي_وس_كورينت_ديل_اوث` | `devpi.use.Current.del_auth` | دالة |
| `ديفبي_وس_كورينت_ديل_كلينت_سيرت` | `devpi.use.Current.del_client_cert` | دالة |
| `ديفبي_وس_كورينت_ريكونفيجور` | `devpi.use.Current.reconfigure` | دالة |
| `ديفبي_وس_كورينت_سويتش_إلى_تيمبوراري` | `devpi.use.Current.switch_to_temporary` | دالة |
| `ديفبي_وس_كورينت_سويتش_إلى_لوكال` | `devpi.use.Current.switch_to_local` | دالة |
| `ديفبي_وس_كورينت_ضبط_اوث` | `devpi.use.Current.set_auth` | دالة |
| `ديفبي_وس_كورينت_ضبط_باسيك_اوث` | `devpi.use.Current.set_basic_auth` | دالة |
| `ديفبي_وس_كورينت_ضبط_كلينت_سيرت` | `devpi.use.Current.set_client_cert` | دالة |
| `ديفبي_وس_كورينت_كونفيجور_فرومورل` | `devpi.use.Current.configure_fromurl` | دالة |
| `ديفبي_وس_كورينت_يكسيستس` | `devpi.use.Current.exists` | دالة |
| `ديفبي_وس_كورينتبروبيرتي` | `devpi.use.currentproperty` | دالة |
| `ديفبي_وس_مفتاح_قيم` | `devpi.use.KeyValues` | دالة |
| `ديفبي_وس_مين` | `devpi.use.main` | دالة |
| `ديفبي_وس_وف_كونف` | `devpi.use.UvConf` | دالة |
| `ديفبي_وس_ينديكسبروبيرتي` | `devpi.use.indexproperty` | دالة |
| `ديفبي_وسير_باسود` | `devpi.user.passwd` | دالة |
| `ديفبي_وسير_جيتنيوباس` | `devpi.user.getnewpass` | دالة |
| `ديفبي_وسير_مين` | `devpi.user.main` | دالة |
| `ديفبي_وسير_وسير_إنشاء` | `devpi.user.user_create` | دالة |
| `ديفبي_وسير_وسير_احذف` | `devpi.user.user_delete` | دالة |
| `ديفبي_وسير_وسير_شو` | `devpi.user.user_show` | دالة |
| `ديفبي_وسير_وسير_قائمة` | `devpi.user.user_list` | دالة |
| `ديفبي_وسير_وسير_موديفي` | `devpi.user.user_modify` | دالة |
| `ديفبي_ينستال_جلب_بيب_فيرسيون` | `devpi.install.get_pip_version` | دالة |
| `ديفبي_ينستال_مين` | `devpi.install.main` | دالة |
| `ديفبي_وبلود_NAME_فيرسيون_باتيرن` | `devpi.upload.NAME_VERSION_PATTERN` | ثابت |
| `ديفبي_وبلود_فيرسيون_باتيرن` | `devpi.upload.VERSION_PATTERN` | ثابت |
