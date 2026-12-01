"""育碧 2006 Windows V1 单人剧情，冰岛、上海、JBA 总部、双信任、OPSAT 人物表、虚构彩色立方体、章节报告和存档。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("SCDA_STORE", "育碧 Steam 13580 简中具体单人作品",
           "https://store.steampowered.com/app/13580/_/?l=schinese",
           "official_store", "官方中文名、Windows、JBA 与 NSA 的剧情选择"),
    source("SCDA_UBI", "育碧 Windows 原版产品页",
           "https://www.ubisoft.com/en-us/games/tom-clancys-splinter-cell-double-agent",
           "official_guide", "作品身份、山姆的两面故事、单人版仍是可核实内容"),
    source("SCDA_CAST", "育碧 Windows 手册人物与菜单",
           "https://cdn.akamai.steamstatic.com/steam/apps/13580/manuals/manual_english.pdf?t=1307544329#page=4",
           "official_guide", "兰伯特和 JBA 的埃米尔、莫斯、杰米、Enrica 等人物"),
    source("SCDA_MENU", "育碧 Windows 手册单人菜单",
           "https://cdn.akamai.steamstatic.com/steam/apps/13580/manuals/manual_english.pdf?t=1307544329#page=5",
           "official_guide", "单人独立训练、难度、读档、选项"),
    source("SCDA_TRUST", "育碧 Windows 手册双信任页",
           "https://cdn.akamai.steamstatic.com/steam/apps/13580/manuals/manual_english.pdf?t=1307544329#page=8",
           "official_guide", "JBA 与 NSA 的两条独立信任、单人暂停和重试"),
    source("SCDA_OPS", "育碧 Windows 手册单人 OPSAT 页",
           "https://cdn.akamai.steamstatic.com/steam/apps/13580/manuals/manual_english.pdf?t=1307544329#page=8",
           "official_guide", "任务、三维地图、图片邮件声音和人物档案"),
    source("SCDA_RESULT", "育碧 Windows 手册虚构彩色立方体和结算",
           "https://cdn.akamai.steamstatic.com/steam/apps/13580/manuals/manual_english.pdf?t=1307544329#page=10",
           "official_guide", "游戏特有红蓝方格立方体、任务结算、分数和奖励"),
    source("SCDA_FILM", "中文 Windows V1 玩法与章节实录",
           "https://www.bilibili.com/video/BV1JoXjYWEfY/",
           "firsthand_gameplay", "仅核冰岛、上海、JBA 总部多次回归的片头画面、人物与章节名"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("trust", "JBA 和 NSA 双信任的真实叙事取舍", (
        ("OPSAT 上 JBA 的信任升了，NSA 的回落了。这个选择刚过去，你会做什么？",
         "先看山姆还答应了哪一边什么|留着这次结果，想看人物接下来怎样对他|回暂停菜单存一下，之后还想对比另一种故事", "p s y", "SCDA_TRUST SCDA_OPS"),
        ("游戏把 JBA 和 NSA 的目标同时列出来，你觉得两边都说得有道理。你怎么选？",
         "按山姆一路以来对兰伯特的承诺决定|想先看 JBA 那边的人怎样回应|优先补已经掉得比较多的那条信任", "r w y", "SCDA_TRUST SCDA_CAST SCDA_OPS"),
        ("第一次发现两根信任条会各自变动，你最想做哪个小实验？",
         "留一份档，比较同一段的两种故事反应|把眼前的结果继续玩下去，之后再算|先读两边的目标说明，分清谁在指派", "i s p", "SCDA_TRUST SCDA_OPS SCDA_STORE"),
    )),
    ("cast", "主角身边明确分属不同方的具体人物", (
        ("同一段里，兰伯特有自己的要求，埃米尔也在等山姆。你想先跟哪条对话？",
         "听兰伯特，想从前几关接上两个人的事|听埃米尔，想知道他现在把山姆看成谁|翻一下人物档案，再理解两边的说法", "o s p", "SCDA_CAST SCDA_OPS SCDA_FILM"),
        ("刚看到 Enrica 和莫斯在同一个总部。走完这段后你更想追哪条线？",
         "翻 Enrica 的档案，想知道她和其他人哪点不同|留意莫斯说话的态度，想看他接下来怎样|接着走主线，先看山姆自己怎样应对", "o p r", "SCDA_CAST SCDA_OPS SCDA_FILM"),
        ("回到 JBA 总部，你又看到了杰米。手里还有前次留下的人物资料，先做什么？",
         "翻资料，看看杰米和埃米尔的关系|先继续到新一段，看杰米这次怎么说|留意山姆再次见到这些人时的反应", "p s r", "SCDA_CAST SCDA_OPS SCDA_FILM"),
    )),
    ("iceland", "冰岛单人开场的景和角色", (
        ("冰岛一章刚开始，画面里是雪和冰。你愿意先花几秒在哪？",
         "看冰面和水的明暗变化|听完开场通话再继续|打开目标页，先看这一章要交代什么", "a o q", "SCDA_FILM SCDA_OPS"),
        ("从单人训练进冰岛，才发现正式关的镜头和上一个场景不一样。你先怎么做？",
         "看看冰岛开局的整体画面再走|重新看眼菜单，确认鼠标用得顺|先把冰岛简报读懂，不急着看图", "a t s", "SCDA_FILM SCDA_MENU SCDA_OPS"),
        ("你打完冰岛回到标题页，还有一点时间。下一步想怎么用？",
         "继续剧情，想看看山姆回来后的情况|进训练再走一小段，找回手感|读回冰岛存档，重新看看当时的雪和冰", "s t a", "SCDA_FILM SCDA_MENU SCDA_TRUST"),
    )),
    ("locations", "上海和回到总部的实际章节", (
        ("上海章节的夜景亮起来时，你会在哪停一下？",
         "看看雨夜、灯和楼群|把这段过场的对白听完|打开暂停页看看自己现在一章叫什么", "a o q", "SCDA_FILM SCDA_OPS"),
        ("第二次进入 JBA 总部，布景熟了，任务表却换了。开场你先看什么？",
         "认同一个地方现在变了哪些|翻任务页，看看两方各想做什么|先读人物资料，再去接新的对话", "w y o", "SCDA_FILM SCDA_OPS SCDA_TRUST"),
        ("从上海回总部，游戏换回你认识的场景。你会怎么接这段？",
         "找一下之前熟悉的人在这段里有什么变化|看场景细节跟上次进去是否看起来一样|直接继续，想看上海的经历怎么接到下一章", "o a s", "SCDA_FILM SCDA_CAST SCDA_OPS"),
    )),
    ("opsat", "V1 独有的三维地图、图片邮件声档和人物表", (
        ("OPSAT 新添图片和录音，JBA 的人物档案也能翻。你先点哪个？",
         "先看图片，找熟悉的场景|先听录音，想听山姆之外的人怎么讲|先翻人物页，理清新出现的人是谁", "a o p", "SCDA_OPS"),
        ("玩到 JBA 总部的一段，屏幕上有三维地图，也有本章目标。你先看哪页？",
         "先看地图，把几个房间在画面里对上|先读这一章的目标，看看故事走到哪", "p q", "SCDA_OPS SCDA_FILM"),
        ("你从暂停回来了，本章人物资料还剩一项没读。会先做什么？",
         "先把没读完的档案补上|继续当前一章，等局末再回来读|看看局内新收的图片和录音，再选一项", "c q w", "SCDA_OPS SCDA_CAST"),
    )),
    ("colorcube", "虚构立方体拼图和基础可换界面", (
        ("红蓝方格的立方体小游戏刚出现，山姆手里还有别的资料。你想先做什么？",
         "先试着转动方块，看清另外几面|想一会儿格子之间的关系，再动手|等拼图做完再细读；此刻先看已经能读的资料", "w p s", "SCDA_RESULT SCDA_OPS"),
        ("在方块小游戏里，剩下一面还没弄明白。你通常会怎么继续？",
         "把状态不一样的方格看一遍再试|慢慢转到其他面，找自己的思路|先回来做原来的章节，之后再专门玩方块", "p t q", "SCDA_RESULT SCDA_OPS"),
        ("暂停里，你刚得到一张游戏图片，人物表也有新的人。你更愿意先处理哪部分？",
         "看图片，找它和现场哪一处对得上|看新人物的来历，想认清剧情关系|先看目标，再回到眼前的游戏", "p o q", "SCDA_OPS SCDA_FILM"),
    )),
    ("mission_end", "单人章后的结算数据、奖励与后续", (
        ("一章结束，任务分数和奖励都在结算里。先看哪里？",
         "看完成分数，和自己印象比一比|先看两边信任带来的奖励|直接看后续剧情，想知道山姆回哪一边", "k c s", "SCDA_RESULT SCDA_TRUST SCDA_FILM"),
        ("这段任务已经结算，游戏也记了你在上个选择后的变化。下一局怎么开？",
         "从当前结果继续，想看后续人物怎样看山姆|读旧档，比较另一种选择后的情节|休息前先把当前结算数据看完整", "s i y", "SCDA_RESULT SCDA_TRUST"),
        ("通关分数和自己以为的不一样。你会怎么安排接下来这一次？",
         "重来一章，确认差别是从哪里出现的|先看单人结算的细项，弄清哪些被记下|接受结果，转去下一段看看故事", "t p s", "SCDA_RESULT SCDA_TRUST"),
    )),
    ("retry", "Quick Retry、重开本章和独立档位", (
        ("你刚错过一段山姆的对话，暂停里有快速重试和重开整章。怎么选？",
         "从刚才的节点接起，想补这句话|重开这一章，把上下文一起听了|保留这次过程，等下次真想重玩再说", "q s h", "SCDA_TRUST SCDA_MENU"),
        ("开新档能再选难度，旧档还能续。你今天只玩一会儿，会点哪个？",
         "续原来的故事，节奏熟一些|从头选一个难度重新打|先进单人训练，试试以前没用顺的控制", "h t p", "SCDA_MENU SCDA_TRUST"),
        ("山姆第一次回总部时，你想在这个分叉留一份进度。怎么记最方便？",
         "专门在另一个栏存，之后能对照别的选法|用快速保存，接着把这章读下去|继续到结算再存，先看结果", "y q f", "SCDA_TRUST SCDA_RESULT"),
    )),
    ("memory_disguise", "回顾两条信任如何改变游玩", (
        ("想起《双重间谍》，哪次最像你在帮山姆做一个决定？",
         "明白两边信任的变化后，仍然按自己理解选|记得人物后来会因为选择换一种态度|看到局末的结果才意识到自己一直偏哪边", "r o p", "SCDA_STORE SCDA_TRUST SCDA_RESULT"),
        ("押着两条信任看故事时，你乐在其中的是什么？",
         "一件事能有两种说法，想弄清为什么|不同选择会把人物关系带到不同地方|看到结果一栏，想和上一次对比", "p s k", "SCDA_TRUST SCDA_STORE SCDA_RESULT"),
        ("如果重看一次山姆面对两方要求的片段，你还最想知道什么？",
         "他答应过的人会不会知道这件事|错过的另一条剧情下一幕是什么|游戏的信任数和实际看到的反应怎么对应", "o s y", "SCDA_TRUST SCDA_CAST SCDA_STORE"),
    )),
    ("memory_views", "冰岛、上海、总部和过程回忆", (
        ("只留一张 PC V1 的截图，你会选哪一幕？",
         "开场的冰岛冰雪|上海夜里亮起来的建筑|熟悉的总部在又一章里重新出现", "a w s", "SCDA_FILM"),
        ("哪种场景变化最让你记住《双重间谍》的节奏？",
         "从一开始的冰岛换到完全不同的城市|同一个总部越往后越看得懂|上海从过场转到实际游玩时，窗外还是夜景", "w s a", "SCDA_FILM"),
        ("如果给朋友放一幕，他会明白你最喜欢的哪点？",
         "听冰岛开始时那段山姆的通话|看上海夜景里的电影感|看总部的人彼此说话，知道山姆为什么难选", "o a r", "SCDA_FILM SCDA_CAST SCDA_TRUST"),
    )),
    ("memory_tools", "回顾已经用过的方块、档案或分数", (
        ("原版 PC 里，你最愿意反复打开哪个界面？",
         "人物档案，把总部的人一个个认清|结算页，看两条信任和这章结果|图片和录音，加上对白一起把故事补齐", "o k p", "SCDA_OPS SCDA_TRUST SCDA_RESULT"),
        ("回想那个红蓝方格拼图，什么让你更愿意继续玩它？",
         "喜欢一边转一边找还没看过的面|喜欢终于看懂规律的感觉|为了看方块打开后的游戏内容", "w p c", "SCDA_RESULT"),
        ("训练和实玩之间来回几次后，什么最像你已经上手？",
         "记得 OPSAT 里不同种的资料该去哪看|能用自己选的难度接着走下一章|不用回整章也能从合适的存档接起来", "y t q", "SCDA_MENU SCDA_OPS SCDA_TRUST"),
    )),
    ("memory_return", "再次玩 2006 Windows V1 的具体动机", (
        ("过一段再看《双重间谍》，你最愿意为哪件事重开？",
         "试一次当时没选的那一边|重新从冰岛出发，慢慢看过场|翻全自己感兴趣的总部人物资料", "i a c", "SCDA_FILM SCDA_OPS SCDA_TRUST"),
        ("如果只能重玩一个 PC 章节，你更想在哪停久一点？",
         "冰岛，回想第一次见到的雪和水色|上海，记得那段长夜的气氛|总部，想再看 Enrica 和兰伯特各自的故事", "w a s", "SCDA_FILM SCDA_CAST"),
        ("另一份档能保留完全不同的一条线。你为什么会愿意留着它？",
         "想看两个结果下的人物态度有何区别|想随时能回那一章的过场|想比较自己用不同难度时的结算", "p s k", "SCDA_TRUST SCDA_RESULT SCDA_FILM"),
    )),
]


PACKS = [pack(
    "splintercelldoubleagentv1", "细胞分裂：双重间谍", ["steam-13580"],
    "2006 PC V1，Steam App 13580 的原生 Windows 单人。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("保留本体相同章节和实际选择的叙事取舍；不依赖已停止支持的联机、V2 的不同剧情或现实潜入、破译措施。",),
)]
PACKS[0]['sources'] = SOURCES
