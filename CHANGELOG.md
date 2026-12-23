# 更新日志 · CHANGELOG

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
