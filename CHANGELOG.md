# 更新日志 · CHANGELOG

## v0.5 · 2026-12-24 · 词库 343 → 17,843 词，按学习进度 21 阶段分级

**新增数据（`数据源/分级词库紧凑.json` + `pep_units.json` + `build_stage_words.py`）**
- 合并三份开放数据：**ECDICT**（MIT，音标/词性/释义/词频/柯林斯星级）14,942 带考试标签词 + 全表 40 万词补全；**KyleBing/english-vocabulary**（BSD-3-Clause）初中 1,987 / 高中 3,740 / 四级 4,544 / 考研 5,046 / 专四 4,340 / 专八 12,410；**billyjr/pep-english-vocabulary**（MIT）PEP 小学 901 行（795 词，带年级/册次/单元/中文）。去重合并后 **17,843 词**。
- 每词：`[词, 音标, 词性, 释义(≤30字), 阶段, 词频]`；清洗了 ECDICT 的 `[计]/[经]` 领域标签、长释义被过滤后变空的问题（回退取首行）、无释义词（词形还原兜底，如 overriding → override）。
- **21 个学习阶段**（有序，`stageIdx` 0..20）：学前 53 → 小学一年级 45 → 二年级 93 → 三年级 109 → 四年级 105 → 五年级 81 → 六年级 99 → 小升初预备 303 → 初一 303 → 初二 304 → 初三 607 → 初高衔接 375 → 高一 375 → 高二 375 → 高三 751 → 大学四级 1,966 → 大学六级 1,527 → 考研 349 → 专四 1,405 → 专八 4,315 → 拓展（托福/雅思/GRE）4,303。
- 规则（写入脚本头注释）：小学 1-6 年级取 PEP 年级；zk 词按词频升序分 小升初预备/初一/初二/初三（1:1:1:2）；gk 词分 初高衔接/高一/高二/高三；cet4→大学四级、cet6→六级、ky→考研、tem4/tem8→专四/专八；toefl/ielts/gre 且无更早归属 → 拓展。
- 小学词释义优先用 PEP 教材中文（更贴近学生认知）。

**页面**
- 首页新增 **按学习进度 · 21 个阶段 chip**（每块显示阶段词数与「学前 53 词…专八 4315 词」），点击直达该阶段词表。
- **词汇视图**改为分级词库：阶段下拉（21 阶段）、词性下拉、搜索（跨全部阶段）、分阶段表格（词/音标/词性/释义/词频，按阶段+词频排序，>300 条截断提示）；保留「精选 343 词」子标签（含教材单元）。
- **组卷台**新增「学习阶段」输入（datalist 21 选项，可留空）：按阶段从分级词库抽词（如「高二」「专八」），保留旧学段复选框兼容。
- 副标题/任务卡/VNOTE 改为新口径。

**验证**
- `检查.py` 165 项全过（新增 4f 组 17 项：17,843 词、21 阶段名与顺序、stageIdx 合法、学前 53 / 四级 1,966 / 专八 4,315 精确计数、无重复词、无空释义、阶段工具与 chip/组卷台控件存在）。
- Node 压测：旧 3 学段 18 题型 × 6 份 + 21 阶段 × 3 词汇类题型 × 6 份 = **5,832 题 0 错**（题量/去重/4 选项唯一/答案在选项内）。
- 无头 Chrome：首页 21 chip（学前 53 词 … 专八 4315 词）、点「大学四级」→ 1,966 词按词频列出（issue 248 …）、阶段下拉切「学前」→ 53 词、搜索 abandon 跨阶段命中 3 条、组卷阶段=高中抽到 typical/adopt/concentrate…、阶段=专八抽到 gill/divergent…；16 视图 0 错。
- 修：`[计]` 领域标签残留、长释义过滤致 49 词空释义、搜索被阶段筛选挡住、组卷台输入「高中」不识别。

## v0.4 · 2026-12-23 · 介词 / 小品词反查 · 24 个介词义项表 · 用法要点

**回答用户的两个问题**
- 「都全了吗？」—— 不是穷尽的：全库去重后可反查的搭配 **907 条**（短语 540 + 搭配字典 367 去重后），任一介词 / 小品词可一次拉出全部含它的条目，共 24 个（in 114 / on 68 / at 39 / to 125 / for 52 / with 38 / up 44 / out 42 / off 21 / over 13 / down 18 / back 18 / away 16 / by 17 / from 20 / into 13 / about 16 / through 7 / after 4 / as 19 / of 93 / around 3 / along 3 / across 4）。
- 「能不能单独把某个介词拉出来，看 come in / take in / give in……」—— 新增 **介词反查** 视图（第 14 个标签）：下拉选 24 个介词/小品词，或直接输入任意词（take / look / make 也行）。

**新增**
- `数据源/小品词.py`：**24 个介词 / 小品词 · 135 条义项**（in 9 类：空间 / 时间 / 工具 / 穿着 / 方面 / 进入 / 参与 / 状态 / 计量；on 8 / to 8 / at 7 / for 7 / with 7 / up 7 / from 6 / by 6 / as 6 / of 6 / down 6 / out 6 / off 6 / over 6 / about 5 / through 5 / into 4 / after 4 / around 4 / back 4 / away 4 / along 2 / across 2）＋ **17 组介词用法要点**（in/on/at 时间对比、with/by/in 方式对比、through/across/over/past、as/like、between/among…）。
- `模板.html` 新增运行时**倒排索引** `collocIndex()` / `collocLookup(word)`：把 短语 + 动词搭配 + 形容词搭配 + 名词搭配 + 从句搭配 合并去重（907 条），按词切分建索引；新增任何短语自动进索引，不会漏。`OE.particle(w)` 对外可用。
- 新视图 **`pidx` 介词反查**（5 个子标签：全部含「in」的搭配 / 该词的义项 / 短语 / 搭配字典 / 用法要点）：
  - 「全部含」分两组：**以 in 开头的短语**（53 条，in a hurry / in front of / in time…）+ **动词/形容词 + in**（61 条，come in / take in / give in / look in / result in / believe in…）；
  - 「义项」展示该介词本身的含义分类表（如 up 7 类：向上 / 完全 / 出现 / 接近 / 增强 / 增长 / 结束）；
  - 顶部搜索框输入 in 会直接出「介词反查：in · 共 114 条搭配」入口。

**验证**
- `检查.py` 149 项全过（新增第 4e 组 12 项：24 小品词 / 135 义项 4 列 / 每个小品词都有义项表 / 17 组要点 / 索引函数存在 / pidx 视图 / OE.particle / **in 命中 come in·take in·give in·look in** / up 覆盖 look up·put up·give up·take up·get up）。
- 无头 Chrome：14 视图 0 错；下拉选 in → 「含「in」的搭配：114 条」并分两组渲染（53 + 61）；up 44 / out 42 / off 21 / to 125 / for 52 / with 38；义项表 in 9 类、up 7 类；输入 take → 30 条含 take off；搜索 in → 首条即「介词反查」。
- 中途修：① 输入 take 时停留在「义项」子标签导致空表 → 输入非小品词自动回「全部含」；② 输入框不更新下拉框 → 同步反向选中。

## v0.3 · 2026-12-23 · 搭配字典（动词/形容词/名词/从句介词）· 句型转换 · 组卷 18 题型

**新增数据源**
- `搭配.py`：
  - **动词搭配 38 组中心词 / 383 条**：look / take / put / get / give / turn / come / go / make / do / keep / break / bring / call / carry / set / run / hold / stand / pick / pass / think / work / see / hear / agree / pay / send / hand / fall / cut / let / try / watch / throw / draw / drop / fill 等；每条 `[搭配, 含义, 例句]`。
    - look 组 **24 条**：look at / for / after / out / out for / up / up to / down / down on / **into** / **in** / over / through / back / back on / forward to / around / like / as if / on / on...as / to / ahead / away —— 用户问的 look in、look into 均为真实常用搭配，已收录并给例句（look in 往里看、顺道拜访；look into 调查、研究）。
  - **形容词搭配 9 组 / 124 条**（be worried about / be good at / be ready for / be interested in / be made of / be strict with / be different from 等）。
  - **名词搭配 6 组 / 91 条**（make a decision / take a walk / have a rest / give a talk / do homework / play football 等）。
  - **从句介词搭配 25 条**：in what / for what / with what / to what / on what / from what / by what / in that / except that / but that / now that / prep. + which / prep. + whom / the way (that) / so that / such that / in case / provided / supposing 等，回答「介词 + what 从句」是否存在的疑问：**存在**，属于「介词 + 名词性从句（what-clause）」，如 in what you said / for what you have done。
  - **搭配辨析 14 组**：look at/for/after/into、look up/up to、take in/on/over/up、get over/through/across、in what/for what/with what、in that/except that/but that、because/because of 等。
- `句型转换.py`：**99 题** 10 类（一般疑问 10 / 否定 6 / 特殊疑问 12 / 反意疑问 9 / 感叹 8 / 合并并列 4 / 合并复合 12 / 间接引语 13 / 被动语态 13 / 同义改写 12），每题 `[原句, 目标形式, 转换后, 解析]`；含「happen 等不及物动词无被动」辨析项。

**页面**
- 新增视图 **`colloc` 搭配字典**（13 个标签）：5 个子标签（动词 / 形容词 / 名词 / 从句介词 / 搭配辨析）+ 全局检索框（查 look / take / 调查 / in what）+ 重置；切换子标签自动清空检索词。
- 新增视图 **`xform` 句型转换**：按 10 类筛选，表格给「原句 → 转换为 → 解析」。
- 首页任务卡加「搭配字典」「句型转换」；搜索加入搭配与句型转换命中。

**组卷台 17 → 18 题型**
- 新增 `collocmean` 搭配选义、`collocfill` 搭配补全（新分组「搭配」，17 种时）与 `sentxform` 句型转换（归入「句法」）。
- 分组：词汇 5 / 短语 1 / 词法 2 / 句法 5 / 搭配 2 / 语法 3。
- `OE.colloc(kind)` / `OE.convert(type)` 新增；`OE.stats()` 补 verb_colloc / adj_colloc / noun_colloc / clause_prep / colloc_diff。

**验证**
- `检查.py` 新增第 4c（12 项：38 组 383 条、9/124、6/91、look 24 条含 look in/look into、从句搭配含 in what/for what/in that、14 组辨析）+ 4d（8 项：99 题、4 列、10 类全覆盖、间接引语/被动各 13、转换后不重复）；断言总数 108 → 130+。
- Node 抽测：18 题型 × 4 学段 × 40 份 = **34,560 题 0 错**；30 题混卷 18 种题型全出。
- 无头 Chrome：13 视图 0 错；搭配 look 检索得「1 组 · 24 条」含 look into/look in/look out；从句介词 26 行含 in what/for what/with what/in that；形容词 9 组 124 条；句型转换 109 行；组卷 16 题出 15 题型。
- 修：切换搭配子标签时未清检索词导致换标签后空结果（加 `CL_Q=''`）；`检查.py` 原句去重断言改为「原句+目标形式」组合去重（同句可出不同类型题）。

## v0.2 · 2026-12-23 · 短语 540 条 · 从句 16 类 · 句子体系 6 表 · 词类视图 · 组卷 15 题型

**新增数据源**
- `短语.py`：短语 105 → **540 条**（动词 206 / 介词 138 / 形容词 98 / 连词 36 / 名词 23 / 副词 15 / 固定句型 24；初中 316 / 高中 224），按短语去重；另附 **38 组易混用法**（look up to / put on-wear-dress / take off / used to / in front of / as well as / in time-on time / 就近原则等），每组含要点与例句。
- `句子.py`：**句子成分 9 项**（主/谓/宾/表/定/状/宾补/同位语/独立成分）、**五种基本句型 + there be 6 行**（SV/SVO/SVP/SVOO/SVOC/there be）、**句子结构 4 类**（简单/并列/复合/并列复合）、**句子用途 8 类**（陈述/一般疑问/特殊疑问/选择/反意/祈使/感叹/there be）、**从句 16 类**（宾语/主语/表语/同位语 + 定语 3 型 + 状语 9 类）、**特殊句式 10 种**、**倒装 12 条**、**虚拟语气 14 类**。
- `词类.py`：人称代词全表（8 行 × 6 列）+ 代词用法 9 类 · 冠词 10 类 · 比较级与最高级 14 条 · 数词 10 类 · 名词要点 10 条。
- `句式题库.py`：从句类型 45 句、句子结构 27 句、句子用途 23 句、特殊句式 34 句，共 **129 条例句**（每题带解析），答案全部与数据表类别名对齐。

**页面**
- 新增视图 **`lexis` 词类**（第 11 个标签，6 个子标签），共 **11 个视图**。
- 语法体系子表 9 → **15**：新增 句子成分 / 五种基本句型 / 句子结构 / 句子用途 / 倒装句 / 虚拟语气；从句表 10 → 16 类、重排为名词性/定语/状语分组。
- 短语视图加检索框 + 「只看易混用法」开关（38 组卡片）；语法页底部加指向 词类 / 词法 的内嵌跳转。
- 例句统一「｜」分隔双例（`jl()` 渲染为「 / 」），补全基本时态 5 类第二例句。

**组卷台 10 → 15 种题型**
- 新增 `clausetype` 从句类型、`senttype` 句子结构、`functype` 句子用途、`pattype` 特殊句式（新分组「句法」4 种）、`phrasematch` 中文选短语（新分组「短语」）。分组改为 词汇 / 短语 / 词法 / 句法 / 语法。

**接口与工程**
- `OE.grammar(kind)` 新增；`OE.stats()` 补 clauses / patterns / sent_parts / basic_patterns / sent_struct / sent_func / inversion / subjunctive / phrase_notes。
- 全局搜索加入从句、特殊句式；`检查.py` 断言 88 → **108 项**（新增第 4b 组 27 项：各表行数×列数、类别唯一、例句池答案全部能在类别表中找到、16 类从句全覆盖、四选一选项池校验）。
- Node 抽测：15 题型 × 4 学段 × 40 份 = 28,800 题，题量/去重/4 选项唯一/答案在选项内 **0 错**（中途修过 2 处：`senttype` 池仅 12 句导致多选时题量不足、`phrasemean` 与 `phrase` 题型重复，已删后者）。
- 修：`数据源/语法.py` 的 `EX2` 只补了部分时态；`[data-go]` 委托改用 `closest('[data-go]')` 使页内跳转生效。
- 无头 Chrome 冒烟：11 视图 0 错、15 语法子表 + 6 词类子表 0 错无 undefined；组卷 20 题出 14 题型、短语易混 38 卡、自测 10 题、检索「定语从句」命中；截图确认排版。

## v0.1 · 2026-12-23 · 初始版（词汇 / 语音 / 语法体系 / 10 题型组卷）

**数据源（5 个模块）**
- `语音.py`：26 字母读音、48 音素（20 元音 + 28 辅音，英式口径）、29 组字母组合与拼读、12 条语音规则、15 组易混音对比、8 条重音/后缀规律。
- `词汇.py`：343 个高频基础词（小学 114 / 初中 116 / 高中 113；英式音标 + 词性 + 中文释义 + 标签 + 单元）、105 条短语（初中 75 / 高中 30）。
- `词法.py`：十类词、前缀 12 / 后缀 17、名词复数规则 9、不规则动词 95 个、构词 4 类；50 个小学常见不规则动词表。
- `语法.py`：时态 16 式（每式 2 例句，初中 8 / 高中 8）、被动语态 9、非谓语 10、从句 10、情态动词 10、特殊句式 10、介词 13、连词 13、易混词 30 组、主谓一致 10；介词搭配素材 98 条。
- `课标.py`：义教 2022 分级（预备/一/二/三/三级+）与高中必修/选必/选修词汇要求、词汇量口径说明 5 条、语法项目表 22 条、中考题型 9 类、高考题型 6 类、教材版本 8 条。

**页面（10 个视图）**
- 首页任务卡、词汇（学段/词性/标签筛选 + 检索 + 分组表）、短语、语音（6 子标签）、语法体系（9 子标签）、词法构词（6 子标签）、易混词辨析、课标题型（5 子标签）、自测（10 题点选判分）、组卷台。
- 顶部全库检索：单词 / 短语 / 易混词 / 语法。

**组卷台（10 种题型）**
- 词汇：词义选择、中文选词、拼写补全、音标选词、短语释义；词法：动词变化、词性判断；语法：易混词辨析、时态判断、介词搭配。
- 学段过滤：小学用小学词 + 50 基础动词 + 5 常用时态 + 初中短语；初中可抽初中短语并扩时态；高中可抽全表。
- `buildOpts` 互斥过滤（答案与干扰项不得互相包含）；按权重分题量并不足时互斥补位；`seed` 可复现（mulberry32）。
- 学生卷 / 教师卷（含答案）、纯文本、HTML、A4 打印 / 存 PDF（`@page size:A4`）。

**接口 `window.OE`**
- `version / words(lv) / phrases(lv) / paper(cfg) / text(arr,opts) / stats()`

**工程**
- `构建.py`（JSON 注入单文件）、`检查.py`（8 组断言）、Apache-2.0 代码 + CC BY 4.0 数据许可、CI（构建+校验）、SOURCES / CONTRIBUTING / README。
