"""مولّد تلقائياً — مكتبة devpi_client لـ APL.

مكتبة devpi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية devpi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEVPI_CLIENT_FUNCS = {
    "ديفبي_بوش_بارس_تارجيت": "devpi.push.parse_target",
    "ديفبي_بوش_بي_PI_بوش": "devpi.push.PyPIPush",
    "ديفبي_بوش_بي_PI_بوش_يكسيكوت": "devpi.push.PyPIPush.execute",
    "ديفبي_بوش_ديفبي_بوش": "devpi.push.DevpiPush",
    "ديفبي_بوش_ديفبي_بوش_يكسيكوت": "devpi.push.DevpiPush.execute",
    "ديفبي_بوش_مين": "devpi.push.main",
    "ديفبي_بيبيرك_اوث": "devpi.pypirc.Auth",
    "ديفبي_بيبيرك_اوث_جلب_ورل_اوث": "devpi.pypirc.Auth.get_url_auth",
    "ديفبي_جيتجسون_مين": "devpi.getjson.main",
    "ديفبي_جيتجسون_مين_باتشجسون": "devpi.getjson.main_patchjson",
    "ديفبي_ريفريش_مين": "devpi.refresh.main",
    "ديفبي_فهرس_بارس_بوسارجس": "devpi.index.parse_posargs",
    "ديفبي_فهرس_جلب_كيفالويس_فهرس": "devpi.index.get_keyvalues_index",
    "ديفبي_فهرس_فهرس_إنشاء": "devpi.index.index_create",
    "ديفبي_فهرس_فهرس_احذف": "devpi.index.index_delete",
    "ديفبي_فهرس_فهرس_شو": "devpi.index.index_show",
    "ديفبي_فهرس_فهرس_قائمة": "devpi.index.index_list",
    "ديفبي_فهرس_فهرس_موديفي": "devpi.index.index_modify",
    "ديفبي_فهرس_مين": "devpi.index.main",
    "ديفبي_قائمة_احذف_أضف_فورك_علم": "devpi.list_remove.add_force_flag",
    "ديفبي_قائمة_احذف_اوت_بروجيكت": "devpi.list_remove.out_project",
    "ديفبي_قائمة_احذف_اوت_بروجيكت_فيرسيون_فيليس": "devpi.list_remove.out_project_version_files",
    "ديفبي_قائمة_احذف_اوت_فهرس": "devpi.list_remove.out_index",
    "ديفبي_قائمة_احذف_جلب_فيرسيونس_إلى_احذف": "devpi.list_remove.get_versions_to_delete",
    "ديفبي_قائمة_احذف_شو_تيست_ستاتوس": "devpi.list_remove.show_test_status",
    "ديفبي_قائمة_احذف_شو_كوماندس": "devpi.list_remove.show_commands",
    "ديفبي_قائمة_احذف_كونفيرم_احذف": "devpi.list_remove.confirm_delete",
    "ديفبي_قائمة_احذف_كونفيرم_احذف_ملف": "devpi.list_remove.confirm_delete_file",
    "ديفبي_قائمة_احذف_مين_احذف": "devpi.list_remove.main_remove",
    "ديفبي_قائمة_احذف_مين_قائمة": "devpi.list_remove.main_list",
    "ديفبي_لوجين_ديفبيكلينت_جلب_باسورد": "devpi.login.devpiclient_get_password",
    "ديفبي_لوجين_لوجوف": "devpi.login.logoff",
    "ديفبي_لوجين_مين": "devpi.login.main",
    "ديفبي_مين_HTTP_ريبلي": "devpi.main.HTTPReply",
    "ديفبي_مين_HTTP_ريبلي_جسون_جلب": "devpi.main.HTTPReply.json_get",
    "ديفبي_مين_HTTP_ريبلي_جلب_خطأ_ميساج": "devpi.main.HTTPReply.get_error_message",
    "ديفبي_مين_HTTP_ريبلي_هل_جسون": "devpi.main.HTTPReply.is_json",
    "ديفبي_مين_أضف_جينيريك_خيارات": "devpi.main.add_generic_options",
    "ديفبي_مين_أضف_سوبارسيرس": "devpi.main.add_subparsers",
    "ديفبي_مين_احذف": "devpi.main.remove",
    "ديفبي_مين_باتشجسون": "devpi.main.patchjson",
    "ديفبي_مين_بارس_ارجس": "devpi.main.parse_args",
    "ديفبي_مين_بارس_دوكسترينج": "devpi.main.parse_docstring",
    "ديفبي_مين_باسود": "devpi.main.passwd",
    "ديفبي_مين_برينت_فيرسيون": "devpi.main.print_version",
    "ديفبي_مين_بوش": "devpi.main.push",
    "ديفبي_مين_تري_ارجكومبليت": "devpi.main.try_argcomplete",
    "ديفبي_مين_تيست": "devpi.main.test",
    "ديفبي_مين_جلب_بلوجينماناجير": "devpi.main.get_pluginmanager",
    "ديفبي_مين_جيتباسيبارسير": "devpi.main.getbaseparser",
    "ديفبي_مين_جيتجسون": "devpi.main.getjson",
    "ديفبي_مين_ديفبيكلينت_سوبكوماندس": "devpi.main.devpiclient_subcommands",
    "ديفبي_مين_ريفريش": "devpi.main.refresh",
    "ديفبي_مين_ضبط_ديفبي_اوث_هيدير": "devpi.main.set_devpi_auth_header",
    "ديفبي_مين_فهرس": "devpi.main.index",
    "ديفبي_مين_فيريفي_ريبلي_فيرسيون": "devpi.main.verify_reply_version",
    "ديفبي_مين_قائمة": "devpi.main.list_",
    "ديفبي_مين_لوجاوت": "devpi.main.logout",
    "ديفبي_مين_لوجوف": "devpi.main.logoff",
    "ديفبي_مين_لوجين": "devpi.main.login",
    "ديفبي_مين_مي_ارجومينت_بارسير": "devpi.main.MyArgumentParser",
    "ديفبي_مين_مي_ارجومينت_بارسير_خطأ": "devpi.main.MyArgumentParser.error",
    "ديفبي_مين_مين": "devpi.main.main",
    "ديفبي_مين_هوب": "devpi.main.Hub",
    "ديفبي_مين_هوب_أغلق": "devpi.main.Hub.close",
    "ديفبي_مين_هوب_اسك_كونفيرم": "devpi.main.Hub.ask_confirm",
    "ديفبي_مين_هوب_اكتيف_فينف": "devpi.main.Hub.active_venv",
    "ديفبي_مين_هوب_اوت_جسون": "devpi.main.Hub.out_json",
    "ديفبي_مين_هوب_بوبين": "devpi.main.Hub.popen",
    "ديفبي_مين_هوب_بوبين_اوتبوت": "devpi.main.Hub.popen_output",
    "ديفبي_مين_هوب_بوبين_تشيك": "devpi.main.Hub.popen_check",
    "ديفبي_مين_هوب_جلب_كورينت": "devpi.main.Hub.get_current",
    "ديفبي_مين_هوب_جلب_يكسيستينج_ملف": "devpi.main.Hub.get_existing_file",
    "ديفبي_مين_هوب_خطأ": "devpi.main.Hub.error",
    "ديفبي_مين_هوب_ديبوج": "devpi.main.Hub.debug",
    "ديفبي_مين_هوب_ديريف_توكين": "devpi.main.Hub.derive_token",
    "ديفبي_مين_هوب_راو_ينبوت": "devpi.main.Hub.raw_input",
    "ديفبي_مين_هوب_ريبورت_بوبين": "devpi.main.Hub.report_popen",
    "ديفبي_مين_هوب_ريكوير_فاليد_كورينت_ويث_فهرس": "devpi.main.Hub.require_valid_current_with_index",
    "ديفبي_مين_هوب_ريكويريس_لوجين": "devpi.main.Hub.requires_login",
    "ديفبي_مين_هوب_سطر": "devpi.main.Hub.line",
    "ديفبي_مين_هوب_ضبط_كويت": "devpi.main.Hub.set_quiet",
    "ديفبي_مين_هوب_فاتال": "devpi.main.Hub.fatal",
    "ديفبي_مين_هوب_فاتال_كود": "devpi.main.Hub.fatal_code",
    "ديفبي_مين_هوب_فاليدات_فهرس_اكسيس": "devpi.main.Hub.validate_index_access",
    "ديفبي_مين_هوب_كورينت": "devpi.main.Hub.current",
    "ديفبي_مين_هوب_معلومات": "devpi.main.Hub.info",
    "ديفبي_مين_هوب_هتب_ابي": "devpi.main.Hub.http_api",
    "ديفبي_مين_هوب_وارن": "devpi.main.Hub.warn",
    "ديفبي_مين_هوب_وارنينج": "devpi.main.Hub.warning",
    "ديفبي_مين_هوب_وركدير": "devpi.main.Hub.workdir",
    "ديفبي_مين_وبلود": "devpi.main.upload",
    "ديفبي_مين_وس": "devpi.main.use",
    "ديفبي_مين_وسير": "devpi.main.user",
    "ديفبي_مين_ينستال": "devpi.main.install",
    "ديفبي_مين_ينيتمين": "devpi.main.initmain",
    "ديفبي_هوكسبيكس_ديفبيكلينت_جلب_باسورد": "devpi.hookspecs.devpiclient_get_password",
    "ديفبي_هوكسبيكس_ديفبيكلينت_سوبكوماندس": "devpi.hookspecs.devpiclient_subcommands",
    "ديفبي_وبلود_اقرأ_إعداد": "devpi.upload.read_config",
    "ديفبي_وبلود_اقرأ_بيبروجيكتومل": "devpi.upload.read_pyprojecttoml",
    "ديفبي_وبلود_اقرأ_سيتوبكفج": "devpi.upload.read_setupcfg",
    "ديفبي_وبلود_بي_بروجيكت_TOML": "devpi.upload.PyProjectTOML",
    "ديفبي_وبلود_تشيكاوت": "devpi.upload.Checkout",
    "ديفبي_وبلود_تشيكاوت_يكسبورت": "devpi.upload.Checkout.export",
    "ديفبي_وبلود_جد_بارينت_سوباث": "devpi.upload.find_parent_subpath",
    "ديفبي_وبلود_جلب_ارتشيف_فيليس": "devpi.upload.get_archive_files",
    "ديفبي_وبلود_جلب_اسم_فيرسيون_دوكزيب": "devpi.upload.get_name_version_doczip",
    "ديفبي_وبلود_جلب_بكجينفو": "devpi.upload.get_pkginfo",
    "ديفبي_وبلود_دوك_اضمم_ميتا": "devpi.upload.DocZipMeta",
    "ديفبي_وبلود_سترتوبول": "devpi.upload.strtobool",
    "ديفبي_وبلود_سديستفورمات": "devpi.upload.sdistformat",
    "ديفبي_وبلود_سيتوب_CFG": "devpi.upload.SetupCFG",
    "ديفبي_وبلود_صفّي_لاتيست": "devpi.upload.filter_latest",
    "ديفبي_وبلود_مين": "devpi.upload.main",
    "ديفبي_وبلود_مين_فرومفيليس": "devpi.upload.main_fromfiles",
    "ديفبي_وبلود_نول_CFG": "devpi.upload.NullCFG",
    "ديفبي_وبلود_وبلودير": "devpi.upload.Uploader",
    "ديفبي_وبلود_وبلودير_بوست": "devpi.upload.Uploader.post",
    "ديفبي_وبلود_وبلودير_دو_وبلود_باثس": "devpi.upload.Uploader.do_upload_paths",
    "ديفبي_وبلود_وبلودير_وبلود_دوك": "devpi.upload.Uploader.upload_doc",
    "ديفبي_وبلود_وبلودير_وبلود_ريليس_ملف": "devpi.upload.Uploader.upload_release_file",
    "ديفبي_وبلود_يكسبورتيد": "devpi.upload.Exported",
    "ديفبي_وبلود_يكسبورتيد_بريبار": "devpi.upload.Exported.prepare",
    "ديفبي_وبلود_يكسبورتيد_سجل_بويلد": "devpi.upload.Exported.log_build",
    "ديفبي_وبلود_يكسبورتيد_سيتوب_اسم_اند_فيرسيون": "devpi.upload.Exported.setup_name_and_version",
    "ديفبي_وبلود_يكسبورتيد_سيتوب_بويلد": "devpi.upload.Exported.setup_build",
    "ديفبي_وبلود_يكسبورتيد_سيتوب_بويلد_دوكس": "devpi.upload.Exported.setup_build_docs",
    "ديفبي_وبلود_يكسبورتيد_هل_افتراضي_سديست": "devpi.upload.Exported.is_default_sdist",
    "ديفبي_وس_أساس_كفج": "devpi.use.BaseCfg",
    "ديفبي_وس_أساس_كفج_اكتب_افتراضي": "devpi.use.BaseCfg.write_default",
    "ديفبي_وس_أساس_كفج_اكتب_ينديكسيرفير": "devpi.use.BaseCfg.write_indexserver",
    "ديفبي_وس_أساس_كفج_ماك_إعداد_ينديكسيرفير": "devpi.use.BaseCfg.make_config_indexserver",
    "ديفبي_وس_أساس_كفج_يكسيستس": "devpi.use.BaseCfg.exists",
    "ديفبي_وس_أساس_كفج_ينسور_باكوب_ملف": "devpi.use.BaseCfg.ensure_backup_file",
    "ديفبي_وس_اوت_فهرس_قائمة": "devpi.use.out_index_list",
    "ديفبي_وس_اوثبروبيرتي": "devpi.use.authproperty",
    "ديفبي_وس_باسيبروبيرتي": "devpi.use.baseproperty",
    "ديفبي_وس_بويلداوت_كفج": "devpi.use.BuildoutCfg",
    "ديفبي_وس_بيب_كفج": "devpi.use.PipCfg",
    "ديفبي_وس_بيب_كفج_ابديرس": "devpi.use.PipCfg.appdirs",
    "ديفبي_وس_بيب_كفج_اكتب_تروستيدهوست": "devpi.use.PipCfg.write_trustedhost",
    "ديفبي_وس_بيب_كفج_اكتب_سيرتشينديكسيرفير": "devpi.use.PipCfg.write_searchindexserver",
    "ديفبي_وس_بيب_كفج_امسح_تروستيدهوست": "devpi.use.PipCfg.clear_trustedhost",
    "ديفبي_وس_بيرسيستينت_كورينت": "devpi.use.PersistentCurrent",
    "ديفبي_وس_بيرسيستينت_كورينت_ريكونفيجور": "devpi.use.PersistentCurrent.reconfigure",
    "ديفبي_وس_بيرسيستينت_كورينت_يكسيستس": "devpi.use.PersistentCurrent.exists",
    "ديفبي_وس_جلب_كيفالويس": "devpi.use.get_keyvalues",
    "ديفبي_وس_ديستوتيلس_كفج": "devpi.use.DistutilsCfg",
    "ديفبي_وس_شو_واحد_كونف": "devpi.use.show_one_conf",
    "ديفبي_وس_كورينت": "devpi.use.Current",
    "ديفبي_وس_كورينت_أضف_اوث_إلى_ورل": "devpi.use.Current.add_auth_to_url",
    "ديفبي_وس_كورينت_جلب_اوث": "devpi.use.Current.get_auth",
    "ديفبي_وس_كورينت_جلب_اوث_وسير": "devpi.use.Current.get_auth_user",
    "ديفبي_وس_كورينت_جلب_باسيك_اوث": "devpi.use.Current.get_basic_auth",
    "ديفبي_وس_كورينت_جلب_بروجيكت_ورل": "devpi.use.Current.get_project_url",
    "ديفبي_وس_كورينت_جلب_سيمبليبروجيكت_ورل": "devpi.use.Current.get_simpleproject_url",
    "ديفبي_وس_كورينت_جلب_سيمبلينديكس_ورل": "devpi.use.Current.get_simpleindex_url",
    "ديفبي_وس_كورينت_جلب_فهرس_ورل": "devpi.use.Current.get_index_url",
    "ديفبي_وس_كورينت_جلب_كلينت_سيرت": "devpi.use.Current.get_client_cert",
    "ديفبي_وس_كورينت_جلب_وسير_ورل": "devpi.use.Current.get_user_url",
    "ديفبي_وس_كورينت_جيتفينفبين": "devpi.use.Current.getvenvbin",
    "ديفبي_وس_كورينت_ديل_اوث": "devpi.use.Current.del_auth",
    "ديفبي_وس_كورينت_ديل_كلينت_سيرت": "devpi.use.Current.del_client_cert",
    "ديفبي_وس_كورينت_ريكونفيجور": "devpi.use.Current.reconfigure",
    "ديفبي_وس_كورينت_سويتش_إلى_تيمبوراري": "devpi.use.Current.switch_to_temporary",
    "ديفبي_وس_كورينت_سويتش_إلى_لوكال": "devpi.use.Current.switch_to_local",
    "ديفبي_وس_كورينت_ضبط_اوث": "devpi.use.Current.set_auth",
    "ديفبي_وس_كورينت_ضبط_باسيك_اوث": "devpi.use.Current.set_basic_auth",
    "ديفبي_وس_كورينت_ضبط_كلينت_سيرت": "devpi.use.Current.set_client_cert",
    "ديفبي_وس_كورينت_كونفيجور_فرومورل": "devpi.use.Current.configure_fromurl",
    "ديفبي_وس_كورينت_يكسيستس": "devpi.use.Current.exists",
    "ديفبي_وس_كورينتبروبيرتي": "devpi.use.currentproperty",
    "ديفبي_وس_مفتاح_قيم": "devpi.use.KeyValues",
    "ديفبي_وس_مين": "devpi.use.main",
    "ديفبي_وس_وف_كونف": "devpi.use.UvConf",
    "ديفبي_وس_ينديكسبروبيرتي": "devpi.use.indexproperty",
    "ديفبي_وسير_باسود": "devpi.user.passwd",
    "ديفبي_وسير_جيتنيوباس": "devpi.user.getnewpass",
    "ديفبي_وسير_مين": "devpi.user.main",
    "ديفبي_وسير_وسير_إنشاء": "devpi.user.user_create",
    "ديفبي_وسير_وسير_احذف": "devpi.user.user_delete",
    "ديفبي_وسير_وسير_شو": "devpi.user.user_show",
    "ديفبي_وسير_وسير_قائمة": "devpi.user.user_list",
    "ديفبي_وسير_وسير_موديفي": "devpi.user.user_modify",
    "ديفبي_ينستال_جلب_بيب_فيرسيون": "devpi.install.get_pip_version",
    "ديفبي_ينستال_مين": "devpi.install.main",
}

DEVPI_CLIENT_CONSTS = {
    "ديفبي_وبلود_NAME_فيرسيون_باتيرن": "devpi.upload.NAME_VERSION_PATTERN",
    "ديفبي_وبلود_فيرسيون_باتيرن": "devpi.upload.VERSION_PATTERN",
}

IMPORT_MODULES = ['devpi', 'devpi.getjson', 'devpi.hookspecs', 'devpi.index', 'devpi.install', 'devpi.list_remove', 'devpi.login', 'devpi.main', 'devpi.push', 'devpi.pypirc', 'devpi.refresh', 'devpi.upload', 'devpi.use', 'devpi.user']
IMPORT_CHECK = r"(?<![\w.])(?:devpi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEVPI_CLIENT_HELP = [
    "# devpi_client - مكتبة devpi للغة APL",
]

_DEVPI_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _devpi_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEVPI_CLIENT_CONSTS:
        return DEVPI_CLIENT_CONSTS[word]
    if word in DEVPI_CLIENT_FUNCS:
        return DEVPI_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEVPI_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEVPI_CLIENT_TOKEN.sub(_devpi_client_replace, text)
