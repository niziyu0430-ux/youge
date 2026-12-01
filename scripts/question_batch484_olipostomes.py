"""奥利珀斯的禁书 Steam 4466090 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("OLIPOSTOMES484_" + key, name, url, 'official_product', note,
                 "Konjikineko / Kagura Games《奥利珀斯的禁书》Steam Windows 基础游戏，2026-08-06/07 正式发售；英文 The Forbidden Tomes of Olipos。 题目只取本体的芙拉村、图书馆、角色对话、探索、装备与资源操作，所有情境用普通幻想 RPG 玩法。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("store", "Steam 正式简中本体",
            "https://store.steampowered.com/app/4466090/The_Forbidden_Tomes_of_Olipos/?l=schinese",
            "王都格兰赛利亚、芙拉村、寻找书与守护灵；装备可捡取、购买、徽章交换、用地图材料制作。"),
    _source("pub", "Kagura Games 同版产品说明",
            "https://www.kaguragames.com/product/the-forbidden-tomes-of-olipos/",
            "同一 PC 版发行身份、格兰赛利亚皇家图书馆整修、罗米娜随回乡差事去芙拉村、卡特蕾雅提供支持，以及装备成长。"),
    _source("video", "Steam 实机宣传片",
            "https://video.akamai.steamstatic.com/store_trailers/4466090/1779810444/6c840bb9c20a15d8ec13910ea91f828b41ad8509/1785031972/hls_264_master.m3u8?t=1785032681",
            "约 0:09 皇家图书馆与卡特蕾雅，0:19 村书库，0:24 木地板室内，0:48 山路，0:51 Moffie 交予品质为 SR 的戒指。"),
    _source("review", "Steam 本体实际玩家流程记录",
            "https://steamcommunity.com/profiles/76561199557837099/recommended/4466090",
            "仅用于角色在村书库、地图能见的幻想怪物、可继续走旁边的路及实际材料掉落。"),
    _source("皇家图书馆", "Kagura Games 正式 PC 截图 · 皇家图书馆",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4466090/8d8bec1c76589587166dbb99ae1a8235d1e4dcf9/ss_8d8bec1c76589587166dbb99ae1a8235d1e4dcf9.1920x1080.jpg?t=1786086458",
            "卡特蕾雅立绘，柜台、成排书架和格砖地板；罗米娜的同事话题。"),
    _source("书库两名守护灵", "Kagura Games 正式 PC 截图 · 书库两名守护灵",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4466090/3fa7571ed0820e318e97dde073fdc72c83740de9/ss_3fa7571ed0820e318e97dde073fdc72c83740de9.1920x1080.jpg?t=1786086458",
            "两名守护灵同处红毯与一排排书架之间，萨哈尔说她们会被误认为魔族。"),
    _source("洞内状态栏", "Kagura Games 正式 PC 截图 · 洞内状态栏",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4466090/632f485c93a72e788eb0dc7050fb404ec048298a/ss_632f485c93a72e788eb0dc7050fb404ec048298a.1920x1080.jpg?t=1786086458",
            "洞内幻想昆虫，罗米娜底部面板显示 HP、MP、TP 三条数值。"),
    _source("行商莫特尔", "Kagura Games 正式 PC 截图 · 行商莫特尔",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4466090/eeb9b248341d3d4f47e5ad0b2301fe6dcf2ba260/ss_eeb9b248341d3d4f47e5ad0b2301fe6dcf2ba260.1920x1080.jpg?t=1786086458",
            "行商莫特尔、帐篷、山道、蓝色石台和芙拉一带的草地。此图明示行商对话，不将石台当作未核实的功能按钮。"),
    _source("萨哈尔自报姓名", "Kagura Games 正式 PC 截图 · 萨哈尔自报姓名",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4466090/9eab62c410dc45fcbc3077dfbbe6f8f096db5bd9/ss_9eab62c410dc45fcbc3077dfbbe6f8f096db5bd9.1920x1080.jpg?t=1786086458",
            "文字框中的声音主人报名字，角色站在书库和翻开的书前。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["OLIPOSTOMES484_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': " 题目只取本体的芙拉村、图书馆、角色对话、探索、装备与资源操作，所有情境用普通幻想 RPG 玩法。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "olipostomes484", "奥利珀斯的禁书", ["steam-4466090"],
    "Konjikineko / Kagura Games《奥利珀斯的禁书》Steam Windows 基础游戏，2026-08-06/07 正式发售；英文 The Forbidden Tomes of Olipos。",
    [
        _slot(1, "芙拉村开场", [
            ("newtown",
             "回芙拉村接整理藏书的活，你先跟对话，还是认认路？", "store",
             [("先把委托对话接完", "q"), ("到处走走，认认村路", "w")]),
            ("libraryopen",
             "皇家图书馆里，你先看卡特蕾雅，还是看柜台后面？", "皇家图书馆",
             [("先看同事的反应", "r"), ("看看书架和桌上摆设", "a")]),
            ("oldhome",
             "听罗米娜提到小时候住芙拉村，你会停一下，还是继续读？", "pub",
             [("想想她为什么愿意回来", "r"), ("接着看她要做什么", "w")]),
        ]),
        _slot(2, "见到书里的人", [
            ("two",
             "两位守护灵在书库现身，你先看书，还是看她们说话？", "书库两名守护灵",
             [("注意打开的禁书", "p"), ("读她们接下来的话", "r")]),
            ("zahalname",
             "萨哈尔报名字时，你先认清立绘，还是接着读下一句？", "萨哈尔自报姓名",
             [("把立绘和名字对上", "r"), ("先看她要讲什么", "s")]),
            ("stage",
             "书库闪过一道光，你先看光落在哪，还是盯着罗米娜？", "video",
             [("留意光从书架哪边来", "a"), ("留心罗米娜的反应", "r")]),
        ]),
        _slot(3, "怎么补装备", [
            ("buyone",
             "装备能买也能找到。还缺一件，你先买还是先找？", "store",
             [("先买来把空缺填上", "q"), ("出门看看能捡到什么", "w")]),
            ("badgeone",
             "徽章够换一件装备，你现在换，还是再攒一阵？", "store",
             [("先换能用的那件", "f"), ("留徽章等别的装备", "t")]),
            ("craftone",
             "手头凑齐一套制作材料，你先做一件，还是留着比较？", "store",
             [("先做出一件能用的", "b"), ("等找到别的选择再定", "t")]),
        ]),
        _slot(4, "遇见新路怎么走", [
            ("grass",
             "山路拐角有草地和岔口。你先搜材料，还是过岔口？", "video",
             [("先在这块草地找材料", "c"), ("先看岔口通到哪儿", "w")]),
            ("merchantfirst",
             "看到莫特尔的帐篷，你先去搭话，还是沿土路走？", "行商莫特尔",
             [("先去找行商莫特尔", "o"), ("沿土路走一段看看", "w")]),
            ("stone",
             "帐篷旁蓝色石台很显眼，你先走近看看，还是找莫特尔？", "行商莫特尔",
             [("先走过去看看石台", "w"), ("先让莫特尔把话说完", "r")]),
        ]),
        _slot(5, "洞里怎么分配注意力", [
            ("meter",
             "洞里遇到飞虫，罗米娜面板亮起。你先看 HP 还是 MP？", "洞内状态栏",
             [("先看还剩多少生命值", "t"), ("先看够不够用魔力", "y")]),
            ("visible",
             "地图上先看见了幻想怪物，你会靠近，还是顺旁边走？", "review",
             [("看看这一回是什么敌人", "w"), ("走旁边，先找前面的去路", "q")]),
            ("loot",
             "这片走过后还有材料没找齐，你会再转一圈吗？", "store",
             [("等等，再把附近转一圈", "c"), ("留着以后，先往前走", "w")]),
        ]),
        _slot(6, "两种成长都能做时", [
            ("skill",
             "罗米娜逐渐恢复，你先看新法术，还是先理装备？", "pub",
             [("看看新法术可以怎么选", "y"), ("先把旧装备一套套比较", "b")]),
            ("howget",
             "想换一件装备，你先整理材料，还是留神有没有徽章？", "store",
             [("先看材料能做哪一件", "b"), ("先记下徽章能换什么", "c")]),
            ("ringnotice",
             "收到 SR 戒指，你先看装备，还是把对话接完？", "video",
             [("先看看拿到了什么", "c"), ("先把这段话接着读", "o")]),
        ]),
        _slot(7, "把一晚留给谁", [
            ("twofates",
             "卡特蕾雅来帮忙，你先听同事怎么说，还是先出发？", "pub",
             [("先听这位老同事怎么想", "o"), ("先把自己的路线往前推", "q")]),
            ("names",
             "奥利珀斯和萨哈尔同场时，你先记名字，还是听她们怎么解释？", "书库两名守护灵",
             [("先把两位的名字分清", "t"), ("先听她们怎么说自己", "p")]),
            ("inner",
             "来到村里有木地板的屋子，你先看看摆设，还是接着读？", "video",
             [("先看屋子的陈设", "a"), ("继续看罗米娜的谈话", "s")]),
        ]),
        _slot(8, "下一段怎么接", [
            ("stair",
             "书库镜头里有一排书架和楼梯，你先看哪边？", "萨哈尔自报姓名",
             [("先看书架和摊开的书", "p"), ("顺着楼梯看去", "w")]),
            ("outside",
             "整理完村书库，你想先在村里再走走，还是继续找禁书？", "store",
             [("熟悉一下芙拉村", "h"), ("接着去看禁书线索", "s")]),
            ("badgeplan",
             "徽章还差一点，你先回走过的区域找，还是接着往前？", "store",
             [("先回头找漏下的徽章", "c"), ("往新地方走，边走边攒", "w")]),
        ]),
        _slot(9, "回想事情怎么开始", [
            ("prologue",
             "这趟旅程最让你记住的是临时差事，还是书中两位来客？", "pub",
             [("因为修馆临时回芙拉村", "s"), ("两个守护灵从书中出来", "w")]),
            ("smallfirst",
             "回想序章，你更熟悉王都的书架，还是山区村子的路？", "video",
             [("皇家图书馆的柜台和书架", "a"), ("芙拉村周围的草地和山路", "w")]),
            ("moment",
             "禁书翻开那一刻，你更记得格砖地面，还是现身的人？", "书库两名守护灵",
             [("地板和书库的空间样子", "a"), ("两位守护灵忽然站在眼前", "r")]),
        ]),
        _slot(10, "回想角色为什么让你跟", [
            ("team",
             "罗米娜和卡特蕾雅相处，最打动你的是友情还是两人谈的事？", "pub",
             [("她得知消息就来帮忙", "o"), ("两人作为同事谈起的事情", "s")]),
            ("merchantstyle",
             "莫特尔叫住罗米娜，你更记得他的招呼，还是帐篷前的样子？", "行商莫特尔",
             [("他喊出罗米娜名字的语气", "r"), ("背包、帐篷和山路的画面", "a")]),
            ("guardinclination",
             "回想萨哈尔首次报名字，你更记得她的神态，还是她的身份？", "萨哈尔自报姓名",
             [("她说话时的表情", "r"), ("书里出来的守护灵身份", "s")]),
        ]),
        _slot(11, "回想成长最有感觉的时刻", [
            ("growthhow",
             "罗米娜逐渐恢复实力，你更喜欢换新装备，还是见她学回法术？", "store",
             [("新装备换上后能看出变化", "b"), ("感觉魔力一点点回来", "g")]),
            ("firstgift",
             "想起那枚 SR 戒指，你更记得道具，还是送戒指的人？", "video",
             [("想起那一枚戒指", "c"), ("想起送来戒指的角色", "r")]),
            ("lookdown",
             "回想洞里的人物状态，你会关注最后剩多少，还是一路的变化？", "洞内状态栏",
             [("记得结束时剩下的数值", "f"), ("在意数值怎么一点点变", "y")]),
        ]),
        _slot(12, "回想下一次还做什么", [
            ("rewardnext",
             "同样一段山路再走，你更想补材料，还是看看错过的地方？", "review",
             [("把能拿的材料补齐", "c"), ("找这回没走的方向", "w")]),
            ("worldclue",
             "回想禁书事件，你更想理清守护灵身份，还是多听她们一路的对话？", "store",
             [("弄明白守护灵究竟是什么", "p"), ("跟着她们看剩下的故事", "r")]),
            ("endingwant",
             "想到旅程最后，你更在意罗米娜找到了答案，还是重新强大起来？", "pub",
             [("这趟追书终于有了答案", "s"), ("能看出她一点点变强", "g")]),
        ]),
    ],
    SOURCES,
)]
