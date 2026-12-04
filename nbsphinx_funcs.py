"""مولّد تلقائياً — مكتبة nbsphinx لـ APL.

مكتبة nbsphinx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nbsphinx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NBSPHINX_FUNCS = {
    "نبسفينكس_إعداد_ينيتيد": "nbsphinx.config_inited",
    "نبسفينكس_إنشاء_دومين_وبجيكت_لابيلس": "nbsphinx.CreateDomainObjectLabels",
    "نبسفينكس_إنشاء_دومين_وبجيكت_لابيلس_ابلي": "nbsphinx.CreateDomainObjectLabels.apply",
    "نبسفينكس_إنشاء_سيكتيون_لابيلس": "nbsphinx.CreateSectionLabels",
    "نبسفينكس_إنشاء_سيكتيون_لابيلس_ابلي": "nbsphinx.CreateSectionLabels.apply",
    "نبسفينكس_إنشاء_نوتيبوك_سيكتيون_انتشورس": "nbsphinx.CreateNotebookSectionAnchors",
    "نبسفينكس_إنشاء_نوتيبوك_سيكتيون_انتشورس_ابلي": "nbsphinx.CreateNotebookSectionAnchors.apply",
    "نبسفينكس_ادمونيتيون_نود": "nbsphinx.AdmonitionNode",
    "نبسفينكس_انسخ_لينكيد_فيليس": "nbsphinx.CopyLinkedFiles",
    "نبسفينكس_انسخ_لينكيد_فيليس_ابلي": "nbsphinx.CopyLinkedFiles.apply",
    "نبسفينكس_باتشيد_توكتري_ريسولف": "nbsphinx.patched_toctree_resolve",
    "نبسفينكس_باكواردس_كومبات_وفيروريت": "nbsphinx.backwards_compat_overwrite",
    "نبسفينكس_باندوك": "nbsphinx.pandoc",
    "نبسفينكس_بويلدير_ينيتيد": "nbsphinx.builder_inited",
    "نبسفينكس_جاليري_توك": "nbsphinx.GalleryToc",
    "نبسفينكس_جاليري_نود": "nbsphinx.GalleryNode",
    "نبسفينكس_جلب_حجم_فروم_يماجيس": "nbsphinx.GetSizeFromImages",
    "نبسفينكس_جلب_حجم_فروم_يماجيس_طابق": "nbsphinx.GetSizeFromImages.match",
    "نبسفينكس_جلب_حجم_فروم_يماجيس_هاندل": "nbsphinx.GetSizeFromImages.handle",
    "نبسفينكس_حمّل_ريكويريجس": "nbsphinx.load_requirejs",
    "نبسفينكس_دو_نوثينج": "nbsphinx.do_nothing",
    "نبسفينكس_دوكتري_ريسولفيد": "nbsphinx.doctree_resolved",
    "نبسفينكس_دومي_توك_تري": "nbsphinx.DummyTocTree",
    "نبسفينكس_ديبارت_ادمونيتيون_لاتيكس": "nbsphinx.depart_admonition_latex",
    "نبسفينكس_ديبارت_ادمونيتيون_نص": "nbsphinx.depart_admonition_text",
    "نبسفينكس_ديبارت_ادمونيتيون_هتمل": "nbsphinx.depart_admonition_html",
    "نبسفينكس_ديبارت_جاليري_هتمل": "nbsphinx.depart_gallery_html",
    "نبسفينكس_ديبارت_فانسياوتبوت_لاتيكس": "nbsphinx.depart_fancyoutput_latex",
    "نبسفينكس_ديبارت_كوديري_لاتيكس": "nbsphinx.depart_codearea_latex",
    "نبسفينكس_ديبارت_كوديري_هتمل": "nbsphinx.depart_codearea_html",
    "نبسفينكس_ريبلاك_اليرت_ديفس": "nbsphinx.ReplaceAlertDivs",
    "نبسفينكس_ريبلاك_اليرت_ديفس_ابلي": "nbsphinx.ReplaceAlertDivs.apply",
    "نبسفينكس_ريوريت_لوكال_لينكس": "nbsphinx.RewriteLocalLinks",
    "نبسفينكس_ريوريت_لوكال_لينكس_ابلي": "nbsphinx.RewriteLocalLinks.apply",
    "نبسفينكس_سيتاتيون_بارسير": "nbsphinx.CitationParser",
    "نبسفينكس_سيتاتيون_بارسير_ريسيت": "nbsphinx.CitationParser.reset",
    "نبسفينكس_سيتاتيون_بارسير_هاندل_ستارتاج": "nbsphinx.CitationParser.handle_starttag",
    "نبسفينكس_سيتاتيون_بارسير_هاندل_ستارتيندتاج": "nbsphinx.CitationParser.handle_startendtag",
    "نبسفينكس_سيتاتيون_بارسير_هاندل_يندتاج": "nbsphinx.CitationParser.handle_endtag",
    "نبسفينكس_سيتوب": "nbsphinx.setup",
    "نبسفينكس_ضبط_علم_إلى_أضف_ماثجاكس": "nbsphinx.set_flag_to_add_mathjax",
    "نبسفينكس_فانسي_اوتبوت_نود": "nbsphinx.FancyOutputNode",
    "نبسفينكس_فورك_يكواتيونس": "nbsphinx.ForceEquations",
    "نبسفينكس_فورك_يكواتيونس_ابلي": "nbsphinx.ForceEquations.apply",
    "نبسفينكس_فيسيت_ادمونيتيون_لاتيكس": "nbsphinx.visit_admonition_latex",
    "نبسفينكس_فيسيت_ادمونيتيون_نص": "nbsphinx.visit_admonition_text",
    "نبسفينكس_فيسيت_ادمونيتيون_هتمل": "nbsphinx.visit_admonition_html",
    "نبسفينكس_فيسيت_فانسياوتبوت_لاتيكس": "nbsphinx.visit_fancyoutput_latex",
    "نبسفينكس_فيسيت_كوديري_لاتيكس": "nbsphinx.visit_codearea_latex",
    "نبسفينكس_كود_اري_نود": "nbsphinx.CodeAreaNode",
    "نبسفينكس_كونفيرت_باندوك": "nbsphinx.convert_pandoc",
    "نبسفينكس_ماركدون_2_رست": "nbsphinx.markdown2rst",
    "نبسفينكس_نب_اوتبوت": "nbsphinx.NbOutput",
    "نبسفينكس_نب_اوتبوت_شغّل": "nbsphinx.NbOutput.run",
    "نبسفينكس_نب_جاليري": "nbsphinx.NbGallery",
    "نبسفينكس_نب_جاليري_شغّل": "nbsphinx.NbGallery.run",
    "نبسفينكس_نب_لينك_جاليري": "nbsphinx.NbLinkGallery",
    "نبسفينكس_نب_معلومات": "nbsphinx.NbInfo",
    "نبسفينكس_نب_وارنينج": "nbsphinx.NbWarning",
    "نبسفينكس_نب_ينبوت": "nbsphinx.NbInput",
    "نبسفينكس_نب_ينبوت_شغّل": "nbsphinx.NbInput.run",
    "نبسفينكس_نوتيبوك_بارسير": "nbsphinx.NotebookParser",
    "نبسفينكس_نوتيبوك_بارسير_بارس": "nbsphinx.NotebookParser.parse",
    "نبسفينكس_نوتيبوك_بارسير_جلب_ترانسفورمس": "nbsphinx.NotebookParser.get_transforms",
    "نبسفينكس_نوتيبوك_خطأ": "nbsphinx.NotebookError",
    "نبسفينكس_هتمل_باج_كونتيكست": "nbsphinx.html_page_context",
    "نبسفينكس_هتمل_كوليكت_باجيس": "nbsphinx.html_collect_pages",
    "نبسفينكس_يكسبورتير": "nbsphinx.Exporter",
    "نبسفينكس_يكسبورتير_فروم_نوتيبوك_نود": "nbsphinx.Exporter.from_notebook_node",
    "نبسفينكس_يمج_بارسير": "nbsphinx.ImgParser",
    "نبسفينكس_يمج_بارسير_ريسيت": "nbsphinx.ImgParser.reset",
    "نبسفينكس_يمج_بارسير_هاندل_ستارتاج": "nbsphinx.ImgParser.handle_starttag",
    "نبسفينكس_يمج_بارسير_هاندل_ستارتيندتاج": "nbsphinx.ImgParser.handle_startendtag",
    "نبسفينكس_ينف_بورج_دوك": "nbsphinx.env_purge_doc",
    "نبسفينكس_ينف_ميرج_معلومات": "nbsphinx.env_merge_info",
    "نبسفينكس_ينف_وبداتيد": "nbsphinx.env_updated",
}

NBSPHINX_CONSTS = {
    "نبسفينكس_RST_تيمبلات": "nbsphinx.RST_TEMPLATE",
}

IMPORT_MODULES = ['nbsphinx']
IMPORT_CHECK = r"(?<![\w.])(?:nbsphinx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NBSPHINX_HELP = [
    "# nbsphinx - مكتبة nbsphinx للغة APL",
]

_NBSPHINX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nbsphinx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NBSPHINX_CONSTS:
        return NBSPHINX_CONSTS[word]
    if word in NBSPHINX_FUNCS:
        return NBSPHINX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NBSPHINX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NBSPHINX_TOKEN.sub(_nbsphinx_replace, text)
