"""E-Cell 2022 原生 Windows 科普小品，以水墨事件、绿色卡通组织、图标收集、试炼2-5与游戏 HUD 为事实锚点。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("BFCL_STORE", "E-Cell 正式简中 Steam Windows 本体",
           "https://store.steampowered.com/app/1362480/Battlefield_Cell/?l=schinese",
           "official_store", "发行版本、水墨彩绘、鼠标单人轻策略、突发事件、形象和音乐"),
    source("BFCL_EVENT", "E-Cell 正式商店实机：伤口事件水墨插画",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1362480/ss_db20915f260f2ed3dedc5922a964d91361645653.1920x1080.jpg?t=1659617782",
           "official_guide", "橙蓝画面、运动鞋小孩和膝上擦伤，衔接游戏事件"),
    source("BFCL_LIST", "E-Cell 正式商店实机：游戏内病原体库条目总览",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1362480/ss_65fd2055bb964c6d8718d7c3b4db702abd7ce86e.1920x1080.jpg?t=1659617782",
           "official_guide", "粉红方块、黄圆点、紫多边形、编号和锁定格"),
    source("BFCL_PLAY", "E-Cell 正式商店实机：正式关卡画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1362480/ss_9bc8825842a6aaaec95d195b288f6e35fadcb909.1920x1080.jpg?t=1659617782",
           "official_guide", "绿色组织细胞、黄色圆角色、底部选择圆盘、鼠标说明卡、右下入侵者和暂停按钮"),
    source("BFCL_START", "E-Cell 正式商店实机：试炼 2-5 免疫记忆开场图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1362480/ss_0858bcc4f6fe43b4850871371f8330b895370630.1920x1080.jpg?t=1659617782",
           "official_guide", "数个绿色卡通角色围成圈，界面名称、底部按钮和进度点"),
    source("BFCL_CARDS", "E-Cell 正式商店实机：游戏中解锁的新图鉴纸页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1362480/ss_3c591bcdcec654b7494bfbf966ce860579e8d184.1920x1080.jpg?t=1659617782",
           "official_guide", "NEW 图标、形象、本体简介页与分栏书签"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("injury_story", "正式事件画面与从外界切到水墨场景", (
        ("出现「事件：伤口」画面时，小孩正捂着膝盖。下一步你想先做什么？",
         "把画面看完，想知道关卡是从什么事引出来的|直接进关，想先看画面会切到哪里|多看一眼插画的色彩和表情，再点下去", "s f a", "BFCL_EVENT BFCL_STORE"),
        ("从户外的擦伤插画切到粉橙色关卡，屏幕上还没忙起来。你怎么用开头这一会儿？",
         "看看关卡里哪些形状是绿色组织|先看底下的选择栏，认认上面的图|等这一幕开始动，再跟眼前的节奏走", "w y f", "BFCL_EVENT BFCL_PLAY"),
        ("重玩时又看到伤口的水墨画，你更想怎么过这次转场？",
         "停一下，看看事件跟前一段游戏有没有联系|点过画面，先看这关新的图标和摆法|留意颜色和音乐换没换，再接着走", "s w a", "BFCL_EVENT BFCL_STORE BFCL_START"),
    )),
    ("green", "绿色卡通组织角色和清晰的开场画面", (
        ("绿色小圆脸围了一圈，屏幕中间还写着试炼名字。你第一眼先看哪里？",
         "看它们围起来的样子，记住开场布局|读完关卡名字，再看底下可以选什么|扫一眼图标，想知道哪个我用过", "w s q", "BFCL_START BFCL_PLAY"),
        ("关卡里左边是绿色卡通角色，右边已经出现别的形状。手放到鼠标上时你先做什么？",
         "先认绿色角色在画面哪个位置|点一个熟悉的圆图标，看看说明|先把两边的形状和下方的小图对一对", "w q p", "BFCL_PLAY BFCL_START"),
        ("你已经见过绿色圆脸好几次，这关的摆法却不一样。开头怎么选？",
         "多看一眼这回的位置和数量|先按以前熟悉的玩法开下去|想先看看这关还有哪种卡通角色", "p h w", "BFCL_PLAY BFCL_START BFCL_STORE"),
    )),
    ("panels", "底栏圆形按钮和左侧信息卡", (
        ("下方圆盘有亮的也有灰的，左边能出现说明卡。你先怎么认这些角色？",
         "点亮着的图标，先看它叫什么|对着画面认它的颜色和外形|保留自己用惯的那一项，其他等见到再看", "p w h", "BFCL_PLAY BFCL_START"),
        ("鼠标指过一个圆图标，左边的卡片显示了角色名。下一步更想做什么？",
         "把卡片读一遍，再回到关卡|试另一个图标，看两张说明哪点不一样|把注意力留给已经能看到的关卡画面", "s p q", "BFCL_PLAY"),
        ("右边「入侵者」的小图和下面的圆图标同时出现。你习惯先对哪边？",
         "先对照右边图示，把同色形状认出来|先把能选的圆图标看清，再决定下一步|先等一会儿，看看哪侧最先有变化", "p y f", "BFCL_PLAY BFCL_START"),
    )),
    ("trial", "2-5 免疫记忆试炼与可换的早期关卡", (
        ("「2-5 免疫记忆」字样出现，你比上次多认出一个按钮。会先做什么？",
         "开试炼，看看图标什么时候开始变|先留在开场认一遍新旧图标|想回一次早期关卡，熟悉上次没用过的卡通角色", "f p t", "BFCL_START BFCL_PLAY"),
        ("回到一张见过的试炼，开头一圈绿圆脸还没动。你想先尝试什么？",
         "按上次熟悉的图标来，看看画面是不是一样|先换个已经能用的游戏角色|先从关卡开头仔细看一遍摆法", "h i p", "BFCL_START BFCL_PLAY BFCL_STORE"),
        ("第一次看清顶部的彩色点和右上角暂停图标，你会先用哪样？",
         "先看彩色点怎样随关卡往前走|开暂停给自己几秒，认一下底栏|不切换界面，按眼前的变化继续", "y t f", "BFCL_START BFCL_PLAY"),
    )),
    ("collection", "早期图鉴的编号、形状与锁定位置", (
        ("打开游戏图鉴，前三格的形状颜色都不同，底下还有一个问号。你先点哪项？",
         "点自己在关里认得的形状|挑颜色最特别的一项，先看它的画|从 001 开始照顺序看", "p a c", "BFCL_LIST BFCL_CARDS"),
        ("图鉴中一行是黄色圆点，一行是紫色多边形。想找上次见到的图标，先怎么认？",
         "顺着编号找当时记下的那一行|对照外形，看到像的就点开|先翻本页几个亮着的条目，再确认", "y a c", "BFCL_LIST BFCL_PLAY"),
        ("图鉴末尾还锁着一格，前面有几页可以翻。你接下来想做什么？",
         "把已经能翻的页看全|去继续过关，之后再回来看看它有没有亮|打开自己最喜欢的图，看看纸页细节", "c q a", "BFCL_LIST BFCL_CARDS BFCL_STORE"),
    )),
    ("card_detail", "NEW 纸页和书签分栏", (
        ("新图鉴弹出厚纸页，一边是卡通图，一边有简介。你先看哪边？",
         "先看图，想记住这个形状|先读简介，弄清它跟刚才那关的关系|翻右边的小书签，看看还有没有下一页", "a s w", "BFCL_CARDS BFCL_LIST"),
        ("纸页角落有「NEW!」，预留的图鉴列表也在。你怎么整理刚见过的新角色？",
         "先把新页看完整，再回目录|带着印象回页面，记住它排在哪一格|想回关卡看看同样的图标还会不会出现", "c y w", "BFCL_CARDS BFCL_LIST BFCL_PLAY"),
        ("图鉴简介和游戏里鼠标浮出来的卡片都能读。你想先用哪一种？",
         "翻纸页，一次看一项更安心|在关卡底下看即时卡片，更容易对上画面|把两种说明摆到脑子里对一下，再继续", "h f p", "BFCL_CARDS BFCL_PLAY"),
    )),
    ("stage_control", "暂停、顶部彩点、右下角色图示的操作节奏", (
        ("屏幕已经开始动，顶部彩点正在变。你觉得信息太多时会怎样？",
         "先点暂停，只看懂当前一个图标|接着让画面走，靠变化认清这一段|先专注画面右下的图示，再顾别处", "y f q", "BFCL_PLAY BFCL_START"),
        ("你在关卡中停了一下，重新开始前想看哪个位置？",
         "看左侧刚才出现的名称卡|看上面还有多少进度没走|看右下角换没换成新形状", "p q w", "BFCL_PLAY BFCL_START"),
        ("几个卡通角色同时来到画面中间，你最想先试哪种小调整？",
         "先用鼠标看看底下没熟悉的一个图标|保留正在用的那个，先认画面变化|暂停一下，把绿色角色和侧栏的图形对上", "i h y", "BFCL_PLAY BFCL_START BFCL_STORE"),
    )),
    ("visual_change", "游戏内艺术和角色辨认", (
        ("同一个小图标在右下角是简单形状，在图鉴纸上是彩绘。你选哪种先看？",
         "去图鉴读彩图，想记住它的样子|留在关卡看它出现时的反馈|先比一下两种画面里哪些地方画得一样", "a f p", "BFCL_PLAY BFCL_CARDS BFCL_LIST"),
        ("暖色水墨底图和绿色小角色放在一起。要给人看一次开局，你会先指哪里？",
         "指这一圈绿色角色，他一眼就能分清|先停在背景画面，让他看看水墨|比给他看游戏里的形状和图鉴图", "o a p", "BFCL_STORE BFCL_PLAY BFCL_START BFCL_CARDS"),
        ("实际关里同时有音乐和不同形状的角色。重新玩熟悉的一关，你想多注意哪样？",
         "重听一遍这一关的背景音乐|留意同一图标在场上怎样动|看看角色说明卡有没有漏读的词", "a f s", "BFCL_STORE BFCL_PLAY"),
    )),
    ("memory_art", "回顾水墨事件与游戏色彩", (
        ("回想《战地细胞》最先让你停下的画面是哪张？",
         "小孩捂着膝盖的水墨插画|粉橙色底上那一圈绿色小圆脸|图鉴里带「NEW!」的那张纸页", "s a c", "BFCL_EVENT BFCL_START BFCL_CARDS"),
        ("你记得这作把同一种形状画得最好看的地方在哪？",
         "住在水墨关卡里的小人|有序号和颜色标记的图鉴目录|放大后带纸纹的简介页", "a y c", "BFCL_PLAY BFCL_LIST BFCL_CARDS"),
        ("再看这作的水墨调子，你更容易想起什么？",
         "事件画里的小孩和绿草|关卡里绿、黄、紫几个形状的层次|背景音乐让画面看起来像慢一点了", "s a h", "BFCL_EVENT BFCL_PLAY BFCL_STORE"),
    )),
    ("memory_trial", "回顾学会辨认游戏角色和试炼", (
        ("试炼 2-5 或更早的关卡里，哪次最像你真的上手了？",
         "不用把底下的圆图标逐个读过也能认|明白自己在等哪个进度变化|连图鉴的形状和关里的画面也对上了", "t y p", "BFCL_START BFCL_PLAY BFCL_LIST"),
        ("哪次试玩让你更想继续过关？",
         "看到一圈绿圆脸出现，想再进下一关看看|一会儿就看懂了上面的效果和进度|发现结束后又能多认一种形状", "w f c", "BFCL_START BFCL_PLAY BFCL_CARDS"),
        ("之前需要停下来才能读的关卡，现在能连着走了。你最喜欢进步在哪？",
         "不用翻小卡片太久就能辨图|知道什么时候暂停能把画面对清|在画面变快时也能看到原来没留意的细节", "t y f", "BFCL_PLAY BFCL_START"),
    )),
    ("memory_collect", "回顾图鉴和文字体验", (
        ("你第一次看到图鉴新增一项，什么更让你接着翻？",
         "想把空着的编号慢慢填起来|想看下一个角色在画里长什么样|想知道刚过的场景为什么会出现在这里", "c a p", "BFCL_LIST BFCL_CARDS BFCL_STORE"),
        ("想起图鉴上的红色小形状，你最记得哪一点？",
         "在图鉴页上第一次把颜色和名称对到一起|关卡结束后才认出它以前也出现过|更喜欢画里那个放大后的样子", "p s a", "BFCL_LIST BFCL_CARDS BFCL_PLAY"),
        ("如果晚点只想回来翻一页，你优先选哪一页？",
         "带新标记、上次还没读的一页|自己在关里反复见到的那一项|一个最喜欢造型的插画条目", "c p a", "BFCL_LIST BFCL_CARDS BFCL_PLAY"),
    )),
    ("memory_return", "用最有辨识度的方式重访", (
        ("只玩五分钟再关《战地细胞》，你会想干什么？",
         "回一关试炼，看看自己是否还能认清圆盘|翻游戏图鉴，把上次没看的纸页读完|从事件开场慢慢看一次画和音乐", "t c a", "BFCL_START BFCL_PLAY BFCL_CARDS BFCL_EVENT BFCL_STORE"),
        ("要带朋友只看懂一个地方，你想先给他看什么？",
         "绿圆脸围住关卡标题的开场画面|右下角几个形状怎样跟目录对得上|小孩的事件画怎样切进关卡", "a p s", "BFCL_START BFCL_LIST BFCL_EVENT BFCL_PLAY"),
        ("后来你想到这作时，哪样最容易让你再开一局？",
         "想看看以前没认出来的卡通角色|这回想把熟关过得更顺一些|想回关卡听一会儿背景音乐", "w t h", "BFCL_STORE BFCL_PLAY BFCL_CARDS"),
    )),
]


PACKS = [pack(
    "battlefieldcell2022", "战地细胞", ["steam-1362480"],
    "Steam 1362480 2022-08-04 正式单人简中 Windows 本体。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("以官方实机画面验收。只问看图、虚拟关卡、保护卡通角色、浏览基础科普和音乐的选择，不讲病原体传播、改造和真实生物程序。",),
)]
PACKS[0]['sources'] = SOURCES
