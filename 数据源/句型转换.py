# -*- coding: utf-8 -*-
"""句型转换：陈述↔疑问 / 陈述↔感叹 / 合并句子 / 直接↔间接引语 / 主动↔被动

字段约定（每条转换一句一答）：
  [原句, 目标形式, 转换后, 解析]
- 目标形式取固定名：一般疑问句 / 否定句 / 特殊疑问句 / 反意疑问句 / 感叹句 /
  合并为并列句 / 合并为复合句 / 间接引语 / 被动语态 / 同义改写
- 解析说明关键变化（助动词、语序、时态、人称、连接词）。
- 例句为项目自撰；规则为通行语法书归纳。
"""

CONVERT = [
 # ===== 陈述 → 一般疑问 / 否定 =====
 ['He plays football every day.', '一般疑问句', 'Does he play football every day?', '一般现在时第三人称单数：借 Does 提前，实义动词还原为 play'],
 ['She likes music.', '一般疑问句', 'Does she like music?', 'Does + 主语 + 动词原形'],
 ['They live in Nanjing.', '一般疑问句', 'Do they live in Nanjing?', '一般现在时非第三人称单数：Do + 主语 + 动词原形'],
 ['I am a student.', '一般疑问句', 'Are you a student?', 'be 动词提前；第一人称 I 变 you'],
 ['He is reading a book.', '一般疑问句', 'Is he reading a book?', 'be 动词提前，现在进行时不变'],
 ['We have finished the work.', '一般疑问句', 'Have you finished the work?', '现在完成时把 have 提前；we 变 you'],
 ['Tom went to Beijing yesterday.', '一般疑问句', 'Did Tom go to Beijing yesterday?', '一般过去时：Did + 主语 + 动词原形'],
 ['He will come tomorrow.', '一般疑问句', 'Will he come tomorrow?', 'will 提前'],
 ['She can swim.', '一般疑问句', 'Can she swim?', '情态动词提前'],
 ['I have a pen.', '一般疑问句', 'Do you have a pen?', '实义动词 have 的一般疑问句用 Do；I 变 you'],
 ['He plays football every day.', '否定句', 'He doesn\'t play football every day.', '第三人称单数否定：doesn\'t + 动词原形'],
 ['They live in Nanjing.', '否定句', 'They don\'t live in Nanjing.', '复数主语否定：don\'t + 动词原形'],
 ['I am a student.', '否定句', 'I am not a student.', 'be 动词后直接加 not'],
 ['Tom went to Beijing yesterday.', '否定句', 'Tom didn\'t go to Beijing yesterday.', '一般过去时否定：didn\'t + 动词原形'],
 ['She can swim.', '否定句', 'She can\'t swim.', '情态动词后加 not'],
 ['He will come tomorrow.', '否定句', 'He won\'t come tomorrow.', 'will 否定为 won\'t（will not）'],
 # ===== 陈述 → 特殊疑问 =====
 ['He plays football every day.', '特殊疑问句', 'What does he play every day?', '对宾语 football 提问：What + does + 主语 + 动词原形'],
 ['She lives in Nanjing.', '特殊疑问句', 'Where does she live?', '对地点提问：Where + does + 主语 + 动词原形'],
 ['Tom goes to school by bus.', '特殊疑问句', 'How does Tom go to school?', '对方式提问：How + 一般疑问句'],
 ['They went to Beijing last week.', '特殊疑问句', 'When did they go to Beijing?', '对时间提问：When + did + 主语 + 动词原形'],
 ['He is my brother.', '特殊疑问句', 'Who is he?', '对表语提问：用 Who 提问，接一般疑问句'],
 ['The book is on the desk.', '特殊疑问句', 'Where is the book?', '对地点提问：Where + is + 主语'],
 ['She likes music because it is relaxing.', '特殊疑问句', 'Why does she like music?', '对原因提问：Why + 一般疑问句；because 部分去掉'],
 ['There are 50 students in our class.', '特殊疑问句', 'How many students are there in your class?', '对数量提问：How many + 复数名词 + are there'],
 ['It will rain tomorrow.', '特殊疑问句', 'What will the weather be like tomorrow?', '对天气提问用 What ... be like；也可 How will the weather be tomorrow'],
 ['He has lived here for ten years.', '特殊疑问句', 'How long has he lived here?', '对时间段提问：How long + 一般疑问句'],
 ['She is reading a book.', '特殊疑问句', 'What is she doing?', '对正在做的事提问：What + be + 主语 + doing'],
 ['I go to school at seven.', '特殊疑问句', 'What time do you go to school?', '对时刻提问：What time + 一般疑问句；I 变 you'],
 # ===== 陈述 → 反意疑问 =====
 ['He is a teacher.', '反意疑问句', 'He is a teacher, isn\'t he?', '前肯后否，简短问句用 be + 代词'],
 ['She doesn\'t like coffee.', '反意疑问句', 'She doesn\'t like coffee, does she?', '前否后肯，简短问句用 does she'],
 ['They went home.', '反意疑问句', 'They went home, didn\'t they?', '一般过去时用 didn\'t they'],
 ['Let\'s go home.', '反意疑问句', 'Let\'s go home, shall we?', 'Let\'s 开头的反意问句用 shall we'],
 ['Open the window, please.', '反意疑问句', 'Open the window, please, will you?', '祈使句的反意问句用 will you'],
 ['I am right.', '反意疑问句', 'I am right, aren\'t I?', 'I am 的反意问句用 aren\'t I'],
 ['Nobody knows him.', '反意疑问句', 'Nobody knows him, do they?', '否定词 nobody 表否定，后加肯定问句；不定代词用 they'],
 ['Everything is ready.', '反意疑问句', 'Everything is ready, isn\'t it?', 'everything 一律用 it 指代'],
 ['He has finished his homework.', '反意疑问句', 'He has finished his homework, hasn\'t he?', '现在完成时的助动词 has，反意问句用 hasn\'t he'],
 # ===== 陈述 → 感叹 =====
 ['It is a nice day.', '感叹句', 'What a nice day it is!', 'What + a + adj. + n. + 主语 + 谓语'],
 ['The weather is fine.', '感叹句', 'How fine the weather is!', 'How + adj. + 主语 + 谓语'],
 ['He runs very fast.', '感叹句', 'How fast he runs!', 'How + adv. + 主语 + 谓语'],
 ['They are very kind.', '感叹句', 'How kind they are!', 'How + adj. + 主语 + 谓语'],
 ['She is a very beautiful girl.', '感叹句', 'What a beautiful girl she is!', '去掉 very，What + a + adj. + n. + 主语 + 谓语'],
 ['The story is interesting.', '感叹句', 'How interesting the story is!', 'How + adj. + 主语 + be'],
 ['It is a good idea.', '感叹句', 'What a good idea it is!', 'What + a + adj. + n. + 主语 + 谓语'],
 ['We had a great time.', '感叹句', 'What a great time we had!', 'What + a + adj. + n. + 主语 + 谓语'],
 # ===== 合并为并列句 / 复合句 =====
 ['He is old. He works hard.', '合并为并列句', 'He is old, but he works hard.', '转折关系用 but 连接两个并列分句'],
 ['I was tired. I went to bed early.', '合并为并列句', 'I was tired, so I went to bed early.', '因果关系用 so'],
 ['Hurry up. You will be late.', '合并为并列句', 'Hurry up, or you will be late.', '「否则」用 or；祈使句 + or + 陈述句'],
 ['Work hard. You will succeed.', '合并为并列句', 'Work hard, and you will succeed.', '「那么」用 and；祈使句 + and + 陈述句'],
 ['It was raining. We stayed at home.', '合并为复合句', 'Because it was raining, we stayed at home.', '原因用 because；从句可置于句首'],
 ['He was ill. He didn\'t go to school.', '合并为复合句', 'He didn\'t go to school because he was ill.', 'because 引导原因状语从句（结果在前）'],
 ['The film began. We arrived.', '合并为复合句', 'When we arrived, the film had begun.', 'when 表时间点；「过去的过去」用过去完成时'],
 ['He finished his homework. He went out.', '合并为复合句', 'After he finished his homework, he went out.', 'after 表先后'],
 ['She was reading. I was watching TV.', '合并为复合句', 'She was reading while I was watching TV.', 'while 表两个动作同时进行'],
 ['He will come. He will tell us.', '合并为复合句', 'When he comes, he will tell us.', 'when 引导时间状语从句，主将从现'],
 ['I know the man. He is a doctor.', '合并为复合句', 'I know the man who is a doctor.', 'who 引导定语从句，修饰先行词 the man'],
 ['This is the book. I bought it yesterday.', '合并为复合句', 'This is the book that/which I bought yesterday.', 'that/which 引导定语从句，作 bought 的宾语（可省）'],
 ['I have a friend. His father is a teacher.', '合并为复合句', 'I have a friend whose father is a teacher.', 'whose 表所属（「他的」）'],
 ['I don\'t know. Will he come?', '合并为复合句', 'I don\'t know whether he will come.', '宾语从句用 whether / if，语序为陈述语序'],
 ['Where does he live? Do you know?', '合并为复合句', 'Do you know where he lives?', '宾语从句用陈述语序，去掉助动词 does'],
 ['If it rains tomorrow. We will stay at home.', '合并为复合句', 'If it rains tomorrow, we will stay at home.', 'if 引导条件状语从句，主将从现'],
 ['He is very young. He can\'t go to school.', '同义改写', 'He is too young to go to school.', 'too...to 结构表「太……而不能」'],
 ['He is so old that he can\'t work.', '同义改写', 'He is too old to work.', 'so...that 与 too...to 互换'],
 ['The box is so heavy that I can\'t carry it.', '同义改写', 'The box is too heavy for me to carry.', 'too + adj. + for sb. + to do'],
 ['He runs fastest in our class.', '同义改写', 'He runs faster than any other student in our class.', '最高级 ↔ 比较级 + than any other'],
 # ===== 直接引语 → 间接引语 =====
 ['He says, "I am a student."', '间接引语', 'He says that he is a student.', '主句谓语 says 为现在时，从句时态不变；人称 I → he'],
 ['He said, "I am a student."', '间接引语', 'He said that he was a student.', '主句 said 为过去时，从句时态后退（am → was）；人称 I → he'],
 ['She said, "I can swim."', '间接引语', 'She said that she could swim.', 'can → could；I → she'],
 ['She said, "I will come back."', '间接引语', 'She said that she would come back.', 'will → would；I → she'],
 ['Tom said, "I have finished my homework."', '间接引语', 'Tom said that he had finished his homework.', '现在完成 → 过去完成；my → his'],
 ['He said, "I went to Beijing yesterday."', '间接引语', 'He said that he had gone to Beijing the day before.', '过去时 → 过去完成；yesterday → the day before'],
 ['He asked, "Do you like music?"', '间接引语', 'He asked whether/if I liked music.', '一般疑问接 whether / if；语序改陈述；时态后退'],
 ['He asked me, "Where do you live?"', '间接引语', 'He asked me where I lived.', '特殊疑问：保留疑问词，语序改陈述语序，时态后退'],
 ['The teacher asked, "When will you finish it?"', '间接引语', 'The teacher asked when we would finish it.', 'will → would；you → we；语序改陈述'],
 ['He said to me, "Go away."', '间接引语', 'He told me to go away.', '祈使句用 tell sb. to do'],
 ['She said to me, "Don\'t be late."', '间接引语', 'She told me not to be late.', '否定祈使句用 tell sb. not to do'],
 ['The teacher said, "The earth goes around the sun."', '间接引语', 'The teacher said that the earth goes around the sun.', '客观真理时态不变'],
 ['He said, "These books are mine."', '间接引语', 'He said that those books were his.', 'these → those；mine → his；are → were'],
 # ===== 主动 → 被动 =====
 ['We speak English in many countries.', '被动语态', 'English is spoken in many countries.', '一般现在时被动：am/is/are + done'],
 ['They built the bridge in 1990.', '被动语态', 'The bridge was built in 1990.', '一般过去时被动：was/were + done'],
 ['They will finish the work tomorrow.', '被动语态', 'The work will be finished tomorrow.', '一般将来时被动：will be + done'],
 ['The workers are repairing the road.', '被动语态', 'The road is being repaired.', '现在进行时被动：am/is/are being done'],
 ['They have played the song many times.', '被动语态', 'The song has been played many times.', '现在完成时被动：have/has been done'],
 ['They must hand in the homework on time.', '被动语态', 'The homework must be handed in on time.', '含情态动词：情态动词 + be + done；短语动词介词保留'],
 ['Someone cleans the room every day.', '被动语态', 'The room is cleaned every day.', '一般现在时被动；someone 省去'],
 ['They will hold the meeting next week.', '被动语态', 'The meeting will be held next week.', 'will be + done；hold → held'],
 ['We can finish the work in two days.', '被动语态', 'The work can be finished in two days.', '情态动词被动：can be + done'],
 ['He told us a story.', '被动语态', 'We were told a story. / A story was told to us.', '双宾语可把任一宾语变主语，另一宾语保留'],
 ['They made him work day and night.', '被动语态', 'He was made to work day and night.', '使役动词被动还原 to'],
 ['They saw him enter the room.', '被动语态', 'He was seen to enter the room.', '感官动词被动还原 to'],
 ['They happen to know the answer.', '被动语态', '（这两句不能用被动语态）', 'happen 为不及物动词，无被动语态'],
 # ===== 同义改写 =====
 ['He is old, and he works hard.', '同义改写', 'Although he is old, he works hard.', '并列句 ↔ 让步状语从句（but ↔ although）'],
 ['Because he was ill, he didn\'t come.', '同义改写', 'He didn\'t come because of his illness.', 'because + 从句 ↔ because of + 名词短语'],
 ['When he was asked, he said nothing.', '同义改写', 'When asked, he said nothing.', '状语从句主语与主句一致且含 be 时可省略「主语 + be」'],
 ['I don\'t know what I can do.', '同义改写', 'I don\'t know what to do.', '疑问词 + 从句 ↔ 疑问词 + 不定式'],
 ['He is too young to go to school.', '同义改写', 'He is so young that he can\'t go to school.', 'too...to ↔ so...that...not'],
 ['She spends an hour reading every day.', '同义改写', 'It takes her an hour to read every day.', 'spend time doing ↔ It takes sb. time to do'],
 ['I like English. She likes English, too.', '同义改写', 'I like English and so does she.', '肯定句的「也」可用 so + 助动词 + 主语'],
 ['He didn\'t go there. I didn\'t, either.', '同义改写', 'He didn\'t go there and neither did I.', '否定句的「也不」用 neither / nor + 助动词 + 主语'],
]

CONVERT_TYPES = ['一般疑问句', '否定句', '特殊疑问句', '反意疑问句', '感叹句',
                 '合并为并列句', '合并为复合句', '间接引语', '被动语态', '同义改写']


def all_data():
    return {'convert': CONVERT, 'convert_types': CONVERT_TYPES}


if __name__ == '__main__':
    from collections import Counter
    print(len(CONVERT))
    print(Counter(r[1] for r in CONVERT))
