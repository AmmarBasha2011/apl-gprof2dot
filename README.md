# مكتبة gprof2dot للغة APL

مكتبة gprof2dot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gprof2dot`.

## التثبيت

```
عمار مكتبة تحميل gprof2dot
```

أو من داخل مشروعك:

```apl
استورد gprof2dot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gprof2dot`، فلازم تكون متسطبة:

```
pip install gprof2dot
```

## الكلمات اللي بتضيفها

**195 عنصراً عربياً** (الدوال: 190، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جبروف_2_دوت_AXE_بارسير` | `gprof2dot.AXEParser` | دالة |
| `جبروف_2_دوت_AXE_بارسير_بارس` | `gprof2dot.AXEParser.parse` | دالة |
| `جبروف_2_دوت_AXE_بارسير_بارس_دورة_ينتري` | `gprof2dot.AXEParser.parse_cycle_entry` | دالة |
| `جبروف_2_دوت_AXE_بارسير_بارس_فونكتيون_ينتري` | `gprof2dot.AXEParser.parse_function_entry` | دالة |
| `جبروف_2_دوت_AXE_بارسير_بارس_كج` | `gprof2dot.AXEParser.parse_cg` | دالة |
| `جبروف_2_دوت_AXE_بارسير_بارس_كج_ينتري` | `gprof2dot.AXEParser.parse_cg_entry` | دالة |
| `جبروف_2_دوت_AXE_بارسير_ترانسلات` | `gprof2dot.AXEParser.translate` | دالة |
| `جبروف_2_دوت_AXE_بارسير_ريدلين` | `gprof2dot.AXEParser.readline` | دالة |
| `جبروف_2_دوت_H_بروف_بارسير` | `gprof2dot.HProfParser` | دالة |
| `جبروف_2_دوت_H_بروف_بارسير_بارس` | `gprof2dot.HProfParser.parse` | دالة |
| `جبروف_2_دوت_H_بروف_بارسير_بارس_تراسيس` | `gprof2dot.HProfParser.parse_traces` | دالة |
| `جبروف_2_دوت_H_بروف_بارسير_بارس_تراك` | `gprof2dot.HProfParser.parse_trace` | دالة |
| `جبروف_2_دوت_H_بروف_بارسير_بارس_سامبليس` | `gprof2dot.HProfParser.parse_samples` | دالة |
| `جبروف_2_دوت_X_بيرف_بارسير` | `gprof2dot.XPerfParser` | دالة |
| `جبروف_2_دوت_X_بيرف_بارسير_بارس` | `gprof2dot.XPerfParser.parse` | دالة |
| `جبروف_2_دوت_X_بيرف_بارسير_بارس_رو` | `gprof2dot.XPerfParser.parse_row` | دالة |
| `جبروف_2_دوت_X_بيرف_بارسير_بارس_هيدير` | `gprof2dot.XPerfParser.parse_header` | دالة |
| `جبروف_2_دوت_X_بيرف_بارسير_جلب_فونكتيون` | `gprof2dot.XPerfParser.get_function` | دالة |
| `جبروف_2_دوت_أدنى_أقصى_فرق` | `gprof2dot.min_max_difference` | دالة |
| `جبروف_2_دوت_أضف` | `gprof2dot.add` | دالة |
| `جبروف_2_دوت_استدعاء` | `gprof2dot.Call` | دالة |
| `جبروف_2_دوت_اطوِ_بارسير` | `gprof2dot.CollapseParser` | دالة |
| `جبروف_2_دوت_اطوِ_بارسير_بارس` | `gprof2dot.CollapseParser.parse` | دالة |
| `جبروف_2_دوت_اطوِ_بارسير_بارس_يفينت` | `gprof2dot.CollapseParser.parse_event` | دالة |
| `جبروف_2_دوت_بارس_خطأ` | `gprof2dot.ParseError` | دالة |
| `جبروف_2_دوت_بارسير` | `gprof2dot.Parser` | دالة |
| `جبروف_2_دوت_بارسير_بارس` | `gprof2dot.Parser.parse` | دالة |
| `جبروف_2_دوت_بروفيل` | `gprof2dot.Profile` | دالة |
| `جبروف_2_دوت_بروفيل_أضف_دورة` | `gprof2dot.Profile.add_cycle` | دالة |
| `جبروف_2_دوت_بروفيل_أضف_فونكتيون` | `gprof2dot.Profile.add_function` | دالة |
| `جبروف_2_دوت_بروفيل_اجريجات` | `gprof2dot.Profile.aggregate` | دالة |
| `جبروف_2_دوت_بروفيل_استدعاء_راتيوس` | `gprof2dot.Profile.call_ratios` | دالة |
| `جبروف_2_دوت_بروفيل_برون` | `gprof2dot.Profile.prune` | دالة |
| `جبروف_2_دوت_بروفيل_برون_روت` | `gprof2dot.Profile.prune_root` | دالة |
| `جبروف_2_دوت_بروفيل_برون_ليف` | `gprof2dot.Profile.prune_leaf` | دالة |
| `جبروف_2_دوت_بروفيل_برينت_فونكتيون_يدس` | `gprof2dot.Profile.printFunctionIds` | دالة |
| `جبروف_2_دوت_بروفيل_جد_سيكليس` | `gprof2dot.Profile.find_cycles` | دالة |
| `جبروف_2_دوت_بروفيل_جلب_فونكتيون_يد` | `gprof2dot.Profile.getFunctionId` | دالة |
| `جبروف_2_دوت_بروفيل_جلب_فونكتيون_يدس` | `gprof2dot.Profile.getFunctionIds` | دالة |
| `جبروف_2_دوت_بروفيل_راتيو` | `gprof2dot.Profile.ratio` | دالة |
| `جبروف_2_دوت_بروفيل_فاليدات` | `gprof2dot.Profile.validate` | دالة |
| `جبروف_2_دوت_بروفيل_فرّغ` | `gprof2dot.Profile.dump` | دالة |
| `جبروف_2_دوت_بروفيل_ينتيجرات` | `gprof2dot.Profile.integrate` | دالة |
| `جبروف_2_دوت_بستاتس_بارسير` | `gprof2dot.PstatsParser` | دالة |
| `جبروف_2_دوت_بستاتس_بارسير_بارس` | `gprof2dot.PstatsParser.parse` | دالة |
| `جبروف_2_دوت_بستاتس_بارسير_جلب_فونكتيون` | `gprof2dot.PstatsParser.get_function` | دالة |
| `جبروف_2_دوت_بستاتس_بارسير_جلب_فونكتيون_اسم` | `gprof2dot.PstatsParser.get_function_name` | دالة |
| `جبروف_2_دوت_بيرسينتاج` | `gprof2dot.percentage` | دالة |
| `جبروف_2_دوت_بيرف_بارسير` | `gprof2dot.PerfParser` | دالة |
| `جبروف_2_دوت_بيرف_بارسير_بارس` | `gprof2dot.PerfParser.parse` | دالة |
| `جبروف_2_دوت_بيرف_بارسير_بارس_استدعاء` | `gprof2dot.PerfParser.parse_call` | دالة |
| `جبروف_2_دوت_بيرف_بارسير_بارس_كالتشين` | `gprof2dot.PerfParser.parse_callchain` | دالة |
| `جبروف_2_دوت_بيرف_بارسير_بارس_يفينت` | `gprof2dot.PerfParser.parse_event` | دالة |
| `جبروف_2_دوت_بيرف_بارسير_ريدلين` | `gprof2dot.PerfParser.readline` | دالة |
| `جبروف_2_دوت_تيميس` | `gprof2dot.times` | دالة |
| `جبروف_2_دوت_ثيم` | `gprof2dot.Theme` | دالة |
| `جبروف_2_دوت_ثيم_جراف_بجكولور` | `gprof2dot.Theme.graph_bgcolor` | دالة |
| `جبروف_2_دوت_ثيم_جراف_فونتكولور` | `gprof2dot.Theme.graph_fontcolor` | دالة |
| `جبروف_2_دوت_ثيم_جراف_فونتنام` | `gprof2dot.Theme.graph_fontname` | دالة |
| `جبروف_2_دوت_ثيم_فونتسيز` | `gprof2dot.Theme.fontsize` | دالة |
| `جبروف_2_دوت_ثيم_كولور` | `gprof2dot.Theme.color` | دالة |
| `جبروف_2_دوت_ثيم_نود_بجكولور` | `gprof2dot.Theme.node_bgcolor` | دالة |
| `جبروف_2_دوت_ثيم_نود_ستيل` | `gprof2dot.Theme.node_style` | دالة |
| `جبروف_2_دوت_ثيم_نود_فجكولور` | `gprof2dot.Theme.node_fgcolor` | دالة |
| `جبروف_2_دوت_ثيم_نود_فونتسيز` | `gprof2dot.Theme.node_fontsize` | دالة |
| `جبروف_2_دوت_ثيم_هسل_إلى_رجب` | `gprof2dot.Theme.hsl_to_rgb` | دالة |
| `جبروف_2_دوت_ثيم_يدج_اروسيز` | `gprof2dot.Theme.edge_arrowsize` | دالة |
| `جبروف_2_دوت_ثيم_يدج_بينويدث` | `gprof2dot.Theme.edge_penwidth` | دالة |
| `جبروف_2_دوت_ثيم_يدج_فونتسيز` | `gprof2dot.Theme.edge_fontsize` | دالة |
| `جبروف_2_دوت_ثيم_يدج_كولور` | `gprof2dot.Theme.edge_color` | دالة |
| `جبروف_2_دوت_جبروف_بارسير` | `gprof2dot.GprofParser` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_بارس` | `gprof2dot.GprofParser.parse` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_بارس_دورة_ينتري` | `gprof2dot.GprofParser.parse_cycle_entry` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_بارس_فونكتيون_ينتري` | `gprof2dot.GprofParser.parse_function_entry` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_بارس_كج` | `gprof2dot.GprofParser.parse_cg` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_بارس_كج_ينتري` | `gprof2dot.GprofParser.parse_cg_entry` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_ترانسلات` | `gprof2dot.GprofParser.translate` | دالة |
| `جبروف_2_دوت_جبروف_بارسير_ريدلين` | `gprof2dot.GprofParser.readline` | دالة |
| `جبروف_2_دوت_جسون_بارسير` | `gprof2dot.JsonParser` | دالة |
| `جبروف_2_دوت_جسون_بارسير_بارس` | `gprof2dot.JsonParser.parse` | دالة |
| `جبروف_2_دوت_دتراك_بارسير` | `gprof2dot.DtraceParser` | دالة |
| `جبروف_2_دوت_دتراك_بارسير_بارس` | `gprof2dot.DtraceParser.parse` | دالة |
| `جبروف_2_دوت_دتراك_بارسير_بارس_استدعاء` | `gprof2dot.DtraceParser.parse_call` | دالة |
| `جبروف_2_دوت_دتراك_بارسير_بارس_كالتشين` | `gprof2dot.DtraceParser.parse_callchain` | دالة |
| `جبروف_2_دوت_دتراك_بارسير_بارس_يفينت` | `gprof2dot.DtraceParser.parse_event` | دالة |
| `جبروف_2_دوت_دتراك_بارسير_ريدلين` | `gprof2dot.DtraceParser.readline` | دالة |
| `جبروف_2_دوت_دوت_وريتير` | `gprof2dot.DotWriter` | دالة |
| `جبروف_2_دوت_دوت_وريتير_اتر` | `gprof2dot.DotWriter.attr` | دالة |
| `جبروف_2_دوت_دوت_وريتير_اتر_قائمة` | `gprof2dot.DotWriter.attr_list` | دالة |
| `جبروف_2_دوت_دوت_وريتير_اكتب` | `gprof2dot.DotWriter.write` | دالة |
| `جبروف_2_دوت_دوت_وريتير_بداية_جراف` | `gprof2dot.DotWriter.begin_graph` | دالة |
| `جبروف_2_دوت_دوت_وريتير_جراف` | `gprof2dot.DotWriter.graph` | دالة |
| `جبروف_2_دوت_دوت_وريتير_جرافس_كومبار` | `gprof2dot.DotWriter.graphs_compare` | دالة |
| `جبروف_2_دوت_دوت_وريتير_كولور` | `gprof2dot.DotWriter.color` | دالة |
| `جبروف_2_دوت_دوت_وريتير_نهاية_جراف` | `gprof2dot.DotWriter.end_graph` | دالة |
| `جبروف_2_دوت_دوت_وريتير_نود` | `gprof2dot.DotWriter.node` | دالة |
| `جبروف_2_دوت_دوت_وريتير_نود_يد` | `gprof2dot.DotWriter.node_id` | دالة |
| `جبروف_2_دوت_دوت_وريتير_وراب_فونكتيون_اسم` | `gprof2dot.DotWriter.wrap_function_name` | دالة |
| `جبروف_2_دوت_دوت_وريتير_يد` | `gprof2dot.DotWriter.id` | دالة |
| `جبروف_2_دوت_دوت_وريتير_يدج` | `gprof2dot.DotWriter.edge` | دالة |
| `جبروف_2_دوت_دوت_وريتير_يسكاب` | `gprof2dot.DotWriter.escape` | دالة |
| `جبروف_2_دوت_دورة` | `gprof2dot.Cycle` | دالة |
| `جبروف_2_دوت_دورة_أضف_فونكتيون` | `gprof2dot.Cycle.add_function` | دالة |
| `جبروف_2_دوت_راتيو` | `gprof2dot.ratio` | دالة |
| `جبروف_2_دوت_راوند_فرق` | `gprof2dot.round_difference` | دالة |
| `جبروف_2_دوت_ريسكال_فرق` | `gprof2dot.rescale_difference` | دالة |
| `جبروف_2_دوت_ستروكت` | `gprof2dot.Struct` | دالة |
| `جبروف_2_دوت_سطر_بارسير` | `gprof2dot.LineParser` | دالة |
| `جبروف_2_دوت_سطر_بارسير_استهلك` | `gprof2dot.LineParser.consume` | دالة |
| `جبروف_2_دوت_سطر_بارسير_ريدلين` | `gprof2dot.LineParser.readline` | دالة |
| `جبروف_2_دوت_سطر_بارسير_لوكاهيد` | `gprof2dot.LineParser.lookahead` | دالة |
| `جبروف_2_دوت_سطر_بارسير_يوف` | `gprof2dot.LineParser.eof` | دالة |
| `جبروف_2_دوت_سليبي_بارسير` | `gprof2dot.SleepyParser` | دالة |
| `جبروف_2_دوت_سليبي_بارسير_افتح_ينتري` | `gprof2dot.SleepyParser.openEntry` | دالة |
| `جبروف_2_دوت_سليبي_بارسير_بارس` | `gprof2dot.SleepyParser.parse` | دالة |
| `جبروف_2_دوت_سليبي_بارسير_بارس_سيمبولس` | `gprof2dot.SleepyParser.parse_symbols` | دالة |
| `جبروف_2_دوت_سليبي_بارسير_بارس_كالستاكس` | `gprof2dot.SleepyParser.parse_callstacks` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير` | `gprof2dot.SysprofParser` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير_بارس` | `gprof2dot.SysprofParser.parse` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير_بارس_عناصر` | `gprof2dot.SysprofParser.parse_items` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير_بارس_عنصر` | `gprof2dot.SysprofParser.parse_item` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير_بارس_قيم` | `gprof2dot.SysprofParser.parse_values` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير_بارس_قيمة` | `gprof2dot.SysprofParser.parse_value` | دالة |
| `جبروف_2_دوت_سيسبروف_بارسير_بويلد_بروفيل` | `gprof2dot.SysprofParser.build_profile` | دالة |
| `جبروف_2_دوت_طبيعي_اربط` | `gprof2dot.naturalJoin` | دالة |
| `جبروف_2_دوت_فمتيم` | `gprof2dot.fmttime` | دالة |
| `جبروف_2_دوت_فونكتيون` | `gprof2dot.Function` | دالة |
| `جبروف_2_دوت_فونكتيون_أضف_استدعاء` | `gprof2dot.Function.add_call` | دالة |
| `جبروف_2_دوت_فونكتيون_جلب_استدعاء` | `gprof2dot.Function.get_call` | دالة |
| `جبروف_2_دوت_فونكتيون_ستريبيد_اسم` | `gprof2dot.Function.stripped_name` | دالة |
| `جبروف_2_دوت_فونكتيون_فرّغ` | `gprof2dot.Function.dump` | دالة |
| `جبروف_2_دوت_فيل` | `gprof2dot.fail` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير` | `gprof2dot.CallgrindParser` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس` | `gprof2dot.CallgrindParser.parse` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_اسوسياتيون_سبيك` | `gprof2dot.CallgrindParser.parse_association_spec` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_بودي_سطر` | `gprof2dot.CallgrindParser.parse_body_line` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_بوسيتيون_سبيك` | `gprof2dot.CallgrindParser.parse_position_spec` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_جزء` | `gprof2dot.CallgrindParser.parse_part` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_جزء_ديتيل` | `gprof2dot.CallgrindParser.parse_part_detail` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_ديسكريبتيون` | `gprof2dot.CallgrindParser.parse_description` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_كوست_سطر` | `gprof2dot.CallgrindParser.parse_cost_line` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_كوست_سطر_ديف` | `gprof2dot.CallgrindParser.parse_cost_line_def` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_كوست_سوماري` | `gprof2dot.CallgrindParser.parse_cost_summary` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_كومينت` | `gprof2dot.CallgrindParser.parse_comment` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_مفاتيح` | `gprof2dot.CallgrindParser.parse_keys` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_مفتاح` | `gprof2dot.CallgrindParser.parse_key` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_هيدير_سطر` | `gprof2dot.CallgrindParser.parse_header_line` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_يفينت_سبيسيفيكاتيون` | `gprof2dot.CallgrindParser.parse_event_specification` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_بارس_يمبتي` | `gprof2dot.CallgrindParser.parse_empty` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_جلب_فونكتيون` | `gprof2dot.CallgrindParser.get_function` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_جلب_كالي` | `gprof2dot.CallgrindParser.get_callee` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_ريدلين` | `gprof2dot.CallgrindParser.readline` | دالة |
| `جبروف_2_دوت_كالجريند_بارسير_ماك_فونكتيون` | `gprof2dot.CallgrindParser.make_function` | دالة |
| `جبروف_2_دوت_كسمل_بارسير` | `gprof2dot.XmlParser` | دالة |
| `جبروف_2_دوت_كسمل_بارسير_استهلك` | `gprof2dot.XmlParser.consume` | دالة |
| `جبروف_2_دوت_كسمل_بارسير_تشاراكتير_بيانات` | `gprof2dot.XmlParser.character_data` | دالة |
| `جبروف_2_دوت_كسمل_بارسير_طابق_يليمينت_بدء` | `gprof2dot.XmlParser.match_element_start` | دالة |
| `جبروف_2_دوت_كسمل_بارسير_طابق_يليمينت_نهاية` | `gprof2dot.XmlParser.match_element_end` | دالة |
| `جبروف_2_دوت_كسمل_بارسير_يليمينت_بدء` | `gprof2dot.XmlParser.element_start` | دالة |
| `جبروف_2_دوت_كسمل_بارسير_يليمينت_نهاية` | `gprof2dot.XmlParser.element_end` | دالة |
| `جبروف_2_دوت_كسمل_توكين` | `gprof2dot.XmlToken` | دالة |
| `جبروف_2_دوت_كسمل_توكين_ميسماتش` | `gprof2dot.XmlTokenMismatch` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير` | `gprof2dot.XmlTokenizer` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير_التالي` | `gprof2dot.XmlTokenizer.next` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير_بوس` | `gprof2dot.XmlTokenizer.pos` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير_فينيش_تشاراكتير_بيانات` | `gprof2dot.XmlTokenizer.finish_character_data` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير_هاندل_تشاراكتير_بيانات` | `gprof2dot.XmlTokenizer.handle_character_data` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير_هاندل_يليمينت_بدء` | `gprof2dot.XmlTokenizer.handle_element_start` | دالة |
| `جبروف_2_دوت_كسمل_توكينيزير_هاندل_يليمينت_نهاية` | `gprof2dot.XmlTokenizer.handle_element_end` | دالة |
| `جبروف_2_دوت_مرتب_يتيريتيمس` | `gprof2dot.sorted_iteritems` | دالة |
| `جبروف_2_دوت_مين` | `gprof2dot.main` | دالة |
| `جبروف_2_دوت_وبجيكت` | `gprof2dot.Object` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير` | `gprof2dot.OprofileParser` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_أضف_ينتري` | `gprof2dot.OprofileParser.add_entry` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_بارس` | `gprof2dot.OprofileParser.parse` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_بارس_سوبينتري` | `gprof2dot.OprofileParser.parse_subentry` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_بارس_سوبينتريس` | `gprof2dot.OprofileParser.parse_subentries` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_بارس_هيدير` | `gprof2dot.OprofileParser.parse_header` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_بارس_ينتري` | `gprof2dot.OprofileParser.parse_entry` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_حدّث_سوبينتريس_قاموس` | `gprof2dot.OprofileParser.update_subentries_dict` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_سكيب_سيباراتور` | `gprof2dot.OprofileParser.skip_separator` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_طابق_بريماري` | `gprof2dot.OprofileParser.match_primary` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_طابق_سيباراتور` | `gprof2dot.OprofileParser.match_separator` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_طابق_سيكونداري` | `gprof2dot.OprofileParser.match_secondary` | دالة |
| `جبروف_2_دوت_وبروفيل_بارسير_طابق_هيدير` | `gprof2dot.OprofileParser.match_header` | دالة |
| `جبروف_2_دوت_ونديفينيد_يفينت` | `gprof2dot.UndefinedEvent` | دالة |
| `جبروف_2_دوت_يفينت` | `gprof2dot.Event` | دالة |
| `جبروف_2_دوت_يفينت_اجريجات` | `gprof2dot.Event.aggregate` | دالة |
| `جبروف_2_دوت_يفينت_فورمات` | `gprof2dot.Event.format` | دالة |
| `جبروف_2_دوت_يفينت_نول` | `gprof2dot.Event.null` | دالة |
| `جبروف_2_دوت_XML_EOF` | `gprof2dot.XML_EOF` | ثابت |
| `جبروف_2_دوت_XML_تشاراكتير_DATA` | `gprof2dot.XML_CHARACTER_DATA` | ثابت |
| `جبروف_2_دوت_XML_يليمينت_END` | `gprof2dot.XML_ELEMENT_END` | ثابت |
| `جبروف_2_دوت_XML_يليمينت_START` | `gprof2dot.XML_ELEMENT_START` | ثابت |
| `جبروف_2_دوت_مولتيبليكاتيون_SIGN` | `gprof2dot.MULTIPLICATION_SIGN` | ثابت |
