# 更新日志 · CHANGELOG

## v1.17 · 2026-12-26 · 口语俚语库（119 条 · 带语域标注）

**需求**：补充常见俚语与口语固定搭配，方便学生看懂影视、外刊与日常对话；并明确「非正式、作文慎用」。

**数据（新增 `数据源/口语俚语.py`）**
- `SLANG` **119 条** × 8 列：`[英文表达, 中文, 语域, 用法/注意, 例句, 例句翻译, 学段, 标签]`
  - 语域三类：**口语 80 / 俚语 17 / 习语 22**；标签：社交 22 / 评价 18 / 工作学习 14 / 钱物 12 / 情绪 11 / 时间 9 等。
  - 代表条目：break a leg / piece of cake / no big deal / take it easy / chill out / over the moon / hit the sack / hang out / grab a bite / call it a day / hit the books / long time no see / what's up / you bet / no worries / awesome / that's a rip-off / it's a steal / once in a blue moon / be broke / go Dutch / make ends meet / pull an all-nighter / ace a test 等。
- `SLANG_NOTE` 3 条语域说明 + `SLANG_REMIND` 慎用提醒（文案）。
- 标注：**俚语**类明确注「非正式，不要写进中考 / 高考作文」——页面顶部有提示，样例行用「语域」标签着色区分。

**界面与逻辑**
- 词汇页（`VIEWS.words`）新增子标签 **口语俚语 119**（第 7 个），`WTABS` 加入 `['slang', ...]`。
- 新视图 `VIEWS.slang()`：搜索框 `#sg-q`（按英文 / 中文 / 例句 / 标签搜）+ 语域 chip（全部 / 口语 / 俚语 / 习语）+ 表格 6 列（表达 · 中文 · 语域 · 用法 · 例句+译文 · 学段）。
- `WFILT.slangreg` 语域筛选状态；`data-sgreg` 按钮；`[data-sgq]` 全局搜索直达。
- 全局搜索 `doSearch` 加 slang 命中：搜 `hit the sack` → 「口语俚语：hit the sack」，点进去自动切到 slang 子标签并填 `#sg-q`。
- `构建.py` 注入 `slang / slang_note / slang_remind` 与统计；`meta.ver → v1.17`。

**验证**
- 构建 `index.html`（v1.17，4,283,130 字节）；`node --check` 通过。
- `检查.py` **526 项全过**（+5 项 v1.17 断言）。
- 无头 Chrome 冒烟 `v117.html` 11 项 + `v117b.html` 6 项全过（7 个词汇子标签 / 119 行 / 点「俚语」17 条 / 搜索 sack 过滤 / 全局搜索直达 slang 并回填 `#sg-q`）。
- 截图核对口语俚语页（语域标签、例句译文显示正常）。

## v1.16 · 2026-12-26 · 写作进阶（段落组织 / 写作题型 / 论证衔接）

**需求**：① 补充英语写作的段落常见表达与承上启下；② 补充中高考四六级考研常见写作形式（看图写话、命题作文、书信、格式…）与常见段落表达（firstly / secondly / thirdly / 论证衔接）；③ 参考 openyuwen 的论证方式与对应表达知识库。

**数据（新增 `数据源/写作进阶.py`，全部离线内嵌）**
- `PARA_FUNCS` 段落组织过渡语 **68 条**：`[功能, 英文表达, 中文, 语法类型, 后接结构, 例句, 学段]`，功能借 openyuwen「过渡语」按篇章功能分 10 类——**起 12 / 承 9 / 转 6 / 层进 6 / 例证 5 / 因果 6 / 对比 4 / 让步 5 / 排序 7 / 总结 8**；`PARA_FUNC_NOTE` 10 条功能说明。
- `WRITE_TASKS` 写作题型 **12 种**：书信/电子邮件、通知、电子邮件回信、看图写话、命题作文、议论文（观点论证）、图表说明文、演讲稿、日记/记叙文、读后续写、摘要/概要写作、应用文（邀请/建议/求职/道歉）；每种给 `要求 / 格式要点 / 写作范式 / 常用开头 / 常用结尾 / 适用考试`。
- `WRITE_SPECS` 各考试写作要求对照 **5 条**：中考 / 高考 / 四级 / 六级 / 考研 的字数、常见体裁、评分要点。
- `ARG_FUNCS` 论证方式 **11 种**（移植 openyuwen「论证方法」体系）：举例 / 对比 / 因果 / 让步 / 引用 / 比喻 / 归纳 / 演绎 / 类比 / 反面 / 数据论证；每种给 `英文衔接 / 论证模板 / 例句 / 学段`。
- `ESSAY_PAT` 段落骨架模板 **12 条**：议论文（开头 / 主体 / 结尾）、书信（开头 / 主体 / 结尾）、看图写话（开头 / 主体 / 结尾）、图表说明文（开头 / 主体 / 结尾）。

**界面与逻辑**
- 写作表达页（`VIEWS.writing`）新增 3 个子标签：**段落组织**（按语篇功能筛选：全部 / 起 / 承 / 转 / 层进 / 例证 / 因果 / 对比 / 让步 / 排序 / 总结，带功能说明）、**写作题型**（考试要求对照表 + 12 张题型卡）、**论证衔接**（11 种论证方式表 + 按文体分组的段落骨架模板）。
- 新增函数 `ewParaTable / ewParaChips / ewWriteTaskCard / ewArgTable`；`EW_PFUNC` 功能筛选状态、`EW_PFUNC_ORDER` 常量。
- 顶部搜索框对 `para / task / arg` 三个子页同样生效（过滤行 / 题型卡 / 论证表）。
- 返回导航：`navSnapshot / navRestore / navIdentity / navLabel` 带上 `EW_PFUNC` 与三个新模式。
- `构建.py` 注入 `para_funcs / para_func_note / write_tasks / write_specs / arg_funcs / essay_pat` 与统计；`meta.ver → v1.16`。

**验证**
- `构建.py` → `index.html`（v1.16，4,259,602 字节）；`node --check` 通过。
- `检查.py` **521 项全过**（新增 10 项 v1.16 断言）。
- 无头 Chrome 冒烟 v1.16（`Temp/oe_smoke/v116.html`）18 项全过：写作页 6 个子标签 / 段落组织 68 行 + 11 个功能 chip + 点「起」筛选 + 搜索 / 写作题型 12 张卡（看图写话・议论文・读后续写・四六级均在）/ 论证衔接 11 种（举例・对比・让步均在）。
- 截图核对三个子页渲染正常。

## v1.15 · 2026-12-25 · 图片识词卡升级为 OpenMoji 开源插画 + 词库扩到 501 条

**用户反馈**：v1.14 自绘简笔画「太丑太抽象」（猴子/狐狸/熊都很像），要更好看的开源图片；并补充：数字 one–ten 与加减乘除 plus/minus、emoji 常见人物（uncle/aunt/表姐表弟）、房间（bathroom/kitchen/living room…）、太阳系行星（Sun/Earth/Moon/Mars…）、职业对应机构（primary school/middle school/college/university、hospital、court、shopping mall、火车站、飞机场）、公交/出租/轻轨/地铁/有轨电车、工程机械（卡车/挖掘机/吊车）、国家（国旗）、地理名词（bay/mountain/hill/山谷/山脊/峡湾/沙漠/草原/雪地/平原/高原/丘陵/城市/农村 urban）。

**数据与素材**
- 图形来源改为开源 emoji 项目 **OpenMoji 15.1.0**（CC BY-SA 4.0，https://openmoji.org ，来自 unpkg `openmoji@15.1.0/color/svg/`），只保留词条用到的 402 个 SVG；经 `数据源/fetch_openmoji.py` 下载并压缩（去 id、去 g 标签、空白压缩）生成 `数据源/emoji图片.json`（约 1.1 MB，内嵌到 `DATA.emoji_pics`）。
- `数据源/低龄图片词.py` 新增 `V2_GROUPS`：**22 组 501 条 / 457 个词**（数字 17 / 加减乘除 12 / 亲戚 15 / 房间 17 / 学校与设施 18 / 交通工程 22 / 工程机械 8 / 行星 13 / 地形地理 17 / 国旗 18 / 小动物 75 / 交通工具 19 / 蔬菜 20 / 水果 17 / 食物 26 / 身体 14 / 颜色形状 31 / 衣服 20 / 文具学校 30 / 居家 36 / 自然 33 / 家人职业 23）；条目 `[英文, 中文, 学段, 'OM:<hexcode>', 例句]`。
- 许可：新增 `数据源/emoji图片-LICENSE.txt`（CC BY-SA 4.0 署名文本）；`LICENSE-DATA` 追加第三方图形声明；`SOURCES.md` 加行说明；页面词卡底部注明「OpenMoji · CC BY-SA 4.0」。

**界面与逻辑**
- `picHtml(icon, cls)` 支持 `OM:` 前缀（viewBox 0 0 72 72，取 `DATA.emoji_pics[hex]`）与旧的 `ICONS`；`lowPicSvg` 委托 `picHtml`，卷面 / 在线作答 / 错题重练自动沿用。
- 图片识词页分组按钮自动来自 `DATA.low_pics`（22 组 + 全部），搜索与学段筛选照旧。
- 图片题题库新增「**场景分组池**」：出题时把 number/math/family2/room/place/vehicle2/engineer/planet/geo/flag/animal/veg/fruit/food 的核心词混入（去重、最多 60 个），低龄范围（如小学一年级 50 词）也能出到完整 10 题不重复。
- `gens.picmean` / `gens.picmatch` 用 `picIsOm ? DATA.emoji_pics[...] : ICONS[...]` 判素材可用；题目带 `picScene`，卷面显示场景名（如「小动物」）。
- `构建.py` 注入 `emoji_pics`，meta.ver → v1.15。

**验证**
- `构建.py` → `index.html`（v1.15，4,231,826 字节）；`node --check` 通过。
- `检查.py` **511 项全过**（新增 3 项：22 组 501 词 / 素材包 400+ SVG 且每个 OM: 可解析 / 页面注明 OpenMoji；并把旧 12 组 198 断言更新）。
- 无头 Chrome：v1.15 图片页 + 图片题 34 项全过（501 卡 / 501 图标无空 / 23 个分组按钮 / 数字 17、数学 12、行星 13、地理 17、国旗 18、小动物 75 / 搜索 bathroom・kitchen・uncle・mars・bay・plus・China・crane・primary school / 一年级 10 题图片卷渲染 + 在线作答 10/10）。
- 截图核对 OpenMoji 版图卡（小动物分组、数字分组）与图片试卷；线上抽查 v1.15。

## v1.14 · 2026-12-25 · 低龄图片识词卡 + 图片题型（看图选词 / 看词选图）

**用户要求**：学前 / 一二年级单词教学要有对应图片（警车 / 消防车 / 火车 / 飞机 / 汽车 / 自行车 / 摩托车…；蔬菜：卷心菜 / 南瓜 / 土豆 / 番茄 / 青菜 / 芹菜…；小动物…），像儿童识词卡 / 挂画；并且要能生成图片配单词、单词选图片的题目。

**数据**
- 新增 `数据源/低龄图片词.py`：`PIC_GROUPS` 12 组 **198 个**学前 / 小学一二年级常见词（交通工具 16 / 小动物 36 / 蔬菜 14 / 水果 13 / 食物饮料 18 / 身体 12 / 颜色形状 16 / 衣服 17 / 文具学校 15 / 居家 12 / 自然天气 14 / 家人职业 15），每条 `[英文, 中文, 图标键, 例句]`；`LOW_STAGE` 覆盖低龄阶段；`pic_payload()` 输出 `low_pics`。
- `构建.py` 注入 `payload['low_pics']`（meta.ver → v1.14），stats 输出 low_pics 198 / 12 组。
- 图标：195 个**项目自绘矢量简笔画**（SVG 路径，写在 `模板.html` 的 `ICONS`，约 25KB），无第三方图片；许可同代码 Apache-2.0。

**界面**
- 词汇页新增子标签「**图片识词 198**」（`WFILT.tab === 'pics'` → `VIEWS.pics()`）：分组按钮 `data-pfgroup`（全部 / 12 组）、学段 `data-pfstage`、搜索 `#lp-q`（中英文）、卡片网格 `.lp-card`（`.lp-ico` 内联 SVG + 英文 + 中文 + 学段）、「批量出图片题」`#lp-batch`；点卡片进词条（`data-wd`）。
- 首页任务新增「图片识词卡」入口。
- 组卷台：题型新增 `picmean`（看图选词，w3，词汇组）、`picmatch`（看词选图，w3）；选中图片题型时出现「图片范围」：`#p-picgroup`（12 组 + 全部）、`#p-picstage`（跟随范围 / 全部学段 / 学前 / 一年级 / 二年级）。
- 题目渲染：`paperToHtml` 支持 `pic==='mean'`（题干上方大图 `.pq-pic`）与 `pic==='match'`（选项为 4 幅图 `.pq-pic-row/.pq-pic-opt`）；`guessHtml`/`guessBind` 在线作答支持图片题点选与判分；`paperToText` 标注 `[图片题，需在网页查看]`；错题本 / 错题重练 / 学习记录保留 `pic/img/imgOpts`。
- `openPicPaper()`：从图片识词页一键带出「看图识字 · 图片练习」（学前 + 两种图片题型）。

**规则**
- 图片题只在低龄范围出现：`scopeType==='stage'` 且 stage ∈ pre/p1/p2/p3/p4/p5/p6（即学前到小学六年级），或 `book`（教材），或 `all` 且选中「小学」；初中及以上返回 0 题。`picStage` 默认 `'auto'` 跟随范围学段（学前 / 一年级 / 二年级），可选全部学段。
- 图片题带 `g: 'pic:<word>'`，与同范围去重 / 覆盖出卷（`seenG` / `excludeG`）衔接，不会重复出。
- `OE.stats()` 增加 `low_pics: 198, low_pic_groups: 12`。

**验证**
- `构建.py` → `index.html`（v1.14，3,087,236 字节）；`node --check` 通过。
- `检查.py` **508 项全过**（新增 7 项：low_pics 12 组 198 词 / 字段完整 / 与分级词库对照 / ICONS 与视图 / 图片题型 / 图片范围控件 / 渲染）。
- 无头 Chrome：v1.14 图片页 + 图片题 17 项、图片错题与重练 7 项全过；九套用例回归中仅旧断言 `题型 20 → 22` 更新（v110a 29 / v110b 3 / v111 29 / v112 19 / v114 7 / v113 10 / v113b 5）。
- 图标网格预览 195 个逐个检查，修斑马 / 鸟 / 鱼 / 卡车 4 个；截图核对图片识词页与图片试卷。
- 线上抽查 v1.14。

## v1.13 · 2026-12-25 · 覆盖全部知识点出卷（自动算份数 · 按单元逐份 · 默认全选）

**用户要求**：给老师多一个选项——选定某个单元 / 学期 / 年级后连续出卷，直到覆盖对应范围的全部知识点；默认全选该范围出现的所有语法和单词知识点；之后再加卷累计；系统自动算出需要几份卷才能覆盖完，且不重复。

**改动**
- **覆盖分析引擎**：`covGrammarUniverse(cfg)`（该范围题库内全部语法 / 短语 / 句型 / 搭配知识点，≤125 个）+ `covPoolWords(cfg)`；`paperCoverage(cfg, opts)` 返回 `{scope, pool, words:{total,done,undone,...}, grammar:{total,done,undone,uni}, remaining, needPapers, all, done}`；`paperCoverageCfg()`、`coverCoverage()`、`coverScopeKeyGet()`。
- **组卷台**：连续出卷方式改为单选 `p-batchmode`「按份数 / **覆盖全部知识点**」；覆盖模式下显示下拉：`#p-cover-scope`（当前组卷范围 / 整本教材（全部单元 · 按单元顺序）/ 整个年级 / 全部阶段）与 `#p-cover-types`（全部 词+语法（默认全选）/ 只覆盖单词 / 只覆盖语法）；`#p-cover` 面板显示已覆盖 / 未覆盖 / **需要几份卷**、未覆盖示例、整册按单元进度行。
- **范围**：教材「单元」下拉新增 `ALL = 整册（全部单元）`；`paperScope` 的 book 分支支持 `ALL` 并显示单元数；`paperScopeKey` 对整册记为 `bk:id|ALL`；`scopeUnitKeys()` 把整册键展开成各单元键，`paperScopeSeenKey/seenKeyG` 据此合并（「整册」与「单元」互相可见对方已出题）。
- **向导**：`covNumFromMode()` 覆盖模式自动算份数（1–100 取整数，上限 100）；`paperBatchWizard()` 重写——整本教材按单元逐份展开（第 n 份属于第 n 个单元，循环），本批用 `batchSeenQ/batchSeenG` 跨单元去重，每份独立排除集合（单元自己的 + 本批），结束恢复用户原范围；完成文案回报「已覆盖 X / Y 个知识点」。
- 题目对象新增 `unit`；`paperScopeSeenG` 改为委托 `paperScopeSeenKeyG`。
- `构建.py` meta.ver → v1.13；README / 试用手册同步。

**验证**
- `构建.py` → `index.html`（v1.13，2,992,846 字节）；`node --check` 通过。
- `检查.py` **501 项全过**（新增 4 项：覆盖引擎 / 模式与下拉 / 整册 ALL / 整册拆分与本批去重）。
- 无头 Chrome：v1.10 组卷 29 + 迁移 3、v1.11 29、v1.12 19 + 压测 7、v1.13 覆盖 10 + 整册 5 全过；截图核对覆盖分析面板（教材整册 115 词 + 80 语法点，需 20 份）。
- 线上抽查 v1.13。

## v1.12 · 2026-12-25 · 连续出卷 / 同范围去重 / 在线作答自动批改

**用户要求**：「老师选定了范围，能连续出卷，或者能调出过去的出卷记录，保证随机出来的题库不会重复。」

**改动**
- **连续出卷**：组卷台新增「连续出卷 [2–10] 份」输入 + 按钮 `#p-batch-go`；`paperBatchWizard()` 同范围一次生成 N 份，种子按 `基准+1 … +N` 递增，每份写入学习记录（标题 · 范围 · 题量 · 组卷码 · 题型），全部试卷一并渲染、可打印；输入件数被限制在 1–10。
- **同范围去重**：`paperScopeKey(cfg)`（stage/book+unit/exam/cefr/comp/allStage/all+学段）→ `paperScopeSeen(cfg)` 收集该范围历史出过的题目文本，`paperScopeSeenG(cfg)` 收集词级键 `g`；`buildPaper` 支持 `cfg.exclude`（题目文本）与 `cfg.excludeG`（词级键），抽题时命中则跳过；学习记录 `items` 从字符串升级为对象 `{q, tid, g, word, type, ans, opts, a}`（兼容旧字符串记录）。
- **卷内也去重**：词池类题型（词义选择 / 中文选词 / 拼写 / 音标 / 词性）同一份卷共享词池，`seenW` 记录词 → 题型归属，同一个词不会既出词义又出中文选词；`seenG` 按 `g` 去重；题目对象新增 `tid`、`g` 字段。
- **界面**：组卷台「当前范围已出过 N 题（词池 M 词）；再出卷会自动避开这些题」`#p-seen`；「生成」提示加「已避开历史出过的题」；学习记录页新增「组卷去重工具」卡片：当前范围已出题数、清理其他范围记录 `#me-hist-clean`、按范围删除 `[data-me-hist-del]`；批量完成有 toast 与汇总条。
- **在线作答（自动批改）**：新视图 `data-v="guess"`；组卷台「在线作答」`#p-guess` 把当前卷带入可点击卷面（选项按钮 `.gb-opt`），「提交判分」统计得分、显示每题正确答案与解析，答错题自动写入 `LEARN.wrongs`（带真实题型 `tid`），「重做」清空；返回导航快照包含作答状态；`VNOTE.guess` 说明。
- `构建.py` meta.ver → v1.12；README / 试用手册同步。

**验证**
- `构建.py` → `index.html`（v1.12，2,975,021 字节）；`node --check` 通过。
- `检查.py` **497 项全过**（新增 8 项：去重索引函数、连续出卷控件、buildPaper 排除、在线作答、学习记录工具、返回快照、词池共享去重、记录对象化）。
- 无头 Chrome：v1.10 组卷 29 + 迁移 3、v1.11 29、v1.12 19、小词池压测 7 全过（连续 3 份 30 题唯一、再生成与历史 30 题零重叠、小学三年级 10 连出卷 100 题文本与 60 个词全不重复、作答 9/10、错题进本、重做清空）。
- 截图核对连续出卷 3 份界面与在线作答判分界面；线上抽查 v1.12。

## v1.11 · 2026-12-25 · 第三人称单数题型 + 自测沿用范围 + 错题重练

**方向选择**：v1.10 之后，从「已知局限」的 4 个候选中挑了 3 个最容易形成闭环、且不依赖外部数据的：组卷台补动词三单题型（词法组原只有「动词变化」「词性判断」）、自测不再乱抽（沿用上一份卷题型 / 范围）、错题本升级为「错题重练」卷。

**改动**
- `PAPER_TYPES.third = {n:'第三人称单数', w:3, g:'词法'}`（第 20 种题型）；`gens.third` 在 `buildPaper` 里：从 `pool` 里筛 `pos` 含 v / vt / vi 的纯字母单词，按规则变三单（have→has、be→is、do→does、go→goes；以 s/x/z/ch/sh/o 结尾加 es；辅音 + y → ies；其余加 s），干扰项取其他动词的三单形与「原形 + s / es」学生常见错形。
- **自测沿用上一份卷**：`__paperCfg` 现在带 `{cfg, type}`（组卷台「生成」时写入），离开组卷台 / 自测时清空；「来一组」读取它作为 `__quizCfg`（范围 / 题型 / 标题），没有则退回原来的 11 种题型默认；`learnLogAddQuiz` 记录 `title`（上一份卷的标题）。
- **错题重练**（新标签 `data-v="wrong"`，21 个标签、22 个视图）：`makeWrongPaper()` 先按错题本原顺序复用错题原文 + 原选项（`learnLogAddQuiz` 起把 `opts` / `a` 写入 `LEARN.wrongs`），不足时用 `buildPaper` 同题型补齐，最多 40 题；`wrongPaperToText()` 导出含答案文本；页面有「生成错题重练卷 / 打印 / 复制文本」，`VNOTE.wrong` 说明；学习记录页加「去错题重练（N）」按钮并 `bindMe` 绑定跳转；错题题型显示中文名（`PAPER_TYPES[t].n`）。
- `构建.py` meta.ver → v1.11。

**验证**
- `构建.py` → `index.html`（v1.11，2,955,772 字节）；`node --check` 主脚本通过。
- `检查.py` **489 项全过**（新增 4 项：third 题型 / 自测沿用 + 卷名 / 错题重练视图与函数 / 错题记录保存选项）。
- 无头 Chrome 冒烟：v1.10 组卷 29 项 + 旧配置迁移 3 项 + v1.11 新功能 29 项全部通过（三单 j1 8 题与 Unit2 5 题选项校验、自测沿用「词义选择 + 第三人称单数」、10 题全错进错题本、错题重练 10 题含答案、me → wrong 跳转、空错题提示、20 个题型复选框回归）；截图核对错题重练卷与三单小卷。
- 线上抽查 v1.11。

## v1.10 · 2026-12-25 · 组卷台直选年级 / 单元

**用户反馈**：「组卷台那边还是没有办法选择精确到某一个年级或者是单元。」

**原因判断**：v1.9 的 7 类范围藏在一个「组卷范围」下拉里，默认停在「综合 · 精选 343 词（按下方旧学段）」，页面上只有小学 / 初中 / 高中三个勾选框；不先切换下拉就看不到年级或单元选择器（旧 localStorage 的 `scopeType:'all'` 还会一直把它拉回默认）。另外教材单元在切换册次 / 年级后可能残留旧 `unit`，导致词池为空。

**改动**
- **范围来源改为 7 个常显按钮**（`.subtab`，`data-pscope`）：年级 / 学段、教材册次 / 单元、考试词表、CEFR 分级、竞赛 / 考级、综合精选、全部阶段；悬停 `title` 说明每个来源的口径。`id="p-scope"` 保留在按钮组容器上。
- **默认来源改为「年级 / 学段」**（`paperDefaults().scopeType = 'stage'`，`stage:'j1'`）：打开组卷台直接看到 21 个阶段下拉（学前 → 小学一～六年级 → 小升初预备 → 初一二三 → 初高衔接 → 高一～高三 → 四级 / 六级 → 考研 → 专四 / 专八 → 拓展），每项带词数。
- **教材册次 / 单元改为三级级联**：`① 年级筛选`（`#p-bstage`，全部 40 册 + 13 个有教材的阶段）→ `② 教材册次`（`#p-book`，按年级过滤后 2–4 册）→ `③ 单元`（`#p-unit`，整册 + 各单元词数）。选册次自动回填年级；换年级自动重建册次列表并清空单元；换册次清空单元。
- 新函数 `paperBookList()` / `paperBookStageOptions()` / `paperBookOptions()`；`paperScope` 的 book 分支按 `bstage` 过滤并校验 `unit` 是否属于当前册（不再残留空词池）；学段标签改为「年级 / 学段：…」。
- **旧配置迁移**：`scopeV:2`；读到没有 `scopeV` 的旧 `oe_paper_v1` 且 `scopeType==='all'` 时自动改为 `stage`，其余字段（标题 / 题量 / 题型 / 组卷码）保留。
- 文案：组卷台 vnote 与 `README` / 试用手册任务 2、5e 同步；手册仍压回 2 页 A4。

**验证**
- `构建.py` → `index.html`（v1.10，2,947,154 字节）；`node --check` 主脚本通过。
- `检查.py` **485 项全过**（新增 2 项：常显按钮 + 三级级联函数 / 默认 stage 与旧 all 迁移）。
- 无头 Chrome 冒烟 31 项 + 旧配置迁移 3 项全过；截图核对默认「年级 / 学段」与「小学三年级 → PEP 三下 → Unit2」出卷。
- 线上确认：`https://shenhunyan.github.io/openenglish/index.html` 与本地构建产物 md5 一致；Range 请求抽查 v1.10 与 `data-pscope` / `paperBookStageOptions`。

## v1.9 · 2026-12-25 · 音素发音 / 返回导航 / 本地学习记录 / 组卷范围精细化

**用户要求**：① 音频只做音标发音；② 做一个本地临时记录；③ 组卷台学段更精细（竞赛、每个年级、每课每单元、中考 / 高考 / 四六级考前训练）。同时补上上一轮讨论的「跳转后可返回」。

**① 音标发音（`数据源/音素音频.json`，48 音素）**
- 用 **Piper 1.9.2** + **en_GB-vctk-medium**（VCTK 语料，University of Edinburgh，CC BY 4.0）把 IPA 音素序列直接喂给声学模型，合成 48 个孤立音素（r→ɹ、g→ɡ），裁掉首尾静音后转 mp3（单声道 22050 Hz / 32 kbps）；Piper 仅在构建阶段使用、不随项目分发；生成脚本 `数据源/build_phoneme_audio.py`、许可归属 `数据源/音素音频-LICENSE.txt`，`LICENSE-DATA` / `SOURCES` 已注明。
- 48 条 base64 data URI 共约 100 KB 内嵌进 `DATA.phoneme_audio`；语音页「48 音素」每张卡片符号变成可点按钮 `data-phsay`，点击调用 `playPhoneme()` 播放（复用单个 `Audio` 实例，离线可用）；提示改为「点音标可听发音」；`OE.phonemeAudio(sym)`、`stats().phoneme_audio=48`。
- 按用户要求**不做**单词 / 短语 / 例句音频、不接第三方在线发音。

**② 返回导航（内置历史栈）**
- 新状态 `NAV_STACK`（最多 30 步）、`LAST_NAV`、`NAV_RESTORING`；`navSnapshot()` 保存全部视图状态（curV / 词条 / 词汇筛选 / 语法·词类·构词·语音·课标子页 / 介词·连接词·语义场·写作表达·地图焦点 / 组卷配置与当前卷 / 滚动位置）；`navIdentity()` 决定何时算一次新导航；`render()` 自动在视图 / 焦点变化前压入上一快照；`syncLastNav()` 让地图 / 语义场 / 写作 / 连接词 / 词汇筛选等局部输入更新当前快照（不产生多余步骤）。
- 右下角悬浮 `#nav-float` 显示 `#nav-back`：「← 返回：知识地图 · look」「← 返回：词条 · look」「← 返回：首页」等；`navGoBack()` → `navRestore()` 恢复状态、重新 render、滚回离开时位置；打印隐藏；刷新页面后栈清空。
- 覆盖：标签页切换、首页任务、知识地图节点 / 卡片 / 概念入口、词条间跳转、模块互跳、教材单元 / 语义场 / 写作表达 / 连接词 / 词根词族 / CEFR 等。
- `render()` 改为自动管理历史；`phrases` / `words` / `field` / `writing` / `map` / `link` 的输入 handler 末尾加 `syncLastNav()`。

**③ 本地学习记录（新标签「学习记录」`data-v="me"`，第 20 个标签）**
- `localStorage` 键 `oe_learn_log_v1`；`LEARN = {words, papers, quizzes, wrongs}`，读写全部 try/catch；上限 查词 40 / 组卷 20 / 自测 20 / 错题 60。
- 自动记录：`goWord()` → `learnLogAddWord`（去重、最新在前）；组卷（组卷台「生成」、词条页「用这个词出小卷」、知识地图 `paperword`）→ `learnLogAddPaper`（卷名 / 范围 / 题数 / 要求题数 / 组卷码 / 题型 / 原 cfg）；自测全部答完 → `learnLogAddQuiz`（首次作答计分；错题去重入错题本）。
- 「学习记录」页：统计（查词 / 组卷 / 自测 / 错题）、最近查词 chips、组卷记录表（「重新生成」按原 cfg + 原组卷码重出、「删」）、自测记录表、错题本（题目 / 题型 / 你的答案 / 正确答案 / 解析 / 移除）；按钮「导出备份 JSON」「导入备份（文件）」「清空记录（confirm）」；页首与页尾明确「仅保存在本机浏览器 · 临时记录 · 不上传 · 清缓存会丢失」。
- `OE.log()` / `OE.clearLog()`。

**④ 组卷范围精细化（组卷台）**
- `PAPER_SCOPES` 7 类：`all` 综合精选 343 词（旧 g 学段）、`stage` 21 个年级 / 学段、`book` 40 册教材册次 + 单元（整册 / 指定单元）、`exam` 10 类考试词表（中考 / 高考 / 四六级 / 考研 / 托福 / 雅思 / GRE / 专四 / 专八，按 examMask）、`cefr` CEFR 累计 A1–C2（按 cefr_words 最低词级）、`comp` 竞赛 · 考级参考 10 项、`allStage` 全部 19,543 词。
- `PAPER_PRESETS` 10 项：剑桥 KET / PET / FCE / CAE / CPE（CEFR ≤A2/B1/B2/C1/C2）、NEPTS 初中组 / 高中组（中考 / 高考词表）、NECCS C 类参考（四级 + 六级并集）、外研社杯 / 21 世纪杯（高考词表参考）、希望之星（高考词表参考）；每项带 `note` 明确「非剑桥 / 非主办方官方词表 / 以赛事通知为准」。
- 新函数：`paperScope(cfg)`（词池 / gset / 标签 / 说明）、`paperStageRowIndex`、`paperCefrMinMap`、`paperStageCounts`、`paperExamCounts`、`paperCefrCounts`、`paperUnitOptions`、`paperScopeInfoHtml`、`syncPaperScopeInfo`、`paperReadScope`；`buildPaper` 改用 `sc.pool / sc.gset` 并写 `cfg.scopeLabel / scopeNote`；一词多义辨析题也按范围词池过滤（`sePool`）；测试 / 预置词池大小：综合 343、初一 483、PEP 三上 Unit2 19、中考 1,962、CEFR ≤B1 4,218、KET 2,244、NEPTS 高中 3,737、CAE 6,910、全部阶段 19,543。
- UI：`组卷范围` 下拉 + 条件字段（`#p-stage` 21 项 / `#p-book` + `#p-unit` / `#p-exam` 10 项 / `#p-cefr` 6 项 / `#p-comp` 10 项 / 旧学段复选框仅综合模式显示）；`#p-scope-info` 显示「词池 N 词 + 范围口径说明」；切换范围只重绘表单不自动重出卷；卷面与复制文本加「范围：…」；`#p-msg` 显示 `共 X 题 · 范围`，题量不足时提示「可减少题量、换范围或增加词汇类题目」；`window.__paperCfg` 保存当次卷配置，避免改表单污染已生成卷的卷面范围。
- `OE.paperScope(cfg)` 返回 `{type,label,note,size,gset}`、`OE.paperPresets()` 返回 10 项。

**验证**
- `检查.py` **483 项全过**（新增 4x 组 32 项：音素音频 48 条 / data URI / 文件与许可 / 播放函数 / OE 接口；组卷 7 类范围 / 预设 10 项 / 非官方标注 / 范围提示 / 数据口径 483·1962·3737 / CEFR 累计 1058·2244·4218·6248·6910·7476 / 教材 Unit2 19 词；本地学习记录存储 / 页面四区块 / 导出导入 / 清空 / OE 接口 / 提示；返回历史栈 / 悬浮按钮 / 滚动恢复 / 输入同步；视图表加 me；词库 ver v1.9）。
- 无头 Chrome 冒烟 **99 项全过**：20 视图；语音 48 播放按钮 + 点 /iː/ 设置 Audio；范围词池与 6 组词池成员校验（j1 / Unit2 / 整册 / 中考 / CEFR A2 / FCE B2 / 全部阶段 / 旧精选）；Unit1 仅 3 词时返回 3 题；UI 切册次 Unit2 生成 10 题 + 卷面范围 + 组卷记录；学习记录查词去重 / 组卷记录 / 重开原卷 / 自测 5 对 5 错 / 错题 5 条 / 移除 / 清空 / localStorage 写入；返回导航标签页、map look→词条→返回→首页、map look→语义场→返回、map however→写作表达→返回、词条 look→take→返回；其余模块不回归。
- 截图核对语音页、单元小卷、学习记录页；手册加 5e 任务后压回 **2 页 A4**；README / SOURCES / LICENSE-DATA / CHANGELOG / 记忆同步。

## v1.8 · 2026-12-25 · 模块⑩ 真正的英语知识地图：总览 + SVG 关联图 + 跨模块交叉 + 示例路径 · 十大模块收官

**用户要求**：「十大模块一个个做吧」→ 最后一项 模块⑩ 真正的英语知识地图：把词条页、词族、语义场、写作表达、连接词、介词反查、搭配、CEFR、教材串成一张网，支持从任意知识点出发。

**数据**：无新增外部数据 / 数据文件；知识地图完全由现有数据运行时计算（`mapNet` 聚合 `word_senses / phrases / colloc / verb_patterns / particle_senses / links / families / fields / antonyms / write_exprs / confuse / verbs / cefr_words / textbook`），新增 `mapTextbookIndex()` 把 40 册教材的单元词条倒排为「单词 → 册 / 单元」索引。

**页面（新标签「知识地图」，第 19 个顶层 tab，data-v="map"）**
- 状态 `MP_MODE = 'overview' | 'from'`、`MP_Q = ''`、`MP_SEEDS = ['look','take','however','act','because','suggest','in','big']`、`MP_TB` 缓存。
- **总览**（`mapOverviewHtml`）：hero 统计（19,543 词 / 519 多义 1,784 义项 / 1,460 可反查搭配 / 228 动词结构 / 191 连接词用法 / 135 介词义项 / 43 词族 420 词 / 40 语义场 326 表达 / 12 意图 214 条 / 7,476 CEFR 词 / 40 册教材）；**11 张模块卡**（词条页 + 一词多义 / 搭配 / 介词反查 / 动词支配 / 连接词 / 词根词族 / 语义场 / CEFR / 写作表达 / 知识地图，各带统计、例子与入口按钮）；**6 张跨模块交叉卡**（连接词 × 写作表达 22、语义场 × 写作表达 30、语义场 × 连接词 13、词条页 × 全模块 1,460、教材 × 分级词库 40 册 10,339 词条、CEFR × 词条页 7,476；前三者由 `mapCrossStats` 运行时求交，交集词可点开关联图）；**8 条示例路径**（seed → 前 5 个关联节点，每步带数量并可点）；常用工具入口。
- **从知识点出发**（`renderMapFrom`）：
  - 单词（按 ASCII 单词入口，`net.base` 存在）：头部词信息（音标 / 词性 / 释义 / 学段 / 10 类考试徽章 / 词频 / CEFR）+ **SVG 放射关联图**（`mapSvg`，中心词 + 最多 12 个卫星节点；节点类别：一词多义 / 搭配与短语 / 动词结构 / 小品词义项 / 连接词功能 / 词根词族 / 语义场·反义 / 写作表达 / 易混辨析 / 不规则动词 / CEFR 词级 / 教材单元；节点可点、走全局委托）+ **关联明细卡片**（每类一张：样例 + 数量 + 按钮，如「一词多义 5 条义项」「搭配与短语 26 条」「动词结构 3 条」「语义场 / 反义 1 个语义场」「CEFR 词级 A1 / A1」「教材单元 4 处」）+ 快捷按钮「打开词条页 / 用这个词出小卷」。
  - 概念级入口（`mapAltCards`）：非单词查询不进单词图（`mapNet` 对非单词返回空壳），改出卡片 —— 词根词族 / 写作表达意图 / 写作表达多词表达 / 语义场（名称或成员）/ 连接词（精确 + token，不用子串 fallback）/ 介词小品词 / 不规则动词；如「看」→ 语义场 看（视觉）14 词；「原因」→ 写作表达 原因 + 语义场 因为（原因）；「in short」→ 写作表达；「so that」→ 连接词。
  - 未知词给前缀相近词（最多 12 个，`mapSuggest`）。
- **跳转**（`mapJump`）：hub / field / fieldname / anti / writing / intent / link / pidx / sense / roots / verbpat / confuse / irr / cefr / tb（带册 id + 单元）/ paperword（一词多义小卷）/ view / mapw。
- 事件委托 `[data-mpm]`、`[data-mpj]`、`[data-mapw]`；bindView map 输入框实时切模式（空 → overview，有值 → from）并高亮子标签。
- **搜索**：顶部搜「知识地图 / 知识网络 / 图谱」→「知识地图：总览 · 模块总网」直达（`data-mpm2`）。
- **OE**：`map(w)` 返回 `{word, base:{word, ipa, pos, zh, stage, stageName, exams}, senses, colloc, patterns, particle, link, family, fields, antonyms, writing, confuse, irregular, cefr, textbook, nodes}`；`mapOverlaps()` 返回 `{linkWrite, fieldWrite, fieldLink}`。

**修（v1.8 过程中）**
- `mapNet` 对非单一单词（中文 / 多词表达）直接返回空壳，避免中文「看」误命中共混辨析中文组名或 `in short` 误入单词图；`mapAltCards` 的连接词匹配改为精确 / token 匹配（不再用 `linkLookup` 的子串兜底，避免「原因」「lo」误出连接词卡）。
- 单词图写作表达明细改为显示 `说明（正式度 · 后接结构）`（原误显示 正式度 · 后接结构）。

**验证**
- `检查.py` **451 项全过**（新增 4w 组 19 项：视图 / 核心与辅助函数 / 交互属性 / 文案 / 种子词 / 搜索直达 / 跳转覆盖 / OE 接口 / 交叉统计 48·92·303 与 22·30·13 / 6 张交叉卡 / 教材出现 4·4·1·2·4·4·4·7 与索引去重 / however·suggest 跨意图 / 种子词义项 / 连接词条数 / 未知词提示；视图表加 map；词库 ver v1.8）。
- 无头 Chrome 冒烟 **95 项全过**：19 视图；总览 17 卡 / 8 路径 / 22·30·13 / 1460 / 40 册 10,339；look 7 节点 + 7 明细卡 + 快捷按钮 → 点 SVG 搭配节点副词反查 26 条 → 回 map → 词条页 → 教材 pep_yishang Unit3 → CEFR 页；however 5 节点 + 写作表达 让步/转折 → 写作表达 2 意图；because 6 节点 → 连接词 2 条；in 6 节点（141 / 9 / out）→ 义项模式；take 8 节点 → 反义词对 take ↔ give；act 5 节点 → 词根词族 act；big 3 节点 7 教材处；「看」语义场卡 → 语义场；「原因」2 类入口 → 写作表达 18 条；「in short」→ 写作；「so that」→ 连接词 2 功能；zzzz 无结果、lo 12 个相近词；although 交叉词 → 关联图（1 类意图）；搜「知识地图」直达；`OE.map('look')`（5/26/3/看（视觉）/4 教材/7 节点/小学一年级/CEFR 2 条）、however、take、in、null、`mapOverlaps()`；写作 / 语义场 / 连接词 / CEFR / 词根词族 / 介词反查 / 组卷 / 自测 / 词条 take 不回归。
- 截图核对总览（模块卡 / 交叉 / 路径）与 look 关联图、概念入口「原因」；手册加 5d 任务后仍压回 **2 页 A4**；README / SOURCES / CHANGELOG / 记忆已同步。

## v1.7 · 2026-12-25 · 模块⑨ 写作与实际表达体系：12 类意图 / 214 条表达 / 8 列（类型·正式度·后接·说明·例句·学段）· 顺带修学段名显示

**用户要求**：「十大模块一个个做吧」→ 模块⑨ 写作与实际表达体系（按表达意图组织，含关联表达、正式程度、后接结构、例句与场景，可中文意图反查英文表达）。

**数据（新 `数据源/写作表达.py`）**
- `INTENTS`：**12 类表达意图** × 4 列（意图 / 类别 / 说明 / 写作提示），类别 逻辑关系 8（原因 / 结果 / 让步 / 转折 / 递进 / 比较 / 假设 / 总结）+ 观点态度 4（观点 / 可能性 / 赞同与反对 / 建议与请求）；每类写作提示说明后接结构与易错点（如 because / because of、although 不与 but 连用、despite 不与 of 连用、suggest 不接 sb. to do、Would you mind + doing）。
- `EXPRS`：**214 条英文表达** × 8 列 `[意图, 英文表达, 语法类型, 正式度, 后接结构, 中文说明 / 写法, 例句, 学段]`；每意图 16–20 条：原因 18 / 结果 18 / 让步 16 / 转折 16 / 递进 18 / 比较 18 / 假设 18 / 观点 19 / 可能性 18 / 赞同与反对 18 / 建议与请求 20 / 总结 17。
  - 正式度：正式 65 / 中性 136 / 口语 13；学段：小学 20 / 初中 78 / 高中 95 / 拓展 21。
  - 语法类型：介词短语 41 / 固定表达 23 / 动词 22 / 连接副词 19 / 副词 19 / 连词 17 / 连词短语 16 / 句型 16 / 动词短语 13 / 情态动词 9 / 从句引导词 7 / 介词 6 / 形容词 2 / 其他。
  - **92 个单词形表达全部在 19,543 词的阶段词库中**（可点进词条页）；不同表达 210 个，4 个跨意图：`however`（转折 + 让步）、`while`（转折 + 让步）、`even if`（让步 + 假设）、`suggest`（观点 + 建议与请求）。
  - 覆盖举例：原因 because / since / as / for / because of / due to / owing to / thanks to / on account of / in that / given that / considering / result from / stem from / account for / contribute to / be responsible for / give rise to；结果 so / therefore / thus / hence / consequently / as a result / as a consequence / accordingly / result in / lead to / bring about / end up / so that / so...that / such...that / only to / too...to / as a result of；让步 although / though / even though / even if / while / despite / in spite of / despite the fact that / regardless of / no matter how / no matter what / whatever / however / much as / notwithstanding / adj.+as+主语+系动词；转折 but / however / yet / while / whereas / nevertheless / nonetheless / on the contrary / on the other hand / in contrast / by contrast / instead / rather / anyway / still / in fact；递进 and / besides / moreover / furthermore / in addition / additionally / what is more / not only...but also / as well as / also / too / even / above all / in particular / especially / let alone / not to mention / to make matters worse；比较 than / as...as / not as...as / the more...the more / compared with / compared to / in comparison with / by comparison / similarly / likewise / in the same way / just as / unlike / the same as / different from / more and more / prefer...to... / as...as possible；假设 if / unless / in case / as long as / so long as / provided that / on condition that / suppose / assuming that / only if / if only / even if / otherwise / or else / but for / without / what if / were it not for；观点 think / believe / consider / hold / argue / claim / suggest / in my opinion / in my view / as far as I am concerned / from my perspective / it seems that / it appears that / it is said that / apparently / personally / when it comes to / according to / as for；可能性 may / might / could / must / can / perhaps / maybe / probably / likely / unlikely / certainly / definitely / surely / of course / there is no doubt that / seem to / tend to / in all likelihood；赞同与反对 agree / disagree / approve / disapprove / support / oppose / object / favor / in favor of / against / I couldn't agree more / exactly / I'm afraid not / I see your point, but / I beg to differ / admittedly / no wonder / that is true, but；建议与请求 should / ought to / had better / why not / why don't you / let's / shall we / could you / would you mind / please / suggest / recommend / propose / advise / urge / request / demand / if I were you / I'd like you to / would you like to；总结 in short / in brief / in conclusion / to sum up / to conclude / in summary / all in all / overall / on the whole / generally speaking / in general / in a word / briefly / finally / lastly / in the end / eventually。

**页面（新标签「写作表达」，第 18 个顶层 tab，data-v="writing"）**
- 三模式：**按表达意图看**（12 个意图 chip 带条数；意图卡 = 名称 / 类别 / 说明 / 写作提示；同意图表达表 = 英文表达 / 类型 / 正式度徽章 / 后接结构 / 说明 / 例句 / 学段；输入中文意图或英文表达自动定位并高亮当前行，匹配多个意图时给候选 chip 与「其他匹配意图」摘要）、**按英文表达查**（输入 however / because / suggest 等，反查所属意图；精确匹配在前、含该词的相关表达在后，并高亮）、**按正式度看**（正式 / 中性 / 口语三组 + 顶部正式度 chip 筛选）。
- `.reg-tag` 三色正式度徽章（正式紫 / 中性蓝 / 口语橙）；`.wlink` 单词跳词条页。
- **词条页**：单词语义上的单条表达（如 however / while / because / suggest）新增「写作表达 · 可表「…」· N 条」区块（整表 + 「在写作表达里看 →」按钮）；非表达单词不显示。
- **顶部搜索**：搜 however / suggest 出「写作表达：however 可表 让步 / 转折」直达按英文表达查；搜 转折 / 总结 出「写作表达：转折（逻辑关系）16 条表达…」直达意图。
- **OE**：新增 `writeIntents()` / `writing(intent)` / `writingOf(word)` / `writingFormal(level)`；`stats()` 加 write_intents / write_exprs。
- **顺手修复**：词条页阶段标签与 `OE.word().base.stageName` 原把数字索引传给 `STAGE_API.name()`（显示成「8」等数字），改为 `STAGE_API.name(STAGE_API.ofWord(...))`（如 however → 高一 / 初一；look → 小学一年级）；`检查.py` 加防回归断言。

**验证**
- `检查.py` **432 项全过**（新增 4v 组 36 项：12 意图 × 4 列、意图顺序与类别 8+4、214 条 × 8 列、正式度 65/136/13、学段 20/78/95/21、各意图条数、92 个单词形表达全部在词库、210 个不同表达、4 个跨意图归属、例句标点、12 个意图重点表达逐个覆盖、模板 / 词条页 / 搜索 / OE 接口存在、阶段名修复断言；视图表加 writing；词库 ver v1.7）。
- 无头 Chrome 冒烟 **77 项全过**：18 视图；写作表达默认 原因 18 条、12 chip、切 转折 16、输入 结果 18 / 建议 20 / however 匹配 2 个意图并高亮 / because 高亮 / 无结果；按英文表达查 however（2 精确：让步 + 转折）/ because（1+1 相关）/ suggest（2 意图）；按正式度看 3 组 214 条、筛 口语 13、重置；词条页 however / suggest / while 写作表达区块与跳意图、take 无区块；搜索 however / suggest / 转折 / 总结 直达；`OE.writeIntents()=12`、`OE.writing()=214`、`OE.writingOf('however')=2`、`OE.writingFormal('口语')=13`、`stats`；连接词 / 语义场 / CEFR / 词根词族 / 介词反查 / 组卷 / 自测不回归。
- 截图核对写作表达两模式（意图表 + 英文表达查）；手册仍 **2 页 A4**；README / SOURCES / CHANGELOG / 手册 / 记忆已同步。

## v1.6 · 2026-12-25 · 模块⑧ 国际语言能力分级：CEFR A1–C2 · 词级 7,476 词/8,595 条 · 24 条考试对照 · 64 个语法点

**用户要求**：「十大模块一个个做吧」→ 模块⑧ 国际语言能力分级（CEFR 等），要求核实来源与开放授权、落实到词义 / 词性而非整词粗略分级。

**来源核查（2026-12-25）**
- **CEFR-J Wordlist 1.5/1.6**（东京外国语大学投野研究室）：官网说明可免费用于研究、教育及商业用途，须适当引用；官方提供 Ver1.6 xlsx（https://www.cefr-j.org/data/CEFRJ_wordlist_ver1.6.zip，7,799 条 A1–B2）。
- **Octanove Vocabulary Profile C1/C2 1.0**（Octanove Labs，CC BY-SA 4.0）：经 `openlanguageprofiles/olp-en-cefrj` 仓库获取 2,136 条 C1–C2。
- **IELTS / ETS 官方对照**：雅思 4.0–5.0 B1、5.5–6.5 B2、7.0–8.0 C1、8.5–9.0 C2；托福 2026-01-21 起新制 1–6 分制与 CEFR 对照表（6=C2、5–5.5=C1、4–4.5=B2、3–3.5=B1、2–2.5=A2、1–1.5=A1）；旧制 0–120 分作参考另列（42–71 B1 / 72–94 B2 / 95–113 C1 / 114–120 C2）；托业 L&R 五档（120–220 A1 … 945+ C1）。

**数据**
- 新 `数据源/CEFR词表.json`（200 KB）：把两份词表按「单词 + 词性」匹配到分级词库后裁剪，**7,476 词 / 8,595 条「词 + 词性」等级记录**；等级词数 A1 1058 / A2 1297 / B1 2189 / B2 2303 / C1 757 / C2 661；按等级条目数 1162 / 1353 / 2281 / 2388 / 828 / 700。**词性级分级**示例：book n. A1 / v. B1；take n. B1 / v. A1；present n. A1 / v. B2 / adj. B1；fine adj. A1 / n. B1 / adv. B2 / v. B2；that conj. A1 / det. A1 / pron. A1 / adv. B2。116 条同词同词性在两来源等级不同 → 并列「B2/C2」（如 abolish v. B2/C2）。
- `数据源/CEFR词表-LICENSE.txt`：逐项归属与许可说明；`CEFR词表.json` 因改编 Octanove 数据按 **CC BY-SA 4.0** 分发（`LICENSE-DATA` 已加特别说明；代码仍 Apache-2.0、其余项目数据 CC BY 4.0）；`SOURCES.md` 已列来源与检索日期。
- 新 `数据源/国际分级.py`：
  - `CEFR_LEVELS` 6 级 × 6 列（级别 / 名称 / 总体能力 / 语法重点 / 参考词量 / 考试学段参考）；
  - `CEFR_EXAMS` **24 条** × 5 列（剑桥少儿 3、剑桥五级 5、雅思 4、托福新制 1 + 旧制 4、托业 5、专四/专八参考 2）；
  - `CEFR_STAGE` 9 组学段 / 国内考试参考（明确项目参考、非官方认定）；
  - `CEFR_GRAMMAR` **64 条** × 4 列（A1 11 / A2 11 / B1 11 / B2 11 / C1 10 / C2 10；项目教研整理，非官方 EGP 逐条数据）。
- 构建.py：import 国际分级 + 读取 CEFR词表.json；`payload` 加 `cefr_words / cefr_counts / cefr_levels / cefr_exams / cefr_stage / cefr_grammar`；`meta` 加 `cefr_words 7476 / cefr_entries 8595 / cefr_grammar 64 / cefr_exams 24 / cefr_level_words`；ver **v1.6**；词库 `meta.ver=v1.6`。

**页面**
- **课标 · 题型 → 新子标签「国际分级 CEFR」**（第 7 个子标签）：顶部声明「CEFR 官方不规定词表」+ 数据来源；六级能力表；24 条考试对照表；9 组学段参考；按 A1–C2 分组的 64 条语法点表（语法点 / 结构要点 / 例句）；页脚归属声明（Tono Lab / Octanove CC BY-SA 4.0 / 剑桥 / IELTS / ETS）。CEFR 级别用 `.cefr-tag` 六色徽章。
- **词汇视图 → 新子标签「CEFR 分级」**（第 5 个子标签，`data-wtab="cefr"`）：级别下拉（全部 7,476 + A1–C2 各词数）、词性、搜索、重置；按 CEFR 级别分组表格（单词 / 音标 / 词性 / 释义 / **CEFR（按词性）** / 考试级别 / 词频），上限 300 条；`cefrCell()` 渲染「等级徽章 + 词性」序列（如 `A2` adv. `A1` prep.）。
- **词条页**：有 CEFR 记录的词在考试级别下方显示「CEFR（按词性）：…」；无记录的词不显示。
- **OE**：新增 `cefr(w)`（空参返回 7,476 词列表；单词返回 `{word, entries:[{pos, level, levels}]}`）、`cefrLevels()`、`cefrExams()`、`cefrGrammar(level)`、`cefrStage()`；`stats()` 加 cefr_words / cefr_entries / cefr_levels / cefr_exams / cefr_grammar。

**验证**
- `检查.py` **395 项全过**（新增 4u 组 28 项：7,476 词全在词库、8,595 条、词性/等级合法、各级条目数与词数、book/take/present/fine/abolish/abundantly 样例、六级表、24 条考试对照与类别计数、剑桥少儿/雅思/托福新制旧制对照、9 组学段参考、64 条语法点与分布、模板 / 词条页 / 接口存在、3 个数据文件存在；词库 ver v1.6）。
- 无头 Chrome 冒烟 **48 项全过**：17 视图；CEFR 词表 A1 1058 词、搜 book 得 3 词（book/textbook/notebook）且 A1 n. + B1 v.、切 all 7476、C2 661、搜 abundantly 得 C2 adv.、book 在 C2 无结果、重置；词条页 book / abolish / take；课标 CEFR 子页（6 级、24 条、9 组、64 个语法点 6 张表、Tono / CC BY-SA 归属）；`OE.cefr('book')` / `abolish` 并列 B2/C2 / 空参 7476、`cefrLevels()=6`、`cefrExams()=24`、`cefrGrammar()=64`（A1 11）、`cefrStage()=9`、stats；连接词 / 语义场 / 词根词族 / 介词反查 / 组卷 / 自测不回归。
- 截图核对 CEFR 词表页与课标 CEFR 子页；手册仍 **2 页 A4**；README / SOURCES / LICENSE-DATA / CHANGELOG / 手册 / 记忆已同步。

## v1.5 · 2026-12-25 · 模块⑦ 同义词近义词反义词语义场：40 个语义场 / 326 条表达辨析 / 61 组反义对向词对

**用户要求**：「十大模块一个个做吧」→ 模块⑦ 同义词、近义词、反义词与语义场（中文概念反查英文表达）。

**数据（新 `数据源/语义场.py`）**
- `FIELDS`：**40 个中文概念语义场** × 3 列（语义场 / 场景 / 一句话说明）—— 看（视觉）· 说（言语）· 走 · 跑 · 笑 · 哭 · 高兴 · 生气 · 悲伤 · 害怕 · 聪明 · 漂亮 · 大 · 小 · 好 · 坏 · 重要 · 因为 · 但是 · 所以 · 认为 · 喜欢 · 讨厌 · 给予 · 获得 · 增加 · 减少 · 帮助 · 问题 · 工作 / 职业 · 旅行 · 钱 / 费用 · 安静 · 快速 · 容易 · 困难 · 足够 · 几乎 / 大约 · 最后 · 立刻。
- `FIELD_WORDS`：**326 条英文表达** × 6 列（语义场 / 英文表达 / 词性 / 侧重点差异 / 例句 / 学段），322 个不同表达（argue / add / rush / dash 跨两场）；学段 小 72 / 初 110 / 高 106 / 拓 38；每组 4–17 条（看 14、说 17、走 13、钱 13、认为 11、减少 11、喜欢 10、给予 10、获得 10、增加 10、高兴 9、好看 9、因为 9、但是 9…）；307 个单词全部在分级词库（4 个未收录词 effortless / good-looking / irritated / terrified 已替换/删去）。
  - 看（视觉）：look / see / watch / stare / glance / glimpse / gaze / observe / notice / spot / peek / inspect / scan / witness。
  - 说（言语）：say / tell / speak / talk / chat / whisper / shout / scream / murmur / announce / declare / mention / explain / describe / argue / discuss / add。
  - 因为：because / since / as / for / because of / due to / owing to / thanks to / on account of。
  - 但是：but / however / yet / while / whereas / although / though / nevertheless / on the contrary。
  - 增加 10 / 减少 11 / 给 10 / 获得 10 / 认为 11 / 喜欢 10 / 讨厌 8 / 帮助 8 / 问题 7 / 工作 8 / 旅行 7 / 钱 13 / 安静 5 / 快速 6 / 容易 5 / 困难 6 / 足够 4 / 几乎大约 6 / 最后 5 / 立刻 5。
- `ANTONYMS`：**61 组反义 / 对向词对** × 5 列（词 A / 词 B / 中文说明 / 例句 / 学段：小 41 / 初 18 / 高 2）；含严格反义（big/small、accept/refuse、expand/shrink、safe/dangerous…）与方向相对（lend/borrow、buy/sell、give/take、push/pull…）。

**页面（新标签「语义场」，第 17 个顶层 tab，data-v="field"）**
- **按语义场看**：40 个语义场 chip（带成员数）+ 语义场卡（名称 / 场景 / 说明 / 词数）+ 同义辨析表（英文表达 wlink / 词性 / 侧重点差异 / 例句 / 学段）。输入中文概念（看 / 因为 / 高兴）或英文词（look）自动选中并高亮所在行；匹配多个时列出词场候选；无结果提示。
- **按英文词查**：输入/点选单词 → 显示所在语义场整组辨析（高亮当前词）+ 该词反义词对（big → 大 + big ↔ small）；argue 同时显示「说（言语）」「认为（观点）」两场；未知词给子串建议；空输入给 21 个常用词快捷入口。
- **反义词对 61**：表格式检索（词 A ↔ 词 B / 中文说明 / 例句 / 学段），输入 big / borrow / 允许 均能过滤。
- **词条页**：词条若在语义场或反义词对中，新增「语义场 · 近义辨析」区块（各组标题 + 整组表 + 当前词高亮 + 「按语义场看 →」按钮）与「反义 / 对向词对」表（如 take ↔ give）；无关联词不显示。
- **顶部搜索**：搜「看」「because」「look」出「语义场：看（视觉）…」「语义场：因为（原因）…」「反义词对：…」直达。
- **OE**：新增 `fields()` / `field(q)`（名称、精确单词、中文子串）/ `fieldOf(w)` / `antonyms(w)` / `antonymPairs()`；`stats()` 加 semantic_fields / field_words / antonym_pairs。

**验证**
- `检查.py` **367 项全过**（新增 4t 组 31 项：40 语义场 × 3、326 条 × 6 与归属、学段、重点词场条数、每组 ≥4、跨场统计 322、307 单词在词库、看/说/因为/但是/大/增加/减少重点成员、61 反义词对 × 5 与不重复、词库覆盖、模板 / 词条页 / 搜索 / OE 接口；视图表加 field；词库 ver v1.5）。
- 无头 Chrome 冒烟 **60 项全过**：17 视图；语义场 看 14 条、因为 9 条、输入高兴 9 条、输入 look 定位高亮、无结果、清空回显；按英文词 look/big/argue/lo/zzzz；反义词对 61 → 筛 1 组；词条页 look / big / take（0 语义场 1 反义对）与跳转；搜索 看 / because / look；`OE.fields()=40`、`field('看')=14`、`field('look').field='看（视觉）'`、`fieldOf('argue').length=2`、`antonyms('big')=1`、`antonyms()=61`、`stats()`；连接词 / 词根词族 / 介词反查 / 组卷 / 自测不回归。
- 截图核对语义场视图：语义场卡、14 行辨析表、学段徽章、40 个语义场 chip 正常。

## v1.4 · 2026-12-25 · 模块⑥ 词根词缀与词族网络：43 个词根 / 43 组词族树 420 词 / 71 条词缀大全

**用户要求**：「十大模块一个个做吧」→ 模块⑥ 词根、词缀与词族网络（从词到词族双向查）。

**数据（新 `数据源/词根.py`）**
- `ROOTS`：**43 个词根** × 5 列（词根 / 含义 / 变体 / 例词 / 学段）—— act / port / spect / dict / struct / form / duc·duct / mit·miss / ceive·cept / fer / pos·pon / tract / ject / scrib·script / vis·vid / cred / fin / gen / grad·gress / log / man·manu / memor / mov·mot / nat / pend·pens / plic·ply / press / rupt / sens·sent / tain·ten / tend·tens / vert·vers / viv·vit / voc / cede·ceed·cess / fac·fact·fect / graph / lect·leg / uni / serv / sist·sta / val / ven·vent。
- `AFFIXES`：**71 条词缀**（前缀 32 / 后缀 39）× 5 列（类型 / 词缀 / 含义 / 例词 / 学段）—— 前缀含 un-、in-/im-/il-/ir-、dis-、re-、pre-、post-、inter-、trans-、sub-、super-、tele-、auto-、bi-/tri-/multi-、micro-/macro-、anti-、co-/com-/con-、en-/em- 等；后缀含 -er/-or、-ist、-tion/-sion、-ation、-ment、-ness、-ity、-ance/-ence、-ship、-hood、-dom、-age、-al、-ic/-ical、-ive、-ous、-ful、-less、-able/-ible、-ly、-ward(s)、-ize、-ify、-en、-th、-some 等。
- `FAMILIES`：**43 组词族派生树 / 420 个节点**（节点 5 列：单词 / 词性 / 释义 / 学段 / 子节点；三级派生：一级 216 · 二级 186 · 三级 18），420 个节点全部在分级词库且跨词族不重复；每组 ≥3 词（act 14 词、sist/sta 17 词）。
  - act：act → action / active → actively / activity / inactive / actor / actress / react → reaction / interact → interaction / activate / activist。
  - port：port → import / export / transport → transportation / report → reporter / support → supportive / portable。
  - spect / dict / struct / form / duc·duct / mit·miss / ceive·cept / fer / pos·pon / tract / ject / scrib·script / vis·vid / cred / fin / gen / grad·gress / log / man·manu / memor / mov·mot / nat / pend·pens / plic·ply / press / rupt / sens·sent（含 sentence 词义分化）/ tain·ten / tend·tens / vert·vers / viv·vit / voc / cede·ceed·cess / fac·fact·fect / graph / lect·leg / uni / serv / sist·sta / val / ven·vent。

**页面（词法 · 构词新增两个子标签；不新增顶层 tab）**
- **词根词族**：顶部输入框 `#wr-q`（按词根 / 词族单词 / 中文含义搜：输入 `active` 自动定位 act 并高亮 active；输入「做」按含义命中；输入 `trans` 列出多个匹配词族）+ 43 个词根 chip（带词族词数）；词根卡片（词根 / 含义 / 变体 / 学段 / 例词 / 词族词数）+ **词族派生树**（等宽树形前缀 `├── └── │`，缩进表示层级，每行单词可点进词条页 + 词性 / 释义 / 学段徽章）+ 用法提示。
- **词缀大全**：71 条词缀表（类型 / 词缀 / 含义 / 例词 / 学段），例词逐个可点词条页。
- **词条页**：任意词族单词（如 visible）新增「词根词族 · vis / vid」区块：整棵词族树 + 当前词高亮 + 「在词根词族里看 →」按钮；非词族单词不出现该区块。
- **顶部搜索**：搜 `port` / `active` 出「词根词族：port（搬运；港口）词族 9 词…」，点击直达并定位词族。
- **OE**：新增 `roots()` / `root(k)` / `family(q)` / `wordFamily(w)` / `affixes(kind)`；`stats()` 加 roots / affixes / families / family_nodes。

**验证**
- `检查.py` **336 项全过**（新增 4s 组 23 项：43 词根 × 5 列与唯一、与词族同序、71 词缀 32+39、43 词族 × 5 列、节点 5 列递归合法、420 节点唯一且全在分级词库、层级 216/186/18、每组 ≥3 词、act/port/ceive/vis/fac/sens/spect 重点词族内容、模板视图 / 词条页 / 搜索 / OE 接口存在；词库 meta.ver=v1.4）。
- 无头 Chrome 冒烟 **52 项全过**：16 视图；词根词族默认 act（14 词树、43 chips、词缀/词根计数）、点 port 切族、输入 active 定位并高亮、输入「做」命中、输入 trans 多匹配、无结果提示、清空回显；词缀大全 71 行示例可点；词条页 visible 词族区块 + 高亮 + 跳转；搜索 port / active 直达；`OE.roots()=43`、`root('act').family.words=14`、`family('active').root='act'`、`wordFamily('visible').root='vis / vid'`、`affixes()=71/32/39`、`stats()`；连接词 / 介词反查 / 组卷 / 自测不回归。
- 截图核对词根词族视图：词根卡、树形层级、学段徽章、用法提示正常。

## v1.3 · 2026-12-25 · 模块⑤ 从句连接结构全集：191 条用法 / 84 个连接词 × 25 类语法功能 · 按连接词反查 · 14 组易混对比

**用户要求**：「十大模块一个个做吧」→ 模块⑤ 从句连接结构全集：按连接词反查所有语法功能（that / what / which / as / if / whether / when / while…）。

**数据（新 `数据源/连接词.py`）**
- `FUNCS`：**25 类语法功能** + 一句话说明 —— 宾语 / 主语 / 表语 / 同位语从句 · 定语从句（关系代词 / 关系副词 / 介词+关系词）· 9 类状语从句（时间 / 条件 / 原因 / 让步 / 目的 / 结果 / 地点 / 方式 / 比较）· 强调句 · 形式主语/宾语 · there be · 并列句 · 疑问词+不定式 · 疑问句/感叹句 · 代词/副词用法 · 介词用法 · 固定句型/其他。
- `LINKS`：**191 条用法 / 84 个连接词**，每条 `[连接词, 词性/类别, 语法功能, 含义/作用, 要点/辨析, 例句, 学段]`（小学 33 / 初中 69 / 高中 81 / 拓展 8）。
  - `that` 9 条（指示代词、宾 / 主 / 表 / 同位语从句、定从关系代词 / 关系副词、so...that、now that / in that 等）；
  - `as` 8 条（时间 / 原因 / 让步倒装 / 方式 / 比较从句、非限制性定从关系代词、介词、as soon as 等固定结构）；
  - `what` 8、`how` 7、`which` 7、`who` 6、`whom` 4、`whose` 3、`when` 6、`where` 6、`why` 4、`if` 5、`whether` 6、`while` 3、`since` 4、`until` 4、`before` 2、`after` 3、`it` 5、`there` 2…
  - 多词连词 / 固定结构 38 个：so that（目的 / 结果）、so...that、such...that、too...to、as...as、the more...the more、no matter + 疑问词、as soon as、as long as、as if、even if/even though、only if、if only、what if、in case、now that、by the time、hardly...when、no sooner...than、not until、it is...that、not only...but also、either...or、both...and、rather than、provided that、in that、except that 等。
- `LINK_DIFF`：**14 组易混对比**（that/what/which、if/whether、when/while/as、because/since/as/for、although/though/as/while、so...that/such...that/so that、whatever/no matter what、because/because of、not...until 倒装、as 的多重身份、it 形式主语与强调句、that 名从与定从、主谓一致就近原则、even if/even though）。

**页面（新标签「连接词」，data-v="link"）**
- **按连接词查**：输入或点选词条 → 该词全部用法按语法功能分组（功能名 + 说明 + 条数），再列出「含该词的固定结构 / 多词连词」（token 倒排：查 `that` 带出 so...that / such...that / now that / in that / except that / given that / it is...that…；查 `if` 带出 as if / only if / if only / even if / what if）。
- **按语法功能看**：25 个功能 chip（带条数）分组列出全部连接词，可按功能筛选（如 宾语从句 15 条、状语从句·时间 16 条、强调句 3 条）。
- **易混对比**：14 张卡片（组名 + 涉及词 + 核心区别 + 例句 + 学段）。
- **词条页**：`that / as / if / when / whether / it / there…` 等词新增「作为连接词 / 语法结构词」分组表 + 「在连接词反查里看 →」按钮。
- **顶部搜索**：搜 `whether / that / as` 出「连接词：whether 跨 6 种语法功能…」直达；`OE` 新增 `link()` / `linkWords()` / `linkByFunc()` / `linkDiff()`，`stats()` 加 link_words / links / link_funcs / link_diff。

**验证**
- `检查.py` **308 项全过**（新增 4r 组 19 项：25 类功能、191 条 × 7 列、学段与功能合法、84 个连接词全部在分级词库、that/as/what/if/whether/when/how 条数与 that/as 跨功能、重点用法、14 组对比、视图 / 词条页 / 搜索 / OE 接口存在；更新 1 视图表加 link、词库 meta.ver=v1.3）。
- 无头 Chrome 冒烟 **50 项全过**：16 视图；连接词默认 that（9 + 12 条固定结构）、点 as（8 + 6）、输入 whether（6）、输入 it 聚合；按功能看 25 组 191 条、筛宾语从句 15 / 强调句 3、表内点 who 转按词查；易混 14 卡；词条页 that 聚合 9 条 → 按钮跳转；搜索 whether 直达；`OE.link('that')=21`、`OE.link('if')=10`、`OE.linkWords()=84`、`OE.linkByFunc('宾语从句')=15`、`OE.linkDiff()=14`、`OE.stats()`；组卷 / 自测 / 词条页 take / 介词反查 135 条不回归。
- 截图核对连接词视图：词条 chip 栏（84 词可滚动）、功能分组标题与说明、6 列表格、学段徽章正常。

## v1.2 · 2026-12-24 · 模块③ 介词核心语义体系：135 条义项 8 类语义标签 · 「按语义看」跨介词归类 · 义项语义筛选

**用户要求**：「十大模块一个个做吧」→ 模块③ 介词核心语义体系。

**数据（新 `数据源/介词语义.py`，构建时由 `构建.py` 调用 `apply(payload)`）**
- `TAGS`：8 类语义标签 + 一句话解释 —— 空间 / 时间 / 方式·工具 / 原因·目的 / 对象·关系 / 状态·结果 / 数量·程度 / 连接·句式。
- `SENSE_TAGS`：24 个介词 × 逐条义项标签，与 `小品词.PARTICLE_SENSES` 顺序一一对应（`apply` 会校验数量，缺一条即报错）。
- 在 `级别.apply` 之后把标签追加为义项第 6 列：`[小品词, 义项, 说明, 例词, 学段, 语义标签]`；`meta.sense_tag_dist` 记录分布。
- 分布：空间 35 / 状态·结果 36 / 对象·关系 26 / 数量·程度 13 / 时间 10 / 连接·句式 6 / 原因·目的 5 / 方式·工具 4（合计 135）。

**页面（介词反查视图 pidx）**
- 子标签新增 **「按语义看」**：跨 24 个介词按语义分组列出全部义项；顶部 8 个语义 chip 带命中数（全部 135 / 空间 35 / …），点标签筛选，标题下显示该语义的一句话解释。
- 「该词的义项」：表格新增「**语义**」列（`.sem-tag` 徽章）；顶部按语义筛选条（只列该词出现的标签，带条数；如 in：全部 9 / 空间 2 / 时间 1 / 方式·工具 1 / 状态·结果 2 / 对象·关系 2 / 数量·程度 1）。
- 状态 `PI_TAG`：切换子标签、切换介词、改输入时自动重置；`data-pitag` 用全局事件委托绑定。
- `OE` 接口新增 `particleSenses(word)`（带 level + tag）与 `semantic(tag)`。

**验证**
- `检查.py` **283 项全过**（新增 4q 10 项：8 类标签与顺序、135 条全部合法、语义分布、24 词均有标签、模板与接口存在；更新 4e 义项 5 列 → 6 列、4h 学段取第 5 列）。
- 无头 Chrome 冒烟 **36 项全过**：15 视图；「该词的义项」in 9 条 → 筛空间 2 条 → 复位 9 条；「按语义看」8 组 / 135 条 / 筛选方式·工具 4 条（含 with、by）/ 切模式与改输入重置；OE.particleSenses('in')=9、OE.semantic()=135、空间=35、连接·句式=6；词条页 in、组卷 10 题、自测 10 题正常。
- 截图核对「按语义看」：8 个语义分组标题 + 解释 + 条数、表格 5 列（介词/义项/说明/例词/学段）显示正常。

## v1.1 · 2026-12-24 · 模块② 搭配词典大规模扩充：动词 128 组 / 765 条 · 名词 + 介词 24 条 · adv. + adj.

**用户要求**：「十大模块一个个做吧」→ 模块② 搭配词典大规模扩充。

**数据（新 `数据源/搭配扩展二.py`，由 `搭配.py` 末尾并入）**
- **动词 +47 组 / +175 条**（38 → 128 组，590 → 765 条）：ask / beat / begin / believe / blow / build / burn / buy / catch / deal / depend / dream / explain / face / feel / find / follow / help / hit / hurt / know / learn / lose / meet / mind / notice / open / plan / prepare / protect / provide / raise / reach / rise / save / search / show / spend / stop / succeed / tell / treat / trust / use / warn / wonder / worry。
- **形容词 +1 组 / +18 条**（17 → 18 组，197 → 215 条）：`adv. + adj.`（deeply moved / highly likely / strongly opposed / fast asleep / widely used / closely related…）。
- **名词 +6 组 / +45 条**（14 → 20 组，148 → 193 条）：`名词 + 介词` 24 条（access to / key to / solution to / reason for / cause of / effect on / influence on / attitude to / approach to / response to / contribution to / contact with…），`meet / raise / show / reach / face + 名词` 各 4–5 条。
- 清掉 18 条与新组重复的旧写法（catch up with、be known for、keep in mind、be open to、be prepared for、be worried about 等已存在于既有组/形容词表），避免同一搭配两处出现。
- 可反查去重条目 1,232 → **1,460**；in 132 → **141**、out 61 → **76**、to **192**、up **87**。

**出题（模板 `buildPaper`）**
- 搭配「选义 / 补全」题池从「动词 + 形容词」扩为「动词 + 形容词 + 名词」，并按搭配 key 去重（`clSeen`），避免同形重复导致多解。

**验证**
- `检查.py` **273 项全过**（新增 4p 8 项：组数 / 条数 / 47 个新动词组 / adv.+adj. / 名词+介词 / 例句与学段齐全 / 组名全局不重复 / 题池含名词搭配并去重）。
- 无头 Chrome 冒烟 **29 项全过**：15 视图；搭配字典 128 组 765 条、18 组 215 条、20 组 193 条；名词 + 介词按介词 to 筛出 17 条；词条页 catch / access；30 份搭配卷 360 题选项唯一、答案在选项内；反查 to 共 192 条、只看名词 17 条；组卷 10 题、自测 10 题。

## v1.0 · 2026-12-24 · 模块① 一词多义与义项分级：519 词 / 1,784 义项 · 新增题型「一词多义辨析」· 词条页「用这个词出小卷」

**用户要求**：「十大模块一个个做吧」→ 先做 ① 一词多义与义项分级。

**数据（新 `数据源/词义扩展二.py`，由 `词义.py` 末尾并入）**
- 第二批 **+92 词 / 290 义项**（动词 62 + 名词 30）：accept / achieve / advise / affect / aim / announce / apologize / apply / argue / arrange / attempt / attend / attract / avoid / base / blame / borrow / celebrate / challenge / claim / combine / complain / concentrate / conclude / confuse / connect / consider / contain / continue / contribute / correct / create / decide / delay / deliver / demand / deny / describe / deserve / design / destroy / determine / direct / disagree / disappear / disappoint / dislike / display / divide / doubt / earn / encourage / enjoy / ensure / establish / estimate / examine / exchange / exist / expand / experience / explore；area / case / chance / company / course / degree / duty / example / heart / job / lesson / line / means / minute / power / reason / rule / shape / sight / space / speed / stage / story / term / thought / trouble / value / voice / weight / world。
- 合计 **519 词 / 1,784 义项**（小学 375 / 初中 909 / 高中 472 / 拓展 28）。
- 修 `sight` 一例句翻译笔误（「日落……日出…」→「日出是美丽的景象。」）。

**出题（模板 `buildPaper`）**
- 新题型 **`sensemean` 一词多义辨析**（权重 3，归「词汇」组，组卷台自动出现、自测池加入）：题干「“<例句>” 句中 <词> 的意思是？」→ 选该义项；**干扰项优先取同词其他义项**，不足时补以其他词义项；只取例句中含目标词、且有义项与例句的条目；按学段过滤（小学 / 初中 / 高中）。
- 支持 `cfg.word`：只考指定词的义项（供词条页按钮使用）；组卷台手动重新生成时会清除 `word` 限定。

**词条页**
- 头部新增「**用这个词出小卷（N 题 · 一词多义辨析）**」按钮（N = min(6, 义项数)）：点击即写入 `PAPER_CFG` 并跳到组卷台，直接展示该词专项卷（完成上上轮列出的第 ④ 项）。
- 按钮旁显示「义项学段：小学 2 / 初中 3 / 高中 1」分布。

**验证**
- `检查.py` **265 项全过**（新增 4o 8 项与「Don not」笔误检查 1 项；更新 4k 计数 519 / 1,784、题型表加 `sensemean`）。
- 无头 Chrome 冒烟 **32 项全过**：15 视图；词条页 take / accept / company 按钮与学段统计；点按钮 → 组卷台 6 题全为 take；40 份「一词多义辨析」400 题选项唯一、答案在选项内、题量 10；小学 / 高中筛选生效；混合卷 20 题；组卷台重新生成清除 word 限定；自测 10 题。

## v0.9 · 2026-12-24 · 一词多义扩到 427 词 / 1,494 义项 · 缺音标 620→3 · 介词反查按来源筛选

**用户要求**：「123 都做」——上一轮列出的 ① 一词多义扩到 400+ ② 补齐缺音标 ③ 形容词/名词搭配的介词反查。

**① 一词多义扩量（新 `数据源/词义扩展.py`，由 `词义.py` 末尾并入）**
- 152 → **427 词**，576 → **1,494 义项**（新增 275 词 / 918 义项，平均 3.3 义项）；学段分布：小学 353 / 初中 751 / 高中 370 / 拓展 20。
- 新增覆盖：able / absent / act / add / afraid / agree / allow / alone / angry / answer / appear / arrive / ask / asleep / available / awake / aware / bad / beat / become / begin / believe / belong / bend / blow / bright / bring / build / burn / busy / buy / calm / careful / carry / catch / certain / cheap / choose / clever / climb / collect / come / common / compare / complete / control / cost / cry / cut / dance / deal / dear / deep / depend / develop / die / different / difficult / discover / discuss / draw / dream / dress / drink / early / easy / end / enough / enter / expect / explain / express / fail / fast / feel / fill / find / finish / fix / follow / forget / form / fresh / friendly / full / gather / go / good / guess / happen / hate / have / hear / heat / help / hide / hit / hope / hurt / ill / important / improve / include / increase / introduce / invite / join / jump / keep / kick / kill / knock / know / land / large / last / late / laugh / lay / lend / let / listen / little / long / lose / loud / low / lucky / major / manage / mark / marry / measure / meet / modern / narrow / national / natural / near / necessary / need / nervous / new / nice / notice / offer / old / ordinary / pack / paint / pay / perform / pick / plan / please / poor / popular / pour / prefer / prepare / press / produce / promise / protect / prove / provide / pull / push / quiet / quick / realize / receive / record / refuse / remain / remember / repeat / reply / report / require / return / rich / ride / rise / roll / rush / safe / search / seem / sell / send / separate / serve / share / shoot / shop / short / shout / show / shut / sick / silent / simple / sing / sink / sleep / slow / smell / smile / solid / sorry / speak / spend / spread / start / stay / steal / strange / strict / strong / study / succeed / sudden / suggest / supply / sure / surprise / swim / talk / taste / teach / tear / tell / terrible / thick / thin / think / throw / tidy / tie / tight / tiny / tired / tough / travel / true / try / type / understand / unhappy / upset / use / useful / usual / valuable / visit / wait / walk / want / warm / warn / wash / weak / wear / weigh / wet / whole / wide / wild / win / wish / worry / write / wrong / young。

**② 音标补齐（新 `数据源/fix_ipa_rules.py`）**
- 纯字母词缺音标 620 → **3**（`rdf` / `sy` / `pla` 三个无法可靠推导的缩写）：人工核对 162 条（缩写、人名、地名、合成词、外来词）+ 屈折规则 300 条（复数 / 三单 / 过去式 / -ing，如 books / hands / studies / specialized）+ 合成词 79 条（website / laptop / sunglasses / headphones…）+ 派生规则 76 条（-ly / -ness / -ment / -able / -ful / -less / -iness / -ably / 比较级 -er）。
- 修 `-ably` 尾音重复（unquestionably 曾拼出 `…blbli`）；`meta.ipa_filled` 记录人工 / 屈折 / 合成 / 派生 / 剩余 数量。
- 说明：屈折、合成、派生为**规则推导**（拼读音变规则明确，个别词重音或弱读可能与词典略有差异），已在 README / SOURCES 注明。

**③ 介词反查来源筛选（模板 `pidx` 视图）**
- 新增「只看来源」筛选条：全部 / 动词搭配 / 形容词搭配 / 名词搭配 / 短语表 / 从句介词，各带命中数（in：132 / 45 / 23 / 6 / 76 / 7）；合并条目按其 `srcs` 全部来源归属；切换介词或输入时自动重置。
- 修：同形合并时义项简单拼接导致「从事于；忙于；忙于；从事于」重复 → 改为按「；」切分去重取并集；筛选后某一组为空时不再渲染空的「1 介词短语型」标题。

**验证**
- `检查.py` **253 项全过**（新增 4n 音标补齐与反查来源筛选 8 项；更新 4j / 4k 计数）。
- 无头 Chrome 冒烟 **31 项全过**：15 视图；词条页 keep（5 义项）/ hands（hændz）/ specialized / take（7 义项）/ grow；反查 in 全部 132 → 形容词 23 → 名词 6 → 短语 76 → 全部 132；输入 out 重置并得 61 条；OE.senses 427；组卷 12 题。

## v0.8 · 2026-12-24 · 词条页 · 一词多义 152 词 · 动词支配结构 228 条 · 搭配扩量 · 反查合并去重 · 数据治理

**用户要求**：按上一轮检查结论「照做」——修数据、补关联、扩搭配。

**数据治理（`数据源/fix_stage_words.py`）**
- 清理 3 个错形（`oclock` / `tabletennis` / `imited`，正确形 `o'clock` / `table tennis` / `limited` 库中已有）+ 改正 1 个错形（`granddaughger` → `granddaughter`），全库 19,546 → **19,543 词**；教材单元里 `imited` 同步改为 `limited`，删除源页残缺专名 `saint basil's cathedral` —— 教材 40 册 **10,339 词条 100% 可在词库查到**（此前 1 条未收录）。
- 用 ECDICT 为 **117 条**纯字母词补上词性（缺词性 264 → 147）；纯字母缺音标仍 620 条（ECDICT 亦无）。
- 修正 `on what` 的错误例句（原文「Have you read about on what she said?」）。
- `分级词库紧凑.json` meta.ver → v0.8。

**一词多义（`数据源/词义.py`）**
- **152 个高频多义词 / 576 条义项**：每条 `[词性, 义项, 英文例句, 中文翻译, 学段]`，义项按学段排列；小学 135 / 初中 278 / 高中 158 / 拓展 5。
- 典型：take 7 义（拿→乘坐→花费→服用→参加→拍摄→看待）、look 5、right 6、run 6、fine 5、book 3、bear 5、subject 5、present 5、order 5、mind 4、mean 4、matter 4…

**动词支配结构（`数据源/动词结构.py`）**
- **228 条 / 10 类**：V+to do 34 · V+doing 35 · V+介词+doing 29 · V+sb+to do 25 · V+that 从句 24 · to do/doing 意义不同 21 · V+疑问词+to do 16 · V+sb+adj./n. 16 · V+sb+do 14 · 不定式 to 的省略与还原 14。
- 含 remember / forget / regret / try / stop / go on / mean / need / be used to 等 21 组对比，以及 `be made to do` 等 14 条 to 的省略与还原。

**搭配扩量（`数据源/搭配扩展.py`，由 搭配.py 末尾并入）**
- 动词 38 → **81 组** / 383 → **590 条**（新增 talk / speak / pull / push / knock / die / leave / live / move / sit / step / wait / walk / write / wear / wash / hang / hurry / join / laugh / lead / listen / point / result / sell / serve / settle / shut / sleep / stay / stick / tear / touch / wake / cheer / clean / clear / close / drive / eat / end / fight / grow 等 43 组）。
- 形容词 9 → **17 组** / 124 → **197 条**（be + adj. + to do、too…to、adj.+enough、heavy / strong / deep / high / great + 名词）。
- 名词 6 → **14 组** / 91 → **148 条**（pay / keep / catch / draw / set / break / lose / hold + 名词）。
- 从句介词 25 → **43 条**（in which / on which / with which / for which / during which / the reason why / no matter how / whatever / even if / only if / what if / hardly…when… / whether…or not 等 18 条）。
- 搭配辨析 14 → **24 组**（listen to/hear、look at/see/watch、say/tell/speak/talk、rise/raise、lie/lay、sit/seat、arrive/get/reach、happen/take place/occur、put on/wear/dress、spend/take/cost/pay）。

**页面**
- **新标签「词条」**：输入或点任意单词 → 词库信息（音标 / 词性 / 释义 / 阶段 / 10 类考试级别 / 词频）+ 一词多义表 + 含该词的搭配与短语（按来源分组）+ 动词支配结构 + 小品词义项 + 不规则动词变化 + 相关易混辨析；词汇表 / 教材单元 / 顶部搜索的单词均可点击跳转（`wlink` / `data-wd`）。
- **语法体系新增子表「动词支配结构 228」**（带筛选框，可按 decide / doing / 意义不同 筛）。
- **反查合并**：`collocIndex()` 对同形搭配合并——保留带例句者、义项取并集、学段取更具体者、记录来源；可反查去重条目 907 → **1,232**；`in` 114 → 132、`out` 42 → 61；反查表标注「（合并：短语 + 动词搭配）」。
- OE 接口：`word(w)` / `senses(w)` / `patterns(type)`；`stats()` 加 sense_words / senses / verb_patterns。

**验证**
- `检查.py` **243 项全过**（新增 4j 数据治理 7 项、4k 一词多义与词条页 10 项、4l 动词支配结构 8 项、4m 搭配扩充与反查合并 9 项）。
- 无头 Chrome 冒烟 47 项全过（15 视图、词条页 look / in / take / book / 未收录词、合并、动词结构筛选、搜索跳转、OE 接口、组卷 18 题）。
- 截图核对词条页 take：7 义项 + 30 条搭配（动词 16 / 名词 14）+ 学段徽章正常。

## v0.7 · 2026-12-24 · 并入人教新起点（小一 50 / 小二 67）· 每词标考试级别 · 教材单元浏览 · 搭配按介词看 · 知识点标学段 · 竞赛考级 33 项

**用户要求**：① 按人教版教材；② 国内外英语竞赛/考级；③ 所有知识点标注属于什么级别（词汇/学段）；④ 形容词搭配与介词仍不能「选 at/in/out…」作为一级标题看全部组合；⑤ 继续上一轮建议（教材单元浏览）。

**数据层**
- **人教新起点（2012 版，一年级起点）12 册并入 p1..p6**：新增 `数据源/教材词表/小学_新起点.json`（51jiaoxi 解析）+ `小学_新起点_分年级.csv`（834 行，单元+音标+中文，来自 billyjr PEP 分年级表——经核对其实是**新起点**分年级词表：Unit1 School = book/ruler/pencil/schoolbag/teacher，与 51jiaoxi 新起点一上一致 779/796 词），`小学_pep_补充.csv` 重命名。小一 49→50、小二 52→67、小高段也有增加；全库 **19,541 → 19,546 词**。
- **每词考试级别（`分级词库紧凑.json` 第 7 列 examMask，10 位）**：zk 中考 / gk 高考 / cet4 / cet6 / ky 考研 / toefl / ielts / gre / tem4 专四 / tem8 专八。来源：ECDICT tag（8 类）+ `数据源/外部词表/kylebing_sets.json`（KyleBing 词表，补专四专八）。覆盖：中考 1,962 / 高考 3,737 / 四级 4,954 / 六级 5,369 / 考研 5,324 / 托福 6,944 / 雅思 5,015 / GRE 7,492 / 专四 4,309 / 专八 12,356；无任何标签 1,818（教材低年级词、短语）。
- **教材单元.json（40 册 → 单元 → 词）**：PEP 12 + 新起点 12 + 新目标 6 + 人教 2019 高中 7 + 新概念 1/2/3（按 10 课一组为单元）。`build_stage_words_v3.py` 生成。
- `竞赛考级.py`：**竞赛/考级 33 项 + 学段对照阶梯 8 行**（剑桥 YLE/KET/PET/FCE/CAE-CPE、BEC、雅思、托福、小托福、朗思、多邻国、PTE、普思、IGCSE；PETS、CET-4/6、考研英语、TEM-4/8、CATTI、中英翻译等级、上海口译；NEPTS、外研社杯、21 世纪杯、希望之星、NECCS、国才杯、外教社杯教学赛、CCTV 希望英语等）。信息均来自主办方 2026 年公开公告/检索。
- `级别.py`：30 张表 381 行逐行标学段（小学/初中/高中），含嵌套搭配条目（按组继承 + 34 条覆盖）与 135 条小品词义项、95 个不规则动词（50 基本动词标小学）、99 道句型转换。

**页面**
- **词汇视图改为 4 个标签**：`分级词库 / 教材单元 / 按考试级别 / 精选 343 词`。
  - 表头加「**考试级别**」徽章列（10 色）；搜索、词性、阶段筛选保留。
  - **教材单元**：按阶段列册次按钮（PEP / 新起点 / 新目标 / 高中 / 新概念）→ 选册 → 单元 chip → 单词表（音标/词性/释义/考试级别/词频）。
  - **按考试级别**：下拉 10 级筛选，按「首现级别」分组显示。
- **搭配字典**：「动词 / 形容词 / 名词」子页顶部加**介词选择条**（全部 + 按命中数排序的 at/in/on/out/up/to/for/with/of/from/by/about/into/through/after/down/off/over/back/away…），点一个介词即**横跨全部中心词**列出该介词的组合（如 in → 27 条：come in/take in/give in/be interested in/look in…）；每条搭配后加学段徽章。
- **介词反查**：一级标题改为**介词**——顶部下拉/输入；结果分「1 介词短语型（以 in 开头）」「2 动词/形容词/名词 + in」两组；输入实词（take/look）仍走单词查询。
- **全部知识点标学段**：语法 15 张子表 + 词类 6 张 + 词法 5 张 + 易混词 + 短语易混 38 组 + 从句介词 25 + 搭配辨析 14 + 小品词义项/要点 + 句型转换 + 被动/非谓语/情态/介词/连词/一致 等全部行末加「学段」列（lvTag 徽章）。
- **课标视图**新子标签「**竞赛 · 考级**」：学段阶梯表（学前→研究生→职场）+ 33 项按类别分组（国际少儿测评/国际通用证书/商务英语/留学·移民/在线测评/社会证书/全国统考/研究生入学/专业统考/职业资格/地方证书/学科竞赛/演讲竞赛/口语风采/媒体赛事…），含面向、水平/CEFR、用途、2026 状态。
- `OE` 接口新增 `textbook()` / `exams()` / `stageWords(key)` / `levels(table)`；`stats()` 加 stage_words / textbook_books / exams。

**验证**
- `检查.py` **208 项全过**（修正 18 项列数断言；新增 4g 考试级别 12 项 + 4h 学段 8 项 + 4i 竞赛考级 5 项）。
- Node 压测：18 题型 × 4 学段 × 30 份 + 21 阶段 × 3 词汇题型 × 4 份 = **28,944 题 0 错**。
- 无头 Chrome：14 视图 0 错；4 个词表标签正常（分级 304 行/单元/按考试级别 308 行/精选 346 行）；教材单元选「新起点·一年级上 Unit1」出 book/ruler/pencil…；按考试级别选「专八」12,356 词；介词反查选 out 出 42 条（4+38 两组）；搭配「形容词·in」23 条（be interested in…）；语法从句表带「初中/高中」；竞赛考级 65 行；0 undefined/NaN。
- 修：`coIndex().find(x => x[0] === w)` 误把字符串当谓词（改成 `find(w)`）；反查输入实词时一级标题逻辑（isParticle 分支）；被动语态表误加空单元格。

## v0.6 · 2026-12-24 · 阶段改按人教版教材划分 · 前段补到 7,208 条（6,039 单词）

**用户要求**：单词阶段划分按人教版教材；学前和两个衔接阶段参考机构教辅/讲义；前面单词补到 6000 多。

**新数据源（`数据源/教材词表/`，均为公开可查的教材词汇整理，学习参考范围）**
- `小学_pep.json`（51jiaoxi 人教 PEP 1–6 年级 12 册核心词，含音标/单元）+ `小学_pep_补充.csv`（billyjr PEP 分年级册次全表，补一、二年级）
- `初中_新目标.json`（人教新目标 7 上–9 下 6 册，含 Starter 单元与 Primary 拓展块）
- `高中_2019.json`（人教 2019 必修一二三 + 选必一二三四 7 册，含 Welcome 单元）
- `学前_剑桥预备.json`（剑桥少儿英语预备级词表 134 词）
- `小升初_必记.json`（人教版小升初英语必记词汇 727 项）
- `新概念.json`（新概念英语 1–4 册 3,608 行，NCE1/2 作初高衔接，NCE3 补高三）

**阶段重排（21 个 key 不变）**：学前 134（剑桥预备）→ 小一 49 / 小二 67 / 小三 184 / 小四 285 / 小五 345 / 小六 298（PEP 册次）→ 小升初预备 321（小升初必记）→ 初一 483 / 初二 874 / 初三 591（新目标）→ 初高衔接 577（新概念 1+2）→ 高一 352 / 高二 541 / 高三 2,107（人教高中 + 新概念 3）→ 四级 1,217 / 六级 1,307 / 考研 297 / 专四 1,238 / 专八 4,059 / 拓展 4,215。**前段 0–14 = 7,208 条（6,039 个单词 + 1,169 个短语）**；全库 19,541 条。
- 去重：按阶段顺序，词第一次出现即归该阶段（更早优先）。
- 课标补漏：ECDICT zk/gk 未在教材的分别补到初三/高三（zk 24，gk 602 中过滤残词后净增）。
- 音标/词性/释义/词频：教材自带优先，缺的用 ECDICT 兜底（清洗 `[计]` 等标签、剥离释义里的词性前缀、`-ing/-ed` 词形还原兜底）；无释义词 0 条。

**工程**
- 新增 `数据源/build_stage_words_v2.py`（读教材词表 + ECDICT，生成 `分级词库紧凑.json`）与 `数据源/教材词表/`；v0.5 的 `build_stage_words.py` 保留（旧词频规则版）。
- 模板无需改（阶段由 `DATA.stage_meta` 驱动）；`构建.py` 升 v0.6。
- `检查.py` 178 项全过（更新 4f 计数：19,541 / 学前 134 / 四级 1,217 / 专八 4,059；新增前段 ≥6000 单词断言 ×2、初一 483、衔接 577、高三 2,107、教材词表文件存在）。
- 无头 Chrome：21 chip（学前 134 词…小二 67…）；点「初一」483 词（be/of/not/would/will 按词频）；组卷阶段=高二抽到 bless / to be honest / 蒿（洋艾）/ bacterium；学前 134 词；0 错。
- 修：高中词表解析短语行少一列（addicted to / clean up 释义落到音标列）→ 按列数判断并拆 `/.../ n.释义`；Saint Basil's Cathedral 源页本身残缺 → 过滤；课标补漏残词（cance/f/founding）→ 无释义即丢弃。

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
