# -*- coding: utf-8 -*-
"""写作进阶（v1.16）：段落组织 / 写作题型 / 论证衔接三大块

灵感与分类借自 openyuwen（开放语文知识库）的「过渡语（语篇衔接词）」按篇章功能分组
（起 / 承 / 转 / 合 / 层进 / 例证 / 因果 / 对比 / 让步 / 排序 / 总结）与「论证方法」体系，
移植到英语写作教学场景。

四张表：
  PARA_FUNCS  段落功能 × 过渡语：[功能, 英文表达, 中文, 语法类型, 后接结构, 例句, 学段]
  WRITE_TASKS 中高考四六级考研常见写作题型：[代号, 题型, 适用考试, 要求, 格式, 范式, 常用开头, 常用结尾]
  ARG_FUNCS   论证方式与衔接句式：[论证方式, 中文说明, 英文衔接, 论证模板, 例句, 学段]
  ESSAY_PAT   段落骨架模板：[文体, 段位, 句式骨架, 说明]
"""

# ---------------------------------------------------------------- 一、段落组织：承上启下的语篇功能
# 功能取值：起(开篇) / 承(承接) / 转(转折) / 合(收束) / 层进 / 例证 / 因果 / 对比 / 让步 / 排序 / 总结
# 每行：[功能, 英文表达, 中文, 语法类型, 后接结构, 例句, 学段]
PARA_FUNCS = [
    # ---- 起：开篇引出话题 ----
    ["起", "Recently, … has become a hot topic.", "近来……成了热门话题", "句型", "后接从句 / 名词短语", "Recently, online learning has become a hot topic.", "初中"],
    ["起", "Nowadays, more and more people…", "如今越来越多的人……", "句型", "后接动词原形", "Nowadays, more and more people shop online.", "小学"],
    ["起", "It is well known that…", "众所周知……", "句型", "后接句子", "It is well known that health is important.", "初中"],
    ["起", "There is no doubt that…", "毫无疑问……", "句型", "后接句子", "There is no doubt that reading is helpful.", "高中"],
    ["起", "When it comes to…", "说到……", "固定表达", "后接名词 / 动名词", "When it comes to sports, I love swimming.", "初中"],
    ["起", "With the development of…", "随着……的发展", "介词短语", "后接名词", "With the development of technology, life is easier.", "初中"],
    ["起", "As is known to all, …", "众所周知……", "句型", "后接句子", "As is known to all, practice makes perfect.", "高中"],
    ["起", "It is said that…", "据说……", "句型", "后接句子", "It is said that he is a good teacher.", "初中"],
    ["起", "In recent years, …", "近年来……", "介词短语", "后接句子", "In recent years, cities have changed a lot.", "初中"],
    ["起", "As far as I am concerned, …", "就我而言……", "固定表达", "后接句子", "As far as I am concerned, we should try our best.", "高中"],
    ["起", "Everyone has his own opinion on…", "对……每个人都有自己的看法", "句型", "后接名词", "Everyone has his own opinion on this question.", "初中"],
    ["起", "It is common to see that…", "常能看到……", "句型", "后接句子", "It is common to see that students use phones.", "初中"],
    # ---- 承：承接展开 ----
    ["承", "For one thing, … For another, …", "一方面……另一方面……", "句型", "后接句子", "For one thing, it is cheap; for another, it is useful.", "高中"],
    ["承", "To begin with, …", "首先……", "固定表达", "后接句子", "To begin with, we should save water.", "初中"],
    ["承", "First of all, …", "首先", "固定表达", "后接句子", "First of all, let me thank you all.", "小学"],
    ["承", "What is more, …", "而且……", "固定表达", "后接句子", "What is more, it can save time.", "初中"],
    ["承", "In other words, …", "换句话说……", "固定表达", "后接句子", "In other words, he did not agree.", "高中"],
    ["承", "That is to say, …", "也就是说……", "固定表达", "后接句子", "That is to say, the plan is wrong.", "初中"],
    ["承", "Specifically, …", "具体来说……", "连接副词", "独立使用", "Specifically, we need three things.", "高中"],
    ["承", "Take… as an example.", "以……为例", "句型", "后接名词", "Take my friend Li Ming as an example.", "初中"],
    ["承", "Here is a case in point.", "这里就有一个例子", "固定表达", "独立使用", "Here is a case in point: my brother.", "高中"],
    # ---- 转：转折 ----
    ["转", "However, …", "然而……", "连接副词", "独立使用", "However, the result was disappointing.", "初中"],
    ["转", "On the other hand, …", "另一方面……", "介词短语", "独立使用", "On the other hand, the cost is high.", "初中"],
    ["转", "Nevertheless, …", "尽管如此……", "连接副词", "独立使用", "Nevertheless, we decided to go on.", "高中"],
    ["转", "In contrast, …", "相比之下……", "介词短语", "独立使用", "In contrast, the second plan is safer.", "高中"],
    ["转", "On the contrary, …", "恰恰相反……", "介词短语", "独立使用", "On the contrary, it is quite easy.", "高中"],
    ["转", "Still, …", "尽管如此……", "连接副词", "独立使用", "Still, there are problems.", "初中"],
    # ---- 层进 ----
    ["层进", "Moreover, …", "而且、此外……", "连接副词", "独立使用", "Moreover, the method is cheap.", "高中"],
    ["层进", "Furthermore, …", "此外、进而……", "连接副词", "独立使用", "Furthermore, it is easy to learn.", "高中"],
    ["层进", "In addition, …", "另外……", "介词短语", "独立使用", "In addition, we need more time.", "初中"],
    ["层进", "Besides, …", "此外……", "连接副词", "独立使用", "Besides, the weather was fine.", "初中"],
    ["层进", "What is worse, …", "更糟的是……", "固定表达", "后接句子", "What is worse, it began to rain.", "高中"],
    ["层进", "Above all, …", "最重要的是……", "介词短语", "独立使用", "Above all, be honest.", "高中"],
    # ---- 例证 ----
    ["例证", "For example, …", "例如……", "介词短语", "独立使用", "For example, many students read at night.", "小学"],
    ["例证", "For instance, …", "比如……", "介词短语", "独立使用", "For instance, he is a good student.", "初中"],
    ["例证", "such as…", "例如（后接名词）", "连词短语", "后接名词 / 动名词", "Some fruits, such as apples, are sweet.", "初中"],
    ["例证", "A good example is…", "一个好的例子是……", "句型", "后接名词", "A good example is the bicycle.", "初中"],
    ["例证", "As an example, …", "举个例子……", "介词短语", "独立使用", "As an example, he saved a child.", "高中"],
    # ---- 因果 ----
    ["因果", "Therefore, …", "因此……", "连接副词", "独立使用", "Therefore, we should act now.", "初中"],
    ["因果", "As a result, …", "结果……", "介词短语", "独立使用", "As a result, he lost his job.", "初中"],
    ["因果", "Because of this, …", "因为这个……", "介词短语", "独立使用", "Because of this, he was late.", "初中"],
    ["因果", "Thus, …", "因此……", "连接副词", "独立使用", "Thus, the problem was solved.", "高中"],
    ["因果", "Consequently, …", "结果是……", "连接副词", "独立使用", "Consequently, the plan failed.", "高中"],
    ["因果", "That is why…", "这就是为什么……", "句型", "后接句子", "That is why I like reading.", "初中"],
    # ---- 对比 ----
    ["对比", "Compared with…, …", "与……相比", "介词短语", "后接名词", "Compared with last year, sales rose.", "高中"],
    ["对比", "Similarly, …", "同样地……", "连接副词", "独立使用", "Similarly, the second group won.", "高中"],
    ["对比", "Unlike…, …", "与……不同", "介词", "后接名词", "Unlike his brother, he is quiet.", "高中"],
    ["对比", "While…, …", "然而……（表对比）", "连词", "后接句子", "While I agree, I cannot help.", "高中"],
    # ---- 让步 ----
    ["让步", "Although…, …", "虽然……但是……", "连词", "后接句子", "Although he was tired, he kept working.", "初中"],
    ["让步", "Even if…, …", "即使……", "连词短语", "后接句子", "Even if it rains, we will go.", "初中"],
    ["让步", "Despite…, …", "尽管……", "介词", "后接名词 / 动名词", "Despite the rain, they went out.", "高中"],
    ["让步", "In spite of…, …", "尽管……", "介词短语", "后接名词 / 动名词", "In spite of the cost, they bought it.", "高中"],
    ["让步", "No matter what…, …", "无论什么……", "连词短语", "后接从句", "No matter what happens, keep calm.", "高中"],
    # ---- 排序 ----
    ["排序", "First, …", "第一……", "副词", "独立使用", "First, we must listen carefully.", "小学"],
    ["排序", "Secondly, …", "第二……", "副词", "独立使用", "Secondly, we should take notes.", "初中"],
    ["排序", "Thirdly, …", "第三……", "副词", "独立使用", "Thirdly, we need to review.", "初中"],
    ["排序", "Next, …", "接下来……", "副词", "独立使用", "Next, we will discuss the reasons.", "小学"],
    ["排序", "Then, …", "然后……", "副词", "独立使用", "Then, they had lunch.", "小学"],
    ["排序", "Finally, …", "最后……", "副词", "独立使用", "Finally, I want to say thank you.", "小学"],
    ["排序", "Lastly, …", "最后一点……", "副词", "独立使用", "Lastly, remember to bring your book.", "初中"],
    # ---- 总结 ----
    ["总结", "In conclusion, …", "总之……", "介词短语", "独立使用", "In conclusion, we should work together.", "高中"],
    ["总结", "To sum up, …", "总而言之……", "固定表达", "独立使用", "To sum up, there are three reasons.", "高中"],
    ["总结", "In short, …", "简言之……", "介词短语", "独立使用", "In short, it is worth trying.", "初中"],
    ["总结", "All in all, …", "总的来说……", "固定表达", "独立使用", "All in all, it was a good day.", "初中"],
    ["总结", "In a word, …", "一句话……", "介词短语", "独立使用", "In a word, health is wealth.", "高中"],
    ["总结", "Only in this way can we…", "只有这样我们才能……", "句型", "后接动词原形", "Only in this way can we succeed.", "高中"],
    ["总结", "It is high time that we…", "是我们该……的时候了", "句型", "后接过去式 / sb.+should", "It is high time that we took action.", "高中"],
    ["总结", "I hope that…", "我希望……", "句型", "后接句子", "I hope that you will come.", "小学"],
]

# 功能分组说明（供页面按功能筛选用：[功能, 一句话说明]）
PARA_FUNC_NOTE = [
    ["起", "开篇引出话题：交代背景、提出议题或亮明观点"],
    ["承", "承接上文、展开论述：把上一层的意思接着说下去"],
    ["转", "转折对比：话锋一转，引出相反或不同的情况"],
    ["层进", "递进叠加：在前文基础上再加一层，层层推进"],
    ["例证", "举例说明：用具体事例支撑观点"],
    ["因果", "因果推导：由因到果或由果溯因"],
    ["对比", "比较对照：把两个事物摆在一起比高低、比异同"],
    ["让步", "先退一步再说：承认某种情况，再转到主句"],
    ["排序", "排列顺序：first / secondly / thirdly 列出要点"],
    ["总结", "收束全文：概括要点、提出呼吁或展望"],
]

# ---------------------------------------------------------------- 二、中高考四六级考研常见写作题型
# 每行：[代号, 题型, 适用考试, 要求, 格式要点, 写作范式（骨架）, 常用开头, 常用结尾]
WRITE_TASKS = [
    ["letter", "书信 / 电子邮件", "中考 · 高考应用文 · 四六级", "写给某人（朋友 / 老师 / 校方 / 报社）的一封信；注意称呼与落款；正式与否看对象。",
     "称呼 Dear … , / 正文分 2–3 段 / 结束语 Yours sincerely, 或 Best wishes, / 署名 Li Hua",
     "第一段：说明写信目的（I am writing to …）；第二段：展开具体内容（First… Besides…）；第三段：期待回信（I am looking forward to your reply.）",
     "Dear …, I am writing to…", "Yours sincerely, Li Hua / I am looking forward to your reply."],
    ["notice", "通知 / 告示", "中考 · 高考应用文", "以学校或组织名义发布的简短通知：活动、安排、要求。",
     "标题 NOTICE / 正文（时、地、事、要求） / 落款单位 + 日期",
     "NOTICE → There will be a … on … → All students are welcome to… → Please come on time.",
     "NOTICE / Attention, please.", "Students' Union / The School Office"],
    ["email", "电子邮件 / 回信", "四六级 · 考研", "邮件正文简短明了，开头点题，结尾致谢或期待回复。",
     "Subject: … / Dear …, / 正文 2–3 段 / Best regards, 署名",
     "I am glad to receive your email. / I am writing to reply to your question about…",
     "Subject: … / Dear Mr. Wang,", "Best regards, / Thank you for your time."],
    ["picwrite", "看图写话", "中考常见 · 小学常见", "根据图片（单图或多图）描述、说明或议论；抓住时间顺序与关键情节。",
     "先看图（谁 / 什么时候 / 在哪里 / 做什么）→ 按图顺序写 3–5 句（可用 first / then / finally）→ 结尾一句感想",
     "This is a picture of… / In the picture, we can see… / First, … Then, … Finally, … / In a word, …",
     "Look at the picture. / This picture shows…", "From this picture, I learn that…"],
    ["topic", "命题作文 / 话题作文", "中考 · 高考", "给定标题或话题，写一篇短文表达自己的观点或叙述经历。",
     "题目居中 / 三段：开头点题 → 主体展开（理由或经过）→ 结尾总结 / 注意字数（初中 80–100 词，高中 100–120 词）",
     "开头：引出话题 + 亮观点；主体：First… Second… For example…；结尾：In short / I think…",
     "My favorite … / A day to remember", "I will never forget it. / That is why …"],
    ["opinion", "议论文（观点论证）", "中考 · 高考 · 四六级 · 考研", "对一个现象或观点表明立场，用理由与例证支撑。",
     "引出话题 → 亮明观点 → 两三条理由（each 理由 + 例证）→ 反驳对立观点（可选）→ 总结呼吁",
     "Some people think…, while others believe…. As for me, I agree with…. First…, for example…; Second…, moreover…. In conclusion, …",
     "Nowadays, … has become a heated topic.", "In conclusion, we should…. / Only in this way can we…"],
    ["chart", "图表 / 数据说明文", "四六级 · 考研 · 高考", "描述图表数据变化并说明原因或结论。",
     "开头：总体概述（As is shown in the chart…）→ 描述具体数据（rose / fell / remained steady）→ 分析原因 → 结论",
     "As is shown in the chart, … increased from … to …. The main reasons are as follows. First… Second…. In short, …",
     "As is shown in the chart / table…", "In short, … has changed greatly."],
    ["speech", "演讲稿 / 发言稿", "高考 · 四六级 · 考研", "面向听众发言，有称呼、有感谢、有号召。",
     "称呼（Ladies and gentlemen / Good morning, everyone）→ 开场点题 → 主体展开 → 呼吁 / 感谢",
     "Good morning, everyone. It is a great honor to speak here. Today I want to talk about… . In the end, I hope…. Thank you.",
     "Good morning, everyone. / Ladies and gentlemen,", "Thank you for listening. / That's all. Thank you."],
    ["diary", "日记 / 记叙文", "中考 · 小学", "记录一天或一件难忘的事，注意时间顺序与情感。",
     "日期 + 星期 + 天气（May 5th, Monday, Sunny）→ 按时间顺序叙述 → 结尾一句感想",
     "Today is…. In the morning, we…. At noon…. In the afternoon…. Finally…. What a … day!",
     "Today is a sunny day. / It was a day to remember.", "What a happy day! / I had a good time today."],
    ["continuation", "读后续写", "高考（新高考全国卷）", "给一段故事前文，要求接续写两段（约 150 词），注意情节连贯、人物一致、语言丰富。",
     "第一段承接所给首句 → 情节推进（冲突 → 转折）→ 第二段收束（结局 + 感悟）",
     "第一段开头照抄给定句；用 however / then / at that moment 推进；结尾用 That was a … I would never forget.",
     "（照抄试卷所给首句）", "From then on, … / What an unforgettable …"],
    ["abstract", "摘要 / 概要写作", "考研 · 四六级", "用 3–5 句概括文章要点，不加入个人观点。",
     "一句话主题 + 2–3 个要点 + 一句结论；不加引文、不加评价",
     "The passage mainly tells us that…. The author points out that…. In conclusion, ….",
     "The passage mainly talks about…", "In a word, the author suggests that…"],
    ["practical", "应用文（邀请 / 建议 / 求职 / 道歉）", "高考 · 四六级 · 考研", "特定情境下写一封得体的应用文，格式完整、语气得当。",
     "目的句 → 具体信息（时间 / 地点 / 内容 / 理由）→ 期待 / 致谢 → 落款",
     "I am writing to invite you to…. The activity will be held on…. I would be grateful if you could…. I am looking forward to your early reply.",
     "I am writing to invite you to…", "I am looking forward to your early reply."],
]

# ---------------------------------------------------------------- 三、论证方式与衔接句式（移植 openyuwen「论证方法」体系）
# 每行：[论证方式, 中文说明, 英文衔接, 论证模板, 例句, 学段]
ARG_FUNCS = [
    ["举例论证", "举出具体、有代表性的事例来证明观点（事实胜于雄辩）", "for example / for instance / such as / take … as an example",
     "观点句 + For example, + 事例 + 回扣观点", "Reading is important. For example, it helps us learn about the world.", "小学"],
    ["对比论证", "把正反两方面或两个对象摆在一起比较，突出观点", "by contrast / on the contrary / while / whereas / unlike",
     "Some …, while others …. The former …, the latter …. Therefore, ….", "Some students study alone, while others study in groups. The latter often do better.", "初中"],
    ["因果论证", "揭示事物之间的因果关系，由因到果或由果溯因", "because / since / as / therefore / as a result / lead to / result in",
     "原因句 + therefore / as a result + 结果句", "He worked hard every day. As a result, he passed the exam.", "初中"],
    ["让步论证", "先承认对方的合理之处，再转到自己的观点，使论述更严密", "although / though / even though / despite / in spite of",
     "Although it is true that …, we should still …. / Despite X, Y.", "Although it is true that money is useful, health is more important.", "高中"],
    ["引用论证", "引用名言、谚语、数据或权威观点来支撑论点", "as the saying goes / as … said / according to a survey",
     "As the saying goes, \"…\". This shows that ….", "As the saying goes, Practice makes perfect. This shows that repetition matters.", "高中"],
    ["比喻论证", "用通俗形象的比喻说明抽象的道理，使论述生动易懂", "just as … / like … / is to … as … to …",
     "A is like B: … . In the same way, ….", "Knowledge is like a lamp: it lights the way in the dark.", "高中"],
    ["归纳论证", "从多个个别事例归纳出一般结论（由事到理）", "in general / on the whole / all in all / these examples show that",
     "事例 1 + 事例 2 + 事例 3 + Therefore / In short + 结论", "Li Ming helped others, and Wang Fang did the same. In short, young people are kind.", "高中"],
    ["演绎论证", "从一般道理出发，推导出个别结论（由理到事）", "if … then / since … / it follows that",
     "一般原理 + 具体情形 + 结论：Everyone needs …, and X is one of us, so ….", "Everyone needs sleep. As students, we need at least eight hours.", "高中"],
    ["类比论证", "由两个对象在某些属性上相似，推出它们在另一方面也相似", "just as … so … / similarly / in the same way",
     "Just as A …, so B …. / A is similar to B in that ….", "Just as a tree needs water, a child needs love and care.", "高中"],
    ["反面论证（正话反说）", "先假设相反的情况，推出荒谬或不理想的结论，从而证明原观点", "if … not / without / otherwise / if it were not for",
     "If we did not …, we would …. / Without X, … would not ….", "If we did not protect the environment, we would lose our home.", "高中"],
    ["数据论证", "用具体数字、百分比或统计结果增强说服力", "according to a survey / statistics show / … percent of",
     "According to a survey, … percent of … . This suggests that ….", "According to a survey, 70 percent of students use phones before bed.", "高中"],
]

# ---------------------------------------------------------------- 四、段落骨架模板（写作范式）
# 每行：[文体, 段位, 句式骨架, 说明]
ESSAY_PAT = [
    ["议论文", "开头段（引出话题 + 亮观点）", "Nowadays, … has become a heated topic. Some people think …, while others believe …. As for me, I agree with the former / the latter.", "先用一句背景引出话题，再用对比句摆出两种看法，最后一句明确立场"],
    ["议论文", "主体段（理由 + 例证）", "First of all, …. For example, …. What is more, …. In addition, ….", "每个理由后面跟一句具体例子或数据，避免只有观点没有论据"],
    ["议论文", "结尾段（总结 + 呼吁）", "In conclusion, … is very important to us. Therefore, we should …. Only in this way can we ….", "回扣观点，发出呼吁；用 Only in this way can we … 倒装收尾更有力"],
    ["书信", "开头段（写信目的）", "Dear …, I am writing to ….", "开门见山说明目的：邀请 / 建议 / 感谢 / 道歉 / 咨询"],
    ["书信", "主体段（具体内容）", "The activity will be held on … . First, … . Besides, … . I would be grateful if you could ….", "时间地点要具体；用 First / Besides 分层"],
    ["书信", "结尾段（期待回复 + 落款）", "I am looking forward to your early reply. / Yours sincerely, Li Hua", "结束语下一行写上署名"],
    ["看图写话", "开头句（点图）", "This is a picture of … . In the picture, we can see … .", "回答 who / when / where / what 四个要素"],
    ["看图写话", "主体（按图叙述）", "First, … . Then, … . Finally, … .", "用 First / Then / Finally 串起几幅图的顺序"],
    ["看图写话", "结尾（感想）", "From this picture, I learn that … .", "点出图画想表达的道理或启示"],
    ["图表说明文", "开头段（概述图表）", "As is shown in the chart, … increased / decreased from … to … .", "先给整体趋势，再给具体数据"],
    ["图表说明文", "主体段（分析原因）", "The main reasons are as follows. First, … . Second, … .", "用 First / Second 分层说明原因"],
    ["图表说明文", "结尾段（结论）", "In short, … . It suggests that … .", "一句话概括并给出启示"],
]

# 考试写作要求对照（字数 / 体裁 / 评分要点）供页面展示
WRITE_SPECS = [
    ["中考", "80–100 词左右", "应用文（书信 / 通知）、看图写话、话题作文", "内容要点齐全、语法用词基本正确、语句连贯、书写工整"],
    ["高考", "100–120 词（读后续写约 150 词）", "应用文写作 + 读后续写（新高考）", "第四档要求：覆盖所有内容要点、灵活运用语法词汇、衔接自然、无严重错误"],
    ["四级", "120–180 词", "议论文（观点论证）、书信 / 报告", "切题、条理清楚、语言通顺、有少量错误但不影响理解"],
    ["六级", "150–200 词", "议论文（观点论证）、图表说明", "切题、表达思想清楚、文字通顺、连贯性较好、基本无语言错误"],
    ["考研", "160–200 词（小作文 100 词）", "概括大意 / 应用文写作 + 大作文（图画作文）", "完整、准确、清楚；语言丰富、句式多样、扣题"],
]
