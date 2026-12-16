"""مولّد تلقائياً — مكتبة pymcubes لـ APL.

مكتبة pymcubes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcubes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMCUBES_FUNCS = {
    "مكوبيس_سموثينج_سموث": "mcubes.smoothing.smooth",
    "مكوبيس_سموثينج_سموث_جاوسيان": "mcubes.smoothing.smooth_gaussian",
    "مكوبيس_سموثينج_سموث_كونسترينيد": "mcubes.smoothing.smooth_constrained",
    "مكوبيس_سموثينج_سيجنيد_ديستانك_فونكتيون": "mcubes.smoothing.signed_distance_function",
    "مكوبيس_نومبي_سموثينج_سولف_جاكوبي": "mcubes.numpy_smoothing.solve_jacobi",
    "مكوبيس_نومبي_سموثينج_سيجنيد_ديستانك_فونكتيون": "mcubes.numpy_smoothing.signed_distance_function",
    "مكوبيس_نومبي_سموثينج_نومبي_سموث": "mcubes.numpy_smoothing.numpy_smooth",
    "مكوبيس_نومبي_سموثينج_ينيرجي": "mcubes.numpy_smoothing.energy",
    "مكوبيس_يكسبورتير_يكسبورت_ميش": "mcubes.exporter.export_mesh",
    "مكوبيس_يكسبورتير_يكسبورت_وبج": "mcubes.exporter.export_obj",
    "مكوبيس_يكسبورتير_يكسبورت_وف": "mcubes.exporter.export_off",
}

PYMCUBES_CONSTS = {
    "مكوبيس_نومبي_سموثينج_جاكوبي_D_2D": "mcubes.numpy_smoothing.JACOBI_D_2D",
    "مكوبيس_نومبي_سموثينج_جاكوبي_D_3D": "mcubes.numpy_smoothing.JACOBI_D_3D",
}

IMPORT_MODULES = ['mcubes', 'mcubes.exporter', 'mcubes.numpy_smoothing', 'mcubes.smoothing']
IMPORT_CHECK = r"(?<![\w.])(?:mcubes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMCUBES_HELP = [
    "# pymcubes - مكتبة pymcubes للغة APL",
]

_PYMCUBES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymcubes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMCUBES_CONSTS:
        return PYMCUBES_CONSTS[word]
    if word in PYMCUBES_FUNCS:
        return PYMCUBES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMCUBES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMCUBES_TOKEN.sub(_pymcubes_replace, text)
