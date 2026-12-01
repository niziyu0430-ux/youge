"""Ao Zhan San Guo, the 2023 Steam Windows client and its historical experience.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AOZHANSANGUO_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "鏖战三国的正式 Steam 简中页",
           "https://store.steampowered.com/app/2273180/_/?l=schinese",
           "Windows 发行日期、简中、账号，初始城和武将、九宫格队伍展示、环境与模式。",
           "说明曾正式上架，不保证当前连接"),
    source("CITY", "开发者《新手必看——主城建设》",
           "https://steamcommunity.com/app/2273180/announcements/#:~:text=主城建设",
           "大殿决定其他建筑与等级，民居有银两、农田有粮草、铁匠坊有装备，沙盒演义、战阁等为入口。",
           "只取城建资源与角色菜单"),
    source("TASK", "开发者《新手必看——任务篇》",
           "https://steamcommunity.com/app/2273180/announcements/#:~:text=任务篇",
           "章节奖励后开启下一章；主城、培养、日常等可选择，国家政务有评价和可做更多的设定。",
           "题面采用历史游戏内无付费任务"),
    source("GROW", "开发者《新手必看——提升战力途径》",
           "https://steamcommunity.com/app/2273180/announcements/#:~:text=提升战力途径",
           "升级、升星、升阶，宝物、装备、笔墨图鉴和称号，沙盘演义获经验书。",
           "只问虚拟成长和收集"),
    source("PLACES", "开发者《新手必看——世界城池攻略1》",
           "https://steamcommunity.com/app/2273180/announcements/#:~:text=世界城池攻略1",
           "地图标识与城外游戏资源点，粮田、林场、宝箱和拜访武将。",
           "只读游戏 UI，不采用战法技巧"),
    source("RANK", "开发者《新手必看——主城爵位介绍》",
           "https://steamcommunity.com/app/2273180/announcements/#:~:text=主城爵位介绍",
           "爵位决定大殿等级上限，国家政务是条件，解锁大殿建筑和武将等级。",
           "游戏内进度面板"),
    source("PREFECT", "开发者《新手必看——太守玩法》",
           "https://steamcommunity.com/app/2273180/announcements/#:~:text=太守玩法",
           "太守界面和太守令提升建城获得的功勋，建筑增加游戏内税收。",
           "只按历史体验回顾，有普通替换"),
    source("PORTRAIT", "官方截图·人物立绘与名将列表",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2273180/ss_1d63980e79a0034e3394ff3e699b952ddc46613a.1920x1080.jpg?t=1696604779",
           "角色列表分方格，右侧为立绘，显示角色星级和名字。",
           "此 App 开发者发布的 Windows 版图，其中选不含作战办法的场景"),
    source("TOWN", "官方截图·主城鸟瞰",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2273180/ss_9d262397954ceb411ede981feea40ca9f12fe103.1920x1080.jpg?t=1696604779",
           "主城大殿、建筑、历史战役、名将副本和鏖战西域入口。",
           "此 App 开发者发布的 Windows 版图，其中选不含作战办法的场景"),
    source("VICINITY", "官方截图·城外地标",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2273180/ss_665ab62e72922c56a24f430fdd723a6db4ef8158.1920x1080.jpg?t=1696604779",
           "成都附近有山、林和不同类型的地点图标。",
           "此 App 开发者发布的 Windows 版图，其中选不含作战办法的场景"),
    source("MAP", "官方截图·世界地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2273180/ss_a70334f4509d00a913a5b8c45822df16310a68ba.1920x1080.jpg?t=1696604779",
           "深蓝地图上有色块、城名、线路及地标标记。",
           "此 App 开发者发布的 Windows 版图，其中选不含作战办法的场景"),
]


GROUPS = [
    ("主城先升哪儿", "从不同城市入口中取舍", [
        ("城里第一轮", "主城还小，手头只够升一处。选哪里？",
         [("先升大殿，想看看还会开哪些建筑", "y"), ("先升农田，想把每天的粮草攒起来", "h")], "CITY"),
        ("农田和民居", "粮草和银两都有点紧，哪处建筑先动？",
         [("把农田升一级，先把粮草往上提", "management_status_review"), ("先升民居，让银两慢慢攒起来", "y")], "CITY"),
        ("铁匠坊刚亮", "铁匠坊刚能用，手上也还有城建事。你先去哪？",
         [("打开铁匠坊，看看第一件能做的装备", "b"), ("先把这一项城建任务做完，再去看新建筑", "q")], "CITY"),
    ]),
    ("跟章节还是给城市留时间", "明确一段短时间里的选择", [
        ("主城任务二类", "章节和主城任务同时亮着，你先点哪页？",
         [("先点章节，把这一段里没做的事找出来", "q"), ("点主城任务，看看下一座建筑该怎么升", "y")], "TASK"),
        ("最后一项开下一章", "全章只差一项，就能领奖开新章。你现在做什么？",
         [("收最后一项，接着看第二段内容", "q"), ("先回城看看刚解锁的地方，下次再接着做", "w")], "TASK"),
        ("任务后看评价", "政务已经可以交，你是现在交还是想再做一点？",
         [("交掉，留点时间做手头别的事", "pace_flexible"), ("多做一些，想看看评价能提到哪", "k")], "TASK"),
    ]),
    ("名将成长该用哪项", "选择游戏道具与人物线", [
        ("两个熟人等经验书", "拿到经验书，只够重点练一个。你交给谁？",
         [("给一路带着的那位，看他把这一级过了", "r"), ("给才来的名将，想早点试试这个人物", "g")], "GROW"),
        ("将魂够升星", "常用武将已经能升星，可你没看过他的天赋。接下来呢？",
         [("先读天赋，看看升星后哪里会变", "navigation_information_review"), ("先升星，让这个熟人快一点进到下一步", "g")], "GROW"),
        ("军师面板", "军师页里技能和法器都能看，还没决定玩哪块。你先点哪？",
         [("先看技能，弄清他跟其他军师有什么区别", "r"), ("先看法器，想试试新旧两件怎么换", "b")], "GROW"),
    ]),
    ("要去哪个入口", "确认玩法和预算再开", [
        ("名将还是历史", "主城能进历史战役和名将副本，你先点哪边？",
         [("进历史战役，想看这一段三国怎么演", "s"), ("看名将副本，想了解哪位武将有自己的关", "r")], "TOWN"),
        ("战阁终于开了", "战阁刚开放，可沙盒演义还有一段没过。你先去哪？",
         [("看看战阁，多认一种新玩法", "w"), ("回沙盒演义把上次那一段接上", "q")], "CITY"),
        ("大地图转向", "刚打开世界图，你会先从哪里看起？",
         [("先找自己的城，顺着颜色认周围的地名", "navigation_information_review"), ("把图拖向另一块地，想知道有哪些城", "w")], "MAP"),
    ]),
    ("城外有小事可以做", "选择用地图来找资源还是人物", [
        ("宝箱两种颜色", "城外图上有银两箱和木材箱，你先取哪种？",
         [("先拿银两，给下一次城建多留一些", "management_status_review"), ("挑木材箱，想继续补刚开那座建筑的缺口", "y")], "PLACES"),
        ("访一位名将", "同一片城外，能拜访武将也能收箱子。你先做什么？",
         [("去找可拜访的武将，想收他的将魂", "c"), ("先收路上的箱子，城里还有事等着", "q")], "PLACES"),
        ("成都近处", "看成都附近的地图，你先点城还是点外面的标记？",
         [("先进成都那页，看看城里有什么", "h"), ("看看城外几个没见过的图标", "w")], "VICINITY"),
    ]),
    ("做得多还是做得深", "决定今天的进展目标", [
        ("大殿有上限", "大殿暂时卡在爵位上限，你先做什么？",
         [("翻爵位条件，找一项还可补的要求", "k"), ("先回资源建筑，处理现在能做的升级", "y")], "RANK"),
        ("刚拿到笔墨", "任务奖励给了笔墨，你接下来怎么用这段时间？",
         [("打开图鉴，给喜欢的人物补一格", "c"), ("先去做另一个奖励任务，下次再整理", "q")], "GROW"),
        ("早期装备", "铁匠坊有件新装备，你先给谁看？",
         [("打开常带那位，看看能不能补上一个空栏", "b"), ("翻新人列表，想给还没试的人换一件", "i")], "GROW"),
    ]),
    ("在限定时间里先处理", "让任务与养成的优先偏好可见", [
        ("日常还是培养", "只能看一类任务了，今天你先做哪个？",
         [("做日常，把已经快满的活跃推进一点", "q"), ("做培养，想让常用武将的进度往前走", "g")], "TASK"),
        ("太守之后", "以前当上太守时，如果一晚只管一件事，你选什么？",
         [("点太守令，想看看城建功勋的变化", "y"), ("看看城池的税收和建筑说明，再做决定", "management_status_review")], "PREFECT"),
        ("已开的资源地", "在城外刚遇到林场和粮田，你想先处理哪处？",
         [("看林场，想给主城留更多木材", "management_status_review"), ("看粮田，想让眼下的粮草储备更稳一点", "y")], "PLACES"),
    ]),
    ("遇到选择先看什么", "在角色、爵位与收藏提示间切换", [
        ("大立绘和名将格", "名将页新添一位，你第一眼想看什么？",
         [("点他的立绘，认认这作给他的打扮", "a"), ("扫一眼方格，看看我的名单现在有谁", "c")], "PORTRAIT"),
        ("解锁称号之前", "新称号差最后一个条件，今天只能再玩一小会儿。你怎么选？",
         [("先专心补称号，希望结束前能拿到", "k"), ("看主城里还有什么可建，称号留到下次", "y")], "GROW"),
        ("演义奖励", "过了一段演义，领到经验书。你下一步做什么？",
         [("给常用武将升级，想立刻看到成长", "g"), ("暂时不分，先看下一段能不能继续", "q")], "GROW"),
    ]),
    ("最早记得什么", "回顾刚认识的城市与人物", [
        ("城里这张图", "回想初次进入主城，你更记得哪一块？",
         [("大殿和街面那种俯视画法", "a"), ("终于有一座可自己安排的城", "b")], "TOWN"),
        ("名将立绘板", "看见一排熟悉名字，你为什么在这页多停了一会儿？",
         [("想看他们分别画成什么样", "a"), ("想弄清这作有哪些人物能收到", "c")], "PORTRAIT"),
        ("城外成都", "回想成都周围那张图，哪一处更容易想起来？",
         [("满图的草地和成团的树", "a"), ("这个主城旁好几个地方都能再点开看", "w")], "VICINITY"),
    ]),
    ("什么进步看得见", "回顾游戏内进展最满意的一种", [
        ("过了一阶", "第一次给武将升阶，你记住的是？",
         [("熟悉的角色多了新的被动，像养大一步", "g"), ("自己认清了不同的材料都去哪弄", "p")], "GROW"),
        ("第一座建成的城楼", "想起主城开了新建筑，哪种感觉更明显？",
         [("城里可做的事又多了，想早点试一个", "w"), ("看到原本没亮的地方一点点开放", "y")], "CITY"),
        ("称号和爵位不同", "回想玩久后多了称号和爵位，哪个更让你满足？",
         [("拿到一个自己追了很久的称号，算做成了", "k"), ("爵位上去后，城里真的有了更多空间", "g")], "RANK"),
    ]),
    ("城外什么吸引你", "回顾画面与地图上的发现", [
        ("城名比网格更耐看", "那张深色大地图，你最想重看哪里？",
         [("几个势力在图上的不同色块和边线", "a"), ("没点开过的城名，看看通向哪片地方", "w")], "MAP"),
        ("喜欢哪个资源点", "回想城外，哪种小发现会让你多停一会儿？",
         [("路上突然看到一个可以收的资源箱", "c"), ("城边有不同地貌，想把这片逛熟", "w")], "PLACES"),
        ("对照老城", "想起某个太守城池，你更记得什么？",
         [("太守界面把城建和税收连了起来", "y"), ("城的名字和以前在图上点过的样子", "h")], "PREFECT"),
    ]),
    ("下次打开那会儿", "回顾个人兴趣", [
        ("沙盘演义还记得", "如果再给你玩一段以前的内容，你会挑什么？",
         [("继续以前没看完的沙盘演义章节", "s"), ("回城去看以前顾不上点的建筑", "w")], "CITY"),
        ("再养一位名将", "回想一位一直用的名将，最值得再玩的理由是什么？",
         [("想给当时没养的人试一套不同装备", "b"), ("还想跟这个熟人把没打完的章走下去", "r")], "GROW"),
        ("找回那一天", "如果朋友问当时玩《鏖战三国》最投入什么，你会说哪件？",
         [("每天看看城和资源怎么一点点加上来", "y"), ("图鉴里一个个名字，终于认全了一批", "c")], "GROW"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AOZHANSANGUOS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AOZHANSANGUO_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="2023 年 9 月 29 日已发布，有游戏内账号。按玩家以前体验过的客户端玩法出题，不将 Steam Deck 旧兼容说明推广成 Windows 当前区服结论；不做近期服务器可使用承诺，也不混同名手游。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="aozhansanguosteam", title="鏖战三国", game_ids=["steam-2273180"],
    scope="Steam 2273180 曾正式开放的简中 Windows 客户端，游戏内主城经营、任务、爵位、名将、图鉴与地图。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "开发商一手资料均对应同一 Steam App。题只用城镇经营、游戏 UI、角色回顾与道具表现，无现实战术、付费招募或按时间安排在线活动。",
    ],
    modes=[dict(id='default', label="鏖战三国 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
