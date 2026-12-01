"""《疫区档案》2026 PC 正式本体独立题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("VULT_STORE", "Steam 简中正式本体",
           "https://store.steampowered.com/app/2537470/Vultures__Scavengers_of_Death/?l=schinese",
           "official_store", "萨伦托、Eugenesys、档案、信息点、特工外观、贵重物品和巢穴、箱庭与回合"),
    source("VULT_FIRESQUID", "发行商游戏事实表",
           "https://firesquid.games/games/vultures-scavengers-of-death",
           "official_product", "Team Vultures、Windows、单人、正式发行，老主机美术、两种特工体验、不同房间的物件"),
    source("VULT_MODES", "已发布难度模式的官方公告",
           "https://steamcommunity.com/games/2537470/announcements/detail/706647944382644605?l=schinese",
           "official_release", "两种模式正式加入，Story 和 Survival，资源与叙事体验差异"),
    source("VULT_CONTROLLER", "正式 1.2.0 控制支持",
           "https://steamcommunity.com/games/2537470/announcements/detail/685266627108798648?l=schinese",
           "official_documentation", "Steam Input、完整手柄游玩、等距游标吸附门与普通场景互动点"),
    source("VULT_DOCS", "正式更新中的警察局档案与文件计数",
           "https://steamcommunity.com/games/2537470/announcements/detail/702150052386178191?l=schinese",
           "official_documentation", "最后目击者的灰烬，警察局的文件和文件计数器，地图内实际遗留文件"),
    source("VULT_FIRST", "本体最早两段的第一手实机",
           "https://www.youtube.com/watch?v=pE8o1Y0wErs",
           "firsthand_gameplay", "训练、利奥波多和安柏，Ashes of the Last Witness 等本体实机"),
    source("VULT_MANSION", "正式版玩家章节记录",
           "https://www.neoseeker.com/vultures-scavengers-of-death/walkthrough/Feast_of_the_New_Flesh",
           "firsthand_gameplay", "前段调查后开放不同特工的任务，豪宅、Thiago 和宴会调查，选取场景与文件"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("choose", "两名角色和各自的任务题", (
        ("警察局那关后，两名特工各有新任务。你先玩谁？",
         "跟着利奥波多去查宴会的事|换安柏，看看另一条调查先遇到什么", "s w", "VULT_FIRST VULT_MANSION"),
        ("选任务之前，你怎么决定要不要换特工？",
         "继续用已经熟悉的角色|换一位，试试不一样的任务和手感", "t i", "VULT_FIRESQUID VULT_FIRST"),
        ("看着两位特工不同的任务列表，你先点哪种？",
         "跟上刚才没弄懂的事|选个没去过的地点", "s w", "VULT_FIRST VULT_MANSION"),
    )),
    ("police", "文件计数与继续或折返", (
        ("警察局的还差一份文件，眼下的任务已经能继续。你怎么选？",
         "翻一遍还没读完的房间|先推进主任务，文件留到重玩", "c q", "VULT_DOCS VULT_STORE"),
        ("警察局刚找到一份档案，下一间也亮了入口。你现在做什么？",
         "先读完这份，看看能接哪件旧事|等走到方便停的地方再集中读", "s y", "VULT_DOCS VULT_STORE"),
        ("回看警察局这一章，只想补一趟遗漏。你怎么安排？",
         "按文件计数复查几个房间|重走记忆里最有意思的一段", "c a", "VULT_DOCS VULT_FIRST"),
    )),
    ("mansion", "豪宅宴会、事件证据与视角", (
        ("查到豪宅曾有一场宴会，你先看什么？",
         "看和赴宴者有关的线索|看看宴会房间的布置有什么异常", "s p", "VULT_MANSION VULT_FIRESQUID"),
        ("利奥波多在豪宅找到跟蒂亚戈有关的线索，旁边有没进过的房间。先做哪件？",
         "把蒂亚戈这段经过弄明白|进没看过的房间再找点东西", "p w", "VULT_MANSION VULT_STORE"),
        ("走到摆着长桌的房间，你怎么接着调查？",
         "在这里慢下来，观察陈设|沿这章目标去下一处", "a q", "VULT_FIRESQUID VULT_MANSION"),
    )),
    ("carry", "专属贵重物品和回巢穴的计划", (
        ("已经搜到一件贵重物品，地图还有一间没看。你会怎样安排？",
         "先把找到的带回巢穴|多探一间，看看还有什么", "y w", "VULT_STORE VULT_FIRESQUID"),
        ("回巢穴后，贵重物品换来的信息点够用一部分。你想先做什么？",
         "解锁喜欢的特工外观|先把信息点留给下一趟准备", "a y", "VULT_STORE"),
        ("视线扫到一样能带回去的旧物，任务目标在另一个房间。你先处理什么？",
         "先去收旧物|继续查目标，路过时再考虑", "c q", "VULT_STORE VULT_FIRESQUID"),
    )),
    ("records", "从普通文件追萨伦托的谜", (
        ("在萨伦托捡到两份 Eugenesys 档案，你先怎么看？",
         "按前后顺序把两份对起来|先读最想知道结果的那一份", "p s", "VULT_STORE VULT_DOCS"),
        ("散落的档案里，人物经历和城市旧事都露了一角。你想先追哪个？",
         "看看这位人物后来怎样|理清巨塔和整座城发生了什么", "s p", "VULT_STORE"),
        ("一段档案看完了，地图上还有另一间没翻。你会先做什么？",
         "回想刚才的说法跟此前哪处对得上|直接去隔壁碰碰运气", "p w", "VULT_STORE VULT_DOCS"),
    )),
    ("modes", "故事与生存的正式难度", (
        ("重开时可以选故事或生存难度。你选哪种？",
         "用故事模式把没看透的情节看全|用生存模式试试不同的节奏", "s k", "VULT_MODES"),
        ("只剩一晚能玩，故事模式和生存模式都开得起来。你想怎么玩？",
         "用这晚看完一段萨伦托故事|集中时间熟悉生存模式的变化", "s t", "VULT_MODES VULT_STORE"),
        ("第一次习惯回合玩法后，你想下一次怎样玩？",
         "沿熟悉的难度把档案补齐|换一档难度，看同一段手感怎样", "c i", "VULT_MODES VULT_DOCS"),
    )),
    ("controls", "等距界面、普通按钮及已发布的手柄功能", (
        ("试用 1.2.0 的手柄游标，走到门边会自动靠过去。你会怎么选？",
         "先在几个普通物件旁熟悉游标|回到已熟悉的键鼠方式继续", "t f", "VULT_CONTROLLER"),
        ("等距画面里几样互动物挨得很近，你下一步想做什么？",
         "先对照屏幕的互动提示|先观察整间房，弄清每件物件的位置", "f p", "VULT_CONTROLLER VULT_FIRESQUID"),
        ("开始一段以前玩过的流程，你想从哪里确认操作顺手？",
         "重进训练，试几次正常互动|用原先方式继续，看地图和文件", "t f", "VULT_CONTROLLER VULT_FIRST VULT_DOCS"),
    )),
    ("layout", "任务房间、地图和正式的屏幕线索", (
        ("走到一间还没进过的萨伦托房间，你会先看什么？",
         "房间里有哪些可以检查的东西|从地图上找它和旧路线的关系", "w p", "VULT_STORE VULT_FIRESQUID"),
        ("地图显示还能回前一间，附近也有个新的入口。你先去哪？",
         "回看刚才没查完的东西|去看新房间的布置", "c w", "VULT_STORE"),
        ("箱庭兜了一圈回到熟悉的房门。你怎么接着找？",
         "按刚才的路线找漏掉的间隔|换一条没走的路线看整体", "y w", "VULT_STORE VULT_FIRESQUID"),
    )),
    ("oldstyle", "美术和老主机风格的体验回顾", (
        ("说到这款 90 年代的感觉，你最记得什么？",
         "等距视角里的老主机布景|巢穴到死城之间的气氛变化", "a s", "VULT_FIRESQUID VULT_STORE"),
        ("想回看一眼游戏的画面，你会去哪？",
         "豪宅灯光下的长桌|警察局里一眼望过去的走廊", "a w", "VULT_FIRESQUID VULT_DOCS VULT_MANSION"),
        ("回想一个回合停住时的画面，你留下的印象是什么？",
         "等距房间忽然静了下来的感觉|菜单停在那里，给了自己做选择的时间", "a y", "VULT_STORE VULT_FIRESQUID"),
    )),
    ("recordsremember", "回顾从收集到拼接过去", (
        ("通关后想起萨伦托，你先想起哪种发现？",
         "最早没留意的文件后来有用|某间房的布置比文字更能讲清故事", "p a", "VULT_STORE VULT_DOCS"),
        ("说到那座 Eugenesys 巨塔，你更记得什么？",
         "之前留在各处的碎片最后接到了这里|带着未知一步步靠近的经历", "p w", "VULT_STORE"),
        ("要留一项收藏作纪念，你会选哪种？",
         "已读档案的进度|曾带回巢穴的特别旧物", "s c", "VULT_STORE VULT_DOCS"),
    )),
    ("agentsremember", "特工和分线的回忆", (
        ("重新想起利奥波多和安柏，你想回看什么？",
         "哪段调查只有一个人走过|同一座城怎样被两条线拼起来", "w s", "VULT_FIRST VULT_MANSION"),
        ("如果朋友只玩过一位特工，你会跟他说哪件事？",
         "自己在另一位任务里最喜欢的地点|另一个人查到的资料如何接上前一章", "w p", "VULT_FIRST VULT_MANSION VULT_DOCS"),
        ("记起自己最常用的那位，你觉得哪点留下来了？",
         "看熟了这位特工做事的节奏|某个章节里一路跟着他了解了故事", "t s", "VULT_FIRST VULT_FIRESQUID"),
    )),
    ("lootremember", "局末检查或回基地的心理回顾", (
        ("回到巢穴时，哪件事最让你觉得这一趟值？",
         "补上一份以前没捡到的档案|看见贵重物品换出了可用的信息点", "c g", "VULT_STORE VULT_DOCS"),
        ("只选一个下次开档的目标，你想做什么？",
         "补齐警察局的文件|看看另一位特工的新任务", "c w", "VULT_DOCS VULT_MANSION"),
        ("关掉游戏后，你更愿意回想什么？",
         "想想萨伦托档案里留下的线索|看看自己用信息点换来的外观", "s a", "VULT_STORE"),
    )),
]


PACKS = [pack(
    "vulturesscavengerssteam", "疫区档案", ["steam-2537470"],
    "2026 年 5 月正式发行的 Windows 本体，包含已发布的模式及 1.2.0 控制设置",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("取材于萨伦托的虚构档案、人物、物件、地图、美术、回合界面、难度选择和收集。不引用虚构灾难的生成机制或现实武器动作。手柄和后期章节均有正常流程替换。",),
)]
PACKS[0]['sources'] = SOURCES
