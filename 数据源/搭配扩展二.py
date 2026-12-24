# -*- coding: utf-8 -*-
"""搭配扩展二（v1.1 模块② 搭配词典大规模扩充）

在 v0.3（38 组动词 / 9 组形容词 / 6 组名词）、v0.8（搭配扩展 +43 / +8 / +8 组）基础上再扩：
- 动词 47 组：ask / beat / begin / believe / blow / build / burn / buy / catch / deal / depend / dream /
  explain / face / feel / find / follow / help / hit / hurt / know / learn / lose / meet / mind / notice /
  open / plan / prepare / protect / provide / raise / reach / rise / save / search / show / spend / stop /
  succeed / tell / treat / trust / use / warn / wonder / worry
- 形容词 1 组：adv. + adj.（副词修饰形容词的高频搭配）
- 名词 6 组：名词 + 介词 24 条；meet / raise / show / reach / face + 名词

结构同 搭配.py：[中心词, 中文义, 级别, [[搭配, 含义, 例句], ...]]；由 搭配.py 末尾并入。
"""

VERB_COLLOC = [
    ["ask", "问；请求", "初中", [
        ["ask for", "要求；请求（得到）", "He asked for a glass of water."],
        ["ask about", "询问；打听", "She asked about your health."],
        ["ask after", "问候；问起……的健康", "My mother asked after you."],
        ["ask around", "四处打听", "I asked around but nobody knew him."],
        ["ask for trouble", "自找麻烦", "Driving so fast is asking for trouble."],
    ]],
    ["beat", "打；战胜", "初中", [
        ["beat up", "痛打；殴打", "The thieves beat up the old man."],
        ["beat back", "击退", "The soldiers beat back the enemy."],
        ["beat off", "击退；打跑", "The dog beat off the stranger."],
        ["beat down", "打倒；（阳光）暴晒", "The sun beat down on the fields."],
    ]],
    ["begin", "开始；着手", "小学", [
        ["begin with", "以……开始", "The party began with a song."],
        ["begin by", "首先做……", "She began by thanking everyone."],
        ["to begin with", "首先；第一", "To begin with, we need a plan."],
    ]],
    ["believe", "相信；认为", "初中", [
        ["believe in", "信任；信仰", "I believe in myself."],
        ["believe it or not", "信不信由你", "Believe it or not, he won the prize."],
        ["make believe", "假装；假想", "The children make believe they are pilots."],
    ]],
    ["blow", "吹；刮", "小学", [
        ["blow up", "爆炸；充气", "The balloon blew up with a bang."],
        ["blow out", "吹灭", "She blew out the candles."],
        ["blow away", "吹走", "The wind blew away my hat."],
        ["blow off", "吹掉；不重视", "The lid was blown off by the wind."],
        ["blow over", "平息；被遗忘", "The quarrel soon blew over."],
        ["blow down", "吹倒", "The storm blew down several trees."],
    ]],
    ["build", "建造；建立", "小学", [
        ["build up", "逐步建立；增进", "He built up his strength by swimming."],
        ["build on", "以……为基础", "We should build on our past success."],
        ["build in", "嵌入；使成为内部装置", "The cupboard is built into the wall."],
    ]],
    ["burn", "燃烧；烧伤", "初中", [
        ["burn down", "烧毁；烧成平地", "The old factory burned down last year."],
        ["burn up", "烧光；消耗", "The fire burned up all the wood."],
        ["burn out", "烧坏；耗尽", "The bulb has burned out."],
        ["burn off", "烧掉；消耗掉", "The fire burned off the dry grass."],
        ["burn away", "烧尽；烧掉", "The fog burned away by noon."],
    ]],
    ["buy", "买；购买", "小学", [
        ["buy up", "全部买下", "The company bought up all the land."],
        ["buy out", "买下……的全部股份", "He bought out his partner last year."],
        ["buy off", "收买；贿赂", "They tried to buy off the witness."],
        ["buy into", "买进股份；相信（想法）", "I don't buy into that idea."],
        ["buy in", "买进；进货", "The shop bought in more fruit for the festival."],
    ]],
    ["catch", "抓住；赶上", "小学", [
        ["catch up on", "补做；补上", "I need to catch up on my lessons."],
        ["catch on", "流行；理解", "The new song caught on quickly."],
        ["catch out", "抓住（某人的）短处", "The teacher caught him out in a lie."],
        ["be caught in", "遇上（雨、堵车等）", "We were caught in the rain."],
    ]],
    ["deal", "处理；交易", "初中", [
        ["deal with", "处理；应付", "How do you deal with stress?"],
        ["deal in", "经营；买卖", "This shop deals in old books."],
        ["deal out", "分发；分配", "He dealt out the cards to the players."],
        ["deal a blow", "给……一击", "The news dealt him a heavy blow."],
    ]],
    ["depend", "依靠；取决于", "初中", [
        ["depend on", "依靠；取决于", "Success depends on hard work."],
        ["depend upon", "依靠；取决于", "We can depend upon his word."],
        ["it all depends", "要看情况", "Will you come? It all depends."],
    ]],
    ["dream", "梦；梦想", "小学", [
        ["dream of", "梦想；梦见", "She dreams of becoming a doctor."],
        ["dream about", "梦见；梦想", "I dreamed about my old school last night."],
        ["dream up", "想出；虚构", "He dreamed up a clever excuse."],
        ["dream away", "虚度（光阴）", "Don't dream away your time."],
    ]],
    ["explain", "解释；说明", "初中", [
        ["explain away", "为……辩解；搪塞", "He tried to explain away his mistake."],
        ["explain oneself", "把自己的意思解释清楚", "Please explain yourself clearly."],
        ["explain to", "向……解释", "The teacher explained the rule to us."],
    ]],
    ["face", "脸；面对", "小学", [
        ["face up to", "勇敢面对", "We must face up to the difficulties."],
        ["be faced with", "面临；面对", "We are faced with a hard choice."],
        ["face the music", "承担后果", "He has to face the music at last."],
        ["face to face", "面对面地", "Let us talk face to face."],
        ["face with", "使面对；使面临", "The disaster faced them with a new problem."],
    ]],
    ["feel", "感觉；觉得", "小学", [
        ["feel like", "想要", "I feel like eating an ice cream."],
        ["feel for", "摸索；同情", "I really feel for those poor children."],
        ["feel one's way", "摸索着走", "He felt his way to the door in the dark."],
        ["feel up to", "觉得能胜任", "I don't feel up to going out today."],
        ["feel free", "随意；尽管", "Feel free to ask me questions."],
    ]],
    ["find", "找到；发现", "小学", [
        ["find out", "查明；弄清", "Please find out when the train leaves."],
        ["find fault with", "挑剔；找毛病", "Don't find fault with others."],
        ["find one's way", "找到路；摸索到", "She finally found her way home."],
        ["find oneself", "发觉自己处于……", "He found himself alone in the dark room."],
    ]],
    ["follow", "跟随；遵循", "小学", [
        ["follow up", "跟进；追查", "The doctor will follow up on her case."],
        ["follow the rules", "遵守规则", "Everyone must follow the rules."],
        ["follow the crowd", "随大流", "Don't follow the crowd; think for yourself."],
        ["follow in one's footsteps", "效仿；继承……的事业", "She followed in her father's footsteps."],
    ]],
    ["help", "帮助", "小学", [
        ["help out", "帮助摆脱困境；搭把手", "Could you help me out?"],
        ["help with", "帮助做……", "He helped me with my homework."],
        ["help oneself to", "随便吃；自取", "Help yourself to some fruit."],
    ]],
    ["hit", "打；击中", "小学", [
        ["hit on", "突然想到；碰到", "He hit on a good idea."],
        ["hit back", "反击", "The smaller boy hit back bravely."],
        ["hit out at", "猛烈抨击", "The report hit out at the city government."],
        ["hit the road", "上路；出发", "Let us hit the road early tomorrow."],
        ["hit it off", "合得来；相处融洽", "They hit it off at first sight."],
    ]],
    ["hurt", "受伤；伤害", "小学", [
        ["hurt oneself", "伤到自己", "Be careful not to hurt yourself."],
        ["get hurt", "受伤", "Luckily, nobody got hurt in the accident."],
        ["hurt one's feelings", "伤害某人的感情", "His words hurt her feelings."],
        ["it doesn't hurt to", "不妨；做……没坏处", "It doesn't hurt to ask."],
    ]],
    ["know", "知道；认识", "小学", [
        ["know about", "了解；知道……的情况", "He knows a lot about history."],
        ["know of", "听说过；知道有", "I know of a good hotel near here."],
        ["be known as", "被称为", "He is known as a kind doctor."],
        ["know by sight", "面熟", "I know him by sight, but not by name."],
    ]],
    ["learn", "学习；得知", "小学", [
        ["learn from", "向……学习", "We should learn from each other."],
        ["learn about", "了解；学到", "We learned about the history of the town."],
        ["learn by heart", "背诵；牢记", "The students learned the poem by heart."],
        ["learn of", "听说；得知", "We learned of his success this morning."],
        ["learn one's lesson", "吸取教训", "He learned his lesson and drove more slowly."],
    ]],
    ["lose", "失去；丢失", "小学", [
        ["lose sight of", "看不见；忽略", "We lost sight of the boat in the fog."],
        ["lose face", "丢脸", "He didn't want to lose face in front of others."],
        ["lose out", "吃亏；失败", "If you don't speak up, you will lose out."],
        ["be lost in", "沉浸于；全神贯注于", "She was lost in her book."],
        ["lose track of", "失去……的线索；忘记", "I lost track of the time."],
    ]],
    ["meet", "遇见；满足", "小学", [
        ["meet with", "遭遇；会晤", "He met with many difficulties."],
        ["meet by chance", "偶然遇见", "I met an old friend by chance."],
        ["meet with success", "获得成功", "The concert met with great success."],
    ]],
    ["mind", "介意；头脑", "初中", [
        ["mind out", "当心；小心", "Mind out! There is a car coming."],
        ["never mind", "没关系；别介意", "Never mind, you can try again."],
        ["make up one's mind", "下定决心", "She made up her mind to study abroad."],
        ["change one's mind", "改变主意", "He changed his mind at the last minute."],
    ]],
    ["notice", "注意；通知", "初中", [
        ["give notice", "通知；提前通知（辞职等）", "She gave notice that she would leave."],
        ["at short notice", "一经通知立即；临时", "He came at short notice."],
    ]],
    ["open", "打开；开放的", "小学", [
        ["open up", "打开；畅谈；开发", "After a while, she opened up about her feelings."],
        ["open out", "展开；打开", "The map opens out on the table."],
        ["open onto", "朝向；通向", "The room opens onto a garden."],
        ["open fire", "开火", "The soldiers opened fire on the enemy."],
    ]],
    ["plan", "计划；打算", "小学", [
        ["plan for", "为……做计划", "We should plan for the future."],
        ["plan ahead", "提前计划", "It pays to plan ahead."],
        ["plan on", "打算；指望", "I plan on visiting my aunt this weekend."],
        ["plan out", "筹划；设计", "They planned out the whole trip."],
    ]],
    ["prepare", "准备", "小学", [
        ["prepare for", "为……做准备", "The students are preparing for the exam."],
        ["be prepared to do", "愿意做；准备好做", "He was prepared to wait all day."],
        ["prepare the ground for", "为……铺路；为……做准备", "The talks prepared the ground for peace."],
    ]],
    ["protect", "保护", "初中", [
        ["protect ... from", "保护……免受", "The hat protects your head from the sun."],
        ["protect against", "防御；防止", "The trees protect the village against floods."],
        ["be protected by", "受到……的保护", "The old town is protected by law."],
    ]],
    ["provide", "提供；供给", "初中", [
        ["provide for", "供养；为……做准备", "He works hard to provide for his family."],
        ["provide with", "向……提供", "They provided us with food and water."],
        ["provide against", "预防；防备", "We must provide against accidents."],
    ]],
    ["raise", "举起；提高；筹集", "初中", [
        ["raise up", "举起；抬起", "Raise up your hands if you agree."],
        ["raise one's voice", "提高嗓门", "Don't raise your voice at me."],
    ]],
    ["reach", "到达；伸手", "初中", [
        ["reach out", "伸出手", "He reached out to shake hands with me."],
        ["reach out to", "主动联系；向……伸出援手", "The school reached out to poor families."],
        ["reach for", "伸手去拿", "She reached for the salt."],
        ["out of reach", "够不到；力所不及", "Keep the medicine out of the reach of children."],
    ]],
    ["rise", "上升；升起", "小学", [
        ["rise up", "升起；起义", "The people rose up against the ruler."],
        ["rise above", "超越；克服", "She rose above her difficulties."],
        ["rise to", "应对；能够处理", "He rose to the challenge bravely."],
        ["on the rise", "在上升；在增长", "Prices are on the rise."],
    ]],
    ["save", "救；节省；储蓄", "初中", [
        ["save up", "存钱；储蓄", "She saved up for a new bike."],
        ["save on", "节省", "We can save on water by fixing the tap."],
        ["save ... from", "把……从……中救出", "He saved the boy from the river."],
        ["save time", "节省时间", "Taking a taxi will save time."],
    ]],
    ["search", "搜索；寻找", "初中", [
        ["search for", "寻找；搜寻", "The police searched for the missing boy."],
        ["search out", "找出；查出", "He searched out an old photo."],
        ["search through", "搜遍；翻遍", "She searched through her bag for the key."],
    ]],
    ["show", "展示；表明", "小学", [
        ["show off", "炫耀", "He likes to show off his new bike."],
        ["show up", "出现；露面", "He showed up late for the meeting."],
        ["show around", "带……参观", "Let me show you around the school."],
    ]],
    ["spend", "花费；度过", "小学", [
        ["spend on", "在……上花费", "She spends too much money on clothes."],
        ["spend in", "在……上花费（时间）", "He spends an hour in reading every day."],
        ["spend the night", "过夜", "We spent the night in a small hotel."],
        ["spend time with", "与……共度时光", "I want to spend more time with my family."],
    ]],
    ["stop", "停止；阻止", "小学", [
        ["stop by", "顺便拜访", "Stop by my office when you are free."],
        ["stop off", "中途停留", "We stopped off in Nanjing on the way."],
        ["stop over", "中途留宿", "They stopped over in Shanghai for a night."],
        ["stop ... from", "阻止……做", "The rain stopped us from going out."],
    ]],
    ["succeed", "成功；继任", "初中", [
        ["succeed in", "成功做……", "She succeeded in finding a good job."],
        ["succeed to", "继承", "He succeeded to the family business."],
        ["succeed sb as", "接替某人任……", "She succeeded him as manager."],
    ]],
    ["tell", "告诉；讲述", "小学", [
        ["tell apart", "区分；辨别", "Can you tell the twins apart?"],
        ["tell from", "从……分辨出", "Can you tell Tom from his brother?"],
        ["tell on", "告发；打小报告", "He told on his classmate."],
        ["tell the truth", "说实话", "Always tell the truth."],
        ["tell the time", "看时间；认钟", "The child is learning to tell the time."],
    ]],
    ["treat", "对待；治疗；款待", "初中", [
        ["treat as", "把……当作", "They treat him as a member of the family."],
        ["treat ... to", "款待；请……吃", "He treated us to dinner."],
        ["treat ... for", "治疗（某人）的……病", "The doctor treated her for a bad cold."],
    ]],
    ["trust", "信任；信赖", "初中", [
        ["trust in", "信赖；信仰", "We trust in his judgement."],
        ["trust to", "依靠；托付给", "We trusted to luck and won."],
        ["trust with", "把……托付给", "Can I trust you with my keys?"],
    ]],
    ["use", "使用；利用", "小学", [
        ["use up", "用完；耗尽", "We used up all the milk."],
        ["use as", "把……用作", "The box can be used as a table."],
        ["use for", "用于；用来做", "This knife is used for cutting bread."],
    ]],
    ["warn", "警告；提醒", "初中", [
        ["warn of", "警告有……；提醒……", "They warned us of the danger."],
        ["warn against", "告诫不要", "He warned me against swimming in the river."],
        ["warn about", "提醒注意……", "The sign warns about the wet floor."],
    ]],
    ["wonder", "想知道；惊叹", "初中", [
        ["wonder at", "对……感到惊奇", "We wondered at his skill."],
        ["wonder about", "想知道；对……好奇", "I wonder about his past."],
        ["no wonder", "难怪", "No wonder he is so tired."],
    ]],
    ["worry", "担心；发愁", "小学", [
        ["worry about", "为……担心", "Don't worry about the exam."],
        ["worry over", "为……发愁", "She worries over her son's health."],
    ]],
]

ADJ_COLLOC = [
    ["adv. + adj.", "副词修饰形容词的高频搭配（写作常用）", "初中", [
        ["deeply moved", "深受感动", "We were deeply moved by the story."],
        ["deeply concerned", "深感关切", "The teacher is deeply concerned about his study."],
        ["highly likely", "很可能", "It is highly likely to rain tonight."],
        ["highly praised", "受到高度赞扬", "The film was highly praised by critics."],
        ["strongly opposed", "强烈反对", "Many people are strongly opposed to the plan."],
        ["strongly believe", "坚信", "I strongly believe that he is honest."],
        ["totally different", "完全不同", "The two answers are totally different."],
        ["completely wrong", "完全错误", "Your idea is completely wrong."],
        ["seriously ill", "病得很重", "His father is seriously ill in hospital."],
        ["badly hurt", "伤得很重", "Two people were badly hurt in the accident."],
        ["well known", "著名的；众所周知的", "The town is well known for its tea."],
        ["fast asleep", "熟睡", "The baby was fast asleep in her arms."],
        ["wide open", "大开着；完全敞开", "The door was wide open."],
        ["fully aware", "充分意识到", "We are fully aware of the problem."],
        ["widely used", "广泛使用", "English is widely used around the world."],
        ["closely related", "密切相关", "The two problems are closely related."],
        ["easily broken", "容易破碎", "Glass is easily broken."],
        ["brightly lit", "灯火通明", "The hall was brightly lit for the party."],
    ]],
]

NOUN_COLLOC = [
    ["名词 + 介词", "名词后接固定介词（写作与改错高频）", "初中", [
        ["access to", "……的通道；使用……的机会", "Students have access to the library."],
        ["answer to", "……的答案；解决办法", "This is the answer to the question."],
        ["key to", "……的关键；……的钥匙", "Hard work is the key to success."],
        ["solution to", "……的解决办法", "We found a solution to the problem."],
        ["reason for", "……的原因", "Tell me the reason for your absence."],
        ["cause of", "……的起因", "The cause of the fire is unknown."],
        ["result of", "……的结果", "The accident was the result of carelessness."],
        ["chance of", "……的机会；可能性", "There is a chance of rain tomorrow."],
        ["way to", "……的方法；去……的路", "Could you tell me the way to the museum?"],
        ["approach to", "……的方法；……的途径", "We need a new approach to the problem."],
        ["attitude to", "对……的态度", "What is your attitude to this question?"],
        ["response to", "对……的回应", "We got no response to our letter."],
        ["attention to", "对……的注意", "Please pay attention to the teacher."],
        ["contribution to", "对……的贡献", "She made a great contribution to our school."],
        ["entrance to", "……的入口", "The entrance to the park is free."],
        ["effect on", "对……的影响", "The news had a great effect on us."],
        ["influence on", "对……的影响", "Parents have a strong influence on children."],
        ["impact on", "对……的影响", "The film had a big impact on young people."],
        ["advice on", "关于……的建议", "She gave me some advice on study."],
        ["contact with", "与……的联系；接触", "He kept in contact with his teacher."],
        ["connection with", "与……的联系", "The case has no connection with him."],
        ["relationship with", "与……的关系", "She has a good relationship with her classmates."],
        ["doubt about", "对……的怀疑", "There is no doubt about his ability."],
        ["concern about", "对……的担忧", "There is growing concern about pollution."],
    ]],
    ["meet + 名词", "meet 不只有「遇见」：满足需要、赶上期限、目光相遇", "初中", [
        ["meet the needs of", "满足……的需要", "The new library meets the needs of students."],
        ["meet a deadline", "赶上截止日期", "We worked all night to meet the deadline."],
        ["meet one's eye", "与……目光相遇", "A tall boy met my eye."],
        ["meet halfway", "妥协；各让一步", "Both sides agreed to meet halfway."],
    ]],
    ["raise + 名词", "raise 不只有「举起」：筹钱、提问、引起注意", "初中", [
        ["raise money", "筹集资金", "They raised money for the poor."],
        ["raise a question", "提出问题", "May I raise a question here?"],
        ["raise awareness", "提高意识", "The programme raises awareness of road safety."],
        ["raise one's hand", "举手", "Raise your hand if you know the answer."],
        ["raise a family", "养家；抚养子女", "They work hard to raise a family."],
    ]],
    ["show + 名词", "show 不只有「展示」：表示尊重、兴趣、善意", "初中", [
        ["show respect for", "尊重", "We should show respect for the old."],
        ["show interest in", "对……表现出兴趣", "He showed interest in the new club."],
        ["show mercy to", "对……表示怜悯", "The judge showed mercy to the young man."],
        ["show signs of", "显出……的迹象", "The patient showed signs of getting better."],
    ]],
    ["reach + 名词", "reach 不只有「到达」：达成协议、得出结论", "初中", [
        ["reach an agreement", "达成协议", "The two sides reached an agreement."],
        ["reach a decision", "作出决定", "They reached a decision after the meeting."],
        ["reach a goal", "达到目标", "She reached her goal at last."],
        ["reach a conclusion", "得出结论", "We reached a conclusion from the facts."],
    ]],
    ["face + 名词", "face 不只有「脸」：面对问题、正视事实", "初中", [
        ["face a problem", "面对问题", "We must face the problem bravely."],
        ["face the danger", "面对危险", "He faced the danger without fear."],
        ["face the facts", "正视事实", "It is time to face the facts."],
        ["face difficulties", "面对困难", "She faced many difficulties in her study."],
    ]],
]
