# -*- coding: utf-8 -*-
"""小品词 / 介词的义项与反查索引

两个用途：
1. PARTICLE_SENSES：某个介词/副词小品词本身有哪些常见义项（up = 向上 / 完全 / 出现 / 接近…），带例词。
2. 「介词反查」视图不单独存数据，运行时从 短语.py + 搭配.py 的全部条目里按「含该词」反查出来，
   所以每加一条短语自动进入各小品词的索引，不会漏。

字段：PARTICLE_SENSES = [小品词, 义项类别, 说明, 例词/例短语]
      PARTICLE_NOTES  = [小品词, 用法要点]
"""

# 小品词 / 介词列表（反查芯片顺序：高频在前）
PARTICLES = ['in', 'on', 'at', 'to', 'for', 'with', 'from', 'by', 'as', 'of', 'about',
             'into', 'through', 'after', 'around',
             'up', 'down', 'out', 'off', 'over', 'back', 'away', 'along', 'across']

# [小品词, 义项, 说明, 例]
PARTICLE_SENSES = [
 # ===== in =====
 ['in', '在……里面（空间）', 'in + 大空间、容器；与 at（点）/ on（面）相对', 'in the room / in the bag'],
 ['in', '在……之内（时间）', 'in + 月/季/年/世纪、上午下午晚上；表示「在……之后」（将来时）', 'in May / in 2024 / in two days'],
 ['in', '用……（语言/材料/方式）', 'in + 语言、声音、材料、方式', 'in English / in ink / in a loud voice'],
 ['in', '穿着', 'in + 颜色/衣服，表状态（= dressed in）', 'a girl in red / in uniform'],
 ['in', '在……方面', 'in + 抽象范围（学科、领域、兴趣）', 'be interested in music / be weak in maths'],
 ['in', '进入（动词 + in）', 'come in / get in / go in / let in：动作方向是「进」', 'Come in, please. / Let the dog in.'],
 ['in', '包含 / 参与 / 加入', 'take part in / join in / be in：参加、属于', 'take part in the game'],
 ['in', '（状态）处于', 'in + 抽象名词表状态', 'in trouble / in danger / in a hurry / in silence'],
 ['in', '（结果 / 数量）以……计', 'in + 单位表计量或换算', 'paid in cash / measured in metres'],
 # ===== on =====
 ['on', '在……上面（表面/接触）', 'on + 表面、墙上、桌子上；与 in（内部）、at（点）相对', 'on the desk / on the wall'],
 ['on', '具体某天 / 星期', 'on + 具体日期、星期、某天的上下午', 'on Monday / on May 1st / on the morning of May 1st'],
 ['on', '关于（学术/专题）', 'on 指专门论述（与 about 一般谈论相区别）', 'a book on history / a lecture on law'],
 ['on', '（状态）进行中 / 在……上', 'on + 名词表进行、生效、值勤', 'on show / on sale / on duty / on holiday / on fire'],
 ['on', '穿戴 / 携带', 'on one\'s body / on one\'s person', 'The coat is on him. / Have you got money on you?'],
 ['on', '（时间）一……就……', 'on + doing / on + 名词表「一……就」', 'On arriving, he called me. / On my arrival, ...'],
 ['on', '继续 / 向前', 'go on / carry on / keep on / move on：持续性', 'go on with your work'],
 ['on', '开 / 接上（设备）', 'turn on / switch on / put on：接通', 'turn on the light'],
 # ===== at =====
 ['at', '在（点）', 'at + 小地点、门前、车站、门口；与 in / on 相对', 'at the gate / at the bus stop / at home'],
 ['at', '在（时刻/年龄）', 'at + 具体时刻、年龄、节日点', 'at eight / at noon / at the age of six'],
 ['at', '从事 / 处于（状态）', 'at + 名词表做某事、在……状态', 'at work / at play / at table / at breakfast'],
 ['at', '朝 / 向（目标）', 'look at / point at / aim at / laugh at：动作方向', 'Look at the blackboard.'],
 ['at', '以（速度/价格/温度）', 'at + 数值表速度、价格、温度', 'at full speed / at the price of $5 / at 30°C'],
 ['at', '擅长 / 差（形容词后）', 'be good at / be bad at / be expert at', 'She is good at English.'],
 ['at', '（程度）极 / 完全', 'at all / at least / at most / at first / at last', 'not at all / at least'],
 # ===== to =====
 ['to', '到 / 向（方向）', 'go to / come to / fly to：终点或方向', 'go to school / fly to Beijing'],
 ['to', '给 / 对（对象）', 'give sth. to sb. / talk to sb. / write to sb.', 'Give the book to him.'],
 ['to', '（时刻）差几分到', 'to 表「差……分」到某点', 'a quarter to eight（7:45）'],
 ['to', '（范围）到 / 在……方面', 'from...to... / to some extent / to my surprise', 'from Monday to Friday'],
 ['to', '导致 / 变成', 'come to / turn to / grow to / fall to：结果', 'Water turns to ice.'],
 ['to', '（比较）比 / 相对于', 'prefer A to B / superior to / senior to', 'prefer tea to coffee'],
 ['to', '（不定式）去做（不是介词）', 'to + 动词原形表目的、不定式', 'I want to go. / in order to learn'],
 ['to', '（介词 to）后接 doing', 'look forward to / be used to / devote to / object to：这儿的 to 是介词', 'look forward to hearing from you'],
 # ===== for =====
 ['for', '为了 / 给', '表目的、对象、受益者', 'a gift for you / study for the exam'],
 ['for', '（时间）持续', 'for + 时间段（与 since 区别：since 是起点）', 'for two hours / for a long time'],
 ['for', '因为 / 由于', 'for + 名词表原因；for 也可作并列连词表「因为」', 'for this reason / for fear of'],
 ['for', '去往 / 前往', 'leave for / set off for / be bound for：目的地', 'leave for Beijing'],
 ['for', '换取 / 以……价格', 'pay for / exchange for / sell for', 'I paid ten yuan for the book.'],
 ['for', '赞成 / 支持', 'be for / be against：赞成与反对', 'Are you for or against the plan?'],
 ['for', '（比例）每 / 折合', 'for + 数量表比率', 'three for a dollar'],
 # ===== with =====
 ['with', '和 / 与', 'together with / with sb.：伴随对象', 'I went there with my friend.'],
 ['with', '用（工具/材料/方式）', 'with + 工具或身体部位；与 by（方式方法）、in（语言材料）区分', 'cut it with a knife / write with a pen'],
 ['with', '带有 / 具有', 'with + 名词表特征、附属', 'a house with a garden / a man with glasses'],
 ['with', '随着', 'with + 名词表随之变化', 'with the development of / with time going by'],
 ['with', '关于 / 对（形容词后）', 'be angry with / be strict with / be satisfied with / be familiar with', 'He is strict with us.'],
 ['with', '（原因）因为 / 由于', 'with + 情绪名词表原因', 'jump with joy / shake with fear'],
 ['with', '（复合结构）with + 宾语 + 宾补', 'with + 宾语 + doing / done / to do / 形容词 / 介词短语', 'With so much work to do, I can\'t go.'],
 # ===== from =====
 ['from', '从（起点）', 'from + 地点/时间起点；from...to...', 'from Beijing to Shanghai / from 8 to 10'],
 ['from', '来自 / 出自', 'come from / be from / be made from（看不出材料）', 'She comes from Nanjing.'],
 ['from', '（来源/根据）由 / 据', 'know from / learn from / judge from', 'From what he said, he is honest.'],
 ['from', '（距离/区别）离 / 与……不同', 'far from / be different from / be absent from', 'far from the city'],
 ['from', '（避免/阻止）', 'keep from / stop from / prevent from / protect from：阻止、保护', 'The rain kept us from going out.'],
 ['from', '（原因）因', 'die from（外因）/ suffer from / be tired from', 'He suffers from a bad cold.'],
 # ===== by =====
 ['by', '通过 / 用（方法）', 'by + 交通工具、方式、手段；与 with（工具）区分', 'by bus / by email / by hand'],
 ['by', '在……旁边', 'by + 地点表靠近', 'a house by the river / sit by the window'],
 ['by', '到……之前 / 不迟于', 'by + 时间点（与完成时连用）；by the end of', 'by the end of last year / by then'],
 ['by', '（数量）以……计 / 按……', 'sell by weight / paid by the hour', 'paid by the hour'],
 ['by', '（被动施动者）被 / 由', 'by + 施动者（被动语态）', 'The book was written by Lu Xun.'],
 ['by', '（程度）以……之差 / 相差', 'by far / increase by 20%', 'He is taller by a head.'],
 # ===== as =====
 ['as', '作为 / 当作', 'as + 名词表身份；treated as / work as', 'She works as a teacher.'],
 ['as', '像……一样（同级比较）', 'as + adj./adv. + as；否定 not as/so...as', 'He is as tall as his father.'],
 ['as', '当……时 / 随着', 'as 引导时间状语从句表同时或「随着」', 'As time goes by, things change.'],
 ['as', '因为 / 既然', 'as 引导原因状语从句，语气弱于 because', 'As it was raining, we stayed at home.'],
 ['as', '虽然（倒装）', 'as 引导让步状语从句，表语/状语/动词原形前置', 'Child as he is, he knows a lot.'],
 ['as', '正如 / 照……', 'as 引导方式状语从句或非限制性定语从句', 'Do as I told you. / As we know, ...'],
 # ===== of =====
 ['of', '……的（所属/所有）', 'of 表所属、所有、整体中的部分', 'the name of the book / a friend of mine'],
 ['of', '属于 / 关于 / 关于内容', 'the topic of / tell of / think of', 'a story of love'],
 ['of', '由……组成 / 来自', 'be made of（看得出材料）/ be made up of（组成）', 'a desk made of wood'],
 ['of', '（数量/计量）', 'a piece of / a glass of / a lot of：量词', 'a cup of tea / two pieces of paper'],
 ['of', '（属性）有 / 带', 'be of + 抽象名词 = be + adj.', 'be of value / be of help / be of importance'],
 ['of', '（比较/范围）', 'the best of all / of all the students', 'Of all the books, this is the best.'],
 # ===== about =====
 ['about', '关于', 'about 一般谈论；on 专题论述', 'a book about China / talk about it'],
 ['about', '大约 / 左右', 'about + 数词（口语近似）', 'about ten people / about two hours'],
 ['about', '（到处）周围 / 四处', 'about + 动词表四处、游荡', 'walk about the town / look about'],
 ['about', '（打算）要做', 'be about to do：即将', 'He was about to leave when the phone rang.'],
 ['about', '（形容词后）对……', 'be worried about / be crazy about / be curious about', 'She is worried about her son.'],
 # ===== into =====
 ['into', '进入', 'go into / walk into / get into：动作由外入内', 'walk into the room'],
 ['into', '变成（转化）', 'turn into / change into / grow into / cut into', 'Water turns into ice.'],
 ['into', '（研究/）撞上 / 陷入', 'run into / look into / break into / get into', 'He got into trouble.'],
 ['into', '（除以/）分成', 'divide into / be divided into', 'The class is divided into four groups.'],
 # ===== through =====
 ['through', '穿过（内部）', 'through + 立体空间穿过；与 across（表面）区别', 'walk through the forest'],
 ['through', '通过 / 凭借', 'through + 方式、媒介、人', 'through hard work / through a friend'],
 ['through', '（时间）整个 / 从开始到结束', 'all through the night / through the year', 'all through the night'],
 ['through', '（经历）度过 / 经历', 'go through / live through / get through', 'She went through a hard time.'],
 ['through', '（看穿/审查）', 'look through / go through / see through', 'look through the paper'],
 # ===== after =====
 ['after', '在……之后（时间）', 'after + 时间点/从句；after that', 'after dinner / after he left'],
 ['after', '在……后面（顺序/位置）', 'after 表次序在后', 'Read after me. / After you.'],
 ['after', '像…… / 以……为榜样', 'name after / look after / take after', 'He takes after his father.'],
 ['after', '（追求）寻找', 'go after / look after / ask after / be after', 'go after the thief'],
 # ===== around =====
 ['around', '在……周围 / 绕过', 'around + 圆形或围拢；与 about 近似', 'sit around the table / travel around the world'],
 ['around', '大约 / 左右（口语）', 'around + 数词', 'around six o\'clock'],
 ['around', '到处 / 四处', 'look around / show around / turn around', 'Look around the shop.'],
 ['around', '（时间）来 / 转身 / 闲逛', 'come around / get around / fool around / turn around', 'He came around to see us.'],
 # ===== up =====
 ['up', '向上 / 起来', 'look up / get up / stand up / pick up：由低到高', 'stand up / raise your hand up'],
 ['up', '完全 / 彻底（动词 + up）', 'eat up / use up / clean up / give up / break up：动作完成', 'Eat it up. / The food is used up.'],
 ['up', '出现 / 露面', 'show up / turn up / come up / finish up', 'He didn\'t turn up.'],
 ['up', '接近 / 靠近', 'come up to / go up to / walk up to', 'He walked up to me and said hello.'],
 ['up', '（关系）由小到大、增强', 'build up / grow up / bring up / fry up', 'The city is growing up fast.'],
 ['up', '（数量）增长 / 提高', 'go up / turn up / speed up / push up', 'Prices are going up.'],
 ['up', '（结束/终止）', 'give up / pay up / wrap up / sum up', 'Let\'s sum up.'],
 # ===== down =====
 ['down', '向下', 'sit down / lie down / look down / fall down', 'Sit down, please.'],
 ['down', '（减少/减弱）', 'turn down / slow down / cut down / bring down', 'Turn down the music.'],
 ['down', '（写）记录 / 写下来', 'write down / put down / take down / note down', 'Write it down.'],
 ['down', '（失败/垮掉）', 'break down / go down / fall down / put down', 'The car broke down.'],
 ['down', '（拒绝）否决', 'turn down / vote down', 'She turned down the invitation.'],
 ['down', '沿……而下（介词）', 'walk down the street / run down the hill', 'He walked down the street.'],
 # ===== out =====
 ['out', '向外 / 出来', 'come out / go out / get out / look out / take out', 'He took out a pen.'],
 ['out', '完全 / 彻底（耗尽）', 'use up / sell out / run out / give out / work out', 'The money ran out.'],
 ['out', '（发出）声/光/气味', 'give out / give off / send out / shout out', 'The flowers give out a sweet smell.'],
 ['out', '（省略/删去/遗漏）', 'leave out / cross out / cut out / miss out / point out', 'Don\'t leave out the important word.'],
 ['out', '（结果）结果是 / 证明是', 'turn out / work out / come out / find out', 'It turned out to be a fine day.'],
 ['out', '（挑选/分出）', 'pick out / sort out / figure out / make out', 'Can you make out what he said?'],
 # ===== off =====
 ['off', '离开 / 脱离', 'take off / get off / set off / turn off / drive off', 'The plane took off.'],
 ['off', '关掉 / 断开', 'turn off / switch off / cut off / shut off', 'Turn off the light, please.'],
 ['off', '（分离）移开 / 撕下', 'take off / pull off / break off / off the table', 'He took off his coat.'],
 ['off', '（中断/取消）', 'call off / break off / cut off / put off', 'The match was called off.'],
 ['off', '（状态）下班/打折/休息', 'be off / take a day off / 20% off / be off duty', 'I have a day off tomorrow.'],
 ['off', '（远离）离……多远', 'far off / off the coast / a village off the road', 'The island is off the coast.'],
 # ===== over =====
 ['over', '越过 / 越过上方', 'jump over / climb over / fly over / go over', 'The plane flew over the city.'],
 ['over', '结束', 'be over / game over / all over', 'The meeting is over.'],
 ['over', '（遍及）到处 / 全面', 'all over the world / look over / wander over', 'He is famous all over the world.'],
 ['over', '（超过）多于 / 在……之上', 'over + 数量 = more than；over 20 people', 'over ten years / over 100 books'],
 ['over', '（再次/反复）', 'do over / think over / talk over / start over', 'Think it over.'],
 ['over', '（控制）在……上方 / 对……负责', 'be in charge of / have control over / watch over', 'She watched over the sick child.'],
 # ===== back =====
 ['back', '回来 / 回去', 'come back / get back / go back / be back / turn back', 'He will come back next week.'],
 ['back', '归还 / 取回', 'give back / take back / get back / read back / pay back', 'Please give back my pen.'],
 ['back', '（向后）往回', 'look back / step back / hold back / draw back', 'He looked back at the school.'],
 ['back', '阻止 / 抑制', 'hold back / keep back / set back / turn back', 'She held back her tears.'],
 # ===== away =====
 ['away', '离开 / 走开', 'go away / walk away / run away / drive away / be away from', 'The boy ran away.'],
 ['away', '（拿走/移走）', 'take away / put away / throw away / give away / carry away', 'Please put away your books.'],
 ['away', '放弃 / 送走', 'give away / send away / turn away / back away', 'He gave away his old books.'],
 ['away', '（距离）相隔', 'far away / two miles away / a week away', 'The station is two miles away.'],
 # ===== through / along / across =====
 ['along', '沿着', 'walk along the river / along the street', 'We walked along the street.'],
 ['along', '一起 / 伴随', 'come along / go along with / bring along / sing along', 'Come along with us.'],
 ['across', '横过 / 穿过（表面）', 'walk across the road / swim across the river / run across', 'He walked across the street.'],
 ['across', '在……对面', 'across from / across the street', 'The bank is across from the school.'],
]

# 用法要点
PARTICLE_NOTES = [
 ['in / on / at（时间）', 'in + 年月季世纪、早中晚；on + 具体某天、星期、某天早中晚；at + 时刻、年龄、节日点', 'in May / on Monday / at 7 o\'clock'],
 ['in / on / at（地点）', 'in + 空间内部；on + 表面；at + 点（门口、车站、家）', 'in the room / on the wall / at the gate'],
 ['in / on（身体部位与表面）', 'in + 内部（身体器官、球场内）；on + 表面（墙上、脸上、身上）', 'a pain in the leg / on the wall'],
 ['to / for（对象）', 'to 指方向、接受者（give sth. to sb.）；for 指受益者、目的（buy sth. for sb.）', 'give it to me / buy it for me'],
 ['with / by / in（工具方式）', 'with + 工具/身体；by + 方式、交通工具；in + 语言、材料、声音', 'cut it with a knife / by bus / in English'],
 ['as / like', 'as 表「作为」或「正如」（事实）；like 表「像……一样」（比喻）', 'She works as a teacher. / He looks like his father.'],
 ['between / among', 'between 两者之间（也可指多者中两两）；among 三者及以上之间', 'between you and me / among the students'],
 ['through / across / over / past', 'through 内部穿过；across 表面横穿；over 越过上方；past 经过', 'through the forest / across the road / over the wall / past the shop'],
 ['in / after（时间之后）', 'in + 一段时间（现在时起算将来）；after + 具体时间点（过去或将来）', 'in two days / after two days'],
 ['since / for（时间）', 'since + 起点（与完成时连用）；for + 时间段', 'since 2015 / for ten years'],
 ['above / over / on', 'above 高于（不接触）；over 正上方、覆盖；on 接触表面', 'above the clouds / over the table / on the table'],
 ['below / under / beneath', 'below 低于（水平）；under 正下方、覆盖之下', 'below the line / under the table'],
 ['beside / besides', 'beside 在……旁边；besides 除……之外（还有）', 'sit beside me / Besides you, I have no friends.'],
 ['except / except for / except that', 'except 排除同类；except for 排除不同类（先评价后细节）；except that + 从句', 'All went except Tom. / The picture is good except for the colours.'],
 ['until / till', 'until 主句用延续性动词表「直到」；not...until 主句用非延续性动词表「直到……才」', 'Wait until I come. / He didn\'t leave until midnight.'],
 ['by / until', 'by 表「不迟于」（动作完成节点，用完成时）；until 表持续到某时', 'by the end of the year / wait until tomorrow'],
 ['on time / in time', 'on time 准时；in time 及时（来得及）', 'The train came on time. / We arrived in time.'],
]


def all_data():
    return {'particles': PARTICLES, 'particle_senses': PARTICLE_SENSES, 'particle_notes': PARTICLE_NOTES}


if __name__ == '__main__':
    from collections import Counter
    print('particles', len(PARTICLES), 'senses', len(PARTICLE_SENSES), 'notes', len(PARTICLE_NOTES))
    print(Counter(r[0] for r in PARTICLE_SENSES).most_common())
    missing = set(PARTICLES) - {r[0] for r in PARTICLE_SENSES}
    print('no sense:', missing)
