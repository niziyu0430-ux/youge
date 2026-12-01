"""幻海奇航 Steam 原生 PC 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MYSTMAR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《幻海奇航》原生 Windows 正式本体",
           "https://store.steampowered.com/app/3137240/?l=schinese",
           "Ze_Yu、烟熏渔，单人 Windows，探索地图与岛、看藏宝图、港口经营、岛间商品和舰队。",
           "同名手游活动不是该 App。"),
    source("DEV", "泽渔《幻海奇航》正式发售署名公告",
           "https://game.3loumao.org/935661117",
           "开发者署名，船坞、帆船图案与装饰、国王号、商品特产、酒馆和水手、藏宝图鉴定、旅店休息。",
           "只取玩家能看到的道具、叙事与 UI。"),
    source("VER", "Ze_Yu 的 Steam 已公开版本公告",
           "https://steamcommunity.com/app/3137240/allnews/",
           "1.0.70 国王岛中式帆船；1.0.68 石狮与灯笼和盆景，1.0.66 商品日志、1.0.65 背包锁、1.0.62 船员筛选，1.0.59 航海视角和地图备注。",
           "更新功能以玩家确实用过为条件，同槽保留常规替换。"),
    source("PORT", "官方实机：有石像的晴天港口",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_319c366bf1f667296cabc57e27089321eb2d39aa.1920x1080.jpg?t=1753847222",
           "岛镇有白色石像和树，右栏岛屿信息、下方港口菜单。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("CHURCH", "官方实机：教堂的灯和座位",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_082a817f1b9374c42bf71468a0f25852bc7e0b24.1920x1080.jpg?t=1753847222",
           "教堂木座椅、长地毯、吊灯与可见角色提示。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("BOAT", "官方实机：船只改造页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_65b18dc1783e7451962d53fc5aa6880eba9bd002.1920x1080.jpg?t=1753847222",
           "红白风帆的船停在码头、左上「船只改造」和下面的菜单。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("STORE", "官方实机：商柜出售页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_e0d982429d6e97b0965e19248454f6b7f97bef1e.1920x1080.jpg?t=1753847222",
           "商品格、问号、物品预览与出售界面。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("MAP", "官方实机：海图上的问号和说明页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_a57ea294522e9063c18f2bebdffd87bf1c042228.1920x1080.jpg?t=1753847222",
           "显示不同岛、问号和右侧可读的记录纸，航海本体的地图。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("LOG", "官方实机：商品日志",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_125cfdc9433be7bc585d36057e518cf21ceeb041.1920x1080.jpg?t=1753847222",
           "打开的书，左页多个商品图标和右页数据，岛屿为底图。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("NIGHT", "官方实机：夜色里的港湾及对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_b2faeaa73a74de4c3f273b30c13c6f05cd85606b.1920x1080.jpg?t=1753847222",
           "海湾、星点、远处镇子与游戏对话、右侧选择按钮。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
    source("SAILS", "官方实机：装饰与帆面图案",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3137240/ss_508d1bc360e188579f6f603e6420dc0a559fa17e.1920x1080.jpg?t=1753847222",
           "港口中的黑帆预览、左侧外观清单、右侧图案及多条颜色条。",
           "同 App Windows 本体官方截图，取游戏内可见道具、页面和场景。"),
]


GROUPS = [
    ("在港先去哪", "从实际岛镇菜单和 NPC 进入", [
        ("白石像边", "到港碰见白色石像，你先去哪里？",
         [("看看港镇的楼和广场", "w"), ("先翻岛屿信息这栏", "navigation_information_review")], "PORT"),
        ("船坞还是酒馆", "你刚靠港，想先看看船还是人？",
         [("去船坞翻现有船的页面", "b"), ("去酒馆看看有哪些水手", "r")], "DEV PC"),
        ("教堂开着门", "看见游戏教堂里亮着灯，你会？",
         [("进去看看人和陈设", "w"), ("继续办这次到港想做的事", "q")], "CHURCH PC"),
    ]),
    ("手里只有一艘小船", "用经过核实的选择体现独特外观和成长", [
        ("红白帆", "船只改造页里是红白帆，你先看哪？",
         [("看看整艘船的颜色合不合", "a"), ("先翻自己现在能改的项目", "management_status_review")], "BOAT"),
        ("自己画一张帆", "船坞里可以换自己设计的图案，你想？",
         [("试一个没用过的图案", "creative_edit_trial"), ("先沿用已经辨得出来的样子", "r")], "SAILS DEV"),
        ("国王号收进船队", "主线收过国王号以后，你想做什么？",
         [("去船坞看看它的外观", "a"), ("回看一路开惯的那艘船", "r")], "DEV"),
    ]),
    ("开海图时先找哪边", "海图、藏宝图和记录有不同用处", [
        ("海图冒个问号", "海图上有个新问号，你要？",
         [("去看看那里是什么", "w"), ("先读自己写在旁边的航程备注", "game_recording")], "MAP VER"),
        ("鉴定后的线索", "刚在酒馆鉴定一张藏宝图，你先做？",
         [("把图上给的线索弄清楚", "p"), ("沿现有旅程先看看附近岛", "w")], "DEV PC"),
        ("两座岛都想去", "海图上看见熟港和一个还没去的岛。",
         [("去没见过的岛上看看", "w"), ("先把熟港的待办做完", "q")], "MAP PC"),
    ]),
    ("商品页怎么读", "只问虚构经营菜单和图册偏好", [
        ("日志两页", "商品日志一开，你先看哪边？",
         [("先看有哪些商品图没认过", "c"), ("先看某样东西在港口的记录", "management_status_review")], "LOG VER"),
        ("问号商品格", "商柜有几格显示问号，你会？",
         [("留意自己还没认全的几类", "c"), ("看看已认得的物品说明", "p")], "STORE"),
        ("特产在账本", "登岛后特产出现在日志里，你会？",
         [("停下来看看本地添了什么", "c"), ("先接着逛港口，等会儿再翻", "pace_flexible")], "VER LOG"),
    ]),
    ("招募和看人", "界面历史支持水手、筛选和不同名单", [
        ("酒馆第一个人", "第一次逛酒馆招水手，你先找？",
         [("看看自己船上还少哪种人", "y"), ("看看哪个人物更想认识", "r")], "DEV"),
        ("船员表太长", "船员页能按稀有度和空闲筛选，你先用哪边？",
         [("先看有哪些人目前空闲", "management_status_review"), ("按稀有度看见过的各种人", "c")], "VER"),
        ("又一名水手", "确认招进一名新水手后，你接着做什么？",
         [("去船员栏多看他一眼", "r"), ("先想队伍多一人怎么安排", "y")], "DEV VER"),
    ]),
    ("选一处当作落脚", "岛屿信息、船和休息都有对应题", [
        ("岛屿资料在右栏", "靠近可经营的岛，页面右栏是资料。",
         [("想想把这岛当下一处落脚地", "y"), ("沿岛边看过景色就继续走", "w")], "PORT PC"),
        ("旅店门口", "进港时旅店能休息，酒馆也还没逛。",
         [("先进旅店，早些结束这一趟", "h"), ("再逛一会儿酒馆看看人", "r")], "DEV"),
        ("教堂还有人", "教堂里能看到几个人在长椅边，你会？",
         [("靠近看看有什么对白", "s"), ("多看看地毯和灯的颜色", "a")], "CHURCH"),
    ]),
    ("在船里留什么", "游戏内收藏、装饰和空间整理", [
        ("背包锁", "背包一件喜欢的物件出现锁定键，你会？",
         [("把它锁住留着", "c"), ("先让它跟平常物件一起放", "pace_flexible")], "VER"),
        ("灯笼和盆景", "如果你玩过有灯笼和盆景的版本，你先摆？",
         [("摆灯笼，喜欢亮一点", "a"), ("摆盆景，喜欢清静角落", "h")], "VER"),
        ("颜色条预览", "帆的图案定下了，旁边还有几条颜色条。",
         [("再试一轮喜欢的配色", "creative_edit_trial"), ("保留这一版，回港口看全船", "a")], "SAILS"),
    ]),
    ("决定今天玩到哪", "普通场景风景、航海日志或虚构委托", [
        ("夜港还亮着", "海湾天黑了，镇子还有几处亮着。",
         [("留在湾里看看夜景", "h"), ("按目前路线往下走", "q")], "NIGHT MAP"),
        ("酒馆还有委托", "酒馆看到新的普通委托，你会？",
         [("先看看题头和说的是谁", "s"), ("看做完能不能顺路认个新港", "w")], "DEV PC"),
        ("记录留在哪里", "打开海图能给地图留备注，你会写什么？",
         [("记住一处下次还想去的岛", "w"), ("记下这趟要接着做的事", "game_recording")], "VER MAP"),
    ]),
    ("回想船坞一眼", "可见装饰和从小船起步的具体回忆", [
        ("自己的帆样", "想起自己配过的船帆，哪点印象深？",
         [("一眼能认出是我的船", "r"), ("配色和图案慢慢对上了", "a")], "SAILS DEV"),
        ("红帆一回头", "回想船坞里红白的大船，你先记得？",
         [("风帆配上岸边颜色", "a"), ("在面板里试过几次外观", "creative_edit_trial")], "BOAT"),
        ("第一艘小船", "想起开局那艘小船，你最喜欢它带来的？",
         [("刚能去新海域看看的感觉", "w"), ("过了几段以后船队真变了", "g")], "DEV PC"),
    ]),
    ("回想港口和人", "分别回顾教堂日景、夜港与船员", [
        ("教堂这一幕", "想起教堂那条地毯和长椅，你更记得？",
         [("屋里的灯和颜色", "a"), ("坐在那里或说过话的人", "r")], "CHURCH"),
        ("夜里的镇子", "回想港湾天黑的时候，你先想到？",
         [("海面和岸上的灯", "a"), ("那段出来说话的人", "s")], "NIGHT"),
        ("酒馆选过谁", "想起你招进来的第一个水手，哪点最清楚？",
         [("这个人怎样进入自己的旅程", "r"), ("自己第一次把船员栏收拾齐", "y")], "DEV VER"),
    ]),
    ("回想翻过的纸页", "从已经用过的日志、海图、宝图等选动机", [
        ("看过一次商品日志", "想起那个打开的商品日志，什么更有意思？",
         [("认出了某个岛独有的东西", "c"), ("发现到过的港口慢慢连成线", "w")], "LOG VER PC"),
        ("问号后来解开", "当时去过海图上的问号，你更记得？",
         [("猜到是哪类地方之后的满足", "p"), ("看到岛突然从海上露出来", "w")], "MAP PC"),
        ("从线索到宝藏", "回想跟着一张藏宝图走过，你最喜欢？",
         [("摸清图上提示的过程", "p"), ("去了一座原来没去的岛", "w")], "DEV PC"),
    ]),
    ("回想想把什么留下", "在不同的实际成果与自主路线中给选择", [
        ("哪类好看", "玩过船身装饰后，你最想留下哪样？",
         [("当时定下的那套活泼颜色", "a"), ("自己试过的几种变化", "creative_edit_trial")], "SAILS DEV"),
        ("想起一个港", "回忆最常去的港，有什么让你愿意回来？",
         [("那里有自己会认的几个店", "w"), ("回去能轻松看看海和城", "h")], "PORT PC"),
        ("最想续哪件事", "想起已玩过的那片海，你最愿意续？",
         [("把剩下的船队和小岛整理好", "y"), ("去找一座没见过的岛", "w")], "PC DEV"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MYSTMARS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MYSTMAR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只描述玩家在虚构海域中的活动和界面偏好，不讨论现实航海、施工、作战或交易方法。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="mysticalmaritimeadventuresteam", title="幻海奇航", game_ids=["steam-3137240"],
    scope="Ze_Yu、烟熏渔的原生 Steam Windows 单人正式本体；实际船坞外观、港口、商品日志、地图、船员、岛上景物及虚构藏宝图",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简中《幻海奇航》，英文 Mystical Maritime Adventure；2024-12-06 Windows 正式发行，开发组最后一条所见 Steam 版本为 2025-01-28 1.0.70。",
        "不混同名手游活动和试玩。有关国王号或新版装饰的问题均有普通小船／港口替换。只问游戏内外观、商品与角色，无实际海战技术、战争或现实盈利机制。",
    ],
    modes=[dict(id='default', label="幻海奇航 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
