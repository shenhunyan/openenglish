# -*- coding: utf-8 -*-
"""国际语言能力分级（v1.6 模块⑧）：CEFR A1–C2 体系 · 考试对照 · 语法点分级 · 学段参考

CEFR_LEVELS：[[级别, 级别名称, 总体能力（项目据 CEFR 自评表意译）, 语法重点, 参考词量, 考试与学段参考]]
CEFR_EXAMS：[[考试 / 证书, 类别, CEFR 对照, 分数带 / 级别说明, 备注 / 来源]]
CEFR_STAGE：[[学段 / 国内考试, 参考 CEFR 区间, 说明]]
CEFR_GRAMMAR：[[级别, 语法点, 结构 / 要点, 例句]]

说明：
- CEFR 官方框架本身不规定词表；词级数据来自 CEFR-J Wordlist 1.5/1.6（A1–B2）与 Octanove
  Vocabulary Profile C1/C2 1.0（C1–C2），见 数据源/CEFR词表.json 与 CEFR词表-LICENSE.txt。
- 语法点分为项目教研整理（参考通行教材进度与 CEFR 描述，不是官方 English Grammar Profile
  的逐条数据）；例句为项目自撰。
- 考试分数对照为各主办方公开对照的整理；考试政策与换算可能更新，以主办方最新公告为准。
- 学段 / 国内考试与 CEFR 的对应为项目参考，非官方认定。
"""

# [级别, 级别名称, 总体能力（项目意译）, 语法重点, 参考词量, 考试与学段参考]
CEFR_LEVELS = [
    ['A1', '入门级 · Breakthrough',
     '能理解并使用熟悉的日常表达和非常简单的句子，满足具体需求；能介绍自己和他人，就住址、熟人、物品等提问并回答。',
     'be 动词一般现在时、一般现在时、there be、a/an/the、名词复数、can、祈使句、现在进行时、方位介词、What/How 感叹句。',
     '约 500–800（参考口径）',
     '剑桥少儿 Movers；小学中高段起步'],
    ['A2', '基础级 · Waystage',
     '能理解与自身最直接相关领域（自我介绍、购物、周边环境、学校）的句子和常用表达；能完成简单日常任务的信息交换。',
     '一般过去时、过去进行时、现在完成时（经历 / 结果）、be going to / will、比较级最高级、must/should/have to、because/so/but/or、不定式表目的、反意疑问句基础。',
     '约 1,000–1,500（参考口径）',
     '剑桥少儿 Flyers、A2 Key (KET)；小学毕业–初中'],
    ['B1', '进阶级 · Threshold',
     '能应对熟悉的日常事务（学校、工作）中的常见场景；能描述经历、事件、梦想、希望并给出简短理由或解释。',
     '现在完成进行时、过去完成时、被动语态基础、used to、关系代词定语从句、宾语从句、条件句一 / 二、too...to / enough to、间接引语、so...that。',
     '约 2,000–3,000（参考口径）',
     'B1 Preliminary (PET)；中考–高一'],
    ['B2', '高阶级 · Vantage',
     '能理解复杂文章的具体与抽象主题；能与母语者较流畅地互动；能就广泛话题写清晰详细的文本并阐述观点。',
     '各种完成时 / 完成进行时综合、非限制性定语从句、名词性从句（主 / 表 / 同位语）、虚拟语气（现在 / 过去相反）、情态动词推测、分词作状语、倒装（否定词句首 / only + 状语）、强调句、it 形式主语宾语。',
     '约 3,500–4,500（参考口径）',
     'B2 First (FCE)；高考–大学四六级'],
    ['C1', '流利级 · Effective Operational Proficiency',
     '能理解广泛领域的长篇较难文本并识别隐含意义；能流畅自然地表达；能就复杂主题写出结构清晰、连贯、详略得当的详细文本。',
     '倒装进阶（as 让步 / not until / hardly...when / no sooner...than）、混合虚拟与含蓄条件、should 虚拟（建议 / 坚持 / 命令）、独立主格、非谓语完成式与被动式、复杂名词性从句、the more...the more。',
     '约 5,000–8,000（参考口径）',
     'C1 Advanced (CAE)；雅思 7–8 / 托福 95+（旧制）/ 专八'],
    ['C2', '精通级 · Mastery',
     '能轻松理解几乎所有听到或读到的内容；能综合不同口头与书面信息并重组论证；能极其流畅、精确地表达，分辨细微的意义差别。',
     '几乎不新增「语法条目」；重点是句法复杂度、语篇衔接、省略替代、名词化、高级倒装与虚拟、语域与风格准确性。',
     '约 8,000–10,000+（参考口径）',
     'C2 Proficiency (CPE)；雅思 8.5–9 / 托福 114+（旧制）'],
]

# [考试 / 证书, 类别, CEFR 对照, 分数带 / 级别说明, 备注 / 来源]
CEFR_EXAMS = [
    ['剑桥少儿英语 Starters (YLE Starters)', '剑桥少儿', 'Pre-A1', '7–12 岁；读写 / 听力 / 口语三部分', '剑桥大学英语考评部；Pre A1 起点'],
    ['剑桥少儿英语 Movers (YLE Movers)', '剑桥少儿', 'A1', '7–12 岁；读写 / 听力 / 口语三部分', '剑桥大学英语考评部官方对照'],
    ['剑桥少儿英语 Flyers (YLE Flyers)', '剑桥少儿', 'A2', '7–12 岁；读写 / 听力 / 口语三部分', '剑桥大学英语考评部官方对照'],
    ['A2 Key / A2 Key for Schools (KET)', '剑桥通用五级', 'A2', '阅读写作 / 听力 / 口语；2020 年改革后沿用 A2 Key 名称', '剑桥英语官方对照'],
    ['B1 Preliminary / for Schools (PET)', '剑桥通用五级', 'B1', '阅读 / 写作 / 听力 / 口语', '剑桥英语官方对照'],
    ['B2 First / for Schools (FCE)', '剑桥通用五级', 'B2', '阅读 / 写作 / 听力 / 口语', '剑桥英语官方对照'],
    ['C1 Advanced (CAE)', '剑桥通用五级', 'C1', '阅读 / 写作 / 听力 / 口语', '剑桥英语官方对照'],
    ['C2 Proficiency (CPE)', '剑桥通用五级', 'C2', '阅读 / 写作 / 听力 / 口语', '剑桥英语官方对照'],
    ['IELTS 总分 4.0–5.0', '雅思', 'B1', '学术类 / 培训类；单项成绩可能不同', 'IELTS 官方 CEFR 对照，以成绩单为准'],
    ['IELTS 总分 5.5–6.5', '雅思', 'B2', '学术类 / 培训类；常见本科入学区间', 'IELTS 官方 CEFR 对照'],
    ['IELTS 总分 7.0–8.0', '雅思', 'C1', '学术类 / 培训类', 'IELTS 官方 CEFR 对照'],
    ['IELTS 总分 8.5–9.0', '雅思', 'C2', '学术类 / 培训类', 'IELTS 官方 CEFR 对照'],
    ['TOEFL iBT 新制 1–6 分制', '托福', 'A1–C2', '6 = C2；5–5.5 = C1；4–4.5 = B2；3–3.5 = B1；2–2.5 = A2；1–1.5 = A1', 'ETS 官方对照；2026-01-21 起启用，成绩单同时给出 CEFR 与旧制可比分'],
    ['TOEFL iBT 旧制 42–71', '托福', 'B1', '2026-01-21 前旧制 0–120 分；过渡期成绩单同时给新旧分制', 'ETS 旧制对照（多来源整理，以官方为准）'],
    ['TOEFL iBT 旧制 72–94', '托福', 'B2', '2026-01-21 前旧制 0–120 分', 'ETS 旧制对照'],
    ['TOEFL iBT 旧制 95–113', '托福', 'C1', '2026-01-21 前旧制 0–120 分', 'ETS 旧制对照'],
    ['TOEFL iBT 旧制 114–120', '托福', 'C2', '2026-01-21 前旧制 0–120 分', 'ETS 旧制对照'],
    ['TOEIC Listening & Reading 120–220', '托业', 'A1', '听力与阅读分别计分（10–990）', 'ETS《Mapping the TOEIC Tests on the CEFR》对照'],
    ['TOEIC Listening & Reading 225–545', '托业', 'A2', '听力与阅读分别计分（10–990）', 'ETS 对照'],
    ['TOEIC Listening & Reading 550–780', '托业', 'B1', '听力与阅读分别计分（10–990）', 'ETS 对照'],
    ['TOEIC Listening & Reading 785–940', '托业', 'B2', '听力与阅读分别计分（10–990）', 'ETS 对照'],
    ['TOEIC Listening & Reading 945–990', '托业', 'C1', '听力与阅读分别计分（10–990）', 'ETS 对照（C1 阅读门槛专家共识度较低，以官方为准）'],
    ['英语专业四级 (TEM-4)', '国内专业英语', '约 B2–C1', '非 CEFR 官方对标，仅作教学参考', '项目参考，非主办方官方对照'],
    ['英语专业八级 (TEM-8)', '国内专业英语', '约 C1–C2', '非 CEFR 官方对标，仅作教学参考', '项目参考，非主办方官方对照'],
]

# [学段 / 国内考试, 参考 CEFR 区间, 说明（项目参考，非官方认定）]
CEFR_STAGE = [
    ['小学低段（1–3 年级）', 'Pre-A1 – A1', '以字母、问候、颜色、文具、动物、家庭等入门词与日常表达为主；本库学前–小三'],
    ['小学高段（4–6 年级）', 'A1 – A2', '对应义教课标一级–二级（约 500–1600 词口径）；本库小四–小六；可对照剑桥少儿 Flyers / A2 Key 起步'],
    ['初中（7–9 年级）', 'A2 – B1', '中考词汇约 1600；本库小升初预备、初一–初三；中考阅读与写作大致落在 A2–B1'],
    ['高中（必修 / 选必）', 'B1 – B2', '高中约 3000–3200 词口径；本库初高衔接与高一–高三；高考大致落在 B1–B2'],
    ['大学四级 / 六级', 'B1–B2 / B2', '四级约 4500、六级约 5500（教辅通行口径）；本库四级 / 六级阶段'],
    ['考研英语', 'B2 – C1', '阅读与写作偏 B2–C1，学术词汇较多；本库考研阶段'],
    ['英语专业四级 / 八级', 'B2–C1 / C1–C2', '专四偏 B2–C1、专八偏 C1–C2（项目参考）'],
    ['雅思 5.5–6.5 / 7.0–8.0', 'B2 / C1', 'IELTS 官方按总分对应 CEFR，单项以成绩单为准'],
    ['托福 iBT 95+（旧制）/ 新制 5+', 'C1', 'ETS 官方按总分与新制 1–6 分对应 CEFR'],
]

# [级别, 语法点, 结构 / 要点, 例句]
CEFR_GRAMMAR = [
    # A1
    ['A1', 'be 动词一般现在时', 'am / is / are 随主语变化；否定与疑问直接变换 be', 'I am a student. / Are you from China?'],
    ['A1', '一般现在时（实义动词）', '主语第三人称单数动词加 -s / -es；否定用 don\'t / doesn\'t', 'She likes apples. / He doesn\'t like coffee.'],
    ['A1', 'there be 句型', 'There is / are + 主语 + 地点；be 与最近的主语一致（就近原则）', 'There is a book on the desk.'],
    ['A1', '冠词 a / an / the', '首次提及用 a/an（元音音素前用 an），特指用 the', 'an apple / the sun'],
    ['A1', '名词复数', '一般加 -s；以 s/x/ch/sh 结尾加 -es；辅音字母 + y 变 i 加 -es', 'books / boxes / babies'],
    ['A1', '祈使句', '动词原形开头；否定 Don\'t + 动词原形', 'Open the door, please. / Don\'t be late.'],
    ['A1', 'can 表能力与请求', 'can + 动词原形；否定 can\'t；疑问 Can you...?', 'Can you swim? / I can dance.'],
    ['A1', '现在进行时', 'be + doing；表此刻正在发生', 'He is reading a book now.'],
    ['A1', '方位介词 in / on / under', 'in 在里面；on 在上面（接触）；under 在下面', 'The cat is under the table.'],
    ['A1', '感叹句 What / How', 'What + (a/an) + adj. + n.；How + adj./adv.', 'What a nice day! / How nice the garden is!'],
    ['A1', '人称代词与物主代词', '主格作主语、宾格作宾语；形容词性物主代词后接名词', 'She helps me. / This is my pen.'],

    # A2
    ['A2', '一般过去时', '规则动词加 -ed；不规则动词需记忆；否定与疑问用 did', 'I visited my grandma last week. / He didn\'t go.'],
    ['A2', '过去进行时', 'was / were + doing；表过去某时正在进行', 'He was watching TV at eight last night.'],
    ['A2', '现在完成时（经历 / 结果）', 'have / has + 过去分词；already / yet / ever / never 搭配', 'I have seen the film. / Have you ever been to Beijing?'],
    ['A2', 'be going to 与 will 表将来', 'be going to 多表计划或迹象；will 表预测或临时决定', 'It is going to rain. / I will help you.'],
    ['A2', '比较级与最高级', '单音节加 -er / -est；多音节用 more / most；不规则 good–better–best', 'taller / more beautiful / the best'],
    ['A2', '情态动词 must / should / have to', 'must 表必须 / 肯定推测；should 表建议；have to 表客观需要', 'You must wear a helmet. / You should rest.'],
    ['A2', '特殊疑问句与一般疑问句', '疑问词 + 一般疑问句语序；疑问词作主语时用陈述语序', 'Where did you go? / Who is on duty?'],
    ['A2', '反意疑问句基础', '前肯后否 / 前否后肯；附加问句与主句时态一致', 'You are a student, aren\'t you?'],
    ['A2', 'because / so / but / or 连接', 'because 表原因，so 表结果，but 表转折，or 表选择或否则；because 不与 so 连用', 'He was ill, so he stayed at home.'],
    ['A2', '动词不定式 to do', '表目的或作宾语；常见 want / hope / plan / decide + to do', 'I want to buy a book. / He went out to see a friend.'],
    ['A2', '频度副词与时间表达', 'always / usually / often / sometimes / never 位置多在实义动词前、be 后', 'She always gets up early.'],

    # B1
    ['B1', '现在完成进行时', 'have / has been + doing；表从过去持续到现在且可能继续', 'I have been learning English for five years.'],
    ['B1', '过去完成时', 'had + 过去分词；表「过去的过去」', 'He had left before I arrived.'],
    ['B1', '被动语态（一般时 / 情态）', 'be + 过去分词；时态体现在 be 上；情态动词后用 be done', 'The bridge was built in 1990. / It must be finished today.'],
    ['B1', 'used to / be used to', 'used to do 表过去常常；be used to doing 表习惯于', 'He used to live in Beijing. / She is used to getting up early.'],
    ['B1', '定语从句（关系代词）', 'who / which / that / whose；关系代词作主语或宾语，作宾语可省', 'The book that I bought is new.'],
    ['B1', '宾语从句', 'that / if / whether / 疑问词引导，一律用陈述语序', 'I don\'t know where he lives.'],
    ['B1', '条件句（零 / 第一 / 第二条件）', '真实条件主将从现；与现在事实相反用 if + 过去时, 主句 would do', 'If it rains, we will stay at home. / If I were you, I would go.'],
    ['B1', 'too...to / enough to / so...that', 'too + adj. + to do 表太……而不能；enough 修饰形容词后置；so + adj. + that', 'He is too young to go to school.'],
    ['B1', '间接引语', '时态向过去推移（客观真理除外）；人称、时间、地点相应变化', 'She said she would come the next day.'],
    ['B1', '动名词与不定式作宾语', 'enjoy / finish / mind / practise + doing；decide / hope / plan + to do', 'I enjoy reading. / He decided to stay.'],
    ['B1', '状语从句（时间 / 原因 / 让步基础）', 'when / while / as / before / after / until 引导时间；because / since / although 引导原因或让步', 'When I got home, my mother was cooking.'],

    # B2
    ['B2', '完成时与完成进行时综合', '将来完成时 will have done；过去完成进行时 had been doing', 'By the time you arrive, I will have finished the work.'],
    ['B2', '非限制性定语从句', '用逗号与主句隔开；指物用 which（不用 that），which 可指代整个主句', 'My father, who is a doctor, works very hard.'],
    ['B2', '名词性从句（主 / 表 / 同位语）', 'that / whether / 疑问词引导；主从谓动用单数；同位语从句解释抽象名词内容', 'The news that he won made us excited.'],
    ['B2', '虚拟语气（现在 / 过去相反）', 'if + 过去时（were）, 主句 would do；if + had done, 主句 would have done', 'If I had known it, I would have told you.'],
    ['B2', '情态动词表推测', 'must be 表肯定推测；can\'t be 表否定推测；must have done 表过去肯定推测；may / might 表可能', 'He must be at home. / She can\'t have left.'],
    ['B2', '分词作定语与状语', 'doing 表主动 / 进行；done 表被动 / 完成；Seeing from the hill... 注意主谓一致', 'Seen from the hill, the city looks beautiful.'],
    ['B2', '倒装（否定词句首 / only + 状语）', '否定词或 only + 状语置句首时，主句部分倒装（助动词 / be / 情态提前）', 'Never have I seen such a film. / Only then did I realize it.'],
    ['B2', '被动语态扩展', '现在进行时 / 完成时被动：is being done / has been done；非谓语被动 being done / done', 'The problem is being discussed now.'],
    ['B2', '连接副词与语篇衔接', 'however / therefore / moreover / besides / on the contrary；用分号或句号与前后句隔开', 'It was late. However, he kept working.'],
    ['B2', '强调句 It is...that...', 'It is / was + 被强调部分 + that / who + 其余部分；去掉结构句子仍完整', 'It was in the park that I met him.'],
    ['B2', 'it 形式主语与形式宾语', 'It is + adj./n. + to do / that；find / think / make + it + adj. + to do', 'I find it hard to finish the work.'],

    # C1
    ['C1', '倒装进阶', 'as 引导让步需倒装（adj./adv./n. + as + 主谓）；not until / hardly...when / no sooner...than 置句首时主句 / 前分句倒装', 'Hard as he tried, he failed. / No sooner had he left than the phone rang.'],
    ['C1', '混合虚拟与含蓄条件', '条件与结果时间不一致时分别选择形式；but for / without / otherwise 可含蓄表条件', 'But for your help, I would have failed.'],
    ['C1', 'should 虚拟（建议 / 坚持 / 命令）', 'suggest / insist / order / require / request 后 that 从句用 (should) + 动词原形', 'He suggested that we (should) start early.'],
    ['C1', '独立主格结构', '名词 / 代词 + 分词 / 形容词 / 介词短语，逻辑主语与主句不同', 'Weather permitting, we will go out.'],
    ['C1', '非谓语完成式与被动式', 'having done 表先于谓语；having been done 表被动且先于谓语；being done 表进行中的被动', 'Having finished the work, he went home.'],
    ['C1', '省略与替代', '状语从句省主语 + be（if possible / when asked）；so / not / do so 替代前文', 'If possible, call me today. / He asked me to go, and I did so.'],
    ['C1', '复杂名词性从句', 'whatever / whoever / whichever / whether...or 等引导主语 / 宾语 / 让步；注意与 no matter 的区分', 'Whatever you say is helpful. / Whoever comes first gets a prize.'],
    ['C1', '定语从句与同位语从句辨析', '同位语从句中 that 不作成分、不可省；定语从句中关系代词作成分、作宾语可省', 'The news that he won is true. / The news that he told me is true.'],
    ['C1', '比较结构 the more...the more', 'the + 比较级 + 主谓, the + 比较级 + 主谓；从句常用一般现在时表将来', 'The more you read, the more you know.'],
    ['C1', '名词化与学术语篇', '动词 / 形容词转名词（develop → development），使表达更正式简洁；注意搭配', 'The rapid development of technology has changed our life.'],

    # C2
    ['C2', '语篇级衔接与信息结构', '通过 this / such / the former / the latter 等指代与信息位安排实现跨句衔接', 'Such a view, however, overlooks the deeper causes.'],
    ['C2', '多重从句嵌套与长难句拆解', '学术语篇中层层修饰：先找主句主谓，再逐层切分定语 / 状语 / 同位语', 'The claim that the policy, which was introduced last year, has failed is disputed.'],
    ['C2', '高级倒装与修辞性省略', 'Not only...but also / Under no circumstances / Only when... 等置句首倒装，语气更强', 'Under no circumstances should we compromise our principles.'],
    ['C2', '独立结构与分词完成被动式综合', 'All things considered / Given the circumstances / Having been warned, ...', 'All things considered, the plan is worth trying.'],
    ['C2', '微妙情态与虚拟', 'should / were to / may have done / could have done 表推测、遗憾或委婉', 'Had it not been for the delay, we might have arrived earlier.'],
    ['C2', '名词化与学术搭配', 'a significant increase in / the implementation of / draw a distinction between', 'The implementation of the new policy requires careful planning.'],
    ['C2', '语域与风格转换', '正式 / 学术 / 口语语域的词与句法选择；同义表达在语体上的细微差别', '请求：I would be grateful if... / 口语：Can you...?'],
    ['C2', '复杂条件与让步', 'granted that / provided that / in so far as / even if 引导的复杂条件让步关系', 'Granted that the data are limited, the conclusion still holds.'],
    ['C2', '省略与避免重复', 'do so / one / that of / those who 等替代，使语篇精炼且逻辑清晰', 'The climate here is milder than that of my hometown.'],
    ['C2', '平行结构与逻辑严谨', '并列成分保持对称（名词对名词、从句对从句），避免逻辑错位', 'The report is clear, concise, and well documented.'],
]
