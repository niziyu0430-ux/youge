"""Rebel Galaxy Outlaw, Double Damage Windows game, Steam app 910830."""

from question_authoring import pack, source, three_situations


STEAM = 'https://store.steampowered.com/app/910830/Rebel_Galaxy_Outlaw/?l=schinese'
TIP = 'https://rebel-galaxy.com/wp-content/uploads/2019/07/Rebel-Galaxy-Outlaw-Tip-Sheet.pdf'
PC = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2239224505'
DEV = 'https://rebel-galaxy.com/last-chance-2/'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/910830'

SOURCES = [
    source('RGO_PC', 'Double Damage Steam · Rebel Galaxy Outlaw Windows', STEAM, 'official_store',
           '2020 Steam 独立前传、Juno Markev、Dodge 星区、船体涂装、单人站点及街机。'),
    source('RGO_START', 'Double Damage 本体使用说明 · 冒险和货运任务', f'{TIP}#page=1', 'developer',
           '开局难度和任务板、送货与主线有不同入口，故事可按玩家节奏推进。'),
    source('RGO_MARKET', 'Double Damage 本体使用说明 · 商品与船行', f'{TIP}#page=5', 'developer',
           '星图曾访站点历史价格、商品价、市场进出货、买船与不兼容配件进剩余物资栏。'),
    source('RGO_SHOP', 'Double Damage Windows 实机 · 交易站功能', 'https://www.youtube.com/watch?v=VYYoKlWzyAQ',
           'developer', 'Concourse、装备间、船行、任务板、地图和酒吧的真实菜单。'),
    source('RGO_PAINT', 'Double Damage Windows 演示 · 飞船涂装', 'https://www.youtube.com/watch?v=dPXckeXqrXk',
           'developer', '三维舰体画面、颜色、贴图与预览画面。'),
    source('RGO_RADIO', 'Double Damage 本体 · 亚空间电台', DEV, 'developer',
           '舱内选有限的电台，有 DJ、广告和多种音乐；酒吧八球和 StarVenger。'),
    source('RGO_STATIONS', 'Double Damage · 电台列表', 'https://rebel-galaxy.com/the-music-of-rebel-galaxy-outlaw/',
           'developer', 'The Grinder、The Stinger 等本体频道名称；不采用流派推测或多数曲目可见性。'),
    source('RGO_GUILD', 'Double Damage 本体手册 · 伙伴、公会、Vista', f'{TIP}#page=4', 'developer',
           '商人公会和普通任务板、已结识伙伴可通过名单联系、跃迁解锁后去 Eureka。'),
    source('RGO_VISTA', 'Steam 正式版玩家 · 航线与 Bountiful Vista', PC, 'firsthand_gameplay_reference',
           '从广播知道空间站，站里有机器人 Spanner，按阶段增加设施；船能停不同站。'),
    source('RGO_BAR', 'Steam 本体成就 · 酒吧八球与 StarVenger', ACHIEVEMENTS, 'official_store',
           '独立游戏成绩和成就，Nacogdoches 等酒吧设有八球。'),
    source('RGO_STORY', 'Double Damage · 本体故事与人物', DEV, 'developer',
           'Juno 的债务和向老熟人求助，Dodge 的故事、前往站点及独立职业路径。'),
    source('RGO_CN', '3DM 中文介绍与开发商 PC 演示 · 勇闯银河系：不法之徒',
           'https://www.3dmgame.com/news/27438/', 'chinese_gameplay_community_usage',
           '中文媒体用名和开发商 PC 实玩。与初代同系列但原生完整 3D 舱内前传。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('要从哪个任务出发', '根据故事、送货和公会看出发时先处理的事。', (
        ('朱诺停在有任务板的站，既有一单能送去邻站，也能接着走当前故事。你会先选哪项？',
         '先跑货运，想攒一点游戏里的船钱再接故事|先接剧情，想弄清朱诺遇到的人怎么说', 'y s', 'RGO_START RGO_PC'),
        ('加入商人公会以后，公会名单和普通任务板都开着。你会到公会看新的单子，还是挑一件熟悉的站点委托？',
         '去公会看看，刚加入最想知道能做些什么|跑熟委托，想顺着自己已经记住的站点接一单', 'w t', 'RGO_GUILD RGO_SHOP'),
        ('系统里上一次的送货已经结算。你会先打开任务日志选下一条主线，还是在站里看一圈其他委托？',
         '先读日志，想把刚结束的事接到下一段|先翻本站，或许有件还没试过的小差事', 's w', 'RGO_START RGO_SHOP RGO_GUILD'),
    )),
    ('在交易站分一份货位', '看地图与商品界面在有约束时如何取舍。', (
        ('货舱已快满，手里还有一批商品。你先在这个站卖掉，还是打开星图看看最近几个站记下的价格？',
         '在这站卖，清了货舱还想接着忙别的|打开星图，看着自己记下的数据选下一站', 'q y', 'RGO_MARKET RGO_SHOP'),
        ('市场界面记得上回的买入价。这趟你想沿旧路线再跑一单，还是带另一种普通商品去没停过的站？',
         '继续走旧路线，已经分得清一趟会换些什么|跑个新站，想补上星图里还没有价格的地方', 'y w', 'RGO_MARKET RGO_VISTA'),
        ('看到新站市场有货，船上还剩一点空间。会买一批拿去下个站试试，还是把位置留给现成的送货单？',
         '试一批货，想看看新商品跑过去能不能卖|留空间，计划好的那单走起来清楚', 'i y', 'RGO_MARKET RGO_START'),
    )),
    ('在船行准备下一趟', '围绕出航前花钱、配置及船体的实际选择。', (
        ('船行能换新船，装备间也能给旧船留更合用的配置。这次攒的钱只够先做一个。你选哪边？',
         '先换船，想亲自看看新的舱内视角|先留旧船，想把手里这艘按平常用法继续改好', 'w b', 'RGO_PC RGO_MARKET RGO_SHOP'),
        ('换船后一件旧配件进了剩余物资栏。你会先看看还能留下哪些旧东西，还是直接按新船的空位重新配？',
         '先整理旧东西，换一艘船也想把以前攒的利用上|按空位重配，喜欢这次从一个不同的舰体开始', 'y b', 'RGO_MARKET RGO_SHOP'),
        ('估价已经够你换一艘没飞过的船。你会去船行试新座舱，还是继续用自己的旧船攒下一笔？',
         '去看新舱，想知道飞出去时视野在什么位置|先留旧船，再往前攒一点可去的地方会多些', 'i g', 'RGO_MARKET RGO_PC'),
    )),
    ('驾驶舱准备听什么', '同一环境在声音、对话与个人节奏之间选择。', (
        ('飞往熟悉的站前，亚空间电台还在播 The Grinder。你会听它一路过去，还是切到很少听的 The Stinger？',
         '保留 The Grinder，这条航线配它已经听顺了|换到 The Stinger，想看看同一段航线听起来有没有变化', 'h i', 'RGO_RADIO RGO_STATIONS'),
        ('第一次飞往 Eureka，你会开着电台听当地的广告和 DJ，还是先关掉，听船自己发出的声音？',
         '开电台，想听这个星区一路会说什么|先关掉，船内的声响和空间感更让我想留意', 's a', 'RGO_RADIO RGO_GUILD'),
        ('已经飞到目的站附近，游戏电台里那首还没放完。你会晚一点停靠听完，还是直接进去看这站有什么？',
         '再听一会儿，想让这一趟停在这首的结尾|直接进站，第一次到这里更想马上看看里面', 'h w', 'RGO_RADIO RGO_SHOP'),
    )),
    ('Eureka 的站要不要开始修', '买下虚构空间站、熟悉人物节奏以及继续现有行程。', (
        ('有跃迁引擎后听到 Bountiful Vista 的消息。你会先飞去 Eureka 看看，还是照计划再跑几个已有任务？',
         '去看看，广播说的地方想亲自停靠一次|走原行程，等这些委托收尾后再谈那个站', 'w q', 'RGO_GUILD RGO_VISTA'),
        ('Vista 已买下来，Spanner 有下一项扩建设施的事。你会先接这一项，还是攒够下一步的船钱再来？',
         '先接扩建，想看同一处空间站慢慢变起来|先攒船钱，现在还想从自己的船开始做起', 'g y', 'RGO_VISTA RGO_MARKET'),
        ('刚回 Bountiful Vista，知道这里加了一项服务。你先去看新开的地方，还是找 Spanner 听听下一件事？',
         '先逛新地方，想知道以前空的那块现在什么样|先找 Spanner，我更想接着做这站的事', 'w s', 'RGO_VISTA RGO_GUILD'),
    )),
    ('酒吧只留一会儿', '选择星区酒吧中完全不同的实际玩法和停留理由。', (
        ('在一间两种都有的站内酒吧，只想再玩一次。你会到八球桌，还是开一局 StarVenger？',
         '去八球桌，想慢慢看一局能打到哪里|开 StarVenger，想趁有手感把自己的分往前推', 'h k', 'RGO_RADIO RGO_BAR'),
        ('经过 Nacogdoches 时，你可以先去酒吧打一次八球，也可以到船行看可换的船。先去哪边？',
         '去酒吧，这一趟想按平常的节奏过|看船行，想先知道还差多少能换新座舱', 'h g', 'RGO_GUILD RGO_SHOP RGO_BAR'),
        ('刚在 StarVenger 留下一个不错的分数。你想续一局冲这一档的记录，还是离开酒吧，去看看站外的路？',
         '再试一局，上一局有一段发挥还想追上|离开酒吧，这个站还只见过进来的那一面', 'k w', 'RGO_BAR RGO_VISTA'),
    )),
    ('新船的涂装先做哪个部分', '原生 Windows 工具下颜色、标志和试飞取舍。', (
        ('打开 PC 舰体涂装工具。你先给整艘船定个主色，还是做一个自己看得出的标志再配色？',
         '先定主色，整艘看起来有个样子就可以往下做|先画标志，有一个认得的地方我就知道别处要怎么配', 'a b', 'RGO_PAINT RGO_PC'),
        ('新涂装在工具里已经能预览。你会再换个角度看看舰身，还是去游戏里飞一段，回来再改？',
         '先换角度，想看不同面和图案对得齐不齐|先飞一段，想确认它在平时的光线里是什么样', 'a f', 'RGO_PAINT RGO_PC'),
        ('旧船一直有一套自己画的颜色。准备启用另一艘时，想沿用熟配色，还是利用新舰型重搭一份？',
         '沿用老颜色，就算换了船也能认出是自己那艘|重新做一套，想试试原先船体用不了的形状', 'r b', 'RGO_PAINT RGO_MARKET'),
    )),
    ('地图多开一条路', '用已访地点、跃迁与角色支线区分进一步探路和复用旧站。', (
        ('Dodge 星图里，一个去过的站旁边新看到一处可去的站。你先停旧站补东西，还是去看看新的？',
         '先停旧站，那里的哪间店好用我知道|飞新站，想亲自看看过一次这条线是什么感觉', 'y w', 'RGO_PC RGO_MARKET RGO_VISTA'),
        ('打开当地星图时，两个有历史价的站都能停。这趟你去熟价的那边，还是去另一边记一次新价格？',
         '去熟的，路线刚在上一趟跑通|去另一边，历史价对照起来想看看有没有变化', 't f', 'RGO_MARKET RGO_VISTA'),
        ('故事里结识的伙伴现在能联系。你会请他一起来跑下一段，还是让朱诺一个人去看看新站？',
         '找伙伴一起，想再听那个人在通话里怎么说|让朱诺自己去，喜欢一个人绕去没去过的坐标', 'o w', 'RGO_GUILD RGO_STORY'),
    )),
    ('什么最能想起这一趟', '把舱内声音、朱诺视角和舷外空间区分开。', (
        ('想到《不法之徒》的长航线，你最先想起亚空间电台里的声音，还是透过朱诺驾驶舱看见的空间站？',
         '想起电台，几句 DJ 的声音一出来就知道是在这里|想起舱外的站，几次靠近看到的轮廓还记得', 'a w', 'RGO_RADIO RGO_PC'),
        ('陪朱诺回去找旧相识后，你更记得通话里两人怎么说话，还是下一次开同一艘船时的舱内画面？',
         '记得两个人，后来在别的角落还会想起当时聊的话|记得座舱，那艘船自己一点点用熟了', 's r', 'RGO_STORY RGO_PC'),
        ('第一次把船涂成自己喜欢的样子以后，你记得最清楚的是船体设计工具里那一下，还是飞出去看见它的时候？',
         '记得工具里，颜色对上的时候已经很满足|记得出去看，效果要跑过几站才知道自己爱不爱', 'b f', 'RGO_PAINT RGO_PC'),
    )),
    ('自己留下的空间站和值得回访的地方', '用 Vista 的已开放内容看积累、人物及领地感。', (
        ('回想把 Bountiful Vista 一项项扩建之后，你最喜欢看见新店开起来，还是喜欢这里终于像是自己常回的地方？',
         '喜欢看设施增多，做了几趟以后能看到变化|喜欢有落脚处，回到这个星区就有站想去', 'g h', 'RGO_VISTA RGO_GUILD'),
        ('Vista 在最开始和后来不一样。你更记得一路找 Spanner 聊计划，还是记得最后可以在站里多办几件事？',
         '记得 Spanner，最初那几次回来就是想听他怎么说|记得站变好用，跑一趟能把原本分开的几件事办了', 'r y', 'RGO_VISTA'),
        ('和 Bountiful Vista 打交道以前，你都到处换站。等它能当家以后，你更喜欢常回来，还是继续沿星图多停几座？',
         '愿意常回来，看到同一个站感觉很熟|还是想多跑，第一次遇见别的站也一样有意思', 'h w', 'RGO_PC RGO_VISTA'),
    )),
    ('任务板和市场哪种记忆更久', '在角色路线与自己形成的虚构货运路线间回顾。', (
        ('跑过一阵商人公会以后，你留下的印象更多是有几条航线已很熟，还是第一次送到一个没进过的站？',
         '记得熟航线，知道到哪能接上下一件事|记得新站，跑出去以后才发现那里也有得逛', 'y w', 'RGO_GUILD RGO_MARKET'),
        ('有些站点的市场价格记了很久。你更喜欢看到一次买卖有了好结果，还是喜欢星图上逐渐有了自己的记录？',
         '喜欢看到结果，回来时马上知道这一趟做得怎样|喜欢积累记录，认得每个站更让我想继续跑', 'f y', 'RGO_MARKET RGO_VISTA'),
        ('朱诺的故事过了很久还能想起。你更常想到她欠人情后碰到的人，还是当时飞去过的不起眼小站？',
         '记得那些人，找他们的时候我才开始在意朱诺|记得小站，那个星区都去过哪儿更容易想起来', 's w', 'RGO_STORY RGO_PC'),
    )),
    ('今天为什么点回旧档', '比较角色故事、收集成果和真实的游戏内放松理由。', (
        ('再开旧档时，你更想看看换过新船以后还有什么能改，还是去当初最常停的酒吧听一会儿？',
         '接着改船，想看看当初没做的地方还能成什么样|去酒吧，最想要回到那种不用急着走的感觉', 'b h', 'RGO_PAINT RGO_RADIO'),
        ('在酒吧拿过一次 StarVenger 高分以后，你还会为自己的下一次成绩回来，还是只想偶尔接着玩一局？',
         '还想看成绩，上次走到哪里记得很清楚|偶尔玩一局，在两趟航程之间这样歇一下刚好', 'k h', 'RGO_BAR RGO_PC'),
        ('想起第一次完成朱诺那条主线后，你后来更想回去把 Vista 留下的事做完，还是去走当时错过的星区？',
         '回 Vista，把还没开出来的地方收个尾|走没去的星区，这一回想把旧剧情先放一放', 'q w', 'RGO_STORY RGO_VISTA RGO_PC'),
    )),
]


PACKS = [pack(
    'rebelgalaxyoutlawpc', '勇闯银河系：不法之徒', ['steam-910830'],
    'Double Damage Windows 独立前传 Rebel Galaxy Outlaw。朱诺的原版单人世界。',
    [three_situations(number, topic, purpose, *variants)
     for number, (topic, purpose, variants) in enumerate(SCENES, 1)],
    notes=(
        '可按是否知道 Eureka、是否买过空间站、是否用过 PC 涂装及是否玩过本地街机换题。',
        '用本作星区和独立商店，前作、跨平台涂装导入或外挂不在范围。',
    ),
)]
PACKS[0]['sources'] = SOURCES
