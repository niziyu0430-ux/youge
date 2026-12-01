from question_authoring import SIGNALS, pack


PREFIX = "RAYMAN493"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式简中商品", "https://store.steampowered.com/app/4094670/_/?l=schinese", "official_store", "发行、平台、场景中文、五版、SNES 原型、关卡包、档案与辅助", "早期版不要求认出旧声轨"),
    reference("UBI", "Ubisoft 纪念版产品说明", "https://www.ubisoft.com/en-us/games/rayman/editions/30th-anniversary", "official_documentation", "梦幻森林、音乐天、滑翔、合集、访谈、辅助", "不同版本的开关以手册为准"),
    reference("MANUAL", "Ubisoft 的纪念合辑说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1824644522839772", "official_documentation", "版本列表、关卡包、辅助适用、历史菜单、画幅滤镜、音乐、三存档", "额外关卡选明确的 MS-DOS 入口，辅助只在对应版本使用"),
    reference("PATCH", "Ubisoft v1.1 更新说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1827626365768301", "official_documentation", "回溯开关、各版原始档案、历史界面图片与隐藏界面", "不采用已经修复的显示问题"),
    reference("DEV", "Digital Eclipse 正式产品资料", "https://www.digitaleclipse.com/games/rayman-30th-anniversary-edition", "official_documentation", "合集及平台动作、档案、画面、原型、重录音乐", "仅可玩合辑，不代替旧主机原件"),
    reference("PS", "PlayStation 发布的初代手册", "https://secure.cdn.us.playstation.com/manuals/classic/games/rayman-manual-en.pdf", "official_documentation", "初代 PlayStation 梦幻森林、电子精灵囚笼、技能、廷粒与地图", "限定合集 PlayStation 版及共通要素，不把六笼强加全版本"),
    reference("PCPLAY", "纪念版 Windows 开局实际游玩", "https://www.youtube.com/watch?v=T5Pcc86dSg0", "firsthand_gameplay", "合集历史与游戏入口、不同版本、展示选项与首段", "仅开局，跨版细节另看全流程"),
    reference("ALL", "纪念版各版本和已玩关卡包的分段实录", "https://www.youtube.com/watch?v=CKCNX8WoIOg", "firsthand_gameplay", "各版第一段、蚊子段、原型、MS-DOS 额外关卡和历史档案", "不复制路线与画面"),
    reference("BUILD", "Steam 默认分支记录", "https://steamdb.info/app/4094670/depots/", "community_reference", "Windows 公开 Build 22417154", "不采用其他分发的画质差异"),
]


SLOTS = [
    ("进合辑以后第一步", "各版入口或互动档案自然分岔", [
        ("纪念版打开就有游戏和历史两边。你先点哪个？", "MANUAL PCPLAY",
         [("进一版初代，直接跳两段", "f"), ("先翻雷曼诞生的资料", "s")]),
        ("游戏页里同一代有好几个版本。只开一个，你会怎么挑？", "STORE MANUAL",
         [("选自己熟悉的平台版本", "h"), ("挑一版以前没见过的", "w")]),
        ("从历史时间线翻到能玩的 SNES 原型。你是先试玩，还是接着把资料看完？", "STORE DEV ALL",
         [("进原型看最初能怎么玩", "i"), ("沿时间线续看当时的设计", "s")]),
    ]),
    ("过第一个难点", "通用平台行进与合辑回溯", [
        ("在你选的那版里，刚才一跳失手。你倾向怎么接？", "MANUAL PATCH PCPLAY",
         [("用回溯重试刚才那一下", "p"), ("从游戏给的重来点再跑一遍", "t")]),
        ("刚跨过一段不好跳的平台，前面还有路。你怎么处理？", "STORE DEV ALL",
         [("继续进下一段", "g"), ("停一下存档，再进下一段", "y")]),
        ("PS 版或 DOS 版的无限生命可以打开。你会怎样用这个档练关卡？", "MANUAL PATCH",
         [("开着专心摸熟关卡", "t"), ("关着体验原本的压力", "k")]),
    ]),
    ("出口边还有事", "在各版关卡里看收集和去向", [
        ("你选的雷曼版本里，眼前能继续向前，旁边还有没走过的高台。你怎么走？", "STORE PS ALL",
         [("先跳上去看看藏了什么", "w"), ("往眼前能走通的方向走", "q")]),
        ("在 PlayStation 版本，关卡奖章还有一格没亮。先回旧关找，还是接下一关？", "PS ALL",
         [("回去找漏下的电子精灵", "c"), ("先开下一段再回来", "g")]),
        ("梦幻森林里刚学到一个新动作。你会先怎么试？", "UBI PS ALL",
         [("回刚才过不顺的位置试一下", "t"), ("继续往前，碰上能用再试", "w")]),
    ]),
    ("画面怎么摆", "合集画面设置和历史阅读模式", [
        ("游戏画面能选原比例或铺得更宽，你会先用哪个？", "MANUAL PCPLAY",
         [("原比例，想保留旧画面的大小", "a"), ("铺宽一些，想看得更开阔", "f")]),
        ("纪念版有弯曲 CRT 滤镜，也能直接关掉。你想怎么玩这一关？", "MANUAL PCPLAY",
         [("试试弯曲屏幕的旧电视感觉", "a"), ("先关了，看清楚每次落点", "t")]),
        ("版本边框可以开关。你在这版打算怎么设？", "MANUAL PCPLAY",
         [("把对应机器的边框留着", "a"), ("收起边框，专心看画面里面", "q")]),
    ]),
    ("下一段从何处来", "精选关卡包与早期主线场景", [
        ("在你玩的那版里，想玩下一段。你先考虑什么？", "STORE ALL",
         [("换到地图上还没去的一段", "w"), ("先把刚过去的那段走熟", "t")]),
        ("玩的是 DOS 版。主线还没走远，《雷曼粉丝自制》也已经能选了。接下来开什么？", "MANUAL ALL",
         [("继续主线原来的地图", "g"), ("挑一段粉丝做的试试", "i")]),
        ("看到 DOS 的《雷曼 60 关》和《雷曼新关卡》可选。你想从哪套玩起？", "MANUAL DEV ALL",
         [("先试难度不一的《雷曼 60 关》", "w"), ("先开更看操作的《雷曼新关卡》", "t")]),
    ]),
    ("给档位定个用法", "各版的存档与开关用途", [
        ("同一个游戏版本可以留几个档位。你会把新档放在哪？", "MANUAL PATCH",
         [("另开一格留给练关卡", "t"), ("只接着用我现在的那一格", "q")]),
        ("刚过一个容易失手的位置。手里有限时回溯，也能自己存一下。你会怎么安排？", "MANUAL PCPLAY",
         [("先存下这段进度", "y"), ("接着走，失误再回一下", "f")]),
        ("1.1 能在设置关闭回溯。你开一局主动练平台，想怎么设？", "PATCH MANUAL",
         [("保留回溯，一次次练短段", "t"), ("关闭回溯，试着连贯过一遍", "k")]),
    ]),
    ("时间线里先看什么", "纪念版的档案与再次回游戏", [
        ("关掉当前一版回到主菜单。还有一点时间，你会在合辑里做什么？", "MANUAL PCPLAY",
         [("打开历史页，看看开发草图", "a"), ("回自己刚才那版接着跳", "q")]),
        ("历史页既有原工作人员访谈，也有最早的概念图。你先点哪一类？", "STORE DEV MANUAL",
         [("看角色画成这样之前长什么样", "a"), ("听开发者讲怎么做出来", "s")]),
        ("互动纪录片里看到当年的游戏设计文档，旁边还能选一版实玩。下一步你想去哪？", "DEV MANUAL ALL",
         [("继续看他们当初怎么写设计", "y"), ("回游戏页，亲手试当时的关卡", "f")]),
    ]),
    ("赛完一段怎么继续", "版本入口与一次不同的关卡反馈", [
        ("自己选的版本卡在一段好几次。你是继续，还是先换个内容？", "STORE MANUAL",
         [("在这版把这段弄顺", "t"), ("退回合辑菜单，换一段歇歇", "h")]),
        ("打完纪念版里的一段，能回看历史，也能继续当前版。你今天选哪边？", "MANUAL PCPLAY",
         [("留这个版本继续玩", "g"), ("去看手边关卡是如何留下来的", "s")]),
        ("在 PS 或 DOS 版本里，你只想玩一处感兴趣的关卡。眼下可以正常解锁，也可以打开全关卡。你用哪种？", "MANUAL",
         [("沿地图正常推进", "g"), ("开全关卡去看那一段", "w")]),
    ]),
    ("初代雷曼的形象", "回顾初代角色、音乐与即时反馈", [
        ("回想合辑里你先玩的那版，最先让你认出雷曼的是什么？", "STORE DEV ALL",
         [("他的身子和手脚分开的动作", "a"), ("一段平台要自己找跳过去的节奏", "t")]),
        ("记得梦幻森林的蚊子段时，哪点更容易说起来？", "STORE DEV ALL",
         [("原来坐在蚊子上也能过一段", "i"), ("森林那片背景和动静", "a")]),
        ("第一次去音乐天，你先记住什么？", "STORE DEV ALL",
         [("场景里四处都是乐器的样子", "a"), ("同样是跳，这里让我换了个节奏", "t")]),
    ]),
    ("在同一版里找到东西", "回顾首版、收集和留档", [
        ("选一版玩过最初几关后，什么更想让你接着点开它？", "STORE MANUAL PCPLAY",
         [("下次看看还没过的场景", "w"), ("把一段过得不顺的路走熟", "t")]),
        ("在 PlayStation 版本打开放电子精灵的笼子，你更记得什么？", "PS UBI ALL",
         [("奖章上少了一个空位", "c"), ("原来这一关还能往那边走", "w")]),
        ("在自己选的版本里用了合辑存档，你更舍得留哪一格？", "MANUAL PATCH",
         [("第一次过长一点的那段之后", "g"), ("一个自己还想再玩一次的位置", "h")]),
    ]),
    ("老游戏和新工具", "回顾视觉设定或60秒回溯", [
        ("纪念版同一关可以改画幅、滤镜。换过以后，你更先留意什么？", "MANUAL PCPLAY",
         [("像不像以前看到的那种屏幕", "a"), ("路和落点好不好辨认", "t")]),
        ("回溯过一次险些失手的地方，什么让你记得住？", "MANUAL PATCH",
         [("没离开这关就能再试一下", "f"), ("能看清刚才为什么那一下跳空", "p")]),
        ("只听过合辑里一个版本的重录配乐时，哪点更容易留在耳朵里？", "STORE MANUAL DEV",
         [("场景一换，旋律也换了感觉", "a"), ("动作和游戏声音刚好接上", "f")]),
    ]),
    ("留给朋友看的一页", "单版可描述的画面或历史体验", [
        ("打开合辑给朋友看，你会先选什么？", "STORE MANUAL",
         [("点开我自己玩过的一版", "h"), ("挑一页雷曼诞生的历史资料", "s")]),
        ("如果重看一次互动纪录片，你会把哪类东西留到最后多看一眼？", "DEV MANUAL",
         [("制作草图里最像成品的那几张", "a"), ("开发者说到当年取舍的那几段", "s")]),
        ("看到 SNES 原型只是一小段体验，你更记得什么？", "DEV MANUAL ALL",
         [("最早的雷曼已经有自己的样子", "a"), ("居然可以在合辑里亲手跑过", "i")]),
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
            'interpretation_boundary': "只问纪念版的游戏、历史档案、可实玩关卡和辅助菜单。关卡包限定可在纪念版启动的部分，辅助选项明确区分版本。每槽有同一版本或合集入口即可理解的替换，不要求跨版本对比、装外部模拟器、玩未收录的 Sega Saturn 或其他雷曼作品。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.rayman-30th-anniversary-edition", "雷曼：30 周年纪念版", ["steam-4094670"],
    "Steam App 4094670《雷曼：30 周年纪念版》，Digital Eclipse、Ubisoft 原生 Windows 合集，2026-02-13 正式发布，Steam 公开 v1.1 / Build 22417154。合集有同一雷曼初代的 MS-DOS、PlayStation、Atari Jaguar、Game Boy Color、Game Boy Advance 五版及 SNES 原型。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("官方简中用梦幻森林、音乐天、电子精灵及暗影先生。补入的外版内容只通过本 Windows 合集入口观看或游玩。",
           "区分合辑存档点与各版原始存档，v1.1 可把回溯关掉。原声为该合辑配入内容，不假定有旧原声切换。",),
)]
