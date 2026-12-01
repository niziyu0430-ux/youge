"""Dedicated scenes for EA's original C&C and The Covert Operations Steam bundle item.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'COVERTOPERATIONS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "EA 官方 Steam 产品页及本体身份",
           "https://store.steampowered.com/app/2229830/_/?l=schinese",
           "确切 Steam 正篇＋资料片、GDI、凯恩和 Nod，Windows 重发行时间",
           "EA 2024 经典版"),
    source("PACK", "EA 终极收藏的 Steam 清单",
           "https://store.steampowered.com/bundle/39394/Command__Conquer_The_Ultimate_Collection/",
           "原作与 Covert Operations 的合集入口，Tiberium 是游戏资源",
           "只作该 App 的发行证据"),
    source("WINMENU", "Westwood Windows 原版手册存档第6–7页",
           "https://cnc-comm.com/files/CC-Manual.pdf#page=6",
           "开始新游戏、选势力、旧档、重看 Intro 的实际菜单。早期手册对网络的说法不用于题目",
           "Windows 95 时代原版文字及菜单"),
    source("PAUSE", "Westwood Windows 原版手册存档第18–21页",
           "https://cnc-comm.com/files/CC-Manual.pdf#page=18",
           "命名存档、音效和曲目、视觉调节、游戏速度和卷屏速度、复述目标及重看存在的任务短片",
           "仅使用原版程序的本地菜单"),
    source("RESOURCE", "Westwood Windows 原版手册存档第12–17页",
           "https://cnc-comm.com/files/CC-Manual.pdf#page=12",
           "右栏上的电量条、游戏 Credits、采集资源回到精炼厂、筒仓和小地图",
           "虚构经济和界面读取"),
    source("MAP", "EA 官方代码中的原版战役地图显示",
           "https://github.com/electronicarts/CnC_Tiberian_Dawn/blob/main/MAPSEL.CPP",
           "原版选择关卡区域、不止一个选区及两阵营世界地图设计",
           "不用开发或模组流程"),
    source("SCORE", "Westwood Windows 原版手册存档第74页",
           "https://cnc-comm.com/files/CC-Manual.pdf#page=74",
           "胜利后结算时间、总分、效率、最高纪录、推进下一段战役地图",
           "只涉及原版反馈"),
    source("EXTRA", "资料片已发行关目与玩家实录索引",
           "https://gamerwalkthroughs.com/cc-covert-operations/",
           "新任务 New Missions 入口，GDI 和 Nod 分组的 15 个资料片关，任务可单独选择",
           "取玩家可见的列表和名称，辅以官方 Steam 收录事实，不用关卡打法", "firsthand"),
    source("SAND", "土色像素地形",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229830/ss_0e6a9d3d07ac32b60a40375484efa76ff0fd2582.1920x1080.jpg?t=1779987211",
           "桥、水、石崖、游戏黑色未显示区和折起侧栏",
           "EA Steam 原版合集同 App 官方画面，仅取可见界面、地形和旧录像艺术"),
    source("FMV", "有扫描线的过场画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229830/ss_2d052b784709a45f24bb4a393dc3865dba4f8110.1920x1080.jpg?t=1779987211",
           "老版扫描线效果、灰色机体和暖景",
           "EA Steam 原版合集同 App 官方画面，仅取可见界面、地形和旧录像艺术"),
    source("SIDE", "打开 Sidebar 的 Nod 游戏实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229830/ss_7308a3b16c582d9cf170f9eac4bd90fd70c6f8e3.1920x1080.jpg?t=1779987211",
           "电量条、Credits、右上雷达、绿字标签、绿色晶矿、Nod 之手的缩略图",
           "EA Steam 原版合集同 App 官方画面，仅取可见界面、地形和旧录像艺术"),
    source("FLIGHT", "原版过场的天空镜头",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229830/ss_3a8e0116d0fef85596c01b7a7a353b5499c62f81.1920x1080.jpg?t=1779987211",
           "灰色天空、队列、扫描线，供回忆视觉节奏",
           "EA Steam 原版合集同 App 官方画面，仅取可见界面、地形和旧录像艺术"),
]


GROUPS = [
    ("原作与资料片入口", "主菜单上按现有时间选一种入口", [
        ("主菜单两项都在", "老菜单里有开始新游戏和 New Missions。你打算先点哪一个？",
         [("从正传开场看故事", "s"), ("选一个资料片短关试试", "t")], "EXTRA"),
        ("手上有一个正传旧档", "你看见读取旧任务，正好也想换边玩。今天怎么开始？",
         [("读旧档，把这段做完", "q"), ("新开，去看另一边的开场", "i")], "WINMENU"),
        ("两边的新任务列表", "New Missions 里同时有 GDI 的 Blackout 和 Nod 的 Deceit。你先翻哪边？",
         [("先看熟悉的 GDI 任务", "t"), ("试一下另一边的单独任务", "w")], "EXTRA"),
    ]),
    ("画面一开始看哪里", "在侧栏和原景之间主动选信息", [
        ("荒漠桥出现在屏幕", "黑底中露出一段棕色石崖和水上桥。你想先做什么？",
         [("看看露出的地形能认出哪些路", "w"), ("把右侧 Sidebar 展开，看看有哪些信息", "navigation_information_review")], "SAND"),
        ("右侧的雷达终于亮了", "右上角已经能看小地图，主画面没换。你先用哪边？",
         [("先在雷达上确认画面对应哪块", "navigation_information_review"), ("留在主画面看身边的像素细节", "a")], "SIDE"),
        ("顶部绿色数字", "Nod 画面右上有 Credits，右栏有建筑图。你先看？",
         [("看资源数，知道手头还有多少", "management_status_review"), ("看看新出现的建筑图标", "y")], "SIDE"),
    ]),
    ("要看文字还是录像", "利用原版可复述和回看的菜单", [
        ("忘了简报最后一句", "有一关的开场说得太快。你回选项会先怎么查？",
         [("从 Restate 看文字目标", "p"), ("用 Video 重看那段任务简报", "s")], "PAUSE"),
        ("过场跑在旧电视里", "带扫描线的任务动画开始了，你这次更想怎么过这一段？",
         [("完整看一遍，把场景变化看清", "a"), ("看完要紧那段，回去读任务文字", "navigation_information_review")], "FMV"),
        ("凯恩出来之后", "玩 Nod 正传时看到了凯恩。回到操作前，你更想确认哪件事？",
         [("他这一次想把故事往哪里推", "s"), ("菜单里这关提示我达成什么", "q")], "BASE"),
    ]),
    ("该调画面还是游戏节奏", "在三个可调页面间选择", [
        ("滚屏太快了", "镜头移到画面边就滚得太快。你进设置后先调哪项？",
         [("先调 Scroll Speed，慢一点看地图", "navigation_information_review"), ("调低 Game Speed，给自己留出反应时间", "pace_flexible")], "PAUSE"),
        ("背景音乐盖住提示", "想更清楚听到原版提醒，你会怎么用声音面板？",
         [("先降音乐音量，保留提示音", "management_status_review"), ("先换个曲目，听听新搭配", "a")], "PAUSE"),
        ("画面和默认差太大", "视觉设置被自己改过，看着已经不习惯。接下来你会？",
         [("先还原默认，再进游戏", "pace_flexible"), ("保留设定，把感受最明显那项小调一下", "i")], "PAUSE"),
    ]),
    ("存档和停一下", "依据原版任务存档界面判断该如何回去", [
        ("预留不同进展", "存当前任务时，列表有空位也有前一个档。你怎样存？",
         [("另起名字，把两段都留下", "game_recording"), ("覆盖上一个档，后面接当前进度", "q")], "PAUSE"),
        ("刚起步还在原地", "第一关开场刚过去，你要离开一会儿。现在怎么做？",
         [("先存下来，下次从这里接", "game_recording"), ("回标题页，下次从新游戏来一遍", "t")], "WINMENU"),
        ("看列表找同一个关", "有两个存档是同一关先后存的。你更想读哪份？",
         [("最近那份，继续还没结束的事", "q"), ("靠前那份，试一次不同的操作节奏", "i")], "PAUSE"),
    ]),
    ("绿色矿与右侧资源", "在游戏资源、已见进度和菜单之间选", [
        ("绿色矿点出了新画面", "看到一片绿色泰伯利亚，游戏资源才刚开始变动。你先盯哪儿？",
         [("看绿色晶矿怎样铺开", "a"), ("看每次资源入账时数字怎么变", "management_status_review")], "RESOURCE"),
        ("电量和 Credits", "右边一条电量条，顶部还写了钱数。你觉得哪边得先确认？",
         [("先核一下现有东西耗电多少", "y"), ("先看看还有多少 Credits 能用", "management_status_review")], "SIDE"),
        ("出现一个熟悉的收纳图标", "右栏看到泰伯利亚筒仓，菜单还有别的图标。你想先弄清哪个？",
         [("点筒仓看游戏资源怎么存", "y"), ("先看没见过的结构图和名称", "w")], "RESOURCE"),
    ]),
    ("刚通关后", "选择故事下一步和游戏信息优先级", [
        ("游戏结算有两项", "结算写了用时和总分。你这次会先记哪一个？",
         [("看用时，确认比上一次快没快", "t"), ("看总分记下这一局是什么水平", "game_recording")], "SCORE"),
        ("战役地图给了不同区域", "正传一关结束后，地图上有几个能选的区域。怎么继续？",
         [("进之前没走过的区域", "w"), ("走自己早先熟悉的战役分支", "t")], "MAP"),
        ("玩完资料片一关", "资料片打完一项，菜单还有原作战役。你下一步会？",
         [("回资料片列表选未玩过的一项", "c"), ("回正传接着看阵营故事", "s")], "EXTRA"),
    ]),
    ("读图和屏幕提示", "从游戏地图、卷屏、关卡目标作选择", [
        ("还在看不见的那片地", "地图上有一大片纯黑，正中只露出岩地和一座桥。你这会儿想先做什么？",
         [("先认桥接向哪块已露出的地", "p"), ("继续，等画面展开多一些再认", "w")], "SAND"),
        ("小地图和主景差别很大", "小地图里一片点，主景里能看出是岩石和矿。你先靠哪边认场景？",
         [("先用小地图记个大概轮廓", "navigation_information_review"), ("先认主景里最醒目的东西", "a")], "SIDE"),
        ("资料片重翻简报", "点了资料片 Infiltrated! 之后，方向还不明白。你先看什么？",
         [("暂停读关卡写出来的目标", "p"), ("继续一会儿，熟悉新地图的样子", "w")], "EXTRA"),
    ]),
    ("记得先选哪边", "分别回顾虚构人物、故事和界面", [
        ("第一次选阵营", "初次选 GDI 或 Nod，你这时记住什么？",
         [("选中的一边开场怎样交代故事", "s"), ("两边的徽记和界面风格", "a")], "WINMENU"),
        ("凯恩的第一次出场", "现在回想凯恩，你最记得的是什么？",
         [("他一出现就改变了对 Nod 的看法", "s"), ("像是两边的故事终于连在一起", "p")], "BASE"),
        ("像老电视的录影", "想起老版过场那种画面，你印象更深的是？",
         [("像隔着老屏幕看到这段历史的感觉", "r"), ("扫描线一条条扫过的样子", "a")], "FMV"),
    ]),
    ("记住的是地图还是数字", "回顾不同界面反馈与现场", [
        ("绿色晶矿第一次被认出来", "第一次发现地上绿色的东西是资源，你最记得哪点？",
         [("棕色地面中那块绿色特别明显", "a"), ("从那时起终于认得资源数字为什么变", "f")], "SIDE"),
        ("结算里冒出用时", "第一次过关在结算看见时间，你还记得什么？",
         [("自己花多久才把这一段走完", "game_recording"), ("下一张图出来后很想继续故事", "s")], "SCORE"),
        ("地图颜色慢慢变了", "看着正传的选区地图前后变了，什么最让你有感觉？",
         [("终于看到自己已经走过的范围", "game_recording"), ("想到后面还有几处没去过", "w")], "MAP"),
    ]),
    ("配乐和图像回想", "回顾老版视听的记忆点", [
        ("原版音乐列表", "在音效菜单换过配乐后，你愿意回味哪种体验？",
         [("又听到自己熟悉的旧曲子", "a"), ("自己挑了曲目让同一关感觉不一样", "i")], "PAUSE"),
        ("第一次看见 Sidebar", "旧侧栏的绿字、插图和小地图，你现在先想起哪样？",
         [("一小格一小格的像素插画", "a"), ("自己用这一栏把信息认全的过程", "navigation_information_review")], "SIDE"),
        ("灰天一段过场", "翻到灰色天空和队列的过场时，你最愿意多看一眼什么？",
         [("这段老影像和下一段游戏接起来的感觉", "s"), ("冷灰色背景里一扫而过的机体轮廓", "a")], "FLIGHT"),
    ]),
    ("什么让你再打开", "回忆已熟悉的普通开局与资料片", [
        ("第二次打开旧作", "如果再开一次老版，你更想续什么？",
         [("还想看看另一个阵营会怎么讲", "s"), ("想把正玩到的一关完成", "q")], "BASE"),
        ("资料片的任务名", "想起 New Missions 的那张表，你最想再做什么？",
         [("把记得的单关再试一回", "t"), ("找一条没点过的短关", "c")], "EXTRA"),
        ("主菜单能够回看开场", "离开一段时间再回到主菜单，你会为什么留在这里？",
         [("想重新看看原版的开头录像", "a"), ("想读出以前没走完的档继续", "q")], "WINMENU"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'COVERTOPERATIONSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'COVERTOPERATIONS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="一个题包覆盖 1995 正传及 1996 资料片。普通战役和菜单贯穿换题，只问虚构故事、EVA、像素地图、视听、读档、游戏资源和结算。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="covertoperationssteam", title="命令与征服：秘密行动", game_ids=["steam-2229830"],
    scope="2024-03-07 在 EA 终极收藏中登陆 Steam 的老版 Windows《命令与征服》正传和《秘密行动》任务盘，共用 App 2229830。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简中商店名《命令与征服：秘密行动》，店内说明将同一个任务盘译作《隐秘行动》。正篇亦称 Tiberian Dawn。老版游戏内界面按英文原文核对，不采用重制版任务选择与媒体画廊。",
        "不以历史上的多人入口或隐藏命令、社区改版为默认。",
    ],
    modes=[dict(id='default', label="命令与征服：秘密行动 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
