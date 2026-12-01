from question_authoring import SIGNALS, pack


PREFIX = "RENTPOLY499"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "正式 Steam 简中本体、功能和画面", "https://store.steampowered.com/app/4236430/RentPoly/?l=schinese", "official_store", "Windows 发行、可选地图角色、配方、工具、蓝图、建造和骰子、商店及棋盘实际 UI", "不把外测或玩法标签当作实装证明"),
    reference("FINAL", "Sunpeak Games 1.0.36 公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847920302243068", "official_documentation", "正式版及用品、术语的语言维护", "不从修复列表创造功能"),
    reference("DISPLAY", "Sunpeak Games 界面 1.0.33 更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1843481262703197", "official_documentation", "日历、面板显示、累计租金、总租金/租户、地产基础值与倍数、商店刷新和结果界面", "不使用为了溢值调整的后期数值"),
    reference("CROWN", "1.0.28 冠章与结果面板", "https://steamdb.info/patchnotes/25244983/", "official_documentation", "获胜道具在图鉴加冠、设置可在商店显示、结果含种子与重掷", "开发者文字由 SteamDB 同步"),
    reference("ADJUST", "Sunpeak Games 1.0.34 工具说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1844115010493112", "official_documentation", "游戏工具触发动画、消耗食物和工具副本的规则", "不借旧版故障或无穷组合设计题目"),
    reference("PLAY", "正式 Windows 发布后实际操作", "https://www.youtube.com/watch?v=5rhBq2PIwaM", "firsthand_gameplay", "开局选择投骰、城市及商店 UI 实况", "截图中的超前局不作为前期要求"),
    reference("BUILD", "1.0.36 默认公开 Windows 分支", "https://steamdb.info/app/4236430/depots/", "community_reference", "当前 Build 26349895", "不把内容和翻译混到备用分支"),
]


SLOTS = [
    ("新一轮第一站", "开局小城、地形和职业", [
        ("开一局时可以挑地图。你先选哪一种？", "STORE PLAY",
         [("用一眼能看懂的小城棋盘", "q"), ("换一张路形和以前不一样的地图", "w")]),
        ("选角色能先看各自描述。这轮你会怎么选？", "STORE PLAY",
         [("用熟悉的角色把基础走顺", "t"), ("试一位能力没见过的人", "i")]),
        ("新游戏能填种子或直接随机开局。你这次想要哪边？", "STORE CROWN PLAY",
         [("用一串已经想再玩的种子", "t"), ("随机生成下一盘", "w")]),
    ]),
    ("骰子出来之后", "前期骰面、重投与地图", [
        ("第一次投到的点数可以用，也能花一次重掷。你怎么做？", "STORE PLAY",
         [("就用这次点数往前走", "f"), ("为想停的格重掷试试", "k")]),
        ("这回离想去的格差一点。界面还留着重掷机会，你先看什么？", "STORE PLAY",
         [("先看棋子能停在哪里", "q"), ("先想值不值得用这次重掷", "y")]),
        ("本轮走完之前，棋盘还能开租金面板，也能接着投。你先做什么？", "STORE DISPLAY",
         [("看一眼各格现在的表现", "y"), ("继续投，先把这一回合走了", "g")]),
    ]),
    ("蓝图要摆哪里", "基本买入、建造和场上空位", [
        ("手中有蓝图，棋盘有好几格空着。你先怎么选地点？", "STORE PLAY",
         [("填一个现在看上去空得明显的格子", "q"), ("找可以接已有房产效果的地方", "b")]),
        ("商店里一张蓝图跟已有房子搭得上，另一张没见过。你先买哪张？", "STORE PLAY",
         [("选能接现有条件的那张", "b"), ("选新图看看下一轮会成什么", "i")]),
        ("可以让一格空着，也能用手里的房产蓝图。你怎么决定？", "STORE PLAY",
         [("先建起来，看看这格会怎样", "g"), ("留空等想要的那张蓝图", "y")]),
    ]),
    ("商店这回只带走一件", "货架、刷新和道具房产", [
        ("金币只够选一样，柜台有工具和蓝图。你这轮先带走哪个？", "STORE DISPLAY PLAY",
         [("工具，给盘面添一种效果", "b"), ("蓝图，多一个能造的房子", "g")]),
        ("货架上的东西都能用，也能付一次刷新。你怎么下单？", "STORE DISPLAY",
         [("先买眼前有用的", "q"), ("刷新，看看还有没有更合适的", "i")]),
        ("进到这一轮的商店，你先从哪边看起？", "STORE DISPLAY",
         [("房产蓝图那一排", "b"), ("下面可选的工具", "c")]),
    ]),
    ("食物格与道具格", "游戏休闲配方和组合效率", [
        ("盘面下面食物格快满了，手里已经有能吃的。你怎么安排？", "STORE ADJUST",
         [("看现在有没有合适时机用一份", "q"), ("先留着，等接得上的效果", "y")]),
        ("商店有吃的，也有搭效果的工具。你今天已经带着一件房产蓝图，先补什么？", "STORE ADJUST",
         [("试试用食物改变这轮", "i"), ("挑工具和现有蓝图搭一搭", "b")]),
        ("道具栏换了新东西，下面也有还没用过的食物。先读哪边的说明？", "STORE ADJUST",
         [("看看工具怎么触发", "p"), ("看看这份食物会带来什么", "i")]),
    ]),
    ("这一季板子上显示什么", "切换租金、日历和住户信息", [
        ("小城棋盘上能开租金和住户显示。你看增长时偏向先看哪一个？", "DISPLAY",
         [("看各格累计租金", "y"), ("看哪格本季带来更多住户", "o")]),
        ("季节要换了。你先看日历，还是继续看地图上的收益数字？", "DISPLAY STORE",
         [("开日历，确认下一步的时间", "y"), ("看看棋盘上哪格收益变了", "p")]),
        ("数字把地图占得挺满。下一个回合前，你会怎么设面板？", "DISPLAY",
         [("关掉几层数字，看清盘面", "a"), ("留着租金和住户一起比较", "y")]),
    ]),
    ("拆掉一格会留下什么", "盘面取舍和旧设施位置", [
        ("旧房子占着想换的格。你目前能拆，也能先留着。你怎么选？", "STORE PLAY",
         [("拆掉旧的，把新蓝图放这里", "i"), ("保留旧的，别打乱现有收益", "y")]),
        ("棋盘只准备动一次。你是换掉一个表现普通的旧格，还是动没建过的那格？", "STORE PLAY",
         [("腾一个以前用过的格子", "i"), ("先利用仍空着的地方", "g")]),
        ("房产就差几个格才能和手里的工具配上。你现在往哪边试？", "STORE DISPLAY",
         [("重新安排附近的房子", "b"), ("先换一个可配的工具看看", "i")]),
    ]),
    ("马上要结这一季了", "看阶段目标、结算等操作", [
        ("眼前离租金目标还有一小截，能再走一回合。你先做什么？", "STORE PLAY DISPLAY",
         [("先找哪格和目标还差多少", "y"), ("直接按现在手上的组合走一轮", "f")]),
        ("商店里的胜利小皇冠可以显示。决定买之前你会怎么看？", "CROWN",
         [("开着，想看哪件以前赢过", "c"), ("关掉，按本局情况自己挑", "r")]),
        ("打完一局，结算里有种子、重掷和食物记录。你先看什么？", "CROWN DISPLAY",
         [("看看这局里多少次重掷", "y"), ("先记下种子，哪天用它再开", "t")]),
    ]),
    ("第一张小盘面", "回顾界面与骰子影响", [
        ("刚玩小城那会儿，什么让你认出这是《RentPoly》？", "STORE DISPLAY PLAY",
         [("骰子走一圈，旁边房子渐渐多起来", "b"), ("每格上能直接看见租金变化", "f")]),
        ("第一次选建设人物和地图的组合，哪一边最让你有印象？", "STORE PLAY",
         [("角色能力能让不同东西好用", "r"), ("盘面长得不一样，走起来也不同", "w")]),
        ("第一次重掷改变停在哪格后，你更记得什么？", "STORE PLAY",
         [("停到原本去不了的格子那一下", "f"), ("有机会自己决定要不要冒一次险", "i")]),
    ]),
    ("配成一套后", "实际组合和数字回声", [
        ("第一组房产和工具起了连携，你更喜欢什么？", "STORE ADJUST",
         [("以前普通的两样东西接上了", "b"), ("棋盘上的收入跳了起来", "f")]),
        ("吃过一份能改变局面的游戏食物后，你更记得什么？", "STORE PLAY ADJUST",
         [("它居然能接出这种效果", "i"), ("有用的东西留到适合的时候", "y")]),
        ("买到并带进一局的物件哪种更舍不得丢？", "STORE PLAY CROWN",
         [("终于搭成的一件工具", "b"), ("能摆在地图上的那张房子", "a")]),
    ]),
    ("哪一格会多看一眼", "统计、图形和阶段变化", [
        ("玩过一段后，你最愿意留下哪张截图？", "STORE DISPLAY",
         [("盘面房子和小人挤在一起", "a"), ("某个房子突然冒出一串数字", "f")]),
        ("日历刚换到下一季，手上还能继续走。你更记得什么？", "DISPLAY STORE",
         [("季节在棋盘上的画面变化", "a"), ("这一轮数字又上了一个档", "g")]),
        ("图鉴里出现小皇冠以后，你觉得哪部分更重要？", "CROWN",
         [("跟我一起赢过的东西被记住了", "c"), ("我可以看看哪些组合还没试过", "i")]),
    ]),
    ("这一局到哪儿算够", "新局偏好和可见目标", [
        ("重新开《RentPoly》时，你最常从哪种想法起手？", "STORE PLAY",
         [("今天试一张不同的图", "w"), ("把上一局用过的组合玩顺", "t")]),
        ("想到这一局最后要过租金线，你更在乎什么？", "STORE PLAY DISPLAY",
         [("我摆出来的顺序刚刚好", "b"), ("界面亮出确实达标的一刻", "k")]),
        ("看完一盘城市的结算，哪一点更愿意和玩过的人对比？", "CROWN DISPLAY",
         [("每局数字是怎么变化的", "y"), ("用什么房产和小工具凑起来的", "b")]),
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
            'interpretation_boundary': "题目均取正式 PC 棋盘、蓝图、图鉴、道具、食物、季历、住户租金显示和结算。随机种子和角色按开局菜单，避开旧试玩、真实理财、现实物业管理或需求后期异常叠加。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.rentpoly", "RentPoly 租金大富翁", ["steam-4236430"],
    "Steam App 4236430《RentPoly 租金大富翁》，Sunpeak Games 的原生 Windows 单人棋盘正式本体，支持简中。2026-07-20 发布，正式更新 1.0.36，公开 Build 26349895（2026-10-31）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("所有花费与收益只限游戏金币和图块，翻牌、重掷与冠章为单人本体。数字与图标有补丁改动，题干不固定刷新数、倍率或具体组合收益。",
           "所有功能槽留教程/小城、基础商店、投骰、普通面板等非通关场景。",),
)]
