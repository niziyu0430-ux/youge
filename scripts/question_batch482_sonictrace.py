"""声之纹 Steam 5004710 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("SONICTRACE482_" + key, name, url, 'official_product', note,
                 "Sonic Stuido（Steam 开发者原拼法）《声之纹》 / Sonic Trace，Steam Windows 正式本体于 2026 年 8 月下旬发售。繁中名《聲之紋》；简中商品文案另用《時空聲紋：未完成之歌的回响》。 按开发者确认的线性视觉小说写，真实操作以画面中翻页、存档和设置为准。颜色是故事设定；章节地点、训练与声纹现象只作为阅读经历。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("store", "Steam 简中正式版",
            "https://store.steampowered.com/app/5004710?l=schinese",
            "明确角色渡濑鸣、庄园/城市/工厂和四种颜色声纹的含义，线性剧情、点击、立绘及场景声音。"),
    _source("release", "Steam 正式发售及本体资源表",
            "https://store.steampowered.com/api/appdetails?appids=5004710&l=english",
            "Sonic Trace 本体为公开已发售 Windows 商品，提供制作组正式预告和截图的源地址。"),
    _source("preview", "Sonic Stuido 正式 PC 实玩宣传片",
            "https://video.akamai.steamstatic.com/store_trailers/5004710/1284855816/07e9ca356a80c66ff76a96e2403a11e123083428/1785134154/hls_264_master.m3u8?t=1785721952",
            "0:00–0:12 海边庄园、日记、渡濑鸣旁白；0:12–0:31 码头、Aran 和离岸邮轮；0:32 乡间站牌，0:37 起黑猫和雏菊；0:56 起路道过场。"),
    _source("桌边合上日记", "Sonic Stuido 正式 PC 截图 · 桌边合上日记",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/be3f0263e1c97b92797793f78d783fe9cee947d0/ss_be3f0263e1c97b92797793f78d783fe9cee947d0.1920x1080.jpg?t=1788153088",
            "渡濑鸣把深红日记本收进包中；右上角有存档图标、齿轮和退出，右下角有推进三角。"),
    _source("码头话别", "Sonic Stuido 正式 PC 截图 · 码头话别",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/069c49b64b74e579948bf2c6a150aabcd2946e41/ss_069c49b64b74e579948bf2c6a150aabcd2946e41.1920x1080.jpg?t=1788153088",
            "码头画面可见两位人物、身后邮轮、Aran 的人像和对白；称主角为 Watase。"),
    _source("乡间初见黑猫", "Sonic Stuido 正式 PC 截图 · 乡间初见黑猫",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/cc130a9e0feb3bc012f68f614d64e3188ba46d37/ss_cc130a9e0feb3bc012f68f614d64e3188ba46d37.1920x1080.jpg?t=1788153088",
            "路中央的黑猫、傍晚山坡和花地，渡濑鸣旁白描述褪色路牌及野草。"),
    _source("鸣抚摸黑猫", "Sonic Stuido 正式 PC 截图 · 鸣抚摸黑猫",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/1c7144dacf8ff33ba08162e34fc3fb0d9e074f4e/ss_1c7144dacf8ff33ba08162e34fc3fb0d9e074f4e.1920x1080.jpg?t=1788153088",
            "同一乡间场景的近景，猫闭眼，渡濑鸣的话提到它看着冷淡实际温顺。"),
    _source("镜前拍照", "Sonic Stuido 正式 PC 截图 · Aran 镜前拍照",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/5e56a9228958e2870d3528f5a223b1d0834442e9/ss_5e56a9228958e2870d3528f5a223b1d0834442e9.1920x1080.jpg?t=1788153088",
            "Aran 头像的叙述写照片已经发出、屏上输入状态和后来弹出的回复，画面同时是镜中与镜外。"),
    _source("大厅里听见名字", "Sonic Stuido 正式 PC 截图 · Bianca 的名字",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/74cd1e6c8dc3f0c142966072c122bdbe31e8d307/ss_74cd1e6c8dc3f0c142966072c122bdbe31e8d307.1920x1080.jpg?t=1788153088",
            "吊灯和双侧楼梯的暗厅里，渡濑鸣提到先前见过名叫 Bianca 的名人，对当前角色说有些像她。"),
    _source("黑猫夜间旁白", "Sonic Stuido 正式 PC 截图 · KK 的夜间旁白",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5004710/7a336aba72e9e45cc3e1600da4d3daaeabbcaf50/ss_7a336aba72e9e45cc3e1600da4d3daaeabbcaf50.1920x1080.jpg?t=1788153088",
            "KK 的发言人头像与文字明确从黑猫视角看枕边休息的鸣，月光从帘缝照进来。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["SONICTRACE482_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': " 按开发者确认的线性视觉小说写，真实操作以画面中翻页、存档和设置为准。颜色是故事设定；章节地点、训练与声纹现象只作为阅读经历。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "sonictrace482", "声之纹", ["steam-5004710"],
    "Sonic Stuido（Steam 开发者原拼法）《声之纹》 / Sonic Trace，Steam Windows 正式本体于 2026 年 8 月下旬发售。繁中名《聲之紋》；简中商品文案另用《時空聲紋：未完成之歌的回响》。",
    [
        _slot(1, "从哪里进入开场", [
            ("terrace",
             "开头站在庄园的露台上，你会先读鸣的旁白，还是先看看栏杆外的海？", "preview",
             [("先读她说了什么", "s"), ("看看海和露台的样子", "a")]),
            ("diaryclose",
             "鸣合上日记本时，你会在书封上多看一会儿，还是读完这一句就翻过去？", "桌边合上日记",
             [("看一眼深红封面的细节", "h"), ("读明白就点下一句", "f")]),
            ("portfirst",
             "码头上 Aran 向鸣道别。你会先看她的表情，还是先读她说了什么？", "码头话别",
             [("先看 Aran 的表情", "r"), ("先读她说了什么", "s")]),
        ]),
        _slot(2, "什么时候存档", [
            ("savediary",
             "日记刚收好，你准备离开。你会在这一页存档，还是读到码头再存？", "桌边合上日记",
             [("就存日记这页", "t"), ("读到码头再存", "s")]),
            ("saveturn",
             "夜里读到 KK 接过旁白，你会留一份档给这个视角，还是先把这个段落读完？", "黑猫夜间旁白",
             [("在换视角处存一份", "c"), ("先读完整段，再想要不要存", "s")]),
            ("savedock",
             "Aran 还在和鸣话别，你会留档记下出发前的这幕，还是等船开以后再停？", "preview",
             [("把两人在场的这一幕存住", "c"), ("读到船走远再停", "q")]),
        ]),
        _slot(3, "镜头与话语的先后", [
            ("watchboat",
             "船渐渐离岸，Aran 还站在那里。你会先盯船去的方向，还是看她怎么目送？", "preview",
             [("跟着船望出去", "w"), ("留意码头上的 Aran", "r")]),
            ("road",
             "从港口切到乡间车站，你会先看站牌和长坡，还是先接着读鸣的下一句？", "preview",
             [("先看看到了什么地方", "w"), ("先接着往下读", "s")]),
            ("furscene",
             "黑猫闭眼那页，鸣说它比看着温顺。你会先读完这句，还是多看一会儿猫的反应？", "鸣抚摸黑猫",
             [("先读完鸣怎么评价它", "s"), ("多看一下猫的表情", "h")]),
        ]),
        _slot(4, "角色情报怎么留意", [
            ("kkpoint",
             "KK 的头像一亮，旁白改成猫的口吻。你会先认说话的角色，还是直接跟着文字读？", "黑猫夜间旁白",
             [("先确认这回是谁在说", "p"), ("直接顺着它的旁白读", "s")]),
            ("mirror",
             "Aran 发出照片后还在等回复。你会先看镜子里的她，还是先读屏幕上有没有回信？", "镜前拍照",
             [("留意镜中的画面", "a"), ("先追她等的回复", "o")]),
            ("bianca",
             "鸣提起 Bianca 时说眼前的人像她。你会边读边猜哪个地方像，还是等后面解释？", "大厅里听见名字",
             [("看看画面里哪里相像", "p"), ("继续读，等故事往下说", "q")]),
        ]),
        _slot(5, "第一次遇到声纹设定", [
            ("warm",
             "读到暖金色声纹像带光的羽毛，你会停一停想象它，还是直接读它来自怎样的记忆？", "store",
             [("先想象那根羽毛的样子", "a"), ("先读这段记忆", "s")]),
            ("blue",
             "提到像冰棱的深蓝声纹时，你会先记下它的意思，还是先读那支未唱完的渔歌？", "store",
             [("先弄懂深蓝表示什么", "y"), ("先读那支没唱完的歌", "s")]),
            ("air",
             "读到透明声纹会像气泡散开时，你更想象它的形状，还是琢磨它对应的心情？", "store",
             [("在脑海里看看气泡的样子", "i"), ("想想它连着哪种心情", "r")]),
        ]),
        _slot(6, "场景变化怎么跟", [
            ("fields",
             "来到黑猫坐着的路边，你会先找旁白说的褪色路牌，还是把目光留在猫身上？", "乡间初见黑猫",
             [("先找路牌和这条乡间路", "w"), ("先看看突然出现的猫", "r")]),
            ("lightchange",
             "镜头转进有两道楼梯的大厅，你会先看吊灯那边，还是读鸣刚说的新名字？", "大厅里听见名字",
             [("先看大厅的灯和布局", "a"), ("先读鸣提了什么人", "p")]),
            ("musicshift",
             "读到从庄园切到另一处时，你会停一会儿听背景乐接上，还是先点到新场景的文字？", "store",
             [("先听配乐怎么变", "a"), ("先读新场景的对白", "s")]),
        ]),
        _slot(7, "怎样决定这次读多久", [
            ("afterlaunch",
             "准备开《声之纹》，想听配乐的话，你会留一段安静时间从开头读，还是有空就读一小节？", "release",
             [("留一段完整时间读", "t"), ("每次有空就读一小段", "h")]),
            ("gear",
             "读到黑猫坐在路边时，你会点右上的设置看看，还是先把遇见它这一幕读完？", "乡间初见黑猫",
             [("先打开设置看看", "y"), ("先读完这次遇见", "s")]),
            ("pauseedge",
             "镜前照片发出后，你要暂时离开。你会存到 Aran 等信的位置，还是读到回复再停？", "镜前拍照",
             [("在等回复的地方停", "t"), ("把回复读完再停", "s")]),
        ]),
        _slot(8, "跟着主线留意什么", [
            ("homeworld",
             "读到庄园是渡濑家留下秘密的地方，你会记住庄园这个点，还是继续读鸣接下来的行程？", "store",
             [("先记住庄园和家族的关系", "p"), ("先跟着鸣的行程读", "w")]),
            ("nameandview",
             "码头上 Aran 叫了一声‘渡濑’，你会停下来认清叙述者，还是先接着读送别的话？", "码头话别",
             [("先把名字和旁白对上", "p"), ("先读送别的话", "o")]),
            ("aftercat",
             "鸣摸过黑猫，镜头又回到乡间路上。你会停一下想这只猫会不会再出现，还是直接跟着鸣走？", "preview",
             [("先猜猫和后文有没有关系", "p"), ("先往下一段读", "f")]),
        ]),
        _slot(9, "回想哪段旅途最鲜明", [
            ("firstplaces",
             "回想最早的几幕，你印象深的是临海庄园的露台，还是那艘在码头等着的船？", "preview",
             [("庄园看海的露台", "a"), ("码头那艘船", "w")]),
            ("stay",
             "想起码头的分别，你更记得 Aran 叮嘱的话，还是船靠岸时的样子？", "码头话别",
             [("Aran 对鸣说的话", "r"), ("邮轮和港口的颜色", "a")]),
            ("countrycolors",
             "想到鸣走到乡间那一段，你先想起远处的田坡，还是猫静静坐在花旁？", "乡间初见黑猫",
             [("傍晚下层层的田坡", "w"), ("花边那只安静的黑猫", "h")]),
        ]),
        _slot(10, "回想声音的形状", [
            ("earpainting",
             "想起《声之纹》的结晶，你更记得暖金像羽毛，还是深蓝像冰棱？", "store",
             [("那片有光的羽毛", "a"), ("那片藏着渔歌的冰棱", "s")]),
            ("musicstory",
             "场景之间过渡时，你先记住的是配乐怎么转了，还是新的背景长什么样？", "store",
             [("音乐变了，气氛也跟着变", "a"), ("画面换到一个新地方", "w")]),
            ("quietcat",
             "想起鸣说猫看着冷却很温顺，你更记得那句反差，还是画面里它闭眼的样子？", "鸣抚摸黑猫",
             [("她说的那句有点反差的话", "r"), ("猫被摸到时闭起眼睛", "h")]),
        ]),
        _slot(11, "回想是谁在讲", [
            ("bookmeaning",
             "回想渡濑鸣合上日记本时，你更记得她把话放在纸里，还是她终于准备动身？", "桌边合上日记",
             [("那个讲心事的日记本", "r"), ("她准备动身前收拾东西的样子", "w")]),
            ("mirrorvoice",
             "回想 Aran 镜前那幕，哪处更让你记着她？", "镜前拍照",
             [("看得见她和镜中的自己", "a"), ("发完照片等回复的那阵", "o")]),
            ("quietkk",
             "回想晚上从 KK 的口吻读鸣，你更记得叙述换了人，还是窗帘边那点月光？", "黑猫夜间旁白",
             [("猫也开始讲自己的感觉", "s"), ("帘子漏下来的那点光", "a")]),
        ]),
        _slot(12, "回想还想读哪一段", [
            ("revisit",
             "再打开《声之纹》，你更想从鸣的出发重读，还是接着补她遇到的其他人？", "store",
             [("从庄园出发那段重读", "h"), ("往下认识更多角色", "w")]),
            ("memorypause",
             "读过好几个场景后，最想在屏幕上再留一会儿的是日记本那页，还是黑猫突现的田边？", "preview",
             [("日记放回背包的那页", "s"), ("傍晚的田边和黑猫", "a")]),
            ("lookthread",
             "看完在庄园、城市和工厂之间展开的故事，你更想理清地点如何相连，还是记住她们各自的心事？", "store",
             [("理一遍声纹连起的地方", "p"), ("回想人物讲过的心事", "r")]),
        ]),
    ],
    SOURCES,
)]
