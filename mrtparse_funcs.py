"""مولّد تلقائياً — مكتبة mrtparse لـ APL.

مكتبة mrtparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mrtparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MRTPARSE_FUNCS = {
    "إم_آر_تي_بارس_أساس_اس_ريبر": "mrtparse.base.as_repr",
    "إم_آر_تي_بارس_أساس_اس_طول": "mrtparse.base.as_len",
    "إم_آر_تي_بارس_أساس_اف_نوم": "mrtparse.base.af_num",
    "إم_آر_تي_بارس_أساس_مرت_فورمات_خطأ": "mrtparse.base.MrtFormatError",
    "إم_آر_تي_بارس_أساس_نلري": "mrtparse.base.Nlri",
    "إم_آر_تي_بارس_أساس_نلري_ونباك": "mrtparse.base.Nlri.unpack",
    "إم_آر_تي_بارس_أساس_نلري_ونباك_ل_3_فبن": "mrtparse.base.Nlri.unpack_l3vpn",
    "إم_آر_تي_بارس_أساس_هل_أضف_مسار": "mrtparse.base.is_add_path",
    "إم_آر_تي_بارس_افي_سبيك_ريب": "mrtparse.AfiSpecRib",
    "إم_آر_تي_بارس_افي_سبيك_ريب_ونباك": "mrtparse.AfiSpecRib.unpack",
    "إم_آر_تي_بارس_بارامس_اعكس_ديفاولتديكت": "mrtparse.params.reverse_defaultdict",
    "إم_آر_تي_بارس_بجب_4_مب": "mrtparse.Bgp4Mp",
    "إم_آر_تي_بارس_بجب_4_مب_ونباك": "mrtparse.Bgp4Mp.unpack",
    "إم_آر_تي_بارس_بجب_اتر": "mrtparse.BgpAttr",
    "إم_آر_تي_بارس_بجب_اتر_ونباك": "mrtparse.BgpAttr.unpack",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_اتر_ضبط": "mrtparse.BgpAttr.unpack_attr_set",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_اجريجاتور": "mrtparse.BgpAttr.unpack_aggregator",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_اس_4_اجريجاتور": "mrtparse.BgpAttr.unpack_as4_aggregator",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_اس_4_مسار": "mrtparse.BgpAttr.unpack_as4_path",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_اس_مسار": "mrtparse.BgpAttr.unpack_as_path",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_التالي_هوب": "mrtparse.BgpAttr.unpack_next_hop",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_كلوستير_قائمة": "mrtparse.BgpAttr.unpack_cluster_list",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_كومونيتي": "mrtparse.BgpAttr.unpack_community",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_لارج_كومونيتي": "mrtparse.BgpAttr.unpack_large_community",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_لوكال_بريف": "mrtparse.BgpAttr.unpack_local_pref",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_مب_ريتش_نلري": "mrtparse.BgpAttr.unpack_mp_reach_nlri",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_مب_ونريتش_نلري": "mrtparse.BgpAttr.unpack_mp_unreach_nlri",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_مولتي_يكسيت_ديسك": "mrtparse.BgpAttr.unpack_multi_exit_disc",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_وريجين": "mrtparse.BgpAttr.unpack_origin",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_وريجيناتور_يد": "mrtparse.BgpAttr.unpack_originator_id",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_يجب": "mrtparse.BgpAttr.unpack_aigp",
    "إم_آر_تي_بارس_بجب_اتر_ونباك_يكستينديد_كومونيتيس": "mrtparse.BgpAttr.unpack_extended_communities",
    "إم_آر_تي_بارس_بجب_ميساج": "mrtparse.BgpMessage",
    "إم_آر_تي_بارس_بجب_ميساج_ونباك": "mrtparse.BgpMessage.unpack",
    "إم_آر_تي_بارس_بجب_ميساج_ونباك_افتح": "mrtparse.BgpMessage.unpack_open",
    "إم_آر_تي_بارس_بجب_ميساج_ونباك_حدّث": "mrtparse.BgpMessage.unpack_update",
    "إم_آر_تي_بارس_بجب_ميساج_ونباك_راوت_ريفريش": "mrtparse.BgpMessage.unpack_route_refresh",
    "إم_آر_تي_بارس_بجب_ميساج_ونباك_نوتيفيكاتيون": "mrtparse.BgpMessage.unpack_notification",
    "إم_آر_تي_بارس_بير_فهرس_تابل": "mrtparse.PeerIndexTable",
    "إم_آر_تي_بارس_بير_فهرس_تابل_ونباك": "mrtparse.PeerIndexTable.unpack",
    "إم_آر_تي_بارس_بير_ينتريس": "mrtparse.PeerEntries",
    "إم_آر_تي_بارس_بير_ينتريس_ونباك": "mrtparse.PeerEntries.unpack",
    "إم_آر_تي_بارس_تابل_فرّغ": "mrtparse.TableDump",
    "إم_آر_تي_بارس_تابل_فرّغ_ونباك": "mrtparse.TableDump.unpack",
    "إم_آر_تي_بارس_ريب_جينيريك": "mrtparse.RibGeneric",
    "إم_آر_تي_بارس_ريب_جينيريك_ونباك": "mrtparse.RibGeneric.unpack",
    "إم_آر_تي_بارس_ريب_ينتريس": "mrtparse.RibEntries",
    "إم_آر_تي_بارس_ريب_ينتريس_ونباك": "mrtparse.RibEntries.unpack",
    "إم_آر_تي_بارس_ريدير": "mrtparse.Reader",
    "إم_آر_تي_بارس_ريدير_أغلق": "mrtparse.Reader.close",
    "إم_آر_تي_بارس_ريدير_التالي": "mrtparse.Reader.next",
    "إم_آر_تي_بارس_ريدير_ونباك_تد_ف_2": "mrtparse.Reader.unpack_td_v2",
    "إم_آر_تي_بارس_ريدير_ونباك_مسج": "mrtparse.Reader.unpack_msg",
    "إم_آر_تي_بارس_ريدير_ونباك_هدر": "mrtparse.Reader.unpack_hdr",
    "إم_آر_تي_بارس_مرت": "mrtparse.Mrt",
    "إم_آر_تي_بارس_مرت_ونباك": "mrtparse.Mrt.unpack",
    "إم_آر_تي_بارس_وبت_بارامس": "mrtparse.OptParams",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك": "mrtparse.OptParams.unpack",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك_أضف_مسار": "mrtparse.OptParams.unpack_add_path",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك_جراسيفول_ريستارت": "mrtparse.OptParams.unpack_graceful_restart",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك_سوبورت_اس_4": "mrtparse.OptParams.unpack_support_as4",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك_كابابيليتيس": "mrtparse.OptParams.unpack_capabilities",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك_مولتي_يكست": "mrtparse.OptParams.unpack_multi_ext",
    "إم_آر_تي_بارس_وبت_بارامس_ونباك_ورف": "mrtparse.OptParams.unpack_orf",
}

MRTPARSE_CONSTS = {
    "إم_آر_تي_بارس_BZ2_MAGIC": "mrtparse.BZ2_MAGIC",
    "إم_آر_تي_بارس_GZIP_MAGIC": "mrtparse.GZIP_MAGIC",
    "إم_آر_تي_بارس_LBL_بوتوم": "mrtparse.LBL_BOTTOM",
    "إم_آر_تي_بارس_LBL_ويثدراون": "mrtparse.LBL_WITHDRAWN",
    "إم_آر_تي_بارس_أساس_LBL_بوتوم": "mrtparse.base.LBL_BOTTOM",
    "إم_آر_تي_بارس_أساس_LBL_ويثدراون": "mrtparse.base.LBL_WITHDRAWN",
    "إم_آر_تي_بارس_بارامس_LBL_بوتوم": "mrtparse.params.LBL_BOTTOM",
    "إم_آر_تي_بارس_بارامس_LBL_ويثدراون": "mrtparse.params.LBL_WITHDRAWN",
}

IMPORT_MODULES = ['mrtparse', 'mrtparse.base', 'mrtparse.params']
IMPORT_CHECK = r"(?<![\w.])(?:mrtparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MRTPARSE_HELP = [
    "# mrtparse - مكتبة mrtparse للغة APL",
]

_MRTPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mrtparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MRTPARSE_CONSTS:
        return MRTPARSE_CONSTS[word]
    if word in MRTPARSE_FUNCS:
        return MRTPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MRTPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MRTPARSE_TOKEN.sub(_mrtparse_replace, text)
