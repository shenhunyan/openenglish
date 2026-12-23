# -*- coding: utf-8 -*-
"""语法：时态、语态、非谓语、从句、情态动词、特殊句式、主谓一致、介词与连词

口径：以《义务教育英语课程标准（2022）》语法项目表 + 中小学教材通行体系为准，
例句自撰，覆盖中考 / 高考基本语法考点。每项供「语法」视图展示与组卷台出题。
"""

# 时态：十六式（初中 8 种 + 高中完成进行/过去将来）
# [名称, 结构（第三人称单数/示例动词 do）, 用法, 标志词, 例句]
TENSES = [
 ['一般现在时', 'do / does / am-is-are', '经常性、习惯性动作；客观事实与真理；按计划将要发生的动作（时刻表）', 'always, usually, often, every day, on Sundays', 'He plays football every weekend. The earth goes around the sun.', '初中'],
 ['一般过去时', 'did / was-were', '过去某时刻的动作或状态；过去常发生的动作', 'yesterday, last week, ...ago, in 2020, just now', 'We visited the museum last Sunday.', '初中'],
 ['一般将来时', 'will do / shall do / be going to do', '将来发生的动作或存在的状态；打算、计划；迹象预测', 'tomorrow, next week, in two days, soon', 'It will rain tomorrow. We are going to have a party.', '初中'],
 ['现在进行时', 'am/is/are + doing', '现在正在进行的动作；现阶段正在进行的动作；位移动词表将来', 'now, at the moment, Look!, Listen!, these days', 'Look! The children are playing games.', '初中'],
 ['过去进行时', 'was/were + doing', '过去某一时刻或某段时间正在进行的动作', 'at this time yesterday, when/while, at 8:00 last night', 'I was reading a book when the phone rang.', '初中'],
 ['现在完成时', 'have/has + done', '过去发生、对现在有影响或结果的动作；从过去持续到现在的动作/状态', 'already, yet, ever, never, just, since, for, so far', 'I have lost my key. She has lived here since 2015.', '初中'],
 ['过去完成时', 'had + done', '过去某一时间点之前已完成的动作（「过去的过去」）', 'by the end of last year, before she came, by then', 'When we arrived, the film had already begun.', '初中'],
 ['过去将来时', 'would do / was-were going to do', '从过去的角度看将要发生的动作', 'the next day, the following week（间接引语中）', 'He said he would come back soon.', '初中'],
 ['将来进行时', 'will be + doing', '将来某一时刻正在进行的动作', 'at this time tomorrow, at 8 tonight', 'This time tomorrow I will be flying to Beijing.', '高中'],
 ['现在完成进行时', 'have/has been + doing', '过去开始、一直持续到现在且可能继续下去的动作', 'all day, for two hours, since morning', 'She has been waiting for two hours.', '高中'],
 ['过去完成进行时', 'had been + doing', '过去某一时间点前一直持续进行的动作', 'for hours before..., since...', 'He had been working there for ten years before he left.', '高中'],
 ['将来完成时', 'will have + done', '将来某一时间点前已完成的动作', 'by the end of next year, by 2030', 'By 2030, we will have finished the project.', '高中'],
 ['将来完成进行时', 'will have been + doing', '将来某一时间点前一直在进行的动作（了解）', 'by next June, for...', 'By next June, I will have been studying English for ten years.', '高中'],
 ['过去将来完成时', 'would have + done', '从过去看将来某时前已完成的动作（了解）', 'by the end of last term', 'He said he would have finished it by then.', '高中'],
 ['一般过去将来进行时', 'would be + doing', '从过去看在将来某时正在进行的动作（了解）', 'at that time the next day', 'He said he would be working at that time.', '高中'],
 ['过去将来完成进行时', 'would have been + doing', '从过去看将持续进行的动作（了解）', 'by then, for...', 'She said she would have been teaching for 20 years by then.', '高中'],
]

# 每个时态的第二例句（用「｜」与首例句分隔；用于扩题池，避免单例句反复出现）
EX2 = {
 '一般现在时': 'She usually gets up at six.｜He goes to school by bike.',
 '一般过去时': 'They played basketball yesterday afternoon.｜I visited my grandparents last week.',
 '一般将来时': 'We will visit the Great Wall next week.｜She is going to be a teacher.',
 '现在进行时': 'My mother is cooking dinner now.｜They are having a meeting in the room.',
 '过去进行时': 'They were playing football at this time yesterday.',
 '现在完成时': 'I have already finished my homework.｜We have known each other for ten years.',
 '过去完成时': 'She had learned English for three years before she came to China.',
 '过去将来时': 'He said he would go to the park the next day.',
 '将来进行时': 'This time next week, I will be lying on the beach.',
 '现在完成进行时': 'They have been playing computer games for two hours.',
 '过去完成进行时': 'He had been waiting for an hour before the bus came.',
 '将来完成时': 'By next month, we will have learned 2,000 words.',
 '将来完成进行时': 'By 2030, he will have been teaching for 30 years.',
 '过去将来完成时': 'She said she would have finished the report by Friday.',
 '一般过去将来进行时': 'He told me he would be flying to Shanghai at 8 that evening.',
 '过去将来完成进行时': 'They said they would have been working there for ten years.',
}
for _t in TENSES:
    if _t[0] in EX2:
        _t[4] = _t[4] + '｜' + EX2[_t[0]]

# 被动语态：各时态的被动结构
# [时态, 被动结构, 例句]
PASSIVE = [
 ['一般现在时', 'am/is/are + done', 'English is spoken in many countries.'],
 ['一般过去时', 'was/were + done', 'The bridge was built in 1990.'],
 ['一般将来时', 'will be + done / be going to be + done', 'The work will be finished tomorrow.'],
 ['现在进行时', 'am/is/are being + done', 'The road is being repaired now.'],
 ['过去进行时', 'was/were being + done', 'The room was being cleaned when I got home.'],
 ['现在完成时', 'have/has been + done', 'The song has been played many times.'],
 ['过去完成时', 'had been + done', 'The homework had been handed in before class.'],
 ['含情态动词', 'can/must/should + be + done', 'The homework must be handed in on time.'],
 ['不定式被动', 'to be + done', 'The meeting is to be held next week.'],
]

# 非谓语动词
# 不定式 vs 动名词：动词搭配 [类别, 动词, 说明]
NONFINITE = [
 ['不定式 to do（作宾语）', 'want, hope, wish, decide, plan, promise, agree, refuse, offer, learn, manage, expect, fail, pretend', '「想要、打算、决定」类动词后接 to do'],
 ['动名词 doing（作宾语）', 'enjoy, finish, mind, practice, suggest, keep, avoid, miss, consider, imagine, admit, deny, risk', '「享受、完成、介意」类动词后接 doing'],
 ['两种都接、意思相同', 'begin, start, like, love, hate, continue, prefer', '接 to do 与 doing 均可，差别很小'],
 ['两种都接、意思不同', 'stop to do 停下来去做 / stop doing 停止正在做；remember to do 记得去做 / remember doing 记得做过；forget to do 忘了去做 / forget doing 忘了做过；try to do 努力做 / try doing 尝试做；go on to do 接着做另一件事 / go on doing 继续做同一件事', '考试高频陷阱'],
 ['既可接不定式又可接动名词的介词短语', 'look forward to doing, be used to doing, pay attention to doing, devote...to doing, thanks to doing', '这里的 to 是介词，后接 doing'],
 ['不定式作目的状语', 'to do / in order (not) to do / so as (not) to do', 'in order to 可置句首，so as to 不置句首'],
 ['作宾语补足语', 'ask sb. to do, tell sb. to do, want sb. to do, allow sb. to do；make/let/have sb. do；see/hear/watch sb. do（doing）', '使役动词与感官动词后接不带 to 的不定式；被动语态中还原 to：be made to do'],
 ['现在分词 vs 过去分词', 'doing 表主动、进行；done 表被动、完成', 'a smiling face（主动）/ a smiling teacher → 笑着的脸；a broken glass（被动，被打破的）'],
 ['分词作状语', 'doing/done + 主句；主句与分词逻辑主语一致', 'Hearing the news, she jumped with joy. / Seen from the hill, the city looks beautiful.'],
 ['独立主格 · 分词', 'with + 宾语 + doing/done/to do', 'With so much work to do, I have to stay up.'],
]

# 从句
# [类别, 引导词/关系词, 用法要点, 例句]
CLAUSES = [
 ['宾语从句', 'that, if/whether, 疑问词（who, what, where, when, why, how...）', '陈述语序；主句现在时从句按实际时态，主句过去时从句用相应过去时（客观真理除外）；whether 与 or not 连用', 'He asked me where I lived. She said the earth moves around the sun.'],
 ['定语从句', 'who, whom, whose, which, that, as；关系副词 when, where, why', '先行词指人用 who/that；指物用 which/that；关系代词作宾语可省略；先行词被序数词、最高级、all, only, very 等修饰时只用 that；先行词为 the way 作状从时用 that/in which/省略', 'The book that/which I borrowed is interesting. I still remember the day when we met.'],
 ['时间状语从句', 'when, while, as, before, after, until/till, as soon as, since, once, by the time', '主将从现（主句将来时，从句一般现在时）；while 后接延续性动词', 'I will call you as soon as I arrive. He was reading while I was watching TV.'],
 ['条件状语从句', 'if, unless, as long as, if only, in case', '主将从现；unless = if...not', 'If it rains tomorrow, we will stay at home.'],
 ['原因状语从句', 'because, since, as, now that', 'because 不能与 so 连用；since/as 表已知原因', 'Because he was ill, he didn\'t go to school.'],
 ['让步状语从句', 'although, though, even if/though, no matter + 疑问词, whatever, whoever, however', 'although/though 不能与 but 连用（但可与 yet 连用）', 'Although it was late, he kept working.'],
 ['目的状语从句', 'so that, in order that, so..., in order to / so as to', '从句常含情态动词 can/could/may/might/will', 'He got up early so that he could catch the first bus.'],
 ['结果状语从句', 'so...that, such...that, so that', 'so + adj./adv. + that；such + (a/an) + adj. + n. + that；so + adj. + a/an + n. + that', 'He was so tired that he fell asleep at once.'],
 ['让步/对比状语从句', 'while, whereas', 'while 可表「而」（对比）', 'Some people like tea, while others prefer coffee.'],
 ['原因/条件 易混', 'if 与 whether；because 与 because of；though 与 although；in order to 与 so that', 'because + 句子 / because of + 名词；though 可放句末作副词，although 不可', 'Because of the rain, we stayed at home.'],
]

# 情态动词 [词, 含义, 用法, 例句]
MODALS = [
 ['can / could', '能、会；可以', '表能力、许可、推测（多用于否定与疑问）；could 表过去能力或委婉请求', 'Can you swim? Could I use your bike?'],
 ['may / might', '可以；可能', '表许可（比 can 正式）、推测（might 可能性更小）、祝愿', 'May you succeed! He may be at home.'],
 ['must', '必须；一定（肯定推测）', '表主观要求与肯定推测；否定 mustn\'t 表禁止；肯定推测的否定用 can\'t', 'You must wear a seat belt. He must be in the library.'],
 ['have to', '不得不', '表客观需要；有多种时态（had to / will have to）', 'It\'s raining. We have to stay indoors.'],
 ['need', '需要', '作情态动词一般用于否定和疑问；作实义动词后接 to do 或 doing（need doing 表被动含义）', 'Need I go now? — No, you needn\'t. The bike needs repairing.'],
 ['shall', '将要；……好吗', '第一人称表将来；用于建议或征求对方意见（shall I / we...?）', 'Shall I open the window?'],
 ['will / would', '将；愿意', '表将来、意愿、请求（would 更委婉）；would like to do', 'Would you like a cup of tea?'],
 ['should / ought to', '应该', '表建议、义务、推测；ought to 与 should 意思接近', 'You should see a doctor.'],
 ['used to', '过去常常', '表过去习惯或状态；否定 didn\'t use to / usedn\'t to', 'He used to smoke, but he doesn\'t now.'],
 ['dare', '敢', '作情态动词后接动词原形（否定和疑问）；实义动词时后接 to do', 'How dare you say that? He didn\'t dare to answer.'],
]

# 特殊句式 [句式, 构成, 要点, 例句]
PATTERNS = [
 ['there be 句型', 'There be + 主语 + 地点/时间', '就近原则（There is a pen and two books）；与 have 区分（拥有的用 have）', 'There are some apples on the table.'],
 ['感叹句', 'What + (a/an) + adj. + n. + 主语 + 谓语！/ How + adj./adv. + 主语 + 谓语！', '以 how 修饰形容词副词，what 修饰名词；可省略主语谓语', 'What a nice day it is! How fast he runs!'],
 ['祈使句', '动词原形 + ...（省略 you）', '否定加 Don\'t；Let\'s 后接原形；祈使句 + and/or + 陈述句', 'Don\'t be late! Work hard and you will succeed.'],
 ['反意疑问句', '前肯后否 / 前否后肯', 'Let\'s... → shall we? Let us... → will you? 祈使句 → will you? I am... → aren\'t I?', 'You are a student, aren\'t you? Let\'s go, shall we?'],
 ['倒装句', '否定词置句首 / so、neither、nor / only + 状语置句首 / as 引导让步', '否定词开头部分倒装：助动词提到主语前；only + 状语置句首主句倒装', 'Never have I seen such a film. Only then did I realizemy mistake.'],
 ['强调句', 'It is/was + 被强调部分 + that/who + 其他', '去掉 It is/was...that 句子仍完整；被强调部分作主语指人可用 who', 'It was in the park that I met her.'],
 ['主谓一致', '语法一致 / 意义一致 / 就近原则', 'each, every, everyone, something 等不定代词作主语用单数；there be 与 or/not only...but also 就近；the number of + 复数动词单数，a number of + 复数动词复数', 'The number of students is 50. A number of students are absent.'],
 ['省略句', '并列句中省略相同成分；状语从句省略主语和 be', 'if possible, when necessary, unless invited', 'If necessary, call me.'],
 ['so/such 句型', 'so + adj. + that / such + (a/an) + adj. + n. + that / too...to / enough to', 'so + adj. + a/an + n. + that（正式）；so that 表目的时从句含 can/may', 'He is too young to go to school.'],
 ['it 的用法', '作代词（指物/未知者）、形式主语/宾语、强调句、天气时间距离', 'it / that / one 辨析：it 特指同类同物；that 同类异物；one 同类不同物', 'It is important to learn English. The weather in Nanjing is colder than that in Guangzhou.'],
]

# 介词 [类别, 介词, 意义/用法, 例]
PREPS = [
 ['时间 + 点', 'at', '具体时刻、年龄、节日点', 'at 8 o\'clock / at noon / at Christmas'],
 ['时间 + 天/日期', 'on', '具体某天、某天的上下午、星期', 'on Monday / on the morning of May 1st / on a rainy day'],
 ['时间 + 面', 'in', '上午下午晚上、月、季、年、世纪、季节', 'in the morning / in May / in 2024 / in winter'],
 ['时间线段', 'for, during, since', 'for + 时间段；during + 期间；since + 起点', 'for two hours / during the holiday / since 2010'],
 ['时间界限', 'until/till, by', 'until 直到；by 到……为止（完成）', 'Wait until tomorrow. / By the end of last year.'],
 ['空间 + 点', 'at, in, on', 'at 在点，in 在内部，on 在表面', 'at the school gate / in the classroom / on the wall'],
 ['空间 + 之间', 'between, among', 'between 两者之间，among 三者以上之间', 'between you and me / among the students'],
 ['穿过', 'across, through, over, past', 'across 表面穿过，through 内部穿过，over 越过上方，past 经过', 'across the street / through the forest / over the bridge'],
 ['方向目标', 'to, toward(s), for, into', 'to 到，towards 朝，for 去往，into 进入', 'go to school / toward the park / leave for Beijing / walk into the room'],
 ['方式媒介', 'by, in, with', 'by + 交通工具/方式；in + 语言/材料；with + 工具', 'by bus / in English / cut with a knife'],
 ['所属/关于', 'of, about, on', 'of 属于；about 关于（一般）；on 关于（专门论述）', 'the name of the book / talk about / a book on history'],
 ['固定搭配', 'at / in / on / of / to / with / for / from', '动词与形容词后的介词由搭配决定，必须整块记', 'be good at / be interested in / belong to / angry with / look after'],
 ['易混辨析', 'in front of 与 in the front of；besides 与 except；in 与 after', 'in front of 在外部前面；in the front of 在内部前部；besides 除……之外还有；except 除……之外（不包括）', 'He sits in the front of the bus.'],
]

# 连词 [类别, 词/短语, 逻辑关系, 例句]
CONJ = [
 ['并列连词', 'and, both...and', '并列、顺承、添加', 'Both Tom and Jack are from England.'],
 ['并列连词', 'but, yet, while', '转折', 'He is old, but he works hard.'],
 ['并列连词', 'or, either...or, neither...nor, not only...but also', '选择；就近/一致（either...or 等连接主语时谓语就近）', 'Either you or he is right.'],
 ['并列连词', 'so, therefore', '因果', 'It was raining, so we stayed at home.'],
 ['并列连词', 'for', '表原因（补充说明，前后可置句末）', 'He must be ill, for he looks pale.'],
 ['从属连词', 'because, since, as', '原因（because 最直接、最强）', 'As it is raining, we will stay at home.'],
 ['从属连词', 'when, while, as, before, after, until, as soon as, since', '时间', 'I\'ll tell him when he comes back.'],
 ['从属连词', 'if, unless, as long as, once, in case', '条件', 'You\'ll fail unless you work hard.'],
 ['从属连词', 'though, although, even if/though, no matter what/how, whatever', '让步', 'Whatever you say, I won\'t believe it.'],
 ['从属连词', 'so that, in order that', '目的', 'Speak louder so that everyone can hear you.'],
 ['从属连词', 'so...that, such...that', '结果', 'He ran so fast that I couldn\'t catch him.'],
 ['从属连词', 'as if / as though', '方式', 'He talks as if he knew everything.'],
 ['关联词', 'both...and / not only...but also / neither...nor / either...or ... but', '成对使用；not only...but also / neither...nor 谓语就近', 'Not only the students but also the teacher likes the song.'],
]

# 易混词辨析 [[组名, A, B, 辨析, 例句]]  供「易混词」题型与视图
CONFUSE = [
 ['花费', 'spend', 'take', '人 + spend + 时间/钱 + on sth / (in) doing；It takes sb. time to do；物 + cost sb. money；人 + pay + money + for sth', 'It took me two hours to finish the work. I spent 20 yuan on the book.'],
 ['说', 'say', 'tell', 'say 强调所说内容（say sth. / say to sb.）；tell 后常接人（tell sb. sth. / tell stories）；speak 说语言、讲话；talk 交谈', 'He said he was busy. She told me a story.'],
 ['到达', 'arrive', 'reach', 'arrive 不及物：in 大地点 / at 小地点；reach 及物，直接加宾语；get to 用于口语', 'We arrived in Beijing yesterday. / We reached the village at noon.'],
 ['看', 'look', 'see', 'look 强调看的动作（look at）；see 强调看到的结果；watch 观看动态事物；notice 无意中注意到', 'Look! Can you see the bird? I watched TV last night.'],
 ['借', 'borrow', 'lend', 'borrow 借入（borrow sth. from sb.）；lend 借出（lend sb. sth. / lend sth. to sb.）；keep 借来后保留（延续性动词）', 'Can I borrow your pen? You can keep it for two days.'],
 ['也', 'too', 'either', 'too 用于肯定句句末；either 用于否定句句末；also 多用于肯定句句中；as well 用于肯定句句末', 'I like it, too. I don\'t like it, either. She also likes it.'],
 ['……之间', 'among', 'between', 'among 三者或三者以上之间；between 两者之间（也可指多者中两两）', 'The house is among the trees.'],
 ['不是……而是', 'except', 'besides', 'except 除……之外（不包括）；besides 除……之外还有（包括）', 'All went except Tom.（Tom 没去） / Besides Tom, we went too.（Tom 也去了）'],
 ['已经', 'already', 'yet', 'already 用于肯定句；yet 用于否定和疑问句（句末）', 'I have already finished it. Have you finished it yet?'],
 ['少', 'a few', 'a little', 'a few 修饰可数名词复数；a little 修饰不可数名词；few 表示否定（几乎没有，可数）；little 否定（不可数）', 'a few books / a little water / few friends（几乎没有朋友）'],
 ['多久/多常', 'how long', 'how often', 'how long 问时间长短（for + 时间段）；how soon 问多久以后（in + 时间段）；how often 问频率（once a year）；how far 问距离', 'How long have you lived here? For 5 years.'],
 ['each', 'every', 'every', 'each 强调个体，可作代词和形容词，用于两者及以上；every 强调整体，只能作形容词，用于三者及以上；every 不可与 of 连用，each of 可以', 'Each of the students has a book. / Every student has a book.'],
 ['another / other / others / the other', 'another', 'the other', 'another 泛指另一个（两者以上）；the other 特指两者中的另一个；other + 复数名词 泛指其他；others = other + 名词 泛指其他人/物；the others 特指其余全部', 'This pen doesn\'t work. Give me another. / I have two brothers. One is a teacher, the other is a doctor.'],
 ['so / such', 'so', 'such', 'so + adj./adv.；such + (a/an) + adj. + n.；so + adj. + a/an + 单数名词', 'It\'s such a nice day. / It\'s so nice a day.'],
 ['yet / already / still', 'yet', 'still', 'yet 用于否定/疑问（还）；still 表仍然（肯定句）；already 已经（肯定句）', 'He is still there. Has he left yet?'],
 ['affect / effect', 'affect', 'effect', 'affect v. 影响；effect n. 影响、效果', 'Smoking affects health. / It has a bad effect on health.'],
 ['advice / advise', 'advice', 'advise', 'advice 不可数名词；advise 动词（advise sb. to do）', 'a piece of advice / He advised me to study hard.'],
 ['practice / practise', 'practice', 'practise', 'practice 名词（美式也可动词）；practise 动词（英式）', 'practice makes perfect / practise speaking English'],
 ['succeed / success / successful', 'succeed', 'success', 'succeed v. 成功；success n. 成功；successful adj. 成功的；successfully adv.', 'He succeeded in passing the exam. / a successful man'],
 ['person / people', 'person', 'people', 'person 单个的人（复数 persons 多用于正式）；people 人们（本身表复数），a people 表民族', 'Two people are waiting for you.'],
 ['house / home / family', 'house', 'home', 'house 房子（建筑物）；home 家（有人情味的居所，go home 不加 to）；family 家庭/家人（整体或成员）', 'He is at home. / There are four people in my family.'],
 ['beside / besides', 'beside', 'besides', 'beside 在……旁边；besides 除……之外（还有）', 'Sit beside me. / Besides English, she speaks French.'],
 ['hear / listen', 'hear', 'listen', 'hear 听见（结果，可及物）；listen 听（强调动作，listen to）', 'I heard someone singing. / Listen to me carefully.'],
 ['worry / worried', 'worry', 'worried', 'worry 动词/名词；worried 形容词；be worried about = worry about', 'Don\'t worry. / She is worried about her son.'],
 ['other / else', 'other', 'else', 'else 修饰疑问词和不定代词（anything else）；other 修饰名词（other people）', 'What else do you want? / the other students'],
 ['everyday / every day', 'everyday', 'every day', 'everyday 形容词（日常的）；every day 副词短语（每天）', 'everyday English / I get up early every day.'],
 ['die / dead / death / dying', 'die', 'death', 'die v. 死；dead adj. 死的；death n. 死亡；dying adj. 奄奄一息的', 'He died last year. / a dead bird / the dying man'],
 ['rise / raise', 'rise', 'raise', 'rise 不及物（上升，无被动）；raise 及物（举起、提高，有被动）', 'The sun rises in the east. / Raise your hand.'],
 ['lie / lay', 'lie', 'lay', 'lie（躺）lie-lay-lain；lay（放置）lay-laid-laid；lie（说谎）lie-lied-lied', 'He lay on the bed. / She laid the book on the desk.'],
 ['used to / be used to / be used to do', 'used to', 'be used to', 'used to do 过去常常；be used to doing 习惯于；be used to do = be used for doing 被用来做', 'He used to get up late. / I\'m used to getting up early. / Knives are used to cut.'],
]

# 主谓一致要点 [[规则, 例]]
AGREEMENT = [
 ['不定代词 each, either, neither, one, another, anyone, everyone, somebody, nothing 作主语 → 单数', 'Everyone is here. / Nothing is impossible.'],
 ['both, few, many, several 及复数名词作主语 → 复数', 'Both of them are students.'],
 ['all, some, most, half, rest 作主语，谓语由所指名词决定', 'All of the water is clean. / All of the students are here.'],
 ['there be 与 not only...but also, either...or, neither...nor 就近原则', 'There is a book and two pens on the desk.'],
 ['the number of + 复数名词 → 单数；a number of + 复数名词 → 复数', 'The number of students is 40. / A number of students like it.'],
 ['集合名词 class, family, team, group 表示整体用单数，表示成员用复数', 'My family is a big family. / My family are watching TV.'],
 ['and 连接的两个名词指同一人/物时谓语用单数', 'The writer and teacher is coming. / The writer and the teacher are coming.'],
 ['each/every...and(each/every)... 谓语用单数', 'Every boy and every girl is here.'],
 ['people, police, cattle 作主语谓语用复数', 'The police are searching for the thief.'],
 ['不可数名词作主语谓语用单数；以 -s 结尾的 subject 如 news, maths, physics 用单数', 'The news is exciting. / Maths is my favorite.'],
]

# 介词固定搭配（填空题素材）：[带空短语, 介词, 中文, 级别]
PREP_COLLOC = [
 ['be good ___ English', 'at', '擅长英语', '初中'],
 ['be interested ___ music', 'in', '对音乐感兴趣', '初中'],
 ['listen ___ the teacher', 'to', '听老师讲', '初中'],
 ['look ___ the blackboard', 'at', '看黑板', '初中'],
 ['arrive ___ Beijing', 'in', '到达北京（大地点）', '初中'],
 ['arrive ___ the station', 'at', '到达车站（小地点）', '初中'],
 ['be born ___ 2012', 'in', '出生于 2012 年', '初中'],
 ['be born ___ May 1st', 'on', '出生于 5 月 1 日', '初中'],
 ['be born ___ Monday', 'on', '出生于星期一', '初中'],
 ['wait ___ the bus', 'for', '等公共汽车', '初中'],
 ['look ___ my little sister', 'after', '照顾我的妹妹', '初中'],
 ['be afraid ___ dogs', 'of', '害怕狗', '初中'],
 ['be full ___ water', 'of', '装满了水', '初中'],
 ['be different ___ mine', 'from', '与我的不同', '初中'],
 ['be similar ___ his', 'to', '与他的相似', '初中'],
 ['be busy ___ homework', 'with', '忙于做作业', '初中'],
 ['be angry ___ me', 'with', '生我的气', '初中'],
 ['be late ___ school', 'for', '上学迟到', '初中'],
 ['be famous ___ its tea', 'for', '以茶闻名', '初中'],
 ['be proud ___ you', 'of', '为你骄傲', '初中'],
 ['be ready ___ the exam', 'for', '为考试做好准备', '初中'],
 ['be worried ___ the result', 'about', '担心结果', '初中'],
 ['be used ___ getting up early', 'to', '习惯于早起', '初中'],
 ['give ___ smoking', 'up', '戒烟', '初中'],
 ['take part ___ the game', 'in', '参加比赛', '初中'],
 ['take care ___ the baby', 'of', '照顾婴儿', '初中'],
 ['look forward ___ the holiday', 'to', '期待假期', '初中'],
 ['pay attention ___ the details', 'to', '注意细节', '初中'],
 ['make friends ___ them', 'with', '与他们交朋友', '初中'],
 ['get ___ well with others', 'on', '与他人相处融洽', '初中'],
 ['come ___ China', 'from', '来自中国', '初中'],
 ['go ___ a walk', 'for', '去散步', '初中'],
 ['happen ___ him', 'to', '发生在他身上', '初中'],
 ['depend ___ your parents', 'on', '取决于/依靠父母', '初中'],
 ['belong ___ me', 'to', '属于我', '初中'],
 ['agree ___ you', 'with', '同意你', '初中'],
 ['be covered ___ snow', 'with', '被雪覆盖', '初中'],
 ['be made ___ wood', 'of', '由木头制成（看得出材料）', '初中'],
 ['be made ___ China', 'in', '中国制造', '初中'],
 ['be made ___ paper', 'from', '由纸制成（看不出材料）', '初中'],
 ['at the end ___ the term', 'of', '在学期末', '初中'],
 ['in front ___ the house', 'of', '在房子前面', '初中'],
 ['on time / ___ time 按时', 'on', '按时', '初中'],
 ['___ the way to school', 'on', '在去学校的路上', '初中'],
 ['___ example 例如', 'for', '例如', '初中'],
 ['such ___ music', 'as', '例如这种音乐', '初中'],
 ['because ___ the rain', 'of', '因为下雨', '初中'],
 ['instead ___ going out', 'of', '而不是出去', '初中'],
 ['be responsible ___ it', 'for', '对此负责', '高中'],
 ['be aware ___ the risk', 'of', '意识到风险', '高中'],
 ['be capable ___ solving it', 'of', '有能力解决它', '高中'],
 ['be addicted ___ games', 'to', '沉迷于游戏', '高中'],
 ['be committed ___ the plan', 'to', '致力于这个计划', '高中'],
 ['contribute ___ society', 'to', '为社会作贡献', '高中'],
 ['result ___ success', 'in', '导致成功', '高中'],
 ['result ___ carelessness', 'from', '起因于粗心', '高中'],
 ['account ___ the difference', 'for', '解释差异', '高中'],
 ['focus ___ the goal', 'on', '专注于目标', '高中'],
 ['concentrate ___ the task', 'on', '专注于任务', '高中'],
 ['in addition ___ that', 'to', '除此之外（还）', '高中'],
 ['in terms ___ cost', 'of', '就成本而言', '高中'],
 ['in spite ___ the rain', 'of', '尽管下雨', '高中'],
 ['___ behalf of the class', 'on', '代表全班', '高中'],
 ['date back ___ the Tang Dynasty', 'to', '追溯到唐代', '高中'],
 ['___ the help of my teacher', 'with', '在老师的帮助下', '高中'],
 ['come ___ an old friend', 'across', '偶然遇到老朋友', '高中'],
 ['run ___ of money', 'out', '钱用完了', '高中'],
 ['break ___ a fire', 'out', '爆发火灾', '高中'],
 ['put ___ the meeting', 'off', '推迟会议', '高中'],
 ['carry ___ the plan', 'out', '执行计划', '高中'],
 ['call ___ the trip', 'off', '取消旅行', '高中'],
 ['turn ___ a doctor', 'out', '原来是医生；结果是……', '高中'],
 ['set ___ a company', 'up', '创办公司', '高中'],
 ['stand ___ the flag', 'for', '代表国旗', '高中'],
 ['be short ___ money', 'of', '缺钱', '高中'],
 ['be familiar ___ the city', 'with', '熟悉这座城市', '高中'],
 ['be suitable ___ children', 'for', '适合儿童', '高中'],
 ['be anxious ___ the exam', 'about', '为考试焦虑', '高中'],
 ['be curious ___ the world', 'about', '对世界好奇', '高中'],
 ['be confident ___ himself', 'in', '对自己有信心', '高中'],
 ['be grateful ___ your help', 'for', '感激你的帮助', '高中'],
 ['be strict ___ students', 'with', '对学生严格', '高中'],
 ['be strict ___ the rule', 'in', '对规则严格（with 人 / in 物）', '高中'],
 ['be satisfied ___ the answer', 'with', '对答案满意', '高中'],
 ['be prepared ___ the change', 'for', '为变化做好准备', '高中'],
 ['be exposed ___ the sun', 'to', '暴露在阳光下', '高中'],
 ['be related ___ the case', 'to', '与案件有关', '高中'],
 ['be based ___ facts', 'on', '基于事实', '高中'],
 ['congratulate him ___ his success', 'on', '祝贺他成功', '高中'],
 ['remind him ___ the time', 'of', '提醒他时间', '高中'],
 ['provide us ___ water', 'with', '为我们提供水', '高中'],
 ['prevent him ___ coming', 'from', '阻止他来', '高中'],
 ['spend money ___ books', 'on', '把钱花在书上', '高中'],
 ['succeed ___ passing it', 'in', '成功通过它', '高中'],
 ['insist ___ going there', 'on', '坚持去那里', '高中'],
 ['object ___ the plan', 'to', '反对计划', '高中'],
 ['devote himself ___ research', 'to', '致力于研究', '高中'],
 ['look down ___ others', 'on', '看不起别人', '高中'],
]


def all_data():
    return {
        'tenses': TENSES, 'passive': PASSIVE, 'nonfinite': NONFINITE, 'clauses': CLAUSES,
        'modals': MODALS, 'patterns': PATTERNS, 'preps': PREPS, 'conj': CONJ,
        'confuse': CONFUSE, 'agreement': AGREEMENT,
    }


if __name__ == '__main__':
    d = all_data()
    for k, v in d.items():
        print(k, len(v), {len(r) for r in v})
