"""阿达三国志2019横版 Windows 题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("ADAH_store", "阿达游戏横版商店页",
           "https://store.steampowered.com/app/910320/?l=schinese",
           "official_store", "得天下、20 城开启域外、整回合、徐庶、将星和水月洛神。"),
    source("ADAH_map", "阿达游戏横版图 1",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/910320/ss_d39b1b13d055df30a016100ea94a3519440e7823.1920x1080.jpg?t=1647587174",
           "official_store", "横版全宽得天下地图，雪山与河流、金箭头和底栏。"),
    source("ADAH_dan", "阿达游戏横版图 3",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/910320/ss_0bd079936db12cc5fed16ae024fdad8a04fad364.1920x1080.jpg?t=1647587174",
           "official_store", "右侧辛宪英页、装备属下酒丹技能、酒丹进度和两组按钮。"),
    source("ADAH_board", "阿达游戏横版图 4",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/910320/ss_ae6a2a700efc7370563a48d4401b5bf45d5cb89e.1920x1080.jpg?t=1647587174",
           "official_store", "右侧演武台、群英榜、积分榜和清榜倒计时。"),
    source("ADAH_roster", "阿达游戏横版图 5",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/910320/ss_641e2dffb77095e652d61ebd0fc6f52a7e5c635e.1920x1080.jpg?t=1647587174",
           "official_store", "右侧点将名单、筛选、批量移动、童渊与华佗等人物。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("world", "横向地图阅读", (
        ("横版地图上箭头亮了，你先追指引还是看雪山那片图？",
         "跟着箭头走|先把雪山地图看明白", "q w", "ADAH_map"),
        ("雪地和蓝色水面同屏，你找地名时更靠什么？",
         "记山河轮廓|逐个读城名", "w p", "ADAH_map"),
        ("宽屏地图拖到陌生一角，你习惯先怎么认地方？",
         "对照河流认位置|沿已经熟悉的城名找", "w q", "ADAH_map"),
    )),
    ("roster", "点将筛选", (
        ("右侧点将刷到两张罗本，你先核对什么？",
         "打开两张各看属性|先用批量移动理名单", "p y", "ADAH_roster"),
        ("想找新面孔却只开着「红」页，你会怎么做？",
         "切到全部翻一遍|用搜索直接找人|回常用挑熟面孔", "w p h", "ADAH_roster"),
        ("童渊和张飞都在名单上，你今天只想仔细看一位。",
         "翻童渊的资料|先看张飞的成长", "c g", "ADAH_roster"),
    )),
    ("dan", "酒丹培养", (
        ("辛宪英的酒和丹都还能用，你打算先补哪一栏？",
         "先把酒的进度往前推|先补一阶段丹的进度", "g y", "ADAH_dan"),
        ("辛宪英的酒还有不少，你更愿意怎么用？",
         "少量喝一次再对照进度|直接用牛饮省点时间", "f y", "ADAH_dan"),
        ("只想给常用人物服一点丹，你会怎么点？",
         "服丹一次就停|用鲸吞把这趟处理完", "f g", "ADAH_dan"),
    )),
    ("character", "人物详情", (
        ("右侧打开辛宪英，你先看属性表还是翻属下？",
         "看属性表|翻到属下页|先看她的立绘", "p b a", "ADAH_dan"),
        ("辛宪英的酒丹刚用完一轮，下方三个页签你先回哪？",
         "回装备页|看技能页|翻属下页", "b t r", "ADAH_dan"),
        ("辛宪英的详情挡着部分地图，你会留着慢慢看吗？",
         "把手里的酒丹整理完再关|关掉回地图找下个地名", "y w", "ADAH_dan ADAH_map"),
    )),
    ("arena", "演武台看榜", (
        ("演武台的群英榜还是空白，你今天更想看哪块？",
         "先点开组合榜|去看积分榜|留在群英页看看", "b k p", "ADAH_board"),
        ("清榜时间还早，你会花一局试演武台吗？",
         "留下一次自己的纪录|先记清榜日改天来", "f y", "ADAH_board"),
        ("只够逛一个页签，演武台下排按哪个？",
         "群英|组合|其他", "k b w", "ADAH_board"),
    )),
    ("version", "域外与得天下", (
        ("得天下刚凑到二十城，你会立刻进域外吗？",
         "进去看看其他玩家的地图|留在单人地图收尾", "o q", "ADAH_store"),
        ("域外开放了，眼下你对哪个更有兴趣？",
         "看群雄共用地图的样子|继续找单人地图的熟地名", "o w", "ADAH_store"),
        ("今天想回到《得天下》的节奏，你会先做什么？",
         "继续单人地图的进度|从点将页看最近收的将", "q c", "ADAH_store ADAH_roster"),
    )),
    ("traverse", "横屏操作重心", (
        ("右侧点将看得正起劲，下一步你会怎么走？",
         "留在面板里逐个打开|点返回重新看大地图", "c w", "ADAH_roster ADAH_map"),
        ("宽屏下缘同时能点点将和仓库，你这次先去哪？",
         "回点将核对常用名单|先去仓库翻手上的东西", "p c", "ADAH_roster ADAH_dan"),
        ("从酒丹返回地图后，招贤也在下面。你先去哪？",
         "沿地图继续看地名|开招贤看看新面孔", "w c", "ADAH_dan ADAH_map"),
    )),
    ("recruit", "徐庶故事选择", (
        ("遇到徐庶上门开口，你更愿意怎么接这段？",
         "顺着对话看他会不会留下|先把原来的点将名单看完", "s y", "ADAH_store ADAH_roster"),
        ("徐庶来投后，你最想立刻做什么？",
         "点开他和现有武将比一比|回想对话里的转折", "p s", "ADAH_store"),
        ("点将名单里有不少名字，今天想专门找谁？",
         "找童渊这样的野史人物|看看以前就熟悉的角色", "w r", "ADAH_store ADAH_roster"),
    )),
    ("culture", "汉末呈现", (
        ("回想横版的汉末味道，哪处最留在你脑子里？",
         "水月洛神借来《洛神赋》的做法|人物说话各有脾气", "s r", "ADAH_store"),
        ("大地图上的名城和武将自己的对白，哪样让你记得久？",
         "路过洛阳长安这样的熟名字|同一个人的不同语气", "w s", "ADAH_store"),
        ("提到横版里收录的人物，你更常想起哪一批？",
         "童渊、花关索这类少见的人|张飞、赵云这些老熟人", "c r", "ADAH_store ADAH_roster"),
    )),
    ("landscape", "桌面布局回顾", (
        ("回想横版，有哪个全宽画面你一眼就能认出来？",
         "雪山下有河流的得天下地图|打开演武台后左边虚掉的地图", "w a", "ADAH_map ADAH_board"),
        ("右侧浮窗里，哪块更像你平时会停留的地方？",
         "辛宪英的酒丹进度|点将那几排人物卡|演武台积分榜", "g c k", "ADAH_dan ADAH_roster ADAH_board"),
        ("从角色页退回全宽地图，哪种感觉你更记得？",
         "一下重新认出山河的位置|想起刚整理的点将名单", "w y", "ADAH_map ADAH_roster"),
    )),
    ("growth", "培育记忆", (
        ("养人物时，最给你反馈的是哪种变化？",
         "酒丹栏的进度条往前走|点将卡上的数字有变化", "g f", "ADAH_dan ADAH_roster"),
        ("辛宪英那页，哪一块你会回来反复看？",
         "装备和属下的切换|酒丹页的两条进度", "b g", "ADAH_dan"),
        ("横版点将里，哪个小细节让你愿意多停一会儿？",
         "看红卡名单里有几张旧面孔|点开放大立绘看细节", "c a", "ADAH_dan ADAH_roster"),
    )),
    ("pace", "阶段偏好回顾", (
        ("想到自己玩到能进域外那阵，最想念的是哪部分？",
         "刚熟悉单人版图的那段|第一次看到多人共用图", "h o", "ADAH_store"),
        ("群英榜、组合榜和积分榜里，你最记得自己盯哪个？",
         "群英榜|组合榜|积分榜", "f b k", "ADAH_board"),
        ("同一晚从地图进了好几个菜单，你最愿意再走哪条线？",
         "回地图继续找陌生城名|回点将和酒丹慢慢整理", "w y", "ADAH_map ADAH_dan ADAH_roster"),
    )),
]


PACKS = [pack(
    "adahorizontal", "阿达三国志2019 横版", ["steam-910320"],
    "Steam Windows 横版 910320，阿达游戏独立发行版",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("以横版全宽地图、右侧点将页和演武台为主要情境，并用横版官方说明核对共通玩法；每槽均可替换两次。",),
)]
PACKS[0]['sources'] = SOURCES
