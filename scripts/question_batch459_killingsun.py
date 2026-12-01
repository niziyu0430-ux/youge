"""221 Games 的《抗日大刀队：日军总部》PC 专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("KSUN_STORE", "Steam 简中本体与关卡说明",
           "https://store.steampowered.com/app/1347350/Killing_Sun/?l=schinese",
           "official_store", "221 Games、Windows 单人、27 关、马蹄形关卡、秘密地点罗盘标记、部分手柄支持"),
    source("KSUN_FILTER", "221 Games 已发 2022 年 9 月更新",
           "https://steamcommunity.com/games/1347350/announcements/detail/5302448439004608005?l=english",
           "official_documentation", "1960s Film、1970s VHS、1980s TV、1990s PC 滤镜"),
    source("KSUN_SAVE", "221 Games 已发选图、存档和按键说明",
           "https://steamcommunity.com/games/1347350/announcements/detail/3365893611974052911?l=english",
           "official_documentation", "选图、手动存档、按键说明和像素工作室标志"),
    source("KSUN_CAM", "221 Games 已发控制选项",
           "https://steamcommunity.com/games/1347350/announcements/detail/3092277647565419853?l=english",
           "official_documentation", "反转垂直视角、声音和界面"),
    source("KSUN_BEACH", "白沙水池和卡通汉堡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1347350/ss_f587be1e5c7d5f26a6a20d936f62f55cb5c99ed8.1920x1080.jpg",
           "official_product", "蓝水、沙地、树、汉堡形道具和砖墙"),
    source("KSUN_SEA", "蓝水与多边形白船",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1347350/ss_f9f6606382f77150ec3973d11065b038c4cd6095.1920x1080.jpg",
           "official_product", "蓝水、白船、草地和罗盘"),
    source("KSUN_BRIDGE", "白天砖桥与蓝门",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1347350/ss_d3743f08bb2d1a4e1bce7c19aed94f791ae52bd1.1920x1080.jpg",
           "official_product", "红砖桥、蓝门、彩色罗盘和底部蓝色栏"),
    source("KSUN_HEDGE", "夜间绿篱区",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1347350/ss_4056e6971fc85621ab5cb3328046f6d3c5d70556.1920x1080.jpg",
           "official_product", "深蓝夜色、绿篱、路灯和紫色问号"),
    source("KSUN_WOOD", "木纹室内和常规物件",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1347350/ss_e2a1cccb2213a3c7994b07383559bec410b68d7d.1920x1080.jpg",
           "official_product", "木纹、长桌、顶灯、远处小窗"),
    source("KSUN_HALL", "灰砖长廊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1347350/ss_bba21e3414249e3249bd464e096c6d87b2da4abf.1920x1080.jpg",
           "official_product", "灰砖长廊、灯和小桌"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("compass", "罗盘上的问号和地标", (
        ("绿篱边的罗盘亮着紫色问号。你怎么查？",
         "先找问号指的那片景|记住这处，沿路灯走完眼前的绿篱", "p y", "KSUN_HEDGE KSUN_STORE"),
        ("砖桥上罗盘有好几个标记，你先看哪个？",
         "先找一个没认过的标记|沿砖桥把眼前这片先走完", "p q", "KSUN_BRIDGE KSUN_STORE"),
        ("这关还有秘密地点没找到，你会怎么找？",
         "按罗盘翻一遍漏下的区域|去布景最不一样的角落看看", "p w", "KSUN_STORE KSUN_HEDGE"),
    )),
    ("filter", "四套正式复古滤镜", (
        ("第一次试复古画面，你最想先开哪个？",
         "1960 年代电影，看颜色怎么变|1990 年代电脑，看像不像旧游戏", "a s", "KSUN_FILTER"),
        ("红砖桥已经看过一遍。你想用什么样的画面重过？",
         "换成录像带风格，看看画面的不同|保持原画面，找之前没留意的细节", "a w", "KSUN_FILTER KSUN_BRIDGE"),
        ("夜里的绿篱在复古电视滤镜下有点难认。你会怎么做？",
         "换档更好认的风格|保留这档，去明亮关卡看一眼", "f a", "KSUN_FILTER KSUN_HEDGE KSUN_BEACH"),
    )),
    ("map", "正式加入的选图功能", (
        ("选图时还有半小时。你会先开哪一关？",
         "重开记得最清楚的砖桥|挑没见过的布景", "h w", "KSUN_SAVE KSUN_BRIDGE KSUN_STORE"),
        ("只打算重看一处，你怎么决定？",
         "挑之前有秘密没找完的一关|挑画面最想再看的一关", "c a", "KSUN_STORE KSUN_SAVE"),
        ("有些关卡还没玩，熟悉的一关也想重去。你怎么安排？",
         "先把没玩到的关推进一些|先从选图回到熟悉的一关", "q t", "KSUN_STORE KSUN_SAVE"),
    )),
    ("save", "正常手动存档和继续", (
        ("想留到下次接着找秘密，你什么时候手动存档？",
         "走到一个容易记住的地标就存|把当前罗盘标记都查完再存", "y c", "KSUN_SAVE KSUN_STORE"),
        ("走到新布景，今天时间不多了。你怎么收尾？",
         "先存下，下次来再好好看|看看新景的样子，再找个好认的位置存", "y w", "KSUN_SAVE KSUN_STORE"),
        ("重开游戏能接旧进度，也可以选图。你先去哪？",
         "从自己存的位置继续|重回另一关找漏下的秘密", "q c", "KSUN_STORE KSUN_SAVE"),
    )),
    ("sand", "白沙水池与汉堡造型道具", (
        ("白沙旁有个汉堡道具，远处还有砖墙。你先看哪边？",
         "过去看看卡通道具|看砖墙和水池怎么连成一片", "c a", "KSUN_BEACH"),
        ("从窄通道走到明亮沙地，你怎样接着逛？",
         "沿树荫和水边绕一眼|贴着画面里的砖墙走完这段", "w y", "KSUN_BEACH KSUN_HALL"),
        ("只剩一点时间看沙地了，你愿意在哪停？",
         "树和白石旁，看这块的颜色|水池边，看对面砖房的开口", "a p", "KSUN_BEACH"),
    )),
    ("seaside", "白船与岸边外观", (
        ("蓝水那头有一整艘白船。你会先看什么？",
         "船身和岸边的大小对比|罗盘上这一带有哪些提示", "a p", "KSUN_SEA KSUN_STORE"),
        ("白船衬着草地，你先留意哪边？",
         "顺着船身看简单的线条和颜色|回看刚从草地过来的方向", "a y", "KSUN_SEA"),
        ("前方是水面，身后还有罗盘标记没看。你怎么走？",
         "先往水边看一眼新布景|回去把漏下的标记查一下", "w c", "KSUN_SEA KSUN_STORE"),
    )),
    ("interior", "木纹房、灰砖房和识别地点", (
        ("有长桌和小窗的木屋里，你用什么认位置？",
         "看小窗和顶灯相对在哪|先找罗盘上认得的标记", "a p", "KSUN_WOOD KSUN_STORE"),
        ("灰砖走廊看起来都挺像。你怎样记住刚来过的位置？",
         "记下桌子和顶灯的相对位置|在容易认的位置先存一次", "p y", "KSUN_HALL KSUN_SAVE"),
        ("从蓝天砖桥进到室内顶灯下，你先做什么？",
         "看清屋里的布景和光线|用罗盘对一下自己的方向", "a f", "KSUN_BRIDGE KSUN_HALL KSUN_STORE"),
    )),
    ("comfort", "设置菜单和熟悉操作", (
        ("进游戏后发现上下视角用不惯，你怎么做？",
         "试着换垂直视角设置|留着原设置，在开阔沙地找手感", "f t", "KSUN_CAM KSUN_BEACH"),
        ("打算试试支持的手柄，你先做什么？",
         "在桥面上试试镜头高低和左右|保留熟悉的键鼠，先看完这段风景", "t y", "KSUN_STORE KSUN_CAM KSUN_BRIDGE"),
        ("开新关前看到了按键说明，你怎么确认操作？",
         "先扫一眼说明再开关卡|先开熟关，遇到不会的再查", "y t", "KSUN_SAVE KSUN_STORE"),
    )),
    ("lookback", "老派色彩和实机场景的回顾", (
        ("这款的老派画面里，你最记得什么？",
         "滤镜一换，同一面墙就变了气氛|蓝水和白船用很简单的色块就能认出来", "a f", "KSUN_FILTER KSUN_BRIDGE KSUN_SEA"),
        ("跟朋友聊到游戏画面，你会举哪一处？",
         "白船对着一整片蓝水|深蓝夜空底下的一排绿篱", "a w", "KSUN_HEDGE KSUN_SEA"),
        ("替它挑一帧缩略图，你最想用哪个？",
         "砖桥尽头的一扇蓝门|白沙中间浮着的汉堡", "a c", "KSUN_BRIDGE KSUN_BEACH"),
    )),
    ("routesmemo", "马蹄形地图和罗盘回忆", (
        ("想到它的马蹄形关卡，你先记起什么？",
         "绕完又认出开始见过的地方|一路对照建筑才摸清图的样子", "f p", "KSUN_STORE"),
        ("回想找秘密地点，你最喜欢哪一段？",
         "跟着罗盘问号多找了一圈|临时拐到以前没去的角落", "p w", "KSUN_STORE KSUN_HEDGE"),
        ("很久没玩后，你还能记得哪个发现？",
         "罗盘上一开始没认出的色标|灰砖房和开阔水面接在一起", "p a", "KSUN_STORE KSUN_HEDGE KSUN_HALL KSUN_SEA"),
    )),
    ("classicmemo", "回顾界面及复古选择", (
        ("要介绍给玩过老游戏的朋友，你先说哪点？",
         "复古滤镜怎样改变一张图|蓝色状态栏怎么让人想起旧游戏", "a f", "KSUN_STORE KSUN_FILTER KSUN_BRIDGE"),
        ("重新选一关时，你更想找回什么体验？",
         "不看说明也认得的界面节奏|第一次看到陌生布景的感觉", "t w", "KSUN_SAVE KSUN_STORE"),
        ("回想最初玩这款时，你还记得哪个组合？",
         "下方蓝条和正中的头像|暗砖和亮蓝水面摆在一起", "f a", "KSUN_BRIDGE KSUN_SEA"),
    )),
    ("endmemo", "回顾一次完整关卡和重玩的计划", (
        ("从二十多关挑一关以后再玩，你怎样选？",
         "挑还有秘密地点想补全的一关|挑当时记得住光线和布景的一关", "c a", "KSUN_STORE KSUN_SAVE"),
        ("结束这一趟，你最想记下什么？",
         "下回要重开的那张图|这次才第一次发现的位置", "y c", "KSUN_STORE KSUN_SAVE"),
        ("下次只开十分钟，你想去哪里？",
         "用选图回到喜欢的关看一圈|查罗盘上从来没认出的提示", "h w", "KSUN_STORE KSUN_SAVE KSUN_HEDGE"),
    )),
]


PACKS = [pack(
    "killingsun221gamessteam", "抗日大刀队：日军总部", ["steam-1347350"],
    "2020 Windows 正式本体，含 2022 已发布的界面更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("复古滤镜、马蹄形关卡、罗盘问号、选图、存档和实际场景。均为游戏中的显示、探索和回顾。",),
)]
PACKS[0]['sources'] = SOURCES
