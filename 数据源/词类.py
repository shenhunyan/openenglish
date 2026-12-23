# -*- coding: utf-8 -*-
"""词类：代词、冠词、数词、比较级与最高级、名词要点

口径：按《义务教育英语课程标准（2022）》语法项目表的「词类」条目整理，
规则为通行语法书归纳，例句为项目自撰。供「语法体系」视图展示。
"""

# 人称代词表：[人称, 主格, 宾格, 形容词性物主代词, 名词性物主代词, 反身代词]
PRONOUNS = [
 ['第一人称单数', 'I', 'me', 'my', 'mine', 'myself'],
 ['第二人称单数', 'you', 'you', 'your', 'yours', 'yourself'],
 ['第三人称单数（阳性）', 'he', 'him', 'his', 'his', 'himself'],
 ['第三人称单数（阴性）', 'she', 'her', 'her', 'hers', 'herself'],
 ['第三人称单数（中性）', 'it', 'it', 'its', '—', 'itself'],
 ['第一人称复数', 'we', 'us', 'our', 'ours', 'ourselves'],
 ['第二人称复数', 'you', 'you', 'your', 'yours', 'yourselves'],
 ['第三人称复数', 'they', 'them', 'their', 'theirs', 'themselves'],
]

# 代词用法要点：[类别, 要点, 例]
PRONOUN_NOTES = [
 ['some 与 any', 'some 多用于肯定句；any 多用于否定句和疑问句；表「邀请、请求」并希望得到肯定回答的疑问句用 some', 'Would you like some tea? / I don\'t have any money.'],
 ['some- / any- / no- / every- + thing, one, body', '不定代词作主语时谓语用单数；形容词后置（something interesting）；no- 表否定（nothing = not anything）', 'Is there anything wrong? / Nothing is impossible.'],
 ['both / either / neither', 'both 两者都（谓语复数）；either 两者之一（谓语单数）；neither 两者都不（谓语单数）', 'Both answers are right. / Neither of them knows the answer.'],
 ['all / none', 'all 指三者及以上全部（指人谓语复数，指物谓语单数）；none 指三者及以上都不，可接 of，作主语时谓语单复数皆可', 'All of the students are here. / None of the water is clean.'],
 ['each / every', 'each 强调个体，用于两者及以上，可独立作主语、可接 of；every 强调整体，用于三者及以上，只作定语', 'Each of us has a book. / Every student has a book.'],
 ['other 系列', 'another 另一（三者以上泛指）；other + 复数名词；others = other + 名词；the other 两者中的另一个；the others 其余全部', 'This one is too small. Show me another. / Some are red, others are blue.'],
 ['it / one / that', 'it 指同类同物；one 指同类异物（泛指）；that 指同类异物（特指，常用于比较结构）', 'I lost my pen and I can\'t find it. / The book is better than that one.'],
 ['many / much；few / little', 'many、few 修饰可数名词复数；much、little 修饰不可数名词；a few / a little 表「有一些」，few / little 表「几乎没有」', 'How many books? / How much water? / Few people know it.'],
 ['疑问代词', 'who 作主语；whom 作宾语（口语常用 who）；whose 表所属；what 无范围；which 有范围；疑问词 + 不定式可作宾语', 'What do you want? / Which do you prefer? / I don\'t know what to say.'],
]

# 冠词：[冠词, 用法, 例]
ARTICLES = [
 ['a / an', '泛指，用于第一次提到的可数名词单数前；a 用于辅音音素开头的词前，an 用于元音音素开头的词前', 'a book / an apple / an hour / a useful tool / an honest man'],
 ['a / an（不用）', '名词前已有 this / that / my / some 等限定词、或名词为复数 / 不可数时不用 a / an', 'my book / two apples / some water'],
 ['the · 特指', '上文已经提到、说话双方都知道、或有限定语修饰的名词前用 the', 'The book on the desk is mine. / Pass me the salt, please.'],
 ['the · 唯一与最高级', '世界上独一无二的事物、序数词 / 最高级 / only 修饰的名词前用 the', 'the sun / the first day / the tallest boy'],
 ['the · 固定类别', '乐器名称前、姓氏复数表一家人前、江河湖海山脉群岛国家名前用 the', 'play the piano / the Smiths / the Yangtze River / the Great Wall / the US'],
 ['零冠词', '三餐、球类、棋类、学科、语言、季节、星期、月份、节日、头衔、学科名称前一般不用冠词', 'have breakfast / play football / study English / on Monday / in May'],
 ['零冠词 · 交通工具与方式', 'by + 交通工具、by + 方式、at + 时刻、on foot 等不用冠词', 'by bus / by bike / at night / on foot'],
 ['固定搭配对比', '有无 the 意义不同，需成对记', 'in hospital（住院）/ in the hospital（在医院里）；go to school（上学）/ go to the school（去学校）；at table（在吃饭）/ at the table（在桌旁）'],
 ['the + 形容词', 'the + 形容词 / 分词表一类人或一类事物，作主语时谓语用复数（指人）', 'the rich（富人）/ the young（年轻人）/ the wounded（伤员）'],
 ['a / an 的数量与频率', 'a + 单数名词 表「每一」；表速度、频率、价格用 a', 'twice a week / 3 yuan a kilo'],
]

# 比较级与最高级：[类别, 规则 / 结构, 例]
COMPARISON = [
 ['规则变化 · 单音节', '直接加 -er / -est', 'tall → taller → tallest；fast → faster → fastest'],
 ['规则变化 · 以 e 结尾', '加 -r / -st', 'nice → nicer → nicest；large → larger → largest'],
 ['规则变化 · 辅音字母 + y 结尾', '变 y 为 i 再加 -er / -est', 'easy → easier → easiest；happy → happier → happiest'],
 ['规则变化 · 重读闭音节', '双写末尾辅音字母再加 -er / -est', 'big → bigger → biggest；hot → hotter → hottest'],
 ['规则变化 · 多音节及 -ly 副词', '前面加 more / most', 'important → more important → most important；quickly → more quickly → most quickly'],
 ['不规则变化', '逐词记', 'good / well → better → best；bad / ill → worse → worst；many / much → more → most；little → less → least；far → farther / further → farthest / furthest；old → older / elder → oldest / eldest'],
 ['同级比较', 'as + 原级 + as；否定 not as (so) + 原级 + as（不如）', 'He is as tall as his father. / This book is not as interesting as that one.'],
 ['比较级 + than', '两者进行比较；比较对象要一致（用 that / those 代替重复的名词）', 'The weather in Nanjing is colder than that in Guangzhou.'],
 ['修饰比较级', 'much、far、even、still、a lot、a great deal 可修饰比较级；very 不能修饰比较级', 'He is much taller than before. / This one is even better.'],
 ['比较级表最高级', '比较级 + than any other + 单数名词；否定 + 比较级 = 最高级', 'He works harder than any other student in his class.'],
 ['the + 比较级 …, the + 比较级 …', '越……，就越……', 'The more you practice, the better you will be.'],
 ['比较级 + and + 比较级', '越来越……；多音节词用 more and more + 原级', 'Our city is getting more and more beautiful.'],
 ['最高级', 'the + 最高级 + of / in（范围）；副词最高级前的 the 可省；one of the + 最高级 + 复数名词', 'She is the youngest of the three. / He runs (the) fastest in our class.'],
 ['倍数表达', '倍数 + as + 原级 + as；倍数 + 比较级 + than；倍数 + the size / length of', 'This room is twice as big as that one.'],
]

# 数词：[类别, 写法 / 读法, 例]
NUMERALS = [
 ['基数词 1–19', 'one 至 twelve 需逐个记；13–19 以 -teen 结尾，注意 thirteen / fifteen / eighteen 的拼写', 'eleven, twelve, thirteen, fifteen, eighteen'],
 ['整十与两位数', '整十以 -ty 结尾；十位与个位之间用连字符', 'twenty, thirty, forty, fifty, ninety；twenty-one, ninety-nine'],
 ['百、千、百万以上', '百位与十位之间加 and；hundred / thousand / million / billion 前有具体数字时不加 s', 'one hundred and twenty-three；two thousand students'],
 ['约数', 'hundreds of / thousands of / millions of 表「成百上千、成千上万」', 'thousands of people'],
 ['序数词', '一般加 -th；first / second / third / fifth / eighth / ninth / twelfth / twentieth 特殊；多位数只把末位变序数词', 'the first day / the twenty-first century / the ninth lesson'],
 ['分数', '分子用基数词、分母用序数词；分子大于 1 时分母加 s', 'one third（1/3）/ two fifths（2/5）'],
 ['小数与百分数', '小数点读作 point；百分数读作 percent', '0.5 zero point five / 50% fifty percent'],
 ['时刻', '整点 o\'clock；半小时 half past；也可直接读数字；上午 / 下午用 am / pm', '7:00 seven o\'clock / 7:30 half past seven / 7:45 a quarter to eight'],
 ['年份与日期', '年份两位一组读；日期用序数词，前加 on；月份前用 in', 'in 2024 / on May 1st / in May'],
 ['年龄、长度等作定语', '数字 + 单位（单数）作定语，作表语时单位用复数', 'a ten-year-old boy / He is ten years old. / a five-meter bridge'],
]

# 名词要点：[类别, 要点, 例]
NOUN_NOTES = [
 ['可数与不可数', '可数名词有复数形式，可用 a / an 修饰；不可数名词无复数、不加 a / an，作主语谓语用单数', 'a book / two books；some water / much advice'],
 ['不可数名词的计量', '用「量词 + of」表达数量，量词本身可数', 'a piece of paper / two cups of tea'],
 ['常考的不可数名词', 'advice, information, news, weather, work, homework, furniture, equipment, progress, traffic, luck, bread, meat, music, money', 'a piece of news / much progress'],
 ['只有复数形式的名词', 'trousers, glasses, clothes, shoes, scissors 等，作主语谓语用复数；计量用 a pair of', 'My glasses are new. / a pair of shoes'],
 ['形似复数实为单数', 'news, maths, physics, politics 等以 -s 结尾但表单数', 'The news is true. / Maths is my favorite subject.'],
 ['复合名词的复数', '把中心词变复数；man / woman 作定语时两个词都变复数', 'passers-by / two men teachers / two women doctors'],
 ['名词所有格 · -\'s', '有生命的人或物、时间、距离、国家等用 -\'s；以 s 结尾的复数只加 \'；共同拥有只把后一个变所有格', 'Tom\'s book / Children\'s Day / today\'s newspaper / teachers\' office'],
 ['名词所有格 · of', '无生命的名词一般用 of 短语；有生命的名词也可用 of（强调）', 'the door of the room / the death of the hero'],
 ['双重所有格', 'of + 名词性物主代词 / 名词所有格，表「其中之一」', 'a friend of mine / a friend of my father\'s'],
 ['名词作定语', '名词作定语一般用单数；man / woman 除外（随中心词变复数）', 'an apple tree / two girl students / two women doctors'],
]
