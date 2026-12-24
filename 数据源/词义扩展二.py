# -*- coding: utf-8 -*-
"""一词多义 · 第二批扩展（v1.0 模块①）：动词 / 名词的高频多义词

与 `词义.py` 同结构：{ 单词: [[词性, 中文义项, 英文例句, 中文翻译, 学段], ...] }
由 `词义.py` 末尾并入（SENSES.update）；单词必须都在分级词库中（检查.py 会核对）。
"""

MORE_SENSES_2 = {
    # ---------------- 动词 ----------------
    "accept": [
        ["v.", "接受；收下", "She accepted the gift with a smile.", "她微笑着收下了礼物。", "初中"],
        ["v.", "同意；认可", "He accepted my invitation to dinner.", "他接受了我的晚餐邀请。", "初中"],
        ["v.", "承担（责任）；承认（事实）", "You must accept the result of the game.", "你必须接受比赛的结果。", "高中"],
    ],
    "achieve": [
        ["v.", "实现；达到（目标）", "She achieved her goal at last.", "她终于实现了自己的目标。", "初中"],
        ["v.", "取得（成功、成绩）", "He achieved great success in science.", "他在科学上取得了巨大成功。", "初中"],
        ["v.", "完成；做到", "We achieved what we had planned.", "我们完成了计划要做的事。", "高中"],
    ],
    "advise": [
        ["v.", "建议；劝告", "The doctor advised him to take a rest.", "医生建议他休息。", "初中"],
        ["v.", "（advise sb to do）建议某人做", "I advise you to think it over.", "我建议你仔细考虑一下。", "初中"],
        ["v.", "（advise on）就……提供咨询", "She advises the company on law.", "她为公司提供法律咨询。", "高中"],
    ],
    "affect": [
        ["v.", "影响", "The weather affects our mood.", "天气影响我们的心情。", "初中"],
        ["v.", "（疾病）侵袭；使感染", "The disease affected his lungs.", "这种病侵袭了他的肺部。", "高中"],
        ["v.", "使感动；使悲伤", "We were deeply affected by the story.", "我们被这个故事深深打动了。", "高中"],
    ],
    "aim": [
        ["n.", "目标；目的", "Our aim is to finish the work on time.", "我们的目标是按时完成工作。", "初中"],
        ["v.", "瞄准；对准", "He aimed at the target and fired.", "他瞄准靶子开了枪。", "初中"],
        ["v.", "（aim to do）旨在；力求", "The project aims to help poor children.", "这个项目旨在帮助贫困儿童。", "高中"],
    ],
    "announce": [
        ["v.", "宣布；宣告", "The school announced the result of the exam.", "学校公布了考试成绩。", "初中"],
        ["v.", "（广播）通知；播报", "The loudspeaker announced the train's arrival.", "扩音器播报了列车到站的通知。", "高中"],
        ["v.", "表明；显示", "The dark clouds announced a coming storm.", "乌云预示着暴风雨即将来临。", "高中"],
    ],
    "apologize": [
        ["v.", "道歉；认错", "He apologized to her for being late.", "他因迟到向她道歉。", "初中"],
        ["v.", "（apologize for）为……道歉", "She apologized for breaking the cup.", "她为打碎杯子道了歉。", "初中"],
    ],
    "apply": [
        ["v.", "申请；请求", "He applied for a job in the bank.", "他申请了银行的一份工作。", "初中"],
        ["v.", "应用；运用", "We should apply theory to practice.", "我们应该把理论应用于实践。", "初中"],
        ["v.", "（apply to）适用于；向……申请", "This rule applies to all students.", "这条规则适用于所有学生。", "高中"],
        ["v.", "涂；敷", "Apply the medicine to the wound twice a day.", "把药涂在伤口上，一天两次。", "高中"],
    ],
    "argue": [
        ["v.", "争论；争辩", "They argued about the price for an hour.", "他们为价格争论了一个小时。", "初中"],
        ["v.", "主张；认为", "He argues that reading is very important.", "他认为阅读非常重要。", "高中"],
        ["v.", "（argue with）与……争吵", "Don't argue with your parents.", "不要和父母争吵。", "初中"],
    ],
    "arrange": [
        ["v.", "安排；筹备", "The teacher arranged a visit to the museum.", "老师安排了一次博物馆参观。", "初中"],
        ["v.", "整理；排列", "Please arrange the books on the shelf.", "请把书架上的书整理好。", "初中"],
        ["v.", "（arrange for sb to do）安排某人做", "We arranged for a car to meet you.", "我们安排了一辆车去接你。", "高中"],
    ],
    "attempt": [
        ["v.", "尝试；试图", "He attempted to break the world record.", "他试图打破世界纪录。", "初中"],
        ["n.", "尝试；努力", "She passed the test at the first attempt.", "她第一次尝试就通过了测试。", "高中"],
        ["n.", "（an attempt on）企图；谋害", "There was an attempt on the leader's life.", "有人企图谋害那位领导人。", "拓展"],
    ],
    "attend": [
        ["v.", "出席；参加", "All the students attended the meeting.", "所有学生都参加了会议。", "初中"],
        ["v.", "（attend to）照顾；处理", "The nurse attended to the sick child.", "护士照料着生病的孩子。", "高中"],
        ["v.", "上（学）；听（课）", "She attends a school near her home.", "她在离家不远的一所学校上学。", "初中"],
    ],
    "attract": [
        ["v.", "吸引；引起（注意）", "The film attracted a large audience.", "这部电影吸引了大批观众。", "初中"],
        ["v.", "（be attracted to）被……吸引", "Many tourists are attracted to the old town.", "许多游客被这座古镇吸引。", "初中"],
        ["v.", "吸引（异性/动物）", "The flowers attract bees.", "花儿吸引蜜蜂。", "高中"],
    ],
    "avoid": [
        ["v.", "避免；防止", "We should avoid making the same mistake.", "我们应该避免犯同样的错误。", "初中"],
        ["v.", "躲开；避开", "He avoided me all day.", "他一整天都躲着我。", "初中"],
        ["v.", "（avoid doing）避免做", "Try to avoid eating too much sugar.", "尽量避免吃太多糖。", "初中"],
    ],
    "base": [
        ["n.", "基础；基地", "The city is an important industrial base.", "这座城市是重要的工业基地。", "初中"],
        ["v.", "（base ... on）以……为基础", "The film is based on a true story.", "这部电影根据真实故事改编。", "高中"],
        ["n.", "（base）底部；基底", "The base of the cup is broken.", "杯子的底部坏了。", "初中"],
    ],
    "blame": [
        ["v.", "责备；指责", "Don't blame him for the mistake.", "不要因这个错误责备他。", "初中"],
        ["v.", "（be to blame）应受责备；有责任", "Who is to blame for the accident?", "这起事故谁应负责？", "高中"],
        ["n.", "责任；过失", "He took the blame for the failure.", "他为失败承担了责任。", "高中"],
    ],
    "borrow": [
        ["v.", "借入；借来", "May I borrow your ruler?", "我可以借用一下你的尺子吗？", "小学"],
        ["v.", "（borrow ... from）向……借", "I borrowed a book from the library.", "我从图书馆借了一本书。", "初中"],
        ["v.", "借用（词语、方法）", "English borrowed many words from French.", "英语借用了许多法语词。", "高中"],
    ],
    "celebrate": [
        ["v.", "庆祝；庆贺", "We celebrated her birthday with a party.", "我们用一场聚会庆祝她的生日。", "初中"],
        ["v.", "歌颂；赞美", "The poem celebrates the beauty of nature.", "这首诗赞美了大自然的美。", "高中"],
    ],
    "challenge": [
        ["n.", "挑战；难题", "Learning a new language is a challenge.", "学一门新语言是一项挑战。", "初中"],
        ["v.", "向……挑战；对……提出质疑", "He challenged me to a game of chess.", "他向我挑战下一盘棋。", "初中"],
        ["v.", "考验；激发", "The job challenges his ability.", "这项工作考验他的能力。", "高中"],
    ],
    "claim": [
        ["v.", "声称；宣称", "He claimed that he had seen a UFO.", "他声称自己见过不明飞行物。", "初中"],
        ["v.", "认领；索取", "Please claim your bag at the office.", "请到办公室认领你的包。", "高中"],
        ["n.", "要求；索赔", "She made a claim for the lost luggage.", "她对丢失的行李提出了索赔。", "高中"],
    ],
    "combine": [
        ["v.", "（使）结合；联合", "The two schools combined into one.", "两所学校合并成了一所。", "初中"],
        ["v.", "（combine ... with）把……与……结合", "We should combine theory with practice.", "我们应该把理论与实践结合起来。", "初中"],
        ["v.", "兼有；兼备", "The old man combines wisdom with kindness.", "这位老人兼具智慧与善良。", "高中"],
    ],
    "complain": [
        ["v.", "抱怨；发牢骚", "He often complains about the food.", "他常抱怨饭菜不好。", "初中"],
        ["v.", "（complain of）诉说（病痛）", "She complained of a headache.", "她说自己头痛。", "高中"],
        ["v.", "投诉；控告", "He complained to the manager about the service.", "他向经理投诉服务太差。", "高中"],
    ],
    "concentrate": [
        ["v.", "集中（注意力）；专心", "Concentrate on your work, please.", "请专心工作。", "初中"],
        ["v.", "（把……）集中；聚集", "The troops were concentrated near the border.", "部队集结在边境附近。", "高中"],
        ["v.", "（concentrate on）全神贯注于", "She concentrated on solving the problem.", "她全神贯注地解题。", "初中"],
    ],
    "conclude": [
        ["v.", "得出结论；推断", "From the facts we can conclude that he is honest.", "从这些事实我们可以断定他是诚实的。", "高中"],
        ["v.", "结束；终止", "The meeting concluded at six.", "会议六点结束。", "初中"],
        ["v.", "（conclude with）以……结束", "He concluded his speech with a story.", "他讲了一个故事作为演讲的结尾。", "高中"],
    ],
    "confuse": [
        ["v.", "使困惑；把……弄糊涂", "The question confused all of us.", "这个问题把我们都弄糊涂了。", "初中"],
        ["v.", "混淆；弄错", "Don't confuse the two words.", "不要把这两个词混淆了。", "初中"],
        ["v.", "（be confused about）对……感到困惑", "She was confused about the answer.", "她对答案感到困惑。", "初中"],
    ],
    "connect": [
        ["v.", "连接；连结", "The road connects the two villages.", "这条路连接着两个村庄。", "初中"],
        ["v.", "（connect with）与……有联系", "The case is connected with the bank.", "这个案子与那家银行有联系。", "高中"],
        ["v.", "（电源、电话）接通", "Please connect me to the manager.", "请帮我接通经理的电话。", "高中"],
    ],
    "consider": [
        ["v.", "考虑；细想", "We are considering moving to another city.", "我们在考虑搬到另一个城市。", "初中"],
        ["v.", "认为；把……看作", "We consider him a good friend.", "我们把他看作好朋友。", "初中"],
        ["v.", "（consider doing）考虑做", "She considered taking the job.", "她考虑接受这份工作。", "初中"],
        ["v.", "顾及；体谅", "You should consider the feelings of others.", "你应该顾及别人的感受。", "高中"],
    ],
    "contain": [
        ["v.", "包含；含有", "The box contains old books and toys.", "箱子里装着旧书和玩具。", "初中"],
        ["v.", "容纳；装得下", "The bottle contains one litre of water.", "这个瓶子能装一升水。", "初中"],
        ["v.", "抑制；控制（情绪）", "She could not contain her joy.", "她抑制不住自己的喜悦。", "高中"],
    ],
    "continue": [
        ["v.", "继续；持续", "The rain continued all day.", "雨下了一整天。", "小学"],
        ["v.", "（continue to do / doing）继续做", "We continued to work after lunch.", "午饭后我们继续工作。", "初中"],
        ["v.", "（continue with）继续（某事）", "Let us continue with the lesson.", "我们继续上课吧。", "初中"],
    ],
    "contribute": [
        ["v.", "贡献；捐献", "Everyone contributed some money to the school.", "每个人都为学校捐了一些钱。", "初中"],
        ["v.", "（contribute to）促成；有助于", "Hard work contributed to his success.", "努力促成了他的成功。", "高中"],
        ["v.", "投稿；撰稿", "She contributed articles to the newspaper.", "她给报纸投稿。", "高中"],
    ],
    "correct": [
        ["adj.", "正确的；对的", "Your answer is correct.", "你的答案是正确的。", "小学"],
        ["v.", "改正；纠正", "The teacher corrected the mistakes in my homework.", "老师改正了我作业里的错误。", "初中"],
        ["v.", "批改；修改", "Please correct your paper before you hand it in.", "交卷前请先检查修改。", "初中"],
    ],
    "create": [
        ["v.", "创造；创作", "The artist created a beautiful painting.", "这位艺术家创作了一幅美丽的画。", "初中"],
        ["v.", "创建；创立", "They created a new club at school.", "他们在学校创建了一个新社团。", "初中"],
        ["v.", "造成；引起", "The noise created a lot of trouble.", "这噪声造成了很多麻烦。", "高中"],
    ],
    "decide": [
        ["v.", "决定；决心", "She decided to study abroad.", "她决定出国留学。", "初中"],
        ["v.", "（decide on）选定；决定", "They decided on a name for the baby.", "他们为宝宝选定了名字。", "初中"],
        ["v.", "断定；判定", "The judge decided the case in his favour.", "法官判定他胜诉。", "高中"],
    ],
    "delay": [
        ["v.", "推迟；延期", "The sports meeting was delayed by the rain.", "运动会因雨延期。", "初中"],
        ["v.", "耽搁；耽误", "The train was delayed for an hour.", "火车晚点了一小时。", "初中"],
        ["n.", "延迟；耽搁", "We apologize for the delay.", "我们为延误表示歉意。", "高中"],
    ],
    "deliver": [
        ["v.", "递送；投递", "The postman delivers letters every morning.", "邮递员每天早上送信。", "初中"],
        ["v.", "发表（演讲）；宣布", "He delivered a speech at the meeting.", "他在会上发表了演讲。", "高中"],
        ["v.", "接生；分娩", "The doctor delivered the baby safely.", "医生安全地接生了婴儿。", "拓展"],
    ],
    "demand": [
        ["v.", "要求；需要", "The workers demanded better pay.", "工人们要求提高工资。", "初中"],
        ["n.", "要求；需求", "There is a great demand for fresh water.", "对淡水的需求很大。", "高中"],
        ["v.", "（demand to do）要求做", "She demanded to see the manager.", "她要求见经理。", "高中"],
    ],
    "deny": [
        ["v.", "否认；否定", "He denied taking the money.", "他否认拿了钱。", "初中"],
        ["v.", "拒绝给予；拒绝", "The club denied him membership.", "俱乐部拒绝了他的会员申请。", "高中"],
        ["v.", "（deny doing）否认做过", "She denied breaking the window.", "她否认打破了窗户。", "高中"],
    ],
    "describe": [
        ["v.", "描述；描写", "Can you describe the man you saw?", "你能描述一下你看到的那个人吗？", "初中"],
        ["v.", "把……称作；形容", "He described the trip as wonderful.", "他把这次旅行形容为非常美妙。", "高中"],
        ["v.", "（describe ... to）向……描述", "She described the accident to the police.", "她向警察描述了事故经过。", "初中"],
    ],
    "deserve": [
        ["v.", "值得；应得", "You deserve to win the prize.", "你应该获奖。", "初中"],
        ["v.", "（deserve doing）值得被……", "The book deserves reading twice.", "这本书值得读两遍。", "高中"],
        ["v.", "应受（惩罚等）", "He deserves to be punished.", "他应该受到惩罚。", "初中"],
    ],
    "design": [
        ["v.", "设计；构思", "She designed the poster for the show.", "她为演出设计了海报。", "初中"],
        ["n.", "设计；图案", "The dress has a beautiful design.", "这条裙子的图案很美。", "初中"],
        ["v.", "（be designed for）为……而设计", "The course is designed for beginners.", "这门课是为初学者设计的。", "高中"],
    ],
    "destroy": [
        ["v.", "破坏；毁坏", "The fire destroyed the whole building.", "大火烧毁了整座大楼。", "初中"],
        ["v.", "消灭；摧毁", "The soldiers destroyed the enemy's bridge.", "士兵们炸毁了敌人的桥。", "初中"],
        ["v.", "（希望、信心）破灭", "The bad news destroyed his hope.", "这个坏消息使他的希望破灭了。", "高中"],
    ],
    "determine": [
        ["v.", "决定；确定", "The weather will determine our plan.", "天气将决定我们的计划。", "初中"],
        ["v.", "（be determined to do）决心做", "She is determined to become a doctor.", "她决心成为一名医生。", "初中"],
        ["v.", "查明；测定", "The police are trying to determine the cause.", "警方正设法查明原因。", "高中"],
    ],
    "direct": [
        ["adj.", "直接的；径直的", "There is a direct flight to Beijing.", "有一班直飞北京的航班。", "初中"],
        ["v.", "指导；导演", "He directed the film last year.", "他去年导演了这部电影。", "初中"],
        ["v.", "（direct sb to）指路；指引", "The policeman directed us to the station.", "警察给我们指了去车站的路。", "初中"],
        ["adj.", "坦率的；直截了当的", "She gave a direct answer to the question.", "她直截了当地回答了问题。", "高中"],
    ],
    "disagree": [
        ["v.", "不同意；有分歧", "I disagree with you on this point.", "在这点上我不同意你。", "初中"],
        ["v.", "（disagree with）与……不一致；不适合", "The climate disagrees with me.", "这气候对我不适合。", "高中"],
        ["v.", "（食物）使不舒服", "Rich food disagrees with my stomach.", "油腻的食物让我胃不舒服。", "高中"],
    ],
    "disappear": [
        ["v.", "消失；不见了", "The sun disappeared behind the clouds.", "太阳消失在云层后面。", "小学"],
        ["v.", "失踪；不见踪影", "My keys have disappeared.", "我的钥匙不见了。", "初中"],
        ["v.", "灭绝；消亡", "Many old customs have disappeared.", "许多旧习俗已经消失了。", "高中"],
    ],
    "disappoint": [
        ["v.", "使失望；使扫兴", "The result disappointed us all.", "这个结果让我们都很失望。", "初中"],
        ["v.", "（be disappointed at/with）对……失望", "She was disappointed with her score.", "她对自己的分数感到失望。", "初中"],
        ["v.", "（hope）落空；未能实现", "The film disappointed our expectations.", "这部电影没有达到我们的期望。", "高中"],
    ],
    "dislike": [
        ["v.", "不喜欢；厌恶", "He dislikes getting up early.", "他不喜欢早起。", "初中"],
        ["n.", "厌恶；反感", "She has a dislike of cold weather.", "她讨厌寒冷的天气。", "高中"],
        ["v.", "（dislike doing）不喜欢做", "I dislike waiting in line.", "我不喜欢排队。", "初中"],
    ],
    "display": [
        ["v.", "展示；陈列", "The shop displays new clothes in the window.", "商店在橱窗里展示新衣服。", "初中"],
        ["n.", "展览；陈列", "There is a display of old photos in the hall.", "大厅里有一个老照片展。", "初中"],
        ["v.", "显示；表现（情感）", "He displayed great courage in the rescue.", "他在救援中表现出极大的勇气。", "高中"],
    ],
    "divide": [
        ["v.", "分开；划分", "The teacher divided the class into four groups.", "老师把班级分成四组。", "初中"],
        ["v.", "（divide ... by）除", "Ten divided by two is five.", "十除以二等于五。", "初中"],
        ["v.", "（divide ... from）把……与……隔开", "The river divides the city from the village.", "这条河把城市和村庄隔开。", "高中"],
        ["v.", "分配；分享", "They divided the money equally.", "他们平分了这笔钱。", "初中"],
    ],
    "doubt": [
        ["v.", "怀疑；不相信", "I doubt whether he will come.", "我怀疑他是否会来。", "初中"],
        ["n.", "怀疑；疑问", "There is no doubt about his ability.", "他的能力毫无疑问。", "初中"],
        ["v.", "（doubt that）怀疑……", "I don't doubt that he is honest.", "我毫不怀疑他是诚实的。", "高中"],
    ],
    "earn": [
        ["v.", "赚得；挣得", "He earns a living by driving.", "他靠开车谋生。", "初中"],
        ["v.", "赢得；博得", "She earned the respect of her classmates.", "她赢得了同学们的尊敬。", "初中"],
        ["v.", "（earn a living）谋生", "They earn a living by fishing.", "他们靠捕鱼为生。", "初中"],
    ],
    "encourage": [
        ["v.", "鼓励；激励", "The teacher encouraged us to ask questions.", "老师鼓励我们提问。", "初中"],
        ["v.", "（encourage sb to do）鼓励某人做", "My parents encouraged me to learn music.", "父母鼓励我学音乐。", "初中"],
        ["v.", "促进；助长", "Warm weather encourages the growth of plants.", "温暖的天气促进植物生长。", "高中"],
    ],
    "enjoy": [
        ["v.", "享受；喜爱", "The children enjoy playing in the snow.", "孩子们喜欢在雪地里玩。", "初中"],
        ["v.", "（enjoy doing）喜欢做", "She enjoys reading English stories.", "她喜欢读英语故事。", "初中"],
        ["v.", "享有（权利、乐趣）", "We enjoyed a good view of the lake.", "我们欣赏了湖面的美景。", "初中"],
    ],
    "ensure": [
        ["v.", "确保；保证", "Please ensure that the door is locked.", "请确保门锁好了。", "高中"],
        ["v.", "（ensure sb sth）保证某人得到", "The school ensures every child a place.", "学校保证每个孩子都有学位。", "高中"],
        ["v.", "（ensure against）使免受；防止", "The rules ensure against cheating.", "这些规则防止作弊。", "拓展"],
    ],
    "establish": [
        ["v.", "建立；创办", "The school was established in 1950.", "这所学校创建于 1950 年。", "初中"],
        ["v.", "确立；使立足", "He established himself as a writer.", "他确立了自己作为作家的地位。", "高中"],
        ["v.", "确认；查明（事实）", "The police established the facts of the case.", "警方查明了案件的事实。", "高中"],
    ],
    "estimate": [
        ["v.", "估计；估价", "We estimate the cost at 500 yuan.", "我们估计费用为五百元。", "初中"],
        ["n.", "估计；估价", "According to a rough estimate, the work will take a week.", "粗略估计，这项工作要花一周。", "高中"],
        ["v.", "（estimate that）估计……", "They estimated that the trip would take three days.", "他们估计旅程需要三天。", "高中"],
    ],
    "examine": [
        ["v.", "检查；细查", "The doctor examined my eyes carefully.", "医生仔细检查了我的眼睛。", "初中"],
        ["v.", "考查；测试", "The teacher examined the students in English.", "老师对学生进行了英语测试。", "高中"],
        ["v.", "审查；调查", "The police examined the scene of the accident.", "警方调查了事故现场。", "高中"],
    ],
    "exchange": [
        ["v.", "交换；互换", "We exchanged addresses at the party.", "我们在聚会上交换了地址。", "初中"],
        ["n.", "交换；交流", "The two schools have a student exchange programme.", "这两所学校有一个学生交流项目。", "高中"],
        ["v.", "（exchange ... for）把……换成", "Can I exchange this shirt for a larger one?", "我能把这件衬衫换成大一号的吗？", "初中"],
    ],
    "exist": [
        ["v.", "存在；有", "Does life exist on other planets?", "其他星球上存在生命吗？", "初中"],
        ["v.", "生存；活着", "They cannot exist without water.", "没有水他们就无法生存。", "高中"],
        ["v.", "（exist on）靠……生活", "He exists on a small income.", "他靠微薄的收入生活。", "拓展"],
    ],
    "expand": [
        ["v.", "扩大；扩展", "The company plans to expand its business.", "公司计划扩展业务。", "初中"],
        ["v.", "膨胀；张开", "Metal expands when it is heated.", "金属受热会膨胀。", "高中"],
        ["v.", "（expand on）详述；阐述", "Could you expand on that point?", "你能详细说明那一点吗？", "高中"],
    ],
    "experience": [
        ["n.", "经验；经历", "She has much experience in teaching.", "她教学经验丰富。", "初中"],
        ["v.", "经历；体验", "We experienced a hard winter last year.", "我们去年经历了一个艰难的冬天。", "初中"],
        ["n.", "（an experience）经历；遭遇", "Travelling alone was a new experience for me.", "独自旅行对我来说是一次新经历。", "初中"],
    ],
    "explore": [
        ["v.", "探索；探险", "They explored the cave carefully.", "他们小心地探索了那个洞穴。", "初中"],
        ["v.", "探讨；研究", "The book explores the cause of the war.", "这本书探讨了战争的起因。", "高中"],
        ["v.", "（explore for）勘探", "The company is exploring for oil.", "这家公司正在勘探石油。", "高中"],
    ],
    # ---------------- 名词 ----------------
    "area": [
        ["n.", "地区；区域", "This is a busy area of the city.", "这是城里一个繁华的地区。", "初中"],
        ["n.", "面积", "The area of the room is twenty square metres.", "这个房间的面积是二十平方米。", "初中"],
        ["n.", "领域；方面", "She is an expert in this area.", "她是这个领域的专家。", "高中"],
    ],
    "case": [
        ["n.", "情况；事例", "In that case, we should leave early.", "那样的话，我们应该早点出发。", "初中"],
        ["n.", "案件；案子", "The police are looking into the case.", "警方正在调查这个案子。", "初中"],
        ["n.", "箱子；盒子", "She put the glasses in a case.", "她把眼镜放进了眼镜盒。", "初中"],
        ["n.", "（in case）以防；万一", "Take an umbrella in case it rains.", "带把伞，以防下雨。", "初中"],
    ],
    "chance": [
        ["n.", "机会；可能性", "This is a good chance to learn English.", "这是学英语的好机会。", "初中"],
        ["n.", "（by chance）偶然；碰巧", "I met him by chance in the street.", "我在街上偶然遇见了他。", "初中"],
        ["n.", "可能性；几率", "There is a chance of rain tomorrow.", "明天可能会下雨。", "初中"],
    ],
    "company": [
        ["n.", "公司", "My father works in a company.", "我父亲在一家公司工作。", "小学"],
        ["n.", "陪伴；作伴", "I enjoy the company of old friends.", "我喜欢老朋友的陪伴。", "高中"],
        ["n.", "（keep sb company）陪伴某人", "I will keep you company.", "我来陪你。", "初中"],
    ],
    "course": [
        ["n.", "课程；学科", "She is taking an English course.", "她正在上一门英语课程。", "初中"],
        ["n.", "过程；进程", "The course of the game changed suddenly.", "比赛的进程突然改变了。", "高中"],
        ["n.", "（of course）当然", "Of course you can come with us.", "你当然可以和我们一起来。", "小学"],
        ["n.", "（golf course）球场；跑道", "The race course is two kilometres long.", "赛道有两公里长。", "高中"],
    ],
    "degree": [
        ["n.", "度；度数", "The temperature is thirty degrees today.", "今天气温三十度。", "初中"],
        ["n.", "程度", "To some degree, he is right.", "在某种程度上，他是对的。", "高中"],
        ["n.", "学位", "She has a master's degree in law.", "她拥有法学硕士学位。", "高中"],
    ],
    "duty": [
        ["n.", "责任；义务", "It is our duty to protect the environment.", "保护环境是我们的责任。", "初中"],
        ["n.", "职责；任务", "The nurse is on duty tonight.", "护士今晚值班。", "初中"],
        ["n.", "（on duty）值班；值日", "Who is on duty today?", "今天谁值日？", "初中"],
        ["n.", "关税；税", "The government raised the duty on tobacco.", "政府提高了烟草税。", "拓展"],
    ],
    "example": [
        ["n.", "例子；实例", "Give me an example, please.", "请给我举个例子。", "小学"],
        ["n.", "榜样；模范", "He sets a good example for us.", "他为我们树立了好榜样。", "初中"],
        ["n.", "（for example）例如", "For example, you can use a dictionary.", "例如，你可以用词典。", "初中"],
    ],
    "heart": [
        ["n.", "心脏；心", "My heart was beating fast.", "我的心跳得很快。", "小学"],
        ["n.", "内心；心情", "She thanked us from the bottom of her heart.", "她发自内心地感谢我们。", "初中"],
        ["n.", "（learn by heart）牢记；记住", "The students learned the poem by heart.", "学生们把这首诗背了下来。", "初中"],
        ["n.", "中心；核心", "The hotel is in the heart of the city.", "这家旅馆位于市中心。", "高中"],
    ],
    "job": [
        ["n.", "工作；职业", "He is looking for a new job.", "他正在找一份新工作。", "小学"],
        ["n.", "任务；活计", "Cleaning the room is an easy job.", "打扫房间是件轻松的活儿。", "初中"],
        ["n.", "（a good job）干得好", "You did a good job.", "你干得很好。", "小学"],
    ],
    "lesson": [
        ["n.", "课；一节课", "We have four lessons in the morning.", "我们上午有四节课。", "小学"],
        ["n.", "教训；经验", "The accident taught him a lesson.", "这次事故给了他一个教训。", "初中"],
        ["n.", "（lesson）课本中的一课；课程", "We are learning Lesson Five.", "我们正在学第五课。", "小学"],
    ],
    "line": [
        ["n.", "线；绳", "The box is tied with a line.", "箱子用绳子捆着。", "小学"],
        ["n.", "队列；排", "Please stand in line.", "请排队。", "小学"],
        ["n.", "线路；电话线", "The line is busy.", "电话占线。", "初中"],
        ["n.", "（in line with）与……一致", "His actions are in line with his words.", "他言行一致。", "高中"],
    ],
    "means": [
        ["n.", "方法；手段", "War is never a good means to solve problems.", "战争从来不是解决问题的好办法。", "高中"],
        ["n.", "（by means of）借助；通过", "We express ourselves by means of words.", "我们用词语来表达自己。", "高中"],
        ["n.", "（by all means）当然可以；务必", "By all means, take an umbrella.", "当然，带上把伞吧。", "高中"],
    ],
    "minute": [
        ["n.", "分钟", "There are sixty minutes in an hour.", "一小时有六十分钟。", "小学"],
        ["n.", "片刻；一会儿", "Wait a minute, please.", "请等一下。", "小学"],
        ["n.", "（the minutes）会议记录", "The secretary took the minutes of the meeting.", "秘书做了会议记录。", "拓展"],
    ],
    "power": [
        ["n.", "力量；力", "The power of the storm surprised us.", "暴风雨的力量让我们吃惊。", "初中"],
        ["n.", "权力；势力", "The manager has the power to decide.", "经理有权做决定。", "高中"],
        ["n.", "电；电力", "The power went off suddenly.", "突然停电了。", "初中"],
        ["n.", "能力；本领", "He has the power to make people laugh.", "他有逗人发笑的本领。", "高中"],
    ],
    "reason": [
        ["n.", "原因；理由", "Tell me the reason for your absence.", "告诉我你缺席的原因。", "初中"],
        ["n.", "理性；道理", "There is a lot of reason in his words.", "他的话很有道理。", "高中"],
        ["n.", "（the reason why）……的原因", "The reason why he left is unknown.", "他离开的原因不明。", "初中"],
    ],
    "rule": [
        ["n.", "规则；规定", "We must follow the school rules.", "我们必须遵守校规。", "小学"],
        ["v.", "统治；管理", "The king ruled the country for forty years.", "国王统治这个国家四十年。", "初中"],
        ["n.", "（as a rule）通常；一般来说", "As a rule, I get up at six.", "我通常六点起床。", "高中"],
        ["v.", "（rule out）排除", "The police did not rule out murder.", "警方没有排除谋杀的可能。", "拓展"],
    ],
    "shape": [
        ["n.", "形状；外形", "The cake is in the shape of a heart.", "这个蛋糕是心形的。", "小学"],
        ["v.", "塑造；使成形", "He shaped the clay into a small boat.", "他把黏土捏成了一只小船。", "初中"],
        ["n.", "（in good shape）状况良好", "The old bike is still in good shape.", "这辆旧自行车状况还很好。", "高中"],
        ["v.", "（shape）影响；决定……的形成", "Childhood experiences shape our character.", "童年经历塑造我们的性格。", "高中"],
    ],
    "sight": [
        ["n.", "视力；看见", "She lost her sight in an accident.", "她在一场事故中失明了。", "初中"],
        ["n.", "景象；风景", "The sunrise was a beautiful sight.", "日出是美丽的景象。", "初中"],
        ["n.", "（catch sight of）看见；瞥见", "I caught sight of her in the crowd.", "我在人群中瞥见了她。", "高中"],
        ["n.", "（out of sight）看不见", "The train was soon out of sight.", "火车很快消失在视野之外。", "初中"],
    ],
    "space": [
        ["n.", "太空；宇宙", "They want to travel in space.", "他们想遨游太空。", "初中"],
        ["n.", "空间；空地", "There is not enough space for a desk.", "没有足够的地方放书桌。", "初中"],
        ["n.", "（in space）在空间上；在太空中", "The two stars are far apart in space.", "这两颗星在太空中相距很远。", "高中"],
    ],
    "speed": [
        ["n.", "速度", "The car is running at full speed.", "这辆车正全速行驶。", "初中"],
        ["v.", "（speed up）加速", "We must speed up, or we will be late.", "我们必须加快速度，否则要迟到了。", "初中"],
        ["n.", "（at a speed of）以……的速度", "The train runs at a speed of 300 km an hour.", "火车以每小时三百公里的速度行驶。", "初中"],
    ],
    "stage": [
        ["n.", "阶段；时期", "The plan is still at an early stage.", "这项计划还处于初期阶段。", "初中"],
        ["n.", "舞台", "The actors stood on the stage.", "演员们站在舞台上。", "初中"],
        ["v.", "上演；举办", "They staged a play in the school hall.", "他们在学校礼堂上演了一出戏。", "高中"],
    ],
    "story": [
        ["n.", "故事；小说", "Tell me a story, Grandpa.", "爷爷，给我讲个故事吧。", "小学"],
        ["n.", "（新闻）报道；消息", "The newspaper carried the story on its front page.", "报纸在头版刊登了这条报道。", "高中"],
        ["n.", "（the story of）……的来历", "The building has a long story.", "这座建筑有很长的历史。", "高中"],
    ],
    "term": [
        ["n.", "学期", "We have a sports meeting each term.", "我们每学期都有运动会。", "初中"],
        ["n.", "术语；词语", "This is a technical term in science.", "这是科学上的一个专业术语。", "高中"],
        ["n.", "（in terms of）就……而言", "In terms of price, this one is better.", "就价格而言，这个更好。", "高中"],
        ["n.", "（terms）条件；条款", "We agreed to the terms of the contract.", "我们同意了合同的条款。", "高中"],
    ],
    "thought": [
        ["n.", "想法；思想", "She had a sudden thought.", "她突然有了一个想法。", "初中"],
        ["n.", "思考；考虑", "He sat there deep in thought.", "他坐在那里陷入沉思。", "初中"],
        ["n.", "（on second thoughts）重新考虑后", "On second thoughts, I will stay.", "重新考虑后，我决定留下。", "高中"],
    ],
    "trouble": [
        ["n.", "麻烦；困难", "I am sorry to give you so much trouble.", "很抱歉给您添了这么多麻烦。", "初中"],
        ["n.", "疾病；故障", "He has heart trouble.", "他有心脏病。", "初中"],
        ["v.", "使烦恼；麻烦", "May I trouble you to open the door?", "麻烦您开一下门好吗？", "初中"],
        ["n.", "（in trouble）处在困境中", "He is in trouble with the police.", "他惹上了警察的麻烦。", "初中"],
    ],
    "value": [
        ["n.", "价值；价格", "The value of the painting is very high.", "这幅画的价值很高。", "初中"],
        ["n.", "（values）价值观；准则", "We should respect the values of others.", "我们应该尊重别人的价值观。", "高中"],
        ["v.", "重视；珍视", "I value your friendship very much.", "我非常珍视你的友谊。", "高中"],
        ["v.", "估价；评价", "They valued the house at one million yuan.", "他们估计这所房子值一百万元。", "拓展"],
    ],
    "voice": [
        ["n.", "嗓音；声音", "She has a sweet voice.", "她的嗓音很甜美。", "小学"],
        ["n.", "（in a loud voice）大声地", "He spoke in a loud voice.", "他大声说话。", "初中"],
        ["n.", "发言权；意见", "Everyone should have a voice in the decision.", "在作决定时每个人都应有发言权。", "高中"],
    ],
    "weight": [
        ["n.", "重量；体重", "What is the weight of this box?", "这个箱子有多重？", "初中"],
        ["n.", "（put on weight）增加体重", "She has put on a lot of weight.", "她体重增加了不少。", "初中"],
        ["n.", "分量；重要性", "His words carry great weight.", "他的话很有分量。", "高中"],
    ],
    "world": [
        ["n.", "世界；地球", "There are seven continents in the world.", "世界上有七大洲。", "小学"],
        ["n.", "（the world of）……界；领域", "He is famous in the world of music.", "他在音乐界很有名。", "初中"],
        ["n.", "（all over the world）全世界", "People from all over the world visit the city.", "来自世界各地的人参观这座城市。", "小学"],
    ],
}
