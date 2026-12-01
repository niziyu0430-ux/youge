"""尖牙乐园 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'FANGTOP_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《尖牙乐园》简中正式本体",
           "https://store.steampowered.com/app/3010170/Fangtopia/?l=schinese",
           "原生 Windows 单人，四种正式模式的简中名，随机牌堆、地标目标、友好怪物、剪贴簿、无时间压力和榜单。",
           "产品日期 2026-10-26；特殊模式、活动和榜单不做常规答题前置。"),
    source("MAIN", "Secret Mode 正式发行公告",
           "https://wearesecretmode.com/news/fangtopia-launch",
           "Windows 正式上线，有限地块、配边计分、解锁地标和剪贴簿，已有三款首发模式。",
           "原发行公告，后续已实装第四模式另有证据。"),
    source("CRE", "Secret Mode 创意模式免费更新",
           "https://wearesecretmode.com/news/fangtopia-creative-mode",
           "2026-11-26 Steam 本体无限地块和时间，没有高分要求，可布置已经解锁的怪物和地标。",
           "更新后的创意题有早期常规版本替换。"),
    source("RULE", "Absolutely Games 开发者撰写的核心机制说明",
           "https://blog.playstation.com/?p=422455",
           "开局城堡，匹配相邻地边得分；风车、喷泉；地标目标补牌；山中雪怪和海上传送门；幽冥模式可换块并有河流与成组地块。",
           "只采用与 Steam 本体材料印证的跨平台共同玩法，不引用主机独有输入。"),
    source("CREATURE", "Absolutely Games 官方 Steam 生物说明及上线公告",
           "https://steamcommunity.com/app/3010170/",
           "森林狼人与偏爱山脉的雪怪、海上传送门及栖息地。",
           "区分虚构怪物与真实动物，不采用试玩活动。"),
    source("HEX", "官方板面：粉色海与预览地块",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3010170/e556b80f3398ca66a79d33c21b399ec560c533bd/ss_e556b80f3398ca66a79d33c21b399ec560c533bd.1920x1080.jpg?t=1795686720",
           "粉紫海、六角浅线、右下瓷砖牌堆、传送门、右上分数。",
           "Steam Windows 本体的官方板面示例，只采用可见元素。"),
    source("RAIL", "官方板面：幽灵列车和山区轨道",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3010170/0267b1490d20aa8f02e1deb856e906bb698b1687/ss_0267b1490d20aa8f02e1deb856e906bb698b1687.1920x1080.jpg?t=1795686720",
           "绿色发光列车、分岔轨道、周围山林和整块盘面。",
           "Steam Windows 本体的官方板面示例，只采用可见元素。"),
    source("MAZE", "官方板面：迷宫旁边的田野",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3010170/55f5ee6acc3b83bd8ecbc426ce849dc091dcae0a/ss_55f5ee6acc3b83bd8ecbc426ce849dc091dcae0a.1920x1080.jpg?t=1795686720",
           "田野与疏林连接，右下迷宫样圆形地标，明暗变化。",
           "Steam Windows 本体的官方板面示例，只采用可见元素。"),
    source("TRAINCOAST", "官方板面：海岸旁的绿色列车",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3010170/fdb83e7c9fa864177c3df9a0f019976951af5221/ss_fdb83e7c9fa864177c3df9a0f019976951af5221.1920x1080.jpg?t=1795686720",
           "幽灵列车驶过沿岸曲线，右边山峰形成边沿。",
           "Steam Windows 本体的官方板面示例，只采用可见元素。"),
    source("SHAPES", "官方板面：展开双翼形地形",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3010170/4e3f8aad64d37e85e250a248e16958da8afbef83/ss_4e3f8aad64d37e85e250a248e16958da8afbef83.1920x1080.jpg?t=1795686720",
           "设计的双翼状轮廓，有中央区域与左右张开的森林。",
           "Steam Windows 本体的官方板面示例，只采用可见元素。"),
    source("RINGS", "官方板面：绿色背景的环岛",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3010170/fa67980471ad3e4ff2a6c90de12b59248f6a9b42/ss_fa67980471ad3e4ff2a6c90de12b59248f6a9b42.1920x1080.jpg?t=1795686720",
           "一圈又一圈的闭合形状、突出边缘和中央区域。",
           "Steam Windows 本体的官方板面示例，只采用可见元素。"),
]


GROUPS = [
    ("第一块放哪", "从常规开局的城堡与相邻六角地块见偏好", [
        ("城堡先看哪边", "六角盘刚围住城堡，你先想铺哪边？",
         [("选一边按匹配边缘接上", "p"), ("看好城堡旁最顺眼的方向再搭", "a")], "PC RULE"),
        ("林子接到哪", "拿到带树林的一块，有两个方向能放。",
         [("接到现有的森林上", "y"), ("留出一小片新林子", "a")], "PC MAIN"),
        ("既有田也有镇", "一块地上既有田又有小镇，你怎么摆？",
         [("先把这块跟城镇那边合起来", "y"), ("先挑看着像整片田野的方向", "a")], "PC RULE"),
    ]),
    ("点数旁边是什么", "在每次可见的盘面结果、观景和分数目标间取舍", [
        ("预览画出来了", "棋盘边那几格能放，右上还有分数。",
         [("先看哪处配边后的分更多", "k"), ("先看从哪边铺看着顺", "a")], "HEX PC"),
        ("差一点解锁", "分数快到下次地标奖励，你会？",
         [("先找这手能把分凑够的边", "k"), ("照原来想做的形状放", "creative_edit_trial")], "MAIN PC"),
        ("先照顾一面", "一块地左右两边都能接，你先顾哪边？",
         [("先顾那边我正在做的目标", "q"), ("先顾最喜欢的山林轮廓", "a")], "PC"),
    ]),
    ("地标怎么安放", "具体地标、同模式常规条件与后续放置", [
        ("风车放哪块", "刚解锁风车，旁边几处都能预览。",
         [("挑能配上当前景色的那处", "a"), ("看看它的专属目标怎么写", "p")], "MAIN RULE"),
        ("迷宫边留什么", "你放过迷宫样的圆地标，边上还空。",
         [("继续给它围出想要的形状", "creative_edit_trial"), ("留一边等下一张能接上的块", "y")], "MAZE PC"),
        ("牌堆等几块", "一个地标目标快完成，牌堆也没剩几块。",
         [("先照着目标接，补几块回来", "q"), ("用手里的块把最喜欢的一边接完", "a")], "MAIN"),
    ]),
    ("怪物想住哪", "不同怪物和传送门只问地块、自然和收藏", [
        ("海里传送门", "盘边冒出一个传送门，你接下来？",
         [("往门那边接地，想看看来谁", "c"), ("先把手边的镇和树林成形", "y")], "CREATURE HEX"),
        ("狼人看中森林", "狼人能入住了，你先想给它什么地方？",
         [("先找一片适合它的树林", "r"), ("想办法围出和城镇相邻的林边", "creative_edit_trial")], "CREATURE PC"),
        ("雪怪和山", "要给雪怪选山地，你先想？",
         [("挑符合它栖息需求的一片", "p"), ("先找能看见完整山线的位置", "a")], "PC CREATURE"),
    ]),
    ("选哪盘", "四种实际模式差异和短长时间选择", [
        ("只有一小会", "今天只想玩一小会儿，你先开哪种？",
         [("开鬼怪模式，拼个小岛", "h"), ("开幽冥，先铺出想做的一角", "creative_edit_trial")], "PC RULE"),
        ("想铺河", "想做一片有河的岛，你当时更愿意？",
         [("进幽冥，在发的地块里等河", "p"), ("在创意里按想要的路线画河", "creative_edit_trial")], "RULE CRE PC"),
        ("改一张牌", "幽冥局里能换地块，手里这块也有地方放。",
         [("先换看看有什么更配", "i"), ("用它接眼下的地形", "y")], "RULE PC"),
    ]),
    ("岛屿轨道", "只在虚构拼图规则内比较轨道与画面", [
        ("隔水两块地", "岛屿模式想把两块地连起来，你先铺？",
         [("让轨道朝还没连接的小岛伸", "y"), ("让线形沿着现有岛边好看些", "a")], "PC TRAINCOAST"),
        ("绿光转弯", "看见幽灵列车驶过弯道，你下一块想？",
         [("接着铺一段新的弯道", "creative_edit_trial"), ("先把一旁的地形接完整", "y")], "RAIL PC"),
        ("看清全岛再落", "在山边要放一块，你更愿意？",
         [("先看看列车绕过哪里", "w"), ("先找一块与眼前山地匹配的位置", "p")], "RAIL TRAINCOAST MAIN"),
    ]),
    ("收藏看什么", "以本作特有剪贴簿、地标和角色为抓手", [
        ("新怪物收进本", "见到一个新怪物后，你先做什么？",
         [("去剪贴簿仔细看看它", "c"), ("接着给它旁边多留几块地", "y")], "MAIN CREATURE"),
        ("想把地标记下", "地标已经收入剪贴簿，你先翻哪儿？",
         [("读这个地标的样子和细节", "a"), ("看看还有哪些地标空着", "c")], "RULE MAIN"),
        ("又有新的一种地块", "这局加进一种新地块，你会？",
         [("把它放到盘面上试一次", "i"), ("先把眼前那块地拼完整再试", "q")], "PC MAIN"),
    ]),
    ("这岛想做成什么", "让已公开创意与有分常规做不重样的任务", [
        ("双翼轮廓", "创意盘上你想做展开的双翼，你怎么开？",
         [("先摆轮廓，再把两边填起来", "creative_edit_trial"), ("从中间一片林子慢慢长出来", "a")], "CRE SHAPES"),
        ("环岛地形", "创意盘想拼一圈环岛，你第一步？",
         [("先围一圈轮廓，看圆不圆", "creative_edit_trial"), ("先定岛中间想放的景物", "a")], "CRE RINGS"),
        ("在鬼怪盘做图", "鬼怪模式牌堆有限，还能接最后几块。",
         [("把已有地形的轮廓收好", "a"), ("先找还有机会完成的地标目标", "q")], "MAIN PC"),
    ]),
    ("回想拼出来的地形", "从第一次土地扩展到佳作", [
        ("树林突然变大", "回想林地接成大片时，你更记得？",
         [("这一接让分数跳了一段", "k"), ("森林看着终于像连起来了", "a")], "PC MAIN"),
        ("岛边紫色", "想起盘面上那片粉紫色的海，你记得？",
         [("小岛边在颜色里特别亮", "a"), ("那时还看见了新的传送门", "c")], "HEX"),
        ("最后落过一格", "回想一张完成的盘面，你最满意的是？",
         [("最后一格让图完整了", "a"), ("地标目标多完成了一项", "q")], "PC MAIN"),
    ]),
    ("回想地标和怪物", "留下明确到对象的实际记忆", [
        ("第一次放风车", "想起你放的那座风车，你更在意？",
         [("转起来以后和整片地合不合", "a"), ("终于集进剪贴簿的那一格", "c")], "RULE MAIN"),
        ("狼人留下来", "想起给狼人安家的时候，你记住了？",
         [("它在林子里活动的样子", "r"), ("我终于在盘上留出了合适空间", "p")], "CREATURE"),
        ("雪山访客", "回想雪怪登场，你更喜欢？",
         [("小山之间出现这么个家伙", "r"), ("这一片山终于有明确的用处", "y")], "PC CREATURE"),
    ]),
    ("回想不同模式", "首发玩与后续再来都能回答的真实经验", [
        ("鬼怪一小盘", "回想鬼怪模式打完一小盘，你喜欢哪点？",
         [("能轻松搭完一个完整的岛", "h"), ("同一会儿能再试另一种放法", "i")], "PC MAIN"),
        ("岛之间连起来", "岛屿模式里连过小岛，你记住哪刻？",
         [("轨道最后真的接通了", "y"), ("绿光列车经过弯道时", "a")], "PC TRAINCOAST"),
        ("创意铺一下午", "已经试过创意模式的话，哪点更合你意？",
         [("能把想好的图慢慢做出来", "creative_edit_trial"), ("想放什么景物可以临时改主意", "i")], "CRE"),
    ]),
    ("回想还愿意开下一局", "得分、图册和具体地标记忆是不同理由", [
        ("榜单看一眼", "想起一次开过榜单后，你在意？",
         [("能不能超过自己刚才的分", "k"), ("回忆拿到那分时盘面什么样", "a")], "PC MAIN"),
        ("剪贴簿最难忘的一页", "回想翻过的剪贴簿，你更常回去看？",
         [("还差几项没见过", "c"), ("喜欢的地标和怪物的细节", "a")], "PC MAIN"),
        ("牌堆多几块那次", "想起完成地标突然多出几块牌时，你想？",
         [("有空间把喜欢的一面拼长", "a"), ("可以换个方向看新地块能做什么", "i")], "MAIN RULE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'FANGTOPS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'FANGTOP_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只描述玩家的拼图、收藏、布景和得分偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="fangtopiasteam", title="尖牙乐园", game_ids=["steam-3010170"],
    scope="Steam Windows 单人正式版；鬼怪、幽冥、岛屿及 2026-11-26 免费创意模式的已实装地块、地标和怪物",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "原生 Windows 正式发行 2026-10-26，Absolutely Games／Secret Mode，英文 Fangtopia，Steam 简中展示《尖牙乐园》。",
        "鬼怪、幽冥、岛屿为发售模式；创意模式为 2026-11-26 免费本体更新，需先在常规体验中解锁可摆的地标或怪物时题面已写明。",
        "不依赖独立试玩或者支持者包。创意和特殊模式题同槽有基本玩法替换，不许诺十二月规划尚未推出的玩法或当前榜单在线。",
    ],
    modes=[dict(id='default', label="尖牙乐园 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
