# -*- coding: utf-8 -*-
"""低龄图片识词卡（v1.14）：学前 / 小学一二年级常见词，配矢量简笔画（SVG）

面向"看图识词"——给家长 / 幼儿园 / 低年级老师免去做识字卡、挂画的成本。

数据结构：
  PIC_GROUPS = [(分组键, 组名, [条目, ...]), ...]
  条目 = [英文, 中文, 学段, 图标键, 英文例句（可选）]
  - 英文必须能在 分级词库紧凑.json 里找到（检查.py 核对）；大小写首字母不敏感。
  - 学段：学前 / 小学一年级 / 小学二年级（默认归到该词在分级词库的阶段；也可用 extend 覆盖）。
  - 图标键对应 模板.html 里 ICONS 的键（矢量简笔画，随单文件离线分发，不用外部图片）。
  - 分组顺序：交通工具 / 动物 / 蔬菜 / 水果 / 食物饮料 / 身体 / 颜色形状 / 衣服 / 文具 / 居家 / 自然天气 / 家庭成员。

说明：图标是项目自绘的扁平简笔插画（不是照片），每组几十个常见词；与教材版本、地区习惯用词可能略有出入，欢迎纠错。
"""

# 分级词库里已有但阶段偏高的常见低龄词，这里显式标注为低龄（学段覆盖）
LOW_STAGE = {
    'police': '学前', 'fire engine': '小学一年级', 'ambulance': '小学一年级',
    'cabbage': '小学一年级', 'pumpkin': '小学一年级', 'potato': '小学一年级',
    'tomato': '小学一年级', 'lettuce': '小学二年级', 'spinach': '小学二年级',
    'celery': '小学二年级', 'cucumber': '小学二年级', 'bee': '学前', 'cow': '学前',
    'pig': '学前', 'duck': '学前', 'chicken': '学前', 'tiger': '学前', 'egg': '学前',
    'squirrel': '小学一年级', 'deer': '小学一年级', 'wolf': '小学二年级',
    'kangaroo': '小学一年级', 'owl': '小学一年级', 'rooster': '小学二年级',
    'truck': '小学一年级', 'taxi': '小学一年级', 'subway': '小学二年级',
    'helicopter': '小学二年级', 'rainbow': '学前', 'snowman': '学前',
    'watermelon': '学前', 'strawberry': '学前', 'grape': '学前',
    'elephant': '学前', 'giraffe': '学前', 'zebra': '学前', 'panda': '学前',
    'monkey': '学前', 'rabbit': '学前', 'lion': '学前', 'horse': '学前',
    'sheep': '学前', 'goat': '学前', 'fox': '学前', 'frog': '学前', 'snake': '学前',
    'ant': '学前', 'spider': '学前', 'parrot': '学前', 'crocodile': '学前',
    'turtle': '学前', 'hen': '学前', 'carrot': '学前', 'onion': '学前',
    'apple': '学前', 'orange': '学前', 'banana': '学前', 'lemon': '学前',
    'pineapple': '学前', 'mango': '学前', 'cake': '学前', 'bread': '学前',
    'rice': '学前', 'noodles': '学前', 'candy': '学前', 'sausage': '学前',
    'ice cream': '学前', 'milk': '学前', 'juice': '学前', 'water': '学前',
    'tea': '学前', 'nose': '学前', 'ears': '学前', 'eyes': '学前', 'mouth': '学前',
    'hair': '学前', 'face': '学前', 'head': '学前', 'arms': '学前', 'hands': '学前',
    'feet': '学前', 'legs': '学前', 'red': '学前', 'blue': '学前', 'green': '学前',
    'yellow': '学前', 'black': '学前', 'white': '学前', 'pink': '学前',
    'brown': '学前', 'purple': '学前', 'grey/gray': '学前', 'orange': '学前',
    'shirt': '学前', 'dress': '学前', 'hat': '学前', 'cap': '学前', 'coat': '学前',
    'skirt': '学前', 'shorts': '学前', 'trousers': '学前', 'shoes': '学前',
    'socks': '学前', 'glasses': '学前', 'jeans': '小学一年级', 'jacket': '小学一年级',
    'sweater': '小学二年级', 'book': '学前', 'bag': '学前', 'ruler': '学前',
    'pencil': '学前', 'eraser': '学前', 'pen': '学前', 'crayon': '学前',
    'blackboard': '小学一年级', 'desk': '学前', 'chair': '学前', 'window': '学前',
    'door': '学前', 'bed': '学前', 'table': '学前', 'house': '学前',
    'tree': '学前', 'flower': '学前', 'grass': '学前', 'sun': '学前', 'moon': '学前',
    'star': '学前', 'cloud': '学前', 'rain': '学前', 'snow': '学前', 'kite': '学前',
    'ball': '学前', 'doll': '学前', 'toy': '学前', 'bike': '学前', 'car': '学前',
    'bus': '学前', 'train': '学前', 'plane': '学前', 'ship': '学前', 'boat': '学前',
    'dad': '学前', 'mum': '学前', 'father': '学前', 'mother': '学前',
    'brother': '学前', 'sister': '学前', 'grandpa': '学前', 'grandma': '学前',
    'teacher': '学前', 'doctor': '学前', 'nurse': '学前', 'police': '学前',
    'farmer': '小学一年级', 'driver': '小学一年级', 'cook': '小学一年级',
    'bicycle': '小学一年级', 'corn': '小学二年级', 'pepper': '小学二年级', 'mushroom': '小学一年级',
    'peach': '小学一年级', 'cherry': '小学一年级', 'coconut': '小学二年级', 'kiwi': '小学二年级',
    'hamburger': '小学一年级', 'dumpling': '小学二年级', 'soup': '小学一年级', 'sandwich': '小学一年级',
    'chocolate': '小学一年级', 'eye': '学前', 'ear': '学前', 'foot': '学前', 'tooth': '学前',
    'circle': '小学一年级', 'square': '小学一年级', 'heart': '小学二年级', 'triangle': '小学一年级',
    'scarf': '小学一年级', 'gloves': '小学一年级', 'school': '学前', 'clock': '学前', 'key': '学前',
    'cup': '学前', 'box': '学前',
    # 分组内重复去重后保留项（同词只保留一个卡片）
    'police car': '小学一年级', 'fire engine': '小学一年级', 'hot dog': '小学一年级',
}

# (分组键, 组名, [英文, 中文, 图标键, 教材例句(可选)])
PIC_GROUPS = [
    ('vehicle', '交通工具', [
        ['car', '小汽车', 'car'],
        ['bus', '公共汽车', 'bus'],
        ['train', '火车', 'train', 'The train is fast.'],
        ['plane', '飞机', 'plane', 'The plane is in the sky.'],
        ['ship', '轮船', 'ship', 'The ship is on the sea.'],
        ['boat', '小船', 'boat'],
        ['bike', '自行车', 'bike'],
        ['taxi', '出租车', 'taxi'],
        ['police car', '警车', 'policecar', 'The police car is coming.'],
        ['fire engine', '消防车', 'fireengine', 'The fire engine is red.'],
        ['ambulance', '救护车', 'ambulance', 'The ambulance is white.'],
        ['truck', '卡车', 'truck'],
        ['jeep', '吉普车', 'jeep'],
        ['subway', '地铁', 'subway'],
        ['helicopter', '直升机', 'helicopter'],
        ['bicycle', '自行车', 'bike'],
    ]),
    ('animal', '小动物', [
        ['cat', '猫', 'cat'],
        ['dog', '小狗', 'dog'],
        ['bird', '鸟', 'bird'],
        ['fish', '鱼', 'fish'],
        ['duck', '鸭子', 'duck'],
        ['hen', '母鸡', 'hen'],
        ['chicken', '鸡', 'chicken'],
        ['pig', '猪', 'pig'],
        ['cow', '奶牛', 'cow'],
        ['sheep', '绵羊', 'sheep'],
        ['goat', '山羊', 'goat'],
        ['horse', '马', 'horse'],
        ['rabbit', '兔子', 'rabbit'],
        ['mouse', '老鼠', 'mouse'],
        ['lion', '狮子', 'lion'],
        ['tiger', '老虎', 'tiger'],
        ['elephant', '大象', 'elephant'],
        ['monkey', '猴子', 'monkey'],
        ['panda', '熊猫', 'panda'],
        ['bear', '熊', 'bear'],
        ['fox', '狐狸', 'fox'],
        ['frog', '青蛙', 'frog'],
        ['snake', '蛇', 'snake'],
        ['ant', '蚂蚁', 'ant'],
        ['bee', '蜜蜂', 'bee'],
        ['spider', '蜘蛛', 'spider'],
        ['giraffe', '长颈鹿', 'giraffe', 'The giraffe is tall.'],
        ['zebra', '斑马', 'zebra'],
        ['kangaroo', '袋鼠', 'kangaroo'],
        ['parrot', '鹦鹉', 'parrot'],
        ['owl', '猫头鹰', 'owl'],
        ['turtle', '海龟', 'turtle'],
        ['crocodile', '鳄鱼', 'crocodile'],
        ['squirrel', '松鼠', 'squirrel'],
        ['deer', '鹿', 'deer'],
        ['wolf', '狼', 'wolf'],
    ]),
    ('veg', '蔬菜', [
        ['tomato', '西红柿', 'tomato'],
        ['potato', '土豆', 'potato'],
        ['carrot', '胡萝卜', 'carrot'],
        ['cabbage', '卷心菜', 'cabbage'],
        ['pumpkin', '南瓜', 'pumpkin'],
        ['onion', '洋葱', 'onion'],
        ['cucumber', '黄瓜', 'cucumber'],
        ['lettuce', '生菜', 'lettuce'],
        ['spinach', '菠菜', 'spinach'],
        ['celery', '芹菜', 'celery'],
        ['pea', '豌豆', 'pea'],
        ['corn', '玉米', 'corn'],
        ['pepper', '青椒', 'pepper'],
        ['mushroom', '蘑菇', 'mushroom'],
    ]),
    ('fruit', '水果', [
        ['apple', '苹果', 'apple'],
        ['banana', '香蕉', 'banana'],
        ['pear', '梨', 'pear'],
        ['lemon', '柠檬', 'lemon'],
        ['grape', '葡萄', 'grape'],
        ['watermelon', '西瓜', 'watermelon'],
        ['pineapple', '菠萝', 'pineapple'],
        ['mango', '芒果', 'mango'],
        ['strawberry', '草莓', 'strawberry'],
        ['peach', '桃子', 'peach'],
        ['cherry', '樱桃', 'cherry'],
        ['coconut', '椰子', 'coconut'],
        ['kiwi', '猕猴桃', 'kiwi'],
    ]),
    ('food', '食物 · 饮料', [
        ['bread', '面包', 'bread'],
        ['cake', '蛋糕', 'cake'],
        ['egg', '鸡蛋', 'egg'],
        ['rice', '米饭', 'rice'],
        ['noodles', '面条', 'noodles'],
        ['milk', '牛奶', 'milk'],
        ['juice', '果汁', 'juice'],
        ['water', '水', 'water'],
        ['tea', '茶', 'tea'],
        ['candy', '糖果', 'candy'],
        ['ice cream', '冰淇淋', 'icecream'],
        ['hamburger', '汉堡包', 'hamburger'],
        ['hot dog', '热狗', 'hotdog'],
        ['sausage', '香肠', 'sausage'],
        ['dumpling', '饺子', 'dumpling'],
        ['soup', '汤', 'soup'],
        ['sandwich', '三明治', 'sandwich'],
        ['chocolate', '巧克力', 'chocolate'],
    ]),
    ('body', '身体 · 五官', [
        ['head', '头', 'head'],
        ['face', '脸', 'face'],
        ['eye', '眼睛', 'eye'],
        ['ear', '耳朵', 'ear'],
        ['nose', '鼻子', 'nose'],
        ['mouth', '嘴巴', 'mouth'],
        ['hair', '头发', 'hair'],
        ['hand', '手', 'hand'],
        ['arm', '手臂', 'arm'],
        ['leg', '腿', 'leg'],
        ['foot', '脚', 'foot'],
        ['tooth', '牙齿', 'tooth'],
    ]),
    ('color', '颜色 · 形状', [
        ['red', '红色', 'red'],
        ['blue', '蓝色', 'blue'],
        ['green', '绿色', 'green'],
        ['yellow', '黄色', 'yellow'],
        ['black', '黑色', 'black'],
        ['white', '白色', 'white'],
        ['orange', '橙色', 'col_orange'],
        ['pink', '粉色', 'pink'],
        ['purple', '紫色', 'purple'],
        ['brown', '棕色', 'brown'],
        ['grey/gray', '灰色', 'grey'],
        ['circle', '圆形', 'circle'],
        ['square', '正方形', 'square'],
        ['heart', '心形', 'heart'],
        ['triangle', '三角形', 'triangle'],
        ['rainbow', '彩虹', 'rainbow'],
    ]),
    ('cloth', '衣服', [
        ['shirt', '衬衫', 'shirt'],
        ['dress', '连衣裙', 'dress'],
        ['hat', '帽子', 'hat'],
        ['cap', '鸭舌帽', 'cap'],
        ['coat', '外套', 'coat'],
        ['skirt', '短裙', 'skirt'],
        ['shorts', '短裤', 'shorts'],
        ['trousers', '长裤', 'trousers'],
        ['jeans', '牛仔裤', 'jeans'],
        ['sweater', '毛衣', 'sweater'],
        ['jacket', '夹克', 'jacket'],
        ['shoes', '鞋子', 'shoes'],
        ['socks', '袜子', 'socks'],
        ['glasses', '眼镜', 'glasses'],
        ['scarf', '围巾', 'scarf'],
        ['gloves', '手套', 'gloves'],
        ['umbrella', '雨伞', 'umbrella'],
    ]),
    ('school', '文具 · 学校', [
        ['book', '书', 'book'],
        ['bag', '书包', 'bag'],
        ['ruler', '尺子', 'ruler'],
        ['pencil', '铅笔', 'pencil'],
        ['pen', '钢笔', 'pen'],
        ['eraser', '橡皮', 'eraser'],
        ['crayon', '蜡笔', 'crayon'],
        ['blackboard', '黑板', 'blackboard'],
        ['desk', '课桌', 'desk'],
        ['chair', '椅子', 'chair'],
        ['window', '窗户', 'window'],
        ['door', '门', 'door'],
        ['pencil case', '铅笔盒', 'pencilcase'],
        ['bookshop', '书店', 'bookshop'],
        ['school', '学校', 'school'],
    ]),
    ('home', '居家 · 日常', [
        ['house', '房子', 'house'],
        ['bed', '床', 'bed'],
        ['table', '桌子', 'table'],
        ['clock', '钟表', 'clock'],
        ['key', '钥匙', 'key'],
        ['cup', '杯子', 'cup'],
        ['bottle', '瓶子', 'bottle'],
        ['box', '盒子', 'box'],
        ['kite', '风筝', 'kite'],
        ['ball', '球', 'ball'],
        ['doll', '洋娃娃', 'doll'],
        ['toy', '玩具', 'toy'],
    ]),
    ('nature', '自然 · 天气', [
        ['sun', '太阳', 'sun'],
        ['moon', '月亮', 'moon'],
        ['star', '星星', 'star'],
        ['cloud', '云', 'cloud'],
        ['rain', '雨', 'rain'],
        ['snow', '雪', 'snow'],
        ['tree', '树', 'tree'],
        ['flower', '花', 'flower'],
        ['grass', '草', 'grass'],
        ['hill', '小山', 'hill'],
        ['lake', '湖', 'lake'],
        ['sea', '大海', 'sea'],
        ['bamboo', '竹子', 'bamboo'],
        ['snowman', '雪人', 'snowman'],
    ]),
    ('family', '家人 · 职业', [
        ['dad', '爸爸', 'dad'],
        ['mum', '妈妈', 'mum'],
        ['father', '父亲', 'dad'],
        ['mother', '母亲', 'mum'],
        ['brother', '兄弟', 'brother'],
        ['sister', '姐妹', 'sister'],
        ['grandpa', '爷爷', 'grandpa'],
        ['grandma', '奶奶', 'grandma'],
        ['teacher', '老师', 'teacher'],
        ['doctor', '医生', 'doctor'],
        ['nurse', '护士', 'nurse'],
        ['police', '警察', 'police'],
        ['farmer', '农民', 'farmer'],
        ['driver', '司机', 'driver'],
        ['cook', '厨师', 'cook'],
    ]),
]

# 同义图标别名（一个图标给多个词用，避免重复画）
ICON_ALIAS = {
    'football': 'ball', 'basketball': 'ball', 'baseball': 'ball',
    'cat': 'cat', 'dog': 'dog',
}


def _icon_list():
    """返回 [(图标键, 组名, [英文, 中文, 学段, 例, 英文例句]), ...]"""
    import json as _json, io as _io, os as _os
    here = _os.path.dirname(_os.path.abspath(__file__))
    rows = _json.load(_io.open(_os.path.join(here, '分级词库紧凑.json'), encoding='utf-8'))['rows']
    idx = {r[0].lower(): r for r in rows}
    names = ['学前', '小学一年级', '小学二年级']
    out = []
    for gk, gn, items in PIC_GROUPS:
        arr = []
        for it in items:
            en, zh, icon = it[0], it[1], it[2]
            k = en.lower()
            if k in LOW_STAGE:
                st = LOW_STAGE[k]
            elif k in idx and idx[k][4] < 3:
                st = names[idx[k][4]]
            else:
                st = '小学一年级'
            ex = it[3] if len(it) > 3 else ''
            arr.append([en, zh, st, icon, ex])
        out.append([gk, gn, arr])
    return out


def pic_payload():
    return {'low_pics': _icon_list()}


# 许可证说明
LICENSE_NOTE = """低龄图片识词卡（v1.14）
- 图标：项目自绘的扁平矢量简笔画（SVG 路径写在 模板.html 的 ICONS 内），随 index.html 单文件离线分发。
  与页面代码同为 Apache-2.0；无第三方图片素材，非照片、非商业图库。
- 英文词 / 中文 / 学段：项目按学前与小学一二年级常见词汇整理（与 分级词库紧凑.json 对照），个别地区习惯用词可能略有出入。
- 仅用于教学与亲子识字，不构成任何教材或出版物的官方授权内容。
"""
