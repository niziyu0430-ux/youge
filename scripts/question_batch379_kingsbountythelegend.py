"""King's Bounty: The Legend, Katauri's original Steam Windows game."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'KBTL_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Fulqrum · 官方 Steam 简中与单独发行",
           "https://store.steampowered.com/app/25900/?l=schinese",
           "App 25900，Katauri Interactive，2008-09-23、Windows 单人。独立于戎装公主、交错世界，简中商店名称列国王的恩赐：传奇。",
           "旧版成就状态与现行版本不同。"),
    source("NAME", "1C / 英特卫 · 繁中版官方手册封面",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/25900/manuals/Manual.pdf?t=1757687442#page=1",
           "繁中发行手册用《英雄大帝》，同一 1C / Katauri 作品。",
           "是特定繁中旧发行名，不能说 Steam 当前商店支持繁中文本。", "official_support"),
    source("ROLES", "1C 原版手册 · 职业、王室练习和三树",
           "https://www.mogelpower.de/manuals/Kings_Bounty_The_Legend_Manual_Englisch.pdf#page=5",
           "三类职业为战士、圣骑士、法师，外观、传记和成长差异；成长系有力量、精神、魔法，使用相对应符文。",
           "问题仅问身份与菜单兴趣。", "official_support"),
    source("QUEST", "1C 原版手册 · 羊皮纸任务日志",
           "https://www.mogelpower.de/manuals/Kings_Bounty_The_Legend_Manual_Englisch.pdf#page=15",
           "冒险地图有任务日志和显示已完成任务复选框，示例列红龙蛋、逃跑的书、矮人魔法门。",
           "同录显示这些是可有的日志条目，不声称任一任务所有条件或可直接跳转。", "official_support"),
    source("MAP", "Fulqrum · 原版游戏总览及探索",
           "https://store.fulqrumpublishing.com/kings-bounty-the-legend",
           "在非棋盘时走真实存在的探险地图、寻宝、接本地任务和不同世界。原版手册证实实时昼夜互动暂停。",
           "剧情域为 Endoria；不把书页中的续作捆绑当成本体。"),
    source("WORLDS", "1C 原版手册 · 探索对象与城堡",
           "https://www.mogelpower.de/manuals/Kings_Bounty_The_Legend_Manual_Englisch.pdf#page=16",
           "野外可遇建筑和 NPC、传送门、宝箱与物品；城堡有装备和魔法栏、驻军栏。Darion 首都 King Mark 的界面见同册 #page=15。",
           "寻找道具仅指虚构世界，位置、掉落与顺序不统一。", "official_support"),
    source("SPELL", "1C 原版手册 · 魔法书和卷轴",
           "https://www.mogelpower.de/manuals/Kings_Bounty_The_Legend_Manual_Englisch.pdf#page=8",
           "魔法书里有卷轴与已学习魔法，收集魔法水晶可在已具备对应学派权限后学习或升级；秩序、扭曲、混沌的标签。",
           "不写战斗施放方式或配方，试册仅提供本体信息。", "official_support"),
    source("RAGE", "1C 原版手册 · 国王奖励的愤怒之箱",
           "https://www.mogelpower.de/manuals/Kings_Bounty_The_Legend_Manual_Englisch.pdf#page=7",
           "完成国王早期差事后取得箱子；四种角色中的石灵瑟洛克、沼泽灵斯利姆、冰灵莉娜、死神；各自有角色故事和前置任务。",
           "不同地区翻译略有差异，以手册名或描述为准，不用后续宠物系统。", "official_support"),
    source("ITEM", "1C 中文手册 · 活物品与家人页",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/25900/manuals/Manual.pdf?t=1757687442#page=14",
           "物品描述告知自己的性格与状态，有的可在特殊竞技场变化。家庭、配偶肖像可对话、额外装备格受到家庭成员占用。",
           "只讨论剧情与库存菜单，不写战斗及露骨故事。", "official_support"),
    source("UPDATE", "Fulqrum · 主分支更新公告",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=25900&count=20&maxlength=0&feeds=steam_community_announcements",
           "官方正式更新 GID 1836506165546666，原版成就、现代画面/比例及 UI；Titanomachy 成就涉及 Gia、Kraken、Spider Queen 三段。",
           "仅更新版且本人已经玩过；不提竞赛和时限、不当成旧存档保证。", "official_support"),
]


GROUPS = [
    ("替国王踏出第一步", "原版初始职业和宫门选项。", [
        ("新英雄的身份", "新游戏只选一个。你先做擅长法术的法师，还是选圣骑士看看另一套成长？",
         [("法师，想一开始就摸清这本魔法书", "b"), ("圣骑士，想试从另一个身份去见国王", "r")], "ROLES SPELL"),
        ("王室问候还是训练", "从角色页进王室开始游戏。你先把训练里的界面看熟，还是更想尽快去听马克国王的差事？",
         [("先练，想知道人物页和地图该怎么认", "t"), ("听差事，想知道寻宝人第一趟要去哪", "s")], "ROLES WORLDS"),
        ("要看不同英雄的什么", "战士已经玩过一段。你开一局看看法师的界面，还是留下现在的战士把城里没接的事问了？",
         [("换法师，想看魔法相关的成长会变多少", "i"), ("留战士，想把这段王室差事走到后面", "q")], "ROLES MAP SPELL"),
    ]),
    ("大地图接着去哪", "Darion、环境、实时昼夜和虚构探索。", [
        ("首都出了门", "刚从 Darion 的城堡出来。你去问附近没见过的人，还是先走走看看地图上的新地方？",
         [("先问人，想知道这些人住在这儿有什么事", "s"), ("去看看新地方，放着地图不走总觉得差点什么", "w")], "MAP WORLDS"),
        ("在地图上停一下", "冒险地图上快从白天变成夜晚。你先暂停看看日志，还是接着走看看画面变了什么？",
         [("暂停看日志，想先把下一条目的地弄清", "navigation_information_review"), ("继续走，想看看路边这片景入夜后的样子", "a")], "MAP QUEST"),
        ("一处门和路边箱", "走在世界地图上，刚好看到一处传送门和一只宝箱。你先看看门去哪，还是去看箱子？",
         [("看传送门，想知道后面能不能到没看过的图", "w"), ("看宝箱，想看看这趟能多带走什么", "c")], "MAP WORLDS"),
    ]),
    ("任务纸一展开", "可核的日志条目和界面。", [
        ("待完成和做完的事", "任务日志能显示做完的内容。你只看仍在进行的，还是勾上已完成回想一路做过什么？",
         [("只看进行中，想知道最先该去处理哪个", "management_status_review"), ("一起看，想从早先的条目想起几个地方", "game_recording")], "QUEST"),
        ("红龙蛋还是那本书", "任务栏里有红龙蛋，也有逃跑的书。只能先跟一项，你会先挑哪条？",
         [("红龙蛋，想把这个特别的东西找回来", "c"), ("逃跑的书，好奇这东西怎么还会跑", "s")], "QUEST"),
        ("矮人的魔法门记在哪", "日志里看到矮人魔法门。你先看看任务描述补了什么，还是打开地图看看有没有早先走漏的地方？",
         [("读描述，想知道这个门在故事里什么来头", "s"), ("看地图，自己认一认熟悉的区域", "w")], "QUEST MAP"),
    ]),
    ("成长页先花什么", "真实成长栏目、角色符文和魔法资源。", [
        ("不同符文往哪一页去", "升级后手上有几种符文。你先翻职业技能树，还是去魔法书看看用过哪些卷轴？",
         [("翻技能树，想挑一项以后常用的能力", "g"), ("翻魔法书，想看看之前漏读了哪种术", "c")], "ROLES SPELL"),
        ("法术学下还是继续留卷", "拿到一张可以学的卷轴，晶石也够。你现在把它学进书里，还是暂时留卷轴看看再决定？",
         [("现在学，想把这项留在自己的法术书里", "b"), ("先留着，想看看后面还有哪些法术会出现", "c")], "SPELL"),
        ("魔法书中的三栏", "魔法书的几个栏目都能看。你先沿熟悉的秩序系看过去，还是翻到不熟的扭曲系？",
         [("看秩序系，想先知道要不要继续发展过去那一栏", "g"), ("翻扭曲系，想看看这一页画的是什么术", "i")], "SPELL"),
    ]),
    ("第一次打开箱子", "愤怒之箱和四种游戏内角色。", [
        ("国王给过箱子", "拿到愤怒之箱。你先打开看看里面是谁，还是把刚接到的地图差事走完？",
         [("打开箱子，想弄清四个陌生面孔是什么", "i"), ("先走差事，想知道国王后面还会说什么", "s")], "RAGE QUEST"),
        ("岩石和冰灵", "箱子的角色页能看石灵和冰灵。你先看瑟洛克的来历，还是听冰灵莉娜的事？",
         [("瑟洛克，石头一样的角色也有来历很好奇", "s"), ("莉娜，喜欢她这一页的样子和前面很不一样", "a")], "RAGE"),
        ("时间神殿的故事", "箱子里知道了死神在找守卫标记。你先跟这个角色的差事，还是回主任务看地图上下一站？",
         [("跟标记，想知道时间神殿原先是什么地方", "s"), ("继续主任务，先把地图上没走完的一段走了", "q")], "RAGE QUEST"),
    ]),
    ("城里先用哪一栏", "城堡、驻军、装备与角色。", [
        ("城堡两栏先点哪个", "第一次进马克国王的城堡。你先看左侧的装备与魔法栏，还是去点马克的头像说话？",
         [("先看左侧，想知道城里能用哪些东西", "management_status_review"), ("跟国王说话，想先听第一段差事", "s")], "WORLDS MAP"),
        ("装备在城里还是买别处", "城堡刚换了装备。你再停一会儿看人物栏的空位，还是出去看看别处能遇到什么？",
         [("留一会儿，想把那几种装备的位置弄清楚", "b"), ("出去逛，想看看另一座城是不是样子不同", "w")], "WORLDS MAP ITEM"),
        ("找名词还是直接走过去", "城堡页看见驻军栏，也能退出回冒险图。你先看看这栏会列出什么，还是先去走两步看门外？",
         [("看驻军栏，想先认这个城堡页多的栏目", "navigation_information_review"), ("先出去，刚进城还没认清外面的地方", "w")], "WORLDS MAP"),
    ]),
    ("处理一件捡来的东西", "物品性格、栏位和游戏内对话。", [
        ("背包里一件活物品", "刚拿到会闹脾气的活物品。你先读它的描述，还是先换成自己习惯的一件继续走？",
         [("读描述，好奇装备也会有脾气这回事", "s"), ("先换回习惯的，今天想继续走原先的地方", "pace_flexible")], "ITEM MAP"),
        ("家人肖像与装备位", "如果开过家庭内容，配偶头像和装备栏都看得见。你先点头像打声招呼，还是看多出来的装备格？",
         [("先聊天，想看看一路同行的人说什么", "s"), ("先看格子，想弄清这几件物品能放哪里", "b")], "ITEM"),
        ("设置活物品进度", "一件活物品显示可以升级。你现在进它自己的小场景看看，还是留到以后先去新城？",
         [("现在进去，想知道物品里面造了一张什么地图", "w"), ("先去新城，今天留的时间已经不多", "pace_flexible")], "ITEM WORLDS"),
    ]),
    ("出门前还有哪件事", "休整、实际回返和读书功能。", [
        ("再看一眼地图还是继续跑", "从城门出来才发现还有旧任务没读。你先停下来补看任务页，还是去探前面那片陌生地形？",
         [("先读任务，想把还没做的几件事接起来", "q"), ("先去前面，看看有些什么再回来也行", "w")], "QUEST MAP"),
        ("从卷轴学下的旧东西", "上次带回了几张新卷轴。再出发前你先确认哪些已经学会，还是把选择留到到了新地方再说？",
         [("先看书，想让常用的几个一摆就看得见", "management_status_review"), ("先出发，走到什么地方再看需要哪页", "pace_flexible")], "SPELL MAP"),
        ("新首领记录和城里的差事", "更新版玩完巨龟那段之后，你先看看新成就页是怎么记的，还是继续回城接下一件差事？",
         [("先看成就，想把这一次记录下来", "game_recording"), ("回城，想先知道马克国王又会托我做什么", "s")], "UPDATE ITEM WORLDS"),
    ]),
    ("什么让故事变得好认", "人物、国王和有个性的物品。", [
        ("王室的脸和箱子里的脸", "回想一开头玩到的角色，你更记得马克国王在城堡说话，还是后来打开箱子看到的那些面孔？",
         [("马克国王，记得自己那时第一次接到差事", "s"), ("箱中角色，才知道游戏里还能碰到这种东西", "i")], "WORLDS RAGE"),
        ("莉娜和时间神殿的守卫", "从箱子里的角色挑一位，你更记得晶莹的冰灵莉娜，还是到处找标记的死神？",
         [("莉娜，她那一页的形状和颜色最特别", "a"), ("死神，知道他要找什么后一直想跟下去", "s")], "RAGE"),
        ("活物品的状态", "回想被放进背包的活物品，你记得它讲的来历，还是它那项会变的状态？",
         [("来历，装备和人一样有故事挺有意思", "s"), ("状态，一眼能看出道具现在怎么想", "management_status_review")], "ITEM"),
    ]),
    ("什么图留得最久", "城堡、冒险地图和日志画面。", [
        ("城堡和实时地图", "关掉游戏后，先想起马克国王有头像的城堡页，还是马在冒险地图上经过林地的画面？",
         [("城堡页，进去时感觉是回到熟悉的地方", "r"), ("冒险地图，喜欢自己看路边有什么", "w")], "MAP WORLDS"),
        ("记录已完成的那一栏", "任务日志是最容易认出的一页。你记得旁边的羊皮纸底，还是勾开已完成后冒出来的旧条目？",
         [("羊皮纸底，打开就知道回到了这个故事", "a"), ("旧条目，读一眼就想起自己做过哪些事", "game_recording")], "QUEST"),
        ("地图与盒子场景", "只留一个游戏画面，你选冒险地图的白天转夜晚，还是活物品里第一次见到的小场景？",
         [("白天转黑，路本来熟悉却变了颜色", "a"), ("物品里，喜欢这里还藏着另一片地方", "w")], "MAP ITEM"),
    ]),
    ("哪一项最有成长感", "职业、收藏、法术和物品来历。", [
        ("能力还是可留下的魔法", "更容易记住的一刻是职业页用符文开了新技能，还是把一张卷轴永久学进魔法书？",
         [("职业技能，一点点把英雄走成想要的样子", "g"), ("学进书，原来只能用的卷轴最后能留下来", "b")], "ROLES SPELL"),
        ("解开的人物或找到的东西", "路上有两类收获你会记得。箱中终于有一位新角色，还是地图上找到一件没见过的宝物？",
         [("箱中角色，想起他还有自己的事情", "s"), ("找到宝物，很喜欢这一路总有小东西可带走", "c")], "RAGE MAP WORLDS"),
        ("城堡变化和家庭面板", "这趟更记得城里多了可以看的一件物品，还是配偶头像旁多了能放道具的格子？",
         [("城里物品，每次回来都想认两件新东西", "w"), ("新增格子，终于能把以前不舍得用的装备安排上", "b")], "WORLDS ITEM"),
    ]),
    ("最像这款小长篇的片段", "原版叙事、动作节奏与归属。", [
        ("我要怎么介绍这位寻宝人", "朋友没玩过，你先讲要替马克国王找东西，还是给他看箱子里那四个不一样的角色？",
         [("讲国王的差事，这样听得出主人公为何到处走", "s"), ("看箱里的角色，从这四张脸就能认出游戏", "a")], "WORLDS RAGE"),
        ("挑一个还想重玩的地方", "再开原版，你更想重回 Darion 像第一次那样逛，还是开另一职业试试新身份？",
         [("回 Darion，想看看以前那条路有没有漏掉东西", "w"), ("换职业，熟故事换个人玩也许很新鲜", "i")], "MAP ROLES"),
        ("一段对话和一个留到现在的东西", "只选一样代表这趟，你记得到城堡听到国王把差事交给你，还是自己的魔法书后来塞进几种喜欢的术？",
         [("国王交差，整个寻宝人的故事从那一段开始", "s"), ("魔法书，翻开就想到哪些东西是我挑下来留下的", "b")], "WORLDS SPELL"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'KBTLS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'KBTL_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="按你玩过的原生《传奇》答，版本、角色、地图或故事没碰过时可换同位其他题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="kingsbountythelegendsteam", title="国王的恩赐：传奇", game_ids=["steam-25900"],
    scope="Katauri Interactive 原生 PC 初代《传奇》，包含王室寻宝人、Darion、三职业、技能与魔法书、愤怒之箱、装备、任务和城镇。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "App 25900，简中官方《国王的恩赐：传奇》，原名 King's Bounty: The Legend；早期 1C 授权繁中手册为《英雄大帝》，保留同义名称。Steam 2008-09-23。",
        "不混《戎装公主》《交错世界》或系列后续；故事都能在原版原生 Windows 单人进行。2026 主线更新的成就只在一条替换使用。",
        "题目采用幻世界地图、对话、收藏与菜单，无现实战斗建议或复现方法。",
    ],
    modes=[dict(id='default', label="国王的恩赐：传奇 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
