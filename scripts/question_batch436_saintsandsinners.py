"""Skydance 原版 Saints & Sinners Windows SteamVR，围绕亨利的巴士、浅滩、墓穴、储备库与背包；《报应》独立续作，免费售后追加只进一个可换位置。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("TWDS_STORE", "Skydance 原版 Steam PCVR 商店",
           "https://store.steampowered.com/app/916840/The_Walking_Dead_Saints__Sinners/",
           "official_store", "2020 Windows SteamVR 本体、探索收集、选择与储备库分支、免费后日谈"),
    source("TWDS_BUS", "原版 PCVR 实录第 1 日，巴士基地",
           "https://www.youtube.com/watch?v=MEIDIVpCjZ0",
           "firsthand_gameplay", "墓园巴士、回收桶、工作台、日记、地图、开局移动"),
    source("TWDS_INTRO", "原版 Windows PCVR 实录开场教程",
           "https://www.youtube.com/watch?v=TZsNyuZ-wwQ",
           "firsthand_gameplay", "旅行者互动、胸前日记、肩后背包、游戏内起手和前往墓地"),
    source("TWDS_CN", "中文玩家逐日实录，第一章原版",
           "https://www.bilibili.com/video/BV1r34y1C76D/",
           "firsthand_gameplay", "中文通称、巴士、各片区和章节实玩"),
    source("TWDS_PLOT", "中文第一章逐任务实玩记录与画面",
           "https://www.bilibili.com/read/cv23142651/",
           "firsthand_gameplay", "亨利地图、浅滩话筒、天使雕像、梅的灯和棺材、凯西与储备库标记"),
    source("TWDS_CRAFT", "Cas 与 Chary 发售版亲测",
           "https://roadtovr.com/cas-chary-present-walking-dead-saints-sinners-gameplay-overview/",
           "firsthand_gameplay", "肩后背包、胸前日记、巴士回收桶、漫画质感、早期舒适选项"),
    source("TWDS_DEV", "Skydance 设计演讲，圣徒与罪人原版 VR",
           "https://media.gdcvault.com/GDC%2B2021/33138_VRDC21_Saints%26Sinners.pdf",
           "official_guide", "第一人称抓取、人手与物件、虚拟身体及与原作叙事关系"),
    source("TWDS_NEWS", "Skydance Steam 916840 原版开发公告",
           "https://steamcommunity.com/app/916840/allnews/",
           "official_release", "Aftershocks 是储备库后续，同一 SteamVR 本体的免费追加；旧街区重访"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("bus_start", "亨利留下的墓地巴士与第一回整理", (
        ("你第一次走进亨利的巴士，墙上有照片，桌上也摊着字条。先看什么？",
         "看照片，认认亨利去过的地方|翻桌上的字条，找储备库的来历|先看看巴士里能放下哪些东西", "w s y", "TWDS_BUS TWDS_PLOT"),
        ("回巴士时背包里有吃的，也有捡来的旧物。你先怎么腾地方？",
         "把吃的留在巴士里，下趟再拿|把确定用不上的旧物丢进回收桶|先留一件看着有意思的旧物", "g y c", "TWDS_BUS TWDS_CRAFT"),
        ("清晨，你站在巴士外的三张工作台前。你想先查哪样？",
         "找扩大背包的那项升级|看有什么能改善下一趟的补给|把工作台的项目都翻一遍再定", "b h q", "TWDS_BUS TWDS_PLOT"),
    )),
    ("shallows", "浅滩蓝屋与小船回程", (
        ("小船刚靠浅滩，你知道蓝色宅邸里有个话筒，街对面还有人想说话。你先去哪？",
         "去蓝宅，把话筒先带回去|先听车库旁的人把话说完|沿街走一段，认认这一带", "q r w", "TWDS_PLOT TWDS_CN"),
        ("蓝宅二楼，同一趟里有机会看到任务话筒和小天使雕像。你愿意先做哪件？",
         "带上话筒，接着推进亨利的线索|先找雕像，再回来拿话筒", "q c", "TWDS_PLOT TWDS_CN"),
        ("浅滩的钟还没响，你已完成主要目的。下一个空当怎么用？",
         "回小船，把今天带回来的东西收好|多看一会儿这片街区的空屋|再去看车库旁那位幸存者的事", "y w o", "TWDS_PLOT TWDS_CN"),
    )),
    ("radio", "真实剧情无线电与线索入手", (
        ("亨利的无线电还缺一件东西，巴士上的字条已经能读。你先做哪件？",
         "把字条读完，弄清他在等谁|到小船边看去浅滩的地图|先把能装上的零件在巴士里摆好", "s w y", "TWDS_BUS TWDS_PLOT"),
        ("接通第一通陌生人的无线电时，对方明显有所保留。你更想怎么接话？",
         "先打听储备库，别让对话绕开正题|听听他为什么会在那头等人", "q o", "TWDS_PLOT TWDS_CN"),
        ("无线电说完，外面的墓地忽然亮了一盏灯。你接下来想做什么？",
         "出巴士看看灯从哪里亮起来|先翻任务日记，把刚听到的事理清|把刚带回的东西收好，再去看灯", "w s y", "TWDS_PLOT TWDS_BUS"),
    )),
    ("journal", "随身日记与地图线索", (
        ("墓地出现了新动静，胸前日记也能翻了。你会先按线索去看，还是先认方向？",
         "先沿着亮灯的位置走过去|翻日记，确定这一步跟哪条线索有关|先记住回巴士的路，再去看看", "w s y", "TWDS_PLOT TWDS_INTRO"),
        ("准备乘小船第二次出门，你已经在巴士读过线索。临走再看什么？",
         "翻开小船地图，看看能去哪|翻日记，确认下一件事要找谁|回身看巴士上的照片，认认地方", "w q s", "TWDS_BUS TWDS_PLOT"),
        ("你拿着胸前的日记，又能直接用手取下肩后的背包。出发前你习惯先用哪个？",
         "先看日记，这趟只定一件要办的事|先看背包，确认还有地方放东西|直接去小船，到了再决定做什么", "q y w", "TWDS_INTRO TWDS_CRAFT"),
    )),
    ("backpack", "有限背包位的几类真实物件", (
        ("背包只空一格，面前有旧瓶子和罐头。你会带哪个回亨利的巴士？",
         "旧瓶子，回去能丢进回收桶|罐头，到了巴士留着之后吃", "y g", "TWDS_BUS TWDS_CRAFT TWDS_PLOT"),
        ("准备离开蓝宅，你看到了小天使，手里也有想带回的杂物。只带走一样时怎么选？",
         "带雕像，想在巴士留个纪念|带杂物，回去还有一项改良等材料", "c b", "TWDS_PLOT TWDS_BUS"),
        ("这趟回巴士，你既带回了补给，也捡了几件能回收的东西。你会先处理哪堆？",
         "把补给收起来，下一趟带什么心里有数|立刻回收杂物，看看差的材料够没够", "g y", "TWDS_BUS TWDS_CRAFT"),
    )),
    ("day", "巴士睡觉、钟响和小船行程的取舍", (
        ("太阳还没落山，你已经回了巴士。你怎么用睡前这段空当？",
         "把亨利的字条和新线索对一对|把今天找回来的东西摆回固定位置|去工作台看看能不能把背包再扩一格", "s y b", "TWDS_BUS TWDS_PLOT"),
        ("醒来后小船还在原处，你昨天只走过浅滩的一部分。今天准备怎么走？",
         "回浅滩，把昨天漏看的地方逛完|按照日记推到下一个目的地|先在巴士检查物资，收拾好再定", "w q y", "TWDS_BUS TWDS_PLOT"),
        ("今天只打算坐小船走一趟。巴士外的工作台还没升，墓地也有新动静，你想怎么安排？",
         "先去看看墓地那盏灯|把材料用掉，能升级就先升|直接上小船，尽量把白天留给街区", "s b w", "TWDS_PLOT TWDS_BUS"),
    )),
    ("may_casey", "梅、凯西与亨利三条人物线", (
        ("梅把东西留在墓地石棺里，凯西也在等你回话。两条线都到手时先跟哪条？",
         "去查石棺，想知道梅和亨利的关系|回巴士听凯西说完，他的事耽误不起", "s o", "TWDS_PLOT TWDS_CN"),
        ("凯西那边的线索要到学校去查。出发前你会先准备哪件事？",
         "在日记里理清凯西请你找谁|先看小船地图上学校的位置|检查背包空间，给这趟带回的东西留位", "s w y", "TWDS_PLOT TWDS_CN TWDS_CRAFT"),
        ("亨利留下来的字条和巴士照片都在，哪样更值得你再看一眼？",
         "读字条，想弄懂他没来得及说的事|看照片，想认出旧城是哪一片", "s w", "TWDS_BUS TWDS_PLOT"),
    )),
    ("world", "洪水后的街屋、实景陈设与安息之地", (
        ("安息之地除了巴士，后来还能去墓穴和教堂。第一次看到新路，你想怎么走？",
         "先去看看通向哪里，走到新地方再说|对着日记走，先处理灯给的线索|先在这一带慢慢看，弄清教堂和墓地的关系", "w q p", "TWDS_PLOT TWDS_CN"),
        ("第一次走进浅滩的屋子，你愿意在哪多停一分钟？",
         "在有旧家具的房里，看这里以前怎么住人|走到摆着小天使的地方，看看能不能带走|把时间留给任务要找的话筒", "r c q", "TWDS_PLOT TWDS_STORE"),
        ("墓地比街区安静，刚回巴士的你更愿意做哪件小事？",
         "站在巴士里听一会儿外头的声音|看看从各地带回来的东西|翻开日记，看看这一天多了什么线索", "h c s", "TWDS_BUS TWDS_DEV TWDS_PLOT"),
    )),
    ("memory_place", "回想游戏最留下印象的空间", (
        ("回想你的第一天，哪个地方让你最快觉得自己到了这座城？",
         "被当成家的墓地巴士|临水停靠的小船和街屋|蓝宅里留着的旧摆设", "h w r", "TWDS_PLOT TWDS_BUS TWDS_STORE"),
        ("想起墓地那盏灯，你对哪一刻还记得最清楚？",
         "看到安静的墓地突然有了动静|意识到亨利留下的事还没结束|往新区域走时，发现这里比巴士周围大得多", "f s w", "TWDS_PLOT TWDS_CN"),
        ("要给别人讲你在《圣徒与罪人》住过的地方，你会先提哪幕？",
         "回巴士时伸手把背包拿下来的感觉|亨利钉在墙上的照片和地图|用小船地图选下一站的那一刻", "i s w", "TWDS_INTRO TWDS_BUS TWDS_PLOT"),
    )),
    ("memory_people", "回想剧情中的在意对象", (
        ("走过储备库最后那段，你记得更深的是哪件事？",
         "凯西的处境让我一直惦记|储备库前几条线终于合在了一处|决定做完之后，这座城给我的感觉变了", "o p r", "TWDS_PLOT TWDS_STORE"),
        ("回想第一次听无线电里的陌生声，你为什么想再联系一次？",
         "想知道那头的人遇到了什么|想弄明白亨利怎么一步步找到这条线|想看这段对话会把我引去哪里", "o s w", "TWDS_PLOT TWDS_CN"),
        ("刚认识梅时，哪件事最让你想接着看她这条线？",
         "她和女儿在这座城怎么过日子|她为什么把联络留在墓地|她跟塔楼的关系到底是怎样", "o p s", "TWDS_PLOT TWDS_CN"),
    )),
    ("memory_loop", "回想每天重复回家的动力", (
        ("开小船回巴士的路上，你会为了什么期待第二天？",
         "想把没走完的街区补完|想拿刚捡的东西做一次工作台升级|想听无线电里的人接下来怎么说", "w b o", "TWDS_PLOT TWDS_BUS"),
        ("回想你几次靠岸，什么最容易让你觉得今天这一趟值了？",
         "日记上终于能划掉一件挂了几天的事|我带回来一件在那条街上才看见的东西|回到巴士以后，家里有件东西变好用了", "q c b", "TWDS_BUS TWDS_CRAFT TWDS_PLOT"),
        ("戴着头显进入巴士，你后来最舍不得省掉哪个动作？",
         "翻自己的任务日记|把肩后的背包取下，看今天带回什么|看看已经留在巴士里的收藏", "s i c", "TWDS_INTRO TWDS_CRAFT TWDS_PLOT"),
    )),
    ("memory_return", "原版值得回去的理由与可换的后日谈", (
        ("现在让你从第一天再玩，你最想换掉自己哪种习惯？",
         "不急着找话筒，先好好逛浅滩|把无线电和纸条连起来读，留心亨利|把喜欢的东西留在巴士里，减少随手扔掉的次数", "w s c", "TWDS_BUS TWDS_PLOT"),
        ("你体验过免费后续 Aftershocks，回到见过的街区时更在意什么？",
         "认出老地方这次多了哪些变化|看看储备库的事对城里还有什么影响|把后续出现的收藏一件件带回去", "w s c", "TWDS_STORE TWDS_NEWS"),
        ("如果只能留下一段原版实玩的回忆，你会选哪段？",
         "自己用手翻日记、摸到背包|第一次摸回墓地巴士，看见布置好的落脚处|无线电接通以后，发现有人在等你的回答", "i h o", "TWDS_INTRO TWDS_BUS TWDS_PLOT"),
    )),
]


PACKS = [pack(
    "saintsandsinnerspcvr", "行尸走肉：圣徒与罪人", ["steam-916840"],
    "Windows SteamVR 2020 正式本体，包含免费 Aftershocks；对应 App 916840。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("中文题干用玩家常见叫法，题面只涉及地图、物件、叙事、UI 和虚拟体验。",),
)]
PACKS[0]['sources'] = SOURCES
