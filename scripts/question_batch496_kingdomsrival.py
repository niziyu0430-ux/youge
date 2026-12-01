"""龙吟天下工作室《三國.爭霸》PC 独立问卷。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("KRV_store", "龙吟天下工作室 PC 商店",
           "https://store.steampowered.com/app/3815730/?l=schinese",
           "official_store", "103 城、离线、觉醒分支、套装羁绊、自由剧本和异步竞技回看。"),
    source("KRV_tap", "龙吟天下工作室的同名 TapTap PC 概览",
           "https://www.taptap.cn/app/775984/all-info",
           "official_store", "Windows/macOS、武将职业与成长、吕布/张飞/诸葛亮/周瑜/曹操名单。"),
    source("KRV_cards", "该 App 名将卡牌画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3815730/ec65980864f1397b10440146450c0e3df6cd1355/ss_ec65980864f1397b10440146450c0e3df6cd1355.1920x1080.jpg?t=1790131221",
           "official_store", "六位以上并排角色缩略图，当前金框人物及大立绘、上方资源栏。"),
    source("KRV_terrain", "该 App 带 HUD 的开拓 UI",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3815730/cb0df1fc6110e6e5b190b7eb8a861193e887c77e/ss_cb0df1fc6110e6e5b190b7eb8a861193e887c77e.1920x1080.jpg?t=1790131221",
           "official_store", "繁荣、领地道路配额、四种资源、出发地选择、开拓格与民力读数。"),
    source("KRV_city", "该 App 城邑鸟瞰图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3815730/a403dd5a727bf9870242e982afed23781d28c338/ss_a403dd5a727bf9870242e982afed23781d28c338.1920x1080.jpg?t=1790131221",
           "official_store", "方形核心城堡、多条城内道路、规划格和上方资源栏，取美术与界面。"),
    source("KRV_world", "该 App 同屏城邑地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3815730/64695780b801af5b102a752f4e63345d411bf1f5/ss_64695780b801af5b102a752f4e63345d411bf1f5.1920x1080.jpg?t=1790131221",
           "official_store", "河边城邑、彩色地块、头像、彩色标记和版图，只取视觉。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("prosperity", "繁荣和产出", (
        ("刚回游戏，左上的繁荣和上沿的物资都变了，先查哪个？",
         "先核对繁荣涨没涨|先看目前的木石粮储备", "f y", "KRV_terrain KRV_store"),
        ("离线回来，四列物资产出一起在跳，你先看什么？",
         "找出最接近上限的一种|核对哪一栏是自己想攒的", "p y", "KRV_terrain KRV_store"),
        ("市镇有了新的繁荣读数，你准备怎么用这点游戏时间？",
         "看着数值变化把城市整理一遍|离开城市去看下一处版图", "g w", "KRV_terrain KRV_world"),
    )),
    ("plot", "地块和道路读数", (
        ("准备点开拓，见到有格数和民力两条提醒。你先查什么？",
         "先看已选地块数|先核对当前剩下多少民力", "p y", "KRV_terrain"),
        ("上沿显示领地满、道路还有空位，你会先做哪件事？",
         "核对哪块已经算入领地|先看道路读数还有多少", "p y", "KRV_terrain"),
        ("城外选中一块带数字的格子，你还想核对哪块？",
         "读右侧选择栏里的明细|先看其他色格有哪些图标", "p w", "KRV_terrain"),
    )),
    ("build", "城邑与全图", (
        ("打开都城的鸟瞰图，你会先看核心城还是街道？",
         "留在方形中心城看看细节|绕着城内街巷认位置", "a w", "KRV_city"),
        ("从城内图切回沙盘，你想怎样认出原来的地点？",
         "对照城镇的屋顶轮廓|顺河看周边出现的城名", "a w", "KRV_city KRV_world KRV_terrain"),
        ("新认出河岸那片城，你打算继续看旁边还是退回城？",
         "沿同屏河道再找一处|回熟城看看收支面板", "w y", "KRV_world KRV_terrain"),
    )),
    ("cardrow", "名将卡面取舍", (
        ("名将页底下不少熟面孔，你这次挑谁看？",
         "点一位一直用的人|翻一张之前认不出来的卡", "r w", "KRV_cards"),
        ("金框和大立绘同屏，切下一张后你先看什么？",
         "认清大立绘和人物配色|回看当前是哪格缩略图", "a p", "KRV_cards"),
        ("进名将页前只有两分钟，你最愿意看哪项？",
         "看看周瑜或诸葛亮长什么样|去看这两位谋士的成长项", "a b", "KRV_store KRV_tap KRV_cards"),
    )),
    ("awakening", "职业和觉醒", (
        ("翻开一位名将的分支觉醒，你会先看熟路还是新路？",
         "看看一直养的那条还能开啥|先读另一条分支给什么", "g i", "KRV_store KRV_tap"),
        ("曹操、周瑜的类型不同，你更想先研究谁？",
         "看曹操的统帅成长|看周瑜作为谋士的能力", "b p", "KRV_tap"),
        ("一位常用武将刚能继续觉醒，你要先查装备还是分支？",
         "看分支往哪项成长|看看现在的装备羁绊", "g b", "KRV_store"),
    )),
    ("props", "神兵与人物演出", (
        ("角色有了游戏内的专属装备，你会先留意什么？",
         "看带来的羁绊变化|看看换上后的角色演出", "b a", "KRV_store"),
        ("城务忙完还有一点时间，你最想补哪边？",
         "翻工坊里的装备条目|回觉醒页看看人物进度", "c g", "KRV_store"),
        ("给两位角色都翻过专属装备资料，你更想做什么？",
         "把手边熟悉的搭配整理好|试以前没配过的羁绊", "y i", "KRV_store"),
    )),
    ("history", "自由剧本阅读", (
        ("能开不同三国剧本，你会先走已有故事还是试架空的？",
         "挑熟悉故事看它怎么演|试个和史书走向不一样的", "s i", "KRV_store"),
        ("自由剧本可重演三国事件，你先查年份还是主角？",
         "先按年代挑没开过的一段|根据主角和自己的兴趣选", "w r", "KRV_store"),
        ("刚看完一段有专属演出的故事，你还有空玩一小会儿。",
         "继续开后面的剧情|去角色页看看出现的人", "q c", "KRV_store KRV_tap"),
    )),
    ("halls", "异步回顾与经营", (
        ("打开异步竞技页，你想先看本次结果还是回放？",
         "直接确认结果有没有变化|回看自己觉得有意思的一段", "k f", "KRV_store"),
        ("能看回放，也能回城整理挂机所得。你今天先做啥？",
         "先看完排队等着的回放|回城理清这次资源", "f y", "KRV_store KRV_terrain"),
        ("想继续玩但今天时间短，你会怎么安排？",
         "专心对照一段已有回放|给常用武将查一项养成进度", "t g", "KRV_store"),
    )),
    ("art", "城镇和角色画面回顾", (
        ("提到三國.爭霸你先认出哪幅图？",
         "绿瓦城和亮起来的相邻格|方城里一排排屋顶和街道", "w a", "KRV_terrain KRV_city"),
        ("看过名将一整列以后，你记住的是哪种细节？",
         "切换人物时的大立绘|底下缩略图的排序", "a c", "KRV_cards"),
        ("河边和方城相比，你更记得哪处？",
         "河水拐弯经过的城|方城中央几圈街道", "w a", "KRV_world KRV_city"),
    )),
    ("manage", "内政习惯回顾", (
        ("回城面板最常看的数字是哪一块？",
         "繁荣与道路领地读数|上沿的四项物资储量", "f y", "KRV_terrain"),
        ("每次回来继续打理城市，什么进展更会让你留意？",
         "离线攒出的物资能用了|之前不认识的城渐渐认全", "g w", "KRV_store KRV_terrain KRV_world"),
        ("开拓格旁哪种信息你记得最清？",
         "选中几格与还有多少民力|小地图空间与不同的地块颜色", "y w", "KRV_terrain"),
    )),
    ("paths", "武将养成回顾", (
        ("哪种看武将的方法更像你平常的玩法？",
         "先看当前是谁和他的画风|查职业和分支的养成路线", "a b", "KRV_cards KRV_store KRV_tap"),
        ("玩久了以后，哪位的成长更想继续了解？",
         "诸葛亮这类谋士|曹操这类统帅", "p o", "KRV_tap"),
        ("如果重开一晚，你最想多留时间给什么？",
         "研究一条没走过的觉醒分支|试没看过的专属人物演出", "i a", "KRV_store KRV_tap"),
    )),
    ("compare", "赛局回放和剧情偏好", (
        ("想到上次离开这款的时候，哪项最让你想接着玩？",
         "翻下一段历史剧本|再整理熟悉城镇的资源", "s y", "KRV_store KRV_terrain"),
        ("回到旧内容，你更愿意找哪一类？",
         "曾经玩过的回放|以前没弄清的人物自己的故事", "f s", "KRV_store KRV_tap"),
        ("同是三国地图，玩这个版本你常回看哪块？",
         "城里很多街巷的鸟瞰界面|一段历史剧本讲出的不同结果", "a s", "KRV_city KRV_store"),
    )),
]


PACKS = [pack(
    "kingdomsrival", "三國.爭霸", ["steam-3815730"],
    "Steam 3815730，Windows 与 macOS 正式客户端（龙吟天下工作室）",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("官方中文产品介绍与带实际 HUD 的对应 App 图片互核，采用繁荣、产出、开拓格、角色成长、赛事回看及版图。宣传中的福利和将来更新不作题面。",),
)]
PACKS[0]['sources'] = SOURCES
