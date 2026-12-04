"""مولّد تلقائياً — مكتبة gprof2dot لـ APL.

مكتبة gprof2dot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gprof2dot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GPROF2DOT_FUNCS = {
    "جبروف_2_دوت_AXE_بارسير": "gprof2dot.AXEParser",
    "جبروف_2_دوت_AXE_بارسير_بارس": "gprof2dot.AXEParser.parse",
    "جبروف_2_دوت_AXE_بارسير_بارس_دورة_ينتري": "gprof2dot.AXEParser.parse_cycle_entry",
    "جبروف_2_دوت_AXE_بارسير_بارس_فونكتيون_ينتري": "gprof2dot.AXEParser.parse_function_entry",
    "جبروف_2_دوت_AXE_بارسير_بارس_كج": "gprof2dot.AXEParser.parse_cg",
    "جبروف_2_دوت_AXE_بارسير_بارس_كج_ينتري": "gprof2dot.AXEParser.parse_cg_entry",
    "جبروف_2_دوت_AXE_بارسير_ترانسلات": "gprof2dot.AXEParser.translate",
    "جبروف_2_دوت_AXE_بارسير_ريدلين": "gprof2dot.AXEParser.readline",
    "جبروف_2_دوت_H_بروف_بارسير": "gprof2dot.HProfParser",
    "جبروف_2_دوت_H_بروف_بارسير_بارس": "gprof2dot.HProfParser.parse",
    "جبروف_2_دوت_H_بروف_بارسير_بارس_تراسيس": "gprof2dot.HProfParser.parse_traces",
    "جبروف_2_دوت_H_بروف_بارسير_بارس_تراك": "gprof2dot.HProfParser.parse_trace",
    "جبروف_2_دوت_H_بروف_بارسير_بارس_سامبليس": "gprof2dot.HProfParser.parse_samples",
    "جبروف_2_دوت_X_بيرف_بارسير": "gprof2dot.XPerfParser",
    "جبروف_2_دوت_X_بيرف_بارسير_بارس": "gprof2dot.XPerfParser.parse",
    "جبروف_2_دوت_X_بيرف_بارسير_بارس_رو": "gprof2dot.XPerfParser.parse_row",
    "جبروف_2_دوت_X_بيرف_بارسير_بارس_هيدير": "gprof2dot.XPerfParser.parse_header",
    "جبروف_2_دوت_X_بيرف_بارسير_جلب_فونكتيون": "gprof2dot.XPerfParser.get_function",
    "جبروف_2_دوت_أدنى_أقصى_فرق": "gprof2dot.min_max_difference",
    "جبروف_2_دوت_أضف": "gprof2dot.add",
    "جبروف_2_دوت_استدعاء": "gprof2dot.Call",
    "جبروف_2_دوت_اطوِ_بارسير": "gprof2dot.CollapseParser",
    "جبروف_2_دوت_اطوِ_بارسير_بارس": "gprof2dot.CollapseParser.parse",
    "جبروف_2_دوت_اطوِ_بارسير_بارس_يفينت": "gprof2dot.CollapseParser.parse_event",
    "جبروف_2_دوت_بارس_خطأ": "gprof2dot.ParseError",
    "جبروف_2_دوت_بارسير": "gprof2dot.Parser",
    "جبروف_2_دوت_بارسير_بارس": "gprof2dot.Parser.parse",
    "جبروف_2_دوت_بروفيل": "gprof2dot.Profile",
    "جبروف_2_دوت_بروفيل_أضف_دورة": "gprof2dot.Profile.add_cycle",
    "جبروف_2_دوت_بروفيل_أضف_فونكتيون": "gprof2dot.Profile.add_function",
    "جبروف_2_دوت_بروفيل_اجريجات": "gprof2dot.Profile.aggregate",
    "جبروف_2_دوت_بروفيل_استدعاء_راتيوس": "gprof2dot.Profile.call_ratios",
    "جبروف_2_دوت_بروفيل_برون": "gprof2dot.Profile.prune",
    "جبروف_2_دوت_بروفيل_برون_روت": "gprof2dot.Profile.prune_root",
    "جبروف_2_دوت_بروفيل_برون_ليف": "gprof2dot.Profile.prune_leaf",
    "جبروف_2_دوت_بروفيل_برينت_فونكتيون_يدس": "gprof2dot.Profile.printFunctionIds",
    "جبروف_2_دوت_بروفيل_جد_سيكليس": "gprof2dot.Profile.find_cycles",
    "جبروف_2_دوت_بروفيل_جلب_فونكتيون_يد": "gprof2dot.Profile.getFunctionId",
    "جبروف_2_دوت_بروفيل_جلب_فونكتيون_يدس": "gprof2dot.Profile.getFunctionIds",
    "جبروف_2_دوت_بروفيل_راتيو": "gprof2dot.Profile.ratio",
    "جبروف_2_دوت_بروفيل_فاليدات": "gprof2dot.Profile.validate",
    "جبروف_2_دوت_بروفيل_فرّغ": "gprof2dot.Profile.dump",
    "جبروف_2_دوت_بروفيل_ينتيجرات": "gprof2dot.Profile.integrate",
    "جبروف_2_دوت_بستاتس_بارسير": "gprof2dot.PstatsParser",
    "جبروف_2_دوت_بستاتس_بارسير_بارس": "gprof2dot.PstatsParser.parse",
    "جبروف_2_دوت_بستاتس_بارسير_جلب_فونكتيون": "gprof2dot.PstatsParser.get_function",
    "جبروف_2_دوت_بستاتس_بارسير_جلب_فونكتيون_اسم": "gprof2dot.PstatsParser.get_function_name",
    "جبروف_2_دوت_بيرسينتاج": "gprof2dot.percentage",
    "جبروف_2_دوت_بيرف_بارسير": "gprof2dot.PerfParser",
    "جبروف_2_دوت_بيرف_بارسير_بارس": "gprof2dot.PerfParser.parse",
    "جبروف_2_دوت_بيرف_بارسير_بارس_استدعاء": "gprof2dot.PerfParser.parse_call",
    "جبروف_2_دوت_بيرف_بارسير_بارس_كالتشين": "gprof2dot.PerfParser.parse_callchain",
    "جبروف_2_دوت_بيرف_بارسير_بارس_يفينت": "gprof2dot.PerfParser.parse_event",
    "جبروف_2_دوت_بيرف_بارسير_ريدلين": "gprof2dot.PerfParser.readline",
    "جبروف_2_دوت_تيميس": "gprof2dot.times",
    "جبروف_2_دوت_ثيم": "gprof2dot.Theme",
    "جبروف_2_دوت_ثيم_جراف_بجكولور": "gprof2dot.Theme.graph_bgcolor",
    "جبروف_2_دوت_ثيم_جراف_فونتكولور": "gprof2dot.Theme.graph_fontcolor",
    "جبروف_2_دوت_ثيم_جراف_فونتنام": "gprof2dot.Theme.graph_fontname",
    "جبروف_2_دوت_ثيم_فونتسيز": "gprof2dot.Theme.fontsize",
    "جبروف_2_دوت_ثيم_كولور": "gprof2dot.Theme.color",
    "جبروف_2_دوت_ثيم_نود_بجكولور": "gprof2dot.Theme.node_bgcolor",
    "جبروف_2_دوت_ثيم_نود_ستيل": "gprof2dot.Theme.node_style",
    "جبروف_2_دوت_ثيم_نود_فجكولور": "gprof2dot.Theme.node_fgcolor",
    "جبروف_2_دوت_ثيم_نود_فونتسيز": "gprof2dot.Theme.node_fontsize",
    "جبروف_2_دوت_ثيم_هسل_إلى_رجب": "gprof2dot.Theme.hsl_to_rgb",
    "جبروف_2_دوت_ثيم_يدج_اروسيز": "gprof2dot.Theme.edge_arrowsize",
    "جبروف_2_دوت_ثيم_يدج_بينويدث": "gprof2dot.Theme.edge_penwidth",
    "جبروف_2_دوت_ثيم_يدج_فونتسيز": "gprof2dot.Theme.edge_fontsize",
    "جبروف_2_دوت_ثيم_يدج_كولور": "gprof2dot.Theme.edge_color",
    "جبروف_2_دوت_جبروف_بارسير": "gprof2dot.GprofParser",
    "جبروف_2_دوت_جبروف_بارسير_بارس": "gprof2dot.GprofParser.parse",
    "جبروف_2_دوت_جبروف_بارسير_بارس_دورة_ينتري": "gprof2dot.GprofParser.parse_cycle_entry",
    "جبروف_2_دوت_جبروف_بارسير_بارس_فونكتيون_ينتري": "gprof2dot.GprofParser.parse_function_entry",
    "جبروف_2_دوت_جبروف_بارسير_بارس_كج": "gprof2dot.GprofParser.parse_cg",
    "جبروف_2_دوت_جبروف_بارسير_بارس_كج_ينتري": "gprof2dot.GprofParser.parse_cg_entry",
    "جبروف_2_دوت_جبروف_بارسير_ترانسلات": "gprof2dot.GprofParser.translate",
    "جبروف_2_دوت_جبروف_بارسير_ريدلين": "gprof2dot.GprofParser.readline",
    "جبروف_2_دوت_جسون_بارسير": "gprof2dot.JsonParser",
    "جبروف_2_دوت_جسون_بارسير_بارس": "gprof2dot.JsonParser.parse",
    "جبروف_2_دوت_دتراك_بارسير": "gprof2dot.DtraceParser",
    "جبروف_2_دوت_دتراك_بارسير_بارس": "gprof2dot.DtraceParser.parse",
    "جبروف_2_دوت_دتراك_بارسير_بارس_استدعاء": "gprof2dot.DtraceParser.parse_call",
    "جبروف_2_دوت_دتراك_بارسير_بارس_كالتشين": "gprof2dot.DtraceParser.parse_callchain",
    "جبروف_2_دوت_دتراك_بارسير_بارس_يفينت": "gprof2dot.DtraceParser.parse_event",
    "جبروف_2_دوت_دتراك_بارسير_ريدلين": "gprof2dot.DtraceParser.readline",
    "جبروف_2_دوت_دوت_وريتير": "gprof2dot.DotWriter",
    "جبروف_2_دوت_دوت_وريتير_اتر": "gprof2dot.DotWriter.attr",
    "جبروف_2_دوت_دوت_وريتير_اتر_قائمة": "gprof2dot.DotWriter.attr_list",
    "جبروف_2_دوت_دوت_وريتير_اكتب": "gprof2dot.DotWriter.write",
    "جبروف_2_دوت_دوت_وريتير_بداية_جراف": "gprof2dot.DotWriter.begin_graph",
    "جبروف_2_دوت_دوت_وريتير_جراف": "gprof2dot.DotWriter.graph",
    "جبروف_2_دوت_دوت_وريتير_جرافس_كومبار": "gprof2dot.DotWriter.graphs_compare",
    "جبروف_2_دوت_دوت_وريتير_كولور": "gprof2dot.DotWriter.color",
    "جبروف_2_دوت_دوت_وريتير_نهاية_جراف": "gprof2dot.DotWriter.end_graph",
    "جبروف_2_دوت_دوت_وريتير_نود": "gprof2dot.DotWriter.node",
    "جبروف_2_دوت_دوت_وريتير_نود_يد": "gprof2dot.DotWriter.node_id",
    "جبروف_2_دوت_دوت_وريتير_وراب_فونكتيون_اسم": "gprof2dot.DotWriter.wrap_function_name",
    "جبروف_2_دوت_دوت_وريتير_يد": "gprof2dot.DotWriter.id",
    "جبروف_2_دوت_دوت_وريتير_يدج": "gprof2dot.DotWriter.edge",
    "جبروف_2_دوت_دوت_وريتير_يسكاب": "gprof2dot.DotWriter.escape",
    "جبروف_2_دوت_دورة": "gprof2dot.Cycle",
    "جبروف_2_دوت_دورة_أضف_فونكتيون": "gprof2dot.Cycle.add_function",
    "جبروف_2_دوت_راتيو": "gprof2dot.ratio",
    "جبروف_2_دوت_راوند_فرق": "gprof2dot.round_difference",
    "جبروف_2_دوت_ريسكال_فرق": "gprof2dot.rescale_difference",
    "جبروف_2_دوت_ستروكت": "gprof2dot.Struct",
    "جبروف_2_دوت_سطر_بارسير": "gprof2dot.LineParser",
    "جبروف_2_دوت_سطر_بارسير_استهلك": "gprof2dot.LineParser.consume",
    "جبروف_2_دوت_سطر_بارسير_ريدلين": "gprof2dot.LineParser.readline",
    "جبروف_2_دوت_سطر_بارسير_لوكاهيد": "gprof2dot.LineParser.lookahead",
    "جبروف_2_دوت_سطر_بارسير_يوف": "gprof2dot.LineParser.eof",
    "جبروف_2_دوت_سليبي_بارسير": "gprof2dot.SleepyParser",
    "جبروف_2_دوت_سليبي_بارسير_افتح_ينتري": "gprof2dot.SleepyParser.openEntry",
    "جبروف_2_دوت_سليبي_بارسير_بارس": "gprof2dot.SleepyParser.parse",
    "جبروف_2_دوت_سليبي_بارسير_بارس_سيمبولس": "gprof2dot.SleepyParser.parse_symbols",
    "جبروف_2_دوت_سليبي_بارسير_بارس_كالستاكس": "gprof2dot.SleepyParser.parse_callstacks",
    "جبروف_2_دوت_سيسبروف_بارسير": "gprof2dot.SysprofParser",
    "جبروف_2_دوت_سيسبروف_بارسير_بارس": "gprof2dot.SysprofParser.parse",
    "جبروف_2_دوت_سيسبروف_بارسير_بارس_عناصر": "gprof2dot.SysprofParser.parse_items",
    "جبروف_2_دوت_سيسبروف_بارسير_بارس_عنصر": "gprof2dot.SysprofParser.parse_item",
    "جبروف_2_دوت_سيسبروف_بارسير_بارس_قيم": "gprof2dot.SysprofParser.parse_values",
    "جبروف_2_دوت_سيسبروف_بارسير_بارس_قيمة": "gprof2dot.SysprofParser.parse_value",
    "جبروف_2_دوت_سيسبروف_بارسير_بويلد_بروفيل": "gprof2dot.SysprofParser.build_profile",
    "جبروف_2_دوت_طبيعي_اربط": "gprof2dot.naturalJoin",
    "جبروف_2_دوت_فمتيم": "gprof2dot.fmttime",
    "جبروف_2_دوت_فونكتيون": "gprof2dot.Function",
    "جبروف_2_دوت_فونكتيون_أضف_استدعاء": "gprof2dot.Function.add_call",
    "جبروف_2_دوت_فونكتيون_جلب_استدعاء": "gprof2dot.Function.get_call",
    "جبروف_2_دوت_فونكتيون_ستريبيد_اسم": "gprof2dot.Function.stripped_name",
    "جبروف_2_دوت_فونكتيون_فرّغ": "gprof2dot.Function.dump",
    "جبروف_2_دوت_فيل": "gprof2dot.fail",
    "جبروف_2_دوت_كالجريند_بارسير": "gprof2dot.CallgrindParser",
    "جبروف_2_دوت_كالجريند_بارسير_بارس": "gprof2dot.CallgrindParser.parse",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_اسوسياتيون_سبيك": "gprof2dot.CallgrindParser.parse_association_spec",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_بودي_سطر": "gprof2dot.CallgrindParser.parse_body_line",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_بوسيتيون_سبيك": "gprof2dot.CallgrindParser.parse_position_spec",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_جزء": "gprof2dot.CallgrindParser.parse_part",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_جزء_ديتيل": "gprof2dot.CallgrindParser.parse_part_detail",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_ديسكريبتيون": "gprof2dot.CallgrindParser.parse_description",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_كوست_سطر": "gprof2dot.CallgrindParser.parse_cost_line",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_كوست_سطر_ديف": "gprof2dot.CallgrindParser.parse_cost_line_def",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_كوست_سوماري": "gprof2dot.CallgrindParser.parse_cost_summary",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_كومينت": "gprof2dot.CallgrindParser.parse_comment",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_مفاتيح": "gprof2dot.CallgrindParser.parse_keys",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_مفتاح": "gprof2dot.CallgrindParser.parse_key",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_هيدير_سطر": "gprof2dot.CallgrindParser.parse_header_line",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_يفينت_سبيسيفيكاتيون": "gprof2dot.CallgrindParser.parse_event_specification",
    "جبروف_2_دوت_كالجريند_بارسير_بارس_يمبتي": "gprof2dot.CallgrindParser.parse_empty",
    "جبروف_2_دوت_كالجريند_بارسير_جلب_فونكتيون": "gprof2dot.CallgrindParser.get_function",
    "جبروف_2_دوت_كالجريند_بارسير_جلب_كالي": "gprof2dot.CallgrindParser.get_callee",
    "جبروف_2_دوت_كالجريند_بارسير_ريدلين": "gprof2dot.CallgrindParser.readline",
    "جبروف_2_دوت_كالجريند_بارسير_ماك_فونكتيون": "gprof2dot.CallgrindParser.make_function",
    "جبروف_2_دوت_كسمل_بارسير": "gprof2dot.XmlParser",
    "جبروف_2_دوت_كسمل_بارسير_استهلك": "gprof2dot.XmlParser.consume",
    "جبروف_2_دوت_كسمل_بارسير_تشاراكتير_بيانات": "gprof2dot.XmlParser.character_data",
    "جبروف_2_دوت_كسمل_بارسير_طابق_يليمينت_بدء": "gprof2dot.XmlParser.match_element_start",
    "جبروف_2_دوت_كسمل_بارسير_طابق_يليمينت_نهاية": "gprof2dot.XmlParser.match_element_end",
    "جبروف_2_دوت_كسمل_بارسير_يليمينت_بدء": "gprof2dot.XmlParser.element_start",
    "جبروف_2_دوت_كسمل_بارسير_يليمينت_نهاية": "gprof2dot.XmlParser.element_end",
    "جبروف_2_دوت_كسمل_توكين": "gprof2dot.XmlToken",
    "جبروف_2_دوت_كسمل_توكين_ميسماتش": "gprof2dot.XmlTokenMismatch",
    "جبروف_2_دوت_كسمل_توكينيزير": "gprof2dot.XmlTokenizer",
    "جبروف_2_دوت_كسمل_توكينيزير_التالي": "gprof2dot.XmlTokenizer.next",
    "جبروف_2_دوت_كسمل_توكينيزير_بوس": "gprof2dot.XmlTokenizer.pos",
    "جبروف_2_دوت_كسمل_توكينيزير_فينيش_تشاراكتير_بيانات": "gprof2dot.XmlTokenizer.finish_character_data",
    "جبروف_2_دوت_كسمل_توكينيزير_هاندل_تشاراكتير_بيانات": "gprof2dot.XmlTokenizer.handle_character_data",
    "جبروف_2_دوت_كسمل_توكينيزير_هاندل_يليمينت_بدء": "gprof2dot.XmlTokenizer.handle_element_start",
    "جبروف_2_دوت_كسمل_توكينيزير_هاندل_يليمينت_نهاية": "gprof2dot.XmlTokenizer.handle_element_end",
    "جبروف_2_دوت_مرتب_يتيريتيمس": "gprof2dot.sorted_iteritems",
    "جبروف_2_دوت_مين": "gprof2dot.main",
    "جبروف_2_دوت_وبجيكت": "gprof2dot.Object",
    "جبروف_2_دوت_وبروفيل_بارسير": "gprof2dot.OprofileParser",
    "جبروف_2_دوت_وبروفيل_بارسير_أضف_ينتري": "gprof2dot.OprofileParser.add_entry",
    "جبروف_2_دوت_وبروفيل_بارسير_بارس": "gprof2dot.OprofileParser.parse",
    "جبروف_2_دوت_وبروفيل_بارسير_بارس_سوبينتري": "gprof2dot.OprofileParser.parse_subentry",
    "جبروف_2_دوت_وبروفيل_بارسير_بارس_سوبينتريس": "gprof2dot.OprofileParser.parse_subentries",
    "جبروف_2_دوت_وبروفيل_بارسير_بارس_هيدير": "gprof2dot.OprofileParser.parse_header",
    "جبروف_2_دوت_وبروفيل_بارسير_بارس_ينتري": "gprof2dot.OprofileParser.parse_entry",
    "جبروف_2_دوت_وبروفيل_بارسير_حدّث_سوبينتريس_قاموس": "gprof2dot.OprofileParser.update_subentries_dict",
    "جبروف_2_دوت_وبروفيل_بارسير_سكيب_سيباراتور": "gprof2dot.OprofileParser.skip_separator",
    "جبروف_2_دوت_وبروفيل_بارسير_طابق_بريماري": "gprof2dot.OprofileParser.match_primary",
    "جبروف_2_دوت_وبروفيل_بارسير_طابق_سيباراتور": "gprof2dot.OprofileParser.match_separator",
    "جبروف_2_دوت_وبروفيل_بارسير_طابق_سيكونداري": "gprof2dot.OprofileParser.match_secondary",
    "جبروف_2_دوت_وبروفيل_بارسير_طابق_هيدير": "gprof2dot.OprofileParser.match_header",
    "جبروف_2_دوت_ونديفينيد_يفينت": "gprof2dot.UndefinedEvent",
    "جبروف_2_دوت_يفينت": "gprof2dot.Event",
    "جبروف_2_دوت_يفينت_اجريجات": "gprof2dot.Event.aggregate",
    "جبروف_2_دوت_يفينت_فورمات": "gprof2dot.Event.format",
    "جبروف_2_دوت_يفينت_نول": "gprof2dot.Event.null",
}

GPROF2DOT_CONSTS = {
    "جبروف_2_دوت_XML_EOF": "gprof2dot.XML_EOF",
    "جبروف_2_دوت_XML_تشاراكتير_DATA": "gprof2dot.XML_CHARACTER_DATA",
    "جبروف_2_دوت_XML_يليمينت_END": "gprof2dot.XML_ELEMENT_END",
    "جبروف_2_دوت_XML_يليمينت_START": "gprof2dot.XML_ELEMENT_START",
    "جبروف_2_دوت_مولتيبليكاتيون_SIGN": "gprof2dot.MULTIPLICATION_SIGN",
}

IMPORT_MODULES = ['gprof2dot']
IMPORT_CHECK = r"(?<![\w.])(?:gprof2dot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GPROF2DOT_HELP = [
    "# gprof2dot - مكتبة gprof2dot للغة APL",
]

_GPROF2DOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gprof2dot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GPROF2DOT_CONSTS:
        return GPROF2DOT_CONSTS[word]
    if word in GPROF2DOT_FUNCS:
        return GPROF2DOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GPROF2DOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GPROF2DOT_TOKEN.sub(_gprof2dot_replace, text)
