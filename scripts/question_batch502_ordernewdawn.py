"""秩序：新曙光 Steam 抢先体验本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ORDNEW_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《秩序：新曙光》简中 Windows 正式 EA 本体",
           "https://store.steampowered.com/app/3080070/?l=schinese",
           "新泰拉和间隙原点剧情、2 个剧本与自定义沙盒、多层星舰、殖民地房间、发展与星系图。",
           "Windows 单人商店，锁定已实施内容。"),
    source("UP", "Outer Space Workshop Steam PC v0.9.0017–0024 更新",
           "https://steamcommunity.com/app/3080070/allnews/",
           "PC 单页运输筛选/排序、分段航程、商队卡片或列表、派驻乘员、房间与种植栏，v0.9.0024 资料头图和水培页。",
           "仅无外用风险的游戏内操作，保留版本适用条件。"),
    source("CN", "Outer Space Workshop Steam 简中公告",
           "https://steamcommunity.com/app/3080070?l=schinese",
           "商队商品详情、基地报告生产和消耗分栏、种植、星图设施侧栏、人物属性标签。",
           "只用明确本体内容，略过攻击、防务和生物操作。"),
    source("MAN", "开发组 v0.9.0012 简中公告",
           "https://www.taptap.cn/moment/862279826826857540?group_id=399337",
           "操作手册可搜、图文目录、建造蓝图，公告单列 PC 蓝图操作与 PC 星图任务通知。",
           "只使用明确写有 PC 或由 Steam 复证的共通内容。"),
    source("STORY", "Steam PC 玩家实录综略：剧本和开头",
           "https://www.taptap.cn/moment/864573872387655096?group_id=399337",
           "有地面起始的间隙原点和母舰起始的瑞格玛之乱，核对实际 PC 开局和游戏手册。",
           "仅引用实际玩过的游戏结构，不采用作者建议的具体路径。", "firsthand"),
    source("GLOBE", "官方画面：能看云纹的行星",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3080070/0fa8e7bb7f4e7b15436a027c947d64daea5d5968/ss_0fa8e7bb7f4e7b15436a027c947d64daea5d5968.1920x1080.jpg?t=1792580072",
           "明亮蓝白行星、航迹/轨道点，红色深空。",
           "Steam Windows 抢先体验本体的官方画面。"),
    source("GROUND", "官方画面：地表房屋与门外小人",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3080070/e5a8c296a717193239f86fde89cbf87fd039a1a9/ss_e5a8c296a717193239f86fde89cbf87fd039a1a9.1920x1080.jpg?t=1792580072",
           "褐色地表，门内两间屋子、家具和发光站位，门外有石块和紫色物件。",
           "Steam Windows 抢先体验本体的官方画面。"),
    source("BASE", "官方画面：成组住处和绿地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3080070/7d6a2538ef391c356e917a205eeec59670ef9c8c/ss_7d6a2538ef391c356e917a205eeec59670ef9c8c.1920x1080.jpg?t=1792580072",
           "围着田块的室内格局，住处、电灯与走廊的排列。",
           "Steam Windows 抢先体验本体的官方画面。"),
    source("MAP", "官方画面：星点连线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3080070/957904a5220e2e3129081bcc6994ef069044afb7/ss_957904a5220e2e3129081bcc6994ef069044afb7.1920x1080.jpg?t=1792580072",
           "绿色深空，紫色发光节点和星座式连线。",
           "Steam Windows 抢先体验本体的官方画面。"),
    source("SHIP", "官方画面：一艘可见室内的母舰",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3080070/6bf2af0f0517d79597cde60fed7b64716a9eb276/ss_6bf2af0f0517d79597cde60fed7b64716a9eb276.1920x1080.jpg?t=1792580072",
           "母舰俯视剖面分房间，中段走廊和各室摆件。",
           "Steam Windows 抢先体验本体的官方画面。"),
    source("NEB", "官方画面：青色星区远景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3080070/be214cc3ef554a76371ff5bdc7c8aff2d7a3952d/ss_be214cc3ef554a76371ff5bdc7c8aff2d7a3952d.1920x1080.jpg?t=1792580072",
           "具有光纹的蓝绿星云与跨区域连线。",
           "Steam Windows 抢先体验本体的官方画面。"),
]


GROUPS = [
    ("开哪个游戏档", "两个具体故事和沙盒三路给选择", [
        ("间隙原点还是沙盒", "进过开局选单后，你更想开哪种档？",
         [("开间隙原点，跟着角色落地", "s"), ("开自定义沙盒，自己定星区", "i")], "PC STORY"),
        ("母舰或新泰拉", "选过地面和母舰开局，你更想从哪起？",
         [("从新泰拉的几间房往外扩", "y"), ("从母舰出发看星图", "w")], "PC STORY SHIP"),
        ("开始听说泰拉王国", "开篇提到旧泰拉王国，你先关心什么？",
         [("追一下旧王国留下的故事", "s"), ("看看新泰拉上自己能去哪儿", "w")], "PC"),
    ]),
    ("地表先落一处", "用会见到的房间、田和拐角观察", [
        ("门外先做什么", "新泰拉第一间基地屋旁还有空地，你会？",
         [("先规划生活区的邻屋", "y"), ("先看这片地表还能采集什么", "w")], "PC GROUND"),
        ("田块旁边", "基地里绿田与走廊靠得很近，你想先看？",
         [("看看是不是能再放一块田", "y"), ("留意整排房间的布局", "a")], "BASE"),
        ("蓝图切到施工", "有一张房间蓝图在菜单里，你会？",
         [("放下这张试试格局", "creative_edit_trial"), ("先看看现在有什么可用材料", "management_status_review")], "MAN PC"),
    ]),
    ("田里与库存", "真实游戏分栏、产量与养成安排", [
        ("水培还是土种", "新版水培与种植区的栏位一样，你会？",
         [("打开两边看看有什么差别", "p"), ("先处理最常用那一片", "t")], "UP"),
        ("生产报告打开了", "基地汇总里生产和消耗是两列，你先看？",
         [("看什么最近最缺", "y"), ("看看刚添的活有没有产生效果", "feedback_engine")], "CN"),
        ("看见地表矿点", "基地附近冒出能采集的标记，你先做？",
         [("翻一眼自己现在的库存", "management_status_review"), ("先看看地表还有没有别的东西", "w")], "UP PC GROUND"),
    ]),
    ("星图怎么转", "跟星图截图和地图面板形成不同真实取舍", [
        ("紫色点亮", "星图连线中一个紫点特别亮，你会？",
         [("点它看附近是什么地方", "w"), ("先找自己打算去的星点", "q")], "MAP MAN PC"),
        ("云纹面前", "界面能看见一整颗带云纹的行星。",
         [("先把目标点在星图上认清", "navigation_information_review"), ("停一下看行星的云和边缘", "a")], "GLOBE"),
        ("看青色星云", "星区缩远后出现一大片青色，你先看？",
         [("沿连线找一个没去过的地方", "w"), ("看看最亮的星云纹路", "a")], "NEB MAP"),
    ]),
    ("去看看怪地方", "已确认的关卡类型和任务地图之间取舍", [
        ("回头看旧站", "星图上多出一座旧空间站，你会？",
         [("去看看档案有没有旧王国线索", "s"), ("先看星站模型和介绍图", "a")], "PC UP"),
        ("沙漠还是雪原", "沙漠基地稳定后，你下站想去哪？",
         [("去没看过的雪地", "w"), ("先把当前基地再理顺", "y")], "PC"),
        ("通知页一起看", "PC 星图上任务和通知都能打开。",
         [("去看进度里自己领过的事", "q"), ("看看有什么新地点提示", "w")], "MAN"),
    ]),
    ("运输一批东西", "用确定的窗口和结果说轻量经营", [
        ("两段运输时长", "星图运输显示分段用时，你最想先看？",
         [("对一下哪段时间更长", "navigation_information_review"), ("看最后送到的是什么地方", "w")], "UP"),
        ("运谁还是运货", "PC 运输页显示人员和货物，你先核哪边？",
         [("先点人员名单", "r"), ("先整理货物清单", "y")], "UP"),
        ("货到了该看哪", "运输到达后，你最想先打开什么？",
         [("看看目标基地的屋子", "w"), ("看看这一批货的状态", "management_status_review")], "UP PC"),
    ]),
    ("母舰各舱", "区别母舰与地表基地，写看布局、住处和人", [
        ("中间走廊", "打开母舰的俯视剖面，你先看？",
         [("从走廊认每间舱室", "navigation_information_review"), ("看看最喜欢哪间的摆设", "a")], "SHIP"),
        ("安排床位", "新版要手动安排普通床位，你先留意？",
         [("看看几间住处怎么分", "y"), ("看名单上谁还没安排", "r")], "UP BASE"),
        ("第一个角色面板", "打开队员详情，属性和人物都在一页。",
         [("先认这个角色的种族和形象", "r"), ("先看现在有哪些能用的能力", "management_status_review")], "UP CN"),
    ]),
    ("忙到哪一步", "从页面阅读取舍切回游戏场景", [
        ("手册有目录", "忘了一个操作，游戏内手册能搜也能按目录看。",
         [("按关键词直接定位这一项", "navigation_information_review"), ("翻翻它附近几篇图文", "p")], "MAN"),
        ("商品旁边一个图标", "游戏商队来了，商品有详情可点。",
         [("看一个自己没见过的东西", "c"), ("找这次基地缺的那类", "q")], "CN UP"),
        ("库存看到一格", "新泰拉的房间刚能交付，你想先做？",
         [("再看一眼基地哪些材料够", "management_status_review"), ("走近看完工的屋子什么样", "a")], "PC GROUND BASE"),
    ]),
    ("回想开局", "分出故事、开布景和角色三种回顾", [
        ("新泰拉落地那天", "回想刚到新泰拉，最清楚的是？",
         [("看见第一处地表能建基地", "y"), ("听到间隙原点的那段背景", "s")], "PC STORY"),
        ("第一次从母舰出发", "回想母舰开局你曾留意的画面，记得哪？",
         [("一个个能看见内里的舱", "a"), ("故事就从这一艘船开始", "s")], "SHIP STORY"),
        ("回忆起第一块地", "回想新泰拉第一次看见自己的房子，你喜欢？",
         [("小屋和外面不同的光", "a"), ("从无到有搭起空间的感觉", "g")], "GROUND PC"),
    ]),
    ("回想星图体验", "真实地貌、导航和景色都能回答", [
        ("行星的白纹", "想起刷开星图那一眼，你首先记得？",
         [("行星上那圈白色云纹", "a"), ("那条航迹绕过的点", "w")], "GLOBE"),
        ("连成几颗星", "回想以前翻星图，哪样更有印象？",
         [("命名不同的星点终于连出一路", "p"), ("发光的细线和背后星云", "a")], "MAP NEB"),
        ("在沙地之外", "去过非沙漠行星后，什么最让你记住？",
         [("第一次看到另一套地貌", "w"), ("换个地方后又能试一套经营", "i")], "PC"),
    ]),
    ("回想基地怎么长出来", "布局、报表、放松和成长区分到可见空间", [
        ("屋子越来越多", "回看地表已经有一排屋，什么让你最满意？",
         [("基地慢慢有了自己的形状", "a"), ("之前缺的房间逐个补齐", "y")], "BASE PC"),
        ("水培栏记忆", "想起你对完新版种植和水培的那次，最在意？",
         [("两个栏位看着顺多了", "feedback_engine"), ("终于把想养的那片种起来", "g")], "UP"),
        ("田旁留的路", "回想绿田旁那排走道，你还有印象？",
         [("房和地之间留出的空间", "a"), ("小基地连得顺手之后的感觉", "y")], "BASE"),
    ]),
    ("回想日常调度", "用已实现的手册、运输和贸易作为记忆点", [
        ("商队那次你看了很久", "回忆你见过的游戏商队，你先记住什么？",
         [("货架上一件以前没见过的东西", "c"), ("终于凑齐自己需要的一样料", "q")], "CN"),
        ("查过一条运送单", "想起一回看运输页，你最喜欢哪样？",
         [("从两个区之间把东西送到", "y"), ("沿星图认识了一个目的地", "w")], "UP"),
        ("手册里找过", "回顾第一次翻操作手册，你觉得有趣的是？",
         [("一步步看图学会了自己的任务", "t"), ("顺着目录看到之前不知道的玩法", "i")], "MAN"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ORDNEWS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ORDNEW_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只问玩家如何取舍本作的虚构经营内容，分数、地图和生产配置不参照现实活动。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="orderthenewdawnsteam", title="秩序：新曙光", game_ids=["steam-3080070"],
    scope="Outer Space Workshop 已公开的 Steam Windows 抢先体验本体，按游戏内殖民地和母舰布局、星图、运输、贸易、图面和角色菜单作答",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Windows 单人 Steam 2026-10-16 公开 EA，2026-11-30 Steam 官方公告 v0.9.0024。简中《秩序：新曙光》，英文 Order: The New Dawn。",
        "Steam 版与移动端分开。中文开发者公告有 PC 指定功能，题不采用手机独享界面、未上线功能、试玩或创意工坊。",
        "少数题需要曾用运输／后来补丁，有核心殖民地或普通场景作同槽替换。",
    ],
    modes=[dict(id='default', label="秩序：新曙光 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
