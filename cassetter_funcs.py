"""مولّد تلقائياً — مكتبة cassetter لـ APL.

مكتبة cassetter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cassetter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASSETTER_FUNCS = {
    "كاسيتير_إعداد_كاسيتير": "cassetter.config.Cassetter",
    "كاسيتير_إعداد_كاسيتير_كاسيت": "cassetter.config.Cassetter.cassette",
    "كاسيتير_إعداد_كاسيتير_وس_كاسيت": "cassetter.config.Cassetter.use_cassette",
    "كاسيتير_بيتيست_بلوجين_بيتيست_ادوبتيون": "cassetter.pytest_plugin.pytest_addoption",
    "كاسيتير_بيتيست_بلوجين_بيتيست_رونتيست_ماكيريبورت": "cassetter.pytest_plugin.pytest_runtest_makereport",
    "كاسيتير_بيتيست_بلوجين_بيتيست_سيسيونفينيش": "cassetter.pytest_plugin.pytest_sessionfinish",
    "كاسيتير_بيتيست_بلوجين_بيتيست_كونفيجور": "cassetter.pytest_plugin.pytest_configure",
    "كاسيتير_بيتيست_بلوجين_ماركيرس_كونفيجور": "cassetter.pytest_plugin.markers.configure",
    "كاسيتير_بيتيست_بلوجين_ورفانس_أضف_خيارات": "cassetter.pytest_plugin.orphans.add_options",
    "كاسيتير_بيتيست_بلوجين_ورفانس_تشيك_ورفانس": "cassetter.pytest_plugin.orphans.check_orphans",
    "كاسيتير_بيتيست_بلوجين_ورفانس_سيسيون_فينيش": "cassetter.pytest_plugin.orphans.session_finish",
    "كاسيتير_بيتيست_بلوجين_ورفانس_كسديست_وركير_إعداد": "cassetter.pytest_plugin.orphans.XdistWorkerConfig",
    "كاسيتير_بيتيست_بلوجين_ورفانس_لوديد_كاسيتيس": "cassetter.pytest_plugin.orphans.loaded_cassettes",
    "كاسيتير_بيتيست_بلوجين_ورفانس_نود_دون": "cassetter.pytest_plugin.orphans.node_down",
    "كاسيتير_بيتيست_بلوجين_ورفانس_هل_كسديست_وركير": "cassetter.pytest_plugin.orphans.is_xdist_worker",
    "كاسيتير_بيتيست_بلوجين_ورفانس_ورفانيد_كاسيت_وارنينج": "cassetter.pytest_plugin.orphans.OrphanedCassetteWarning",
    "كاسيتير_بيتيست_بلوجين_ورفانس_وركير_اوتبوت": "cassetter.pytest_plugin.orphans.WorkerOutput",
    "كاسيتير_بيتيست_بلوجين_ورفانس_وركير_نود": "cassetter.pytest_plugin.orphans.WorkerNode",
    "كاسيتير_بيتيست_بلوجين_ونبليد_أضف_خيارات": "cassetter.pytest_plugin.unplayed.add_options",
    "كاسيتير_بيتيست_بلوجين_ونبليد_استدعاء_باسيد": "cassetter.pytest_plugin.unplayed.call_passed",
    "كاسيتير_بيتيست_بلوجين_ونبليد_تشيك_بعد_تيردون": "cassetter.pytest_plugin.unplayed.check_after_teardown",
    "كاسيتير_بيتيست_بلوجين_ونبليد_ريسولف_عند_ونبليد": "cassetter.pytest_plugin.unplayed.resolve_on_unplayed",
    "كاسيتير_بيتيست_بلوجين_ونبليد_ستشيدول_تشيك": "cassetter.pytest_plugin.unplayed.schedule_check",
    "كاسيتير_بيتيست_بلوجين_ونبليد_ستور_ريبورت": "cassetter.pytest_plugin.unplayed.store_report",
    "كاسيتير_بيتيست_بلوجين_ونبليد_ونبليد_ينتيراكتيونس": "cassetter.pytest_plugin.unplayed.unplayed_interactions",
    "كاسيتير_بيتيست_بلوجين_ونبليد_ونبليد_ينتيراكتيونس_وارنينج": "cassetter.pytest_plugin.unplayed.UnplayedInteractionsWarning",
    "كاسيتير_ريكوردينج_ريكورد_نمط": "cassetter.recording.RecordMode",
    "كاسيتير_ريكوردينج_ريكورد_نمط_فروم_نص": "cassetter.recording.RecordMode.from_str",
    "كاسيتير_كاسيت_راو_ريسبونس": "cassetter.cassette.RawResponse",
    "كاسيتير_كاسيت_راو_ريكويست": "cassetter.cassette.RawRequest",
    "كاسيتير_كاسيت_سكيب_ريكوردينج": "cassetter.cassette.SkipRecording",
    "كاسيتير_كاسيت_كاسيت": "cassetter.cassette.Cassette",
    "كاسيتير_كاسيت_كاسيت_بلي": "cassetter.cassette.Cassette.play",
    "كاسيتير_كاسيت_كاسيت_بلي_جربك": "cassetter.cassette.Cassette.play_grpc",
    "كاسيتير_كاسيت_كاسيت_بلي_وس": "cassetter.cassette.Cassette.play_ws",
    "كاسيتير_كاسيت_كاسيت_تشيك_وبسيرفيد": "cassetter.cassette.Cassette.check_observed",
    "كاسيتير_كاسيت_كاسيت_حمّل": "cassetter.cassette.Cassette.load",
    "كاسيتير_كاسيت_كاسيت_حمّل_خطأ": "cassetter.cassette.CassetteLoadError",
    "كاسيتير_كاسيت_كاسيت_ريسيرف_ريكورد_وردير": "cassetter.cassette.Cassette.reserve_record_order",
    "كاسيتير_كاسيت_كاسيت_ريكورد": "cassetter.cassette.Cassette.record",
    "كاسيتير_كاسيت_كاسيت_ريكورد_جربك": "cassetter.cassette.Cassette.record_grpc",
    "كاسيتير_كاسيت_كاسيت_ريكورد_وس": "cassetter.cassette.Cassette.record_ws",
    "كاسيتير_كاسيت_كاسيت_ساف": "cassetter.cassette.Cassette.save",
    "كاسيتير_كاسيت_كاسيت_شاولد_بيباس": "cassetter.cassette.Cassette.should_bypass",
    "كاسيتير_كاسيت_كاسيت_طابق": "cassetter.cassette.Cassette.match",
    "كاسيتير_كاسيت_كاسيت_منتهي_خطأ": "cassetter.cassette.CassetteExpiredError",
    "كاسيتير_كاسيت_كاسيت_منتهي_وارنينج": "cassetter.cassette.CassetteExpiredWarning",
    "كاسيتير_كاسيت_كاسيت_نوت_سينت_ريكويست": "cassetter.cassette.Cassette.note_sent_request",
    "كاسيتير_كاسيت_كاسيت_نوت_فاوند_خطأ": "cassetter.cassette.CassetteNotFoundError",
    "كاسيتير_كاسيت_كاسيت_وبسيرف": "cassetter.cassette.Cassette.observe",
    "كاسيتير_كاسيت_نو_طابق_خطأ": "cassetter.cassette.NoMatchError",
    "كاسيتير_كلي_سكروب_كاسيت": "cassetter.cli.scrub_cassette",
    "كاسيتير_كلي_كونفيرت": "cassetter.cli.convert",
    "كاسيتير_كلي_كونفيرت_ديريكتوري": "cassetter.cli.convert_directory",
    "كاسيتير_كلي_كونفيرت_ملف": "cassetter.cli.convert_file",
    "كاسيتير_كلي_مين": "cassetter.cli.main",
    "كاسيتير_كومبار_بودي_إلى_بايتات": "cassetter.compare.body_to_bytes",
    "كاسيتير_كومبار_ريسبونس_ميسماتش_خطأ": "cassetter.compare.ResponseMismatchError",
    "كاسيتير_كومبار_كومبار": "cassetter.compare.Compare",
    "كاسيتير_كومبار_كومبار_جربك_ريسبونسيس": "cassetter.compare.compare_grpc_responses",
    "كاسيتير_كومبار_كومبار_ريسبونسيس": "cassetter.compare.compare_responses",
    "كاسيتير_كومبار_كومبار_ريكويستس": "cassetter.compare.compare_requests",
    "كاسيتير_كومبار_كومبار_وس_فراميس": "cassetter.compare.compare_ws_frames",
    "كاسيتير_كونتيكست_وس_كاسيت": "cassetter.context.use_cassette",
    "كاسيتير_ينتروسبيكتيون_ريكورديد_ريكويست": "cassetter.introspection.RecordedRequest",
    "كاسيتير_ينتروسبيكتيون_ريكورديد_ريكويست_2": "cassetter.introspection.recorded_request",
    "كاسيتير_ينتروسبيكتيون_سينت_ريكويست": "cassetter.introspection.sent_request",
}

CASSETTER_CONSTS = {
    "كاسيتير_إعداد_TYPE_تشيكينج": "cassetter.config.TYPE_CHECKING",
    "كاسيتير_كونتيكست_TYPE_تشيكينج": "cassetter.context.TYPE_CHECKING",
}

IMPORT_MODULES = ['cassetter', 'cassetter.cassette', 'cassetter.cli', 'cassetter.compare', 'cassetter.config', 'cassetter.context', 'cassetter.introspection', 'cassetter.pytest_plugin', 'cassetter.pytest_plugin.markers', 'cassetter.pytest_plugin.orphans', 'cassetter.pytest_plugin.unplayed', 'cassetter.recording']
IMPORT_CHECK = r"(?<![\w.])(?:cassetter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASSETTER_HELP = [
    "# cassetter - مكتبة cassetter للغة APL",
]

_CASSETTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cassetter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASSETTER_CONSTS:
        return CASSETTER_CONSTS[word]
    if word in CASSETTER_FUNCS:
        return CASSETTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASSETTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASSETTER_TOKEN.sub(_cassetter_replace, text)
