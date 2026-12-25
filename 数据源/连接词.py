# -*- coding: utf-8 -*-
"""从句连接结构全集（v1.3 模块⑤）

按「连接词」反查它在全部语法结构中的用法：同一个词可能既是代词，又是宾语从句连接词、
定语从句关系词、强调句引导词、固定句型的一部分（如 that / as / when / if / what）。

列：[连接词, 词性/类别, 语法功能, 含义/作用, 要点/辨析, 例句, 学段]
例句中多个例句用「｜」分隔。
"""

# 22 类语法功能 + 一句话说明（用于「按功能看」分组与标题说明）
FUNCS = [
    ['宾语从句', '动词 / 形容词 / 介词后的从句，一律用陈述语序'],
    ['主语从句', '从句作主语；位于句首或用 it 作形式主语'],
    ['表语从句', '位于 be / look / seem 等系动词后'],
    ['同位语从句', '解释 news / fact / idea 等抽象名词的具体内容'],
    ['定语从句·关系代词', '替代先行词，在从句中作主语 / 宾语 / 定语'],
    ['定语从句·关系副词', '替代「介词 + which」，在从句中作时间 / 地点 / 原因状语'],
    ['定语从句·介词+关系词', '介词提前时只能用 which（物）/ whom（人）'],
    ['状语从句·时间', 'when / while / as / before / after / until / since / as soon as…'],
    ['状语从句·条件', 'if / unless / as long as / in case / provided that…'],
    ['状语从句·原因', 'because / since / as / now that / in that…'],
    ['状语从句·让步', 'although / though / as（倒装）/ while / no matter…'],
    ['状语从句·目的', 'so that / in order that / lest / for fear that（从句含情态动词或 should）'],
    ['状语从句·结果', 'so...that / such...that / so that（前加逗号）'],
    ['状语从句·地点', 'where / wherever（前面没有先行词）'],
    ['状语从句·方式', 'as（按照）/ as if / as though（好像）'],
    ['状语从句·比较', 'than / as...as / the more...the more'],
    ['强调句', 'It is / was ... that / who ...（去掉结构句子仍完整）'],
    ['形式主语/宾语', 'it 作形式主语 / 形式宾语，真正主语 / 宾语后置'],
    ['there be 句型', 'There + be + 主语 + 状语，表「某处有某物」，就近原则'],
    ['并列句', 'and / but / or / so / for / yet / nor 及并列短语连接分句'],
    ['疑问词+不定式', 'what / which / who / when / where / how / whether + to do，相当于名词性从句'],
    ['疑问句 / 感叹句', '疑问词引导特殊疑问句、感叹句或提建议（不是从句）'],
    ['代词 / 副词用法', '不作连接词，单独作代词、副词或连接副词'],
    ['介词用法', '词形与连词相同，但作介词，后接名词 / 动名词'],
    ['固定句型/其他', '省略、插入语、提建议、副词性连接词、其他固定结构'],
]

LINKS = [
    # ---------------- that ----------------
    ["that", "代词（指示代词）", "代词 / 副词用法", "那个；那些", "复数 those；作主语 / 宾语 / 表语 / 定语；指代上文或较远的人或物", "That is my schoolbag.｜I like that red coat.", "小学"],
    ["that", "从属连词", "宾语从句", "无实义，不作成分", "在 think / say / know / believe / hope 等动词或形容词后，口语中常可省略；主句过去时从句用相应过去时", "I think (that) he is right.｜She said (that) she would come.", "小学"],
    ["that", "从属连词", "主语从句", "无实义，不作成分", "位于句首时 that 不可省略；更常见 It is + adj./n. + that...（见 it）", "That he passed the exam surprised us all.", "初中"],
    ["that", "从属连词", "表语从句", "无实义，不作成分", "位于 be / look / seem 等系动词后；The reason is that... / That is why...", "The problem is that we have no time.｜The reason is that he was ill.", "初中"],
    ["that", "从属连词", "同位语从句", "无实义，不作成分，解释抽象名词的内容", "位于 news / fact / idea / hope / belief / promise / suggestion / doubt 后；that 不可省（区别于定语从句：that 不作成分）", "The news that our team won made us excited.｜I have no idea that he has left.", "高中"],
    ["that", "关系代词", "定语从句·关系代词", "指人或物，作主语或宾语", "作宾语时可省略；先行词为 all / everything / nothing，或被 only / very / 最高级 / 序数词修饰，或既有人又有物时只用 that", "The book that I borrowed is interesting.｜This is the best film that I have seen.", "初中"],
    ["that", "关系词", "定语从句·关系副词", "替代 when / why / in which（口语）", "the way / the time / the reason 后常用 that 代替关系副词或直接省略", "I don't like the way (that) he speaks.｜I still remember the day (that) we first met.", "高中"],
    ["that", "从属连词", "状语从句·结果", "so...that / such...that 中的连词", "so + adj./adv. + that；such + (a/an) + adj. + n. + that；so that 前加逗号表结果", "He was so tired that he fell asleep at once.｜It was such a hot day that nobody went out.", "初中"],
    ["that", "固定结构", "固定句型/其他", "构成 now that / in that / except that / but that / given that", "that 后一律接完整陈述句；now that 表原因「既然」，in that 表「在于」，except that 表「除了」", "Now that you are here, let's begin.｜I know nothing except that he is a doctor.", "高中"],

    # ---------------- what ----------------
    ["what", "疑问代词", "疑问句 / 感叹句", "什么（特殊疑问句）", "作主语 / 宾语 / 表语 / 定语；What is he like? 问性格 / 外貌；What time is it? 问时间", "What is in the box?｜What does your father do?｜What time is it?", "小学"],
    ["what", "连接代词", "宾语从句", "什么；……的东西", "从句用陈述语序；what 在从句中充当主语 / 宾语 / 表语 / 定语，不可省略", "I don't know what he wants.｜Tell me what you bought.", "初中"],
    ["what", "连接代词", "主语从句", "……的事情 / 东西", "what 引导主语从句时谓语用单数；= the thing(s) that", "What he said is true.｜What we need is more time.", "初中"],
    ["what", "连接代词", "表语从句", "……的东西 / 内容", "位于 be 等系动词后；That is what I mean.", "That is what I want to say.｜The question is what we should do next.", "初中"],
    ["what", "连接代词", "定语从句·关系代词", "易错：what 不能引导定语从句", "定语从句用 that / which 引导；只有 the thing(s) that 才可改写为 what，不能写 the book what...", "正：The book that you want is here.｜误：The book what you want is here.", "高中"],
    ["what", "感叹词（限定词）", "疑问句 / 感叹句", "What + (a/an) + adj. + n. + 主 + 谓！（多么……）", "what 修饰名词；复数或不可数名词前不用 a/an；常可省略主语和 It is", "What a nice day (it is)!｜What beautiful flowers!", "小学"],
    ["what", "连接代词", "疑问词+不定式", "做什么；……什么", "what to do / what to say 相当于从句改写；在本句中作主语 / 宾语 / 表语", "I don't know what to do.｜What to say next is the problem.", "初中"],
    ["what", "固定结构", "固定句型/其他", "What if...? / What for? / So what?", "What if + 陈述句「要是……怎么办」；What for? 问目的；So what? 表「那又怎样」", "What if it rains tomorrow?｜What are you waiting for?", "高中"],

    # ---------------- which ----------------
    ["which", "疑问代词", "疑问句 / 感叹句", "哪一个；哪些", "which + 范围（of...）；可单独使用或作定语修饰名词", "Which is your bag?｜Which season do you like best?", "小学"],
    ["which", "连接代词", "宾语从句", "哪一个；哪些", "在从句中作主语 / 宾语 / 定语；从句用陈述语序", "I don't know which way is quicker.｜Tell me which one you prefer.", "初中"],
    ["which", "连接代词", "主语从句", "哪一个（的那样）", "谓语用单数", "Which way we should take is still a problem.", "高中"],
    ["which", "连接代词", "表语从句", "哪一个", "位于 be 等系动词后；从句用陈述语序", "The question is which plan is better.", "高中"],
    ["which", "关系代词", "定语从句·关系代词", "指物；作主语 / 宾语（限制性）", "限制性定语从句中可与 that 互换；作介词宾语时必须用 which（介词 + which = where / when）", "The bike which is red is mine.｜The film which we saw is moving.", "初中"],
    ["which", "关系代词", "定语从句·关系代词", "指物，或指代整个主句（非限制性）", "非限制性定语从句必须用 which（不用 that），用逗号与主句隔开；指代整个主句时谓语用单数", "My bag, which I bought last month, is missing.｜He passed the exam, which made us happy.", "高中"],
    ["which", "连接代词", "疑问词+不定式", "哪一个；哪几个", "which to choose / which to buy", "She doesn't know which to choose.", "初中"],

    # ---------------- who ----------------
    ["who", "疑问代词", "疑问句 / 感叹句", "谁（主格）", "作主语 / 表语；Who is on duty today?", "Who is your English teacher?｜Who took my pen?", "小学"],
    ["who", "连接代词", "宾语从句", "谁", "从句用陈述语序，who 在从句中作主语 / 宾语 / 表语", "Do you know who he is?｜I wondered who broke the window.", "初中"],
    ["who", "连接代词", "主语从句", "谁", "从句作主语，谓语用单数", "Who will go with us is still unknown.", "高中"],
    ["who", "关系代词", "定语从句·关系代词", "指人；作主语", "可换成 that；作宾语时用 whom / who / that 或省略；介词后只能用 whom", "The girl who is standing there is Lily.｜I know the boy who teaches us English.", "初中"],
    ["who", "连接代词", "疑问词+不定式", "谁（做什么）", "who to ask / who to give it to", "I don't know who to ask for help.", "初中"],
    ["who", "关系代词", "强调句", "it is...who 强调句", "被强调部分是人且作主语时，可用 who 代替 that", "It is my mother who often helps me.", "高中"],

    # ---------------- whom ----------------
    ["whom", "疑问代词", "疑问句 / 感叹句", "谁（宾格，正式）", "作动词或介词的宾语；口语中常用 who 代替", "Whom are you waiting for?｜With whom did you talk?", "高中"],
    ["whom", "关系代词", "定语从句·关系代词", "指人；作宾语", "作宾语时可省略；介词提前时只能用 whom（介词在句末时口语可用 who / that）", "The man whom we met yesterday is a doctor.｜The people with whom he works are friendly.", "高中"],
    ["whom", "关系代词", "定语从句·介词+关系词", "介词 + whom（先行词指人）", "介词由从句中的动词 / 形容词搭配决定：talk with / the person to whom...", "The teacher to whom I spoke is very kind.", "高中"],
    ["whom", "连接代词", "宾语从句", "谁（宾格）", "正式文体中作宾语，口语常用 who；从句用陈述语序", "I don't know whom they are talking about.", "拓展"],

    # ---------------- whose ----------------
    ["whose", "疑问代词", "疑问句 / 感叹句", "谁的", "作定语修饰名词：Whose book is this?；也可单独作表语", "Whose pen is this?｜Whose is this coat?", "小学"],
    ["whose", "关系代词", "定语从句·关系代词", "指人或物，作定语（……的）", "后面必须紧跟名词；= of whom / of which", "The girl whose mother is a nurse is my friend.｜I saw a house whose windows are broken.", "高中"],
    ["whose", "连接代词", "宾语从句", "谁的", "从句用陈述语序", "I don't know whose bag this is.", "高中"],

    # ---------------- whoever / whichever / whatever ----------------
    ["whoever", "连接代词", "主语从句", "无论谁；……的人（= anyone who）", "引导名词性从句表「任何一种人」，谓语用单数；此处不可换成 no matter who", "Whoever comes first will get a prize.", "高中"],
    ["whoever", "连接代词", "宾语从句", "无论谁（= anyone who）", "从句用陈述语序；= anyone who", "I'll give the book to whoever wants it.", "高中"],
    ["whoever", "连接代词", "状语从句·让步", "无论谁（= no matter who）", "引导让步状语从句时可与 no matter who 互换", "Whoever you are, you must obey the rules.", "高中"],

    ["whichever", "连接代词", "宾语从句", "无论哪个；任意一个", "从句用陈述语序", "You can take whichever book you like.", "高中"],
    ["whichever", "连接代词", "主语从句", "无论哪个", "从句作主语，谓语用单数", "Whichever of you comes first can get it.", "高中"],
    ["whichever", "连接代词", "状语从句·让步", "无论哪个（= no matter which）", "whichever + 名词 + 主谓，或 whichever of...；= no matter which", "Whichever way you look at it, it is a hard problem.", "高中"],

    ["whatever", "连接代词", "宾语从句", "任何……的事物；无论什么", "= anything that；从句用陈述语序", "You may do whatever you like.｜I believe whatever he says.", "高中"],
    ["whatever", "连接代词", "主语从句", "无论什么（的事）", "从句作主语，谓语用单数", "Whatever you say is of great help.", "高中"],
    ["whatever", "连接代词", "状语从句·让步", "无论什么（= no matter what）", "可单独作从句成分，也可修饰名词；= no matter what", "Whatever (= No matter what) you do, do it well.", "高中"],
    ["whatever", "限定词", "固定句型/其他", "无论什么样的（+ 名词）", "whatever + n. + 主谓；口语中 whatever 也可单独回答表示「随便」", "Whatever decision you make, I will support you.", "高中"],

    # ---------------- when ----------------
    ["when", "疑问副词", "疑问句 / 感叹句", "什么时候", "询问时间，作时间状语 / 表语", "When do you get up?｜When is your birthday?", "小学"],
    ["when", "连接副词", "宾语从句", "什么时候", "从句用陈述语序；主句过去时从句用相应过去时", "Do you know when he will come back?｜He asked when we started.", "初中"],
    ["when", "连接副词", "同位语从句", "什么时候", "解释 time / day / moment 等抽象名词；从句用陈述语序", "I have no idea when he will arrive.", "高中"],
    ["when", "关系副词", "定语从句·关系副词", "先行词为时间名词，作时间状语", "= 介词 + which（in which / on which / at which）；先行词 time / day / year / moment", "I still remember the day when we first met.｜This is the year when I was born.", "初中"],
    ["when", "从属连词", "状语从句·时间", "当……时候；这时突然", "when 后可接延续或瞬间动词；主将从现；be about to do...when / had hardly done...when 表「这时突然」", "When I got home, my mother was cooking.｜I was about to leave when the phone rang.", "小学"],
    ["when", "连接副词", "疑问词+不定式", "什么时候做", "when to do / when to start", "He didn't know when to start.", "初中"],

    # ---------------- where ----------------
    ["where", "疑问副词", "疑问句 / 感叹句", "在哪里", "询问地点，作地点状语 / 表语", "Where do you live?｜Where is my bag?", "小学"],
    ["where", "连接副词", "宾语从句", "在哪里", "从句用陈述语序", "I don't know where he lives.｜Ask him where he went.", "初中"],
    ["where", "连接副词", "同位语从句", "在哪里", "解释 idea / question / doubt 等名词", "I have no idea where he has gone.", "高中"],
    ["where", "关系副词", "定语从句·关系副词", "先行词为地点名词，作地点状语", "= in / at / on + which；先行词 place / city / house / situation / case / point", "This is the house where we lived ten years ago.｜We reached a point where we had to make a decision.", "初中"],
    ["where", "从属连词", "状语从句·地点", "在……的地方；无论哪里", "从句前无先行词；Where there is a will, there is a way.", "Where there is a will, there is a way.｜You can sit where you like.", "高中"],
    ["where", "连接副词", "疑问词+不定式", "在哪里 / 去哪里", "where to go / where to stay", "She doesn't know where to go next.", "初中"],

    # ---------------- why ----------------
    ["why", "疑问副词", "疑问句 / 感叹句", "为什么", "回答用 because；Why don't you... / Why not do... 用于提建议", "Why are you absent?｜Why not go with us?", "小学"],
    ["why", "连接副词", "宾语从句", "为什么", "从句用陈述语序", "Do you know why he didn't come?｜I wonder why he was late.", "初中"],
    ["why", "连接副词", "表语从句", "……的原因（That is why...）", "That is why + 结果「那就是……的原因」；The reason is that...（不用 why）", "That is why he was late.｜That is why I am worried.", "初中"],
    ["why", "关系副词", "定语从句·关系副词", "先行词为 reason，作原因状语", "the reason why = the reason for which / the reason that", "This is the reason why he was late.", "高中"],

    # ---------------- how ----------------
    ["how", "疑问副词", "疑问句 / 感叹句", "怎样；如何；（身体 / 天气）如何", "How are you? / How is the weather?；How about...? 提建议", "How do you go to school?｜How about playing football?", "小学"],
    ["how", "连接副词", "宾语从句", "怎样；如何", "从句用陈述语序", "Can you tell me how I can get to the station?", "初中"],
    ["how", "连接副词", "主语从句", "怎样做", "从句作主语，谓语用单数", "How we can finish it on time is still a problem.", "高中"],
    ["how", "连接副词", "同位语从句", "怎样 / 如何", "解释 idea / question 等名词", "I have no idea how he did it.", "高中"],
    ["how", "感叹词", "疑问句 / 感叹句", "How + adj. / adv. + 主 + 谓！（多么……）", "how 修饰形容词或副词；常可省略主语和谓语 It is", "How nice the garden is!｜How fast he runs!", "小学"],
    ["how", "连接副词", "疑问词+不定式", "怎样做；如何做", "how to do it / how to get there", "I don't know how to use this machine.", "初中"],
    ["how", "固定结构", "固定句型/其他", "How come...? / How long / How soon / How often", "how come 后接陈述语序「怎么会」；how soon 针对 in + 时间段；how often 针对频度", "How come you were late?｜How soon will he come back?", "初中"],

    # ---------------- however / whenever / wherever ----------------
    ["however", "连接副词", "状语从句·让步", "无论多么；不管怎样（= no matter how）", "however + adj./adv. + 主谓；从句可省略主谓只留 however + adj./adv.", "However hard he tried, he failed.｜However rich he is, he is not happy.", "高中"],
    ["however", "连接副词", "代词 / 副词用法", "然而；不过（转折）", "后接逗号，用分号或句号与前句隔开；位置灵活（句首 / 句中 / 句末）", "It was late. However, he kept working.｜He is young. However, he knows a lot.", "初中"],

    ["whenever", "从属连词", "状语从句·时间", "每当；无论什么时候（= every time）", "主将从现", "Whenever I see him, he smiles at me.", "高中"],
    ["whenever", "从属连词", "状语从句·让步", "无论何时（= no matter when）", "可与 no matter when 互换", "Whenever you come, you are welcome.", "高中"],

    ["wherever", "从属连词", "状语从句·地点", "无论哪里（= no matter where）", "= everywhere that；从句前无先行词", "Wherever you go, you can see Chinese food.", "高中"],
    ["wherever", "从属连词", "状语从句·让步", "无论到哪里；无论何种情况", "可与 no matter where 互换", "Wherever he is, he never forgets his hometown.", "高中"],

    # ---------------- if ----------------
    ["if", "从属连词", "状语从句·条件", "如果", "主将从现：主句将来时，if 从句用一般现在时；if...not = unless", "If it rains tomorrow, we will stay at home.｜If you work hard, you will succeed.", "小学"],
    ["if", "从属连词", "宾语从句", "是否（= whether）", "位于 ask / wonder / know / tell 等动词后，从句用陈述语序；介词后不用 if；if...or not 可连用，if or not 不可", "I wonder if he will come.｜Ask him if he is free.", "初中"],
    ["if", "从属连词", "状语从句·条件", "虚拟条件句（与现在 / 过去 / 将来事实相反）", "与现在相反：if + did / were, 主句 would do；与过去相反：if + had done, 主句 would have done；与将来相反：if + should do / were to do", "If I were you, I would accept it.｜If he had come, we would have met him.", "高中"],
    ["if", "从属连词", "固定句型/其他", "省略结构 if any / if so / if not / if possible / if necessary", "从句省略与主句相同的主语 + be；If so 表肯定承接，If not 表否定承接", "If possible, call me today.｜If so, I will help you.", "高中"],
    ["if", "从属连词", "固定句型/其他", "even if / as if / if only / only if / What if（见各短语条例）", "if 与 even / as / only / what 组合后功能不同：even if 让步、as if 方式、if only 虚拟、What if 句型", "Even if it rains, we will go.｜He talks as if he knew everything.", "高中"],

    # ---------------- whether ----------------
    ["whether", "从属连词", "宾语从句", "是否", "可与 or not 连用（whether...or not）；介词后只用 whether，不用 if；从句用陈述语序", "I don't know whether he will come or not.｜It depends on whether we have enough time.", "初中"],
    ["whether", "从属连词", "主语从句", "是否", "位于句首的主语从句只能用 whether，不能用 if", "Whether he will agree is still unknown.", "高中"],
    ["whether", "从属连词", "表语从句", "是否", "位于 be 等系动词后", "The question is whether we can finish it on time.", "高中"],
    ["whether", "从属连词", "同位语从句", "是否", "解释 question / doubt / problem 等名词", "The question whether we need it has not been decided.", "高中"],
    ["whether", "从属连词", "状语从句·让步", "无论……还是……；不管", "whether...or... 表两种可能都成立", "Whether you like it or not, you must do it.", "高中"],
    ["whether", "从属连词", "疑问词+不定式", "是否做", "whether to do（不用 if to do）", "She hasn't decided whether to go or stay.", "初中"],

    # ---------------- unless / although / though ----------------
    ["unless", "从属连词", "状语从句·条件", "除非；如果不（= if...not）", "主将从现；unless 从句本身是肯定形式，相当于 if...not", "You will fail unless you work harder.｜Unless it rains, we will go hiking.", "初中"],

    ["although", "从属连词", "状语从句·让步", "虽然；尽管", "不能与 but 连用（可与 yet / still 连用）；从句可置句首或句末", "Although it was late, he kept working.｜Although he is old, he works hard.", "初中"],

    ["though", "从属连词", "状语从句·让步", "虽然；尽管", "同 although，不与 but 连用；口语中 though 可置于句末表示「不过」", "Though he was tired, he went on.｜It was a hard job. I enjoyed it, though.", "初中"],
    ["though", "固定结构", "固定句型/其他", "as though / even though 中的 though", "as though = as if（好像）；even though = although（即使）", "He speaks as though he knew everything.｜Even though it was raining, we went out.", "高中"],

    # ---------------- as ----------------
    ["as", "从属连词", "状语从句·时间", "当……时候；随着；一边……一边", "强调两个动作同时进行；as time goes by 表「随着」", "As time goes by, we grow older.｜He sang as he walked.", "初中"],
    ["as", "从属连词", "状语从句·原因", "因为；由于", "表已知的、明显的原因，语气弱于 because；不与 so 连用", "As it was raining, we stayed at home.", "初中"],
    ["as", "从属连词", "状语从句·让步", "虽然；尽管（须倒装）", "表语 / 状语 / 动词原形提到 as 前：adj./adv./n. + as + 主 + 谓；单数名词前置不加冠词", "Child as he is, he knows a lot.｜Hard as he worked, he failed.", "高中"],
    ["as", "从属连词", "状语从句·方式", "按照；正如", "Do as I told you.；as + 从句 表方式", "Do as the teacher tells you.｜Leave it as it is.", "初中"],
    ["as", "从属连词", "状语从句·比较", "和……一样（as...as）", "as + adj./adv. 原级 + as；否定用 not as/so...as；as...as possible", "He runs as fast as Jim.｜Please come as soon as possible.", "小学"],
    ["as", "关系代词", "定语从句·关系代词", "引导非限制性定语从句指代整个主句；或 such...as / the same...as", "as 指代整句时可置于句首 / 句末；the same...as 指同类事物，the same...that 指同一事物", "As we all know, the earth is round.｜I have the same pen as you.", "高中"],
    ["as", "介词", "介词用法", "作为；当作", "后接名词，不接从句；as + 身份 / 角色", "She works as a teacher.｜He is famous as a writer.", "初中"],
    ["as", "固定结构", "固定句型/其他", "as soon as / as long as / as far as / as well as / as if（见各短语条例）", "as 组合后分别引导时间 / 条件 / 范围 / 并列 / 方式；as well as 连接主语时谓语与前一主语一致", "As soon as he arrived, he called me.｜As far as I know, it is true.", "初中"],

    # ---------------- since ----------------
    ["since", "从属连词", "状语从句·时间", "自从……以来", "主句用现在完成时（或 It is + 时间段），since 从句用一般过去时", "He has lived here since he came to China.｜It is three years since we met.", "初中"],
    ["since", "从属连词", "状语从句·原因", "既然；由于", "表双方已知的原因，常置句首", "Since you are free, let's go shopping.", "初中"],
    ["since", "介词", "介词用法", "自从（+ 时间点 / 时间短语）", "since 2019 / since three years ago；不能接时间段（时间段用 for）", "I have known him since 2018.｜She has been ill since last week.", "初中"],
    ["since", "固定结构", "固定句型/其他", "It is / has been + 时间段 + since + 过去时（从句）", "表「自从……已经多久」；since 从句谓语用非延续性动词", "It has been ten years since we graduated.", "高中"],

    # ---------------- because ----------------
    ["because", "从属连词", "状语从句·原因", "因为", "回答 why；表直接原因，语气最强；不能与 so 连用", "Because he was ill, he didn't go to school.｜He didn't come because he was busy.", "小学"],
    ["because", "从属连词", "表语从句", "因为（That is because...）", "That is because + 从句（那就是因为……）；区别于 That is why...（那就是……的原因）", "That is because you didn't work hard.", "初中"],

    # ---------------- while ----------------
    ["while", "从属连词", "状语从句·时间", "当……时；一边……一边", "引导延续性动作，常与进行时连用；强调两个动作同时持续", "While I was reading, he was playing games.｜She sang while she cooked.", "初中"],
    ["while", "从属连词", "状语从句·让步", "虽然；尽管（多置于句首）", "位于句首表让步；位于句中多表对比「而」", "While he is young, he knows a lot.", "高中"],
    ["while", "并列连词", "并列句", "而；然而（表对比）", "前后两个分句主语不同，表鲜明对比", "I like English, while my brother likes math.", "初中"],

    # ---------------- before / after / until / till / once ----------------
    ["before", "从属连词", "状语从句·时间", "在……之前", "主将从现；It will be + 时间段 + before...「要过多久才」；It was + 时间段 + before...「过了多久才」", "Before you leave, please turn off the lights.｜It will be three years before we meet again.", "小学"],
    ["before", "介词", "介词用法", "在……之前", "before + 时间点 / 名词 / 动名词", "Wash your hands before dinner.｜He arrived before me.", "小学"],

    ["after", "从属连词", "状语从句·时间", "在……之后", "主将从现；after 从句用一般现在时表将来", "After he finishes his homework, he watches TV.｜After he finished the work, he went home.", "小学"],
    ["after", "介词", "介词用法", "在……之后；在……后面", "after + 名词 / 动名词 / 时间点", "She goes to school after breakfast.｜He came back after three days.", "小学"],
    ["after", "固定结构", "固定句型/其他", "after all（毕竟；到底）", "插入语 / 连接副词，位置灵活", "Don't be too hard on him. After all, he is only a child.", "高中"],

    ["until", "从属连词", "状语从句·时间", "直到……为止", "肯定句主句动词须用延续性动词；主将从现", "Wait until I come back.｜Stay here until your father comes.", "初中"],
    ["until", "从属连词", "状语从句·时间", "not...until...（直到……才……）", "主句否定 + until 从句；主句动词可为非延续性；not until 置句首时主句倒装", "He didn't go to bed until he finished the work.｜Not until midnight did he come back.", "初中"],
    ["until", "介词", "介词用法", "直到（+ 时间点）", "till 与 until 基本同义，until 更正式、可置句首", "I waited for him until six o'clock.", "小学"],
    ["until", "固定结构", "固定句型/其他", "It was not until...that...（强调句）", "强调 not until 时间状语；强调句不用倒装", "It was not until midnight that he came back.", "高中"],

    ["till", "从属连词", "状语从句·时间", "直到（= until，口语 / 非句首常用）", "肯定句用延续性动词；置句首时一般用 until", "Let's wait till the rain stops.", "初中"],

    ["once", "从属连词", "状语从句·时间", "一旦……就……", "主将从现；once 从句表条件，主句用将来时", "Once you start, you must go on.｜Once he arrives, we will begin.", "高中"],
    ["once", "副词", "代词 / 副词用法", "一次；曾经", "作频率副词 / 副词修饰动词；once upon a time 很久以前", "I go to the library once a week.｜He once lived in Beijing.", "初中"],

    # ---------------- than / lest ----------------
    ["than", "从属连词", "状语从句·比较", "比……", "后接完整句子（可省略与主句相同部分）；比较对象须一致；than any other + 单数名词", "He is taller than I am.｜He runs faster than Jim does.", "初中"],

    ["lest", "从属连词", "状语从句·目的", "以免；免得", "后接 should do 或动词原形；= for fear that / in case", "Take an umbrella lest it should rain.", "拓展"],

    # ---------------- it ----------------
    ["it", "代词", "固定句型/其他", "它（指代前文的同一事物）", "同类同物用 it；同类异物用 one；特指用 that / those", "I bought a book and I like it very much.", "小学"],
    ["it", "形式主语", "形式主语/宾语", "作形式主语，真正主语是后面的不定式 / 动名词 / 从句", "It is + adj./n. + to do / doing / that 从句；It is no use doing；It is said that / It seems that / It takes sb. + 时间 + to do", "It is important to learn English well.｜It is said that he is a doctor.", "初中"],
    ["it", "形式宾语", "形式主语/宾语", "作形式宾语，真正宾语是后面的不定式 / 从句", "find / think / make / consider / feel / believe + it + adj./n. + to do / that 从句", "I find it hard to finish the work on time.｜He made it clear that he would leave.", "高中"],
    ["it", "代词", "强调句", "It is / was + 被强调部分 + that / who + 其余部分", "去掉 It is/was 与 that/who 后句子仍完整；不能强调谓语（谓语用 do / did / does）", "It was in the park that I met him.｜It is he who is right.", "高中"],
    ["it", "代词", "代词 / 副词用法", "指时间、天气、距离、环境，或作虚主语", "It is Monday today. / It's raining. / It is five kilometers from here.", "It is Monday today.｜It's raining outside.", "小学"],

    # ---------------- there ----------------
    ["there", "there be 句型", "there be 句型", "某处有某物 / 某人", "There + be + 主语 + 地点状语；be 与后面第一个主语一致（就近原则）；be 有时态变化；不能与 have 混用", "There is a book on the desk.｜There are some apples and a pear in the bag.", "小学"],
    ["there", "副词", "代词 / 副词用法", "在那里；那里", "作地点状语 / 表语；there be 中的 there 本身无实义", "I want to go there.｜Put the box over there.", "小学"],

    # ---------------- 并列连词 ----------------
    ["and", "并列连词", "并列句", "和；并且；然后", "连接并列词 / 短语 / 分句；祈使句 + and + 陈述句 表顺承条件", "He is clever and hard-working.｜Work hard and you will succeed.", "小学"],
    ["and", "并列连词", "固定句型/其他", "祈使句 + and + 陈述句（如果……就……）", "and 前的祈使句相当于 if 条件从句；后面用将来时", "Hurry up and you will catch the bus.", "初中"],
    ["and", "并列连词", "固定句型/其他", "比较级 + and + 比较级（越来越……）", "more and more + 多音节词；better and better", "It is getting warmer and warmer.", "初中"],

    ["but", "并列连词", "并列句", "但是；可是", "不与 although / though 连用；not...but...（不是……而是……）", "He is old, but he works hard.｜He is not a teacher but a doctor.", "小学"],
    ["but", "介词", "介词用法", "除……之外", "nothing but（只有）；anything but（绝不）；all but（几乎）；but for（要不是）", "Nothing but a miracle can save him.｜He is anything but a fool.", "高中"],
    ["but", "并列连词", "固定句型/其他", "not...but...（不是……而是……）", "连接并列成分；连接主语时谓语遵循就近原则", "Not money but health is important.", "初中"],

    ["or", "并列连词", "并列句", "或者；还是；否则", "疑问句和否定句中表「或者 / 也不」；祈使句 + or + 陈述句 表「否则」", "Would you like tea or coffee?｜Hurry up, or you will be late.", "小学"],
    ["or", "并列连词", "固定句型/其他", "祈使句 + or + 陈述句（否则）", "or = if...not；后面常用将来时", "Study hard, or you will fail.", "初中"],
    ["or", "并列连词", "固定句型/其他", "either...or / neither...nor / whether...or 中的 or", "either...or / neither...nor 连接主语时遵循就近原则；whether...or not 表「是否」", "Either you or he is right.｜Neither he nor I am free.", "初中"],

    ["so", "并列连词", "并列句", "所以；因此", "表结果，不与 because / as / since 连用", "He was ill, so he stayed at home.", "小学"],
    ["so", "副词", "固定句型/其他", "如此；这么；那么", "so + adj./adv.；so + adj. + a/an + n.；so much / many / little / few + n.", "The box is so heavy that I can't carry it.｜Don't walk so fast.", "小学"],
    ["so", "固定结构", "固定句型/其他", "so do I / so I do（附和与强调）", "so + 助动词 + 主语「……也是」；so + 主语 + 助动词「的确如此」", "He likes English. So do I.｜You have passed. So I have.", "初中"],

    ["for", "并列连词", "并列句", "因为；由于（补充说明原因）", "作并列连词表推断或补充说明，前有逗号；不能置于句首", "He must be ill, for he looks pale.", "初中"],
    ["for", "介词", "介词用法", "为了；对于；持续（时间段）", "for + 时间段（用于完成时 / 一般时）；for + doing 表原因 / 用途", "I have lived here for ten years.｜Thank you for helping me.", "小学"],

    ["yet", "并列连词", "并列句", "然而；但是", "可与 and / but 连用；表转折，连接两个分句", "It is strange, yet true.", "高中"],
    ["yet", "副词", "代词 / 副词用法", "已经（疑问句 / 否定句）；还", "用于疑问句、否定句；肯定句用 already", "Have you finished your homework yet?｜He hasn't come back yet.", "初中"],

    ["nor", "并列连词", "并列句", "也不", "前分句否定；nor + 助动词 + 主语（倒装）", "He didn't go, nor did I.", "高中"],
    ["nor", "固定结构", "固定句型/其他", "neither...nor...（既不……也不……）", "连接并列主语时谓语与最近的主语一致（就近原则）", "Neither the teacher nor the students were late.", "初中"],

    ["otherwise", "连接副词", "并列句", "否则；不然", "= or else；与前句用分号 / 句号隔开", "Get up early, otherwise you will be late.", "初中"],
    ["therefore", "连接副词", "并列句", "因此；所以", "= as a result；前后用分号 / 句号隔开，词后常加逗号", "He did not study hard. Therefore, he failed.", "高中"],
    ["moreover", "连接副词", "并列句", "而且；此外", "表递进，后加逗号，多用于书面语", "The plan is cheap; moreover, it is easy to carry out.", "高中"],
    ["besides", "连接副词 / 介词", "固定句型/其他", "而且；除此之外（还有）", "作副词表递进；作介词表「除……之外还有」（包括在内，区别于 except）", "Besides English, he can speak French.｜Besides, it is too late.", "初中"],
    ["instead", "连接副词", "固定句型/其他", "反而；代替", "作副词单独使用；instead of 为介词短语（后接名词 / doing）", "He didn't go out; he stayed at home instead.｜Instead of buying a pen, she bought a book.", "初中"],
    ["thus", "连接副词", "并列句", "因此；这样", "= so / therefore；书面语", "He was ill; thus he didn't attend the meeting.", "拓展"],
    ["meanwhile", "连接副词", "并列句", "与此同时", "用分号 / 句号隔开，后加逗号", "Mother was cooking; meanwhile father was reading.", "高中"],

    # ---------------- 多词连词 / 固定结构 ----------------
    ["so that", "从属连词", "状语从句·目的", "以便；为了", "从句常含 can / could / may / might / will / would；一般不置于句首", "He got up early so that he could catch the first bus.", "初中"],
    ["so that", "从属连词", "状语从句·结果", "以至于（前加逗号）", "用作结果连词时前常加逗号，从句不再含情态动词", "It was late, so that we had to take a taxi home.", "高中"],

    ["so...that", "固定结构", "状语从句·结果", "如此……以至于……", "so + adj./adv. + that；so + adj. + a/an + n. + that；so much / many / little / few + n. + that", "He was so tired that he could not walk on.｜It is so interesting a book that I read it twice.", "初中"],

    ["such...that", "固定结构", "状语从句·结果", "如此……以至于……", "such + a/an + adj. + n. + that；such + adj. + 复数 / 不可数名词 + that", "It was such a fine day that we all went out.｜They are such good students that we all like them.", "初中"],

    ["too...to", "固定结构", "固定句型/其他", "太……而不能……", "too + adj./adv. + to do；too + adj. + for sb. to do；too...to 本身含否定意义", "The boy is too young to go to school.｜The box is too heavy for me to carry.", "初中"],

    ["adj./adv. + enough to", "固定结构", "固定句型/其他", "足够……可以做……", "enough 修饰形容词 / 副词时后置；not + adj. + enough to do", "He is old enough to go to school.｜She doesn't run fast enough to catch up with us.", "初中"],

    ["as...as", "固定结构", "状语从句·比较", "和……一样", "as + adj./adv. 原级 + as；否定用 not as/so...as；as...as possible / one can", "He is as tall as his father.｜Please answer as quickly as possible.", "小学"],

    ["the more...the more", "固定结构", "状语从句·比较", "越……就越……", "the + 比较级 + 主谓, the + 比较级 + 主谓；从句常用一般现在时表将来", "The more you read, the more you know.", "高中"],

    ["no matter + 疑问词", "固定结构", "状语从句·让步", "无论……", "no matter what / who / which / when / where / how + 从句；只能引导让步状语从句，不可引导名词性从句", "No matter what he says, I won't believe him.｜No matter how hard it is, stick to it.", "高中"],

    ["as soon as", "从属连词", "状语从句·时间", "一……就……", "主将从现；表紧接着发生的动作", "I will call you as soon as I arrive.", "初中"],

    ["as long as", "从属连词", "状语从句·条件", "只要；长达", "条件：主将从现；也可表时间 / 长度（as long as ten years）", "As long as you work hard, you will succeed.", "初中"],

    ["as far as", "固定结构", "状语从句·条件", "就……而言；远至", "as far as I know / as far as I am concerned；也可表距离", "As far as I know, he is a doctor.", "高中"],

    ["as if / as though", "从属连词", "状语从句·方式", "好像；仿佛", "与事实相反时用虚拟语气（过去时 / had done）；look / sound / seem 后常用", "He talks as if he knew everything.｜It looks as if it is going to rain.", "高中"],

    ["even if / even though", "从属连词", "状语从句·让步", "即使；尽管", "even if 侧重假设「即使」，even though 侧重事实「尽管」；从句用一般现在时表将来", "Even if it rains, we will go.｜Even though he was tired, he kept working.", "高中"],

    ["only if", "从属连词", "状语从句·条件", "只有……才……", "only if 位于句首时主句倒装", "Only if you work hard will you succeed.", "高中"],

    ["if only", "从属连词", "固定句型/其他", "要是……就好了（虚拟语气）", "与现在相反：if only + 过去时；与过去相反：if only + had done；表强烈愿望或后悔", "If only I had more time!｜If only I had listened to you!", "高中"],

    ["what if", "固定结构", "固定句型/其他", "要是……怎么办", "what if + 陈述句；常用于提出假设 / 建议", "What if it rains tomorrow?", "高中"],

    ["in case", "从属连词", "状语从句·条件", "以防；万一", "从句用一般现在时或 should do；in case of + 名词", "Take an umbrella in case it rains.｜In case of fire, call 119.", "高中"],

    ["now that", "从属连词", "状语从句·原因", "既然；既然已经", "表双方已知的原因；一般不与 so 连用", "Now that you are here, let's begin the meeting.", "高中"],

    ["by the time", "从属连词", "状语从句·时间", "到……的时候为止", "主句用将来完成时 / 过去完成时；从句用一般现在时 / 一般过去时", "By the time you arrive, I will have finished the work.", "高中"],

    ["the moment / every time / next time", "从属连词", "状语从句·时间", "一……就……；每次；下次", "名词短语直接充当连词，后接从句；the moment = as soon as", "The moment I saw him, I knew he was angry.｜Every time I see the photo, I think of my school.", "高中"],

    ["provided that / providing", "从属连词", "状语从句·条件", "假如；只要", "= if，但更正式；主将从现", "You can go provided that you finish your homework.", "拓展"],

    ["given that", "从属连词", "状语从句·条件", "考虑到；鉴于", "表条件 / 原因，相当于 considering that", "Given that he is only ten, he did very well.", "拓展"],

    ["in that", "从属连词", "状语从句·原因", "在于；因为", "书面语，补充说明原因，常置于句末", "The plan is good in that it saves time.", "拓展"],

    ["except that / but that", "从属连词", "固定句型/其他", "除了……之外（后接从句）", "except that + 陈述句；but that 常用在否定词后", "He is a good student except that he is a little careless.", "高中"],

    ["for fear that", "从属连词", "状语从句·目的", "唯恐；以免", "从句用 should do / 动词原形；= lest", "He walked slowly for fear that he should fall.", "拓展"],

    ["in order that", "从属连词", "状语从句·目的", "为了；以便", "从句含 may / might / can / could；比 so that 更正式", "He spoke loudly in order that everyone could hear him.", "高中"],

    ["hardly...when...", "固定结构", "状语从句·时间", "一……就……", "hardly + had + 主语 + 过去分词 + when + 一般过去时；hardly 置句首时前分句倒装", "Hardly had he arrived when it began to rain.", "高中"],

    ["no sooner...than...", "固定结构", "状语从句·时间", "一……就……", "no sooner + had + 主语 + 过去分词 + than + 一般过去时；no sooner 置句首时倒装", "No sooner had he left than the phone rang.", "高中"],

    ["not until", "固定结构", "固定句型/其他", "直到……才……", "not until 置于句首时主句倒装；It was not until...that... 为强调句；主句动词可为非延续性动词", "Not until he came back did I go to bed.｜It was not until 10 p.m. that he came back.", "高中"],

    ["it is...that", "固定结构", "强调句", "强调句：正是……（才）", "It is / was + 被强调部分 + that / who + 剩余部分；不能强调谓语；去掉结构句子仍完整", "It was in the park that I met her.", "高中"],

    ["both...and", "固定结构", "并列句", "两者都", "连接并列主语时谓语用复数", "Both Tom and Jack are my friends.", "小学"],

    ["not only...but also", "固定结构", "并列句", "不但……而且……", "连接主语时谓语与最近的主语一致（就近原则）；not only 置句首时前分句倒装", "Not only the students but also the teacher was satisfied.｜Not only did he come, but he also helped us.", "高中"],

    ["either...or", "固定结构", "并列句", "或者……或者……；不是……就是……", "连接主语时谓语与最近的主语一致（就近原则）", "Either you or I am wrong.｜Either Tom or his parents have arrived.", "初中"],

    ["as well as", "固定结构", "并列句", "也；和；不但……而且", "连接并列主语时谓语与前面的主语一致（就前原则）；as well as doing 作状语", "The teacher as well as the students was excited.", "高中"],

    ["rather than", "固定结构", "并列句", "而不是", "连接并列成分；prefer to do rather than do / would rather do than do", "He prefers to walk rather than take a bus.｜I would rather stay at home than go out.", "高中"],

    ["other than", "固定结构", "固定句型/其他", "除了；不同于", "= except / apart from；常用于否定句", "There is nobody here other than me.", "拓展"],
]

# 易混连接词 / 结构对比：[组名, 涉及词, 核心区别, 例句, 学段]
LINK_DIFF = [
    ["that / what / which 引导从句", "that / what / which", "宾语从句、主语从句用 that（不作成分、可省）、what（作成分、= the thing that）；定语从句指物用 that / which；what 不能引导定语从句", "I know that he is right.｜I know what he said.｜The book that/which I bought is new.", "高中"],
    ["if 与 whether", "if / whether", "都表「是否」可引导宾语从句；但主语从句句首、表语从句、同位语从句、介词后、与 or not 直接连用时只用 whether；whether to do 不用 if to do", "I wonder if/whether he will come.｜It depends on whether it rains.｜Whether he will come is unknown.", "高中"],
    ["when / while / as 引导时间", "when / while / as", "when 后可接瞬间或延续动词；while 只接延续性动词或表对比；as 强调两个动作同时进行或「随着」", "When he arrived, I was cooking.｜While I was cooking, he was reading.｜As time goes by...", "初中"],
    ["because / since / as / for", "because / since / as / for", "because 回答 why、语气最强；since / as 表已知原因；for 是并列连词，补充说明或推断，前有逗号、不放句首", "Because it was raining, we stayed at home.｜Since/As you are free, let's go.｜He must be ill, for he looks pale.", "高中"],
    ["although / though / as / while 让步", "although / though / as / while", "although / though 不与 but 连用；as 引导让步须倒装（adj./adv./n. + as + 主谓）；while 置句首表让步、位于句中表对比", "Although he is young, he knows a lot.｜Child as he is, he knows a lot.｜While he is young, he knows a lot.", "高中"],
    ["so...that / such...that / so that", "so...that / such...that / so that", "so + adj./adv. + that；such + a/an + adj. + n. + that；so that 表目的（从句含情态动词）或结果（前加逗号）", "He was so tired that he fell asleep.｜It was such a nice day that we went out.｜He got up early so that he could catch the bus.", "初中"],
    ["whatever 与 no matter what", "whatever / no matter what", "whatever 可引导名词性从句（= anything that）和让步从句；no matter what 只能引导让步从句，不能引导主语 / 宾语从句", "Whatever you say is helpful.｜No matter what you say, I won't change my mind.", "高中"],
    ["because 与 because of", "because / because of", "because + 从句（完整句子）；because of + 名词 / 代词 / 动名词", "He was late because it rained.｜He was late because of the rain.", "初中"],
    ["not...until 与 Not until 倒装", "not...until / Not until", "not...until 主句否定、从句用一般现在时表将来；Not until 置句首要主句倒装；It was not until...that... 为强调句", "He didn't leave until I came.｜Not until I came did he leave.｜It was not until I came that he left.", "高中"],
    ["as 的多重身份", "as", "可作从属连词（时间 / 原因 / 让步倒装 / 方式 / 比较）、关系代词（非限制性定从 / such...as）、介词（作为），是英语中功能最复杂的词之一", "As he walked, he sang.｜As it rained, we stayed in.｜Hard as he tried, he failed.｜She works as a teacher.", "高中"],
    ["it 形式主语与强调句", "it", "形式主语：It is + adj./n. + to do / that...，去掉 It is 后句子不完整；强调句：It is/was ... that...，去掉 It is/was 和 that 后句子仍完整", "It is important to learn English.｜It was in the park that I met him.", "高中"],
    ["that 引导名词性从句与定语从句", "that", "名词性从句中 that 不作任何成分、只起连接作用（宾语从句可省）；定语从句中 that 代替先行词作主语 / 宾语（作宾语可省）", "The news that he won is true.（同位语）｜The news that he told me is true.（定语）", "高中"],
    ["not only...but also / both...and 主谓一致", "not only...but also / both...and / either...or / neither...nor", "both...and 连接主语谓语用复数；not only...but also / either...or / neither...nor 连接主语谓语与最近的主语一致（就近原则）", "Both he and I are students.｜Not only he but also I am interested in it.｜Either you or he is right.", "高中"],
    ["even if 与 even though", "even if / even though", "even if 侧重假设「即使」（某事未必发生）；even though 侧重事实「尽管」（某事确实发生）", "Even if it rains, we will go.｜Even though it rained, we went out.", "高中"],
]
