"""Heroes of Loot: Gauntlet of Power, release and post-release Single Player for PC.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'GAUNTLETPOWER_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "Orangepixel 的 Steam 简中 PC 本体",
           "https://store.steampowered.com/app/2374320/Heroes_Of__Loot_Gauntlet_Of_Power/?l=schinese",
           "正式中文名、PC 发售、简中、八方向手套、可选房间和图鉴。",
           "Steam 正式版，与另设试玩 App 分开"),
    source("BASE", "Orangepixel 的正式 PC 游戏玩法介绍",
           "https://store.steampowered.com/app/2374320/Heroes_Of__Loot_Gauntlet_Of_Power/",
           "金币宝石、升级三选一、空方向和升级现存插槽、相邻组合、任务僧侣、地牢房间、最多一件主动道具。",
           "采用原生单人玩法"),
    source("ONE", "Orangepixel 的 1.0.0 正式发行说明",
           "https://store.steampowered.com/news/posts/?enddate=1718650329&feed=steam_community_announcements",
           "结算显示手套，图鉴有局内数据和锻造卡，正式与试玩分开。",
           "正式本体结束画面"),
    source("PATCH", "Orangepixel 的正式难度和免费内容记录",
           "https://steamcommunity.com/app/2374320/allnews/",
           "初始精灵与法师，1.2 有简单普通困难以及地图统计开关，1.3 上线铁匠与 Dark Woods，1.4 上线神殿和盗贼，1.5 空间领域。",
           "已发行改版；只用正式实装"),
    source("ITEMS", "Orangepixel 的物品说明",
           "https://orangepixel.net/gamehelp/gauntlet-of-power-items/",
           "道具按主动、被动和其他分类，主动道具的功能各不相同。",
           "配合正式截图与商店页说明"),
    source("REALMS", "Orangepixel 的正式隐藏区域资料",
           "https://orangepixel.net/gamehelp/gauntlet-of-power-realms/",
           "黑暗森林、神殿、太空等额外领域，可以走普通地牢。",
           "只要玩家已遇入口，避免给固定探索路线"),
    source("MONSTERS", "Orangepixel 原版怪物图鉴",
           "https://orangepixel.net/gamehelp/gauntlet-of-power-monsters/",
           "骷髅、蝙蝠、鬼魂等游戏怪物名称与像素造型。",
           "画风与收集偏好"),
    source("MOUNT", "开发商 PC 手套安装 UI",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2374320/ss_84cbec248337063d79bbe663be23f23c3caadac7.1920x1080.jpg?t=1791460805",
           "能选三个图标，八方向环显示已占方向及可选方向。",
           "官方 PC 实装截图，核可见道具、画面和 UI"),
    source("ROCKO", "开发商 PC Rocko 登场图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2374320/ss_5ca11345bd02b673ea96ff265fc39381d53ddd7f.1920x1080.jpg?t=1791460805",
           "Rocko 采用大块岩石造型，名字有专用登场画面。",
           "官方 PC 实装截图，核可见道具、画面和 UI"),
    source("ROOM", "开发商 PC 地牢界面与小地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2374320/ss_eab2e27058eeda9fae306636e86bc68097221e64.1920x1080.jpg?t=1791460805",
           "房门和火把、地上宝石、钥匙动画，小地图能见已达房间。",
           "官方 PC 实装截图，核可见道具、画面和 UI"),
    source("SHOP", "开发商 PC 道具商店画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2374320/ss_10b8c20daccacaccf6a45f3f785edb72cb62068e.1920x1080.jpg?t=1791460805",
           "游戏商店有 Book of Skills 与金币价格，左上显示背包和余额。",
           "官方 PC 实装截图，核可见道具、画面和 UI"),
    source("HOUR", "开发商 PC 图鉴书页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2374320/ss_5fe0614b0b13d72c37cfa4c35a71e73b970f8458.1920x1080.jpg?t=1791460805",
           "主动道具左页格子、未发现问号及 Hourglass 沙漏样貌。",
           "官方 PC 实装截图，核可见道具、画面和 UI"),
]


GROUPS = [
    ("手套先变哪里", "升级手套上已经有的东西或补新方向", [
        ("第一个三选一", "刚升级，手套有空位，你想先选什么？",
         [("装一个新图标，让空方向也有东西", "b"), ("升现在这件，看看原来那个效果会变多少", "g")], "BASE"),
        ("方向盘还空着", "同一件可放在两个空方向，你会怎么挑？",
         [("靠着已有图标，想看看能不能组合", "i"), ("放到空得最多的一侧，让图形更均匀", "b")], "MOUNT"),
        ("想留还是拆", "遇到铁匠，你最想试手套的哪项改动？",
         [("把两件换个方向，留着原来的选择", "b"), ("拆掉一件，为后面捡到的新东西空个位置", "creative_edit_trial")], "PATCH"),
    ]),
    ("清一层走哪扇门", "在随机房间里决定探索顺序", [
        ("普通门和宝库", "旁边有间宝库，这层也能直接走。你怎么选？",
         [("先进宝库，有能带走的就收着", "c"), ("直接下楼，想看看下一层是什么样", "w")], "BASE"),
        ("开门前看小图", "一间房过完，小地图还有没走的分叉。你先干什么？",
         [("回去看看漏的那条路通到哪", "w"), ("顺着现在这边走，继续开没进的房", "q")], "ROOM"),
        ("黑暗森林口", "遇到黑暗森林入口，你会先往哪儿走？",
         [("进去看看森林长什么样", "w"), ("留在普通地牢，把这层房间多逛几间", "c")], "REALMS"),
    ]),
    ("遇到商店和任务", "决定怎么用金币与本层时间", [
        ("技能书价格", "商店那本技能书买得起，但会花掉大半金币。你买不买？",
         [("买下，看现有手套几项一起升级", "g"), ("先留着金币，想看后面还有什么", "management_status_review")], "SHOP"),
        ("任务僧侣", "在房里碰到给任务的僧侣，你想怎么接着玩？",
         [("听一听，沿路看看能不能完成他的事", "q"), ("听完直接找下一层，按自己的节奏走", "pace_flexible")], "BASE"),
        ("商店和未看房间", "这层还没逛完，刚走到商店门口。你先去哪儿？",
         [("现在进商店，认一认它在卖什么", "management_status_review"), ("先看看另一间房里有什么，手里的金币往后再花", "w")], "BASE"),
    ]),
    ("只带一件主动道具", "围绕主动道具的使用时机", [
        ("拿哪件主动道具", "手上已有主动道具，又碰到一件。你怎么选？",
         [("留已用顺的那件，这一轮想接着熟悉它", "t"), ("换成新捡的，顺便给图鉴添个条目", "c")], "BASE"),
        ("沙漏充满", "图鉴里见过的沙漏这次充满了，你打算何时用？",
         [("就在这间房用，看看暂停效果是什么样", "i"), ("留到下一间，等更想用时再点", "management_status_review")], "HOUR"),
        ("左上角亮了", "主动道具刚靠宝石充好，左上角亮起来。你怎么做？",
         [("这间就试用，想知道图标完整地亮起来是什么效果", "f"), ("先攒在身上，留给更想用的时候", "management_status_review")], "BASE"),
    ]),
    ("翻开图鉴或接着玩", "选择哪种游戏记录最想读", [
        ("图鉴问号", "图鉴左页还有不少问号，你下一局想做什么？",
         [("遇到没试过的道具就拿起来，给图鉴补位", "c"), ("继续熟悉的搭配，看看这次能走几层", "k")], "HOUR"),
        ("跑完先看什么", "结算里有刚才那副手套，你先做什么？",
         [("看一遍最后留了哪些方向和图标", "b"), ("翻图鉴统计，记一下这次到哪一层了", "f")], "ONE"),
        ("怪物和道具页", "回到图鉴，怪物页和道具页你先翻哪本？",
         [("看怪物页，认认见过的骷髅和蝙蝠", "c"), ("翻道具，看看新拿的东西原来怎么用", "navigation_information_review")], "BASE"),
    ]),
    ("新一轮怎么开", "选择角色、关卡难度和本次目标", [
        ("初始精灵或法师", "刚开新一轮，精灵和法师你想先选谁？",
         [("选精灵，和他一起认认地牢", "r"), ("选法师，想看魔法那套像素效果", "a")], "PATCH"),
        ("普通难度过后", "普通难度玩顺了，这次你会选哪档？",
         [("开困难，想知道自己能走多远", "k"), ("留在普通，想把以前没去的房逛一遍", "w")], "PATCH"),
        ("上一局卡得早", "这轮结束得很早，回到选角你怎么挑？",
         [("还选同一个，把起手几步练熟", "t"), ("换角色，看看新的开局顺不顺手", "w")], "PATCH"),
    ]),
    ("小地图和画面取舍", "做出清晰的房间观察选择", [
        ("新开的地图统计", "地图可以显示更多统计，你想怎么设？",
         [("打开，回顾手套与进度时顺手看数据", "f"), ("关掉，想把房间图看得清爽一点", "a")], "PATCH"),
        ("钥匙和角落宝石", "捡到钥匙，地上还亮着几颗宝石。你先干吗？",
         [("绕一圈把宝石捡了，再离开", "c"), ("先记下钥匙，接着看看哪扇门能用", "w")], "ROOM"),
        ("失手后看数字", "刚失手回到结算，你有没有兴趣看上一局数据？",
         [("先看看走了多远，再决定下次怎么玩", "f"), ("直接重开，趁还记得手感再试一次", "t")], "PATCH"),
    ]),
    ("玩本层还是开旁路", "在可收集内容与另一条流程之间做选择", [
        ("进神殿", "神殿入口开了，你会选跳过普通层还是留下？",
         [("进神殿，想看看任务僧侣那边什么样", "s"), ("这次留在普通层，先把沿途东西捡一遍", "c")], "PATCH"),
        ("盯一个解锁目标", "手头只够再开一轮，你想给这轮定什么任务？",
         [("继续练前几层，想比上次多走一层", "t"), ("试个还没解锁的手套组合，看到新图标就算赚", "i")], "BASE"),
        ("最后一个普通门", "找到这层出口，旁边还有门没进。你怎么收尾？",
         [("看完最后一间再下楼，想知道漏没漏房", "c"), ("直接下去，看看下一层随机成什么样", "w")], "BASE"),
    ]),
    ("最先记住什么", "回顾地牢和像素美术", [
        ("Rocko 开场", "想起 Rocko 登场，你记住得更清楚的是？",
         [("突然挤满屏的那张石头脸", "a"), ("刚发现原来这作首领会用专用亮相画面", "r")], "ROCKO"),
        ("房间亮光", "还记得普通地牢的火把吗？你喜欢哪一点？",
         [("石墙暗暗的，脚边的道具特别亮", "a"), ("一点一点逛过去，才看到房里有什么", "w")], "ROOM"),
        ("怪物的像素图", "图鉴里看到那些小怪，你更愿意记住什么？",
         [("骷髅、蝙蝠各有一眼能认出的轮廓", "a"), ("把玩过的楼层和认识的小怪对上", "c")], "MONSTERS"),
    ]),
    ("哪种变化最带劲", "回顾升级、路线与角色成长", [
        ("插槽组合成真的", "第一次试出手套新组合，你最开心的是？",
         [("我试了几次，回头发现它们真会合起来", "i"), ("以后开新一轮终于多了个认识的选项", "g")], "BASE"),
        ("上下层换风格", "第一次绕去隐藏区域，什么让你记得这一趟？",
         [("画面忽然跟前面完全换了个样", "a"), ("自己撞进一条以前不知道的路", "w")], "REALMS"),
        ("熟角色走得远", "终于用熟悉的角色多下了一层，哪点让你更满意？",
         [("这是自己一局局练出来的手感", "t"), ("同一个小人跟了我很多次，这次终于见到了新地方", "r")], "PATCH"),
    ]),
    ("结束以后想带走什么", "回顾每轮留下的结果", [
        ("强化第一次有感", "回想拿到一件立刻有效的物品时，你为什么乐意往下玩？",
         [("想看看眼前的手套能靠它变出什么", "b"), ("喜欢进房就能发现点新的东西", "w")], "ITEMS"),
        ("结算完整图形", "看着屏幕上的最后一副手套，你更想记住什么？",
         [("最开始空了好多方向，后来一点点填上了", "g"), ("几件原来不搭的东西，最后都成了这轮的标记", "b")], "ONE"),
        ("图鉴填了一格", "图鉴亮了一格新内容，你更在乎哪件事？",
         [("记住它怎么用，下次遇到能马上选", "navigation_information_review"), ("想把还没见过的空格也找出来", "c")], "HOUR"),
    ]),
    ("给下一局一个理由", "回顾最愿意重来的一类体验", [
        ("主线随机房", "想起下一局普通地牢，你会因为哪点再开？",
         [("熟悉玩法后，总还有条没走到的路", "w"), ("想看看自己的进度纪录能不能走远一点", "k")], "BASE"),
        ("角色打开以后", "如果解锁了盗贼，哪种感觉会让你还想玩？",
         [("总算见到以前在选角页没法用的人", "c"), ("想用新角色把最熟的几层再走一遍", "i")], "PATCH"),
        ("短程看什么", "如果只给朋友看半分钟实机，你挑哪段？",
         [("手套转到安装环，三项里马上挑一件", "b"), ("镜头跟着主角进地牢，突然又多开一扇门", "w")], "MOUNT"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'GAUNTLETPOWERS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'GAUNTLETPOWER_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="2024 年 6 月 17 日完整本体。题面不采用试玩或旧作的系统，铁匠、一般难度和隐藏区域均来自公开正式更新。魔法手套和道具只问游戏插槽、记分、菜单、造型与探索。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="gauntletofpowersteam", title="寻宝英雄：力量手套", game_ids=["steam-2374320"],
    scope="Steam 正式 Windows 单人本体，包含其已发行的难度档、图鉴、铁匠和隐藏区域。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简中名在《寻宝英雄：力量手套》之后还并列英文 Heroes Of Loot: Gauntlet Of Power，适合作搜索别名。各题位包含普通地牢或普通菜单的可回答变体。",
    ],
    modes=[dict(id='default', label="寻宝英雄：力量手套 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
