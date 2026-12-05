"""مولّد تلقائياً — مكتبة free_proxy لـ APL.

مكتبة fp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREE_PROXY_FUNCS = {
    "فب_فب_اسينك_فري_بروكسي": "fp.fp.AsyncFreeProxy",
    "فب_فب_اسينك_فري_بروكسي_جلب": "fp.fp.AsyncFreeProxy.get",
    "فب_فب_اسينك_فري_بروكسي_جلب_بروكسي_قائمة": "fp.fp.AsyncFreeProxy.get_proxy_list",
    "فب_فب_فري_بروكسي": "fp.fp.FreeProxy",
    "فب_فب_فري_بروكسي_جلب": "fp.fp.FreeProxy.get",
    "فب_فب_فري_بروكسي_جلب_بروكسي_قائمة": "fp.fp.FreeProxy.get_proxy_list",
    "فب_يرورس_فري_بروكسي_استثناء": "fp.errors.FreeProxyException",
}

FREE_PROXY_CONSTS = {
}

IMPORT_MODULES = ['fp', 'fp.errors', 'fp.fp']
IMPORT_CHECK = r"(?<![\w.])(?:fp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREE_PROXY_HELP = [
    "# free_proxy - مكتبة fp للغة APL",
]

_FREE_PROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _free_proxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREE_PROXY_CONSTS:
        return FREE_PROXY_CONSTS[word]
    if word in FREE_PROXY_FUNCS:
        return FREE_PROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREE_PROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREE_PROXY_TOKEN.sub(_free_proxy_replace, text)
