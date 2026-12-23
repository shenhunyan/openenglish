# -*- coding: utf-8 -*-
"""句式题库：从句类型 / 句子结构 / 句子用途 / 特殊句式 判断题的例句池

字段：[句子, 答案（与对应数据表的类别名一致）, 解析]
用于组卷台「从句类型」「句子结构」「句子用途」「句式判断」四种题型；
解析在教师卷与自测里展示。
"""

# 从句类型（与 句子.CLAUSES 的类别名完全一致）
CLAUSE_Q = [
 ['He asked me where I lived.', '宾语从句', 'where 引导宾语从句，作 asked 的宾语，从句用陈述语序'],
 ['I think that he is right.', '宾语从句', 'that 引导宾语从句，不作成分，可省略'],
 ['She wondered if she could pass the exam.', '宾语从句', 'if 引导宾语从句，表「是否」'],
 ['Do you know when the meeting will begin?', '宾语从句', 'when 引导宾语从句，作 know 的宾语'],
 ['What he said surprised us.', '主语从句', 'What 引导主语从句，在从句中作 said 的宾语'],
 ['It is unknown when he will come back.', '主语从句', 'it 作形式主语，when 从句是真正的主语'],
 ['Whether we can finish the work on time is still a question.', '主语从句', 'Whether 引导主语从句，置于句首'],
 ['The question is whether we can finish it on time.', '表语从句', 'whether 从句位于 be 动词之后作表语'],
 ['It looks as if it is going to rain.', '表语从句', 'as if 从句位于系动词 looks 之后作表语'],
 ['That is why he was late.', '表语从句', 'why 从句位于 is 之后作表语'],
 ['The news that our team won the game made us excited.', '同位语从句', 'that 从句解释 news 的具体内容，不作句子成分'],
 ['I have no idea where he has gone.', '同位语从句', 'where 从句解释 idea 的内容'],
 ['The fact that he lied to us made us angry.', '同位语从句', 'that 从句说明 fact 的具体内容'],
 ['The book that I borrowed from the library is interesting.', '定语从句（限制性）', 'that 从句修饰先行词 the book，限制其范围'],
 ['I still remember the day when we first met.', '定语从句（限制性）', 'when 从句修饰先行词 the day，作时间状语'],
 ['This is the boy who helped me yesterday.', '定语从句（限制性）', 'who 从句修饰先行词 the boy，在从句中作主语'],
 ['The reason why he was absent is not clear.', '定语从句（限制性）', 'why 从句修饰先行词 the reason'],
 ['Do you know the man whose bike was stolen?', '定语从句（限制性）', 'whose 从句修饰先行词 the man，表所属'],
 ['My father, who is a doctor, works very hard.', '定语从句（非限制性）', '逗号隔开，补充说明先行词 my father，关系词不可省'],
 ['He passed the exam, which made his parents happy.', '定语从句（非限制性）', 'which 指代整个主句，非限制性定语从句'],
 ['This is the house in which we lived ten years ago.', '定语从句（介词 + which / whom）', '介词 in 提前，in which = where'],
 ['The teacher to whom I spoke is very patient.', '定语从句（介词 + which / whom）', '介词 to 提前，to whom 指人'],
 ['I will call you as soon as I arrive.', '时间状语从句', 'as soon as 引导时间状语从句，主将从现'],
 ['He was reading while I was watching TV.', '时间状语从句', 'while 引导时间状语从句，表两个动作同时进行'],
 ['We had waited for two hours before the bus came.', '时间状语从句', 'before 引导时间状语从句'],
 ['If it rains tomorrow, we will stay at home.', '条件状语从句', 'if 引导条件状语从句，主将从现'],
 ['You will fail unless you work harder.', '条件状语从句', 'unless = if...not，引导条件状语从句'],
 ['As long as you keep trying, you will succeed.', '条件状语从句', 'as long as 引导条件状语从句'],
 ['Because he was ill, he didn\'t go to school.', '原因状语从句', 'because 引导原因状语从句；不能与 so 连用'],
 ['Since you are free, you can help me.', '原因状语从句', 'since 表已知原因，引导原因状语从句'],
 ['Now that the weather is fine, let\'s go out for a walk.', '原因状语从句', 'now that 表「既然」，引导原因状语从句'],
 ['Although it was late, he kept working.', '让步状语从句', 'although 引导让步状语从句；不能与 but 连用'],
 ['Even if it rains, the match will go on.', '让步状语从句', 'even if 引导让步状语从句'],
 ['Whatever you say, I won\'t change my mind.', '让步状语从句', 'whatever 相当于 no matter what，引导让步状语从句'],
 ['Child as he is, he knows a lot.', '让步状语从句', 'as 引导让步状语从句，表语 child 前置构成倒装'],
 ['He got up early so that he could catch the first bus.', '目的状语从句', 'so that 引导目的状语从句，从句含情态动词 could'],
 ['She spoke slowly in order that everyone could follow her.', '目的状语从句', 'in order that 引导目的状语从句，从句含 could'],
 ['He was so tired that he fell asleep at once.', '结果状语从句', 'so...that 引导结果状语从句（so + adj.）'],
 ['It was such a hot day that nobody wanted to go out.', '结果状语从句', 'such...that 引导结果状语从句（such + a + adj. + n.）'],
 ['Where there is a will, there is a way.', '地点状语从句', 'where 引导地点状语从句，前无先行词'],
 ['You can go wherever you like.', '地点状语从句', 'wherever 引导地点状语从句'],
 ['Do as I told you.', '方式状语从句', 'as 引导方式状语从句'],
 ['He talks as if he knew everything.', '方式状语从句', 'as if 引导方式状语从句，用虚拟语气'],
 ['He runs faster than I do.', '比较状语从句', 'than 引导比较状语从句'],
 ['She sings as beautifully as her sister does.', '比较状语从句', 'as...as 引导比较状语从句'],
]

# 句子结构（与 句子.SENT_STRUCT 的类别名一致）
SENT_Q = [
 ['He likes reading.', '简单句', '只有一个主谓结构（SVO）'],
 ['Tom and Jack are good friends.', '简单句', '并列主语仍是一个主谓结构（SVP）'],
 ['He is old, but he works hard.', '并列句', 'but 连接两个地位平等的分句'],
 ['Come early, or you will miss the bus.', '并列句', '祈使句 + or + 陈述句，构成并列句'],
 ['I know that he is right.', '复合句', '主句 I know + 宾语从句 that he is right'],
 ['When I got home, my mother was cooking.', '复合句', '主句 + 时间状语从句'],
 ['The boy who is standing there is my brother.', '复合句', '主句 + 定语从句'],
 ['He told me that he would come, but I didn\'t believe him.', '并列复合句', 'but 连接并列句，前一分句含宾语从句'],
 ['She was ill, so she didn\'t go to school.', '并列句', 'so 连接两个分句，表因果并列'],
 ['Although he is young, he knows a lot.', '复合句', '主句 + 让步状语从句'],
 ['The book that you lent me is very useful.', '复合句', '主句 + 定语从句'],
 ['We must hurry, or we will be late for the meeting.', '并列句', 'or 连接两个并列分句，表「否则」'],
 ['She sings and dances well.', '简单句', '并列谓语，仍是一个主谓结构'],
 ['The boy opened the door and went out.', '简单句', '两个谓语共用一个主语'],
 ['His father is a doctor and his mother is a teacher.', '并列句', 'and 连接两个主系表分句'],
 ['Hurry up, and you will catch the early bus.', '并列句', '祈使句 + and + 陈述句，构成并列句'],
 ['I like tea, while my brother likes coffee.', '并列句', 'while 表对比，连接两个并列分句'],
 ['He was tired, so he went to bed early.', '并列句', 'so 连接两个分句，表因果'],
 ['I don\'t know whether he will come.', '复合句', '主句 + 宾语从句'],
 ['The problem is that we have no time.', '复合句', '主句 + 表语从句'],
 ['What he said is true.', '复合句', '主语从句 + 主句谓语'],
 ['The man who lives next door is a policeman.', '复合句', '主句 + 定语从句'],
 ['If you work hard, you will make progress.', '复合句', '主句 + 条件状语从句'],
 ['Go and see what he is doing.', '复合句', '祈使句 + 宾语从句'],
 ['He asked me where I had been, and I told him the truth.', '并列复合句', 'and 连接两个分句，前句含宾语从句'],
 ['The teacher said that we would have a test, but nobody believed her.', '并列复合句', 'but 连接两个分句，前句含宾语从句'],
 ['When I arrived, my friend was waiting for me.', '复合句', '主句 + 时间状语从句'],
]

# 句子用途（与 句子.SENT_FUNC 的类别名一致）
FUNC_Q = [
 ['Do you like English?', '一般疑问句', '把助动词 do 提到句首，用 yes / no 回答'],
 ['Where do you live?', '特殊疑问句', '疑问词 where + 一般疑问句语序'],
 ['Who is your English teacher?', '特殊疑问句', '疑问词 who 作主语，用陈述语序'],
 ['You are a student, aren\'t you?', '反意疑问句', '前肯后否，附加问句用 aren\'t you'],
 ['He isn\'t a doctor, is he?', '反意疑问句', '前否后肯，附加问句用 is he'],
 ['How beautiful the garden is!', '感叹句', 'How + adj. + 主语 + 谓语'],
 ['What a nice day it is!', '感叹句', 'What + a + adj. + n. + 主语 + 谓语'],
 ['Open the door, please.', '祈使句', '动词原形开头，省略主语 you'],
 ['Don\'t be late again.', '祈使句', '否定祈使句以 Don\'t + 动词原形开头'],
 ['Do you like tea or coffee?', '选择疑问句', '一般疑问句 + or + 选择部分'],
 ['Which is bigger, the sun or the moon?', '选择疑问句', '特殊疑问句 + A or B'],
 ['She lives in Nanjing.', '陈述句', '主语 + 谓语 + 状语，陈述事实'],
 ['There are some apples on the table.', 'there be 句型', 'There + be + 主语 + 状语，表「某处有某物」'],
 ['Is there a hospital near here?', '一般疑问句', 'there be 句型变一般疑问句，把 be 提前'],
 ['What does your father do?', '特殊疑问句', '疑问词 what + 一般疑问句语序'],
 ['Does she like music or sports?', '选择疑问句', '一般疑问句 + or + 选择部分'],
 ['Please don\'t talk in class.', '祈使句', '否定祈使句以 Don\'t + 动词原形开头'],
 ['What an interesting book it is!', '感叹句', 'What + an + adj. + n. + 主语 + 谓语'],
 ['How fast he runs!', '感叹句', 'How + adv. + 主语 + 谓语'],
 ['You have finished your homework, haven\'t you?', '反意疑问句', '前肯后否；谓语为 have finished，附加问句用 haven\'t you'],
 ['There will be a meeting tomorrow.', 'there be 句型', 'there be 的将来时形式'],
 ['It is a sunny day today.', '陈述句', '主语 + 系动词 + 表语，陈述事实'],
]

# 特殊句式 / 倒装 / 虚拟语气 / 省略 / 插入语（答案在 PATTERN_OPTS 中）
PATTERN_OPTS = ['强调句', '倒装句（部分倒装）', '倒装句（全部倒装）', '省略句', '插入语', 'it 的用法', 'so / such 句型', '祈使句 + and / or + 陈述句', '虚拟语气', 'there be 句型']
PATTERN_Q = [
 ['It was in the park that I met her.', '强调句', 'It is / was + 被强调部分 + that...；去掉 It was...that 句子仍完整'],
 ['It is he who often helps me.', '强调句', '被强调部分指人且作主语，可用 who'],
 ['It was not until midnight that he came back.', '强调句', '强调 not until 结构，用 that 连接，不用倒装'],
 ['I do hope you can come.', '强调句', 'do / does / did 强调谓语动词，后接动词原形'],
 ['Never have I seen such a film.', '倒装句（部分倒装）', '否定词 never 置句首，助动词 have 提到主语前'],
 ['Only then did I realize my mistake.', '倒装句（部分倒装）', 'only + 状语置句首，主句用部分倒装'],
 ['Not until midnight did he come back.', '倒装句（部分倒装）', 'not until 置句首，主句部分倒装'],
 ['Child as he is, he knows a lot.', '倒装句（部分倒装）', 'as 引导让步状语从句，表语前置构成倒装'],
 ['Here comes the bus.', '倒装句（全部倒装）', 'here 置句首、主语为名词，谓语全部倒装'],
 ['On the wall hangs a picture.', '倒装句（全部倒装）', '地点状语置句首，谓语 hangs 全部提到主语前'],
 ['Gone are the days when we were poor.', '倒装句（全部倒装）', '过去分词 gone 置句首，谓语全部倒装'],
 ['If necessary, call me.', '省略句', 'if it is necessary 的省略，从句主语与 be 一并省略'],
 ['When asked, he said nothing.', '省略句', 'when he was asked 的省略'],
 ['He is, I think, a good student.', '插入语', 'I think 为独立成分，不影响句子结构'],
 ['I find it hard to finish the work.', 'it 的用法', 'it 作形式宾语，真正宾语是 to finish the work'],
 ['It is important to learn English.', 'it 的用法', 'it 作形式主语，真正主语是 to learn English'],
 ['He is too young to go to school.', 'so / such 句型', 'too + adj. + to do 表否定结果'],
 ['He was so tired that he fell asleep at once.', 'so / such 句型', 'so + adj. + that 引导结果状语从句'],
 ['Work hard and you will succeed.', '祈使句 + and / or + 陈述句', '祈使句相当于条件句，and 表顺承'],
 ['If I were you, I would take the offer.', '虚拟语气', '与现在事实相反：从句过去式（be 用 were），主句 would + 动词原形'],
 ['If I had studied harder, I would have passed the exam.', '虚拟语气', '与过去事实相反：从句 had done，主句 would have done'],
 ['Without your help, I would have failed.', '虚拟语气', '含蓄条件句，without 相当于 if it had not been for'],
 ['I wish I were as tall as you.', '虚拟语气', 'wish 后从句用过去式表与现在事实相反的愿望'],
 ['I wish I had taken your advice.', '虚拟语气', 'wish 后从句用 had done 表与过去事实相反'],
 ['It is high time that we went home.', '虚拟语气', 'It is high time that + 主语 + 过去式'],
 ['The doctor suggested that he (should) stop smoking.', '虚拟语气', 'suggest 表「建议」，从句用 (should) + 动词原形'],
 ['There are some apples on the table.', 'there be 句型', 'There + be + 主语 + 状语，表存在'],
 ['Neither did I.', '倒装句（部分倒装）', 'neither 置句首表「也不」，助动词 did 提到主语前'],
 ['Only in this way can we solve the problem.', '倒装句（部分倒装）', 'only + 介词短语置句首，主句用部分倒装'],
 ['May you succeed!', '倒装句（部分倒装）', 'may 表祝愿，置于主语前'],
]


def all_data():
    return {'clause_q': CLAUSE_Q, 'sent_q': SENT_Q, 'func_q': FUNC_Q,
            'pattern_q': PATTERN_Q, 'pattern_opts': PATTERN_OPTS}


if __name__ == '__main__':
    d = all_data()
    for k, v in d.items():
        print(k, len(v))
