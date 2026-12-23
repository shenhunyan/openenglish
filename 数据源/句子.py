# -*- coding: utf-8 -*-
"""句子：句子成分、五种基本句型、句子结构分类、句子用途分类、各类从句、特殊句式、倒装句、虚拟语气

口径：按《义务教育英语课程标准（2022）》「句法」项目 + 中小学教材通行语法体系整理；
规则为通行语法书归纳，例句为项目自撰。供「语法体系」视图与组卷台新题型使用。
例句中多个例句用「｜」分隔（组卷时拆开扩题池）。
"""

# 句子成分：[成分, 定义, 常由什么充当, 例句]
SENT_PARTS = [
 ['主语', '句子陈述的对象，动作的发出者或状态的主体', '名词、代词、数词、动名词、不定式、从句、it（形式主语）', 'The students are reading.｜To learn English well is not easy.'],
 ['谓语', '说明主语的动作或状态', '实义动词、系动词、情态动词 + 动词、动词短语', 'He works in a hospital.｜She is a nurse.'],
 ['宾语', '动作的对象或承受者', '名词、代词、动名词、不定式、从句；位于及物动词或介词后', 'We love our country.｜He enjoys playing football.'],
 ['表语', '位于系动词之后，说明主语的身份、性质或状态', '名词、形容词、副词、介词短语、不定式、从句', 'The soup tastes delicious.｜My hobby is reading.'],
 ['定语', '修饰名词或代词，说明其性质、数量、所属', '形容词、数词、名词、代词、介词短语、分词、不定式、从句', 'a beautiful garden｜the girl in red'],
 ['状语', '修饰动词、形容词、副词或全句，表时间、地点、方式、原因、目的、条件、结果、让步等', '副词、介词短语、不定式、分词、从句', 'He runs very fast.｜We go to school by bus.'],
 ['宾语补足语', '补充说明宾语的身份、状态或动作', '名词、形容词、介词短语、分词、不定式、副词', 'We elected him monitor.｜The news made us happy.'],
 ['同位语', '与前面的名词或代词指同一人或物，作进一步说明', '名词、代词、数词、从句', 'Mr. Li, our English teacher, is very kind.'],
 ['独立成分（插入语）', '独立于句子结构之外，不与其他成分发生语法关系', '感叹词、称呼语、插入语', 'Hello, everyone!｜He is, I think, a good student.'],
]

# 五种基本句型（+ there be）：[编号, 句型, 结构, 说明, 例句]
BASIC_PATTERNS = [
 ['1', '主 + 谓 (SV)', '主语 + 不及物动词', '谓语动词不带宾语，可带状语；不及物动词没有被动语态', 'The sun rises in the east.｜We study hard.'],
 ['2', '主 + 谓 + 宾 (SVO)', '主语 + 及物动词 + 宾语', '宾语由名词、代词、动名词、不定式或从句充当', 'He reads English every morning.｜She likes dancing.'],
 ['3', '主 + 系 + 表 (SVP)', '主语 + 系动词 + 表语', '系动词：be, look, seem, become, get, turn, sound, taste, smell, feel, stay, grow 等', 'The soup tastes delicious.｜He became a doctor.'],
 ['4', '主 + 谓 + 双宾 (SVOO)', '主语 + 及物动词 + 间接宾语（人）+ 直接宾语（物）', 'give, show, tell, send, lend, buy, make, pass, offer, teach 等；可改为「直接宾语 + to / for + 间接宾语」', 'He gave me a book.｜She bought her mother a gift.'],
 ['5', '主 + 谓 + 宾 + 宾补 (SVOC)', '主语 + 及物动词 + 宾语 + 宾语补足语', '宾补补充说明宾语；常见动词 make, keep, find, think, call, name, elect, ask, tell, see, hear 等', 'We elected him monitor.｜The news made us happy.'],
 ['6', 'there be 句型', 'There + be + 主语 + 状语', '就近原则；be 有时态变化（is / are / was / were / will be / has been）；与 have 区分', 'There is a book on the desk.｜There will be a meeting tomorrow.'],
]

# 按结构分类：[结构类型, 构成, 特点, 例句]
SENT_STRUCT = [
 ['简单句', '只含一个主谓结构的句子', '可有并列主语或并列谓语，但只有一个独立的主谓结构', 'He likes reading.｜Tom and Jack are good friends.'],
 ['并列句', '两个或多个简单句用并列连词（and, but, or, so, for, nor, yet）或分号连接', '各分句地位平等、互不从属', 'He is old, but he works hard.｜Come early, or you will miss the bus.'],
 ['复合句', '一个主句 + 一个或多个从句', '从句由从属连词或关系词引导，在句中充当某一成分', 'I know that he is right.｜When I got home, my mother was cooking.'],
 ['并列复合句', '并列句中含有一个或多个从句', '并列与从属结合', 'He told me that he would come, but I didn\'t believe him.'],
]

# 按用途分类：[类型, 形式特点, 语调 / 标点, 例句]
SENT_FUNC = [
 ['陈述句', '主语 + 谓语，陈述事实或看法；否定句由 be / 助动词 / 情态动词 + not 构成，实义动词借助 do / does / did + not', '降调，句末句号', 'She lives here.｜He doesn\'t like coffee.'],
 ['一般疑问句', '把 be / 助动词 / 情态动词提到句首，用 yes / no 回答', '升调，句末问号', 'Do you like English?｜Can you swim?'],
 ['特殊疑问句', '疑问词 + 一般疑问句语序；疑问词作主语时用陈述语序', '降调，句末问号', 'Where do you live?｜Who is your teacher?'],
 ['选择疑问句', '一般疑问句 + or + 选择部分，或特殊疑问句 + A or B', '前升后降', 'Do you like tea or coffee?｜Which is bigger, the sun or the moon?'],
 ['反意疑问句', '陈述部分 + 简短附加问句（前肯后否 / 前否后肯）', '附加问句用升调（不确定）或降调（确认）；否定陈述的回答按事实', 'You are a student, aren\'t you?｜He isn\'t a doctor, is he?'],
 ['祈使句', '动词原形 + 其他；否定 Don\'t / Never + 动词原形；Let\'s...；祈使句 + and / or + 陈述句', '降调，句末句号或叹号', 'Open the door, please.｜Don\'t be late.'],
 ['感叹句', 'How + adj. / adv. + 主语 + 谓语！；What + (a / an) + adj. + n. + 主语 + 谓语！', '降调，句末叹号', 'How beautiful the garden is!｜What a nice day it is!'],
 ['there be 句型', 'There + be + 主语 + 状语，表「某处有某物」', '降调；be 与后面第一个主语一致（就近原则）', 'There are some apples on the table.｜There is a pen and two books in the bag.'],
]

# 从句（各类）：[类别, 引导词 / 关系词, 用法要点, 例句]
CLAUSES = [
 ['宾语从句', 'that, if / whether, 疑问词（who, what, where, when, why, how...）', '位于及物动词或介词后；一律用陈述语序；主句现在时从句按实际时态，主句过去时从句用相应过去时（客观真理除外）；whether 可与 or not 连用，介词后用 whether', 'He asked me where I lived.｜She said the earth moves around the sun.'],
 ['主语从句', 'that, whether, 疑问词；it 作形式主语', '位于句首，或用 it 作形式主语把从句后置；谓语用单数；that 位于句首时不可省', 'What he said surprised us.｜It is unknown when he will come.'],
 ['表语从句', 'that, whether, because, as if / as though, 疑问词', '位于 be 及 look, seem, sound 等系动词之后；用陈述语序；that 可省略', 'The question is whether we can finish it on time.｜It looks as if it is going to rain.'],
 ['同位语从句', 'that, whether, 疑问词', '位于 idea, fact, news, hope, belief, doubt, promise, suggestion 等抽象名词后，解释其具体内容；that 不作成分但一般不可省', 'The news that our team won the game made us excited.｜I have no idea where he has gone.'],
 ['定语从句（限制性）', 'who, whom, whose, which, that, as；关系副词 when, where, why', '先行词指人用 who / that，指物用 which / that；关系代词作宾语可省；先行词被序数词、最高级、all / only / very 修饰或既有人又有物时只用 that', 'The book that I borrowed from the library is interesting.｜I still remember the day when we first met.'],
 ['定语从句（非限制性）', 'who, whom, whose, which, as（不用 that）', '用逗号与主句隔开，补充说明先行词或整个主句；关系词不可省；which 可指代整个主句', 'My father, who is a doctor, works very hard.｜He passed the exam, which made his parents happy.'],
 ['定语从句（介词 + which / whom）', '介词 + which（物）/ whom（人）；of which / of whom', '介词由从句中动词或形容词的搭配、先行词决定；the way 作先行词时用 in which / that 或省略', 'This is the house in which we lived ten years ago.｜The teacher to whom I spoke is very patient.'],
 ['时间状语从句', 'when, while, as, before, after, until / till, as soon as, since, once, by the time, every time', '主将从现（主句将来时，从句用一般现在时）；while 后接延续性动词或表对比、让步；as 强调动作同时或「随着」', 'I will call you as soon as I arrive.｜He was reading while I was watching TV.'],
 ['条件状语从句', 'if, unless, as long as, so long as, in case, once, on condition that', '主将从现；unless = if...not；if 从句中不用 will / would 表单纯将来', 'If it rains tomorrow, we will stay at home.｜You will fail unless you work harder.'],
 ['原因状语从句', 'because, since, as, now that, for', 'because 语气最强、表直接原因，不能与 so 连用；since / as 表已知原因；now that 表「既然」；for 为并列连词、表补充说明', 'Because he was ill, he didn\'t go to school.｜As it was raining, we stayed indoors.'],
 ['让步状语从句', 'although, though, even if, even though, as, while, no matter + 疑问词, whatever, whoever, however', 'although / though 不能与 but 连用（可与 yet 连用）；as 引导让步时表语、状语或动词原形前置构成倒装；however + adj. / adv.', 'Although it was late, he kept working.｜Child as he is, he knows a lot.'],
 ['目的状语从句', 'so that, in order that, lest, in case', '从句常含 can / could / may / might / will / would；so that 表目的时一般不放句首', 'He got up early so that he could catch the first bus.｜She spoke slowly so that everyone could understand her.'],
 ['结果状语从句', 'so...that, such...that, so that', 'so + adj. / adv. + that；such + (a / an) + adj. + n. + that；so + adj. + a / an + n. + that；so that 前加逗号表结果', 'He was so tired that he fell asleep at once.｜It was such a hot day that nobody wanted to go out.'],
 ['地点状语从句', 'where, wherever, anywhere, everywhere', 'where 前无先行词，注意与「先行词 + where 引导的定语从句」区分', 'Where there is a will, there is a way.｜You can go wherever you like.'],
 ['方式状语从句', 'as, as if / as though, the way', 'as 表「按照、正如」；as if / as though 表「好像」，常与虚拟语气连用；the way 后常省略引导词', 'Do as I told you.｜He talks as if he knew everything.'],
 ['比较状语从句', 'than, as...as, not so / as...as, the more...the more', '谓语与主句相同时可省略（保留助动词或 be）；比较对象要一致', 'He runs faster than I do.｜The more you practice, the better you will be.'],
]

# 特殊句式：[句式, 构成, 要点, 例句]
PATTERNS = [
 ['强调句（It is / was...that / who）', 'It is / was + 被强调部分 + that / who + 其余部分', '去掉 It is / was...that 后句子仍完整；被强调成分为人且作主语时可用 who；强调时间、地点、原因时仍用 that', 'It was in the park that I met her.｜It is he who often helps me.'],
 ['强调句（do / does / did）', '主语 + do / does / did + 动词原形', '用于肯定句和祈使句，强调动作；后接动词原形；时态由 do / does / did 体现', 'I do hope you can come.｜He did come yesterday.'],
 ['强调句（not until）', 'It is / was not until + 时间 + that + 其余部分', 'not until 放句首用倒装（Not until...did...）；强调句结构不用倒装', 'It was not until midnight that he came back.｜Not until midnight did he come back.'],
 ['倒装句（部分倒装）', '否定词 / only + 状语 / so, neither, nor / as 让步 / so...that 等置句首，助动词提前', '常见触发词：never, seldom, hardly, little, not until, no sooner...than, not only, only + 状语, so / neither / nor, as', 'Never have I seen such a film.｜Only then did I realize my mistake.'],
 ['倒装句（全部倒装）', '谓语动词全部提到主语前', '触发：here, there, now, then, up, down, in, out, away 等副词或表地点的介词短语置句首（主语为名词时）；主语为代词时不倒装', 'Here comes the bus.｜On the wall hangs a picture.'],
 ['省略句', '并列句或状语从句中省略与主句相同的成分', '状语从句主句与从句主语一致且含 be 时，可省「主语 + be」：if possible, when necessary, unless invited, while reading；不定式常省略 to（使役 / 感官动词后）', 'If necessary, call me.｜When asked, he said nothing.'],
 ['so / such 句型', 'so + adj. / adv. + that / such + (a / an) + adj. + n. + that / too...to / enough to', 'so + adj. + a / an + n. + that（正式）；too + adj. + to do 表否定结果；not...enough to do', 'He is too young to go to school.｜It\'s such a nice day that we want to go out.'],
 ['it 的用法', '代词 it / 形式主语 / 形式宾语 / 强调句 / 表时间、天气、距离', 'it 特指同类同物；形式主语 It is + adj. + to do / that；形式宾语 find / think / make it + adj. + to do；it / that / one 辨析', 'It is important to learn English.｜I find it hard to finish the work.'],
 ['祈使句 + and / or + 陈述句', '祈使句 + and（顺承）/ or（转折，否则）+ 陈述句', '祈使句相当于条件状语从句；or = if...not；常用将来时作后面的陈述句', 'Work hard and you will succeed.｜Hurry up, or you will be late.'],
 ['插入语', '位于句中或句首的独立成分', '常见：I think, I hope, I\'m afraid, you know, by the way, in fact, as a result；不影响句子结构', 'He is, I think, a good student.｜She is, in fact, the best player in our team.'],
]

# 倒装句详解：[类型, 触发条件, 结构, 例句]
INVERSION = [
 ['部分倒装', '否定意义的词或短语置句首：never, seldom, hardly, little, rarely, scarcely, not a word, not until, no sooner...than, not only...but also, by no means, in no way, under no circumstances', '助动词 / be / 情态动词 + 主语 + 动词', 'Never have I seen such a film.｜No sooner had he arrived than it began to rain.'],
 ['部分倒装', 'only + 状语（副词、介词短语、状语从句）置句首', 'Only + 状语 + 助动词 + 主语 + 动词', 'Only then did I realize my mistake.｜Only in this way can we solve the problem.'],
 ['部分倒装', 'so / neither / nor 置句首表「也（不）」', 'So / Neither / Nor + 助动词 + 主语', 'He likes English. So do I.｜She didn\'t come. Neither did I.'],
 ['部分倒装', 'so + adj. / adv. ... that 或 such...that 中 so / such 部分置句首', 'So + adj. / adv. + be / 助动词 + 主语 + that...', 'So fast did he run that I couldn\'t catch him.｜Such was the force that the wall fell.'],
 ['部分倒装', 'as / though 引导让步状语从句（表语、状语、动词原形前置）', 'adj. / adv. / n.（不加冠词）/ 动词原形 + as + 主语 + 谓语', 'Child as he is, he knows a lot.｜Hard as he worked, he failed the exam.'],
 ['部分倒装', '虚拟条件句省略 if，把 were / had / should 提前', 'Were / Had / Should + 主语 + ...', 'Had I known it, I would have told you.｜Were I you, I would accept the offer.'],
 ['部分倒装', 'may 表祝愿，置于主语前', 'May + 主语 + 动词原形', 'May you succeed!｜May you live a long and happy life!'],
 ['全部倒装', 'here, there, now, then, up, down, in, out, away 等副词置句首，主语为名词', '副词 + 谓语 + 主语', 'Here comes the bus.｜Away flew the bird.'],
 ['全部倒装', '表示地点、方位的介词短语置句首，谓语为 be / stand / lie / sit / live 等', '介词短语 + 谓语 + 主语', 'On the wall hangs a picture.｜In front of the house stood a tall tree.'],
 ['全部倒装', '表语、分词或形容词短语置句首表强调或衔接', '表语 / 分词 + be + 主语', 'Gone are the days when we were poor.｜Present at the meeting were some teachers.'],
 ['注意', '主语是人称代词时，即使副词置句首也不倒装', '主语为代词保持陈述语序', 'Here you are.｜There he comes.'],
 ['时间状语从句 / 比较从句中的倒装（了解）', 'as / than 引导的比较从句中用 do / did 代替前句谓语', 'as / than + 助动词 + 主语', 'She sings better than I do.｜He runs as fast as he can.'],
]

# 虚拟语气：[类型, 条件 / 结构, 用法要点, 例句]
SUBJUNCTIVE = [
 ['与现在事实相反', 'If + 主语 + 过去式（be 用 were），主句 would / could / should / might + 动词原形', '最常见的虚拟条件句；whether 与 if 无关；were 用于所有人称（正式）', 'If I were you, I would take the offer.｜If he had time, he would help you.'],
 ['与过去事实相反', 'If + 主语 + had done，主句 would / could / should / might + have done', '表过去没发生的假设；常与 yesterday, last week 等时间状语连用', 'If I had studied harder, I would have passed the exam.｜If we had left earlier, we wouldn\'t have missed the bus.'],
 ['与将来事实相反', 'If + 主语 + 过去式 / were to do / should do，主句 would / could / should / might + 动词原形', '可能性很小或纯假设；were to do 最正式', 'If it rained tomorrow, we would stay at home.｜If he were to come, we would be glad.'],
 ['混合条件句', '从句与主句所指时间不一致，分别用相应时态', '按各自时间判断结构', 'If you had taken my advice, you would be better now.'],
 ['省略 if 的倒装', 'Were / Had / Should + 主语 + ...（省略 if）', '正式文体常用；仅限从句含 were / had / should 时', 'Had I known it, I would have told you.｜Were I in your place, I would refuse.'],
 ['含蓄条件句', 'without / but for / otherwise / or / but + 陈述', 'without / but for = 「要是没有」；otherwise 前常为过去事实', 'Without your help, I would have failed.｜But for the rain, we would have arrived earlier.'],
 ['wish 后的宾语从句', 'wish + 主语 + did / were（现在）；had done（过去）；would / could + 动词原形（将来）', '表与事实相反的愿望', 'I wish I were as tall as you.｜I wish I had taken your advice.'],
 ['建议 / 要求 / 命令类动词后的宾语从句', 'suggest, advise, demand, require, insist, order, propose, recommend, command + that + 主语 + (should) + 动词原形', 'should 可省略；suggest 表「暗示」、insist 表「坚持说」时不用虚拟', 'The doctor suggested that he (should) stop smoking.｜They demanded that we (should) leave at once.'],
 ['表语 / 同位语从句中的虚拟', 'It is + necessary / important / strange / natural / possible + that + 主语 + (should) + 动词原形；名词 order, suggestion, advice, plan, idea 后的同位语从句', 'should 可省略', 'It is necessary that we (should) learn English well.｜His suggestion was that we (should) start early.'],
 ['It is time 句型', 'It is (high) time that + 主语 + 过去式 / should + 动词原形', 'should 不可省略（与前面不同）；表「该做某事了」', 'It is high time that we went home.｜It is time that you should go to bed.'],
 ['as if / as though 表虚拟', 'as if / as though + 主语 + did / were（与现在相反）；had done（与过去相反）', '叙述真实情况时也可用陈述语气', 'He talks as if he knew everything.｜She looked as if she had seen a ghost.'],
 ['would rather 句型', 'would rather + 主语 + did（现在 / 将来）；had done（过去）', 'would rather 后接原形表「宁愿做某事」；接从句表「宁愿某人做某事」', 'I would rather you didn\'t go now.｜I would rather you had told me earlier.'],
 ['情态动词 should 表「竟然」', 'It is a pity / surprising that + 主语 + should + 动词原形', '表惊讶、遗憾等情绪；should 不可省', 'It is surprising that he should be so careless.'],
 ['目的、让步状语从句中的虚拟', 'in order that / so that / lest / for fear that + 主语 + (should / might / may) + 动词原形；even if / though 虚拟', 'lest = for fear that = 「以免」', 'He took an umbrella lest it should rain.｜Even if it were true, we would still support you.'],
]


def all_data():
    return {
        'sent_parts': SENT_PARTS, 'basic_patterns': BASIC_PATTERNS, 'sent_struct': SENT_STRUCT,
        'sent_func': SENT_FUNC, 'clauses': CLAUSES, 'patterns': PATTERNS,
        'inversion': INVERSION, 'subjunctive': SUBJUNCTIVE,
    }


if __name__ == '__main__':
    for k, v in all_data().items():
        print(k, len(v), {len(r) for r in v})
