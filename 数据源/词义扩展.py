# -*- coding: utf-8 -*-
"""一词多义 · 扩展（v0.9）：把 152 词扩到 420+ 词

与 `词义.py` 同结构：{ 单词: [[词性, 中文义项, 英文例句, 中文翻译, 学段], ...] }
由 `词义.py` 末尾 `SENSES.update(MORE_SENSES)` 并入；单词必须都在分级词库中（检查.py 会核对）。
"""

MORE_SENSES = {
    # ---------------- A ----------------
    "able": [
        ["adj.", "能够的；有能力的（be able to do）", "She is able to swim across the river.", "她能够游过这条河。", "小学"],
        ["adj.", "能干的；有才能的", "He is an able young engineer.", "他是一位能干的年轻工程师。", "高中"],
    ],
    "absent": [
        ["adj.", "缺席的；不在场的", "Tom was absent from school yesterday.", "汤姆昨天没来上学。", "初中"],
        ["adj.", "心不在焉的", "He looked at me with an absent smile.", "他心不在焉地朝我笑了笑。", "高中"],
        ["adj.", "缺乏的；不存在的", "Water is absent in this dry area.", "这片干旱地区缺水。", "高中"],
    ],
    "act": [
        ["v.", "行动；做事", "We must act at once.", "我们必须立即行动。", "初中"],
        ["v.", "表演；扮演", "She acted the part of a queen in the play.", "她在剧中扮演女王。", "初中"],
        ["n.", "行为；举动", "Helping others is a kind act.", "帮助别人是一种善举。", "初中"],
        ["v.", "起作用；举止", "The medicine acts quickly on the pain.", "这种药对疼痛起效很快。", "高中"],
    ],
    "add": [
        ["v.", "添加；增加", "Add some sugar to the tea.", "往茶里加些糖。", "小学"],
        ["v.", "补充说；又说", "She added that she would come back soon.", "她补充说她很快就会回来。", "初中"],
        ["v.", "把……相加", "Add these numbers together, please.", "请把这些数字加起来。", "初中"],
    ],
    "afraid": [
        ["adj.", "害怕的；恐惧的", "The little girl is afraid of dogs.", "小女孩怕狗。", "小学"],
        ["adj.", "担心的；恐怕（表示委婉）", "I am afraid he is not at home.", "恐怕他不在家。", "初中"],
        ["adj.", "不敢的（be afraid to do）", "He was afraid to tell the truth.", "他不敢说实话。", "初中"],
    ],
    "agree": [
        ["v.", "同意；赞成", "I agree with you on this point.", "在这点上我同意你。", "初中"],
        ["v.", "商定；约定", "They agreed on a date for the meeting.", "他们商定了会议的日期。", "初中"],
        ["v.", "一致；相符", "His words do not agree with his actions.", "他言行不一致。", "高中"],
        ["v.", "（食物、气候）适合", "The climate does not agree with me.", "这气候对我不合适。", "拓展"],
    ],
    "allow": [
        ["v.", "允许；准许", "My parents allow me to watch TV at weekends.", "我父母允许我周末看电视。", "初中"],
        ["v.", "允许进入；准许通行", "Smoking is not allowed here.", "这里不准吸烟。", "初中"],
        ["v.", "留出（时间、金钱）", "Allow an hour for the trip.", "路上留出一个小时。", "高中"],
    ],
    "alone": [
        ["adj.", "独自的；单独的", "She lives alone in a small flat.", "她独自住在一间小公寓里。", "初中"],
        ["adv.", "单独地；独自地", "He went home alone.", "他独自回家了。", "小学"],
        ["adj.", "只有……（后接名词）", "Money alone cannot make you happy.", "只有钱并不能使你幸福。", "高中"],
    ],
    "angry": [
        ["adj.", "生气的；愤怒的", "My father was angry with me.", "我父亲生我的气了。", "小学"],
        ["adj.", "（天气）狂风暴雨的", "The angry sea threw the boat about.", "狂怒的大海把小船抛来抛去。", "高中"],
    ],
    "answer": [
        ["n.", "回答；答复", "I am still waiting for your answer.", "我还在等你的答复。", "小学"],
        ["v.", "回答；答复", "Please answer my question.", "请回答我的问题。", "小学"],
        ["v.", "（电话）接；应门", "Who answered the phone?", "是谁接的电话？", "初中"],
        ["n.", "答案；解决办法", "The answer to the problem is quite simple.", "这个问题的答案很简单。", "初中"],
    ],
    "appear": [
        ["v.", "出现；显露", "A rainbow appeared in the sky.", "天空中出现了一道彩虹。", "初中"],
        ["v.", "显得；好像", "She appears to be very tired.", "她显得很累。", "初中"],
        ["v.", "（公开）露面；出演", "The singer appeared on TV last night.", "那位歌手昨晚在电视上露面了。", "高中"],
    ],
    "arrive": [
        ["v.", "到达；抵达", "We arrived at the station at eight.", "我们八点到达车站。", "小学"],
        ["v.", "（时间、事物）来临", "The day of the sports meeting arrived at last.", "运动会的日子终于到了。", "初中"],
        ["v.", "（婴儿）出生", "The baby arrived at midnight.", "婴儿半夜出生了。", "高中"],
    ],
    "ask": [
        ["v.", "问；询问", "May I ask you a question?", "我可以问你一个问题吗？", "小学"],
        ["v.", "请求；要求", "She asked me to help her with the bag.", "她请我帮她拿包。", "初中"],
        ["v.", "邀请", "He asked me to dinner at his house.", "他邀请我去他家吃饭。", "初中"],
        ["v.", "要价；索取", "The shop asked ten yuan for the book.", "这本书商店要价十元。", "高中"],
    ],
    "asleep": [
        ["adj.", "睡着的；熟睡的", "The baby is asleep now.", "宝宝现在睡着了。", "小学"],
        ["adj.", "（手脚）麻木的", "My foot is asleep after sitting so long.", "坐久了我的脚麻了。", "高中"],
    ],
    "available": [
        ["adj.", "可获得的；可用的", "Tickets are available at the gate.", "门口有票出售。", "高中"],
        ["adj.", "（人）有空的；可会见的", "The doctor is available this afternoon.", "医生今天下午有空。", "高中"],
        ["adj.", "（物）可购得的；有现货的", "This book is available in all bookshops.", "这本书各书店都有售。", "高中"],
    ],
    "awake": [
        ["adj.", "醒着的", "He was still awake at midnight.", "半夜他还醒着。", "初中"],
        ["v.", "醒来；唤醒", "I awake at six every morning.", "我每天早上六点醒来。", "初中"],
        ["adj.", "警觉的；清醒的", "She is fully awake to the danger.", "她十分清楚危险的存在。", "高中"],
    ],
    "aware": [
        ["adj.", "意识到的；知道的（be aware of）", "We should be aware of the problem.", "我们应该意识到这个问题。", "初中"],
        ["adj.", "有意识的；有知觉的", "The patient was aware of everything around him.", "病人对周围的一切都有知觉。", "高中"],
        ["adj.", "见闻广的；了解情况的", "She is aware of the latest news.", "她了解最新消息。", "高中"],
    ],
    # ---------------- B ----------------
    "bad": [
        ["adj.", "坏的；不好的", "The weather is bad today.", "今天天气不好。", "小学"],
        ["adj.", "有害的；不利的", "Smoking is bad for your health.", "吸烟有害健康。", "初中"],
        ["adj.", "严重的；厉害的", "He has a bad cold.", "他得了重感冒。", "初中"],
        ["adj.", "（食物）变质的", "The milk has gone bad.", "牛奶变坏了。", "初中"],
    ],
    "beat": [
        ["v.", "敲打；击打", "He beat the drum loudly.", "他大声地敲鼓。", "初中"],
        ["v.", "打败；战胜", "Our team beat theirs by three goals.", "我们队以三球战胜了他们队。", "初中"],
        ["v.", "（心脏）跳动", "My heart was beating fast.", "我的心跳得很快。", "初中"],
        ["n.", "（音乐）节拍；拍子", "The song has a strong beat.", "这首歌节拍很强。", "高中"],
    ],
    "become": [
        ["v.", "变成；成为", "She wants to become a teacher.", "她想成为一名教师。", "小学"],
        ["v.", "（天气）变；逐渐变得", "It became colder and colder.", "天越来越冷了。", "初中"],
        ["v.", "（衣物等）合适；相配", "This dress becomes you very well.", "这条裙子你穿很合适。", "高中"],
    ],
    "begin": [
        ["v.", "开始；着手", "The class begins at eight o'clock.", "八点开始上课。", "小学"],
        ["v.", "（从……）开始；起于", "The river begins in the mountains.", "这条河发源于群山。", "初中"],
        ["v.", "开始说话；开头", "She began with a short story.", "她以一个短故事开头。", "初中"],
    ],
    "believe": [
        ["v.", "相信；认为", "I believe he is telling the truth.", "我相信他说的是实话。", "初中"],
        ["v.", "信任；信赖", "You can believe her.", "你可以信任她。", "初中"],
        ["v.", "（believe in）信仰；信任", "He believes in himself.", "他相信自己。", "初中"],
    ],
    "belong": [
        ["v.", "属于（belong to）", "This book belongs to me.", "这本书是我的。", "初中"],
        ["v.", "应在（某处）；适合在", "The cups belong in the cupboard.", "杯子应放在橱柜里。", "高中"],
        ["v.", "是……的成员", "She belongs to the school music club.", "她是学校音乐俱乐部的成员。", "初中"],
    ],
    "bend": [
        ["v.", "（使）弯曲；屈身", "Bend your knees when you lift the box.", "搬箱子时请屈膝。", "初中"],
        ["v.", "（路、河）弯曲；拐弯", "The road bends to the left ahead.", "前面的路向左拐。", "初中"],
        ["n.", "弯；拐弯处", "There is a sharp bend in the road.", "路上有一个急转弯。", "高中"],
    ],
    "blow": [
        ["v.", "吹；刮", "The wind is blowing hard.", "风刮得很大。", "小学"],
        ["v.", "吹气；吹奏", "Blow out the candles on the cake.", "把蛋糕上的蜡烛吹灭。", "小学"],
        ["n.", "打击；不幸", "His failure was a heavy blow to him.", "他的失败对他是一个沉重的打击。", "高中"],
    ],
    "bright": [
        ["adj.", "明亮的；发光的", "The room is bright and clean.", "房间明亮又干净。", "小学"],
        ["adj.", "（颜色）鲜艳的", "She is wearing a bright red coat.", "她穿着一件鲜红的外套。", "初中"],
        ["adj.", "聪明的；伶俐的", "He is a bright boy and learns quickly.", "他是个聪明的男孩，学得很快。", "初中"],
        ["adj.", "（前途）光明的", "The future of the city looks bright.", "这座城市的前途看起来很光明。", "高中"],
    ],
    "bring": [
        ["v.", "带来；拿来", "Please bring me a glass of water.", "请给我拿一杯水来。", "小学"],
        ["v.", "导致；带来（结果）", "The rain brought a good harvest.", "这场雨带来了好收成。", "初中"],
        ["v.", "使处于某种状态", "The news brought him great joy.", "这消息给他带来了极大的快乐。", "初中"],
    ],
    "build": [
        ["v.", "建造；修建", "They built a new bridge last year.", "他们去年建了一座新桥。", "小学"],
        ["v.", "建立；创立", "He built a business from nothing.", "他白手起家创办了一家企业。", "初中"],
        ["v.", "增强；培养", "Reading helps build your vocabulary.", "阅读有助于扩大你的词汇量。", "高中"],
    ],
    "burn": [
        ["v.", "燃烧；烧着", "The wood is burning in the fire.", "木头在火中燃烧。", "初中"],
        ["v.", "烧伤；烫伤", "Be careful not to burn your hand.", "小心别烫着手。", "初中"],
        ["v.", "（使）晒黑；晒伤", "She was badly burnt by the sun.", "她被太阳晒伤了。", "高中"],
        ["n.", "烧伤；灼伤", "He has a burn on his arm.", "他胳膊上有一处烧伤。", "高中"],
    ],
    "busy": [
        ["adj.", "忙的；忙碌的", "My mother is busy in the kitchen.", "我妈妈在厨房里忙着。", "小学"],
        ["adj.", "（电话）占线的", "Sorry, the line is busy.", "对不起，电话占线。", "初中"],
        ["adj.", "繁忙的；热闹的", "This is a busy street.", "这是一条繁忙的街道。", "初中"],
        ["adj.", "（be busy doing）忙于做", "She is busy preparing for the exam.", "她正忙于准备考试。", "初中"],
    ],
    "buy": [
        ["v.", "买；购买", "I want to buy a new pen.", "我想买一支新钢笔。", "小学"],
        ["v.", "（buy sb sth）给某人买", "My father bought me a bike.", "我父亲给我买了一辆自行车。", "小学"],
        ["v.", "相信；接受（口语）", "I don't buy his story.", "我不相信他的话。", "拓展"],
    ],
    # ---------------- C ----------------
    "calm": [
        ["adj.", "平静的；镇静的", "Please keep calm in face of danger.", "面对危险请保持镇静。", "初中"],
        ["adj.", "（天气、海面）平静的", "The sea was calm after the storm.", "暴风雨过后海面平静了。", "初中"],
        ["v.", "使平静；使镇定", "She calmed the crying child.", "她使哭闹的孩子平静下来。", "高中"],
    ],
    "careful": [
        ["adj.", "仔细的；小心的", "Be careful when you cross the road.", "过马路时要小心。", "小学"],
        ["adj.", "（be careful with/about）注意……", "Be careful with the glass.", "小心拿玻璃杯。", "初中"],
        ["adj.", "谨慎的；周密的", "He made a careful plan for the trip.", "他为旅行制定了周密的计划。", "初中"],
    ],
    "carry": [
        ["v.", "拿；搬；扛", "He is carrying a heavy box.", "他正搬着一个重箱子。", "小学"],
        ["v.", "携带；带着", "I never carry much money with me.", "我身上从不带很多钱。", "初中"],
        ["v.", "运送；输送", "The pipes carry water to the town.", "这些管道把水输送到镇上。", "初中"],
        ["v.", "（carry on）继续", "They carried on working after lunch.", "午饭后他们继续工作。", "初中"],
    ],
    "catch": [
        ["v.", "接住；抓住", "Catch the ball!", "接球！", "小学"],
        ["v.", "赶上；赶上（车）", "Hurry up, or we will not catch the bus.", "快点，不然我们赶不上车了。", "初中"],
        ["v.", "患上（疾病）", "He caught a cold yesterday.", "他昨天感冒了。", "初中"],
        ["v.", "听清；理解", "Did you catch what he said?", "你听清他说的话了吗？", "高中"],
    ],
    "certain": [
        ["adj.", "确定的；无疑的", "I am certain that he will come.", "我确信他会来。", "初中"],
        ["adj.", "某个；某些", "A certain Mr. Li called you.", "有位李先生给你打过电话。", "高中"],
        ["adj.", "（be certain to do）一定会", "She is certain to win the game.", "她一定会赢得比赛。", "初中"],
    ],
    "cheap": [
        ["adj.", "便宜的；廉价的", "The apples are cheap today.", "今天的苹果很便宜。", "小学"],
        ["adj.", "劣质的；低级的", "The toy broke soon; it was cheap.", "玩具很快就坏了，质量很差。", "高中"],
        ["adj.", "（口语）小气的；吝啬的", "Don't be so cheap.", "别这么小气。", "拓展"],
    ],
    "choose": [
        ["v.", "选择；挑选", "Choose the answer you think is right.", "选出你认为正确的答案。", "初中"],
        ["v.", "决定；宁愿", "She chose to stay at home.", "她决定待在家里。", "初中"],
        ["v.", "（choose from）从……中挑选", "You may choose from these books.", "你可以从这些书中挑选。", "初中"],
    ],
    "clever": [
        ["adj.", "聪明的；机灵的", "The clever boy worked out the problem.", "那个聪明的男孩解出了这道题。", "小学"],
        ["adj.", "巧妙的；精巧的", "That is a clever idea.", "那是个巧妙的主意。", "初中"],
        ["adj.", "灵巧的；熟练的", "She is clever with her hands.", "她手很巧。", "初中"],
    ],
    "climb": [
        ["v.", "爬；攀登", "They climbed the hill to watch the sunrise.", "他们爬上山去看日出。", "小学"],
        ["v.", "（价格、数量）上升", "Prices are climbing these days.", "这些天物价在上涨。", "高中"],
        ["v.", "（植物）攀附向上生长", "The roses climbed up the wall.", "玫瑰攀上了墙。", "初中"],
    ],
    "collect": [
        ["v.", "收集；搜集", "He likes to collect stamps.", "他喜欢集邮。", "小学"],
        ["v.", "领取；接走", "I will collect my son from school.", "我去学校接儿子。", "初中"],
        ["v.", "聚集；集合", "A crowd collected in the square.", "一群人聚集在广场上。", "高中"],
    ],
    "come": [
        ["v.", "来；来到", "Come here, please.", "请到这儿来。", "小学"],
        ["v.", "到达；抵达", "The train came into the station.", "火车进站了。", "小学"],
        ["v.", "出现；发生", "How did this come about?", "这是怎么发生的？", "初中"],
        ["v.", "变成；成为", "His dream came true.", "他的梦想实现了。", "初中"],
        ["v.", "（come from）来自", "She comes from a small village.", "她来自一个小村庄。", "小学"],
    ],
    "common": [
        ["adj.", "常见的；普遍的", "This is a common mistake.", "这是一个常见的错误。", "初中"],
        ["adj.", "共同的；共有的", "We have a common goal.", "我们有一个共同的目标。", "初中"],
        ["adj.", "普通的；平凡的", "He is just a common worker.", "他只是一个普通工人。", "初中"],
        ["adj.", "（in common）共有；相同", "They have much in common.", "他们有许多共同点。", "初中"],
    ],
    "compare": [
        ["v.", "比较；对比", "Compare your answers with mine.", "把你的答案和我的比较一下。", "初中"],
        ["v.", "（compare ... to）把……比作", "People often compare life to a journey.", "人们常把人生比作一场旅行。", "初中"],
        ["v.", "（compare with）与……相比", "Compared with last year, the price is higher.", "与去年相比，价格更高了。", "高中"],
    ],
    "complete": [
        ["adj.", "完整的；全部的", "The report is not complete yet.", "报告还不完整。", "初中"],
        ["v.", "完成；结束", "She completed the work on time.", "她按时完成了工作。", "初中"],
        ["adj.", "完全的；彻底的", "The meeting was a complete success.", "会议取得了圆满成功。", "高中"],
    ],
    "control": [
        ["v.", "控制；支配", "He could not control his anger.", "他控制不住自己的怒气。", "初中"],
        ["n.", "控制；管理", "The fire is now under control.", "火势现在得到了控制。", "初中"],
        ["v.", "抑制；克制", "She controlled her tears and smiled.", "她忍住眼泪笑了笑。", "高中"],
        ["n.", "（in control of）掌管", "He is in control of the company.", "他掌管着这家公司。", "高中"],
    ],
    "cost": [
        ["v.", "花费（金钱）", "The book cost me ten yuan.", "这本书花了我十元钱。", "初中"],
        ["n.", "费用；成本", "The cost of the trip is too high.", "这次旅行的费用太高了。", "初中"],
        ["v.", "使付出（代价）", "Careless driving cost him his life.", "粗心驾驶使他付出了生命的代价。", "高中"],
        ["n.", "（at all costs）不惜任何代价", "We must finish it at all costs.", "我们不惜一切代价也要完成它。", "高中"],
    ],
    "cry": [
        ["v.", "哭；哭泣", "The baby cried all night.", "婴儿哭了一整夜。", "小学"],
        ["v.", "喊叫；大叫", "He cried for help.", "他大声呼救。", "初中"],
        ["n.", "哭声；叫喊", "We heard a cry from the next room.", "我们听到隔壁传来一声叫喊。", "初中"],
    ],
    "cut": [
        ["v.", "切；割；剪", "Cut the cake into four pieces.", "把蛋糕切成四块。", "小学"],
        ["v.", "削减；减少", "They cut the price by half.", "他们把价格降了一半。", "高中"],
        ["n.", "伤口；切口", "He has a deep cut on his hand.", "他手上有一道很深的伤口。", "初中"],
        ["v.", "（cut off）切断；中断", "The water was cut off for two hours.", "停水两小时。", "高中"],
    ],
    # ---------------- D ----------------
    "dance": [
        ["v.", "跳舞；舞蹈", "They danced happily at the party.", "他们在聚会上快乐地跳舞。", "小学"],
        ["n.", "舞蹈；舞会", "Will you dance with me?", "你愿意和我跳支舞吗？", "初中"],
        ["v.", "（树叶、影子）飘动", "The leaves danced in the wind.", "树叶在风中摇曳。", "高中"],
    ],
    "deal": [
        ["v.", "处理；应付（deal with）", "How do you deal with stress?", "你如何应对压力？", "初中"],
        ["n.", "交易；协议", "They made a deal with the company.", "他们与那家公司达成了一笔交易。", "高中"],
        ["n.", "（a great deal）大量；许多", "He has a great deal of work to do.", "他有大量工作要做。", "高中"],
    ],
    "dear": [
        ["adj.", "亲爱的；敬爱的", "Dear Mum, thank you for your letter.", "亲爱的妈妈，谢谢您的来信。", "小学"],
        ["adj.", "昂贵的；贵的", "The bike is too dear for me.", "这辆自行车对我来说太贵了。", "初中"],
        ["n.", "亲爱的人；宝贝", "Come here, my dear.", "过来，亲爱的。", "初中"],
    ],
    "deep": [
        ["adj.", "深的；纵深的", "The river is very deep here.", "这里的河水很深。", "小学"],
        ["adv.", "深深地；在深处", "They dug deep into the ground.", "他们向地下深挖。", "初中"],
        ["adj.", "（颜色）深的；（声音）低沉的", "She has a deep voice.", "她的声音低沉。", "初中"],
        ["adj.", "深刻的；深切的", "He left a deep impression on us.", "他给我们留下了深刻的印象。", "高中"],
    ],
    "depend": [
        ["v.", "依靠；依赖（depend on）", "Children depend on their parents.", "孩子依赖父母。", "初中"],
        ["v.", "取决于；视……而定", "Whether we go depends on the weather.", "我们去不去要看天气。", "初中"],
        ["v.", "（depend on sb to do）指望", "You can depend on him to help.", "你可以指望他帮忙。", "高中"],
    ],
    "develop": [
        ["v.", "发展；发育", "The city has developed quickly.", "这座城市发展很快。", "初中"],
        ["v.", "开发；研制", "They developed a new kind of medicine.", "他们研制出一种新药。", "初中"],
        ["v.", "养成（习惯）；培养（兴趣）", "He developed an interest in science.", "他对科学产生了兴趣。", "高中"],
        ["v.", "冲洗（胶片）", "Could you develop these photos for me?", "你能帮我冲洗这些照片吗？", "高中"],
    ],
    "die": [
        ["v.", "死；死亡", "His dog died last winter.", "他的狗去年冬天死了。", "小学"],
        ["v.", "（植物）枯萎；（机器）停转", "The flowers died for lack of water.", "花儿因缺水枯死了。", "初中"],
        ["v.", "（die away）渐弱；消失", "The music died away.", "音乐渐渐消失了。", "高中"],
    ],
    "different": [
        ["adj.", "不同的；有差异的", "We are in different classes.", "我们在不同的班级。", "小学"],
        ["adj.", "各种各样的；各不相同的", "The shop sells different kinds of fruit.", "这家商店卖各种水果。", "初中"],
        ["adj.", "（be different from）与……不同", "His answer is different from mine.", "他的答案和我的不同。", "初中"],
    ],
    "difficult": [
        ["adj.", "困难的；难懂的", "This question is too difficult.", "这个问题太难了。", "小学"],
        ["adj.", "难对付的；难相处的", "He can be a difficult child.", "他有时是个难管的孩子。", "高中"],
        ["adj.", "（It is difficult to do）做……很难", "It is difficult to say who will win.", "很难说谁会赢。", "初中"],
    ],
    "discover": [
        ["v.", "发现；找到", "Columbus discovered America in 1492.", "哥伦布于 1492 年发现了美洲。", "初中"],
        ["v.", "发觉；了解到", "She discovered that she had lost her keys.", "她发现钥匙丢了。", "初中"],
        ["v.", "（第一次）发现；发掘", "Scientists discovered a new plant in the forest.", "科学家在森林里发现了一种新植物。", "高中"],
    ],
    "discuss": [
        ["v.", "讨论；商量", "Let us discuss the plan together.", "我们一起讨论一下这个计划吧。", "初中"],
        ["v.", "论述；详述", "The book discusses the history of the city.", "这本书论述了这座城市的历史。", "高中"],
        ["v.", "（discuss with sb）与某人商量", "I need to discuss it with my parents.", "我需要和父母商量一下。", "初中"],
    ],
    "draw": [
        ["v.", "画；绘制", "The boy is drawing a picture of his dog.", "男孩正在画他的狗。", "小学"],
        ["v.", "拉；拖", "The horse is drawing a heavy cart.", "马拉着沉重的车。", "初中"],
        ["v.", "吸引；引起", "The show drew a large audience.", "这场演出吸引了大批观众。", "高中"],
        ["v.", "（draw near）临近；靠近", "The exam is drawing near.", "考试临近了。", "高中"],
    ],
    "dream": [
        ["n.", "梦；睡梦", "I had a strange dream last night.", "我昨晚做了一个奇怪的梦。", "小学"],
        ["n.", "梦想；理想", "Her dream is to become a doctor.", "她的梦想是成为一名医生。", "初中"],
        ["v.", "做梦；梦想", "He dreams of travelling around the world.", "他梦想环游世界。", "初中"],
    ],
    "dress": [
        ["n.", "连衣裙；女服", "She is wearing a red dress.", "她穿着一条红裙子。", "小学"],
        ["v.", "给……穿衣", "She dressed the baby quickly.", "她很快给宝宝穿好了衣服。", "初中"],
        ["v.", "（dress up）装扮；穿上盛装", "They dressed up for the party.", "他们为聚会精心打扮。", "初中"],
        ["v.", "（be dressed in）穿着", "He was dressed in a black suit.", "他穿着一套黑西装。", "初中"],
    ],
    "drink": [
        ["v.", "喝；饮", "Drink more water every day.", "每天多喝水。", "小学"],
        ["n.", "饮料；酒", "Would you like a cold drink?", "你想喝杯冷饮吗？", "小学"],
        ["v.", "喝酒；酗酒", "He does not drink or smoke.", "他不喝酒也不吸烟。", "初中"],
    ],
    # ---------------- E ----------------
    "early": [
        ["adj.", "早的；早期的", "We had an early breakfast today.", "我们今天吃了早饭。", "小学"],
        ["adv.", "早；提早", "He gets up early every morning.", "他每天早上起得很早。", "小学"],
        ["adj.", "（时间）初期的；早年的", "The early bird catches the worm.", "早起的鸟儿有虫吃。", "初中"],
    ],
    "easy": [
        ["adj.", "容易的；不费力的", "The test was easy for us.", "这次考试对我们来说很容易。", "小学"],
        ["adj.", "安逸的；舒适的", "He lives an easy life in the country.", "他在乡下过着安逸的生活。", "高中"],
        ["adj.", "（take it easy）别紧张；放轻松", "Take it easy and you will do well.", "别紧张，你会考好的。", "初中"],
    ],
    "end": [
        ["n.", "末尾；结束", "The end of the film was very moving.", "电影的结尾非常感人。", "小学"],
        ["v.", "结束；终止", "The meeting ended at five.", "会议五点结束。", "初中"],
        ["n.", "目的；目标", "He will do anything to achieve his end.", "为达到目的他什么都干得出来。", "高中"],
        ["v.", "（end up）最终成为", "He ended up as a teacher.", "他最终成了一名教师。", "高中"],
    ],
    "enough": [
        ["adj.", "足够的；充足的", "We have enough time to finish the work.", "我们有足够的时间完成工作。", "小学"],
        ["adv.", "足够地；充分地", "The room is big enough for four people.", "这个房间住四个人够大了。", "小学"],
        ["pron.", "足够；充分", "I have had enough, thank you.", "我吃够了，谢谢。", "初中"],
    ],
    "enter": [
        ["v.", "进入；走进", "Knock before you enter the office.", "进办公室前先敲门。", "小学"],
        ["v.", "参加；报名参加", "She entered the singing competition.", "她报名参加了歌唱比赛。", "初中"],
        ["v.", "输入（信息）", "Please enter your name and password.", "请输入你的姓名和密码。", "初中"],
    ],
    "expect": [
        ["v.", "预料；预期", "We expect rain this afternoon.", "我们预计今天下午有雨。", "初中"],
        ["v.", "等待；期待", "I am expecting a letter from my friend.", "我在等朋友的来信。", "初中"],
        ["v.", "（expect sb to do）期望某人做", "The teacher expects us to work hard.", "老师期望我们努力学习。", "初中"],
    ],
    "explain": [
        ["v.", "解释；说明", "Can you explain this word to me?", "你能给我解释一下这个词吗？", "初中"],
        ["v.", "阐明；讲解", "The teacher explained how the machine works.", "老师讲解了这台机器的工作原理。", "初中"],
        ["v.", "为……辩解；说明理由", "He tried to explain his absence.", "他试图说明缺席的理由。", "高中"],
    ],
    "express": [
        ["v.", "表达；表示", "She could not express her feelings in words.", "她无法用言语表达自己的感情。", "初中"],
        ["n.", "快车；特快专递", "We took the express to Beijing.", "我们乘快车去了北京。", "高中"],
        ["adj.", "快速的；特快的", "This is an express train.", "这是一列特快列车。", "高中"],
    ],
    # ---------------- F ----------------
    "fail": [
        ["v.", "失败；不及格", "He failed the maths exam.", "他数学考试不及格。", "初中"],
        ["v.", "未能做到（fail to do）", "She failed to keep her promise.", "她未能信守诺言。", "初中"],
        ["v.", "（机器）失灵；（健康）衰退", "The brakes failed and the car crashed.", "刹车失灵，车撞了。", "高中"],
    ],
    "fast": [
        ["adj.", "快的；迅速的", "He is a fast runner.", "他跑得很快。", "小学"],
        ["adv.", "快地；迅速地", "Don't walk so fast.", "别走那么快。", "小学"],
        ["adv.", "（sleep）熟睡；酣睡", "The baby fell fast asleep.", "宝宝很快睡熟了。", "初中"],
        ["v.", "禁食；斋戒", "Some people fast for a day to keep healthy.", "有些人禁食一天以保持健康。", "拓展"],
    ],
    "feel": [
        ["v.", "感觉；觉得", "I feel much better today.", "我今天感觉好多了。", "小学"],
        ["v.", "触摸；摸", "Feel the cloth and tell me how it feels.", "摸摸这块布，告诉我感觉如何。", "小学"],
        ["v.", "（feel like）想要", "I feel like eating an ice cream.", "我想吃个冰淇淋。", "初中"],
        ["v.", "（feel one's way）摸索着走", "He felt his way to the door in the dark.", "他在黑暗中摸索着走到门口。", "高中"],
    ],
    "fill": [
        ["v.", "装满；填满", "Fill the glass with water.", "把杯子装满水。", "小学"],
        ["v.", "填写（表格）", "Fill in the form, please.", "请填写这张表格。", "初中"],
        ["v.", "充满；弥漫", "The room filled with laughter.", "房间里充满了笑声。", "初中"],
        ["v.", "（fill in for）临时顶替", "She filled in for the sick teacher.", "她临时顶替生病的老师。", "高中"],
    ],
    "find": [
        ["v.", "找到；发现", "I can't find my keys.", "我找不到钥匙了。", "小学"],
        ["v.", "发现；发觉", "I find the story very interesting.", "我觉得这个故事很有意思。", "初中"],
        ["v.", "（find out）查明；弄清", "Please find out when the train leaves.", "请查一下火车什么时候开。", "初中"],
        ["v.", "（find oneself）发觉自己处于", "He found himself alone in the dark room.", "他发觉自己独自待在黑屋子里。", "高中"],
    ],
    "finish": [
        ["v.", "完成；结束", "Have you finished your homework?", "你做完作业了吗？", "小学"],
        ["n.", "（the finish）终点；结束", "The runners raced to the finish.", "赛跑者向终点冲去。", "高中"],
        ["v.", "（finish off）吃完；喝完", "He finished off the rest of the cake.", "他把剩下的蛋糕吃完了。", "初中"],
    ],
    "fix": [
        ["v.", "修理；修补", "My father fixed my bike.", "我父亲修好了我的自行车。", "初中"],
        ["v.", "固定；安装", "Fix the shelf to the wall.", "把架子固定在墙上。", "初中"],
        ["v.", "确定；决定", "Let us fix a date for the meeting.", "我们把开会日期定下来吧。", "高中"],
    ],
    "follow": [
        ["v.", "跟随；跟着", "Follow me, please.", "请跟我来。", "小学"],
        ["v.", "遵循；听从", "We should follow the school rules.", "我们应该遵守校规。", "初中"],
        ["v.", "理解；明白", "I could not follow what he said.", "我没听懂他说的话。", "高中"],
        ["v.", "（follow up）跟进；追查", "The doctor will follow up on her case.", "医生会跟进她的病情。", "高中"],
    ],
    "forget": [
        ["v.", "忘记；遗忘", "Don't forget your keys.", "别忘了带钥匙。", "小学"],
        ["v.", "忘记做（forget to do）", "I forgot to lock the door.", "我忘了锁门。", "初中"],
        ["v.", "忘记做过（forget doing）", "I will never forget meeting you.", "我永远不会忘记见过你。", "初中"],
    ],
    "form": [
        ["n.", "形式；形状", "Water has three forms: ice, water and steam.", "水有三种形态：冰、水和水蒸气。", "初中"],
        ["n.", "表格", "Please fill in this form.", "请填写这张表格。", "初中"],
        ["v.", "形成；组成", "The students formed a circle.", "学生们围成了一个圈。", "初中"],
        ["v.", "养成；建立", "He formed the habit of reading early.", "他养成了早读的习惯。", "高中"],
    ],
    "fresh": [
        ["adj.", "新鲜的", "The vegetables are fresh from the garden.", "这些蔬菜是刚从园子里摘的。", "小学"],
        ["adj.", "（空气）清新的", "Let's open the window for some fresh air.", "打开窗户换换新鲜空气吧。", "初中"],
        ["adj.", "（水）淡的；（食物）生的", "Fish live in fresh water.", "鱼生活在淡水里。", "高中"],
        ["adj.", "（人）精神饱满的", "She felt fresh after a good sleep.", "好好睡了一觉后她精神饱满。", "初中"],
    ],
    "friendly": [
        ["adj.", "友好的；友善的", "The people here are very friendly.", "这里的人非常友好。", "小学"],
        ["adj.", "（be friendly to）对……友好", "We should be friendly to animals.", "我们应该善待动物。", "初中"],
        ["adj.", "（friendly to）对……有利的；适宜……的", "This method is friendly to the environment.", "这种方法对环境有益。", "高中"],
    ],
    "full": [
        ["adj.", "满的；充满的", "The glass is full of water.", "杯子里装满了水。", "小学"],
        ["adj.", "吃饱了的", "No more rice for me, I am full.", "我不要再添饭了，我吃饱了。", "小学"],
        ["adj.", "完全的；完整的", "Please write down your full name.", "请写下你的全名。", "初中"],
        ["adj.", "（full of）充满……的", "The children are full of energy.", "孩子们精力充沛。", "初中"],
    ],
    # ---------------- G ----------------
    "gather": [
        ["v.", "聚集；集合", "The students gathered in the hall.", "学生们在礼堂集合。", "初中"],
        ["v.", "收集；采集", "They gathered wood for the fire.", "他们拾柴生火。", "初中"],
        ["v.", "推测；猜想", "I gather that he has left.", "我猜想他已经走了。", "高中"],
    ],
    "go": [
        ["v.", "去；走", "I go to school by bike.", "我骑自行车上学。", "小学"],
        ["v.", "变得；变成", "The milk has gone bad.", "牛奶变质了。", "初中"],
        ["v.", "（机器）运转；（事情）进展", "How is your work going?", "你的工作进展如何？", "初中"],
        ["v.", "（go on）继续；（go off）熄灭", "The light went off suddenly.", "灯突然灭了。", "初中"],
        ["n.", "尝试；轮流", "Let me have a go.", "让我试一试。", "初中"],
    ],
    "good": [
        ["adj.", "好的；优良的", "She is a good student.", "她是个好学生。", "小学"],
        ["adj.", "擅长的（be good at）", "He is good at drawing.", "他擅长画画。", "小学"],
        ["adj.", "（食物）好吃的；有益的", "Milk is good for children.", "牛奶对孩子有益。", "小学"],
        ["n.", "好处；利益", "Exercise does you good.", "锻炼对你有好处。", "初中"],
    ],
    "guess": [
        ["v.", "猜；猜测", "Guess what is in the box.", "猜猜盒子里是什么。", "小学"],
        ["n.", "猜测；猜想", "My guess was right.", "我猜对了。", "初中"],
        ["v.", "（I guess）我想；大概（口语）", "I guess you are tired after the trip.", "我想你旅行后一定累了。", "初中"],
    ],
    # ---------------- H ----------------
    "happen": [
        ["v.", "发生", "What happened to you yesterday?", "你昨天怎么了？", "初中"],
        ["v.", "碰巧；恰好（happen to do）", "I happened to meet him in the street.", "我碰巧在街上遇见了他。", "高中"],
        ["v.", "（happen to）发生在……身上", "The accident happened to a young driver.", "事故发生在一位年轻司机身上。", "初中"],
    ],
    "hate": [
        ["v.", "憎恨；讨厌", "I hate getting up early in winter.", "我讨厌冬天早起。", "初中"],
        ["v.", "不喜欢；很不愿意", "She hates to be late for school.", "她很不愿意上学迟到。", "初中"],
        ["n.", "憎恨；厌恶", "There is too much hate in the world.", "世上仇恨太多了。", "高中"],
    ],
    "have": [
        ["v.", "有；拥有", "I have a little brother.", "我有一个弟弟。", "小学"],
        ["v.", "吃；喝", "What do you have for breakfast?", "你早饭吃什么？", "小学"],
        ["v.", "使；让（have sb do）", "I had him clean the room.", "我让他打扫房间。", "初中"],
        ["v.", "患病；经历", "She has a bad cold.", "她得了重感冒。", "初中"],
        ["aux.", "（构成完成时）", "I have finished my homework.", "我已经做完作业了。", "初中"],
    ],
    "hear": [
        ["v.", "听见；听到", "Can you hear me?", "你能听见我说话吗？", "小学"],
        ["v.", "听说；得知", "I hear that they moved to Beijing.", "我听说他们搬到北京了。", "初中"],
        ["v.", "（hear from）收到……的来信", "I have not heard from him for months.", "我几个月没收到他的来信了。", "初中"],
    ],
    "heat": [
        ["n.", "热；热度", "The heat of the sun made us tired.", "太阳的热让我们疲惫。", "初中"],
        ["v.", "加热；使变热", "Please heat the milk for the baby.", "请给宝宝热一下牛奶。", "初中"],
        ["n.", "（the heat）高温天气", "We stayed indoors because of the heat.", "因为高温我们待在室内。", "高中"],
    ],
    "help": [
        ["v.", "帮助；帮忙", "Could you help me carry this box?", "你能帮我搬这个箱子吗？", "小学"],
        ["n.", "帮助；援助", "Thank you for your help.", "谢谢你的帮助。", "小学"],
        ["v.", "（help oneself to）随便吃", "Help yourself to some fruit.", "请随便吃点水果。", "初中"],
        ["v.", "（can't help doing）禁不住", "She could not help laughing.", "她禁不住笑了起来。", "高中"],
    ],
    "hide": [
        ["v.", "躲藏；隐藏", "The cat hid under the bed.", "猫躲到了床下。", "小学"],
        ["v.", "掩盖；隐瞒", "He tried to hide his anger.", "他试图掩饰自己的愤怒。", "初中"],
        ["n.", "（hide and seek）捉迷藏", "The children are playing hide and seek.", "孩子们在玩捉迷藏。", "小学"],
    ],
    "hit": [
        ["v.", "打；击中", "He hit the ball over the net.", "他把球击过网。", "小学"],
        ["n.", "（音乐、电影）风行一时的事物", "The song was a big hit.", "这首歌曾风靡一时。", "高中"],
        ["v.", "（灾难）袭击；打击", "A storm hit the city last night.", "昨晚暴风雨袭击了这座城市。", "高中"],
    ],
    "hope": [
        ["v.", "希望；盼望", "I hope you will come to my party.", "我希望你来参加我的聚会。", "小学"],
        ["n.", "希望；期望", "Never lose hope.", "永远不要失去希望。", "初中"],
        ["v.", "（hope for）期待；希望得到", "We are hoping for good weather.", "我们希望有个好天气。", "初中"],
    ],
    "hurt": [
        ["v.", "受伤；疼痛", "My leg hurts when I walk.", "我走路时腿疼。", "小学"],
        ["v.", "使受伤；伤害", "Be careful not to hurt yourself.", "小心别伤着自己。", "初中"],
        ["v.", "伤害（感情）", "His words hurt her deeply.", "他的话深深伤害了她。", "初中"],
    ],
    # ---------------- I ----------------
    "ill": [
        ["adj.", "生病的；有病的", "He is ill and cannot come to school.", "他病了，不能来上学。", "小学"],
        ["adj.", "坏的；有害的", "Ill news travels fast.", "坏消息传得快。", "高中"],
        ["adv.", "（ill at ease）不自在的", "She felt ill at ease among strangers.", "她在陌生人中间感到不自在。", "高中"],
    ],
    "important": [
        ["adj.", "重要的；重大的", "This is an important meeting.", "这是一次重要的会议。", "小学"],
        ["adj.", "（It is important to do）做……很重要", "It is important to learn English well.", "学好英语很重要。", "初中"],
        ["adj.", "有影响的；有地位的", "He is an important person in the company.", "他是公司里一位有地位的人。", "高中"],
    ],
    "improve": [
        ["v.", "改进；改善", "She improved her English by reading.", "她通过阅读提高了英语水平。", "初中"],
        ["v.", "好转；变得更好", "His health has improved a lot.", "他的健康状况大有好转。", "初中"],
        ["v.", "（improve on）对……作出改进", "The model improved on the old design.", "这个型号改进了旧设计。", "高中"],
    ],
    "include": [
        ["v.", "包括；包含", "The price includes breakfast.", "价格含早餐。", "初中"],
        ["v.", "把……列为一部分", "Please include your phone number in the form.", "请在表格里填上你的电话号码。", "初中"],
        ["v.", "（including）包括……在内", "Ten people came, including two children.", "来了十个人，包括两个孩子。", "初中"],
    ],
    "increase": [
        ["v.", "增加；增长", "The number of students has increased.", "学生人数增加了。", "初中"],
        ["n.", "增加；增长", "There was a sharp increase in prices.", "物价急剧上涨。", "高中"],
        ["v.", "扩大；提高", "They increased the price by ten percent.", "他们把价格提高了百分之十。", "初中"],
    ],
    "introduce": [
        ["v.", "介绍；引见", "Let me introduce my friend to you.", "让我把我的朋友介绍给你。", "初中"],
        ["v.", "引进；引入", "The school introduced a new course.", "学校引进了一门新课程。", "高中"],
        ["v.", "（introduce oneself）自我介绍", "Please introduce yourself briefly.", "请简要介绍一下你自己。", "初中"],
    ],
    "invite": [
        ["v.", "邀请；招待", "She invited me to her birthday party.", "她邀请我参加她的生日聚会。", "初中"],
        ["v.", "招致；引起", "The plan invites trouble.", "这个计划会招来麻烦。", "高中"],
        ["v.", "（invite sb to do）邀请某人做", "They invited us to stay for dinner.", "他们邀请我们留下来吃晚饭。", "初中"],
    ],
    # ---------------- J ----------------
    "join": [
        ["v.", "参加；加入", "He joined the school football team.", "他加入了校足球队。", "初中"],
        ["v.", "连接；联结", "A bridge joins the two islands.", "一座桥连接着两座岛。", "初中"],
        ["v.", "（join in）参加（活动）", "Come and join in the game!", "快来参加游戏吧！", "小学"],
    ],
    "jump": [
        ["v.", "跳；跳跃", "The children jumped over the rope.", "孩子们跳绳。", "小学"],
        ["n.", "跳跃；跳", "He won the long jump.", "他赢得了跳远比赛。", "初中"],
        ["v.", "（数量）猛增；（心跳）猛跳", "Prices jumped last month.", "上个月物价猛涨。", "高中"],
    ],
    # ---------------- K ----------------
    "keep": [
        ["v.", "保持；使保持", "Please keep the room clean.", "请保持房间干净。", "小学"],
        ["v.", "保存；保留", "You can keep the book for a week.", "这本书你可以借一周。", "小学"],
        ["v.", "（keep doing）一直做", "She kept talking on the phone.", "她一直在打电话。", "初中"],
        ["v.", "饲养；供养", "They keep cows on the farm.", "他们在农场养牛。", "初中"],
        ["v.", "（keep on）继续", "Keep on trying and you will succeed.", "继续努力，你会成功的。", "初中"],
    ],
    "kick": [
        ["v.", "踢；踹", "He kicked the ball into the goal.", "他把球踢进了球门。", "小学"],
        ["v.", "（kick off）开球；开始", "The match kicked off at three.", "比赛三点开球。", "初中"],
        ["n.", "踢；踢球", "That was a good kick!", "那一脚踢得好！", "初中"],
    ],
    "kill": [
        ["v.", "杀死；弄死", "The cold weather killed many plants.", "寒冷的天气冻死了许多植物。", "初中"],
        ["v.", "消磨（时间）", "We killed time by playing cards.", "我们打牌消磨时间。", "高中"],
        ["v.", "使停止；扼杀（希望等）", "The bad news killed my hope.", "这坏消息使我的希望破灭了。", "高中"],
    ],
    "knock": [
        ["v.", "敲；敲击", "Someone is knocking at the door.", "有人在敲门。", "小学"],
        ["v.", "碰撞；撞到", "He knocked his head on the shelf.", "他的头撞到了架子上。", "初中"],
        ["n.", "敲击声；敲门声", "There was a knock at the window.", "有人敲了一下窗户。", "初中"],
    ],
    "know": [
        ["v.", "知道；了解", "I don't know his name.", "我不知道他的名字。", "小学"],
        ["v.", "认识；熟悉", "Do you know that girl in red?", "你认识那个穿红衣服的女孩吗？", "小学"],
        ["v.", "（know about）了解；知道……的情况", "He knows a lot about history.", "他很懂历史。", "初中"],
        ["v.", "（be known as）被称为", "He is known as a kind doctor.", "他被称为一位好心的医生。", "高中"],
    ],
    # ---------------- L ----------------
    "land": [
        ["n.", "陆地；土地", "The sailors saw land at last.", "水手们终于看到了陆地。", "初中"],
        ["v.", "（飞机）着陆；登陆", "The plane landed safely.", "飞机安全着陆了。", "初中"],
        ["n.", "国家；国土", "He loves the land where he was born.", "他热爱自己出生的那片国土。", "高中"],
        ["v.", "（land a job）得到（工作）", "She landed a job in a big company.", "她在一家大公司找到了工作。", "高中"],
    ],
    "large": [
        ["adj.", "大的；巨大的", "They live in a large house.", "他们住在一所大房子里。", "小学"],
        ["adj.", "（数量）大量的；众多的", "A large number of people came to the show.", "许多人来看了演出。", "初中"],
        ["adj.", "（at large）在逃；普遍地", "The thief is still at large.", "那个小偷仍逍遥法外。", "拓展"],
    ],
    "last": [
        ["adj.", "最后的；末尾的", "This is the last bus today.", "这是今天最后一班车。", "小学"],
        ["adj.", "上一个的；刚过去的", "I saw him last week.", "我上周见过他。", "小学"],
        ["v.", "持续；维持", "The meeting lasted two hours.", "会议持续了两个小时。", "初中"],
        ["adv.", "最后；上一次", "Who spoke last?", "谁最后发言？", "初中"],
    ],
    "late": [
        ["adj.", "迟到的；晚的", "Don't be late for school.", "上学别迟到。", "小学"],
        ["adv.", "迟；晚", "He came to school late today.", "他今天上学迟到了。", "小学"],
        ["adj.", "（时间）晚的；末期的", "It was late at night.", "夜已经很深了。", "初中"],
        ["adj.", "已故的", "She often talks about her late husband.", "她常谈起已故的丈夫。", "高中"],
    ],
    "laugh": [
        ["v.", "笑；发笑", "The children laughed at the funny story.", "孩子们听了这个有趣的故事笑了起来。", "小学"],
        ["n.", "笑；笑声", "We had a good laugh over the joke.", "这个笑话让我们笑了个痛快。", "初中"],
        ["v.", "（laugh at）嘲笑", "It is not polite to laugh at others.", "嘲笑别人是不礼貌的。", "初中"],
    ],
    "lay": [
        ["v.", "放置；铺放", "She laid the book on the table.", "她把书放在桌上。", "初中"],
        ["v.", "下（蛋）；产（卵）", "The hen laid an egg this morning.", "母鸡今天早上下了一个蛋。", "初中"],
        ["v.", "（lay the table）摆餐具", "Please lay the table for dinner.", "请摆好餐具准备吃晚饭。", "初中"],
    ],
    "lend": [
        ["v.", "借出；借给", "Can you lend me your pen?", "你能把钢笔借给我吗？", "初中"],
        ["v.", "（lend a hand）帮忙", "Please lend me a hand with the box.", "请帮我搬一下这个箱子。", "初中"],
        ["v.", "（lend to）有助于；促使", "The money lent itself to many uses.", "这笔钱有多种用途。", "高中"],
    ],
    "let": [
        ["v.", "让；允许", "Let me help you.", "让我来帮你。", "小学"],
        ["v.", "（let sb do）让某人做", "Mother let me go out to play.", "妈妈让我出去玩。", "小学"],
        ["v.", "（let alone）更不用说", "He cannot read English, let alone French.", "他连英语都不会读，更不用说法语了。", "高中"],
        ["v.", "出租；租出", "The house is let to a young couple.", "这房子租给了一对年轻夫妇。", "高中"],
    ],
    "listen": [
        ["v.", "听；倾听（listen to）", "Listen to the teacher carefully.", "认真听老师讲。", "小学"],
        ["v.", "听从；听信", "He never listens to my advice.", "他从不听我的劝告。", "初中"],
        ["v.", "（listen for）留神听", "She listened for the sound of footsteps.", "她留神听脚步声。", "高中"],
    ],
    "little": [
        ["adj.", "小的；幼小的", "Look at the little dog.", "看那只小狗。", "小学"],
        ["adj.", "（修饰不可数名词）几乎没有的", "There is little milk left.", "几乎没剩下牛奶了。", "初中"],
        ["adv.", "很少；几乎不", "She little knows what happened.", "她几乎不知道发生了什么事。", "高中"],
        ["n.", "（a little）一点儿；少量", "Please give me a little water.", "请给我一点儿水。", "小学"],
    ],
    "long": [
        ["adj.", "长的；长久的", "She has long hair.", "她留着长发。", "小学"],
        ["adv.", "长久地；很久", "I have long wanted to visit Beijing.", "我早就想访问北京。", "初中"],
        ["v.", "（long for/to）渴望", "He longs to see his family again.", "他渴望再见到家人。", "高中"],
        ["adj.", "（before long）不久以后", "Before long, he came back.", "不久以后，他回来了。", "初中"],
    ],
    "lose": [
        ["v.", "丢失；遗失", "I lost my key on the way home.", "我在回家路上丢了钥匙。", "小学"],
        ["v.", "输掉；失败", "Our team lost the game.", "我们队输了比赛。", "初中"],
        ["v.", "（lose one's way）迷路", "We lost our way in the forest.", "我们在森林里迷路了。", "初中"],
        ["v.", "失去；丧失", "He lost his job last year.", "他去年失业了。", "初中"],
        ["v.", "（lose weight）减肥", "She lost weight by running.", "她通过跑步减肥。", "初中"],
    ],
    "loud": [
        ["adj.", "响亮的；大声的", "The music is too loud.", "音乐声太大了。", "小学"],
        ["adv.", "大声地（loudly）", "Please speak louder.", "请大声点儿说。", "初中"],
        ["adj.", "（颜色）俗艳的；招摇的", "He wore a loud tie.", "他系了一条花哨的领带。", "高中"],
    ],
    "low": [
        ["adj.", "低的；矮的", "The desk is too low for me.", "这张桌子对我来说太矮了。", "小学"],
        ["adj.", "（价格、温度）低的", "The temperature is low tonight.", "今晚气温很低。", "初中"],
        ["adj.", "（声音）低沉的；低声的", "She said in a low voice.", "她低声说道。", "初中"],
        ["adj.", "（情绪）低落的", "He felt low after the failure.", "失败后他情绪低落。", "高中"],
    ],
    "lucky": [
        ["adj.", "幸运的；走运的", "You are lucky to have such friends.", "你真有幸有这样的朋友。", "小学"],
        ["adj.", "带来好运的", "This is my lucky number.", "这是我的幸运数字。", "初中"],
        ["adj.", "（be lucky to do）有幸做", "We were lucky to find the hotel.", "我们很幸运找到了那家旅馆。", "初中"],
    ],
    # ---------------- M ----------------
    "major": [
        ["adj.", "主要的；重大的", "This is a major change in the plan.", "这是计划中的重大变化。", "高中"],
        ["n.", "专业；主修科目", "Her major is English.", "她的专业是英语。", "高中"],
        ["v.", "（major in）主修", "He majors in computer science.", "他主修计算机科学。", "高中"],
        ["n.", "（音乐）大调", "The song is in a major key.", "这首歌是大调。", "拓展"],
    ],
    "manage": [
        ["v.", "管理；经营", "She manages a small hotel.", "她经营着一家小旅馆。", "初中"],
        ["v.", "设法做成（manage to do）", "I managed to finish the work on time.", "我设法按时完成了工作。", "初中"],
        ["v.", "应付；支撑", "Can you manage without help?", "没有人帮忙你能行吗？", "高中"],
    ],
    "mark": [
        ["n.", "分数；成绩", "She got a high mark in the test.", "她在测验中得了高分。", "初中"],
        ["v.", "做记号；标明", "Mark the new words in red.", "用红色标出新单词。", "初中"],
        ["n.", "记号；痕迹", "There is a mark on the wall.", "墙上有一个痕迹。", "初中"],
        ["v.", "纪念；庆祝", "The day marked the start of a new life.", "这一天标志着一新生活的开始。", "高中"],
    ],
    "marry": [
        ["v.", "结婚；嫁；娶", "They married last year.", "他们去年结婚了。", "初中"],
        ["v.", "（marry sb）与某人结婚", "She married a doctor.", "她嫁给了一位医生。", "初中"],
        ["v.", "（be married to）与……结婚（状态）", "He has been married to her for ten years.", "他和她结婚已经十年了。", "初中"],
    ],
    "measure": [
        ["v.", "测量；量", "The nurse measured my temperature.", "护士给我量了体温。", "初中"],
        ["n.", "措施；办法", "We should take measures to stop pollution.", "我们应该采取措施制止污染。", "高中"],
        ["n.", "尺寸；量度", "The tailor took my measure.", "裁缝给我量了尺寸。", "高中"],
    ],
    "meet": [
        ["v.", "遇见；碰见", "I met an old friend in the street.", "我在街上遇到了一位老朋友。", "小学"],
        ["v.", "结识；会面", "Let us meet at the gate at six.", "我们六点在大门口见面吧。", "小学"],
        ["v.", "满足；符合（要求）", "Does this meet your needs?", "这符合你的需要吗？", "高中"],
        ["v.", "（meet with）遭遇；经历", "He met with many difficulties.", "他遇到了许多困难。", "高中"],
    ],
    "modern": [
        ["adj.", "现代的；当代的", "This is a modern city.", "这是一座现代化的城市。", "初中"],
        ["adj.", "新式的；时髦的", "She likes modern music.", "她喜欢现代音乐。", "初中"],
        ["adj.", "（Modern English）现代英语", "We are learning Modern English.", "我们正在学习现代英语。", "高中"],
    ],
    # ---------------- N ----------------
    "narrow": [
        ["adj.", "狭窄的；窄的", "The street is too narrow for two cars.", "这条街太窄，过不了两辆车。", "初中"],
        ["v.", "变窄；缩小", "The river narrows at this point.", "河在这里变窄了。", "初中"],
        ["adj.", "狭隘的；勉强的", "He won by a narrow margin.", "他以微弱优势获胜。", "高中"],
    ],
    "national": [
        ["adj.", "国家的；全国的", "Today is our national holiday.", "今天是我们的国庆节。", "初中"],
        ["adj.", "民族的；国有的", "The national flag is red.", "国旗是红色的。", "小学"],
        ["n.", "（某国）国民；侨民", "Many foreign nationals live in the city.", "许多外国侨民住在这座城市。", "高中"],
    ],
    "natural": [
        ["adj.", "自然的；天然的", "The park is full of natural beauty.", "这个公园充满自然之美。", "初中"],
        ["adj.", "天生的；本能的", "She has a natural gift for music.", "她有音乐天赋。", "高中"],
        ["adj.", "正常的；自然的", "It is natural to feel nervous before an exam.", "考试前感到紧张是正常的。", "初中"],
    ],
    "near": [
        ["prep.", "在……附近；靠近", "Our school is near the park.", "我们学校在公园附近。", "小学"],
        ["adj.", "近的；接近的", "The nearest hospital is two kilometres away.", "最近的医院有两公里远。", "小学"],
        ["adv.", "接近；几乎", "It is near midnight.", "快到半夜了。", "初中"],
        ["v.", "接近；临近", "The exam is nearing.", "考试临近了。", "高中"],
    ],
    "necessary": [
        ["adj.", "必要的；必需的", "Sleep is necessary for health.", "睡眠对健康是必要的。", "初中"],
        ["adj.", "（It is necessary to do）有必要做", "It is necessary to book tickets early.", "有必要早点订票。", "初中"],
        ["adj.", "必然的；不可避免的", "It is a necessary result of the change.", "这是变化的必然结果。", "高中"],
    ],
    "need": [
        ["v.", "需要；必须", "I need a new pen.", "我需要一支新钢笔。", "小学"],
        ["n.", "需要；需求", "There is no need to worry.", "没有必要担心。", "初中"],
        ["modal", "需要；必须（多用于否定、疑问）", "You needn't come so early.", "你不必这么早来。", "初中"],
        ["v.", "（need doing）需要被做", "The bike needs repairing.", "自行车需要修了。", "初中"],
    ],
    "nervous": [
        ["adj.", "紧张的；不安的", "She felt nervous before the speech.", "演讲前她感到紧张。", "初中"],
        ["adj.", "神经的；神经质的", "He is a nervous man and worries a lot.", "他是个神经质的人，爱操心。", "高中"],
        ["adj.", "（be nervous about）对……感到紧张", "I am nervous about the exam.", "我对考试感到紧张。", "初中"],
    ],
    "new": [
        ["adj.", "新的；崭新的", "I have a new bike.", "我有一辆新自行车。", "小学"],
        ["adj.", "新来的；新出现的", "We have a new English teacher.", "我们新来了一位英语老师。", "小学"],
        ["adj.", "（be new to）对……不熟悉的", "The work is new to me.", "这项工作对我来说很陌生。", "初中"],
    ],
    "nice": [
        ["adj.", "好的；令人愉快的", "Have a nice day!", "祝你今天愉快！", "小学"],
        ["adj.", "友好的；亲切的", "It is nice of you to help me.", "你帮我真是太好了。", "小学"],
        ["adj.", "（be nice to）对……友好", "She is always nice to her classmates.", "她对同学总是很友好。", "初中"],
    ],
    "notice": [
        ["v.", "注意到；看到", "I noticed a man enter the shop.", "我注意到一个男人进了商店。", "初中"],
        ["n.", "通知；布告", "There is a notice on the blackboard.", "黑板上有一张通知。", "初中"],
        ["n.", "注意；关注", "Please take notice of the new rules.", "请注意新规定。", "初中"],
        ["v.", "（notice sb doing）注意到某人正在做", "She noticed him standing at the door.", "她注意到他站在门口。", "高中"],
    ],
    # ---------------- O ----------------
    "offer": [
        ["v.", "提供；给予", "They offered us some help.", "他们给了我们一些帮助。", "初中"],
        ["v.", "主动提出（offer to do）", "He offered to carry the bag for me.", "他主动提出帮我拿包。", "初中"],
        ["n.", "提议；提供的条件", "Thank you for your kind offer.", "谢谢你的好意。", "高中"],
        ["v.", "（offer sb sth）向某人提供", "The school offers students free lunch.", "学校为学生提供免费午餐。", "初中"],
    ],
    "old": [
        ["adj.", "老的；年老的", "My grandfather is very old.", "我爷爷年纪很大了。", "小学"],
        ["adj.", "旧的；古老的", "This is an old photo of my family.", "这是一张我家的旧照片。", "小学"],
        ["adj.", "……岁的", "My brother is ten years old.", "我弟弟十岁了。", "小学"],
        ["adj.", "（old friend）老朋友", "He is an old friend of mine.", "他是我的一个老朋友。", "初中"],
    ],
    "ordinary": [
        ["adj.", "普通的；平常的", "It was just an ordinary day.", "那只是平常的一天。", "初中"],
        ["adj.", "平凡的；不特殊的", "He is an ordinary worker.", "他是个平凡的工人。", "初中"],
        ["adj.", "（out of the ordinary）不寻常的", "Nothing out of the ordinary happened.", "没有发生什么不寻常的事。", "高中"],
    ],
    # ---------------- P ----------------
    "pack": [
        ["v.", "打包；收拾（行李）", "Have you packed your clothes?", "你的衣服收拾好了吗？", "初中"],
        ["v.", "挤满；塞满", "The bus was packed with people.", "公共汽车挤满了人。", "初中"],
        ["n.", "包；一包", "He bought a pack of cards.", "他买了一副牌。", "初中"],
    ],
    "paint": [
        ["v.", "油漆；涂色", "They painted the wall white.", "他们把墙刷成了白色。", "小学"],
        ["v.", "画；绘画", "She likes to paint flowers.", "她喜欢画花。", "小学"],
        ["n.", "油漆；颜料", "Wet paint! Do not touch.", "油漆未干，请勿触摸！", "初中"],
    ],
    "pay": [
        ["v.", "付钱；支付", "I paid ten yuan for the book.", "我花十元买了这本书。", "小学"],
        ["n.", "工资；报酬", "He gets his pay every Friday.", "他每周五领工资。", "高中"],
        ["v.", "（pay attention to）注意", "Please pay attention to the teacher.", "请注意听老师讲。", "初中"],
        ["v.", "值得；合算", "It pays to be honest.", "诚实是值得的。", "高中"],
    ],
    "perform": [
        ["v.", "表演；演出", "The children performed a play at the party.", "孩子们在聚会上表演了一个短剧。", "初中"],
        ["v.", "执行；履行", "The doctor performed the operation successfully.", "医生成功地做了手术。", "高中"],
        ["v.", "表现；运转", "The new machine performs well.", "新机器运转良好。", "高中"],
    ],
    "pick": [
        ["v.", "挑选；选择", "Pick the answer you think is best.", "选出你认为最好的答案。", "小学"],
        ["v.", "摘；采", "She picked some flowers in the garden.", "她在花园里摘了些花。", "小学"],
        ["v.", "（pick up）捡起；接（人）", "I will pick you up at the station.", "我会到车站接你。", "初中"],
    ],
    "plan": [
        ["n.", "计划；打算", "What are your plans for the holiday?", "你假期的计划是什么？", "小学"],
        ["v.", "计划；打算", "We plan to visit the museum.", "我们打算参观博物馆。", "初中"],
        ["v.", "设计；规划", "They planned the new park carefully.", "他们仔细规划了新公园。", "高中"],
    ],
    "please": [
        ["interj.", "请；请问", "Please come in.", "请进。", "小学"],
        ["v.", "使高兴；使满意", "The gift pleased the little girl.", "这份礼物使小女孩很高兴。", "初中"],
        ["v.", "（be pleased with）对……满意", "The teacher is pleased with our work.", "老师对我们的作业很满意。", "初中"],
    ],
    "poor": [
        ["adj.", "贫穷的；穷的", "The poor family lived in a small house.", "这户穷人家住在一间小屋里。", "初中"],
        ["adj.", "可怜的；不幸的", "The poor old man lost his way.", "那位可怜的老人迷路了。", "初中"],
        ["adj.", "差的；不好的", "His English is poor.", "他的英语很差。", "初中"],
        ["adj.", "（the poor）穷人", "We should help the poor.", "我们应该帮助穷人。", "高中"],
    ],
    "popular": [
        ["adj.", "受欢迎的；流行的", "This song is popular with young people.", "这首歌很受年轻人欢迎。", "初中"],
        ["adj.", "大众的；通俗的", "He likes popular science books.", "他喜欢科普读物。", "高中"],
        ["adj.", "（be popular with）受……欢迎", "The teacher is popular with her students.", "这位老师很受学生欢迎。", "初中"],
    ],
    "pour": [
        ["v.", "倒；灌；倾注", "She poured some tea into the cup.", "她往杯子里倒了点茶。", "初中"],
        ["v.", "（雨）倾盆而下", "It was pouring outside.", "外面下着倾盆大雨。", "初中"],
        ["v.", "涌出；涌入", "People poured out of the hall.", "人们从大厅里涌了出来。", "高中"],
    ],
    "prefer": [
        ["v.", "更喜欢；宁愿", "I prefer tea to coffee.", "比起咖啡我更喜欢茶。", "初中"],
        ["v.", "（prefer to do）宁愿做", "She prefers to walk to school.", "她宁愿步行上学。", "初中"],
        ["v.", "（prefer doing to doing）喜欢做……胜过做……", "He prefers reading to watching TV.", "他喜欢读书胜过看电视。", "初中"],
    ],
    "prepare": [
        ["v.", "准备；预备", "Mother is preparing dinner.", "妈妈正在准备晚饭。", "小学"],
        ["v.", "（prepare for）为……做准备", "The students are preparing for the exam.", "学生们正在为考试做准备。", "初中"],
        ["v.", "（be prepared for）对……有准备", "Be prepared for any trouble.", "要做好应付任何困难的准备。", "高中"],
    ],
    "press": [
        ["v.", "按；压", "Press the red button to start.", "按红色按钮启动。", "初中"],
        ["n.", "（the press）新闻界；报刊", "The story was reported in the press.", "这件事在报刊上报道了。", "高中"],
        ["v.", "催促；敦促", "They pressed him to answer.", "他们催促他回答。", "高中"],
    ],
    "produce": [
        ["v.", "生产；制造", "The factory produces cars.", "这家工厂生产汽车。", "初中"],
        ["v.", "产生；引起", "The film produced a great effect.", "这部电影产生了很大的影响。", "高中"],
        ["n.", "（总称）农产品", "The market sells fresh produce.", "这个市场出售新鲜农产品。", "高中"],
    ],
    "promise": [
        ["v.", "承诺；答应", "He promised to help us.", "他答应帮助我们。", "初中"],
        ["n.", "诺言；承诺", "You should keep your promise.", "你应该信守诺言。", "初中"],
        ["v.", "（有）希望；预示着", "The dark clouds promise rain.", "乌云预示着要下雨。", "高中"],
    ],
    "protect": [
        ["v.", "保护；防护", "We should protect wild animals.", "我们应该保护野生动物。", "初中"],
        ["v.", "（protect ... from）保护……免受", "The hat protects your head from the sun.", "帽子能保护你的头免受日晒。", "初中"],
        ["v.", "（protect against）防御；防止", "The trees protect the village against floods.", "这些树保护村庄免遭洪水。", "高中"],
    ],
    "prove": [
        ["v.", "证明；证实", "Can you prove that he is right?", "你能证明他是对的吗？", "初中"],
        ["v.", "结果是；原来是（prove to be）", "The plan proved to be a success.", "这个计划结果很成功。", "高中"],
        ["v.", "（prove oneself）证明自己", "She proved herself a good doctor.", "她证明自己是一位好医生。", "高中"],
    ],
    "provide": [
        ["v.", "提供；供给", "The school provides free lunch for students.", "学校为学生提供免费午餐。", "初中"],
        ["v.", "（provide sb with sth）向某人提供某物", "They provided us with food and water.", "他们向我们提供了食物和水。", "初中"],
        ["v.", "（provide for）供养；为……做准备", "He works hard to provide for his family.", "他努力工作养家。", "高中"],
    ],
    "pull": [
        ["v.", "拉；拖", "Pull the door open.", "把门拉开。", "小学"],
        ["v.", "（pull out）拔出；（车）驶出", "The train pulled out of the station.", "火车驶出了车站。", "初中"],
        ["v.", "（pull up）停（车）", "The taxi pulled up at the gate.", "出租车停在了门口。", "高中"],
    ],
    "push": [
        ["v.", "推；推动", "Push the door hard.", "用力推门。", "小学"],
        ["v.", "（push for）努力争取", "They pushed for better pay.", "他们努力争取更好的报酬。", "高中"],
        ["v.", "催促；逼迫", "The teacher pushed us to do our best.", "老师督促我们尽最大努力。", "高中"],
    ],
    "quiet": [
        ["adj.", "安静的；寂静的", "The library is very quiet.", "图书馆非常安静。", "小学"],
        ["adj.", "文静的；平静的", "She is a quiet girl.", "她是个文静的女孩。", "初中"],
        ["n.", "（安静）宁静", "I enjoy the quiet of the early morning.", "我喜欢清晨的宁静。", "高中"],
    ],
    "quick": [
        ["adj.", "快的；迅速的", "She is quick at learning languages.", "她学语言学得很快。", "小学"],
        ["adj.", "（be quick to do）很快做……", "He was quick to answer my question.", "他很快回答了我的问题。", "初中"],
        ["adj.", "短暂的；迅速的", "Let us have a quick look at the map.", "我们快速看一眼地图吧。", "初中"],
    ],
    # ---------------- R ----------------
    "realize": [
        ["v.", "意识到；认识到", "I did not realize how late it was.", "我没意识到已经这么晚了。", "初中"],
        ["v.", "实现；使成真", "He finally realized his dream.", "他终于实现了自己的梦想。", "初中"],
        ["v.", "（realize that）意识到……", "She realized that she had made a mistake.", "她意识到自己犯了一个错误。", "初中"],
    ],
    "receive": [
        ["v.", "收到；接到", "I received a letter from my friend.", "我收到了朋友的来信。", "初中"],
        ["v.", "接待；招待", "The hotel receives guests from all over the world.", "这家旅馆接待来自世界各地的客人。", "高中"],
        ["v.", "受到（教育、治疗等）", "He received a good education.", "他受过良好的教育。", "高中"],
    ],
    "record": [
        ["n.", "记录；记载", "Keep a record of your daily study.", "记录你每天的学习情况。", "初中"],
        ["n.", "纪录；最高纪录", "She set a new world record.", "她创造了一项新的世界纪录。", "初中"],
        ["v.", "记录；录制", "The teacher recorded our answers.", "老师记录了我们的回答。", "初中"],
        ["adj.", "创纪录的", "The song was a record success.", "这首歌获得了创纪录的成功。", "高中"],
    ],
    "refuse": [
        ["v.", "拒绝；回绝", "She refused to answer the question.", "她拒绝回答这个问题。", "初中"],
        ["v.", "（refuse sb）拒绝某人", "The manager refused him politely.", "经理礼貌地拒绝了他。", "高中"],
        ["n.", "（refuse）垃圾；废弃物", "The refuse is collected every morning.", "垃圾每天早上收走。", "拓展"],
    ],
    "remain": [
        ["v.", "仍然是；保持", "He remained silent all afternoon.", "他整个下午都保持沉默。", "初中"],
        ["v.", "剩下；余留", "Only a few apples remain on the tree.", "树上只剩下几个苹果了。", "初中"],
        ["v.", "留下；逗留", "We remained at home because of the rain.", "因为下雨我们待在家里。", "初中"],
    ],
    "remember": [
        ["v.", "记得；想起", "Do you remember me?", "你还记得我吗？", "小学"],
        ["v.", "（remember to do）记得要做", "Remember to close the window.", "记得关窗户。", "初中"],
        ["v.", "（remember doing）记得做过", "I remember meeting her at the party.", "我记得在聚会上见过她。", "初中"],
        ["v.", "（remember sb to sb）代某人问候", "Please remember me to your parents.", "请代我问候你的父母。", "高中"],
    ],
    "repeat": [
        ["v.", "重复；重说", "Please repeat the sentence.", "请把这句话重复一遍。", "小学"],
        ["v.", "重做；重演", "They repeated the experiment.", "他们重做了这个实验。", "初中"],
        ["v.", "（repeat oneself）重复说同样的话", "Am I repeating myself?", "我是不是在重复同样的话？", "高中"],
    ],
    "reply": [
        ["v.", "回答；答复", "He replied that he would come.", "他回答说他会来。", "初中"],
        ["n.", "回答；答复", "I am waiting for your reply.", "我在等你的答复。", "初中"],
        ["v.", "（reply to）回复；回应", "She did not reply to my letter.", "她没有回我的信。", "初中"],
    ],
    "report": [
        ["v.", "报告；报道", "The newspaper reported the accident.", "报纸报道了这起事故。", "初中"],
        ["n.", "报告；报道", "The teacher asked us to write a report.", "老师让我们写一份报告。", "初中"],
        ["v.", "（report to）向……报到；汇报", "Please report to the office at nine.", "请九点到办公室报到。", "高中"],
    ],
    "require": [
        ["v.", "需要；要求", "The job requires a lot of patience.", "这项工作需要很大的耐心。", "初中"],
        ["v.", "（require sb to do）要求某人做", "The school requires students to wear uniforms.", "学校要求学生穿校服。", "初中"],
        ["v.", "规定；命令", "The rules require that all guests sign in.", "规定要求所有客人登记。", "高中"],
    ],
    "return": [
        ["v.", "返回；回来", "He returned home at six.", "他六点回到家。", "小学"],
        ["v.", "归还；送回", "Please return the book to the library.", "请把书还给图书馆。", "初中"],
        ["n.", "（in return）作为回报", "She gave me a gift in return.", "她给了我一件礼物作为回报。", "高中"],
        ["n.", "（returns）收益；回报", "The returns on the investment were good.", "这项投资的回报不错。", "拓展"],
    ],
    "rich": [
        ["adj.", "富有的；有钱的", "The rich man gave money to the poor.", "那位富人把钱捐给了穷人。", "初中"],
        ["adj.", "丰富的；富饶的", "The country is rich in natural resources.", "这个国家自然资源丰富。", "初中"],
        ["adj.", "（食物）油腻的；味道浓的", "The cake is too rich for me.", "这蛋糕对我来说太腻了。", "高中"],
        ["adj.", "（the rich）富人", "The rich should help the poor.", "富人应该帮助穷人。", "初中"],
    ],
    "ride": [
        ["v.", "骑；乘坐", "I ride my bike to school.", "我骑自行车上学。", "小学"],
        ["n.", "骑车；乘车", "Let us go for a ride in the park.", "我们去公园骑一圈吧。", "初中"],
        ["v.", "（ride on）依靠；取决于", "The result rides on the last game.", "结果取决于最后一场比赛。", "拓展"],
    ],
    "rise": [
        ["v.", "上升；升起", "The sun rises in the east.", "太阳从东方升起。", "小学"],
        ["v.", "起身；起立", "He rose from his chair and left.", "他从椅子上站起来走了。", "初中"],
        ["n.", "上涨；增加", "There is a rise in the price of food.", "食品价格上涨了。", "高中"],
        ["v.", "（rise up）起义；反抗", "The people rose up against the ruler.", "人民起来反抗统治者。", "高中"],
    ],
    "roll": [
        ["v.", "滚动；翻滚", "The ball rolled down the hill.", "球滚下了山坡。", "小学"],
        ["v.", "（roll up）卷起", "Roll up your sleeves and wash your hands.", "卷起袖子洗手。", "初中"],
        ["n.", "卷；卷状物", "He ate a roll for breakfast.", "他早饭吃了一个面包卷。", "初中"],
        ["v.", "（roll over）翻身；翻滚", "The dog rolled over on the grass.", "狗在草地上打了个滚。", "初中"],
    ],
    "rush": [
        ["v.", "冲；奔；匆忙", "The children rushed out of the classroom.", "孩子们冲出了教室。", "初中"],
        ["n.", "（in a rush）匆忙地", "He left in a rush this morning.", "他今天早上匆忙离开了。", "初中"],
        ["n.", "高峰；繁忙时刻", "The morning rush hour is from seven to nine.", "早高峰是七点到九点。", "高中"],
    ],
    # ---------------- S ----------------
    "safe": [
        ["adj.", "安全的；平安的", "Keep the medicine in a safe place.", "把药放在安全的地方。", "小学"],
        ["n.", "保险箱", "The money is locked in the safe.", "钱锁在保险箱里。", "高中"],
        ["adj.", "（be safe from）免受……的", "The village is safe from the flood.", "这个村子没有受洪水威胁。", "初中"],
    ],
    "search": [
        ["v.", "搜索；搜查", "They searched the whole house.", "他们搜查了整所房子。", "初中"],
        ["n.", "搜索；寻找", "The search for the missing boy lasted two days.", "寻找失踪男孩的行动持续了两天。", "初中"],
        ["v.", "（search for）寻找", "He is searching for his lost dog.", "他正在寻找丢失的狗。", "初中"],
    ],
    "seem": [
        ["v.", "似乎；好像", "She seems to be very busy.", "她似乎很忙。", "初中"],
        ["v.", "（It seems that）看起来", "It seems that he knows the answer.", "看起来他知道答案。", "初中"],
        ["v.", "（seem like）好像是", "It seems like a good idea.", "这好像是个好主意。", "初中"],
    ],
    "sell": [
        ["v.", "卖；出售", "They sell fruit at the market.", "他们在市场上卖水果。", "小学"],
        ["v.", "（sell out）卖完；售罄", "The tickets sold out quickly.", "票很快就卖完了。", "初中"],
        ["v.", "（sell well）畅销", "This kind of book sells well.", "这种书很畅销。", "初中"],
    ],
    "send": [
        ["v.", "发送；寄", "I will send you an email tonight.", "我今晚给你发一封电子邮件。", "小学"],
        ["v.", "派遣；打发", "The school sent two teachers to the village.", "学校派了两名教师去村里。", "初中"],
        ["v.", "（send for）派人去请", "Send for a doctor at once!", "立刻派人去请医生！", "高中"],
    ],
    "separate": [
        ["adj.", "分开的；单独的", "The two children sleep in separate rooms.", "两个孩子睡在各自的房间里。", "初中"],
        ["v.", "分开；分离", "The river separates the two towns.", "这条河把两个城镇隔开。", "初中"],
        ["v.", "（separate ... from）把……与……分开", "Separate the white clothes from the dark ones.", "把白衣服和深色衣服分开。", "初中"],
    ],
    "serve": [
        ["v.", "服务；招待", "This restaurant serves good food.", "这家餐馆的饭菜很好。", "初中"],
        ["v.", "（serve as）充当；担任", "The box serves as a table.", "这个箱子充当桌子。", "高中"],
        ["v.", "端上（饭菜）；供应", "Breakfast is served from seven to nine.", "早餐七点到九点供应。", "初中"],
        ["v.", "服（兵役）；任职", "He served in the army for five years.", "他在军队服役五年。", "高中"],
    ],
    "share": [
        ["v.", "分享；共用", "I share a room with my brother.", "我和弟弟共用一个房间。", "小学"],
        ["v.", "分担；分摊", "Let us share the cost of the trip.", "我们分摊旅行费用吧。", "初中"],
        ["n.", "份额；一份", "Everyone has a share in the success.", "每个人都有成功的一份功劳。", "高中"],
        ["v.", "（share ... with）与……分享", "She shared her lunch with the new student.", "她和新同学分享了午餐。", "小学"],
    ],
    "shoot": [
        ["v.", "射击；射中", "He shot at the target and missed.", "他朝靶子射击，没打中。", "初中"],
        ["v.", "拍摄（电影）", "The film was shot in a small village.", "这部电影是在一个小村庄拍摄的。", "高中"],
        ["v.", "（植物）发芽；迅速生长", "The bamboo shoots up quickly in spring.", "春天竹子长得很快。", "高中"],
        ["n.", "嫩芽；新枝", "Bamboo shoots are delicious.", "竹笋很好吃。", "拓展"],
    ],
    "shop": [
        ["n.", "商店；店铺", "The shop opens at eight.", "这家商店八点开门。", "小学"],
        ["v.", "购物；买东西", "We often shop at the supermarket.", "我们常在超市购物。", "初中"],
        ["v.", "（shop around）比较多家后再买", "It pays to shop around for a new car.", "买新车多比几家是值得的。", "拓展"],
    ],
    "short": [
        ["adj.", "短的；矮的", "She has short hair.", "她留着短发。", "小学"],
        ["adj.", "（时间）短暂的", "We had a short break after class.", "课后我们休息了一小会儿。", "小学"],
        ["adj.", "短缺的；不足的（be short of）", "We are short of water.", "我们缺水。", "初中"],
        ["adj.", "（in short）总之", "In short, the plan is a success.", "总之，这个计划成功了。", "高中"],
    ],
    "shout": [
        ["v.", "喊叫；大声说", "Don't shout in the library.", "不要在图书馆里大声喊。", "小学"],
        ["v.", "（shout at）对……大声叫嚷", "The man shouted at the driver.", "那个男人冲着司机大喊。", "初中"],
        ["n.", "喊叫声", "We heard a shout for help.", "我们听到一声呼救的喊叫。", "初中"],
    ],
    "show": [
        ["v.", "展示；给……看", "Show me your new book, please.", "请把你的新书给我看看。", "小学"],
        ["v.", "表明；显示", "The study shows that exercise is good for health.", "研究表明锻炼有益健康。", "初中"],
        ["n.", "演出；展览", "We watched a TV show last night.", "我们昨晚看了一个电视节目。", "初中"],
        ["v.", "（show sb around）带某人参观", "He showed us around the school.", "他带我们参观了学校。", "初中"],
    ],
    "shut": [
        ["v.", "关；关闭", "Please shut the door.", "请关门。", "小学"],
        ["v.", "（shut down）关闭；停业", "The factory shut down last year.", "这家工厂去年关闭了。", "初中"],
        ["v.", "（shut up）闭嘴", "Shut up and listen to me!", "闭嘴，听我说！", "初中"],
    ],
    "sick": [
        ["adj.", "生病的；有病的", "He was sick and stayed at home.", "他病了，待在家里。", "小学"],
        ["adj.", "恶心的；想吐的", "The smell made me sick.", "那气味让我想吐。", "初中"],
        ["adj.", "厌倦的（be sick of）", "I am sick of waiting.", "我厌倦了等待。", "高中"],
    ],
    "silent": [
        ["adj.", "沉默的；安静的", "He remained silent for a while.", "他沉默了一会儿。", "初中"],
        ["adj.", "无声的；寂静的", "The house was silent at night.", "夜里屋子里静悄悄的。", "初中"],
        ["adj.", "（silent film）无声电影", "Chaplin acted in many silent films.", "卓别林演过许多无声电影。", "高中"],
    ],
    "simple": [
        ["adj.", "简单的；容易的", "The question is quite simple.", "这个问题相当简单。", "小学"],
        ["adj.", "朴素的；简朴的", "They live a simple life in the country.", "他们在乡下过着简朴的生活。", "初中"],
        ["adj.", "单纯的；天真的", "He is as simple as a child.", "他像孩子一样单纯。", "高中"],
    ],
    "sing": [
        ["v.", "唱歌；演唱", "She sang a beautiful song.", "她唱了一首优美的歌。", "小学"],
        ["v.", "（鸟）鸣叫", "Birds sing in the trees in the morning.", "清晨鸟儿在树上鸣叫。", "小学"],
        ["v.", "（sing the praises of）赞美", "They sang the praises of the young hero.", "他们赞美那位少年英雄。", "拓展"],
    ],
    "sink": [
        ["v.", "下沉；沉没", "The ship sank in the storm.", "船在暴风雨中沉没了。", "初中"],
        ["n.", "水槽；洗涤池", "The dishes are in the sink.", "盘子在水槽里。", "初中"],
        ["v.", "（sink into）陷入；沉入", "He sank into a deep sleep.", "他沉沉地睡去了。", "高中"],
    ],
    "sleep": [
        ["v.", "睡觉；睡眠", "The baby sleeps ten hours a day.", "婴儿每天睡十个小时。", "小学"],
        ["n.", "睡眠；睡觉", "You need a good sleep.", "你需要好好睡一觉。", "小学"],
        ["v.", "（sleep on）考虑一晚；睡在……上", "I will sleep on your suggestion.", "我会考虑一晚上你的建议。", "高中"],
    ],
    "slow": [
        ["adj.", "慢的；缓慢的", "The old train is very slow.", "这列旧火车很慢。", "小学"],
        ["v.", "（slow down）减速；放慢", "Slow down before the crossing.", "过路口前要减速。", "初中"],
        ["adj.", "迟钝的；反应慢的", "He is slow at learning maths.", "他学数学比较慢。", "初中"],
    ],
    "smell": [
        ["n.", "气味；嗅觉", "There is a smell of cooking in the room.", "房间里有一股做饭的气味。", "小学"],
        ["v.", "闻；嗅", "Smell the flowers; they are lovely.", "闻闻这些花，真香。", "小学"],
        ["v.", "闻起来；发出气味", "The soup smells good.", "这汤闻起来很香。", "初中"],
    ],
    "smile": [
        ["v.", "微笑", "She smiled at me and said hello.", "她朝我微笑并问好。", "小学"],
        ["n.", "微笑；笑容", "There was a smile on her face.", "她脸上带着微笑。", "初中"],
        ["v.", "（smile at）对……微笑", "The baby smiled at his mother.", "婴儿朝妈妈笑了。", "小学"],
    ],
    "solid": [
        ["adj.", "固体的；坚硬的", "Ice is water in solid form.", "冰是固态的水。", "初中"],
        ["adj.", "结实的；牢固的", "The bridge is made of solid stone.", "这座桥是用坚固的石头建的。", "高中"],
        ["n.", "固体", "Solids have a fixed shape.", "固体有固定的形状。", "初中"],
        ["adj.", "可靠的；扎实的", "He has a solid knowledge of English.", "他的英语知识很扎实。", "高中"],
    ],
    "sorry": [
        ["adj.", "抱歉的；对不起的", "I am sorry for being late.", "对不起，我迟到了。", "小学"],
        ["adj.", "难过的；遗憾的", "We are sorry to hear the bad news.", "听到这个坏消息我们很难过。", "初中"],
        ["adj.", "（be sorry about）为……感到抱歉", "She was sorry about the mistake.", "她为这个错误感到抱歉。", "初中"],
    ],
    "speak": [
        ["v.", "说话；讲话", "May I speak to Mr. Li?", "我可以和李先生讲话吗？", "小学"],
        ["v.", "说（某种语言）", "She speaks three languages.", "她会说三种语言。", "初中"],
        ["v.", "发言；演讲", "The headmaster spoke at the meeting.", "校长在会上讲了话。", "初中"],
        ["v.", "（speak up）大声说；直言", "Please speak up so that all can hear.", "请大声说，让大家都能听见。", "初中"],
    ],
    "spend": [
        ["v.", "花费（金钱）", "She spent fifty yuan on the dress.", "她花五十元买了这条裙子。", "小学"],
        ["v.", "花费（时间）", "I spend an hour reading every day.", "我每天花一小时读书。", "初中"],
        ["v.", "（spend ... on/in doing）在……上花费", "He spent the evening playing chess.", "他下棋度过了晚上。", "初中"],
        ["v.", "度过；消磨", "We spent our holiday by the sea.", "我们在海边度过了假期。", "初中"],
    ],
    "spread": [
        ["v.", "传播；蔓延", "The news spread quickly through the school.", "消息很快在学校传开了。", "初中"],
        ["v.", "展开；铺开", "She spread a cloth on the table.", "她在桌上铺了一块布。", "初中"],
        ["v.", "（spread out）散开；延伸", "The city spreads out along the river.", "这座城市沿河延伸。", "高中"],
    ],
    "start": [
        ["v.", "开始；着手", "The film starts at seven.", "电影七点开始。", "小学"],
        ["v.", "出发；启程", "We started early in the morning.", "我们一大早就出发了。", "初中"],
        ["n.", "（a start）开端；起点", "We made an early start.", "我们很早就出发了。", "高中"],
        ["v.", "（start up）创办；启动", "They started up a small company.", "他们创办了一家小公司。", "高中"],
    ],
    "stay": [
        ["v.", "停留；待", "We stayed at home all day.", "我们整天待在家里。", "小学"],
        ["v.", "（stay up）熬夜", "Don't stay up too late.", "别熬夜太晚。", "初中"],
        ["v.", "（stay with）与……住在一起", "I stayed with my aunt last week.", "我上周住在姑姑家。", "初中"],
        ["n.", "逗留；停留", "We had a short stay in Shanghai.", "我们在上海短暂停留。", "高中"],
    ],
    "steal": [
        ["v.", "偷；窃取", "Someone stole my bike last night.", "昨晚有人偷了我的自行车。", "初中"],
        ["v.", "（steal away）悄悄离开", "He stole away from the party.", "他悄悄离开了聚会。", "高中"],
        ["v.", "（steal a look）偷偷看一眼", "She stole a look at the clock.", "她偷偷看了一眼钟。", "高中"],
    ],
    "strange": [
        ["adj.", "奇怪的；奇异的", "What a strange story!", "多奇怪的故事啊！", "初中"],
        ["adj.", "陌生的；不熟悉的", "He is a stranger here, everything is strange to him.", "他在这儿是外人，一切都陌生。", "初中"],
        ["adj.", "（be strange to）对……不习惯", "I am strange to the climate here.", "我不习惯这里的气候。", "高中"],
    ],
    "strict": [
        ["adj.", "严格的；严厉的", "Our teacher is strict with us.", "我们的老师对我们很严格。", "初中"],
        ["adj.", "（be strict in）对……要求严格", "He is strict in his work.", "他对工作要求很严格。", "初中"],
        ["adj.", "严密的；严谨的", "The rule is strict and must be followed.", "这条规定很严格，必须遵守。", "高中"],
    ],
    "strong": [
        ["adj.", "强壮的；有力的", "He is strong enough to lift the box.", "他很强壮，能举起这个箱子。", "小学"],
        ["adj.", "（风、雨）猛烈的；强烈的", "There was a strong wind last night.", "昨晚刮了大风。", "初中"],
        ["adj.", "（茶、咖啡）浓的；（气味）浓烈的", "I like strong tea.", "我喜欢喝浓茶。", "初中"],
        ["adj.", "（be strong in）擅长……", "She is strong in maths.", "她擅长数学。", "初中"],
    ],
    "study": [
        ["v.", "学习；研究", "He studies English very hard.", "他非常努力地学英语。", "小学"],
        ["n.", "学习；研究", "The study of history is interesting.", "研究历史很有意思。", "初中"],
        ["n.", "书房", "My father is reading in his study.", "我父亲正在书房里看书。", "初中"],
        ["v.", "（study for）为……而学习", "She is studying for the exam.", "她正在为考试而学习。", "初中"],
    ],
    "succeed": [
        ["v.", "成功；取得成就", "He succeeded in passing the exam.", "他成功地通过了考试。", "初中"],
        ["v.", "（succeed in doing）成功做", "She succeeded in finding a good job.", "她成功地找到了一份好工作。", "初中"],
        ["v.", "继承；接替（succeed to）", "He succeeded to the family business.", "他继承了家族的事业。", "拓展"],
    ],
    "sudden": [
        ["adj.", "突然的；意外的", "There was a sudden change in the weather.", "天气突然变了。", "初中"],
        ["adj.", "（all of a sudden）突然", "All of a sudden, the lights went out.", "突然，灯灭了。", "初中"],
        ["adj.", "急促的；迅速的", "He made a sudden decision to leave.", "他突然决定离开。", "高中"],
    ],
    "suggest": [
        ["v.", "建议；提议", "I suggest going by bus.", "我建议坐公共汽车去。", "初中"],
        ["v.", "（suggest that）建议……", "She suggested that we should start early.", "她建议我们早点出发。", "初中"],
        ["v.", "表明；暗示", "His smile suggested that he was happy.", "他的微笑表明他很高兴。", "高中"],
    ],
    "supply": [
        ["v.", "供应；供给", "The farm supplies the city with fresh milk.", "这家农场向城市供应鲜奶。", "初中"],
        ["n.", "供应；供给", "The water supply was cut off yesterday.", "昨天停水了。", "初中"],
        ["n.", "（supplies）补给品；用品", "We need school supplies for the new term.", "新学期我们需要学习用品。", "初中"],
    ],
    "sure": [
        ["adj.", "确信的；肯定的", "Are you sure about the answer?", "你对这个答案有把握吗？", "小学"],
        ["adj.", "（be sure to do）一定会", "He is sure to come.", "他一定会来。", "初中"],
        ["adj.", "（make sure）确保；查明", "Make sure the door is locked.", "确保门锁好了。", "初中"],
        ["adv.", "（口语）当然；的确", "Sure, I can help you.", "当然，我可以帮你。", "小学"],
    ],
    "surprise": [
        ["n.", "惊奇；惊讶", "She looked at me in surprise.", "她惊讶地看着我。", "初中"],
        ["v.", "使惊奇；使诧异", "The news surprised us all.", "这消息使我们都很吃惊。", "初中"],
        ["n.", "意想不到的事；惊喜", "The party was a lovely surprise.", "这个聚会是个美好的惊喜。", "初中"],
        ["v.", "（be surprised at）对……感到惊讶", "We were surprised at the result.", "我们对结果感到惊讶。", "初中"],
    ],
    "swim": [
        ["v.", "游泳；游", "My brother can swim very fast.", "我弟弟游泳游得很快。", "小学"],
        ["n.", "（go for a swim）去游泳", "Let us go for a swim this afternoon.", "我们今天下午去游泳吧。", "小学"],
        ["v.", "（swim with）充满；盈满", "Her eyes swam with tears.", "她眼里噙满了泪水。", "拓展"],
    ],
    # ---------------- T ----------------
    "talk": [
        ["v.", "说话；交谈", "Let us talk about the plan.", "我们谈谈这个计划吧。", "小学"],
        ["n.", "谈话；演讲", "The teacher gave a talk on safety.", "老师作了一场安全讲座。", "初中"],
        ["v.", "（talk to）与……谈话", "I talked to my teacher this morning.", "我今天上午和老师谈过了。", "小学"],
        ["v.", "（talk about）谈论", "They are talking about the football match.", "他们正在谈论那场足球赛。", "小学"],
    ],
    "taste": [
        ["n.", "味道；滋味", "The soup has a nice taste.", "这汤味道很好。", "小学"],
        ["v.", "尝；品尝", "Would you like to taste the cake?", "你想尝尝这个蛋糕吗？", "小学"],
        ["v.", "尝起来；有……味道", "The milk tastes sour.", "牛奶尝起来酸了。", "初中"],
        ["n.", "品味；爱好", "She has good taste in clothes.", "她穿衣很有品味。", "高中"],
    ],
    "teach": [
        ["v.", "教；讲授", "Miss Li teaches us English.", "李老师教我们英语。", "小学"],
        ["v.", "（teach sb to do）教某人做", "My father taught me to ride a bike.", "我父亲教我骑自行车。", "小学"],
        ["v.", "（teach a lesson）给……教训", "The accident taught him a lesson.", "这次事故给了他一个教训。", "初中"],
    ],
    "tear": [
        ["v.", "撕；扯", "She tore the letter into pieces.", "她把信撕成了碎片。", "初中"],
        ["n.", "眼泪；泪水", "Tears ran down her face.", "泪水从她脸上流下来。", "初中"],
        ["v.", "（tear down）拆毁", "They tore down the old building.", "他们拆毁了那座旧楼。", "高中"],
    ],
    "tell": [
        ["v.", "告诉；讲述", "Tell me the truth, please.", "请告诉我实情。", "小学"],
        ["v.", "（tell sb to do）吩咐某人做", "The teacher told us to be quiet.", "老师让我们安静。", "小学"],
        ["v.", "辨别；分辨（tell ... from）", "Can you tell Tom from his twin brother?", "你能分辨出汤姆和他的双胞胎兄弟吗？", "初中"],
        ["v.", "（tell a lie）说谎", "Never tell a lie.", "绝不要说谎。", "小学"],
    ],
    "terrible": [
        ["adj.", "可怕的；恐怖的", "It was a terrible accident.", "那是一场可怕的事故。", "初中"],
        ["adj.", "糟糕的；很差的", "The weather is terrible today.", "今天天气糟透了。", "初中"],
        ["adj.", "（口语）极度的；厉害的", "I am terrible at maths.", "我数学糟透了。", "高中"],
    ],
    "thick": [
        ["adj.", "厚的；粗的", "The book is very thick.", "这本书很厚。", "小学"],
        ["adj.", "（液体、雾气）浓的；稠的", "The soup is too thick.", "这汤太稠了。", "初中"],
        ["adj.", "（be thick with）密布；充满", "The air was thick with smoke.", "空气中烟雾弥漫。", "高中"],
    ],
    "thin": [
        ["adj.", "薄的；细的", "The ice is too thin to walk on.", "冰太薄，不能走。", "小学"],
        ["adj.", "瘦的；苗条的", "He looks thin after the illness.", "病后他看上去瘦了。", "小学"],
        ["adj.", "（液体）稀的；稀疏的", "The soup is too thin.", "这汤太稀了。", "初中"],
    ],
    "think": [
        ["v.", "想；思考", "Think carefully before you answer.", "回答前仔细想想。", "小学"],
        ["v.", "认为；以为", "I think he is right.", "我认为他是对的。", "小学"],
        ["v.", "（think of）想到；想起", "I can't think of his name.", "我想不起他的名字了。", "初中"],
        ["v.", "（think about）考虑", "We are thinking about moving house.", "我们在考虑搬家。", "初中"],
    ],
    "throw": [
        ["v.", "扔；投掷", "Throw the ball to me.", "把球扔给我。", "小学"],
        ["v.", "（throw away）扔掉；抛弃", "Don't throw away those old books.", "别把那些旧书扔掉。", "初中"],
        ["v.", "（throw up）呕吐；放弃", "He threw up after the long ride.", "长途乘车后他吐了。", "高中"],
    ],
    "tidy": [
        ["adj.", "整洁的；整齐的", "Keep your room tidy.", "保持你的房间整洁。", "小学"],
        ["v.", "整理；收拾", "Please tidy up your desk.", "请收拾一下你的书桌。", "初中"],
        ["adj.", "（口语）相当好的；可观的", "He made a tidy sum of money.", "他赚了一笔可观的钱。", "拓展"],
    ],
    "tie": [
        ["n.", "领带；领结", "He is wearing a blue tie.", "他系着一条蓝色领带。", "小学"],
        ["v.", "系；拴；扎", "Tie the dog to the tree.", "把狗拴在树上。", "初中"],
        ["v.", "（tie with）与……打成平局", "The two teams tied with each other.", "两队打成了平局。", "高中"],
        ["n.", "（ties）联系；纽带", "They have close ties with the school.", "他们与学校有密切的联系。", "高中"],
    ],
    "tight": [
        ["adj.", "紧的；不松的", "The shoes are too tight for me.", "这双鞋我穿太紧了。", "初中"],
        ["adv.", "紧紧地；牢牢地", "Hold it tight and don't let go.", "抓紧了，别松手。", "初中"],
        ["adj.", "（时间、金钱）紧的；拮据的", "We have a tight schedule today.", "我们今天日程很紧。", "高中"],
    ],
    "tiny": [
        ["adj.", "极小的；微小的", "A tiny bird sat on the branch.", "一只小鸟停在树枝上。", "小学"],
        ["adj.", "（a tiny bit）一点点", "I am a tiny bit nervous.", "我有一点儿紧张。", "初中"],
        ["adj.", "微量的；细微的", "The tiny difference is hard to see.", "这细微的差别很难看出来。", "高中"],
    ],
    "tired": [
        ["adj.", "疲劳的；累的", "I am tired after the long walk.", "走了很远的路，我累了。", "小学"],
        ["adj.", "（be tired of）厌倦……", "She is tired of the same food.", "她吃腻了同样的饭菜。", "初中"],
        ["adj.", "（be tired from）因……而疲劳", "He was tired from the hard work.", "他因辛苦工作而疲惫。", "初中"],
    ],
    "tough": [
        ["adj.", "艰难的；棘手的", "It was a tough question.", "这是个棘手的问题。", "初中"],
        ["adj.", "坚强的；坚韧的", "She is a tough girl and never gives up.", "她是个坚强的女孩，从不放弃。", "高中"],
        ["adj.", "（食物）老的；硬的", "The meat is a bit tough.", "这肉有点老。", "高中"],
    ],
    "travel": [
        ["v.", "旅行；游历", "They travel to many countries every year.", "他们每年去许多国家旅行。", "小学"],
        ["n.", "旅行；游历", "He wrote a book about his travels.", "他写了一本关于自己旅行的书。", "初中"],
        ["v.", "（光、声）传播；行进", "Light travels faster than sound.", "光比声音传播得快。", "高中"],
    ],
    "true": [
        ["adj.", "真的；真实的", "Is the story true?", "这个故事是真的吗？", "小学"],
        ["adj.", "（come true）实现；成真", "His dream finally came true.", "他的梦想终于实现了。", "初中"],
        ["adj.", "忠诚的；忠实的（be true to）", "He is true to his friends.", "他对朋友很忠诚。", "高中"],
        ["adj.", "（It is true that）确实", "It is true that he is very busy.", "他确实很忙。", "初中"],
    ],
    "try": [
        ["v.", "尝试；试图", "Let me try again.", "让我再试一次。", "小学"],
        ["v.", "（try on）试穿", "You can try on the coat.", "你可以试穿这件外套。", "小学"],
        ["v.", "（try to do）努力做", "Try to be more careful next time.", "下次尽量细心些。", "初中"],
        ["v.", "（try doing）试着做（看效果）", "Try knocking at the back door.", "试着敲敲后门。", "初中"],
        ["n.", "尝试；努力", "It is worth a try.", "这值得一试。", "初中"],
    ],
    "type": [
        ["n.", "类型；种类", "What type of music do you like?", "你喜欢哪种类型的音乐？", "初中"],
        ["v.", "打字；键入", "She types very fast.", "她打字很快。", "初中"],
        ["n.", "（印刷）字体", "The title is in large type.", "标题用的是大号字体。", "高中"],
    ],
    # ---------------- U ----------------
    "understand": [
        ["v.", "理解；懂得", "Do you understand the question?", "你明白这个问题吗？", "小学"],
        ["v.", "了解；体谅", "He understands how I feel.", "他了解我的感受。", "初中"],
        ["v.", "（make oneself understood）使别人听懂自己", "He tried to make himself understood.", "他努力让别人听懂自己的意思。", "高中"],
    ],
    "unhappy": [
        ["adj.", "不高兴的；不快乐的", "She looked unhappy today.", "她今天看起来不开心。", "小学"],
        ["adj.", "（be unhappy about/with）对……不满", "The parents were unhappy about the result.", "家长们对结果不满意。", "初中"],
        ["adj.", "不恰当的；不幸的", "It was an unhappy choice of words.", "那是用词不当。", "高中"],
    ],
    "upset": [
        ["adj.", "心烦的；难过的", "She was upset about losing the game.", "她因输了比赛而难过。", "初中"],
        ["v.", "使心烦；使难过", "The news upset him greatly.", "这消息使他非常难过。", "初中"],
        ["v.", "打翻；弄乱", "He upset the glass of milk.", "他打翻了那杯牛奶。", "初中"],
    ],
    "use": [
        ["v.", "使用；利用", "May I use your pen?", "我可以用一下你的钢笔吗？", "小学"],
        ["n.", "使用；用途", "This tool has many uses.", "这个工具有很多用途。", "初中"],
        ["v.", "（used to do）过去常常", "He used to live in the country.", "他过去住在乡下。", "初中"],
        ["v.", "（be used to doing）习惯于", "She is used to getting up early.", "她习惯于早起。", "初中"],
        ["adj.", "（be used to do）被用来做", "Wood can be used to make paper.", "木材可以用来造纸。", "初中"],
    ],
    "useful": [
        ["adj.", "有用的；有益的", "This is a useful book for students.", "这是一本对学生有用的书。", "小学"],
        ["adj.", "（be useful to/for）对……有用", "The map is useful for travellers.", "这张地图对旅行者很有用。", "初中"],
        ["adj.", "（come in useful）派上用场", "The rope may come in useful.", "这根绳子也许会派上用场。", "高中"],
    ],
    "usual": [
        ["adj.", "通常的；平常的", "He came home at the usual time.", "他像往常一样按时回家。", "初中"],
        ["adj.", "（as usual）像往常一样", "As usual, she was the first to come.", "像往常一样，她第一个来。", "初中"],
        ["adj.", "（than usual）比平时", "She got up earlier than usual.", "她比平时起得早。", "初中"],
    ],
    # ---------------- V ----------------
    "valuable": [
        ["adj.", "贵重的；值钱的", "The watch is very valuable.", "这块手表很贵重。", "初中"],
        ["adj.", "有价值的；有用的", "Your advice is very valuable to me.", "你的建议对我很有价值。", "初中"],
        ["adj.", "（be valuable to/for）对……有价值", "The book is valuable for young readers.", "这本书对年轻读者很有价值。", "高中"],
    ],
    "visit": [
        ["v.", "参观；访问", "We visited the museum yesterday.", "我们昨天参观了博物馆。", "小学"],
        ["n.", "参观；拜访", "This is my first visit to Beijing.", "这是我第一次来北京。", "初中"],
        ["v.", "（visit with）与……闲谈；探望", "She visited with her old friends.", "她与老朋友们叙了叙旧。", "高中"],
    ],
    # ---------------- W ----------------
    "wait": [
        ["v.", "等；等待", "Wait for me at the gate.", "在大门口等我。", "小学"],
        ["v.", "（wait for）等待", "We are waiting for the bus.", "我们在等公共汽车。", "小学"],
        ["v.", "（wait on）服侍；招待", "She waits on customers in a shop.", "她在一家商店招待顾客。", "高中"],
        ["v.", "（can't wait to do）迫不及待", "I can't wait to see you.", "我迫不及待想见到你。", "初中"],
    ],
    "walk": [
        ["v.", "走；步行", "I walk to school every day.", "我每天步行上学。", "小学"],
        ["n.", "散步；步行", "Let us go for a walk after dinner.", "晚饭后我们去散步吧。", "小学"],
        ["v.", "（walk the dog）遛狗", "He walks his dog in the park.", "他在公园遛狗。", "初中"],
        ["v.", "（walk away）走开", "He walked away without saying a word.", "他一句话没说就走开了。", "初中"],
    ],
    "want": [
        ["v.", "想要；希望", "I want a glass of water.", "我想要一杯水。", "小学"],
        ["v.", "（want to do）想要做", "She wants to be a doctor.", "她想当医生。", "小学"],
        ["v.", "（want sb to do）想要某人做", "My mother wants me to study hard.", "我妈妈要我努力学习。", "初中"],
        ["v.", "需要；应该（want doing）", "The room wants cleaning.", "房间需要打扫了。", "高中"],
    ],
    "warm": [
        ["adj.", "温暖的；暖和的", "It is warm today.", "今天很暖和。", "小学"],
        ["v.", "（使）变暖；加热", "Please warm the milk.", "请把牛奶热一热。", "初中"],
        ["adj.", "热情的；热心的", "We received a warm welcome.", "我们受到了热烈的欢迎。", "初中"],
    ],
    "warn": [
        ["v.", "警告；提醒", "The sign warns people to keep off the grass.", "告示提醒人们勿踏草坪。", "初中"],
        ["v.", "（warn sb of/about）警告某人……", "They warned us of the danger.", "他们警告我们有危险。", "初中"],
        ["v.", "（warn sb against doing）警告某人不要做", "He warned me against swimming in the river.", "他警告我不要在河里游泳。", "高中"],
    ],
    "wash": [
        ["v.", "洗；洗涤", "Wash your hands before meals.", "饭前洗手。", "小学"],
        ["v.", "（wash away）冲走", "The flood washed away the bridge.", "洪水冲走了桥。", "初中"],
        ["v.", "（wash up）洗餐具；洗手", "I will wash up after dinner.", "晚饭后我来洗碗。", "初中"],
    ],
    "weak": [
        ["adj.", "虚弱的；无力的", "He felt weak after the illness.", "病后他感到虚弱。", "初中"],
        ["adj.", "（能力）差的；不擅长的（be weak in）", "She is weak in maths.", "她数学不好。", "初中"],
        ["adj.", "（茶、咖啡）淡的；（光）微弱的", "The tea is too weak.", "这茶太淡了。", "初中"],
    ],
    "wear": [
        ["v.", "穿；戴", "She wears a red coat today.", "她今天穿着一件红上衣。", "小学"],
        ["v.", "（wear out）穿破；使疲惫", "He wore out his shoes in a month.", "他一个月就把鞋穿破了。", "初中"],
        ["v.", "（wear off）逐渐消失", "The pain wore off after an hour.", "一小时后疼痛逐渐消失了。", "高中"],
    ],
    "weigh": [
        ["v.", "称……的重量", "The doctor weighed the baby.", "医生给婴儿称了体重。", "初中"],
        ["v.", "重（若干）", "The box weighs ten kilos.", "这个箱子重十公斤。", "初中"],
        ["v.", "权衡；考虑", "She weighed the pros and cons carefully.", "她仔细权衡了利弊。", "高中"],
    ],
    "wet": [
        ["adj.", "湿的；潮湿的", "My shoes are wet from the rain.", "我的鞋被雨淋湿了。", "小学"],
        ["v.", "弄湿；使湿", "He wet his face with cold water.", "他用冷水弄湿了脸。", "初中"],
        ["adj.", "（天气）下雨的；多雨的", "It was the wettest summer in years.", "那是多年来雨水最多的夏天。", "初中"],
    ],
    "whole": [
        ["adj.", "全部的；整个的", "He ate the whole cake.", "他把整个蛋糕都吃了。", "小学"],
        ["n.", "整体；全部", "The whole of the class went to the park.", "全班同学都去了公园。", "初中"],
        ["adj.", "（on the whole）总的来说", "On the whole, the plan is good.", "总的来说，这个计划不错。", "高中"],
    ],
    "wide": [
        ["adj.", "宽的；宽阔的", "The river is very wide.", "这条河很宽。", "小学"],
        ["adv.", "充分地；广泛地", "The door was wide open.", "门大开着。", "初中"],
        ["adj.", "广泛的；各种各样的", "He has a wide range of interests.", "他兴趣广泛。", "高中"],
    ],
    "wild": [
        ["adj.", "野生的；野的", "Wild animals live in the forest.", "野生动物生活在森林里。", "初中"],
        ["adj.", "（自然）荒凉的；未开发的", "They travelled through the wild mountains.", "他们穿越了荒山。", "高中"],
        ["adj.", "（in the wild）在野外", "Pandas live in the wild in China.", "熊猫在中国生活在野外。", "初中"],
        ["adj.", "狂热的；疯狂的", "The fans went wild with joy.", "球迷们欣喜若狂。", "高中"],
    ],
    "win": [
        ["v.", "赢；获胜", "Our team won the match.", "我们队赢了比赛。", "小学"],
        ["v.", "赢得；获得", "She won first prize in the contest.", "她在比赛中获得了一等奖。", "初中"],
        ["v.", "（win over）说服；争取过来", "He won over the audience with his speech.", "他的演讲赢得了观众的心。", "高中"],
    ],
    "wish": [
        ["v.", "希望；但愿", "I wish you a happy birthday.", "祝你生日快乐。", "小学"],
        ["v.", "（wish to do）想要做", "I wish to see the manager.", "我想见经理。", "初中"],
        ["v.", "（wish that）但愿（虚拟语气）", "I wish I could fly.", "但愿我能飞。", "高中"],
        ["n.", "愿望；祝愿", "Best wishes to you!", "祝你一切顺利！", "小学"],
    ],
    "worry": [
        ["v.", "担心；发愁", "Don't worry about the exam.", "别担心考试。", "小学"],
        ["v.", "（worry about）为……担心", "My mother worries about my health.", "我妈妈担心我的健康。", "初中"],
        ["n.", "忧虑；烦恼", "He is a constant worry to his parents.", "他总是让父母操心。", "高中"],
        ["v.", "（worry sb）使某人担心", "The noise worried the old man.", "这噪声让老人很不安。", "高中"],
    ],
    "write": [
        ["v.", "写；书写", "Write your name on the paper.", "把名字写在纸上。", "小学"],
        ["v.", "（write to）给……写信", "I wrote to my friend last week.", "我上周给朋友写了信。", "小学"],
        ["v.", "（write down）写下；记下", "Write down the new words.", "把新单词记下来。", "初中"],
        ["v.", "写作；著述", "She writes stories for children.", "她为孩子们写故事。", "初中"],
    ],
    "wrong": [
        ["adj.", "错误的；不对的", "Your answer is wrong.", "你的答案错了。", "小学"],
        ["adj.", "（be wrong with）出毛病；不正常", "What is wrong with you?", "你怎么了？", "初中"],
        ["adv.", "错误地；不正确地", "You spelled the word wrong.", "你把这个词拼错了。", "初中"],
        ["n.", "（in the wrong）有过错", "He was in the wrong and said sorry.", "他错了，道了歉。", "高中"],
    ],
    # ---------------- Y ----------------
    "young": [
        ["adj.", "年轻的；幼小的", "My mother is still young.", "我母亲还很年轻。", "小学"],
        ["adj.", "（the young）年轻人", "The young should respect the old.", "年轻人应该尊敬老人。", "初中"],
        ["adj.", "（young and old）老老少少", "People young and old came to the show.", "老老少少都来看了演出。", "初中"],
    ],
}
