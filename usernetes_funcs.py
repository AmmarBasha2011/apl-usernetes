"""مولّد تلقائياً — مكتبة usernetes لـ APL.

مكتبة usernetes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية usernetes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

USERNETES_FUNCS = {
    "وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد": "usernetes.config.config.ComposeConfig",
    "وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد_تشيك": "usernetes.config.config.ComposeConfig.check",
    "وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد_ضبط_بويلد_ينفيرونمينت": "usernetes.config.config.ComposeConfig.set_build_environment",
    "وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد_كوستوم_ينفارس": "usernetes.config.config.ComposeConfig.custom_envars",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير": "usernetes.runner.UsernetesRunner",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_إيقاف": "usernetes.runner.UsernetesRunner.stop",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_احذف": "usernetes.runner.UsernetesRunner.remove",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_احذف_نيتورك": "usernetes.runner.UsernetesRunner.remove_network",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_احذف_يماج": "usernetes.runner.UsernetesRunner.remove_image",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_اربط_كوماند": "usernetes.runner.UsernetesRunner.join_command",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_انتظار_فور_كونترول_بلان": "usernetes.runner.UsernetesRunner.wait_for_control_plane",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_انتظار_فور_وركيرس": "usernetes.runner.UsernetesRunner.wait_for_workers",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_بدء_كونترول_بلان": "usernetes.runner.UsernetesRunner.start_control_plane",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_بدء_وركير": "usernetes.runner.UsernetesRunner.start_worker",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_بريبار_وركير_ذاكرة_مؤقتة": "usernetes.runner.UsernetesRunner.prepare_worker_cache",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_تزامن_يكستيرنال_يب": "usernetes.runner.UsernetesRunner.sync_external_ip",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_جلب_بودس": "usernetes.runner.UsernetesRunner.get_pods",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_دون": "usernetes.runner.UsernetesRunner.down",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_ديبوج": "usernetes.runner.UsernetesRunner.debug",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_شغّل_كوماند": "usernetes.runner.UsernetesRunner.run_command",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_شيل": "usernetes.runner.UsernetesRunner.shell",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_ضبط_وركدير": "usernetes.runner.UsernetesRunner.set_workdir",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_كلين": "usernetes.runner.UsernetesRunner.clean",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_كلينوب_نود": "usernetes.runner.UsernetesRunner.cleanup_node",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_كوبيدم_اربط": "usernetes.runner.UsernetesRunner.kubeadm_join",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_كوبيدم_ريسيت": "usernetes.runner.UsernetesRunner.kubeadm_reset",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_كوبيدم_ينيت": "usernetes.runner.UsernetesRunner.kubeadm_init",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_لوجس": "usernetes.runner.UsernetesRunner.logs",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_وب": "usernetes.runner.UsernetesRunner.up",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_ينستال_فلانيل": "usernetes.runner.UsernetesRunner.install_flannel",
    "وسيرنيتيس_رونير_وسيرنيتيس_رونير_ينسور_كوبيكونفيج": "usernetes.runner.UsernetesRunner.ensure_kubeconfig",
    "وسيرنيتيس_كلي_انتظار_مين": "usernetes.cli.wait.main",
    "وسيرنيتيس_كلي_بدء_مين": "usernetes.cli.start.main",
    "وسيرنيتيس_كلي_جلب_بارسير": "usernetes.cli.get_parser",
    "وسيرنيتيس_كلي_دون_مين": "usernetes.cli.down.main",
    "وسيرنيتيس_كلي_شغّل_وسيرنيتيس": "usernetes.cli.run_usernetes",
    "وسيرنيتيس_كلي_كلين_مين": "usernetes.cli.clean.main",
    "وسيرنيتيس_كلي_ينفيرونمينت_اتر_مين": "usernetes.cli.environment.attr_main",
    "وسيرنيتيس_كلي_ينفيرونمينت_اتريبوتيس": "usernetes.cli.environment.attributes",
    "وسيرنيتيس_كلي_ينفيرونمينت_ينف_مين": "usernetes.cli.environment.env_main",
    "وسيرنيتيس_لوجير_جينيرات_جوب_نامير": "usernetes.logger.generate.JobNamer",
    "وسيرنيتيس_لوجير_جينيرات_جوب_نامير_جينيرات": "usernetes.logger.generate.JobNamer.generate",
    "وسيرنيتيس_لوجير_جينيرات_جينيرات_اسم": "usernetes.logger.generate.generate_name",
    "وسيرنيتيس_وتيلس_اقرأ_جسون": "usernetes.utils.read_json",
    "وسيرنيتيس_وتيلس_اقرأ_ملف": "usernetes.utils.read_file",
    "وسيرنيتيس_وتيلس_اقرأ_يامل": "usernetes.utils.read_yaml",
    "وسيرنيتيس_وتيلس_اكتب_ملف": "usernetes.utils.write_file",
    "وسيرنيتيس_وتيلس_اكتب_يامل": "usernetes.utils.write_yaml",
    "وسيرنيتيس_وتيلس_جلب_تمبدير": "usernetes.utils.get_tmpdir",
    "وسيرنيتيس_وتيلس_جلب_تمبفيل": "usernetes.utils.get_tmpfile",
    "وسيرنيتيس_وتيلس_ريكورسيف_جد": "usernetes.utils.recursive_find",
    "وسيرنيتيس_وتيلس_شغّل_كوماند": "usernetes.utils.run_command",
    "وسيرنيتيس_وتيلس_وركدير": "usernetes.utils.workdir",
    "وسيرنيتيس_ينستانك_جلب_جوبيد": "usernetes.instance.get_jobid",
    "وسيرنيتيس_ينستانك_ينستانك_اتريبوتيس": "usernetes.instance.InstanceAttributes",
}

USERNETES_CONSTS = {
    "وسيرنيتيس_فيرسيون_NAME": "usernetes.version.NAME",
    "وسيرنيتيس_فيرسيون_اوثور": "usernetes.version.AUTHOR",
    "وسيرنيتيس_فيرسيون_اوثور_EMAIL": "usernetes.version.AUTHOR_EMAIL",
    "وسيرنيتيس_فيرسيون_باكاج_URL": "usernetes.version.PACKAGE_URL",
    "وسيرنيتيس_فيرسيون_ديسكريبتيون": "usernetes.version.DESCRIPTION",
    "وسيرنيتيس_فيرسيون_كيوردس": "usernetes.version.KEYWORDS",
    "وسيرنيتيس_فيرسيون_ليسينس": "usernetes.version.LICENSE",
}

IMPORT_MODULES = ['usernetes', 'usernetes.cli', 'usernetes.cli.clean', 'usernetes.cli.down', 'usernetes.cli.environment', 'usernetes.cli.start', 'usernetes.cli.wait', 'usernetes.config.config', 'usernetes.instance', 'usernetes.logger.generate', 'usernetes.logger.logger', 'usernetes.runner', 'usernetes.utils', 'usernetes.version']
IMPORT_CHECK = r"(?<![\w.])(?:usernetes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

USERNETES_HELP = [
    "# usernetes - مكتبة usernetes للغة APL",
]

_USERNETES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _usernetes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in USERNETES_CONSTS:
        return USERNETES_CONSTS[word]
    if word in USERNETES_FUNCS:
        return USERNETES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def USERNETES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _USERNETES_TOKEN.sub(_usernetes_replace, text)
