"""مولّد تلقائياً — مكتبة routes لـ APL.

مكتبة routes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية routes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROUTES_FUNCS = {
    "راوتيس_راوت_راوت": "routes.route.Route",
    "راوتيس_راوت_راوت_بويلدفولريج": "routes.route.Route.buildfullreg",
    "راوتيس_راوت_راوت_بويلدنيكستريج": "routes.route.Route.buildnextreg",
    "راوتيس_راوت_راوت_جينيرات": "routes.route.Route.generate",
    "راوتيس_راوت_راوت_جينيرات_مينيميزيد": "routes.route.Route.generate_minimized",
    "راوتيس_راوت_راوت_جينيرات_نون_مينيميزيد": "routes.route.Route.generate_non_minimized",
    "راوتيس_راوت_راوت_طابق": "routes.route.Route.match",
    "راوتيس_راوت_راوت_ماك_فول_راوت": "routes.route.Route.make_full_route",
    "راوتيس_راوت_راوت_ماك_ونيكود": "routes.route.Route.make_unicode",
    "راوتيس_راوت_راوت_ماكيريجيكسب": "routes.route.Route.makeregexp",
    "راوتيس_ريكويست_إعداد": "routes.request_config",
    "راوتيس_مابير_ستريب_سلاشيس": "routes.mapper.strip_slashes",
    "راوتيس_مابير_سوب_مابير": "routes.mapper.SubMapper",
    "راوتيس_مابير_سوب_مابير_أضف_اكتيونس": "routes.mapper.SubMapper.add_actions",
    "راوتيس_مابير_سوب_مابير_إنشاء": "routes.mapper.SubMapper.create",
    "راوتيس_مابير_سوب_مابير_احذف": "routes.mapper.SubMapper.delete",
    "راوتيس_مابير_سوب_مابير_اكتيون": "routes.mapper.SubMapper.action",
    "راوتيس_مابير_سوب_مابير_بارينت": "routes.mapper.SubMapperParent",
    "راوتيس_مابير_سوب_مابير_بارينت_سوبمابير": "routes.mapper.SubMapperParent.submapper",
    "راوتيس_مابير_سوب_مابير_بارينت_كوليكتيون": "routes.mapper.SubMapperParent.collection",
    "راوتيس_مابير_سوب_مابير_جديد": "routes.mapper.SubMapper.new",
    "راوتيس_مابير_سوب_مابير_حدّث": "routes.mapper.SubMapper.update",
    "راوتيس_مابير_سوب_مابير_شو": "routes.mapper.SubMapper.show",
    "راوتيس_مابير_سوب_مابير_فهرس": "routes.mapper.SubMapper.index",
    "راوتيس_مابير_سوب_مابير_كونيكت": "routes.mapper.SubMapper.connect",
    "راوتيس_مابير_سوب_مابير_لينك": "routes.mapper.SubMapper.link",
    "راوتيس_مابير_سوب_مابير_يديت": "routes.mapper.SubMapper.edit",
    "راوتيس_مابير_مابير": "routes.mapper.Mapper",
    "راوتيس_مابير_مابير_إنشاء_ريجس": "routes.mapper.Mapper.create_regs",
    "راوتيس_مابير_مابير_جينيرات": "routes.mapper.Mapper.generate",
    "راوتيس_مابير_مابير_راوتيماتش": "routes.mapper.Mapper.routematch",
    "راوتيس_مابير_مابير_ريديريكت": "routes.mapper.Mapper.redirect",
    "راوتيس_مابير_مابير_ريساورك": "routes.mapper.Mapper.resource",
    "راوتيس_مابير_مابير_طابق": "routes.mapper.Mapper.match",
    "راوتيس_مابير_مابير_كونيكت": "routes.mapper.Mapper.connect",
    "راوتيس_مابير_مابير_ماك_راوت": "routes.mapper.Mapper.make_route",
    "راوتيس_مابير_مابير_مدّد": "routes.mapper.Mapper.extend",
    "راوتيس_ميدليوار_راوتيس_ميدليوار": "routes.middleware.RoutesMiddleware",
    "راوتيس_ميدليوار_هل_فورم_بوست": "routes.middleware.is_form_post",
    "راوتيس_وتيل_URL_جينيراتور": "routes.util.URLGenerator",
    "راوتيس_وتيل_URL_جينيراتور_كورينت": "routes.util.URLGenerator.current",
    "راوتيس_وتيل_اس_ونيكود": "routes.util.as_unicode",
    "راوتيس_وتيل_اسي_تشاراكتيرس": "routes.util.ascii_characters",
    "راوتيس_وتيل_جينيراتيون_استثناء": "routes.util.GenerationException",
    "راوتيس_وتيل_ذاكرة_مؤقتة_هوستينفو": "routes.util.cache_hostinfo",
    "راوتيس_وتيل_راوتيس_استثناء": "routes.util.RoutesException",
    "راوتيس_وتيل_ريديريكت_إلى": "routes.util.redirect_to",
    "راوتيس_وتيل_طابق_استثناء": "routes.util.MatchException",
    "راوتيس_وتيل_كونترولير_سكان": "routes.util.controller_scan",
    "راوتيس_وتيل_ورل_فور": "routes.util.url_for",
}

ROUTES_CONSTS = {
}

IMPORT_MODULES = ['routes', 'routes.mapper', 'routes.middleware', 'routes.route', 'routes.util']
IMPORT_CHECK = r"(?<![\w.])(?:routes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROUTES_HELP = [
    "# routes - مكتبة routes للغة APL",
]

_ROUTES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _routes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROUTES_CONSTS:
        return ROUTES_CONSTS[word]
    if word in ROUTES_FUNCS:
        return ROUTES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROUTES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROUTES_TOKEN.sub(_routes_replace, text)
