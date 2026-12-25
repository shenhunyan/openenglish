# 开放英语知识库 · Open English

> 一套以规则为核心、面向中小学英语老师的开放知识数据与教学工具箱。  
> 双击一个 HTML 就能离线用，不依赖服务器，不调用大模型。

中文 | [数据来源与许可](SOURCES.md) | [参与贡献](CONTRIBUTING.md) | [更新日志](CHANGELOG.md) | [试用手册](试用手册/教师试用手册.pdf)

---

## 这是什么

把中小学英语里零散在词典、语法书、课标和试卷里的知识，整理成**结构化、可筛、可出卷**的数据：

**字母 / 音标 → 词汇与短语 → 词法构词 → 语法体系 → 课标与考试题型**

一边是老师用的页面（查词、筛词、组卷、自测），一边是可调用的数据与接口（`window.OE`、`数据源/`）：

- **可检索**：一个搜索框覆盖单词、短语、易混词组、语法点。
- **可出卷**：组卷台按学段、题型、题量生成练习卷；学生卷 / 教师卷一键切换，A4 打印或存 PDF。
- **可复用**：数据与页面分离，`数据源/` 改一行、跑一次构建即可更新整站。
- **全离线**：不联网、不注册，作答记录只留本机浏览器；**不调用大模型**。

## 现在有什么（v1.7）

| 模块 | 规模 | 说明 |
|---|---|---|
| 词汇 · 分级词库（v0.7，按**人教版教材**） | **19,543 词 / 21 阶段** | 学前 134（剑桥预备）→ 小学一~六年级 50/67/184/286/346/303（**PEP + 新起点** 24 册）→ 小升初预备 317 → 初一 483 / 初二 874 / 初三 590（新目标）→ 初高衔接 577（新概念 1+2）→ 高一 352 / 高二 540 / 高三 2,107（人教 2019 + 新概念 3）→ 大学四级 1,217 / 六级 1,307 / 考研 297 / 专四 1,238 / 专八 4,059 / 拓展 4,215；**每词带 10 个考试级别徽章**（中高考/四六级/考研/托福/雅思/GRE/专四/专八） |
| 教材单元（v0.7） | **40 册** | PEP 12 + 新起点 12 + 新目标 6 + 人教 2019 高中 7 + 新概念 1/2/3；词汇视图「教材单元」按册次 → 单元 → 词浏览 |
| 竞赛 · 考级（v0.7） | **33 项 + 8 级阶梯** | 剑桥五级 KET/PET/FCE、YLE、BEC、雅思/托福/小托福/朗思/多邻国/PTE；PETS、CET-4/6、考研英语、TEM-4/8、CATTI；NEPTS、外研社杯、21 世纪杯、希望之星、NECCS、国才杯等；课标视图「竞赛 · 考级」 |
| 词汇 · 精选 | **343 词** | 项目精选高频基础词：小学 114 / 初中 116 / 高中 113；含英式音标、词性、中文释义、标签、教材单元 |
| 短语搭配 | **540 条** | 7 类：动词 206 / 介词 138 / 形容词 98 / 连词 36 / 名词 23 / 副词 15 / 固定句型 24；初中 316 / 高中 224；另附 **38 组易混用法**（look up to / put on / used to / in front of / as well as …） |
| 语音 | 26 字母 · 48 音素 · 29 字母组合 | 20 元音 + 28 辅音；拼读规则 12 条；易混音对比 15 组；重音规则 8 条 |
| 词类（新·v0.2） | **6 张表** | 人称代词全表（主格/宾格/物主/反身，8 行 × 6 列）· 代词用法 9 类 · 冠词 10 类 · 比较级与最高级 14 条 · 数词 10 类 · 名词要点 10 条 |
| 句子（新·v0.2） | **6 张表** | 句子成分 9 项 · 五种基本句型 + there be（6 行）· 句子结构 4 类（简单/并列/复合/并列复合）· 句子用途 8 类 · 倒装 **12 条** · 虚拟语气 **14 类** |
| 语法体系 | **16 张子表（v0.8 加动词支配结构）** | **动词支配结构 228 条 / 10 类**（见下）· 时态 16 式（每式 2 例）· 被动语态 9 · 非谓语 10 · 句子成分 · 基本句型 · 句子结构 · 句子用途 · **从句 16 类**（名从 4 + 定从 3 + 状从 9）· 特殊句式 10 · 倒装 12 · 虚拟语气 14 · 情态动词 10 · 介词 13 · 连词 13 · 主谓一致 10 |
| 词法 · 构词 | **8 个子表（v1.4 加词根词族 / 词缀大全）** | 十类词、基础前缀 12、基础后缀 17、**词根 43 个 / 词族 43 组派生树 420 词**（act → action / active → actively / activity / inactive、react → reaction、interact → interaction…）、**词缀大全 71 条**（前缀 32 / 后缀 39）、名词复数规则 9、不规则动词 **95 个**、构词法 4；词条页显示同词族树并高亮当前词 |
| 介词搭配（出题素材） | 98 条 | 带空短语 → 选介词；初中 62 / 高中 36 |
| 课标 · 题型 | 5 张表 | 义教 2022 分级（预备/一/二/三/三级+）、高中必修/选必/选修词汇口径、语法项目表 22 条、中考题型 9 类、高考题型 6 类、教材版本 8 条 |
| 介词反查（v0.4，v0.7 一级标题=介词，v0.8 同形合并，v0.9 按来源筛，v1.2 语义体系） | **24 个介词 / 小品词 · 135 义项** | 选 in → 一次看全 **141 条**含 in 的搭配（come in / take in / give in / look in / result in…）；out 76 / to 192 / up 87；结果可按**来源**筛选（in：动词 56 / 形容词 23 / 名词 7 / 短语表 76 / 从句介词 7）。**135 条义项全部带语义标签**（空间 35 / 时间 10 / 方式·工具 4 / 原因·目的 5 / 对象·关系 26 / 状态·结果 36 / 数量·程度 13 / 连接·句式 6）：「该词的义项」按语义筛选，「**按语义看**」子表跨 24 个介词按语义归类。可反查去重条目 **1,460 条** |
| 连接词反查（新·v1.3 模块⑤） | **191 条用法 / 84 个连接词 / 25 类功能** | 新标签「连接词」：按 **that / what / which / who / whom / whose / as / when / where / why / how / if / whether / while / although / because / since / before / after / until / however / whatever / no matter…** 反查全部语法功能 —— that 9 条（指示代词 · 宾 / 主 / 表 / 同位语从句 · 定从关系代词 / 关系副词 · so...that · now that 等）、as 8 条（时间 / 原因 / 让步倒装 / 方式 / 比较 / 非限定从 / 介词）、if 5 条、whether 6 条；「**按语法功能看**」25 类（名从 4 · 定从 3 · 状从 9 · 强调句 · 形式主宾 · there be · 并列句 · 疑问词+不定式 · 介词用法 · 固定结构）分组列出全部连接词；「**易混对比**」14 组（that/what/which、if/whether、when/while/as、because/since/as/for…）。词条页、顶部搜索联动 |
| 语义场（新·v1.5 模块⑦） | **40 个语义场 / 326 条英文表达 / 61 组反义对向词对** | 新标签「语义场」：按**中文概念**反查英文表达 —— 看（视觉）14 条 look / see / watch / stare / glance / glimpse / gaze / observe / notice / spot / peek / inspect / scan / witness；说（言语）17 条 say / tell / speak / talk / chat / whisper / shout / scream / announce / declare / explain / describe / argue / discuss…；走 13 / 钱 13 / 认为 11 / 减少 11 / 喜欢 10 / 给予 10 / 增加 10 / 高兴 9 / 漂亮 9 / 好 9 / 因为 9 / 但是 9 / 悲伤 8 / 害怕 8 / 大 8 / 坏 8 / 重要 8 / 讨厌 8 / 帮助 8 / 工作 8… 每条带词性、侧重点差异、例句、学段（小 72 / 初 110 / 高 106 / 拓 38）。「按英文词查」看一个词所在语义场（argue 跨「说」「认为」两场）与反义词对；「反义词对」61 组（big/small、accept/refuse、lend/borrow、expand/shrink…）；词条页同步显示语义场整组辨析与反义词对，顶部搜索可直达 |
| 国际分级 CEFR（新·v1.6 模块⑧） | **A1–C2 六级 / 24 条考试对照 / 64 个语法点 / 词级 7,476 词** | 课标视图新增「**国际分级 CEFR**」子页：六级能力描述 + 语法重点 + 参考词量 + 考试 / 学段参考；**考试对照 24 条**（剑桥少儿 Starters Pre-A1 / Movers A1 / Flyers A2；A2 Key · B1 Preliminary · B2 First · C1 Advanced · C2 Proficiency；雅思 4.0–5.0 B1 / 5.5–6.5 B2 / 7.0–8.0 C1 / 8.5–9.0 C2；托福 2026 新制 1–6 分制 + 旧制 42–71/72–94/95–113/114–120；托业 L&R 五档；专四 / 专八参考）；**学段参考对照 9 组**（初中 A2–B1、高中 B1–B2…）；**语法点 64 条**按 A1–C2 分级（项目教研整理）。词汇视图新增「**CEFR 分级**」子标签：**7,476 词 / 8,595 条「词 + 词性」等级记录**（来自 CEFR-J Wordlist 1.5/1.6 + Octanove Vocabulary Profile C1/C2 1.0），按级别 / 词性 / 搜索筛词，按词性标等级（book n. A1 / v. B1；116 条两来源冲突并列 B2/C2）；词条页显示 CEFR（按词性）标记；`OE.cefr()` 等接口 |
| 写作表达（新·v1.7 模块⑨） | **12 类表达意图 / 214 条英文表达 / 8 列信息** | 新标签「写作表达」：按**中文表达意图**反查英文表达 —— 原因 18（because / since / as / for / because of / due to / owing to / thanks to / on account of / in that / result from / account for…）、结果 18（so / therefore / thus / hence / consequently / as a result / result in / lead to / bring about / so...that / too...to…）、让步 16（although / though / even though / despite / in spite of / regardless of / no matter how / whatever / however / notwithstanding…）、转折 16（but / however / yet / whereas / nevertheless / on the contrary / instead / in fact…）、递进 18（besides / moreover / furthermore / in addition / what is more / not only...but also / as well as / let alone…）、比较 18（than / as...as / the more...the more / compared with / similarly / unlike…）、假设 18（if / unless / in case / as long as / provided that / suppose / if only / otherwise / but for / what if…）、观点 19（think / believe / argue / claim / in my opinion / as far as I am concerned / it seems that / according to…）、可能性 18（may / might / could / must / perhaps / maybe / probably / likely / definitely / tend to…）、赞同与反对 18（agree / disagree / approve / oppose / object / in favor of / against / I couldn't agree more / I see your point, but…）、建议与请求 20（should / ought to / had better / why not / let's / could you / would you mind / suggest / recommend / advise / if I were you…）、总结 17（in short / in conclusion / to sum up / all in all / overall / on the whole / finally / eventually…）；每条给**语法类型、正式度（正式 65 / 中性 136 / 口语 13）、后接结构、写法说明、例句、学段（小 20 / 初 78 / 高 95 / 拓 21）**；「按英文表达查」看 however / while / even if / suggest 跨意图；「按正式度看」对比书面与口语；词条页同步显示，顶部搜索直达 |
| 搭配字典（v0.3，v0.7 加按介词看，v0.8 / v1.1 扩量） | **5 张表** | 动词搭配 **128 组 / 765 条**（v1.1 加 47 组：ask / beat / blow / build / burn / buy / catch / deal / depend / dream / explain / face / feel / find / follow / help / hit / hurt / know / learn / lose / meet / mind / notice / open / plan / prepare / protect / provide / raise / reach / rise / save / search / show / spend / stop / succeed / tell / treat / trust / use / warn / wonder / worry…）· 形容词 **18 组 / 215 条**（加 **adv. + adj.**：deeply moved / highly likely / fast asleep…）· 名词 **20 组 / 193 条**（加 **名词 + 介词 24 条**：access to / key to / solution to / reason for / effect on / attitude to…；meet / raise / show / reach / face + 名词）· 从句介词搭配 **43 条** · 搭配辨析 **24 组** |
| 动词支配结构（新·v0.8） | **228 条 / 10 类** | V+to do 34 · V+doing 35 · V+介词+doing 29 · V+sb+to do 25 · V+that 从句 24 · to do/doing 意义不同 21 · V+疑问词+to do 16 · V+sb+adj./n. 16 · V+sb+do 14 · 不定式 to 的省略与还原 14；语法体系「动词支配结构」子表可按动词筛选 |
| 一词多义（v0.8 起，v1.0 扩量 + 可出题） | **519 词 / 1,784 义项** | book / can / watch / run / take / look / fine / right / light / bear / matter / order / present / subject / keep / go / come / have / make / give / accept / achieve / apply / power / reason / value… 每个义项带词性、例句、翻译、学段（小学 375 / 初中 909 / 高中 472 / 拓展 28）；组卷台新增「一词多义辨析」题型（给例句选义项，干扰项取同词其他义项），词条页可一键「用这个词出小卷」 |
| 词条页（新·v0.8） | 新标签「词条」 | 在词汇表 / 教材单元点任意单词，或顶部搜索，进入词条页：词库信息 + 一词多义 + 含该词的搭配与短语 + 动词支配结构 + 小品词义项 + 不规则动词 + 易混辨析，一页聚合 |
| 句型转换（新·v0.3） | **99 题** | 一般疑问 10 / 否定 6 / 特殊疑问 12 / 反意疑问 9 / 感叹 8 / 合并并列 4 / 合并复合 12 / 间接引语 13 / 被动语态 13 / 同义改写 12；每题带解析 |
| 组卷台 | **19 种题型** | 词汇 6（加**一词多义辨析**）· 短语 1 · 词法 2 · 句法 5（从句/结构/用途/句式/句型转换）· 搭配 2（搭配选义 / 搭配补全）· 语法 3 |
| 自测 | 随机 10 题 | 点选即判、给解析；组卷码可复现同一套 |

> 词表是**项目精选子集**，不是官方完整词汇表（官方口径：义教二级约 500 词、三级约 1600 词、高中选必约 3000–3200 词；教辅常说的「高考 3500」不是课标原文）。

## 快速开始

**老师直接使用**：下载 `index.html`，用 Chrome / Edge 双击打开即可，离线可用。

**在线使用**：https://shenhunyan.github.io/openenglish/

**邀请老师试用**：直接把在线地址或二维码发给老师 —— [教师试用手册（A4，可打印）](试用手册/教师试用手册.pdf)｜[网页版手册](https://shenhunyan.github.io/openenglish/handbook.html)。

**从源码构建**（Python 3.9+，无第三方依赖）：

```bash
python 构建.py && python 检查.py
```

## 目录结构

```
英语知识库/
├── index.html          ← 构建产物（老师双击这个文件即可使用）
├── 模板.html           ← 页面骨架与内联 JS/CSS（带 /*__DATA__*/ 占位）
├── 构建.py             ← 读取 数据源/ 合成 index.html
├── 检查.py             ← 数据与构建校验（432 项断言）
├── 数据源/             ← 知识数据（纯文本 Python，易读易改）
│   ├── 语音.py             26 字母 / 48 音素 / 字母组合 / 语音规则 / 易混音 / 重音
│   ├── 词汇.py             343 词（短语已拆到 短语.py）
│   ├── 词法.py             十类词 / 前缀 / 后缀 / 复数 / 95 不规则动词 / 构词法 / 小学基础动词
│   ├── 语法.py             时态 / 被动 / 非谓语 / 情态 / 介词 / 连词 / 易混词 / 主谓一致 / 介词搭配
│   ├── 句子.py             句子成分 / 基本句型 / 句子结构 / 句子用途 / 从句 16 / 句式 / 倒装 / 虚拟语气
│   ├── 词类.py             人称代词 / 代词用法 / 冠词 / 比较级最高级 / 数词 / 名词要点
│   ├── 短语.py             540 短语（7 类）+ 38 组易混用法
│   ├── 句式题库.py         从句/结构/用途/句式 判断题 129 条（带解析）
│   ├── 搭配.py             动词/形容词/名词搭配 1,173 条 + 从句介词 43 条 + 搭配辨析 24 组（并入 搭配扩展.py / 搭配扩展二.py）
│   ├── 搭配扩展.py         v0.8 扩量：动词 43 组 / 形容词 8 组 / 名词 8 组 / 从句 18 条 / 辨析 10 组
│   ├── 搭配扩展二.py       v1.1 模块② 第二轮扩量：动词 47 组 / 形容词 1 组 / 名词 6 组（名词+介词 24 条）
│   ├── 词义.py             v0.8 一词多义：152 词 576 义项（词性/义项/例句/翻译/学段）
│   ├── 词义扩展.py         v0.9 一词多义扩量：+275 词 918 义项
│   ├── 词义扩展二.py       v1.0 第二批：+92 词 290 义项（合计 519 词 / 1,784 义项）
│   ├── 动词结构.py         v0.8 动词支配结构 228 条 / 10 类
│   ├── fix_stage_words.py  v0.8 数据治理：补词性 117 条、清 4 个拼写错形
│   ├── fix_ipa_rules.py    v0.9 音标补齐：人工 162 + 屈折 300 + 合成 79 + 派生 76，缺音标 620 → 3
│   ├── 小品词.py           24 个介词/小品词 135 条义项 + 17 组用法要点（供反查视图）
│   ├── 介词语义.py         v1.2 模块③：135 条介词义项的 8 类语义标签（空间/时间/方式工具/原因目的/对象关系/状态结果/数量程度/连接句式）
│   ├── 连接词.py           v1.3 模块⑤：191 条用法 / 84 个连接词 × 25 类语法功能 + 14 组易混对比
│   ├── 词根.py             v1.4 模块⑥：43 个词根 / 43 组词族派生树（420 词）/ 71 条常见词缀（前缀 32 / 后缀 39）
│   ├── 语义场.py           v1.5 模块⑦：40 个中文概念语义场 / 326 条英文表达辨析 / 61 组反义对向词对
│   ├── 国际分级.py         v1.6 模块⑧：CEFR 六级 / 考试对照 24 条 / 学段参考 9 组 / 语法点 64 条
│   ├── CEFR词表.json       v1.6 词级：7,476 词 / 8,595 条「词 + 词性」等级（CEFR-J 1.5/1.6 + Octanove C1/C2；CC BY-SA 4.0，见同目录 CEFR词表-LICENSE.txt）
│   ├── 写作表达.py         v1.7 模块⑨：12 类表达意图 / 214 条英文表达（类型 / 正式度 / 后接结构 / 说明 / 例句 / 学段）
│   ├── 分级词库紧凑.json   19,543 词（词/音标/词性/释义/阶段/词频/考试级别掩码）
│   ├── 教材单元.json       40 册 → 单元 → 词
│   ├── 竞赛考级.py         33 项竞赛/考级 + 8 级学段阶梯
│   ├── 级别.py             30 张表 409 行知识点学段（含嵌套搭配/义项/转换）
│   ├── 外部词表/           kylebing_sets.json（专四专八等词表集合）
│   ├── 教材词表/           PEP 小学 / 新目标初中 / 人教 2019 高中 / 剑桥预备 / 小升初必记 / 新概念 1-4 原始词表
│   ├── build_stage_words_v3.py  v0.7 合并脚本（教材 + 新起点 + 考试级别 + 单元明细）
│   ├── pep_units.json     PEP 小学单元表（585 词）
│   ├── build_stage_words.py  离线合并脚本（ECDICT + KyleBing + PEP）
│   ├── 句型转换.py         99 题十类转换（带解析）
│   └── 课标.py             分级词汇要求 / 语法项目表 / 中考·高考题型 / 教材版本
├── SOURCES.md          ← 逐项数据来源与许可边界
├── LICENSE             ← 代码：Apache-2.0
├── LICENSE-DATA        ← 项目原创数据：CC BY 4.0
├── README.md / CONTRIBUTING.md / CHANGELOG.md
├── 试用手册/           ← 教师试用手册（PDF + HTML + 二维码）
└── .github/            ← CI（构建 + 校验）与 Issue 模板
```

## 对外接口 `window.OE`

页面内置全局对象，脚本或浏览器控制台可直接调用：

```js
OE.version                                   // 版本号 "v0.2"
OE.words('初中')                             // [{word, ipa, pos, zh, level, tag, unit}]
OE.phrases('高中')                           // [{phrase, zh, level, cat}]
OE.stageWords('cet4')                          // 取得某阶段词表（每词带 exams 考试级别数组）
OE.word('take')                                // 词条页数据：{word, base, senses, colloc, patterns, particle}
OE.senses() / OE.senses('take')                // 一词多义全表 / 某词义项
OE.patterns() / OE.patterns('V + doing')       // 动词支配结构全表 / 按结构类型筛
OE.textbook()                                // 教材 40 册 → 单元 → 词
OE.exams()                                   // 竞赛考级 33 项（21 阶段 key：pre/p1..p6/prep/j1..j3/bridge/h1..h3/cet4/cet6/ky/tem4/tem8/ext）
OE.particle('in')                              // 介词反查：{word, rows:[{k, zh, cat, ex}]}（1,460 条合并去重搭配倒排）
OE.link('that') / OE.link('as')                  // 连接词反查：该词全部语法功能 + 含该词的固定结构 [{word, pos, func, mean, note, ex, level}]
OE.fields() / OE.field('看') / OE.field('look')  // 语义场 40 个 / 按名称或单词查：{field, area, desc, words:[{word, pos, diff, ex, level}]}
OE.fieldOf('argue') / OE.antonyms('big')         // 单词所属全部语义场（argue 2 个）/ 反义词对（空参 61 组）
OE.cefr('book')                                 // CEFR 词级：{word, entries:[{pos, level, levels}]}（空参返回 7,476 词列表）
OE.cefrLevels() / OE.cefrExams()                // 六级能力表 / 24 条考试对照
OE.cefrGrammar('B2') / OE.cefrStage()           // 语法点 64 条（按级别筛）/ 学段参考 9 组
OE.writeIntents() / OE.writing('转折')          // 写作表达：12 类意图 / 某意图全部表达 [{intent, expr, type, formality, follows, note, ex, level}]
OE.writingOf('however') / OE.writingFormal('口语') // 某英文表达所属意图（however 2 个）/ 按正式度筛（空参 214 条）
OE.antonymPairs()                               // 61 组反义 / 对向词对 [{a, b, note, ex, level}]
OE.roots() / OE.root('act')                      // 词根 43 条 / 单个词根（含含义、变体、例词、词族树）
OE.family('active') / OE.wordFamily('visible')   // 词族（按词根或词族单词查）：{root, mean, variants, level, words, tree}
OE.affixes() / OE.affixes('前缀')                // 词缀大全 71 条（前缀 32 / 后缀 39）
OE.linkWords() / OE.linkByFunc('宾语从句')       // 84 个连接词及各自条数 / 按 25 类语法功能筛
OE.linkDiff()                                   // 连接词易混对比 14 组
OE.colloc('verb') / OE.colloc('clause')       // 搭配字典：verb/adj/noun/clause/diff
OE.convert('被动语态')                          // 句型转换（按类型筛，可省略）
OE.grammar('clauses')                        // 从句/句式/倒装/虚拟等表：'clauses' | 'patterns' | 'sent_parts' | 'basic_patterns' | 'sent_struct' | 'sent_func' | 'inversion' | 'subjunctive' | 'tenses' | 'modals'
OE.paper({g:['初中'], n:10,                  // 出卷：返回 [{q, opts, a, ans, type, tip, word, id, seed}]
          types:{meaning:true, verb:true, clausetype:true},
          seed:'demo-01'})                   // 同 seed 可复现同一份卷
OE.text(paper, {title:'练习', key:true})     // 纯文本卷面（key=true 含答案）
OE.stats()                                   // 各类条数
```

## 页面视图（18 个标签；首页有 21 个阶段 chip）

`首页 · 词汇（5 子标签，含 CEFR 分级）· 词条 · 短语搭配 · 语音 · 音标 · 语法体系（16 子表，含动词支配结构）· 词类 · 搭配字典 · 句型转换 · 介词反查 · 连接词 · 语义场 · 写作表达 · 词法 · 构词（8 子表）· 易混词辨析 · 课标 · 题型（7 子表，含国际分级 CEFR）· 自测 · 组卷台`

## 组卷题型与机制（19 种）

**词汇（6）**：`meaning` 词义选择（英文+音标→中文）、`cnmatch` 中文选词（中文→英文）、`spell` 拼写补全（中文→挖空拼写）、`ipa` 音标选词、`phrase` 短语释义、`sensemean` 一词多义辨析（给含目标词的例句→选它在本句的义项；干扰项优先取同词其他义项；`word` 参数可限定只考该词，供词条页「用这个词出小卷」）
**短语（2）**：`phrasematch` 中文选短语（中文→英文短语）
**词法（2）**：`verb` 动词变化（原形→过去式，不规则动词；小学只抽 50 个基础动词）、`pos` 词性判断
**句法（4，v0.2 新）**：`clausetype` 从句类型判断（给句子→选 16 类从句之一）、`senttype` 句子结构判断（简单/并列/复合/并列复合）、`functype` 句子用途判断（陈述/一般疑问/特殊疑问/选择/反意/祈使/感叹/there be）、`pattype` 特殊句式判断（强调/倒装/省略/虚拟/插入语…）
**搭配（2，v0.3 新）**：`collocmean` 搭配选义（给搭配→选含义）、`collocfill` 搭配补全（给含义→选搭配）
**句型转换（1，v0.3 新）**：`sentxform` 给原句 + 目标形式 → 选转换正确的句子
**语法（3）**：`confuse` 易混词辨析（给用法要点→选出该组词）、`tense` 时态判断（例句→时态；小学只抽 5 种常用时态）、`prep` 介词搭配（带空短语→选介词）

**机制**：题量严格等于 `cfg.n`（1–40）；按权重分配，某类题池不足由其他已选题型补位；每卷题干去重、干扰项同类（同词性/同级别）、答案必在选项内；`seed` 为伪随机种子，可复现。

**学段过滤**：`g` 支持 `小学 / 初中 / 高中`。小学卷使用小学词、基础动词、常用时态与初中短语；初中卷使用初中学段词并允许高中短语；高中可抽全表。

## 验证

| 项 | 结果 |
|---|---|
| `python 构建.py && python 检查.py` | 全部通过（**432 项断言**，含 4g 考试级别 / 4h 学段 / 4i 竞赛考级 / 4j 数据治理 / 4k 一词多义与词条页 / 4l 动词支配结构 / 4m 搭配扩充与反查合并 / 4n 音标补齐与反查来源筛选 / 4o 一词多义练习与词条页出卷 / 4p 搭配第二轮扩量 / 4q 介词语义体系 / 4r 从句连接结构全集 / 4s 词根词缀与词族网络 / 4t 同义近义反义与语义场 / 4u 国际语言能力分级 CEFR / 4v 写作与实际表达体系） |
| Node 抽测：18 题型 × 4 学段 × 30 份 + 21 阶段 × 3 题型 × 4 份（共 28,944 题） | 题量、去重、4 选项唯一、答案在选项内全 0 错 |
| 30 题混卷 | 长度 30、去重 30、0 坏选项（18 种题型按权重分配） |
| 无头 Chrome（v0.8 词条页冒烟） | 15 个视图 0 错；词条页 look / in / take / book / 未收录词；反查合并（look after 带例句、来源 短语+动词搭配）；in 132 / out 61；搭配字典 81 组 590 条；语法「动词支配结构」228 条、筛选「意义不同」21 条；顶部搜索 → 词条；教材单元 0 未收录 |
| 无头 Chrome（v0.9 冒烟 31 项） | 15 视图；词条页 keep / hands / specialized / take / grow；反查来源筛选（in 全部 132 → 形容词 23 → 名词 6 → 短语 76 → 全部 132；切换介词重置）；OE.senses 427；组卷 12 题 |
| 无头 Chrome（v1.0 冒烟 32 项） | 15 视图；词条页 take / accept / company 按钮与义项学段；点「用这个词出小卷」→ 组卷台 6 题全为 take；40 份「一词多义辨析」卷 400 题选项唯一、答案在选项内；小学/高中筛选；混合 20 题；自测 10 题 |
| 无头 Chrome（v1.1 冒烟 29 项） | 15 视图；搭配字典 动词 128 组 765 条 / 形容词 18 组 215 条 / 名词 20 组 193 条；名词 + 介词（access to）按介词 to 筛出 17 条；adv. + adj. 组存在；词条页 catch / access；30 份搭配卷 360 题选项唯一、答案正确；名词搭配置入题池；反查 to 共 192 条、只看名词 17 条；组卷 / 自测正常 |
| 无头 Chrome（v1.2 冒烟 36 项） | 15 视图；介词反查「该词的义项」带语义标签与筛选（in 全部 9 → 空间 2 → 复位 9）；「按语义看」8 组 135 条、筛选方式/工具 4 条、切模式 / 改输入重置标签；OE.particleSenses(in)=9、OE.semantic 135 / 空间 35 / 连接句式 6；词条页 in、组卷、自测正常 |
| 无头 Chrome（v1.3 冒烟 50 项） | 16 视图；连接词默认 that（9 条用法 + 12 条含 that 固定结构）、点 as 得 8 条、输入 whether 得 6 条、输入 it 聚合强调句 / 形式主宾 / it is...that；按功能看 25 组 191 条、宾语从句 15 条 / 强调句 3 条、功能表内点词转按词查；易混对比 14 卡；词条页 that 聚合 9 条并可跳连接词反查；搜索 whether → 连接词直达；OE.link(that)=21、OE.link(if)=10、linkWords 84、linkByFunc 15/16、linkDiff 14、stats；组卷 / 自测 / 词条页 / 介词反查不回归 |
| 无头 Chrome（v1.4 冒烟 52 项） | 16 视图；词法 → 词根词族：act 词族 14 词树（action / active → actively / activity / inactive / react → reaction / interact → interaction / activate / activist）、43 个词根 chip；点 port 切族（import / export / transport / portable / supportive）；输入 active → 定位 act 并高亮 active、输入中文「做」命中、输入 trans 多匹配、无结果提示、清空回显；词缀大全 71 行（un- / -able / -ible，例词可点）；词条页 visible 出现 vis/vid 词族区块并高亮、按钮跳词根词族；搜索 port / active 直达；OE.roots 43 / root(act).family 14 / family / wordFamily / affixes 71（32+39）/ stats；连接词 / 介词反查 / 组卷 / 自测不回归 |
| 无头 Chrome（v1.5 冒烟 60 项） | 17 视图；语义场默认看（14 条）：look → see → watch → stare → glance → glimpse → gaze → observe → notice → spot → peek → inspect → scan → witness，40 个语义场 chip；点「因为」9 条（because / since / as / for / because of / due to / owing to / thanks to / on account of）；输入「高兴」9 条、输入 look 定位看并高亮 look 行、无结果提示、清空回显；按英文词查：look 得看+高亮、big 得「大」+ 反义词 small、argue 跨 2 个语义场、子串建议；反义词对 61 组筛选；词条页 look 显示语义场整组+高亮、big 显示 big ↔ small、take 显示 0 语义场 1 反义对（take ↔ give）、按钮跳语义场；搜索 看 / because / look 直达；OE.fields 40 / field（名称、单词、子串）/ fieldOf / antonyms 1&61 / antonymPairs / stats；连接词 / 词根词族 / 介词反查 / 组卷 / 自测不回归 |
| 无头 Chrome（v1.6 冒烟 48 项） | 17 视图；词汇「CEFR 分级」子标签：A1 1058 词（300 条上限提示）、搜 book 得 book/textbook/notebook 且显示 A1 n. + B1 v.、切 all 7,476 词、C2 661 词、搜 abundantly 得 C2 adv.、book 在 C2 无结果、重置；词条页 book 显示 CEFR A1 / B1、abolish 显示 B2/C2、take 有 CEFR 行；课标「国际分级 CEFR」：六级表 6 行、24 条考试对照、9 组学段参考、64 个语法点 6 张表、Starters / IELTS / TOEFL 新制 / 虚拟语气 / 倒装进阶、CC BY-SA 归属；OE.cefr(book) / abolish(B2/C2) / 空参 7476 / cefrLevels 6 / cefrExams 24 / cefrGrammar 64（A1 11）/ cefrStage 9 / stats；连接词 / 语义场 / 词根词族 / 介词反查 / 组卷 / 自测不回归 |
| 无头 Chrome（v1.7 冒烟 77 项） | 18 视图；写作表达默认 原因（18 条、12 个意图 chip、正式 65 / 中性 136 / 口语 13）、切 转折 16、输入 结果 18 / 建议 20 / however 匹配 2 个意图并高亮、输入 because 高亮、无结果提示；按英文表达查 however 2 精确（让步 + 转折）/ because 1+1 相关 / suggest 2 意图；按正式度看 3 组 214 条、筛 口语 13、重置；词条页 however / suggest / while 显示「写作表达 · 可表…」并跳意图、take 无该区块；搜索 however / suggest / 转折 / 总结 直达；OE.writeIntents 12 / writing 214 / writingOf however 2 / writingFormal 口语 13 / stats；连接词 / 语义场 / CEFR / 词根词族 / 介词反查 / 组卷 / 自测不回归 |
| 固定 seed | 同码同卷、异码异卷 |

## 已知局限

- 词表为项目精选 343 词，**不是**官方 500/1600/3000 词完整表；释义、学段与单元为项目整理，与教材版本可能有出入。
- 一词多义目前覆盖 **519 个高频词**（1,784 义项），其余词只有分级词库里的核心释义。
- 连接词用法 191 条 / 84 个连接词 × 25 类功能、易混对比 14 组为项目按通行语法书整理，例句与要点自撰；多词连词（如 so...that、hardly...when）未逐一穷举所有变体，欢迎补充。
- 词根词缀为通行词源学（拉丁 / 希腊词根）归纳，43 组词族 420 词为项目按常见派生关系整理；同根词词义已分化（如 sentence、pretend）仍列在同一树下，仅作记忆辅助，非严格历史词源。
- 语义场 40 组 / 326 条英文表达、反义对向词对 61 组为项目按通行词典与教材常见用法整理，侧重点差异与例句自撰，学段为项目推定；近义差异需结合语境，不构成绝对同义或绝对反义（部分为方向相对：lend/borrow、buy/sell）。
- 写作表达 12 类意图 / 214 条为项目按通行写作教材、词典与常见用法整理：正式度、后接结构与例句自撰，学段为项目推定；同一表达可跨意图（however / while / even if / suggest），具体意图与写法需结合语境；未穷举所有同义句式与变体。
- CEFR 词级来自 CEFR-J Wordlist 1.5/1.6（A1–B2）与 Octanove Vocabulary Profile C1/C2 1.0（C1–C2），只覆盖与分级词库匹配的 **7,476 词 / 8,595 条词性-等级记录**；其余 12,067 个分级词库词暂无 CEFR 词级（不代表低于 A1）。CEFR 官方不规定词表；词量为常见教学参考口径。语法点 64 条为项目教研整理（非官方 English Grammar Profile 逐条数据）；考试分数对照整理自主办方公开资料（2026-12），政策与换算以主办方最新公告为准；学段 / 国内考试对照为项目参考、非官方认定。`CEFR词表.json` 因改编 Octanove 数据按 CC BY-SA 4.0 分发，见 `数据源/CEFR词表-LICENSE.txt`。
- 分级词库纯字母词仍有 3 个缺音标（`rdf` / `sy` / `pla`，无法可靠推导的缩写）、147 个缺词性；**已补的 617 条音标中 455 条为规则推导**（屈折 300 / 合成 79 / 派生 76），已抽查（books / hands / studies / specialized / cheaper / unquestionably 等），个别词重音或弱读可能与词典略有差异，欢迎纠错。
- 单元栏来自项目整理（仅填了部分词），**未绑定具体教材版本**，请以学校教材为准。
- 语法例句为项目自撰，供教学演示；时态 16 式含高中选修，初中以 8 式为主。
- 音标以英式为主；48 音素按义务教材通行口径。
- 释义去重后仍有「出现/同意/晴朗的」等短词条是 substring，不会导致一题多解（生成器已做互斥过滤）。
- 未收录词汇辨析的全面数据（如「易混词」30 组之外），无听力和写作评分。

## 参与

- 老师：发现释义/例句/题型有误或想补词，见 [CONTRIBUTING.md](CONTRIBUTING.md)。
- 开发者：改 `数据源/` 或 `模板.html`，跑 `python 构建.py && python 检查.py`，提 PR。
- 反馈：GitHub Issues 选「条目纠错」或「功能建议」。

## 版本

- **v1.7**（模块⑨ 写作与实际表达体系）：新标签「写作表达」——**12 类表达意图 / 214 条英文表达**（原因 18 / 结果 18 / 让步 16 / 转折 16 / 递进 18 / 比较 18 / 假设 18 / 观点 19 / 可能性 18 / 赞同与反对 18 / 建议与请求 20 / 总结 17）；每条给语法类型、正式度（正式 65 / 中性 136 / 口语 13）、后接结构、写法说明、例句、学段（小 20 / 初 78 / 高 95 / 拓 21）；「按表达意图看」「按英文表达查」（however / while / even if / suggest 跨意图）「按正式度看」三模式；词条页显示写作表达区块并跳转，顶部搜索直达；`OE.writeIntents()` / `writing()` / `writingOf()` / `writingFormal()`。顺带修复词条页与 `OE.word()` 的学段名显示为数字的问题（`STAGE_API.name` 传入数值索引 → 阶段 key）。
- **v1.6**（模块⑧ 国际语言能力分级）：课标视图新增「**国际分级 CEFR**」——A1–C2 六级能力 / 语法重点 / 参考词量；**24 条考试对照**（剑桥少儿、剑桥五级、雅思、托福新制 1–6 与旧制、托业、专四专八参考）；9 组学段参考；**64 个语法点**分级；词汇视图新增「**CEFR 分级**」子标签（**7,476 词 / 8,595 条词性-等级记录**，CEFR-J + Octanove，按词性标级、116 条双来源冲突并列）；词条页显示 CEFR 标记；`OE.cefr()` / `cefrLevels()` / `cefrExams()` / `cefrGrammar()` / `cefrStage()`。
- **v1.5**（模块⑦ 同义词、近义词、反义词与语义场）：新标签「语义场」——**40 个中文概念语义场 / 326 条英文表达 / 61 组反义对向词对**；按中文概念反查整组英文表达与侧重点差异（看 14 / 说 17 / 走 13 / 钱 13 / 认为 11 / 减少 11 / 喜欢 10 / 给予 10 / 增加 10 / 因为 9 / 但是 9…），按英文词查所在语义场与反义词对，反义词对可检索；词条页新增语义场整组辨析（高亮当前词）+ 反义词对区块，顶部搜索直达；`OE.fields()` / `field()` / `fieldOf()` / `antonyms()` / `antonymPairs()`。
- **v1.4**（模块⑥ 词根词缀与词族网络）：**43 个词根 / 43 组词族派生树（420 词）/ 71 条词缀大全（前缀 32 / 后缀 39）**；词法 · 构词新增「词根词族」「词缀大全」子标签：可按词根 chip / 单词 / 中文含义查词族，树形显示派生层级（如 act → active → actively / activity / inactive），点单词进词条页；词条页新增同词族树并高亮当前词、可跳到词根词族；顶部搜索直达；`OE.roots()` / `root()` / `family()` / `wordFamily()` / `affixes()`。
- **v1.3**（模块⑤ 从句连接结构全集）：新标签「连接词」——**191 条用法 / 84 个连接词 × 25 类语法功能 / 14 组易混对比**；按连接词反查全部语法功能（that 9 条、as 8 条、whether 6 条、when 6 条、if 5 条…，并列出含该词的固定结构如 so...that / no matter / it is...that）；按语法功能看 25 类分组；易混对比 14 组；词条页聚合连接词用法并可跳转，顶部搜索可直达；`OE.link()` / `linkWords()` / `linkByFunc()` / `linkDiff()`。
- **v1.2**（模块③ 介词核心语义体系）：135 条介词义项全部加**语义标签**（8 类：空间 35 / 时间 10 / 方式·工具 4 / 原因·目的 5 / 对象·关系 26 / 状态·结果 36 / 数量·程度 13 / 连接·句式 6）；介词反查新增「**按语义看**」子表（跨 24 个介词按语义分组）与义项语义筛选；义项表加「语义」列；`OE.particleSenses()` / `OE.semantic()`。
- **v1.1**（模块② 搭配词典大规模扩充）：动词 81 → **128 组 / 590 → 765 条**（+47 组）、形容词 17 → **18 组 / 197 → 215 条**（+adv. + adj.）、名词 14 → **20 组 / 148 → 193 条**（+名词 + 介词 24 条、meet/raise/show/reach/face + 名词）；可反查去重条目 1,232 → **1,460**；搭配「选义 / 补全」题池纳入名词搭配并按 key 去重。
- **v1.0**（模块① 一词多义与义项分级）：一词多义扩到 **519 词 / 1,784 义项**（第二批 92 个动词/名词）；新增题型「**一词多义辨析**」（给例句选义项，干扰项取自同词其他义项，可按 `word` 限定）；词条页加「**用这个词出小卷**」按钮（一键生成 4–6 题直达组卷台）与义项学段分布；自测池加入该题型。
- **v0.9**：一词多义 152 → **427 词 / 1,494 义项**（新增 275 词，小学 353 / 初中 751 / 高中 370 / 拓展 20）；缺音标 620 → **3**（人工 162 + 屈折 300 + 合成 79 + 派生 76）；介词反查新增**来源筛选**（动词 / 形容词 / 名词 / 短语表 / 从句介词），并修正同形合并时义项重复与空分组显示。
- **v0.8**：词条页（一词多义 + 搭配 + 动词结构 + 小品词 + 不规则动词 + 辨析一页聚合）；一词多义 152 词 576 义项；动词支配结构 228 条 / 10 类（to do / doing / sb to do / sb do / that 从句 / 疑问词 + to do / 介词 + doing / 宾补 / 意义不同 / to 的省略还原）；搭配扩量（动词 81 组 590 条、形容词 17 组 197 条、名词 14 组 148 条、从句 43 条、辨析 24 组）；反查同形合并去重（907 → 1,232 条，保留例句）；数据治理（清 3 个错形、补 117 条词性、教材 0 未收录）。
- v0.1 初始版：词汇 343 / 短语 105 / 语音 48 音素 / 语法 10 表 / 95 不规则动词 / 组卷 10 题型。
- **v0.7**：并入人教新起点（小一 50/小二 67）；每词 10 个考试级别徽章（中高考/四六级/考研/托福/雅思/GRE/专四/专八）；教材单元浏览 40 册；搭配字典按介词（at/in/on/out/up…）看全部组合；介词反查一级标题=介词；全部知识点行标学段；课标视图新增「竞赛 · 考级」33 项。
- **v0.6**：阶段改按人教版教材划分（PEP 小学 12 册 / 新目标初中 6 册 / 人教 2019 高中 7 册），学前用剑桥少儿预备级 134 词、小升初预备用《小升初必记》321 词、初高衔接用新概念 1+2 577 词、高三加新概念 3；前段 3,978 → **7,208 条（6,039 单词）**，全库 19,541。
- **v0.5**：词库 343 → 17,843 词，按学习进度 21 阶段（学前→小学1-6→小升初预备→初一二三→初高衔接→高中→四级→六级→考研→专四→专八→拓展）；首页阶段 chip、词汇视图改分级词库、组卷台可按阶段出卷。
- **v0.4**：介词反查（24 个介词/小品词、135 条义项、17 组要点、907 条去重搭配倒排索引，选 in 看全 come in / take in / give in…）。
- **v0.3**：搭配字典（动词 38 组 383 条 / 形容词 124 / 名词 91 / 从句介词 25 / 辨析 14）+ 句型转换 99 题 + 组卷 18 题型（加搭配 2 + 句型转换）。
- **v0.2**：短语扩到 540 条（7 类）+ 38 组易混用法；从句 10 → 16 类；新增句子成分 9、五种基本句型 6、句子结构 4、句子用途 8、倒装 12、虚拟语气 14；新增词类视图（代词/冠词/数词/比较级/名词）；组卷 10 → 15 题型（加从句类型 / 句子结构 / 句子用途 / 特殊句式 / 中文选短语）；例句用「｜」双例扩题池。
