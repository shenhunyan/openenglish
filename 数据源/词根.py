# -*- coding: utf-8 -*-
"""词根词缀与词族网络（v1.4 模块⑥）

ROOTS：词根总表 [[词根, 含义, 变体, 例词, 学段]]
AFFIXES：常见词缀大全 [[类型（前缀/后缀）, 词缀, 含义, 例词, 学段]]
FAMILIES：词族树 [[词根, 含义, 变体, 学段, 树节点]]；节点 = [单词, 词性, 释义, 学段, 子节点...]
说明：词根含义为通行词源学归纳（拉丁 / 希腊词根），例句与释义为项目自撰；
词族以共时派生关系为主，少数词义已与原词根分化（如 sentence / prepare），
学段按常见教材出现顺序推定。
"""

# 词根总表：[词根, 含义, 变体, 例词, 学段]
ROOTS = [
    ['act', '做；驱动；行动', 'act / ag', 'act / action / active / actor / react / interact', '小学'],
    ['port', '搬运；港口', 'port', 'port / import / export / transport / report / portable', '初中'],
    ['spect', '看', 'spect / spic', 'expect / inspect / respect / aspect / spectator / perspective', '高中'],
    ['dict', '说；讲', 'dict', 'dictionary / dictation / predict / indicate / contradict', '初中'],
    ['struct', '建造', 'struct', 'structure / construct / instruct / destruction', '高中'],
    ['form', '形状；形成', 'form', 'form / formal / inform / transform / uniform / perform', '初中'],
    ['duc / duct', '引导', 'duc / duct', 'produce / introduce / reduce / educate / conduct', '初中'],
    ['mit / miss', '送；放出', 'mit / miss', 'permit / admit / submit / mission / dismiss / transmit', '高中'],
    ['ceive / cept', '拿；取', 'ceive / cept', 'receive / accept / except / concept / perceive / deceive', '高中'],
    ['fer', '带；拿', 'fer', 'offer / prefer / transfer / differ / refer / suffer', '高中'],
    ['pos / pon', '放', 'pos / pon', 'position / compose / expose / propose / postpone / positive', '高中'],
    ['tract', '拉；拖', 'tract', 'attract / contract / extract / tractor / distract / abstract', '高中'],
    ['ject', '投；掷', 'ject', 'project / object / subject / reject / inject / adjective', '高中'],
    ['scrib / script', '写', 'scrib / script', 'describe / description / script / subscribe / prescription', '高中'],
    ['vis / vid', '看', 'vis / vid', 'visit / vision / visible / video / revise / evidence', '初中'],
    ['cred', '相信', 'cred', 'credit / credible / incredible', '高中'],
    ['fin', '结束；界限', 'fin', 'finish / final / define / definite / infinite', '初中'],
    ['gen', '产生；出生', 'gen', 'generate / generation / gene / general / genius', '高中'],
    ['grad / gress', '步；走', 'grad / gress', 'grade / gradual / graduate / progress / degree', '初中'],
    ['log', '言语；学科', 'log / logy', 'dialogue / logic / apology / technology / biology / psychology', '高中'],
    ['man / manu', '手', 'man / manu', 'manage / manual / manufacture / maintain / manuscript', '高中'],
    ['memor', '记忆', 'memor', 'memory / memorize / memorable / remember / memorial', '初中'],
    ['mov / mot', '移动', 'mov / mot', 'move / movement / movie / motion / motor / emotion / promote', '初中'],
    ['nat', '出生', 'nat', 'nation / native / nature / natural / international', '初中'],
    ['pend / pens', '悬挂；称重；花费', 'pend / pens', 'depend / independent / expensive / expense / spend', '高中'],
    ['plic / ply', '折叠；缠绕', 'plic / ply', 'apply / reply / simple / complex / multiply / imply', '高中'],
    ['press', '压', 'press', 'press / pressure / express / impress / depress', '初中'],
    ['rupt', '破；裂', 'rupt', 'interrupt / corrupt / erupt / bankrupt', '高中'],
    ['sens / sent', '感觉', 'sens / sent', 'sense / sensitive / sensible / sentence', '高中'],
    ['tain / ten', '握；持', 'tain / ten', 'contain / obtain / retain / sustain / entertain / content', '高中'],
    ['tend / tens', '伸展', 'tend / tens', 'tend / attend / extend / intend / intense / tension', '高中'],
    ['vert / vers', '转', 'vert / vers', 'convert / reverse / version / universe / diverse / advertise', '高中'],
    ['viv / vit', '生命；活', 'viv / vit', 'survive / vivid / vital / vitamin / revive', '高中'],
    ['voc', '声音；叫', 'voc', 'voice / vocabulary / vocal / advocate / vocation', '高中'],
    ['cede / ceed / cess', '走；行进', 'ced / ceed / cess', 'proceed / succeed / process / access / exceed / necessary', '高中'],
    ['fac / fact / fect', '做；制作', 'fac / fact / fect', 'fact / factory / perfect / affect / effect / efficient', '高中'],
    ['graph', '写；画', 'graph', 'photograph / geography / paragraph / graphic / biography', '初中'],
    ['lect / leg', '选；读', 'lect / leg', 'collect / select / elect / lecture / legend / intelligent', '高中'],
    ['uni', '一；单', 'uni', 'unit / unite / union / unique / unity', '初中'],
    ['serv', '服务；保持', 'serv', 'serve / service / observe / preserve / reserve / deserve', '高中'],
    ['sist / sta', '站；立', 'sist / sta', 'assist / consist / insist / persist / exist / stable / station / state', '高中'],
    ['val', '价值；强', 'val', 'value / valuable / valid / available / evaluate', '高中'],
    ['ven / vent', '来', 'ven / vent', 'event / invent / prevent / convention / adventure / avenue', '高中'],
]

# 常见词缀大全：[类型, 词缀, 含义, 例词, 学段]
AFFIXES = [
    ['前缀', 'un-', '不；非（否定）', 'unhappy / unable / unfair / unlock', '小学'],
    ['前缀', 'in- / im- / il- / ir-', '不；非（否定）', 'incorrect / impossible / illegal / irregular', '初中'],
    ['前缀', 'dis-', '不；相反；分开', 'dislike / disagree / disappear / discover', '初中'],
    ['前缀', 'non-', '非；不', 'nonsense / nonstop / nonprofit', '高中'],
    ['前缀', 're-', '再；重新；回', 'rewrite / rebuild / return / review', '小学'],
    ['前缀', 'mis-', '错误地；坏', 'mistake / misspell / misunderstand', '初中'],
    ['前缀', 'over-', '过度；在上；覆盖', 'overwork / overweight / overlook', '初中'],
    ['前缀', 'under-', '不足；在下', 'understand / underground / underline', '小学'],
    ['前缀', 'pre-', '在……前；预先', 'preview / prepare / prehistory', '初中'],
    ['前缀', 'post-', '在……后', 'postgraduate / postwar / postcard', '高中'],
    ['前缀', 'fore-', '前；预先', 'forecast / forehead / foretell', '高中'],
    ['前缀', 'inter-', '在……之间；相互', 'international / interact / Internet', '初中'],
    ['前缀', 'trans-', '横过；转移', 'transport / translate / transform', '高中'],
    ['前缀', 'sub-', '下；次；副', 'subway / submarine / subtitle', '初中'],
    ['前缀', 'super-', '超；超级', 'supermarket / superhero / supervise', '初中'],
    ['前缀', 'tele-', '远', 'telephone / television / telescope', '小学'],
    ['前缀', 'auto-', '自己；自动', 'automatic / automobile / autobiography', '高中'],
    ['前缀', 'bi-', '二；双', 'bicycle / bilingual / bimonthly', '初中'],
    ['前缀', 'tri-', '三', 'triangle / tricycle / triple', '初中'],
    ['前缀', 'multi-', '多', 'multimedia / multicultural / multiply', '高中'],
    ['前缀', 'micro-', '微小', 'microphone / microwave / microscope', '高中'],
    ['前缀', 'macro-', '宏大；宏观', 'macroeconomics / macroscopic', '拓展'],
    ['前缀', 'mono-', '单一', 'monologue / monolingual / monopoly', '拓展'],
    ['前缀', 'semi-', '半', 'semicircle / semifinal / semicolon', '高中'],
    ['前缀', 'anti-', '反；抗', 'antibiotic / antisocial / antiwar', '高中'],
    ['前缀', 'co- / com- / con-', '共同；一起', 'cooperate / combine / connect', '初中'],
    ['前缀', 'de-', '向下；去除；相反', 'decrease / destroy / decode', '高中'],
    ['前缀', 'ex-', '向外；前任', 'export / exit / exchange', '初中'],
    ['前缀', 'en- / em-', '使……；进入', 'enlarge / enable / empower', '高中'],
    ['前缀', 'bio-', '生命', 'biology / biography / biodiversity', '初中'],
    ['前缀', 'geo-', '地球；土地', 'geography / geology / geometry', '初中'],
    ['前缀', 'a- / an-', '无；不', 'asleep / atypical / anonymous', '拓展'],

    ['后缀', '-er / -or', '……的人 / 物', 'teacher / actor / visitor', '小学'],
    ['后缀', '-ist', '……者 / 人', 'artist / scientist / tourist', '初中'],
    ['后缀', '-ian', '……人；……的', 'musician / Asian / Canadian', '初中'],
    ['后缀', '-ant / -ent', '……的人 / 物；……的', 'assistant / student / different', '高中'],
    ['后缀', '-tion / -sion', '动作；状态；结果', 'education / decision / invention', '初中'],
    ['后缀', '-ation', '动作；过程；结果', 'information / invitation / organization', '初中'],
    ['后缀', '-ment', '行为；结果；状态', 'development / agreement / government', '初中'],
    ['后缀', '-ness', '性质；状态', 'happiness / kindness / illness', '初中'],
    ['后缀', '-ity / -ty', '性质；状态', 'ability / activity / safety', '高中'],
    ['后缀', '-ance / -ence', '状态；性质', 'importance / difference / patience', '高中'],
    ['后缀', '-ship', '身份；关系；状态', 'friendship / relationship / leadership', '高中'],
    ['后缀', '-hood', '时期；身份', 'childhood / neighborhood / brotherhood', '高中'],
    ['后缀', '-dom', '领域；状态', 'freedom / kingdom / wisdom', '高中'],
    ['后缀', '-age', '行为；状态；集合', 'package / marriage / shortage', '高中'],
    ['后缀', '-al', '……的；动作', 'national / natural / arrival', '初中'],
    ['后缀', '-ial', '……的', 'official / social / special', '高中'],
    ['后缀', '-ic', '……的', 'basic / scientific / historic', '初中'],
    ['后缀', '-ical', '……的', 'physical / medical / political', '高中'],
    ['后缀', '-ive', '有……性质的', 'active / creative / expensive', '初中'],
    ['后缀', '-ous', '有……性质的', 'famous / dangerous / nervous', '初中'],
    ['后缀', '-ful', '充满……的', 'careful / helpful / beautiful', '小学'],
    ['后缀', '-less', '没有……的', 'careless / hopeless / endless', '初中'],
    ['后缀', '-able / -ible', '可……的', 'comfortable / accessible / visible', '高中'],
    ['后缀', '-y', '有……的；多……的', 'rainy / cloudy / healthy', '小学'],
    ['后缀', '-ish', '有点儿……的；……的', 'childish / foolish / British', '高中'],
    ['后缀', '-like', '像……的', 'childlike / lifelike / businesslike', '拓展'],
    ['后缀', '-ly', '……地（adv.）/ ……的（adj.）', 'quickly / friendly / lonely', '小学'],
    ['后缀', '-ward(s)', '向……方向', 'forward / backward / eastward', '高中'],
    ['后缀', '-wise', '在……方面；按……方向', 'likewise / clockwise / otherwise', '拓展'],
    ['后缀', '-ize / -ise', '使……化', 'realize / modernize / organize', '高中'],
    ['后缀', '-ify', '使……', 'simplify / beautify / classify', '高中'],
    ['后缀', '-en', '使……；由……制成', 'widen / strengthen / wooden', '高中'],
    ['后缀', '-ing', '动作；进行；……的', 'reading / interesting / exciting', '小学'],
    ['后缀', '-ed', '过去；被动；有……的', 'played / excited / surprised', '小学'],
    ['后缀', '-est', '最高级', 'tallest / biggest / happiest', '小学'],
    ['后缀', '-th', '性质；序数', 'truth / warmth / fifth', '高中'],
    ['后缀', '-some', '有……倾向的', 'handsome / troublesome / awesome', '高中'],
    ['后缀', '-ary / -ory', '……的；场所', 'ordinary / necessary / factory', '高中'],
    ['后缀', '-proof / -free', '防……的 / 无……的', 'waterproof / tax-free / sugar-free', '拓展'],
]

# 词族树：[词根, 含义, 变体, 学段, 树]
# 节点：[单词, 词性, 释义, 学段, [子节点...]]
FAMILIES = [
    ['act', '做；驱动；行动', 'act / ag', '小学', [
        ['act', 'v./n.', '行动；表演；法案', '小学', [
            ['action', 'n.', '行动；动作', '初中', []],
            ['active', 'adj.', '积极的；活跃的', '初中', [
                ['actively', 'adv.', '积极地', '高中', []],
                ['activity', 'n.', '活动', '初中', []],
                ['inactive', 'adj.', '不活跃的', '高中', []],
            ]],
            ['actor', 'n.', '男演员', '小学', []],
            ['actress', 'n.', '女演员', '初中', []],
            ['react', 'v.', '反应；作出反应', '高中', [
                ['reaction', 'n.', '反应', '高中', []],
            ]],
            ['interact', 'v.', '互动；相互作用', '高中', [
                ['interaction', 'n.', '互动；相互作用', '高中', []],
            ]],
            ['activate', 'v.', '激活；使活动', '拓展', []],
            ['activist', 'n.', '活动家；积极分子', '拓展', []],
        ]],
    ]],
    ['port', '搬运；港口', 'port', '初中', [
        ['port', 'n.', '港口', '初中', [
            ['import', 'v./n.', '进口；输入', '高中', []],
            ['export', 'v./n.', '出口；输出', '高中', []],
            ['transport', 'v./n.', '运输', '初中', [
                ['transportation', 'n.', '运输', '高中', []],
            ]],
            ['report', 'v./n.', '报告；报道', '小学', [
                ['reporter', 'n.', '记者', '初中', []],
            ]],
            ['support', 'v./n.', '支持；支撑', '初中', [
                ['supportive', 'adj.', '支持的；给予帮助的', '拓展', []],
            ]],
            ['portable', 'adj.', '便携的', '高中', []],
        ]],
    ]],
    ['spect', '看', 'spect / spic', '高中', [
        ['expect', 'v.', '期望；预料', '初中', [
            ['expectation', 'n.', '期望', '高中', []],
            ['unexpected', 'adj.', '意外的', '高中', []],
        ]],
        ['inspect', 'v.', '检查；视察', '高中', [
            ['inspection', 'n.', '检查', '高中', []],
        ]],
        ['respect', 'v./n.', '尊敬；方面', '初中', [
            ['respectful', 'adj.', '恭敬的', '高中', []],
        ]],
        ['aspect', 'n.', '方面；方面', '高中', []],
        ['suspect', 'v./n.', '怀疑；嫌疑人', '高中', []],
        ['spectator', 'n.', '观众', '拓展', []],
        ['perspective', 'n.', '视角；观点', '拓展', []],
    ]],
    ['dict', '说；讲', 'dict', '初中', [
        ['dictionary', 'n.', '词典', '小学', []],
        ['dictation', 'n.', '听写', '初中', []],
        ['predict', 'v.', '预测', '高中', [
            ['prediction', 'n.', '预测', '高中', []],
        ]],
        ['indicate', 'v.', '表明；指出', '高中', [
            ['indication', 'n.', '迹象', '拓展', []],
        ]],
        ['contradict', 'v.', '反驳；与……矛盾', '拓展', [
            ['contradiction', 'n.', '矛盾', '拓展', []],
        ]],
    ]],
    ['struct', '建造', 'struct', '高中', [
        ['structure', 'n.', '结构', '初中', [
            ['structural', 'adj.', '结构的', '拓展', []],
        ]],
        ['construct', 'v.', '建造；构建', '高中', [
            ['construction', 'n.', '建设', '高中', [
                ['constructive', 'adj.', '建设性的', '拓展', []],
            ]],
        ]],
        ['instruct', 'v.', '指导；指示', '高中', [
            ['instruction', 'n.', '指示；说明', '初中', []],
            ['instructor', 'n.', '教练；导师', '高中', []],
        ]],
        ['destroy', 'v.', '破坏；毁灭', '初中', [
            ['destruction', 'n.', '破坏', '高中', []],
        ]],
    ]],
    ['form', '形状；形成', 'form', '初中', [
        ['form', 'n./v.', '形式；形成', '小学', [
            ['formal', 'adj.', '正式的', '初中', [
                ['informal', 'adj.', '非正式的', '高中', []],
            ]],
            ['inform', 'v.', '通知；告知', '初中', [
                ['information', 'n.', '信息', '小学', []],
            ]],
            ['transform', 'v.', '改变；变换', '高中', [
                ['transformation', 'n.', '转变', '高中', []],
            ]],
            ['uniform', 'n.', '制服', '初中', []],
            ['perform', 'v.', '表演；执行', '初中', [
                ['performance', 'n.', '表演；表现', '初中', []],
                ['performer', 'n.', '表演者', '高中', []],
            ]],
            ['reform', 'v./n.', '改革', '高中', []],
        ]],
    ]],
    ['duc / duct', '引导', 'duc / duct', '初中', [
        ['produce', 'v.', '生产；产生', '初中', [
            ['product', 'n.', '产品', '初中', []],
            ['production', 'n.', '生产', '高中', []],
            ['producer', 'n.', '生产者', '高中', []],
        ]],
        ['introduce', 'v.', '介绍；引进', '小学', [
            ['introduction', 'n.', '介绍', '初中', []],
        ]],
        ['reduce', 'v.', '减少', '初中', [
            ['reduction', 'n.', '减少', '高中', []],
        ]],
        ['educate', 'v.', '教育', '初中', [
            ['education', 'n.', '教育', '初中', []],
        ]],
        ['conduct', 'v.', '实施；指挥', '高中', [
            ['conductor', 'n.', '售票员；指挥', '高中', []],
        ]],
    ]],
    ['mit / miss', '送；放出', 'mit / miss', '高中', [
        ['permit', 'v.', '允许', '初中', [
            ['permission', 'n.', '许可', '高中', []],
        ]],
        ['admit', 'v.', '承认；准许进入', '高中', [
            ['admission', 'n.', '承认；准入', '拓展', []],
        ]],
        ['submit', 'v.', '提交', '高中', [
            ['submission', 'n.', '提交', '拓展', []],
        ]],
        ['mission', 'n.', '任务；使命', '高中', []],
        ['dismiss', 'v.', '解散；解雇', '高中', []],
        ['missile', 'n.', '导弹', '高中', []],
        ['transmit', 'v.', '传输；传播', '拓展', [
            ['transmission', 'n.', '传输', '拓展', []],
        ]],
        ['commit', 'v.', '承诺；犯（错误）', '高中', [
            ['commitment', 'n.', '承诺', '拓展', []],
        ]],
    ]],
    ['ceive / cept', '拿；取', 'ceive / cept', '高中', [
        ['receive', 'v.', '收到；接受', '小学', [
            ['reception', 'n.', '接待；招待会', '高中', []],
            ['receptionist', 'n.', '接待员', '高中', []],
        ]],
        ['accept', 'v.', '接受', '初中', [
            ['acceptable', 'adj.', '可接受的', '高中', []],
            ['acceptance', 'n.', '接受', '拓展', []],
        ]],
        ['except', 'prep.', '除……之外', '初中', [
            ['exception', 'n.', '例外', '高中', []],
        ]],
        ['concept', 'n.', '概念', '高中', []],
        ['perceive', 'v.', '察觉；理解', '拓展', [
            ['perception', 'n.', '认知；看法', '拓展', []],
        ]],
        ['deceive', 'v.', '欺骗', '高中', []],
    ]],
    ['fer', '带；拿', 'fer', '高中', [
        ['offer', 'v./n.', '提供', '小学', []],
        ['prefer', 'v.', '更喜欢', '初中', [
            ['preference', 'n.', '偏爱', '高中', []],
        ]],
        ['transfer', 'v./n.', '转移；调动', '高中', []],
        ['differ', 'v.', '不同', '初中', [
            ['different', 'adj.', '不同的', '小学', []],
            ['difference', 'n.', '不同；差别', '初中', []],
            ['differently', 'adv.', '不同地', '初中', []],
        ]],
        ['refer', 'v.', '提到；参考', '高中', [
            ['reference', 'n.', '参考；提及', '高中', []],
        ]],
        ['suffer', 'v.', '遭受；受苦', '初中', []],
    ]],
    ['pos / pon', '放', 'pos / pon', '高中', [
        ['position', 'n.', '位置；职位', '初中', []],
        ['compose', 'v.', '组成；创作', '高中', [
            ['composition', 'n.', '作文；构成', '高中', []],
            ['composer', 'n.', '作曲家', '高中', []],
        ]],
        ['expose', 'v.', '暴露；使接触', '高中', [
            ['exposure', 'n.', '暴露；接触', '拓展', []],
        ]],
        ['propose', 'v.', '提议；求婚', '高中', [
            ['proposal', 'n.', '提议', '高中', []],
        ]],
        ['opposite', 'adj.', '相反的；对面的', '初中', []],
        ['deposit', 'v./n.', '存款；押金', '高中', []],
        ['postpone', 'v.', '推迟', '高中', []],
        ['positive', 'adj.', '积极的；肯定的', '初中', []],
    ]],
    ['tract', '拉；拖', 'tract', '高中', [
        ['attract', 'v.', '吸引', '初中', [
            ['attraction', 'n.', '吸引力；景点', '高中', []],
            ['attractive', 'adj.', '有吸引力的', '初中', []],
        ]],
        ['contract', 'n.', '合同', '高中', []],
        ['extract', 'v.', '提取；摘录', '拓展', []],
        ['tractor', 'n.', '拖拉机', '初中', []],
        ['distract', 'v.', '使分心', '拓展', [
            ['distraction', 'n.', '分心；使人分心的事', '拓展', []],
        ]],
        ['abstract', 'adj.', '抽象的', '拓展', []],
    ]],
    ['ject', '投；掷', 'ject', '高中', [
        ['project', 'n.', '项目；工程', '初中', []],
        ['object', 'n./v.', '物体；目标；反对', '初中', [
            ['objection', 'n.', '反对', '拓展', []],
            ['objective', 'adj./n.', '客观的；目标', '高中', []],
        ]],
        ['subject', 'n.', '科目；主题；主语', '小学', [
            ['subjective', 'adj.', '主观的', '拓展', []],
        ]],
        ['reject', 'v.', '拒绝', '高中', [
            ['rejection', 'n.', '拒绝', '拓展', []],
        ]],
        ['inject', 'v.', '注射', '高中', [
            ['injection', 'n.', '注射', '高中', []],
        ]],
        ['adjective', 'n.', '形容词', '初中', []],
    ]],
    ['scrib / script', '写', 'scrib / script', '高中', [
        ['describe', 'v.', '描述', '初中', [
            ['description', 'n.', '描述', '高中', []],
        ]],
        ['script', 'n.', '剧本；手稿', '高中', []],
        ['subscribe', 'v.', '订阅；同意', '高中', [
            ['subscription', 'n.', '订阅', '拓展', []],
        ]],
        ['prescribe', 'v.', '开处方；规定', '拓展', [
            ['prescription', 'n.', '处方', '拓展', []],
        ]],
    ]],
    ['vis / vid', '看', 'vis / vid', '初中', [
        ['visit', 'v./n.', '参观；拜访', '小学', [
            ['visitor', 'n.', '游客；来访者', '小学', []],
        ]],
        ['vision', 'n.', '视力；远见', '高中', []],
        ['visible', 'adj.', '可见的', '初中', [
            ['invisible', 'adj.', '看不见的；无形的', '高中', []],
        ]],
        ['video', 'n.', '视频', '小学', []],
        ['revise', 'v.', '修改；复习', '高中', [
            ['revision', 'n.', '复习；修改', '高中', []],
        ]],
        ['evident', 'adj.', '明显的', '拓展', []],
        ['evidence', 'n.', '证据', '高中', []],
    ]],
    ['cred', '相信', 'cred', '高中', [
        ['credit', 'n.', '信用；学分', '高中', []],
        ['credible', 'adj.', '可信的', '拓展', []],
        ['incredible', 'adj.', '难以置信的', '初中', []],
    ]],
    ['fin', '结束；界限', 'fin', '初中', [
        ['finish', 'v.', '完成；结束', '小学', []],
        ['final', 'adj.', '最后的；最终的', '初中', [
            ['finally', 'adv.', '最后；终于', '初中', []],
        ]],
        ['define', 'v.', '定义；界定', '高中', [
            ['definition', 'n.', '定义', '高中', []],
            ['definite', 'adj.', '明确的', '高中', []],
            ['definitely', 'adv.', '肯定地；确实', '初中', []],
        ]],
        ['infinite', 'adj.', '无限的', '高中', []],
        ['confine', 'v.', '限制', '拓展', []],
    ]],
    ['gen', '产生；出生', 'gen', '高中', [
        ['generate', 'v.', '产生；生成', '高中', [
            ['generation', 'n.', '一代；产生', '高中', []],
            ['generator', 'n.', '发电机', '拓展', []],
        ]],
        ['gene', 'n.', '基因', '高中', []],
        ['general', 'adj.', '普遍的；总的', '初中', [
            ['generally', 'adv.', '通常；一般地', '初中', []],
        ]],
        ['genius', 'n.', '天才', '初中', []],
    ]],
    ['grad / gress', '步；走', 'grad / gress', '初中', [
        ['grade', 'n.', '年级；分数', '小学', []],
        ['gradual', 'adj.', '逐渐的', '高中', [
            ['gradually', 'adv.', '逐渐地', '高中', []],
        ]],
        ['graduate', 'v./n.', '毕业；毕业生', '初中', [
            ['graduation', 'n.', '毕业', '高中', []],
        ]],
        ['progress', 'n./v.', '进步；进展', '初中', [
            ['progressive', 'adj.', '进步的；渐进的', '拓展', []],
        ]],
        ['degree', 'n.', '度数；学位', '初中', []],
    ]],
    ['log', '言语；学科', 'log / logy', '高中', [
        ['dialogue', 'n.', '对话', '初中', []],
        ['logic', 'n.', '逻辑', '高中', [
            ['logical', 'adj.', '合乎逻辑的', '高中', []],
        ]],
        ['apology', 'n.', '道歉', '初中', [
            ['apologize', 'v.', '道歉', '初中', []],
        ]],
        ['technology', 'n.', '技术', '初中', [
            ['technical', 'adj.', '技术的', '高中', []],
        ]],
        ['biology', 'n.', '生物；生物学', '初中', []],
        ['psychology', 'n.', '心理学', '高中', []],
    ]],
    ['man / manu', '手', 'man / manu', '高中', [
        ['manage', 'v.', '管理', '初中', [
            ['manager', 'n.', '经理', '初中', []],
            ['management', 'n.', '管理', '高中', []],
        ]],
        ['manual', 'adj./n.', '手工的；手册', '高中', []],
        ['manufacture', 'v./n.', '制造', '高中', [
            ['manufacturer', 'n.', '制造商', '高中', []],
        ]],
        ['maintain', 'v.', '维持；保养', '高中', [
            ['maintenance', 'n.', '维护；保养', '拓展', []],
        ]],
        ['manuscript', 'n.', '手稿', '拓展', []],
    ]],
    ['memor', '记忆', 'memor', '初中', [
        ['memory', 'n.', '记忆；回忆', '初中', [
            ['memorize', 'v.', '记住', '高中', []],
        ]],
        ['memorable', 'adj.', '难忘的', '高中', []],
        ['remember', 'v.', '记得', '小学', []],
        ['memorial', 'n.', '纪念碑；纪念物', '拓展', []],
    ]],
    ['mov / mot', '移动', 'mov / mot', '初中', [
        ['move', 'v.', '移动；感动', '小学', [
            ['movement', 'n.', '运动；移动', '初中', []],
            ['movie', 'n.', '电影', '小学', []],
        ]],
        ['motion', 'n.', '运动；动议', '高中', []],
        ['motor', 'n.', '发动机；马达', '初中', [
            ['motorbike', 'n.', '摩托车', '初中', []],
        ]],
        ['emotion', 'n.', '情感；情绪', '高中', [
            ['emotional', 'adj.', '情感的；情绪激动的', '高中', []],
        ]],
        ['promote', 'v.', '促进；晋升', '高中', [
            ['promotion', 'n.', '促销；晋升', '拓展', []],
        ]],
        ['remove', 'v.', '移除；去掉', '初中', [
            ['removal', 'n.', '移除', '拓展', []],
        ]],
        ['motive', 'n.', '动机', '拓展', []],
    ]],
    ['nat', '出生', 'nat', '初中', [
        ['nation', 'n.', '国家；民族', '初中', [
            ['national', 'adj.', '国家的；民族的', '初中', []],
            ['nationality', 'n.', '国籍', '初中', []],
            ['international', 'adj.', '国际的', '初中', []],
        ]],
        ['native', 'adj./n.', '本地的；本地人', '高中', []],
        ['nature', 'n.', '自然；本性', '小学', [
            ['natural', 'adj.', '自然的', '初中', []],
            ['naturally', 'adv.', '自然地；当然', '初中', []],
        ]],
    ]],
    ['pend / pens', '悬挂；称重；花费', 'pend / pens', '高中', [
        ['depend', 'v.', '依靠；取决于', '初中', [
            ['dependent', 'adj.', '依赖的', '高中', []],
            ['independent', 'adj.', '独立的', '初中', []],
            ['independence', 'n.', '独立', '高中', []],
        ]],
        ['expensive', 'adj.', '昂贵的', '初中', [
            ['expense', 'n.', '花费；开支', '高中', []],
        ]],
        ['spend', 'v.', '花费；度过', '小学', []],
        ['suspend', 'v.', '暂停；悬挂', '拓展', []],
    ]],
    ['plic / ply', '折叠；缠绕', 'plic / ply', '高中', [
        ['apply', 'v.', '申请；应用；涂抹', '初中', [
            ['application', 'n.', '申请；应用', '高中', []],
            ['applicant', 'n.', '申请人', '拓展', []],
        ]],
        ['reply', 'v./n.', '回复', '初中', []],
        ['simple', 'adj.', '简单的', '小学', [
            ['simply', 'adv.', '简单地；简直', '初中', []],
            ['simplify', 'v.', '简化', '高中', []],
        ]],
        ['complex', 'adj.', '复杂的', '初中', [
            ['complexity', 'n.', '复杂性', '拓展', []],
        ]],
        ['multiply', 'v.', '乘；增加', '高中', []],
        ['imply', 'v.', '暗示；意味着', '高中', [
            ['implication', 'n.', '含义；影响', '拓展', []],
        ]],
    ]],
    ['press', '压', 'press', '初中', [
        ['press', 'v./n.', '按；压；新闻', '初中', [
            ['pressure', 'n.', '压力', '初中', []],
            ['impress', 'v.', '使印象深刻', '高中', [
                ['impression', 'n.', '印象', '初中', []],
                ['impressive', 'adj.', '令人印象深刻的', '高中', []],
            ]],
            ['express', 'v.', '表达', '初中', [
                ['expression', 'n.', '表达；表情', '初中', []],
            ]],
            ['depress', 'v.', '使沮丧；使萧条', '高中', [
                ['depression', 'n.', '抑郁；萧条', '拓展', []],
            ]],
        ]],
    ]],
    ['rupt', '破；裂', 'rupt', '高中', [
        ['interrupt', 'v.', '打断；中断', '初中', [
            ['interruption', 'n.', '打扰；中断', '拓展', []],
        ]],
        ['corrupt', 'adj./v.', '腐败的；贿赂', '高中', [
            ['corruption', 'n.', '腐败', '拓展', []],
        ]],
        ['erupt', 'v.', '爆发；喷发', '高中', [
            ['eruption', 'n.', '爆发', '拓展', []],
        ]],
        ['bankrupt', 'adj.', '破产的', '拓展', [
            ['bankruptcy', 'n.', '破产', '拓展', []],
        ]],
    ]],
    ['sens / sent', '感觉', 'sens / sent', '高中', [
        ['sense', 'n.', '感觉；意义', '初中', [
            ['sensitive', 'adj.', '敏感的', '高中', []],
            ['sensible', 'adj.', '明智的', '高中', []],
            ['sensation', 'n.', '感觉；轰动', '拓展', []],
        ]],
        ['sentence', 'n.', '句子', '小学', []],
    ]],
    ['tain / ten', '握；持', 'tain / ten', '高中', [
        ['contain', 'v.', '包含；容纳', '初中', [
            ['container', 'n.', '容器；集装箱', '初中', []],
        ]],
        ['obtain', 'v.', '获得', '高中', []],
        ['retain', 'v.', '保留；保持', '拓展', []],
        ['sustain', 'v.', '维持；支撑', '高中', [
            ['sustainable', 'adj.', '可持续的', '高中', []],
        ]],
        ['entertain', 'v.', '使娱乐；招待', '高中', [
            ['entertainment', 'n.', '娱乐', '高中', []],
        ]],
        ['content', 'n./adj.', '内容；满足的', '初中', []],
    ]],
    ['tend / tens', '伸展', 'tend / tens', '高中', [
        ['tend', 'v.', '倾向；照料', '高中', [
            ['tendency', 'n.', '倾向；趋势', '拓展', []],
        ]],
        ['attend', 'v.', '参加；出席；照料', '初中', [
            ['attention', 'n.', '注意；关注', '初中', []],
            ['attentive', 'adj.', '专注的；留心的', '高中', []],
        ]],
        ['extend', 'v.', '延伸；扩展', '高中', [
            ['extension', 'n.', '延伸；分机', '高中', []],
            ['extensive', 'adj.', '广泛的', '高中', []],
        ]],
        ['intend', 'v.', '打算；意图', '高中', [
            ['intention', 'n.', '打算；意图', '高中', []],
            ['intentional', 'adj.', '故意的', '拓展', []],
        ]],
        ['intense', 'adj.', '强烈的；紧张的', '高中', [
            ['intensity', 'n.', '强度', '拓展', []],
        ]],
        ['tension', 'n.', '紧张；拉力', '高中', []],
        ['pretend', 'v.', '假装', '初中', []],
    ]],
    ['vert / vers', '转', 'vert / vers', '高中', [
        ['convert', 'v.', '转换；改变', '高中', [
            ['conversion', 'n.', '转换；转变', '拓展', []],
        ]],
        ['reverse', 'v./adj.', '反转；相反的', '高中', []],
        ['version', 'n.', '版本', '初中', []],
        ['universe', 'n.', '宇宙', '初中', [
            ['universal', 'adj.', '普遍的；通用的', '高中', []],
            ['university', 'n.', '大学', '小学', []],
        ]],
        ['diverse', 'adj.', '多样的；不同的', '高中', [
            ['diversity', 'n.', '多样性', '高中', []],
        ]],
        ['advertise', 'v.', '做广告', '高中', [
            ['advertisement', 'n.', '广告', '初中', []],
        ]],
        ['anniversary', 'n.', '周年纪念日', '拓展', []],
    ]],
    ['viv / vit', '生命；活', 'viv / vit', '高中', [
        ['survive', 'v.', '幸存；比……活得长', '高中', [
            ['survival', 'n.', '幸存；生存', '高中', []],
            ['survivor', 'n.', '幸存者', '高中', []],
        ]],
        ['vivid', 'adj.', '生动的；鲜明的', '高中', []],
        ['vital', 'adj.', '至关重要的', '高中', []],
        ['vitamin', 'n.', '维生素', '初中', []],
        ['revive', 'v.', '复活；使苏醒', '拓展', []],
    ]],
    ['voc', '声音；叫', 'voc', '高中', [
        ['voice', 'n.', '声音；嗓音', '小学', []],
        ['vocabulary', 'n.', '词汇；词汇量', '初中', []],
        ['vocal', 'adj.', '嗓音的；直言的', '拓展', []],
        ['advocate', 'v.', '提倡；拥护', '拓展', []],
        ['vocation', 'n.', '职业；使命', '拓展', []],
    ]],
    ['cede / ceed / cess', '走；行进', 'ced / ceed / cess', '高中', [
        ['proceed', 'v.', '继续进行', '高中', [
            ['procedure', 'n.', '程序；步骤', '高中', []],
            ['process', 'n.', '过程；加工', '初中', []],
        ]],
        ['succeed', 'v.', '成功；接替', '初中', [
            ['success', 'n.', '成功', '初中', []],
            ['successful', 'adj.', '成功的', '初中', []],
            ['successfully', 'adv.', '成功地', '初中', []],
        ]],
        ['access', 'n.', '通道；使用权', '高中', [
            ['accessible', 'adj.', '可到达的；易接近的', '高中', []],
        ]],
        ['exceed', 'v.', '超过；超出', '高中', [
            ['excess', 'n.', '过量；过剩', '拓展', []],
        ]],
        ['necessary', 'adj.', '必要的', '初中', [
            ['necessity', 'n.', '必需品；必要性', '高中', []],
        ]],
    ]],
    ['fac / fact / fect', '做；制作', 'fac / fact / fect', '高中', [
        ['fact', 'n.', '事实', '初中', []],
        ['factory', 'n.', '工厂', '小学', []],
        ['factor', 'n.', '因素', '高中', []],
        ['perfect', 'adj.', '完美的', '初中', [
            ['perfectly', 'adv.', '完美地；完全地', '初中', []],
        ]],
        ['affect', 'v.', '影响', '高中', [
            ['affection', 'n.', '喜爱；感情', '拓展', []],
        ]],
        ['effect', 'n.', '效果；影响', '高中', [
            ['effective', 'adj.', '有效的', '初中', []],
        ]],
        ['efficient', 'adj.', '高效的', '高中', [
            ['efficiency', 'n.', '效率', '高中', []],
        ]],
    ]],
    ['graph', '写；画', 'graph', '初中', [
        ['photograph', 'n.', '照片', '初中', [
            ['photographer', 'n.', '摄影师', '高中', []],
            ['photography', 'n.', '摄影', '高中', []],
        ]],
        ['geography', 'n.', '地理', '初中', []],
        ['paragraph', 'n.', '段落', '高中', []],
        ['graphic', 'adj.', '图形的；生动的', '拓展', []],
        ['biography', 'n.', '传记', '高中', []],
    ]],
    ['lect / leg', '选；读', 'lect / leg', '高中', [
        ['collect', 'v.', '收集', '初中', [
            ['collection', 'n.', '收藏；收集', '初中', []],
            ['collector', 'n.', '收藏家', '高中', []],
        ]],
        ['select', 'v.', '选择', '初中', [
            ['selection', 'n.', '选择', '高中', []],
        ]],
        ['elect', 'v.', '选举', '高中', [
            ['election', 'n.', '选举', '高中', []],
        ]],
        ['lecture', 'n.', '讲座；讲课', '高中', []],
        ['legend', 'n.', '传说', '初中', [
            ['legendary', 'adj.', '传说的；传奇的', '拓展', []],
        ]],
        ['intelligent', 'adj.', '聪明的；智能的', '初中', [
            ['intelligence', 'n.', '智力；情报', '高中', []],
        ]],
    ]],
    ['uni', '一；单', 'uni', '初中', [
        ['unit', 'n.', '单元；单位', '小学', []],
        ['unite', 'v.', '联合；团结', '初中', [
            ['united', 'adj.', '联合的；团结的', '初中', []],
            ['unity', 'n.', '团结；统一', '高中', []],
        ]],
        ['union', 'n.', '联盟；工会', '高中', []],
        ['unique', 'adj.', '独特的；唯一的', '初中', []],
    ]],
    ['serv', '服务；保持', 'serv', '高中', [
        ['serve', 'v.', '服务；供应', '初中', [
            ['service', 'n.', '服务', '初中', []],
            ['servant', 'n.', '仆人', '高中', []],
        ]],
        ['observe', 'v.', '观察；遵守', '高中', [
            ['observation', 'n.', '观察', '高中', []],
            ['observer', 'n.', '观察者', '拓展', []],
        ]],
        ['preserve', 'v.', '保护；保存', '高中', [
            ['preservation', 'n.', '保护；保存', '拓展', []],
        ]],
        ['reserve', 'v./n.', '预订；储备', '高中', [
            ['reservation', 'n.', '预订', '高中', []],
        ]],
        ['deserve', 'v.', '值得；应得', '初中', []],
    ]],
    ['sist / sta', '站；立', 'sist / sta', '高中', [
        ['assist', 'v.', '帮助；协助', '高中', [
            ['assistance', 'n.', '帮助', '高中', []],
            ['assistant', 'n.', '助手；助理', '初中', []],
        ]],
        ['consist', 'v.', '组成；由……构成', '高中', [
            ['consistent', 'adj.', '一致的；始终如一的', '高中', []],
        ]],
        ['insist', 'v.', '坚持；坚决要求', '初中', []],
        ['persist', 'v.', '坚持；持续', '高中', [
            ['persistence', 'n.', '坚持；毅力', '拓展', []],
        ]],
        ['exist', 'v.', '存在；生存', '初中', [
            ['existence', 'n.', '存在', '高中', []],
        ]],
        ['stable', 'adj.', '稳定的', '高中', [
            ['stability', 'n.', '稳定；稳定性', '拓展', []],
        ]],
        ['station', 'n.', '车站；站', '小学', []],
        ['state', 'n./v.', '状态；州；陈述', '初中', [
            ['statement', 'n.', '陈述；声明', '高中', []],
        ]],
        ['status', 'n.', '地位；状态', '高中', []],
        ['statue', 'n.', '雕像', '初中', []],
    ]],
    ['val', '价值；强', 'val', '高中', [
        ['value', 'n./v.', '价值；重视', '初中', [
            ['valuable', 'adj.', '有价值的；宝贵的', '初中', []],
            ['invaluable', 'adj.', '无价的；极宝贵的', '拓展', []],
        ]],
        ['valid', 'adj.', '有效的；合理的', '高中', []],
        ['available', 'adj.', '可获得的；可用的', '高中', [
            ['availability', 'n.', '可用性', '拓展', []],
        ]],
        ['evaluate', 'v.', '评估；评价', '高中', [
            ['evaluation', 'n.', '评估', '拓展', []],
        ]],
    ]],
    ['ven / vent', '来', 'ven / vent', '高中', [
        ['event', 'n.', '事件；比赛项目', '初中', [
            ['eventually', 'adv.', '最终；终于', '高中', []],
        ]],
        ['invent', 'v.', '发明', '初中', [
            ['invention', 'n.', '发明', '初中', []],
            ['inventor', 'n.', '发明家', '初中', []],
        ]],
        ['prevent', 'v.', '阻止；预防', '初中', [
            ['prevention', 'n.', '预防', '高中', []],
        ]],
        ['convention', 'n.', '惯例；大会', '高中', [
            ['conventional', 'adj.', '传统的；常规的', '拓展', []],
        ]],
        ['adventure', 'n.', '冒险；奇遇', '初中', [
            ['adventurous', 'adj.', '冒险的', '拓展', []],
        ]],
        ['avenue', 'n.', '大街；途径', '初中', []],
    ]],
]
