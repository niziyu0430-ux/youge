from question_authoring import SIGNALS, pack


PREFIX = "KSEA"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中正式本体", "https://store.steampowered.com/app/1209410/?l=schinese", "official_store", "本体中文名、Windows、贸易、钓鱼、随机海图和故事。", "不混同日本名称相似作品或购买捆绑中的原声。"),
    reference("BUILD", "SteamDB Windows public", "https://steamdb.info/app/1209410/depots/", "community_reference", "正式分发 build 7677098。", "仅版本核对。"),
    reference("T17", "Team17 正式本体介绍", "https://www.team17.com/games/king-of-seas", "official_documentation", "港口产销、宝藏地图、故事、遭遇和地图差别。", "只用经济菜单和美术，不涉及海战。"),
    reference("NEWS", "Team17 Steam 已发布更新", "https://steamcommunity.com/app/1209410/allnews/", "official_documentation", "指南针图标、换船舱容提示、港口和鱼、Steam 鼠标、鲸和海洋外观。", "取发布完成的更新。"),
    reference("PCG", "PC Gamer 2021 Windows 实玩", "https://www.pcgamer.com/king-of-seas-review/", "firsthand_gameplay", "货物、差价、海面小物件、钓鱼、制图师、程序海图。", "仅使用直接观察到的虚构 UI 与非暴力活动。"),
    reference("TS", "TheSixthAxis 正式版首发实玩", "https://www.thesixthaxis.com/2021/06/02/king-of-seas-review/", "firsthand_gameplay", "地图分区找制图师购买、主线后开放钓鱼。", "只用于与 PC 互证的玩法，不推定其他平台设置。"),
    reference("WP", "Worthplaying Windows 本体实玩", "https://www.worthplaying.com/article/2021/7/6/reviews/127096-pc-review-king-of-seas/", "firsthand_gameplay", "港口木匠菜单、船型、零件、地图、商贸和鱼。", "只引用游戏内菜单。"),
    reference("ROUND", "Roundtable Co-Op 正式版实玩", "https://roundtablecoop.com/reviews/king-of-seas-review-battling-pirates-and-building-a-legend/", "firsthand_gameplay", "两位主角 Marylou 和 Luky、序章、图像、鼠标转镜头。", "只用叙事和游戏视觉。"),
    reference("APC", "APC 2021 PC 游戏海图截图", "https://kodachi.cloud/downloads/installers/press/APC-Magazine--496-August-2021-Australia.pdf#page=109", "firsthand_gameplay", "海图、宝藏图分页、首都港口和兴趣点图例。", "只用实机图中 UI，不引用文章其他内容。"),
]


SLOTS = [
    ("开新档的角色和方向", "分别问角色出场、对话兴趣和初期开图。", [
        ("新档可选 Marylou 或 Luky。你更想从谁的角度看序章？", "ROUND T17",
         [("选姐姐 Marylou，想用她的身份走这段", "r"), ("选弟弟 Luky，好奇他的开场对白", "s")]),
        ("刚进入陌生的海域，剧情还没催你。你想先留意哪个地方？", "STORE T17 PCG",
         [("船边还没认过的岛，先去看一眼", "w"), ("跟着目前的任务提示，先找第一个港", "q")]),
        ("从开场来到游戏海面，能稍微调一下镜头。你会怎么开始？", "NEWS ROUND STORE",
         [("先拨镜头看看岛和目标在什么样的地方", "a"), ("沿初始的任务标志先往下走", "q")]),
    ]),
    ("海图填哪一格", "在游戏的制图师付费图块、地图标识与体验中选择。", [
        ("制图师能卖这个区块的海图，你还攒着给船的钱。先买这块吗？", "PCG TS",
         [("买图，想知道这片有哪些港口", "p"), ("先把钱留给船，遇到新岛再看看", "y")]),
        ("海图上刚能看到首都港和一个兴趣点。你会先追哪一个标？", "APC STORE",
         [("看看兴趣点是什么", "w"), ("先去港口，对上任务和补给界面", "q")]),
        ("指南针显示附近有港口，但大地图还有没买的区域。你先做什么？", "NEWS PCG TS",
         [("跟着指针靠港，先见见新的地方", "w"), ("找制图师，想先把海图看完整些", "c")]),
    ]),
    ("货舱和港口", "真实经营但使用虚构城镇市场的原始选择。", [
        ("港口有本地特产，货舱也还有空。你打算用这格装什么？", "STORE T17 PCG",
         [("装这港便宜的货，带到另一个镇卖", "y"), ("先留空，想装后面遇到的东西", "c")]),
        ("两个港口的出货不同。知道这边的货下站更值钱，你要多跑一趟吗？", "STORE T17 PCG",
         [("多跑一段，把货送到更缺它的港", "y"), ("在现在的港口清货，马上去做别的", "q")]),
        ("快该换船了，港口市场还能卖掉占舱的几件货。你现在怎么做？", "NEWS STORE WP",
         [("先在这里腾出货舱再换", "y"), ("继续用老船装着，等找到想去的港再卖", "g")]),
    ]),
    ("到港先做哪件", "选择木匠页面、外观与船型流程。", [
        ("到了有木匠的港口，船上有几个刚得的部件。你现在怎么选？", "WP T17",
         [("挑个换上去，看看船变了哪里", "b"), ("留着部件，先继续用熟悉的船", "r")]),
        ("现在的船用得顺，换船页面也有没试过的船型。你会换吗？", "WP NEWS",
         [("换过去看一下新船的表现", "i"), ("保留旧船，继续完善它的配置", "g")]),
        ("想第一次开另一艘船，游戏提醒新货舱装不下旧货。你怎么办？", "NEWS STORE",
         [("清一批货，想先开新船试试", "i"), ("回到老船继续用，等货少一点再换", "y")]),
    ]),
    ("路上临时想停一停", "使用本体当前可见的鱼点、船外奇景和时间选项。", [
        ("已经学会钓鱼，指南针上有个鱼点，任务也快到了。你会停吗？", "NEWS STORE TS",
         [("停下来试试，想添一种鱼", "c"), ("直去任务地点，别把这段拖长", "q")]),
        ("开过一片水域，遇上更新后加的鲸。你会多看一会儿吗？", "NEWS ROUND",
         [("调镜头，看它在海面旁经过", "a"), ("让船接着走，把时间给下一个岛", "w")]),
        ("新一趟刚离开港，前面有漂浮的箱子。你接下来往哪儿？", "PCG WP",
         [("绕一点，把眼前的箱子捡起来", "c"), ("沿海图的目标走，等下个地方再停", "q")]),
    ]),
    ("宝藏地图该不该现在追", "有证据的 UI 与线索，平衡推理、日程和路上发现。", [
        ("船上多了一张宝藏图，和主线目的地不是一个方向。你怎么走？", "APC T17 STORE",
         [("先开宝藏图，对一对画面上的形状", "p"), ("把图留着，先去原定的地方", "q")]),
        ("海图上的一个位置看起来像宝藏图画的地方。你是否立刻拐过去？", "APC T17",
         [("去看看自己猜的地方对不对", "i"), ("现在先比另一个轮廓，确认后再去", "p")]),
        ("到新开的港，货舱里既有待出售的东西，也有一张没读的图。你先处理哪样？", "APC STORE",
         [("进市场，先把这趟货卖了", "y"), ("展开宝藏图，看看下次往哪走", "p")]),
    ]),
    ("从港口的普通日子出发", "用剧情旁边的自然选择问不同角色和故事。", [
        ("港口刚有一个支线标记，主线也还在。你想先看哪一条？", "STORE T17 APC",
         [("看看港口居民要托你做什么", "o"), ("先接家里发生的那条主线", "s")]),
        ("离开上一个港后，海图等着开。你愿意把当前时间分给哪件事？", "NEWS STORE PCG",
         [("进另一个港看市场与它的介绍", "b"), ("沿着自己有印象的岛再走一段", "w")]),
        ("道具栏有个新部件，友好的海上景物也正从旁边经过。你先看哪边？", "NEWS WP ROUND",
         [("先让镜头过去，看那段游戏画面", "a"), ("回港后先打开木匠页看看新部件", "b")]),
    ]),
    ("新手先弄懂什么", "从不同已出现的界面习得游戏方式。", [
        ("已经熟悉主线提示，指南针刚多了鱼和港的图标。你先试哪个？", "NEWS STORE TS",
         [("跟鱼标过去，亲自试一遍钓点", "t"), ("先沿码头标，认清还可以访问哪些港", "w")]),
        ("先前买的一块海图刚打开。你准备从哪个页面确认下一站？", "PCG TS APC",
         [("照大地图，把兴趣点和港的位置对好", "p"), ("切回海面，沿标记走一小段认路", "t")]),
        ("经过的几个码头已经认得出，手头也还有调整菜单的空。你先做啥？", "NEWS ROUND STORE",
         [("试试鼠标转视角，看看哪个角度更舒服", "t"), ("停在现在的视角，先读这一站的介绍", "s")]),
    ]),
    ("开场记得什么", "回忆同一游戏身份、风格和离开家后的故事，而不提实际伤害。", [
        ("想到开场选的那个人，你最记得什么？", "ROUND STORE",
         [("Marylou 和 Luky 两个名字里的选择", "r"), ("离开原来的身份、到陌生港口的变化", "s")]),
        ("想起还没熟悉海图的那几站，最像自己会再玩的是什么？", "STORE PCG",
         [("第一次去听港口人物说话", "o"), ("看着迷雾挡住大地图，还想再开一块", "w")]),
        ("第一次把画面转向另一侧，哪样更让你有印象？", "ROUND NEWS",
         [("船和手绘海面的比例", "a"), ("意外看到了目标没有指向的岛", "w")]),
    ]),
    ("船和画面留下什么", "用可见图标、颜色、船型与进度回顾。", [
        ("这一路换过船或部件。哪种变化当时更有感觉？", "WP T17 NEWS",
         [("在木匠页慢慢看见自己安排的结果", "b"), ("从岸边回到海面才看出船的样子变了", "a")]),
        ("回想海面上的第一次新遭遇，你记得更清楚的是哪类？", "NEWS PCG",
         [("新加的鲸从画面经过的那一幕", "a"), ("路过过一只箱子，拐过去才知道有什么", "c")]),
        ("这趟海上游玩过去了，第一眼想到哪类画面？", "ROUND APC STORE",
         [("纸面地图上慢慢出现的港口和地标", "p"), ("船后面拖着一道白线驶过海面", "a")]),
    ]),
    ("把东西带回哪里", "比较收集、任务、和经营体会。", [
        ("真找到了某张藏宝图的位置。回想这趟，最想留住哪个瞬间？", "APC T17 STORE",
         [("刚把图的形状和海上的地势对上", "p"), ("后来把找到的东西放进船的货舱", "c")]),
        ("第一次发现港和港的价格不一样后，你更记得哪种满足？", "T17 STORE PCG",
         [("有一趟买卖，刚好用上两港的差价", "y"), ("为了去下一个港，看到了本来不会来的地方", "w")]),
        ("钓过一阵子再回港时，你更期待什么？", "STORE PCG WP",
         [("再发现一类没见过的鱼", "c"), ("坐一会儿，看着船旁的水面变安静", "h")]),
    ]),
    ("想再多跑一趟", "按本体进度、虚构港口经济和风格选实际重玩理由。", [
        ("如果再打开《海上霸主》的海图，你想重玩哪一段？", "T17 STORE APC",
         [("把没读懂那张宝藏图再比一遍", "p"), ("再开一块以前没怎么经过的海域", "w")]),
        ("想起后来认识的港口，哪种会让你愿意特意回来？", "STORE PCG WP",
         [("回商铺看看还缺不缺当初那种货", "y"), ("去看看熟悉的人和港口的颜色", "r")]),
        ("下次再开游戏，你更想找回哪个玩起来的节奏？", "STORE T17 ROUND",
         [("换位主角，从头看一遍家里的故事", "s"), ("中途找到一个鱼点就停下待一会儿", "h")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "这些题只反映游戏内探索、收藏、经营和人物偏好。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.king-of-seas", "海上霸主", ["steam-1209410"],
    "3DClouds、Team17 的 Steam 1209410 Windows 正式作品。本体故事、海图、虚构港口商铺、船型、鱼类和已发布的海洋奇观。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2021-05-25 发售，公开 Windows build 7677098（2021-11-18）。正式简中界面与字幕。",
           "海怪更新的无害景物可出现于换题，钓鱼需要在本体剧情进展后实际开启。无需购买原声或其他内容。",
           "仅写虚构地图、船体菜单、货舱、道具标记、角色和美术，不使用实际暴力、偷抢、武器或现实航行规则。",),
)]
