"""星月明日奈与欲望地下城 Steam 3721940 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("UNDERCITYOFSIN499_" + key, name, url, 'official_product', note,
                 "Manten Kobo 开发、Kagura Games 发行的 Steam 3721940《星月明日奈与欲望地下城》（Undercity of Sin／星月明日奈と魅惑の地下街），2025 年 12 月正式发行的 Windows 单人本体。范围为 Steam 本体的家庭日常、普通对白、迷宫导航和成长界面。题干只问这些安全场景和阅读选择；对白场次不推定有剧情分支。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("store", "Kagura Games Steam 简中正式本体",
            "https://store.steampowered.com/app/3721940/Undercity_of_Sin/?l=schinese",
            "简中题名、正式 PC 发行、家庭餐馆、八个程序生成的地下迷宫、主动与被动技能、角色等级与道具提供技能点。"),
    _source("jp", "Kagura Games Steam 日文正式本体",
            "https://store.steampowered.com/app/3721940/Undercity_of_Sin/?l=japanese",
            "官方日文名、地下都市 NEO 歌武鬼町、松叶组所在世界，技能和迷宫框架。"),
    _source("en", "Kagura Games Steam 英文正式本体",
            "https://store.steampowered.com/app/3721940/Undercity_of_Sin/?l=english",
            "正式英语题名、Windows、简中和英语接口、明日奈和家人经营餐馆的普通叙事。"),
    _source("door", "Kagura Games 实机：小珠的门前对白",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3721940/74534d2c68a0362a4b18de0a125716df38c29b03/ss_74534d2c68a0362a4b18de0a125716df38c29b03.1920x1080.jpg?t=1764999107",
            "写有 OPEN 的门、花草和明日奈向小珠问当天学什么魔法。"),
    _source("ramen", "Kagura Games 实机：家里餐馆",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3721940/69e3f74c5c6ac3314461d4a0b125926a5541cce8/ss_69e3f74c5c6ac3314461d4a0b125926a5541cce8.1920x1080.jpg?t=1764999107",
            "阳菜乃请明日奈把拉面送到三号桌的线性对白，暖色柜台和灯。"),
    _source("breakfast", "Kagura Games 实机：厨房早餐",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3721940/3a118cdda903320bac2ae5767fba70c4cef18a8b/ss_3a118cdda903320bac2ae5767fba70c4cef18a8b.1920x1080.jpg?t=1764999107",
            "冰箱和灶台旁的家庭场景，阳菜乃谈当天早餐的荷包蛋与炒蛋。"),
    _source("wake", "Kagura Games 实机：明日奈起床",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3721940/3f70ab9c34af2ddf5dd75f0f29179878f74fa89f/ss_3f70ab9c34af2ddf5dd75f0f29179878f74fa89f.1920x1080.jpg?t=1764999107",
            "窗边房间、床和家具，明日奈说天亮了。"),
    _source("footage", "Kagura Games 官方 Steam 实机预告",
            "https://video.akamai.steamstatic.com/store_trailers/3721940/2098568278/adc3c88e0c2a026de0070f59a13c5ce6995d39e2/1763957539/hls_264_master.m3u8?t=1763974065",
            "约 21–30 秒秋园长椅与霓虹街，52–62 秒办公室和普通剧情界面，62–63 秒蓝色小地图、墙格和感叹号；64–70 秒实机技能页分类、点数、需求、选取/取消。仅用这些时段中列出的普通内容。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["UNDERCITYOFSIN499_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': "范围为 Steam 本体的家庭日常、普通对白、迷宫导航和成长界面。题干只问这些安全场景和阅读选择；对白场次不推定有剧情分支。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "undercityofsin499", "星月明日奈与欲望地下城", ["steam-3721940"],
    "Manten Kobo 开发、Kagura Games 发行的 Steam 3721940《星月明日奈与欲望地下城》（Undercity of Sin／星月明日奈と魅惑の地下街），2025 年 12 月正式发行的 Windows 单人本体。",
    [
        _slot(1, "在普通对白里选择自己的阅读节奏", [
            ("wake-first-reading",
             "明日奈醒来时，你想先看她开口，还是打量房间？", "wake",
             [("先读她那句刚醒时的碎碎念", "r"), ("看窗边和床旁有哪些生活小物", "a")]),
            ("breakfast-read",
             "阳菜乃说起早餐，你会停一下还是接着翻对白？", "breakfast",
             [("停一下，记住母女平时怎么说话", "r"), ("把对话接下去，看这天怎样开头", "s")]),
            ("ramen-third",
             "阳菜乃让明日奈送三号桌拉面，你先留意哪边？", "ramen store",
             [("先留意两人说话的熟悉劲儿", "r"), ("先看看柜台后面和桌椅的布置", "a")]),
        ]),
        _slot(2, "在城市画面和人物对白之间分配注意力", [
            ("neokabuki-reading",
             "第一次进入 NEO 歌武鬼町，你先看街景还是读对白？", "jp footage",
             [("扫街上的灯牌，看它和地面世界有多不同", "w"), ("先读明日奈说什么，跟上故事", "s")]),
            ("autumn-bench",
             "红叶公园的字幕出来时，你会先看长椅旁还是读对白？", "footage",
             [("看有长椅和红树的那边", "a"), ("跟着明日奈的话把这段读下去", "s")]),
            ("open-door",
             "小珠门口挂着 OPEN，你先看屋外还是听明日奈问话？", "door",
             [("看招牌下面和门旁的花", "w"), ("先读她今天想学什么的那句话", "r")]),
        ]),
        _slot(3, "从实际棋盘式迷宫寻找下一条路", [
            ("first-branch",
             "蓝色迷宫小地图伸出新支路，你先按原路还是绕去看？", "store footage",
             [("顺着原来的路，把目标先完成", "q"), ("去新支路看一眼，想知道里面是什么", "w")]),
            ("exclamation-marker",
             "方格房里亮了感叹号，你会靠过去还是先看小地图？", "footage",
             [("靠过去看看那处提示是什么", "w"), ("先扫小地图，把方向认好", "y")]),
            ("same-maze-again",
             "同一座迷宫开出不同布局，你先认入口还是马上往里走？", "store footage",
             [("用小地图认一下这回的起始位置", "y"), ("先朝没看过的房间走一段", "w")]),
        ]),
        _slot(4, "在技能树的确认与分类之间选择", [
            ("passive-or-prep",
             "技能页有准备和被动两栏，有点数时你先翻哪栏？", "footage store",
             [("先翻准备技能，想给下一次多一个主动选择", "b"), ("先看被动，想知道平时自带哪些变化", "g")]),
            ("skill-confirm-dialogue",
             "技能确认框摆出来了，你直接学还是回去看别项？", "footage",
             [("先确定这次就学眼前这个", "q"), ("取消，再看另外两栏有没有更想要的", "y")]),
            ("category-change",
             "想换玩法时，你先翻黑川魔法还是继续原路线？", "footage store",
             [("去看黑川魔法，试试新的一栏", "i"), ("先把手里已经选的方向练完整", "b")]),
        ]),
        _slot(5, "为手头有限的技能点安排用途", [
            ("new-upgrade",
             "明日奈升级多了技能点，你会马上学新技能吗？", "store footage",
             [("现在学一个还没用过的，进去就能试", "i"), ("先攒着，等想学的那项", "b")]),
            ("item-skill-points",
             "拿到能加技能点的游戏道具，你现在用还是先留着？", "store",
             [("先用道具，把眼前想学的补上", "g"), ("先留着，等看清后面的树再动", "b")]),
            ("requirements",
             "树上想学的一项还差前置，你会先补它还是换走另一枝？", "footage",
             [("留在这条，看看还要补什么", "q"), ("先找已有条件能学的那条", "i")]),
        ]),
        _slot(6, "走图期间决定先查当前方向还是整理角色", [
            ("room-centre",
             "在深蓝色方格房间，你先顺着墙边看地图还是往标记走？", "footage",
             [("先对照小地图，把这间房的边界认清楚", "y"), ("直接走到标记附近，看是什么内容", "w")]),
            ("next-maze-or-menu",
             "一座迷宫走完，你想接下一座还是先整理技能？", "store footage",
             [("先进下一座，想换片陌生格局", "w"), ("先调技能，把现在的想法定下来", "b")]),
            ("first-room-interface",
             "刚进蓝色的地下迷宫，状态栏和小地图你先看哪边？", "footage",
             [("小地图，找现在站在哪里", "y"), ("状态栏，看看这次带进来多少资源", "b")]),
        ]),
        _slot(7, "保留或改变阅读与游玩上的偏好", [
            ("switch-text",
             "想换一种语言看明日奈对白，你会留中文还是用日文？", "store jp en",
             [("留中文，让前后剧情读起来顺", "h"), ("用日文，想看看人物名字怎么写", "w")]),
            ("office-lines",
             "霓虹城办公室那段，你先读来人的话还是看窗外？", "footage jp",
             [("先读这段话，弄明白人物想说什么", "s"), ("看看窗子外地下都市的灯", "a")]),
            ("first-vs-next",
             "玩完一个随机迷宫后，你更想重走熟区还是看下一个？", "store",
             [("再走熟区，试试新布局和以前哪里不同", "p"), ("先去没到过的下一处", "w")]),
        ]),
        _slot(8, "在回合和故事切换时决定当下目标", [
            ("first-round-or-status",
             "明日奈进入回合界面，你先看她的状态还是打开能力？", "store footage",
             [("看看当前状态，先认清剩余资源", "b"), ("翻技能栏，想用一种不同的能力", "i")]),
            ("family-dialogue-continue",
             "家里餐馆那段快读完，你会立刻翻下一句吗？", "ramen en",
             [("等一下，想把日常和人物记住", "r"), ("接着翻，想早点看到地下城里发生什么", "s")]),
            ("confirm-or-hold",
             "确认学习前显示了点数成本，你会看哪头再选？", "footage",
             [("先看当前余额，留出以后能用的点", "b"), ("先看新技能说明，确定自己会用", "y")]),
        ]),
        _slot(9, "回想明日奈在家庭场景里最容易记住的东西", [
            ("breakfast-memory",
             "想起家里厨房那段，你最记得早餐还是家具？", "breakfast",
             [("阳菜乃说荷包蛋和炒蛋的日常", "r"), ("灶台和冰箱的普通生活布置", "a")]),
            ("wake-memory",
             "想起明日奈天亮起床，你更记得什么？", "wake",
             [("她还没完全清醒时的说话样子", "r"), ("窗边的光和淡色床铺", "a")]),
            ("counter-memory",
             "回想三号桌拉面的场面，你喜欢里面的哪一层？", "ramen",
             [("母女顺手分工，像过平常一天", "r"), ("暖色灯下那间摆满桌椅的小店", "a")]),
        ]),
        _slot(10, "回想陌生城市的环境和路线给的体验", [
            ("first-cyber-memory",
             "想到 NEO 歌武鬼町，你先记得路灯还是故事转折？", "jp footage",
             [("地下一片冷光和发亮的街牌", "a"), ("明日奈走进不同生活后的变化", "s")]),
            ("random-memory",
             "随机迷宫再次变样时，你更享受哪一点？", "store footage",
             [("不用照记住的顺序走，能找新路", "w"), ("在新布局上重新弄清方向", "p")]),
            ("map-memory",
             "回看蓝色小地图，你最喜欢它帮到哪件事？", "footage",
             [("一眼能找回之前记住的路", "y"), ("能看到自己还想过去的新房间", "w")]),
        ]),
        _slot(11, "回想角色成长与界面信息的吸引力", [
            ("active-memory",
             "明日奈学了更多主动技能，你更在意哪种变化？", "store footage",
             [("同一类型回合终于可以换着玩", "i"), ("总算把看中的一条技能学到了", "g")]),
            ("passive-memory",
             "回想第一次学被动，你注意的是数值还是搭配？", "store footage",
             [("前后数值变化，容易直接比较", "f"), ("它悄悄补上原先没照顾到的点", "b")]),
            ("skill-page-memory",
             "回想技能页的分栏，你觉得最帮自己的是哪块？", "footage",
             [("同类技能排在一起，翻着好找", "y"), ("点上去就能看准这项是不是我想学的", "p")]),
        ]),
        _slot(12, "回想哪些小段让自己愿意继续", [
            ("question-magic-memory",
             "想起明日奈问小珠学什么魔法，你记得什么？", "door",
             [("她进门前已经迫不及待的样子", "r"), ("想知道这句话后面会介绍哪种能力", "w")]),
            ("office-memory",
             "回想办公室窗外的城市灯光，你更想记住哪边？", "footage",
             [("窗外高楼和室内绿植的反差", "a"), ("那场会话里人们各有什么打算", "s")]),
            ("eight-dungeons-memory",
             "如果还要回这款游戏，你更想看新迷宫还是养明日奈？", "store en",
             [("想去一座没有走全的地下迷宫", "w"), ("想把另一条成长路线试完整", "b")]),
        ]),
    ],
    SOURCES,
)]
