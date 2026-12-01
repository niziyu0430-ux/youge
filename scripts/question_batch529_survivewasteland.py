"""废土求生日志的 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SWLG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "HotPlay Studio 的 Steam 简中本体",
           "https://store.steampowered.com/app/4971130/Survive_Wasteland_Her_Me/?l=schinese",
           "同种装备合成、满级分支、虚构锁定属性、随机章节、副官培养、避难所升级、章节推进。",
           "仅采用 Steam 单人本体和纯游戏菜单。"),
    source("speed", "正式更新 · 倍速、格子旋转与探索",
           "https://steamcommunity.com/games/4971130/announcements/detail/1847286114035257",
           "关卡 1×/2× 切换；可旋转背包格板；探索模式另有金币。",
           "更新说明格板可转，设备不执行同样的操作。"),
    source("endless", "正式更新 · 无尽解锁",
           "https://steamcommunity.com/games/4971130/announcements/detail/1847920302243966",
           "无尽模式改为通关第四章后解锁，并修正退出时的银币、方格保存。",
           "无尽作为可换选项，不要求游玩。"),
    source("rail", "官方图 · 水岸轨道旁的方形基地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/377be05f717c8e75fffd6988969e8e937000f054/ss_377be05f717c8e75fffd6988969e8e937000f054.1920x1080.jpg?t=1795702558",
           "轨道、岸线、顶部波次、中心方格及底部卡片。",
           "只用美术、UI 及非真实布局。"),
    source("sand", "官方图 · 深褐荒地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/67f2276c85f75de7afeda43effd887d7dab81cf8/ss_67f2276c85f75de7afeda43effd887d7dab81cf8.1920x1080.jpg?t=1795702558",
           "边缘阴影、中心红色方格、顶部 5/10 波。",
           "只用场景和计数。"),
    source("ice", "官方图 · 蓝冰边界",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/41c3219672b6f454bef3cd2ff974bd8d217a0bc2/ss_41c3219672b6f454bef3cd2ff974bd8d217a0bc2.1920x1080.jpg?t=1795702558",
           "白蓝冰地、冰场中心基地、顶部 2/10、右侧统计入口。",
           "不推断冰地装备有真实效果。"),
    source("light", "官方图 · 冰地的蓝色光线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/a4f9dc37a1a2ff08a60486d535f9162882c249fa/ss_a4f9dc37a1a2ff08a60486d535f9162882c249fa.1920x1080.jpg?t=1795702558",
           "蓝色斜线、不同颜色游戏卡片、场地的白色边缘。",
           "只问游戏视觉变化。"),
    source("item", "官方图 · 装备升级面板与底栏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/ca9d59c9f1e5ddafc7599fa78ed917d4c9cdd3f9/ss_ca9d59c9f1e5ddafc7599fa78ed917d4c9cdd3f9.1920x1080.jpg?t=1795702558",
           "等级锁、碎片与升级按钮、避难所和出战等导航。",
           "保留通用等级和导航信息，不转述武器名称参数和伤害。"),
    source("adjutant", "官方图 · 副官页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/3dea3638c0b75098a59c80ccad8fe0c16dbc6cb4/ss_3dea3638c0b75098a59c80ccad8fe0c16dbc6cb4.1920x1080.jpg?t=1795702558",
           "刘妙琳、陈源源、希希等普通角色卡，三项图标和锁、下方副官与避难所栏。",
           "只问角色、游戏图标和页面外观，不问随机刷新概率和付费。"),
    source("tech", "官方图 · 选择科技卡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4971130/cb5619c94f46a8d3873c4769350e81caa71840eb/ss_cb5619c94f46a8d3873c4769350e81caa71840eb.1920x1080.jpg?t=1795702558",
           "绿色蓝色科技卡，明确显示词条颜色提示、右侧统计。",
           "不转述攻击或实物做法。"),
]


GROUPS = [
    ("盘中还有几格", "通过本作确证的格板旋转、设备和边框做取舍。", [
        ("旋过来的格板", "拿到一块转得动的格板，你会？",
         [("试个新朝向把空位补齐", "p"), ("先按当前样子放进背包", "t")], "speed store"),
        ("同级两张卡", "背包来了同种设备，你会？",
         [("合成看看能不能多腾一格", "y"), ("暂时留着两张分开用", "b")], "store rail"),
        ("边上有一格", "基地边还剩一个小空位，你怎么用？",
         [("放现在就能塞进去的小卡", "p"), ("先保留空位，等适合的卡", "y")], "store sand"),
    ]),
    ("局内科技弹出", "用实际颜色、效果范围和统计取舍。", [
        ("一绿两蓝", "科技出现一张绿卡两张蓝卡，你先看？",
         [("对一下已装入的游戏设备", "b"), ("把两个蓝标逐个看明白", "navigation_information_review")], "tech store"),
        ("一起加还是单项", "科技有全体加成和单项加成，你会？",
         [("选覆盖现有大部分卡片的", "y"), ("选我刚才想试的那一项", "i")], "tech"),
        ("选过以后", "科技卡选完了，你会先？",
         [("看统计能不能看出变化", "f"), ("继续下一波，等多试些再看", "pace_flexible")], "tech ice"),
    ]),
    ("满级和未满级", "通过已有虚构分支、锁与碎片做决定。", [
        ("分两道进化", "设备满级拆成两条进化，你先做什么？",
         [("先试没有玩过的一条", "i"), ("先看哪条更贴手上的搭配", "b")], "store item"),
        ("设备页灰色条", "详情里好几条灰着，你会？",
         [("看一眼要几级才亮", "navigation_information_review"), ("先养其它有条件升级的设备", "g")], "item store"),
        ("同种卡没收够", "同种卡缺一点才能合起来，你想？",
         [("留给这件，接着凑齐再合", "c"), ("把注意力换到其它能长的卡", "g")], "store item"),
    ]),
    ("副官和避难所", "使用不同起点可见的局外菜单。", [
        ("副官和避难所栏", "回到主界面，你先点哪个？",
         [("去避难所看看能升哪项", "y"), ("打开副官，看看人物卡", "r")], "store adjutant item"),
        ("刘妙琳卡亮着", "副官页看到刘妙琳卡亮着，你先？",
         [("看看旁边三张技能卡", "b"), ("先把另外几位的名字认一下", "c")], "adjutant"),
        ("差一次养成", "局外资源只够一次成长，你更想？",
         [("把资源放进避难所的进度", "y"), ("把常用副官继续养起来", "g")], "store adjutant"),
    ]),
    ("这轮快还是慢", "用真实的倍速、暂停感和反馈做安排。", [
        ("转到二倍", "常见的波次开始重复，你会？",
         [("切二倍，到新一波再仔细看", "pace_flexible"), ("保持一倍，看每一步进度", "f")], "speed"),
        ("刚进冰地", "第一次进冰地，你打算用哪档速度？",
         [("先用一倍慢慢看新画面", "w"), ("先用二倍看看这一段有几波", "q")], "ice speed"),
        ("第一波跳分", "第一波结束时，你先看什么？",
         [("看顶部怎么记进度", "f"), ("看底下改了几张卡", "management_status_review")], "tech rail"),
    ]),
    ("真实章节和模式", "新手早期、探索与无尽的选择。", [
        ("四章无尽解锁", "打完第四章看见无尽，你会？",
         [("马上开一轮看能到哪儿", "k"), ("继续玩有编号的章节", "q")], "endless store"),
        ("探索与普通关", "要攒点游戏金币，你先玩什么？",
         [("打开探索模式跑一关", "g"), ("继续做已有章节目标", "q")], "speed store"),
        ("前面没过关", "前期一关没过，你打算？",
         [("用拿到的资源升级避难所", "y"), ("把手上背包再排一次重来", "p")], "store"),
    ]),
    ("真实地图和色调", "使用不同背景与实际界面。", [
        ("轨道从身边过", "地图有条轨道从基地边过去，你先看？",
         [("看看轨道和水岸接到哪里", "w"), ("看右边的统计变化", "f")], "rail tech"),
        ("整片冰面", "切进一片蓝冰时，你第一眼看？",
         [("先看清冰面周围露出的东西", "a"), ("先认顶部的波数提示", "q")], "ice"),
        ("红格压在褐地", "深褐荒地里看到中心红格，你更注意？",
         [("场景暗边和红色框对比", "a"), ("辨清背包里哪些格已经用上", "p")], "sand store"),
    ]),
    ("打完的下一步", "下一章、统计或养成三条真实路线。", [
        ("回出战菜单", "结束后在出战、避难所之间，你先点？",
         [("点出战接着完成章节", "q"), ("先去避难所看看升级要求", "management_status_review")], "item store"),
        ("快到十波", "看已经接近 10 波，你还想？",
         [("先把这一局做完再停", "q"), ("特意看一下右侧统计作为参考", "f")], "ice rail"),
        ("下一局仍给随机卡", "知道下一轮出现的卡不同，你要？",
         [("再进一轮试新布局", "i"), ("先把一个局外成长点补上", "g")], "store"),
    ]),
    ("画面回顾", "对冰面、灯牌和方格对比作具体回看。", [
        ("蓝斜线擦过冰", "冰地那轮，哪点最留在脑子里？",
         [("画面蓝得很亮，边缘仍看得清", "a"), ("游戏反馈一亮，容易认出哪里变了", "f")], "light ice"),
        ("副官背后的霓虹", "回想副官页，你记得什么？",
         [("是红蓝霓虹里的那张角色图", "a"), ("是一排头像和每个人自己的图标", "r")], "adjutant"),
        ("轨道和岸边", "回想轨道、水岸和基地同时入画，你最常想起？",
         [("那种拼在一块的废土画风", "a"), ("场景有变化，中心格盘依然好认", "f")], "rail"),
    ]),
    ("整理背包回顾", "从实装格子旋转、合并和色条回想吸引力。", [
        ("后来可以转格板", "格板能转之后，你更爱哪点？",
         [("之前空着的角落有机会拼满", "p"), ("能把格盘试成不同形状", "i")], "speed store"),
        ("合起两张卡", "把同种卡合起来时，什么让你开心？",
         [("背包的空间腾出来了", "y"), ("合成结果马上有反馈", "f")], "store"),
        ("科技标色", "科技页有紫、蓝、绿提示，你喜欢？",
         [("颜色标示一亮就能分辨", "f"), ("熟悉的卡有机会再往上养", "g")], "tech"),
    ]),
    ("一天一天的成长", "对局外实际提升、普通速度和新角色回顾。", [
        ("避难所变化", "升过避难所之后，什么让你最在意？",
         [("把局外进度稳稳往前推", "y"), ("再进章节能确认这一项有没有差别", "f")], "store"),
        ("认识几个副官", "解锁过不同副官，为什么多看一会儿？",
         [("能继续认识之前灰着的人物", "c"), ("同一个岗位可以试不同技能组合", "b")], "adjutant store"),
        ("用过二倍", "用过二倍以后，你最喜欢？",
         [("相同的波次时间可以缩短", "pace_flexible"), ("可以换速度看清自己在意的那段", "f")], "speed"),
    ]),
    ("再打开这本日志", "三种本体持续参与的实际理由。", [
        ("无尽多撑一段", "试过无尽还想回去，通常因为？",
         [("想比上一轮多撑一段", "k"), ("想看另一副牌能摆出什么", "i")], "endless store"),
        ("还没进新章", "隔几天想再开关，你更期待？",
         [("章节还差一处没打通", "q"), ("想看接下来是不是换一种场景", "w")], "store rail ice"),
        ("进化还差一阶", "看着设备离进化还差一级，你想的是？",
         [("先记住那项还没完成的收藏", "c"), ("想看看它合进自己的格盘会怎样", "b")], "item store"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SWLGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SWLG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的网格解谜、局外菜单、虚构升级、画面和进度节奏偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="survivewastelandhermesteam", title="废土求生日志", game_ids=["steam-4971130"],
    scope="HotPlay Studio 的 2026 年 Steam Windows 原生单人《废土求生日志 / Survive Wasteland: Her & Me》，含已正式提供的便利功能。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "与《末日方舟》和《雷霆战车》分开。只问抽象设备卡、人物面板与可见场景，不问真实末日、感染、武器和金钱。",
        "无尽、探索和副官留普通章节、避难所及局内选择替换。",
    ],
    modes=[dict(id='default', label="废土求生日志 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
