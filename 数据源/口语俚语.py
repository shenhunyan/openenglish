# -*- coding: utf-8 -*-
"""口语习语与常见俚语（v1.17）

用途：帮助学生看懂影视 / 外刊 / 日常对话中老外的常见表达。
标注规则：每条的「语域」明确区分 口语 / 俚语 / 习语，并标注「慎用」——
  俚语类不宜写进正式作文（中考 / 高考书面表达若用会被扣语域分），
  所以页面与词条页统一显示「非正式，作文慎用」。

字段（8 列）：
  [英文表达, 中文意思, 语域, 用法/注意, 例句, 例句翻译, 学段, 标签]
  语域：口语（日常对话常用） / 俚语（更随意、年轻人口语） / 习语（固定说法）
  标签：话题（情绪 / 评价 / 生活 / 工作学习 / 社交 / 时间 / 钱物 / 身体 / 天气 / 交通）
学段：初中 / 高中 / 拓展（多数为初中起可理解）
"""

# 字段：[英文表达, 中文, 语域, 用法/注意, 例句, 例句翻译, 学段, 标签]
SLANG = [
    # ---------- 情绪 · 评价 ----------
    ["break a leg", "祝你好运（尤指演出前）", "习语", "不能说成「摔断腿」，是祝福语", "Break a leg in tonight's show!", "今晚演出加油！", "初中", "社交"],
    ["piece of cake", "小菜一碟；非常容易的事", "习语", "形容一件事很简单", "The test was a piece of cake.", "这次考试简直小菜一碟。", "初中", "评价"],
    ["no big deal", "没什么大不了的；小事一桩", "口语", "安慰别人时说", "Don't worry, it's no big deal.", "别担心，没什么大不了的。", "初中", "评价"],
    ["take it easy", "别紧张；放轻松；慢慢来", "口语", "也用于道别「保重」", "Take it easy, we have plenty of time.", "放轻松，我们时间很充裕。", "小学", "情绪"],
    ["chill out", "放松；冷静一下", "俚语", "非正式，年轻人常用", "You need to chill out a bit.", "你得放松一下。", "高中", "情绪"],
    ["calm down", "冷静下来", "口语", "比 chill out 正式些", "Calm down and tell me what happened.", "冷静下来说说到底发生了什么。", "初中", "情绪"],
    ["be over the moon", "欣喜若狂；高兴极了", "习语", "非常高兴", "She was over the moon about the news.", "她听到这个消息欣喜若狂。", "高中", "情绪"],
    ["down in the dumps", "情绪低落；闷闷不乐", "习语", "非正式", "He's been down in the dumps all week.", "他这一周都闷闷不乐。", "高中", "情绪"],
    ["freak out", "吓坏了；抓狂", "俚语", "非正式", "Don't freak out, it's just a spider.", "别慌张，只是一只蜘蛛。", "高中", "情绪"],
    ["blow one's mind", "令人震惊；大开眼界", "俚语", "非正式", "That film really blew my mind.", "那部电影真是让我大开眼界。", "拓展", "评价"],
    ["it's a piece of work", "真是个活宝（= 麻烦人物）", "俚语", "常带贬义，少礼貌", "That new neighbour is a real piece of work.", "那个新邻居真是个难缠的人。", "拓展", "评价"],
    ["hit the roof", "大发雷霆；火冒三丈", "俚语", "非正式", "Dad hit the roof when he saw the broken window.", "爸爸看到碎了的窗户时火冒三丈。", "高中", "情绪"],
    ["keep your cool", "保持冷静；沉住气", "口语", "也作 keep one's cool", "Keep your cool and don't argue with him.", "沉住气，别跟他吵。", "高中", "情绪"],
    ["feel under the weather", "身体不舒服；有点不适", "习语", "常表示小病或乏力", "I'm feeling a bit under the weather today.", "我今天有点不舒服。", "高中", "身体"],
    ["be in a good mood", "心情不错；心情好", "口语", "mood 也可作 in a bad mood", "She's in a good mood this morning.", "她今天早上心情不错。", "初中", "情绪"],
    ["cheer up", "振作起来；高兴起来", "口语", "鼓励别人或自己", "Cheer up! Things will get better.", "振作起来！事情会好起来的。", "初中", "情绪"],
    ["burst into tears", "突然大哭", "习语", "burst into + 名词", "She burst into tears when she heard the news.", "她听到消息突然哭了起来。", "高中", "情绪"],
    # ---------- 生活 · 日常 ----------
    ["hit the sack", "睡觉；上床休息", "俚语", "非正式，= go to bed", "I'm tired, I'll hit the sack.", "我累了，我去睡了。", "高中", "生活"],
    ["hit the hay", "睡觉", "俚语", "同 hit the sack", "It's late; let's hit the hay.", "太晚了，咱们睡吧。", "高中", "生活"],
    ["hang out", "闲逛；一起玩", "口语", "hang out with sb. 常见", "Let's hang out at the mall this afternoon.", "今天下午咱们去商场玩吧。", "初中", "社交"],
    ["grab a bite", "随便吃点东西", "口语", "= have a quick meal", "Let's grab a bite before the movie.", "看电影前咱们先随便吃点东西吧。", "高中", "生活"],
    ["grab a cup of coffee", "去喝杯咖啡", "口语", "grab 表示随手拿/去弄一个", "Do you want to grab a cup of coffee?", "你想去喝杯咖啡吗？", "高中", "生活"],
    ["call it a day", "今天就到这儿；收工", "习语", "结束一项工作", "It's getting dark. Let's call it a day.", "天黑了，今天就到这儿吧。", "高中", "工作学习"],
    ["hit the books", "用功读书；开始看书", "口语", "非正式", "I have to hit the books for tomorrow's test.", "为了明天的考试我得用功读书了。", "初中", "工作学习"],
    ["hit the road", "上路；出发", "口语", "非正式", "We should hit the road early to avoid traffic.", "我们得早点出发避开堵车。", "初中", "交通"],
    ["hit the gym", "去健身房锻炼", "口语", "hit + 地点表示「去」", "He hits the gym every morning.", "他每天早上都去健身房。", "高中", "生活"],
    ["take a shower", "洗淋浴", "口语", "日常说法", "I take a shower before bed.", "我睡前洗淋浴。", "小学", "生活"],
    ["catch some Z's", "小睡一会", "俚语", "Z 表示打呼噜声", "I need to catch some Z's before the long trip.", "长途旅行前我得小睡一会儿。", "拓展", "生活"],
    ["get some sleep", "睡会儿觉", "口语", "日常", "Go get some sleep; you look tired.", "去睡会儿吧，你看起来很累。", "小学", "生活"],
    # ---------- 社交 · 交流 ----------
    ["long time no see", "好久不见", "口语", "非正式见面寒暄", "Long time no see! How have you been?", "好久不见！你最近怎么样？", "初中", "社交"],
    ["what's up", "最近怎样？/ 怎么了？", "口语", "非正式问候；也可表示「出什么事了」", "Hey, what's up? You look worried.", "嘿，怎么了？你看起来很担心。", "初中", "社交"],
    ["how's it going", "近来如何？", "口语", "非正式问候语", "Hi Tom, how's it going?", "嗨汤姆，近来怎么样？", "初中", "社交"],
    ["you bet", "当然；没问题", "口语", "表示很爽快地答应", "— Can you help me? — You bet.", "—能帮我一下吗？—当然。", "高中", "社交"],
    ["no problem", "没问题", "口语", "回应感谢或请求", "— Thank you. — No problem.", "—谢谢。—不客气。", "小学", "社交"],
    ["no worries", "没关系；别担心", "口语", "澳新/英语口语常用", "No worries, I can fix it.", "没关系，这个我能修好。", "初中", "社交"],
    ["grab a seat", "找个座位坐下", "口语", "非正式邀请", "Come in and grab a seat.", "进来找个座位坐吧。", "初中", "社交"],
    ["see you around", "回头见；以后见", "口语", "非正式道别", "See you around, Jack.", "回头见，杰克。", "初中", "社交"],
    ["take care", "保重；当心", "口语", "道别或提醒", "Take care of yourself. Bye!", "照顾好自己，再见！", "小学", "社交"],
    ["you're all set", "你都准备好了；一切就绪", "口语", "常指手续办完或准备完毕", "Your document is ready—you're all set.", "你的文件准备好了——一切就绪。", "高中", "社交"],
    ["same here", "我也一样", "口语", "回应别人的感受", "— I'm hungry. — Same here.", "—我饿了。—我也一样。", "初中", "社交"],
    ["that makes sense", "这说得通；有道理", "口语", "表示理解或赞同", "— She didn't come because she was ill. — That makes sense.", "—她没来是因为病了。—这就说得通了。", "高中", "社交"],
    ["my bad", "我的错；不好意思", "俚语", "非正式道歉", "My bad, I sent it to the wrong person.", "不好意思，我发错人了。", "高中", "社交"],
    ["speak your mind", "说出心里话；坦率表达", "习语", "常指敢于直言", "Don't be afraid to speak your mind.", "别怕，说出你的心里话。", "高中", "社交"],
    ["give sb. a hand", "帮某人一把", "口语", "= help sb.", "Could you give me a hand with these bags?", "你能帮我拿一下这些袋子吗？", "初中", "社交"],
    ["keep in touch", "保持联系", "口语", "书信/道别常用", "Let's keep in touch after you move.", "你搬走后咱们保持联系。", "初中", "社交"],
    # ---------- 评价 · 程度 ----------
    ["awesome", "棒极了；太棒了", "口语", "非正式，很常用", "That trick was awesome!", "那个戏法太棒了！", "小学", "评价"],
    ["amazing", "令人惊叹的；了不起的", "口语", "中性偏正式", "You did an amazing job.", "你干得非常出色。", "初中", "评价"],
    ["cool", "酷；很好", "口语", "非正式认同", "— I got the tickets. — Cool!", "—我买到票了。—太酷了！", "小学", "评价"],
    ["that's a rip-off", "那是宰人；太贵不值", "俚语", "非正式抱怨价格", "Twenty dollars for a coffee? That's a rip-off!", "一杯咖啡二十美元？太宰人了！", "拓展", "钱物"],
    ["it's a steal", "太便宜了；简直是白捡", "俚语", "非正式形容物超所值", "The bag was only ten pounds—it's a steal.", "这个包只要十磅——太便宜了。", "拓展", "钱物"],
    ["can't stand it", "受不了；无法忍受", "口语", "can't stand + sb./sth.", "I can't stand the noise next door.", "我受不了隔壁的噪音。", "高中", "评价"],
    ["no way", "不可能；没门儿", "口语", "表示强烈的难以置信或拒绝", "No way! You can't be serious.", "不会吧！你肯定在开玩笑。", "初中", "评价"],
    ["you've got to be kidding", "你开玩笑吧", "口语", "表示不信", "You've got to be kidding—that's too good to be true.", "你开玩笑吧——好得难以置信。", "高中", "评价"],
    ["that's out of the question", "那不可能；绝对不行", "习语", "= impossible", "We can't go out tonight—that's out of the question.", "今晚不能出去——绝对不行。", "高中", "评价"],
    ["it's not my cup of tea", "不是我的菜；不合我的口味", "习语", "非正式表示不喜欢", "Pizza is not my cup of tea.", "披萨不是我的菜。", "高中", "评价"],
    ["it's up to you", "由你决定", "口语", "日常", "We can eat out or cook—it's up to you.", "出去吃还是做饭——由你决定。", "初中", "社交"],
    ["hands down", "毫无疑问；轻松地", "俚语", "非正式强调", "She is hands down the best player on the team.", "她无疑是队里最好的球员。", "拓展", "评价"],
    ["first things first", "先办要紧事；按部就班", "习语", "提醒先后次序", "First things first—let's make a plan.", "先做要紧的——咱们先定个计划。", "高中", "时间"],
    # ---------- 时间 · 频率 · 数量 ----------
    ["once in a blue moon", "极少；千载难逢", "习语", "= very rarely", "We only meet once in a blue moon.", "我们极少见面。", "高中", "时间"],
    ["as soon as possible", "尽快", "口语", "常缩写为 ASAP", "Please reply as soon as possible.", "请尽快回复。", "初中", "时间"],
    ["in no time", "立刻；马上", "习语", "表示很快", "The kids will finish it in no time.", "孩子们很快就会做完。", "高中", "时间"],
    ["at the last minute", "在最后一刻", "口语", "常指赶在最后", "He handed in the paper at the last minute.", "他在最后一刻才交卷。", "高中", "时间"],
    ["all of a sudden", "突然；冷不防", "口语", "= suddenly", "All of a sudden, it started to rain.", "忽然之间下起雨来。", "高中", "时间"],
    ["sooner or later", "迟早；早晚", "习语", "= eventually", "Sooner or later, you'll need to decide.", "你迟早得做决定。", "高中", "时间"],
    ["time flies", "时间过得真快", "口语", "常用感叹", "Time flies! It's already December.", "时间过得真快！都十二月了。", "初中", "时间"],
    ["at the moment", "此刻；目前", "口语", "= now", "He is busy at the moment.", "他现在正忙。", "初中", "时间"],
    ["by and large", "总的来说；大体上", "习语", "偏书面", "By and large, the shop is cheap and clean.", "总的来说，这家店又便宜又干净。", "高中", "评价"],
    # ---------- 钱物 · 交易 ----------
    ["be broke", "身上没钱；破产了", "俚语", "非正式，指暂时没钱", "I can't go shopping—I'm broke.", "我没法去逛街——我没钱了。", "高中", "钱物"],
    ["foot the bill", "付账；买单", "习语", "= pay the bill", "Let me foot the bill this time.", "这次让我来买单。", "高中", "钱物"],
    ["it's on me", "我请客；这回我出钱", "口语", "非正式", "Put your wallet away—it's on me.", "把钱包收起来——我请客。", "高中", "钱物"],
    ["go Dutch", "各付各的；AA 制", "习语", "非正式", "Let's go Dutch tonight.", "今晚咱们各付各的吧。", "高中", "钱物"],
    ["pay through the nose", "被敲竹杠；花高价", "俚语", "非正式，贵得离谱", "They paid through the nose for the tickets.", "他们买票花了大价钱。", "拓展", "钱物"],
    ["tighten one's belt", "勒紧裤腰带；省吃俭用", "习语", "= cut costs", "We have to tighten our belts this month.", "这个月我们得省着点花。", "高中", "钱物"],
    ["make ends meet", "收支相抵；量入为出", "习语", "常指勉强维持", "They struggle to make ends meet.", "他们勉强维持收支平衡。", "高中", "钱物"],
    ["small change", "零钱；小钱", "口语", "非正式", "Do you have any small change?", "你有零钱吗？", "初中", "钱物"],
    ["on sale", "出售中；打折", "口语", "英式常指打折，也可指在售", "The shoes are on sale for 50 yuan.", "这双鞋打折卖五十元。", "初中", "钱物"],
    ["for sale", "待售；要卖", "口语", "= 要出售", "The house next door is for sale.", "隔壁的房子要出售。", "初中", "钱物"],
    # ---------- 身体 · 健康 ----------
    ["catch a cold", "感冒", "口语", "日常", "Take your coat or you'll catch a cold.", "穿上外套，不然你会感冒。", "小学", "身体"],
    ["get a cold", "感冒", "口语", "= catch a cold", "I got a cold last week.", "我上周感冒了。", "小学", "身体"],
    ["pull a muscle", "拉伤肌肉", "口语", "运动语境常用", "He pulled a muscle in his leg.", "他拉伤了腿部肌肉。", "高中", "身体"],
    ["under the knife", "做手术", "俚语", "非正式；= having surgery", "She'll be under the knife tomorrow morning.", "她明天上午做手术。", "拓展", "身体"],
    ["get some rest", "歇一歇；休息一下", "口语", "日常", "You look tired—go get some rest.", "你看起来很累——去歇会儿吧。", "小学", "身体"],
    ["work out", "锻炼；健身", "口语", "= exercise", "I work out three times a week.", "我一周锻炼三次。", "初中", "身体"],
    # ---------- 天气 · 自然 ----------
    ["it's pouring", "下大雨；倾盆大雨", "口语", "非正式", "It's pouring outside; we'd better stay in.", "外面下大雨了，我们最好待在屋里。", "高中", "天气"],
    ["it's freezing", "冷死了；冻死人", "口语", "非正式强调冷", "It's freezing in here—close the door.", "这里冷死了——把门关好。", "初中", "天气"],
    ["it's boiling", "热死了", "口语", "非正式强调热", "It's boiling in the kitchen!", "厨房里热死了！", "初中", "天气"],
    ["it's sunny out", "外面天晴", "口语", "日常", "It's sunny out; let's go for a walk.", "外面天晴，咱们去散步吧。", "小学", "天气"],
    # ---------- 交通 · 出行 ----------
    ["give sb. a lift", "让某人搭便车", "口语", "英式常用；美式也用 give a ride", "Can you give me a lift to the station?", "你能让我搭便车去车站吗？", "高中", "交通"],
    ["get a ride", "搭便车；坐车", "口语", "日常", "I'll get a ride with my uncle.", "我搭叔叔的车去。", "初中", "交通"],
    ["run late", "（某人/车）晚点；迟到", "口语", "= be running late", "Sorry, I'm running late—I'll be there in ten minutes.", "抱歉我要晚点——十分钟后到。", "高中", "交通"],
    ["in a rush", "赶时间；匆忙", "口语", "日常", "She left in a rush this morning.", "她今天早上匆匆忙忙走了。", "高中", "交通"],
    # ---------- 工作学习 · 计划 ----------
    ["pull an all-nighter", "熬夜通宵", "俚语", "非正式，常指熬夜学习或工作", "He pulled an all-nighter before the exam.", "考前他熬了个通宵。", "拓展", "工作学习"],
    ["ace a test", "考试考得很好", "俚语", "非正式，= do very well", "She aced the maths test.", "她数学考得很好。", "高中", "工作学习"],
    ["cram for an exam", "临时抱佛脚；考前突击", "口语", "非正式", "I'm cramming for tomorrow's exam.", "我在为明天的考试临时突击。", "高中", "工作学习"],
    ["hand in", "上交（作业等）", "口语", "= submit", "Please hand in your homework on time.", "请按时交作业。", "小学", "工作学习"],
    ["turn in", "上交；提交", "口语", "美式常用", "She turned in her report yesterday.", "她昨天交了报告。", "初中", "工作学习"],
    ["get the hang of it", "掌握窍门；弄懂怎么做", "口语", "= learn how to do sth.", "It's hard at first, but you'll get the hang of it.", "一开始很难，但你会掌握窍门的。", "高中", "工作学习"],
    ["keep up with", "跟上；不落后", "口语", "日常", "Try to keep up with the class.", "努力跟上班级进度。", "初中", "工作学习"],
    ["fall behind", "落后；掉队", "口语", "反义 keep up", "Don't fall behind—review every day.", "别掉队——每天复习。", "初中", "工作学习"],
    ["figure out", "弄明白；想出", "口语", "日常", "I can't figure out this problem.", "我弄不明白这道题。", "初中", "工作学习"],
    ["be on the same page", "达成共识；想法一致", "习语", "常指沟通后意见一致", "Let's make sure we're on the same page before we start.", "开始前咱们先确认一下意见一致。", "高中", "工作学习"],
    ["touch base", "联系一下；打个招呼", "口语", "非正式，商务/日常", "Let's touch base again next week.", "下周咱们再联系一下。", "拓展", "工作学习"],
    ["call the shots", "说了算；做主", "习语", "非正式", "In this team, she calls the shots.", "在这个团队里，她说了算。", "高中", "工作学习"],
    # ---------- 形状 · 程度 · 其他高频 ----------
    ["a piece of advice", "一条建议", "口语", "advice 不可数", "Let me give you a piece of advice.", "我给你提条建议。", "初中", "社交"],
    ["a couple of", "几个；两个左右", "口语", "非正式，= a few", "I'll be back in a couple of minutes.", "我几分钟就回来。", "初中", "数量"],
    ["a bunch of", "一堆；许多", "口语", "非正式", "We have a bunch of things to do today.", "我们今天有一堆事要做。", "初中", "数量"],
    ["loads of", "许多；大量", "口语", "= lots of", "There are loads of tourists here.", "这儿游客很多。", "初中", "数量"],
    ["tons of", "很多；大量", "口语", "非正式", "He has tons of friends.", "他朋友很多。", "初中", "数量"],
    ["a bit of a", "有点……（后接名词）", "口语", "a bit of a + 可数名词", "It's a bit of a problem.", "这有点麻烦。", "高中", "程度"],
    ["quite a few", "相当多；不少", "口语", "= many", "We invited quite a few friends.", "我们邀请了不少朋友。", "高中", "数量"],
    ["kind of", "有点；稍微", "口语", "非正式，后接形容词/副词", "I'm kind of tired today.", "我今天有点累。", "高中", "程度"],
    ["sort of", "有点；算是", "口语", "同 kind of，非正式", "I sort of understand what you mean.", "我有点明白你的意思。", "高中", "程度"],
    ["way too", "太……了；过分", "口语", "非正式强调", "This bag is way too heavy.", "这个包太重了。", "高中", "程度"],
    ["for what it's worth", "不管这话有没有用；姑且一说", "习语", "非正式表达自己意见", "For what it's worth, I think you did fine.", "不管有没有用，我觉得你做得不错。", "拓展", "评价"],
    ["speaking of", "说到……", "口语", "转换话题", "Speaking of food, I'm really hungry.", "说到吃的，我真的饿了。", "高中", "社交"],
    ["never mind", "没关系；算了", "口语", "答复或劝人", "Never mind, we can try again.", "没关系，我们可以再试试。", "初中", "社交"],
    ["no wonder", "难怪；怪不得", "口语", "no wonder + 句子", "No wonder you're tired—you didn't sleep.", "难怪你累——你没睡觉。", "初中", "评价"],
    ["what a shame", "真可惜；太遗憾了", "口语", "= what a pity", "What a shame you can't come.", "太可惜了，你不能来。", "初中", "评价"],
    ["I can't believe my eyes", "我简直不敢相信自己的眼睛", "口语", "表示惊讶", "I can't believe my eyes—he's here!", "我简直不敢相信自己的眼睛——他在这儿！", "高中", "评价"],
]

# 俚语与口语的语域说明（供页面说明与筛选）
SLANG_NOTE = [
    ["口语", "日常对话常用，正式作文里也能偶尔用，但要看语境"],
    ["俚语", "非常随意、偏年轻人的说法；**不要写进中考 / 高考作文等正式书面语**，否则被判「语域不当」"],
    ["习语", "固定的习惯说法，字面意思 ≠ 实际意思（如 break a leg 不是摔断腿）"],
]

# 词汇页 / 词条页的提醒文案
SLANG_REMIND = '口语 / 俚语类标注为「非正式」：**用于看懂影视、外刊与日常对话**；写作时（尤其考试作文）请用书面语替代。'
