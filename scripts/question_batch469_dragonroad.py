"""XuJie 的 Windows《龙道》正式本体专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("DRAGONR_STORE", "《龙道》Windows 本体简中商店",
           "https://store.steampowered.com/app/3380340/DragonRoad/?l=schinese",
           "official_store", "王阳明心学、四形象、开放任务、金币经验、支持 Windows 单人或历史最多四人"),
    source("DRAGONR_MAN", "发行方完整《龙道》操作手册",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3380340/manuals/fa92626bf04cef8e87fa2da3ff8c8b702d9b9de3/DragonRoadOperationManual_EN.pdf?t=1752761397",
           "official_documentation", "页 2 市场、页 10–11 小地图、页 12–14 任务表、奖励、普通控制选项和最多五独立存档"),
    source("DRAGONR_ACH", "发行方《龙道》任务及成就手册",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3380340/manuals/58753ea98ebddab0ccabd527eb1b89461ace9dda/DragonRoad_Achievement_Strategy.pdf?t=1767927012#page=9",
           "official_documentation", "王子回城、救麒麟及正式任务和成就的名称；仅取剧情线和成就"),
    source("DRAGONR_WORLD", "厂商已发《龙道》地图更新索引",
           "https://steamcommunity.com/app/3380340/allnews/?l=english",
           "official_documentation", "已发大世界地图与正式地图性能优化；其他游戏公告独立"),
    source("DRAGONR_LAND", "厂商 2026-10-01《龙道》实际产品更新",
           "https://steamcommunity.com/games/3380340/announcements/detail/695399726270383549?l=english",
           "official_documentation", "陆地马、海船、空中东西方龙、开放世界和本体主题"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("face", "实际可挑的四种形象", (
        ("《龙道》开局有四个形象。你先怎么选？",
         "先定一个最像自己想扮演的人|把四个外观都看一遍再决定", "r a", "DRAGONR_STORE"),
        ("换个形象重看开场，你先挑什么？",
         "挑上次没看过的女将军形象|挑熟悉但还没仔细看过的大元帅", "w a", "DRAGONR_STORE"),
        ("已经玩过一个形象，还想重开。你怎么挑？",
         "接着用熟手，把注意力放在故事上|换个完全不熟的形象跑一段", "s i", "DRAGONR_STORE"),
    )),
    ("tasks", "手册显示的任务栏与奖励", (
        ("当前等级有一项新任务，旧任务也还有奖励没拿。你先做什么？",
         "先把旧任务做完领完奖励|去看看新的任务会把你带去哪", "q w", "DRAGONR_MAN DRAGONR_STORE"),
        ("任务面板上有金币、经验和坐骑奖励。你先看哪项？",
         "先看哪条任务本身有意思|先看自己现在最想攒的东西", "s g", "DRAGONR_MAN DRAGONR_STORE"),
        ("走过一段后刚升等级。你接下来怎么安排？",
         "先翻新开放的任务描述|回旧地方看看哪些事没收尾", "w q", "DRAGONR_MAN DRAGONR_ACH"),
    )),
    ("map", "小地图、世界地图和缩放功能", (
        ("刚到新场景，右上有小地图。你会怎么用？",
         "先放大看离自己最近的标志|先远看一眼，再用地图认方向", "p w", "DRAGONR_MAN"),
        ("从城边走到路口，几个方向都没看过。你先做什么？",
         "开地图，找一个自己最想去的地方|按当前任务的提示接着走", "w q", "DRAGONR_MAN DRAGONR_STORE"),
        ("想回刚刚走过的一处，你最常用哪样？",
         "小地图上的近处参照|打开世界图看这段属于哪片", "y w", "DRAGONR_MAN DRAGONR_WORLD"),
    )),
    ("shop", "本体市场、金币和成长安排", (
        ("市场上有道具能买，你原本打算存金币。怎么选？",
         "先把眼下用得上的东西补齐|先攒着，等确定下一项目标", "y g", "DRAGONR_MAN"),
        ("回到市场附近，人也升了一级。你先干哪件？",
         "查角色面板上经验和进度|看看获得的金币和可换的物件", "g c", "DRAGONR_MAN DRAGONR_STORE"),
        ("刚领奖励，背包里多了东西。你先查看哪边？",
         "翻翻自己已有道具哪些会重复|直接看刚获得的那件合不合用", "y f", "DRAGONR_STORE DRAGONR_MAN"),
    )),
    ("travel", "官方陆海空三种独特视觉体验", (
        ("有了马，也刚走到能看水面的一段。你先去哪？",
         "骑马把这段陆地走一趟|换去船边看看水路的方向", "t w", "DRAGONR_LAND"),
        ("飞行坐骑能看到和地面不一样的风景。上去后你先留意什么？",
         "抬高视角看山和城的关系|看一眼地图，认自己从哪儿起飞", "a y", "DRAGONR_LAND DRAGONR_MAN"),
        ("熟悉的地图已经走过一遍，你想换哪种方式看？",
         "用船再看水岸那几处|等能飞的时候，从上方看熟悉地标", "w a", "DRAGONR_LAND"),
    )),
    ("manual", "正常界面帮助与档位", (
        ("任务面板里有一项让你还没认清，说明也能打开。你先做什么？",
         "翻说明把按钮弄懂|回到熟悉的任务页再慢慢对照", "p t", "DRAGONR_MAN"),
        ("《龙道》支持分阶段存档。走到一段新场景，你选何时存？",
         "在开新任务前留个档|走完这一段再把进度存下", "y q", "DRAGONR_MAN"),
        ("两段进度都有自己的档位。下次继续时你怎么选？",
         "读熟的档，接着之前定的目标|挑另一个档，把留着没看的线接上", "q w", "DRAGONR_MAN"),
    )),
    ("ach", "官方成就文档里的正常任务", (
        ("任务页提到护送王子和找麒麟的故事。你想先跟哪一段？",
         "跟王子回城，想看人物接下来怎样|跟麒麟的线，想看看这回的场景", "s w", "DRAGONR_ACH"),
        ("想补一个没完成的任务成就，你怎么挑？",
         "先看自己还有哪个任务成就没完成|回到记得最清楚的环节查一眼", "c t", "DRAGONR_ACH"),
        ("刚把一个任务做完，下一段也符合等级。你想先查看什么？",
         "看看这回得到怎样的奖励和进度|直接读下个任务会去什么地方", "g w", "DRAGONR_MAN DRAGONR_ACH"),
    )),
    ("multi", "可选多人或单人普通安排", (
        ("和朋友在同一地图玩，你更愿意从什么开始？",
         "先交流各自已经做了什么|先各翻任务栏，挑共同想看的", "o y", "DRAGONR_STORE DRAGONR_MAN"),
        ("如果那会儿没人一起，你会怎样安排这一段？",
         "继续走单人任务的故事|闲逛熟悉的地点看看地图", "s w", "DRAGONR_STORE DRAGONR_MAN"),
        ("两个人都想玩一小段，你先提议哪种？",
         "一起去还没看过的布景|先聊清一会儿想各做哪件事", "w o", "DRAGONR_STORE DRAGONR_MAN"),
    )),
    ("mindmemo", "回想王阳明心学作为游戏主题", (
        ("回想《龙道》提到王阳明的部分，你更在意什么？",
         "想起心学怎样被放进了虚构旅程|看到任务和不同场景接起来", "s w", "DRAGONR_STORE DRAGONR_LAND"),
        ("有人问这游戏为什么叫《龙道》，你会先说哪个印象？",
         "世界故事里有王阳明心学的设定|同一个角色能走过很多不同地方", "s w", "DRAGONR_STORE"),
        ("通完一段后，你更想回顾什么？",
         "故事里哪句话让主题对上了|走完一路角色和地图有什么变化", "s g", "DRAGONR_STORE DRAGONR_MAN"),
    )),
    ("landmemo", "回忆陆海空和场景", (
        ("回想三种出行方式，你最愿记住哪一种？",
         "骑马走熟悉的地面|用船看另一边水岸|骑龙往下看全图", "h w a", "DRAGONR_LAND"),
        ("如果要给没玩过的人描述一个地方，你会先说什么？",
         "从空中能认出城边的布局|从地面第一次走到岸边的体验", "p w", "DRAGONR_LAND DRAGONR_WORLD"),
        ("重回同一位置，你最想看看哪点？",
         "换个方向以后，风景是不是不一样|很久没见时，有没有认得的地标", "a t", "DRAGONR_LAND DRAGONR_MAN"),
    )),
    ("growthmemo", "回忆从市场到奖励", (
        ("玩过几个等级后，你最满意什么？",
         "金币慢慢攒到换出想要的道具|旧任务一项项做完后出现新进度", "g q", "DRAGONR_MAN DRAGONR_STORE"),
        ("回想自己最投入的一段，你更容易说起什么？",
         "第一次领到坐骑奖励|把一项想做的任务真正收尾", "c q", "DRAGONR_MAN DRAGONR_ACH"),
        ("要保留一项成长的记忆，你选哪个？",
         "初看背包时东西很少的样子|配置好后来角色成长的面板", "g b", "DRAGONR_MAN"),
    )),
    ("endmemo", "回想近期已玩处和下次时间", (
        ("下次只想再玩一段《龙道》，你最想做什么？",
         "从旧存档回到熟悉场景|翻一个没读过的任务看它说什么", "h w", "DRAGONR_MAN"),
        ("玩完记住的某个任务更像哪一种体验？",
         "个人一路找到地点真正走到头|和朋友在途中聊清各自接了什么", "q o", "DRAGONR_STORE DRAGONR_ACH"),
        ("给这份存档挑一件以后还愿意回看的事，你想选什么？",
         "四个形象中自己最常用的一个|自己慢慢打开的几块新地图", "r w", "DRAGONR_STORE DRAGONR_MAN DRAGONR_WORLD"),
    )),
]


PACKS = [pack(
    "dragonroad2025steam", "龙道", ["steam-3380340"],
    "2025 年 1 月正式 Windows 本体，已核明示属于《龙道》的 2026-10-01 更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("只用游戏的故事主题、角色形象、任务、市场、地图、独立存档以及陆海空虚构坐骑，历史多人经历有单人替代。",),
)]
PACKS[0]['sources'] = SOURCES
