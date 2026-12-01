"""老朱说啊说版吞食三国 Windows 专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("DTH_store", "老朱说啊说 Steam 吞食三国",
           "https://store.steampowered.com/app/3872760/?l=schinese",
           "official_store", "麦城回忆、可扭转的角色支线、三人同屏、训练所、套装与名将。"),
    source("DTH_updates", "官方 2026 更新新闻",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3872760&count=40&maxlength=3000",
           "official_update", "公告 1828441623108144 的饕餮坐骑、1827626365770373 的赤壁和西川回顾、1827626365757318 的可见排行。"),
    source("DTH_snow", "官方麦城雪地画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3872760/7d88f1ec3f6bfe4a6b78e340f6937e7d049caca5/ss_7d88f1ec3f6bfe4a6b78e340f6937e7d049caca5.1920x1080.jpg?t=1789044322",
           "official_store", "白色雪地、棕色道路和麦城文字标记。"),
    source("DTH_chibi", "官方水面截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3872760/dd3acd8248763d9f4fc52954b0f70c8ebc2ad405/ss_dd3acd8248763d9f4fc52954b0f70c8ebc2ad405.1920x1080.jpg?t=1789044322",
           "official_store", "雾中水景、船面和俯视镜头。"),
    source("DTH_inventory", "官方装备栏截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3872760/5fb17fa352e3e6f10d6574c596112164bde9954f/ss_5fb17fa352e3e6f10d6574c596112164bde9954f.1920x1080.jpg?t=1789044322",
           "official_store", "俯视画面下方物品格及鼠标停留详情。"),
    source("DTH_platform", "官方林中平台截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3872760/21dd057af0fd5f4b266c993c7daa7cb9c26b33ce/ss_21dd057af0fd5f4b266c993c7daa7cb9c26b33ce.1920x1080.jpg?t=1789044322",
           "official_store", "树石环绕的青地与灰色阶台。"),
    source("DTH_maze", "官方八门金锁阵实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3872760/9ca64607d9e43979402977717193e6046fefc3d6/ss_9ca64607d9e43979402977717193e6046fefc3d6.1920x1080.jpg?t=1789044322",
           "official_store", "画面限定的橘色八向迷宫与方形中心，门名可读。"),
    source("DTH_walkway", "官方山间栈道截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3872760/043c0b29e70bc9f3d3de165a9ef9e1b4f84d29b6/ss_043c0b29e70bc9f3d3de165a9ef9e1b4f84d29b6.1920x1080.jpg?t=1789044322",
           "official_store", "白灰山石、水边树林与长条亮橘栈道。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("frame", "麦城闪回", (
        ("开场先到了麦城，故事倒回过去后，你会先留意什么？",
         "看看旧事怎么接回麦城|跟着关羽把眼前这一段走完", "s q", "DTH_store"),
        ("麦城外的雪地和棕色小路同屏，你先往哪看？",
         "顺路看城名标记|停下看看雪地树影", "w a", "DTH_snow"),
        ("回到麦城时发现和开头呼应，你会多停一会吗？",
         "回想开场留下的信息|继续看这次的结果", "s q", "DTH_store"),
    )),
    ("fates", "故事分岔", (
        ("徐庶告别这一段，你更愿意怎么做？",
         "按熟悉的说法看他离开|找游戏里留住他的走法", "r i", "DTH_store"),
        ("故事走到落凤坡，你想保留原来的走向吗？",
         "跟着原故事看庞统这一节|试游戏里让这段结果改变", "s i", "DTH_store"),
        ("麦城再次出现，你更想走哪一条故事路线？",
         "以熟悉的结局完整看完|试一次游戏给的不同收尾", "s i", "DTH_store"),
    )),
    ("recruit", "可用名将", (
        ("孙尚香和关平都入队了，你想先打开谁的页？",
         "看孙尚香的角色资料|看关平比熟悉的关羽有什么不同", "r p", "DTH_store"),
        ("队伍已有五虎相关人物，你下一位更想试谁？",
         "翻到诸葛亮试文官角色|先把马岱这类新面孔认全", "i c", "DTH_store"),
        ("队里翻到马良和马谡，只有时间熟悉一个。",
         "点开马良看面板|上手马谡在游戏里试试", "p i", "DTH_store"),
    )),
    ("training", "城中训练所", (
        ("进城到训练所，时间只够养一人，你给谁？",
         "给一直在用的人补等级|让刚收的人先追上来", "g i", "DTH_store"),
        ("常用角色快解锁新技能，你进训练所先做什么？",
         "把这次成长用在常用的人|先给还没练过的人开几级", "g b", "DTH_store"),
        ("从训练所出来，你怎么确认这趟值不值？",
         "看等级上涨了多少|翻找有没有新技能解锁", "f c", "DTH_store"),
    )),
    ("equipment", "物品格和套装", (
        ("物品刚进格子，你先看详情还是先试着凑套装？",
         "停在新物品上看说明|照着已有套装找空缺", "p c", "DTH_store DTH_inventory"),
        ("训练前翻到两件可升级的装备，你先处理哪一类？",
         "养手里已经常用的一件|先留材料给还差一件的套装", "g y", "DTH_store"),
        ("装备栏挤满了，这次先做哪件事？",
         "翻看有没有漏掉的套装件|把常用物品的详情重新过一遍", "c y", "DTH_store DTH_inventory"),
    )),
    ("cooperate", "本地同玩", (
        ("朋友坐到身边要一起玩，你愿意从哪个存档开始？",
         "开头一起看麦城引子|接当前章节先熟悉各自角色", "s o", "DTH_store"),
        ("三个人同屏选人，有人也想玩你常用的那位。",
         "让朋友用他，自己试另一个|先说好各自用擅长的角色", "i o", "DTH_store"),
        ("下次只有一位朋友来玩，你会怎样接着玩？",
         "留同一段等第三人来|两个人接着走自己的剧情", "o q", "DTH_store"),
    )),
    ("eightgates", "八门迷宫观察", (
        ("八门金锁阵画在同一屏，你先怎么认方向？",
         "先读八个门的字|拿中间的方格作参照", "p w", "DTH_maze"),
        ("在八门阵画面转晕了，你下一步想做什么？",
         "回方形中心重新找方向|沿一条橘边道看能去哪里", "p w", "DTH_maze"),
        ("只有几分钟试八门图，你更愿意怎么用？",
         "把这一条路记清楚|顺手看几条没走过的岔线", "t w", "DTH_maze"),
    )),
    ("mount", "坐骑和排行", (
        ("更新后看到了饕餮坐骑，你先做什么？",
         "看看图里有多大|去弄清游戏里怎么收录它", "a c", "DTH_updates"),
        ("同屏时打开排行遮到一角，你更愿意怎么留？",
         "先看排行再关掉|让它消失，专心看剧情", "k s", "DTH_updates"),
        ("已经了解游戏里有饕餮，你下次会先为什么回来？",
         "想亲眼看到坐骑的样子|完成手上没收尾的章节", "c q", "DTH_updates DTH_store"),
    )),
    ("scenes", "实机画面回顾", (
        ("想到吞食三国的俯视画面，你先想到哪一幕？",
         "雾里的船和水面|雪地里露出的棕色小路", "a w", "DTH_chibi DTH_snow"),
        ("山林里只能重走一个截屏地点，你会选哪个？",
         "有灰色阶台的绿地|白山边细长的橘色栈道", "w a", "DTH_platform DTH_walkway"),
        ("八门金锁阵让你记得更清的是什么？",
         "中间一块方格就是参照|八个门各有字可认", "w p", "DTH_maze"),
    )),
    ("story", "章节顺序回顾", (
        ("三顾茅庐、迎娶孙尚香这两段，你更记得哪一段？",
         "三顾茅庐的回忆位置|孙尚香进入这条故事线时", "s r", "DTH_store"),
        ("赤壁和西川都有更新过的段落，你更愿意重看哪边？",
         "赤壁的小动画和水面|西川那一带的地图", "s w", "DTH_updates DTH_chibi"),
        ("关羽的这场闪回里，你更喜欢哪一部分？",
         "从麦城跳回早年见闻|回到开头把那一幕接上", "w s", "DTH_store"),
    )),
    ("progress", "养成偏好回顾", (
        ("花时间打理一位人物后，哪个变化你更记得？",
         "训练所又多开了技能|套装从缺件到凑齐", "g c", "DTH_store"),
        ("打开画面下方物品格，你平时会盯什么？",
         "鼠标停留的道具说明|刚捡来还没有看过的格子", "p c", "DTH_inventory"),
        ("回想从城里出来的节奏，哪种更合你口味？",
         "养好常用的人再走|先把当前一段故事接下去", "y q", "DTH_store"),
    )),
    ("company", "共同游玩回顾", (
        ("同屏那一晚上，哪件事让你想再来一回？",
         "大家各选自己熟悉的人物|为了试新人物临时换着玩", "o i", "DTH_store"),
        ("想起同一局的排行开关，你更习惯哪种画面？",
         "开着看自己在第几名|收起来看完整场景", "k a", "DTH_updates"),
        ("如果重开一次，你最想从哪种活动起头？",
         "叫朋友一起走完头一段|自己找曾漏掉的故事分岔", "o s", "DTH_store"),
    )),
]


PACKS = [pack(
    "devourthree", "吞食三国", ["steam-3872760"],
    "Steam Windows 正式版 3872760（2026），老朱说啊说本体",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("按官方 Windows 本体、章节叙事、训练所、名册与原始实机图出题。与《吞食天地之乱舞三国》、手机同题材作品独立。",),
)]
PACKS[0]['sources'] = SOURCES
