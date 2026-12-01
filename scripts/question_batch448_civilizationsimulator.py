"""文明模拟器 Steam Windows 正式版逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CIVILIZATIONSIMULATOR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "Alan Steam 简中 Windows 正式本体",
           "https://store.steampowered.com/app/1887190/Civilization_Simulator/?l=schinese",
           "2023 年 9 月正式单人 Windows 本体。随机文字事件、手动点击或自动播放，金币随演进与胜利增加且可用于内部商店加成。",
           "Steam App 1887190"),
    source("HOME", "Alan 正式简中首页实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1887190/ss_9688f1d6567926163756a33c11532b57d295c6be.1920x1080.jpg?t=1718893208",
           "黑底白字，开始、商店、退出；上方地球、奖杯、橙色金币和对应数字。",
           "简中正式发行图，不推断地球计数唯一含义"),
    source("SHOP", "Alan 正式简中商店实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1887190/ss_587968f441dd8f75d43b415013f25d678eba8da7.1920x1080.jpg?t=1718893208",
           "金鹅每回合多一金，日晷/沙漏/摆钟加速，历法/丝绸之路加经济，论语加道德，陶罐电池加科技，汉谟拉比法典加稳定；商店可滚动。",
           "简中正式发行图，仅游戏金币"),
    source("START", "Alan 正式简中远古开局实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1887190/ss_486200caa05031b3e10843a1931e088ccf1bd2d3.1920x1080.jpg?t=1718893208",
           "左栏起始为空；右边远古时代、回合 0，经济/道德/科技/稳定等数值，播放和单步等图标，右上首页。",
           "简中正式运行画面"),
    source("ANCIENT", "Alan 正式简中远古事件日志实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1887190/ss_9a1cdfac9f1caf2e24b80ff205b115c6455f298a.1920x1080.jpg?t=1718893208",
           "日志示例为观星了解天文、邻部落和解、找到矿区、首领榜样；并列回合与阶段、具体数值及彩色边框。",
           "随机日志实例，题面以看到过的事件为条件"),
    source("LATE", "Alan 正式简中启蒙事件日志实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1887190/ss_aaad168423211e04ed1fcc5be779f229c0d88bde.1920x1080.jpg?t=1718893208",
           "后期日志支持滚动，其中有教育改革、公共基础设施、艺术与工匠、资源枯竭和文明分崩离析的终点；右栏显示启蒙时代和回合。",
           "仅游戏实例，不是历史解释或军事做法"),
]


GROUPS = [
    ("opening", "从页面决定此刻是看加成还是进模拟", [
        ("blackhome", "黑底首页只有三个大按钮，想开始第一局，你会？",
         [("点开始，先亲眼看看远古怎么走", "w"), ("先看商店里都有什么加成", "c")], "HOME"),
        ("zero", "远古开局是第 0 回合，左边还没写事件。你先做什么？",
         [("看一眼右边几项初值", "management_status_review"), ("按单步，先让日志出现一行", "q")], "START"),
        ("backcoins", "回首页看到已经攒下一些橙色金币。你现在去哪？",
         [("看商店，有没有喜欢的加成", "g"), ("直接开一局，不动这些金币", "pace_flexible")], "HOME"),
    ]),
    ("speed", "决定事件播放得快慢", [
        ("manual", "刚进远古，手动和自动都能推进。你怎么试？",
         [("一回合一回合点，读完再动", "p"), ("开自动，一次看几段变化", "w")], "STEAM"),
        ("severalevents", "前几回合的事件已经读过。接下来怎么推进？",
         [("开自动，等这一页再多一些", "pace_flexible"), ("继续单步，顺着每行看变化", "t")], "START"),
        ("busyhistory", "只想大致看一遍这轮文明怎么走，你会？",
         [("自动跑一阵，主要看朝代变化", "w"), ("放慢一点，每次只看当前一条", "p")], "STEAM"),
    ]),
    ("shopchoice", "在加成商店里比较具体项目", [
        ("smallbonus", "商店里金鹅让每回合多一金，日晷让游戏更快。你更想先买哪个？",
         [("先买金鹅，看每回合慢慢攒币", "g"), ("存够日晷，下一轮看得更快", "pace_flexible")], "SHOP"),
        ("calendarsocial", "想用游戏金币换一个加成。历法和《论语》怎么挑？",
         [("选历法，想加一点界面上的经济", "y"), ("选《论语》，想看道德项的变化", "b")], "SHOP"),
        ("techstability", "陶罐电池和汉谟拉比法典都能买。金币只够一个，你挑？",
         [("电池，试试科技开局高一点", "i"), ("法典，想让稳定起点高一点", "y")], "SHOP"),
    ]),
    ("logs", "从已经实装的远古和启蒙日志挑阅读重点", [
        ("astronomy", "远古日志写到部落开始观星。你先看什么？",
         [("读完整条，想知道它发现了什么", "s"), ("对照右边，看科技数有没有动", "f")], "ANCIENT"),
        ("settlement", "日志里提到跟邻近部落和解。你接下来怎么走？",
         [("停一下，看之前是怎么走到这里的", "s"), ("走下一回合，看看又出现什么", "w")], "ANCIENT"),
        ("mineseeing", "远古的日志刚提到发现矿区。你希望先看哪样？",
         [("看下一条会怎么讲，先把故事接下去", "s"), ("记住当前面板值，等下一步好比较", "management_status_review")], "ANCIENT"),
    ]),
    ("compare", "在同一屏的数值和随机事件之间来回看", [
        ("firstlook", "第一条事件出来时，你的视线会往哪？",
         [("先读左边的年份和那一句", "s"), ("先看右边哪几个数字在变", "f")], "ANCIENT"),
        ("twochanges", "远古几回合后，科技和道德读数都变了。你先想弄清什么？",
         [("把左栏按年份读回去，串起发生的事", "s"), ("看不同数字现在差了多少", "management_status_review")], "ANCIENT"),
        ("goldandtrophy", "回合还在跑，顶部有奖杯和金币。你更会去看哪边？",
         [("看金币，算离商店想要的加成还有多远", "c"), ("看奖杯，想知道这轮能不能添一座", "k")], "HOME"),
    ]),
    ("progress", "遇进展或结束时做出实际下一步", [
        ("reform", "启蒙日志出现教育改革。你接下来先做什么？",
         [("再走一回合，看看会接上哪个事件", "w"), ("回看这一段，找改革前有什么变化", "p")], "LATE"),
        ("lastline", "这局最后一条写着文明分崩离析。你接下来怎么做？",
         [("翻一翻前面的记录，看这一轮怎么走到这", "p"), ("回首页准备再开一轮", "i")], "LATE"),
        ("earlytrade", "刚遇到一件贸易事件。这次你准备怎么接着玩？",
         [("停一会看事件写了什么", "s"), ("往后点，看看下一条会不会换个方向", "w")], "STEAM"),
    ]),
    ("restart", "为下一轮决定如何尝试不同的起步", [
        ("noadd", "手头金币还没够你想要的加成。下一轮怎么来？",
         [("按原样开局，先看这轮能跑多远", "k"), ("回商店，先看看已经够用的选项", "p")], "STEAM"),
        ("coinsafter", "一轮结束回到主页，金币够买东西了。先干什么？",
         [("先换一个加成再开，想看区别", "g"), ("先直接开下一轮，看随机事件换成什么", "w")], "STEAM"),
        ("sundialorslow", "已经能买日晷加快播放。你打算怎么用下次的时间？",
         [("买日晷，快速看更多年份", "pace_flexible"), ("按原来的速度，慢慢读事件", "s")], "SHOP"),
    ]),
    ("page", "从界面中选最想核对的一条信息", [
        ("timecolours", "事件框同时有白、绿和黄。你会先往哪儿看？",
         [("按年份把刚出来的几条接着读", "s"), ("先看有颜色的一条写了什么", "a")], "ANCIENT"),
        ("pricecolumn", "商店可往下滚。想挑新项目，你会先看什么？",
         [("滚下去看更下面还有哪些名字", "c"), ("先在当前这页把项目效果弄清", "p")], "SHOP"),
        ("periodshift", "右栏从熟悉的时代换成另一段。你先想了解什么？",
         [("看右边的阶段名和回合数", "management_status_review"), ("看左边前后两条事件的内容", "s")], "LATE"),
    ]),
    ("rememberwood", "回想远古的具体几类片段", [
        ("firstminer", "回想部落找到矿区那条记录，你记得什么？",
         [("文字里多了一处能想象的地方", "w"), ("原来每前进一步会给这么具体的一条事件", "f")], "ANCIENT"),
        ("leaderline", "回想部落首领给大家做榜样那条记录，什么更有意思？",
         [("一句话就能想到一个具体的人", "r"), ("过了这么多年，部落里开始出现新风气", "s")], "ANCIENT"),
        ("firstblank", "想起远古第 0 回合，你最记得什么？",
         [("黑底，左边还完全没有年份", "a"), ("每一项数据已经有各自的初值", "p")], "START"),
    ]),
    ("rememberlate", "回想时间轴上能留住的故事", [
        ("roads", "启蒙日志里有修港口、道路的事件。你更记得什么？",
         [("一行字背后能想到城镇设施变多了", "y"), ("同一段还有几件想从头读的事", "s")], "LATE"),
        ("arts", "记录说王宫和教堂让艺术与工匠更兴盛。你印象更深的是？",
         [("这个世界的工匠终于在日志里有了位置", "r"), ("读着几行字能想象那个时代的样子", "a")], "LATE"),
        ("years", "回想随机事件一件接一件出现，什么最吸引你？",
         [("故事会提到没想到的文明变化", "s"), ("一本正经的日志转眼出现意料外的情况", "f")], "STEAM"),
    ]),
    ("rememberup", "回想虚构商店里对进度最有感的东西", [
        ("goose", "第一次换到金鹅加成时，你更留意什么？",
         [("之后每回合多出来的那一金", "g"), ("之前看过的加成图标终于买得到", "c")], "SHOP"),
        ("calendar", "回想买历法前，你最喜欢哪种比较？",
         [("哪项内容跟历法放在一起最有意思", "i"), ("它会具体把哪项数值加一点", "b")], "SHOP"),
        ("newlist", "回想第一次点进金币商店，哪个细节最吸引你？",
         [("能认出《论语》、法典这些名字", "s"), ("看到列表还可以往下翻", "c")], "SHOP"),
    ]),
    ("rememberpace", "回顾怎样玩一轮最舒服", [
        ("longlist", "回想一次开自动，你觉得好玩在哪？",
         [("没怎么动手也看见年份往前走", "h"), ("一眨眼日志就攒出一整段故事", "s")], "STEAM"),
        ("markyear", "回想手动点出一行新事件时，你记得什么？",
         [("按一下才多一条，读起来有余裕", "pace_flexible"), ("下一行终于揭开结果", "w")], "ANCIENT"),
        ("homeagain", "回首页看到金币和奖杯并排，什么更想再玩？",
         [("等这次文明能拿到一座奖杯", "k"), ("靠刚增加的金币试下一种加成", "i")], "HOME"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CIVILIZATIONSIMULATORS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CIVILIZATIONSIMULATOR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅 Steam App 1887190。不同颜色的事件框只作可见呈现，不推断含义；随机事件不可指定，不将题面说成影响特定事件结果，不混其他历史游戏或同名网页。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="civilizationsimulatorsteam", title="文明模拟器", game_ids=["steam-1887190"],
    scope="Alan 的 Windows 原生正式单人文字模拟器。只使用开始页、商店加成、随机事件、远古/启蒙时间轴、点击和自动播放。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "所有时代、事件和商店名称均取自正式简中截图。题目只讨论玩这款模拟器时读日志、设节奏、选商店项目的个人体验。",
        "遇后期事件的一组也能换到远古、首次进游戏或商店场景。",
    ],
    modes=[dict(id='default', label="文明模拟器 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
