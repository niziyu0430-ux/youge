"""育碧初代《细胞分裂》Windows 版，训练关、山姆、兰伯特、OPSAT、场景效果、设置和游戏中保存。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("SCOG_STORE", "育碧 Steam 13560 简中原版",
           "https://store.steampowered.com/app/13560/Tom_Clancys_Splinter_Cell/?l=schinese",
           "official_store", "官方中文标题、Windows 2003、山姆·费舍尔和初代独立商店"),
    source("SCOG_UBI", "育碧产品页，PC 与初代",
           "https://www.ubisoft.com/en-us/games/tom-clancys-splinter-cell",
           "official_guide", "2003 Windows 本体，第三梯队与山姆"),
    source("SCOG_TIMELINE", "育碧 20 周年初代回顾",
           "https://news.ubisoft.com/en-us/article/7yvU4vBWsOC830SG76Ub9u/this-week-at-ubisoft-splinter-cell-team-celebrates-20th-anniversary-the-crew-2-launches-new-season",
           "official_guide", "山姆开场及格鲁吉亚失踪的人、夜视和热成像颜色体验"),
    source("SCOG_MENU", "育碧英国原版 PC 手册，开始和设置界面",
           "https://www.mogelpower.de/manuals/Splinter_Cell_Manual_Englisch.pdf#page=11",
           "official_guide", "新档名、难度、继续存档、重放片头、图像影子与声轨设置"),
    source("SCOG_OPSAT", "育碧英国原版 PC 手册，OPSAT 任务面板",
           "https://www.mogelpower.de/manuals/Splinter_Cell_Manual_Englisch.pdf#page=19",
           "official_guide", "任务目标、提示、资料、游戏中存读与设置"),
    source("SCOG_HUD", "育碧英国原版 PC 手册，HUD 和通讯",
           "https://www.mogelpower.de/manuals/Splinter_Cell_Manual_Englisch.pdf#page=13",
           "official_guide", "新目标与笔记提示、通讯窗、第三人称图、画面布局"),
    source("SCOG_CAST", "育碧英国原版 PC 手册，开场人物页",
           "https://www.mogelpower.de/manuals/Splinter_Cell_Manual_Englisch.pdf#page=6",
           "official_guide", "山姆、兰伯特、格里姆的角色工作与虚构剧情"),
    source("SCOG_GAME", "初代 PC 原版开局画面及可区分的关卡实录",
           "https://www.youtube.com/watch?v=HARp6LiOj38",
           "firsthand_gameplay", "仅核 Training、Police Station 与 Defense Ministry 的开场场景、字幕、建筑和绿色夜视画面"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("training", "初代训练、兰伯特和第一次相机取舍", (
        ("训练关里，兰伯特先让山姆熟悉视角。你开场想怎么练？",
         "跟着他的提示一步步试|多转几次镜头，找到顺手的灵敏度|先认训练场的布置，再接后面的提示", "t y w", "SCOG_CAST SCOG_MENU SCOG_GAME"),
        ("训练快结束了，手感还有一处没顺。你下回会先做什么？",
         "继续练到自己不必想按键|直接开第比利斯关卡，看手感在剧情里怎样|回设置页只调整让自己最别扭的一项", "t f y", "SCOG_GAME SCOG_MENU SCOG_TIMELINE"),
        ("回训练场时，你已经能做完开场的操作。还会把时间留给什么？",
         "把兰伯特的每句对话听完|轮流看几种镜头表现，看看区别|熟悉了就去故事关，想知道失踪案的开头", "o p s", "SCOG_CAST SCOG_GAME SCOG_TIMELINE"),
    )),
    ("opsat", "绿色 OPSAT 里的目标、笔记与资料", (
        ("第比利斯一段刚从街道换到室内，OPSAT 跳出了新提示。你先翻哪栏？",
         "先翻目标，看任务走到哪一步|先翻笔记，想看看刚出现的细节|先翻资料，想把眼前的片段跟前面连起来", "q p s", "SCOG_OPSAT SCOG_HUD"),
        ("同一次游戏里，目标和资料都多了一条。现在只够看一页，怎么选？",
         "读目标，先弄清接下来那一步|读资料，想知道这件事为什么发生", "q s", "SCOG_OPSAT SCOG_HUD"),
        ("重新打开一份初代中段的存档，你最靠 OPSAT 哪一页接上剧情？",
         "看目标回忆自己走到哪|翻笔记，找上次记得的那条线|读资料名称，理清几个反复出现的人", "q p s", "SCOG_OPSAT SCOG_MENU"),
    )),
    ("vision", "可切换视觉效果作为游戏美术与辨识", (
        ("第一次切到山姆的绿色夜视画面，你愿意先看什么？",
         "看看背景和人物轮廓跟原画面差多少|把画面多切几次，练熟切换的手感|先回常规画面，把眼前故事接下去", "a t s", "SCOG_TIMELINE SCOG_HUD SCOG_GAME"),
        ("同一个场景能显示正常色和热成像色。要记住它，你通常想看哪种？",
         "保留正常颜色，先看布景原本的样子|切到热成像，想记住这作独有的颜色|来回切一下，把两种画面的轮廓对上", "a f p", "SCOG_TIMELINE SCOG_HUD"),
        ("打开这作，屏幕上的影子很重。你想用几分钟先做什么？",
         "在设置里找一个看得舒服的亮度|留住这作原有的深影，再看一个场景|把常规和绿色画面放着各看一小会儿", "y r a", "SCOG_MENU SCOG_TIMELINE"),
    )),
    ("tbilisi", "第比利斯开场的叙事节奏", (
        ("从训练到第比利斯，山姆开始查失踪的人。进入警察局一章前你会先看什么？",
         "看失踪案的简报，先把名字认清|直接进入，想看看训练外第一张图|听第三梯队的对话，认认谁在跟他说话", "s w o", "SCOG_TIMELINE SCOG_CAST SCOG_GAME"),
        ("在第比利斯的室内外第一次切换时，你愿意把注意力留在哪？",
         "先看两边光线和陈设怎么变|看任务提示有没多一条，接着推进|留一会儿听通讯窗里的人说完", "a q o", "SCOG_GAME SCOG_HUD SCOG_TIMELINE"),
        ("你结束警察局一章后，还在想最初的案情。现在会怎么做？",
         "翻回 OPSAT，把人和失踪时间对清|接着进新关，边玩边看这条线|重新听一下开局叙事，再继续存档", "p q s", "SCOG_TIMELINE SCOG_OPSAT SCOG_MENU SCOG_GAME"),
    )),
    ("stations", "国防部、初代地景与画面线索", (
        ("从第比利斯转到国防部章节，场景换了又换。你通常先看哪里？",
         "看建筑里外的光是什么颜色|读新简报，想弄清失踪案和这里有什么关系|注意画面切镜头，想知道下一段会展示谁", "a s r", "SCOG_GAME SCOG_OPSAT SCOG_TIMELINE"),
        ("国防部一章开场的画面和前一关风格不一样。想接着怎么玩？",
         "把新场景好好看一眼，再走任务|先回手腕上的界面确认当前目标|多听一会儿这段的配音和背景声", "w q a", "SCOG_GAME SCOG_HUD SCOG_OPSAT"),
        ("你过完一段正式关卡，资料栏里还有这次出现的新人物。关掉前你打算做什么？",
         "看人物名字和关系，再从存档接下去|先看完关卡转场，再回去翻资料|只记下场景里特别有印象的一段", "s q a", "SCOG_OPSAT SCOG_GAME SCOG_CAST"),
    )),
    ("saving", "初代 Windows 自由保存、难度与继续", (
        ("初代 PC 能随时存档。一段剧情刚过，你会把存档放在哪时？",
         "在新一段开始前先留一份|等读完新的任务简报再存|继续玩一会儿，遇到自己会记得的节点再留", "y s q", "SCOG_MENU SCOG_OPSAT"),
        ("你在原版菜单看到两份想用的进度。今天玩哪一份？",
         "读最新的，顺着故事往下|读较早的一份，再看看当时没留意的布景|开新档，想重新适应不同的难度", "q w t", "SCOG_MENU SCOG_OPSAT"),
        ("老存档还在，你想再看一次山姆的开头。会怎么做？",
         "在菜单重放片头，不碰原来的进度|建一个新档，从训练重新体验|直接读到第比利斯那份，重看自己记得的章节", "s t h", "SCOG_MENU SCOG_GAME"),
    )),
    ("config", "声音、画面和 PC 操控设置", (
        ("初代 PC 的设置里能单独调环境声、对白和音乐。你先动哪项？",
         "把对白调到不用费力就听清|留一点环境声，想继续听场景的氛围|先调音乐到自己最舒服的大小", "s r a", "SCOG_MENU SCOG_HUD"),
        ("你刚回来看这款老游戏，光影好看但界面字偏暗。想优先调什么？",
         "先让文字容易读，流程直接走|先找舒服的阴影效果，喜欢整体样子|先把分辨率和窗口显示弄顺，再进关卡", "q a y", "SCOG_MENU SCOG_HUD"),
        ("在 PC 上重玩初代，默认鼠标不合手。你会怎么改这次开局？",
         "先到训练场找到合适的手感再存|在菜单改一处马上试，边玩边调|先按以前的设置接剧情，必要时再改", "t f h", "SCOG_MENU SCOG_GAME"),
    )),
    ("characters", "三梯队通讯和角色关系", (
        ("通讯窗里兰伯特交代下一段，说完又亮起资料提示。你先做什么？",
         "把兰伯特剩下的话听完|进 OPSAT 看他刚提的资料|照着上一个目标继续走，稍后一起看", "o p q", "SCOG_CAST SCOG_HUD SCOG_OPSAT"),
        ("从兰伯特和格里姆的对白里，你更喜欢跟哪类线索？",
         "等兰伯特说明山姆接下来为什么要去那儿|听格里姆把人名和手上的消息连起来|先专心看山姆在画面中的反应", "q p r", "SCOG_CAST SCOG_HUD"),
        ("你回到存档时只记得山姆在查失踪者。要怎样找回上下文？",
         "从目标页认出自己在哪一章|翻资料，找回人物之间的关系|重放片头，再接这一章的简报", "q p s", "SCOG_TIMELINE SCOG_OPSAT SCOG_MENU"),
    )),
    ("memory_story", "初代山姆的线索与剧情回顾", (
        ("想起初代开头，哪一点最让你关心山姆接下来的故事？",
         "他作为新加入第三梯队的人第一次出发|兰伯特在通讯里逐步把事说明白|一开始只查失踪，越走才看见背景比想的多", "r o s", "SCOG_CAST SCOG_TIMELINE"),
        ("回想第一次玩到第比利斯，你最能讲清哪一段？",
         "出训练后场景突然变得很大|听到失踪案的简报就会想接着听|在 OPSAT 里把几个听过的名字认出来", "w s p", "SCOG_GAME SCOG_TIMELINE SCOG_OPSAT"),
        ("再看一段兰伯特和山姆的老对白，哪点最能留住你？",
         "两个人开口的节奏我一听就记起来|他们在交代下一段故事，想连着听|用通讯盒和菜单讲事的方式挺有年代感", "o s a", "SCOG_CAST SCOG_HUD SCOG_OPSAT"),
    )),
    ("memory_visual", "深影、三点绿光与第三人称", (
        ("如果一张截图只有几样东西，哪个最让你认得是初代《细胞分裂》？",
         "山姆脸上那三点绿光|绿色画面里大片明暗变化|手上 OPSAT 的老式显示框", "r a y", "SCOG_TIMELINE SCOG_OPSAT SCOG_MENU"),
        ("你第一次在电脑上看懂暗景时，最记得哪种感觉？",
         "换成绿色画面时颜色一下变了|回正常画面后，能看出布景本身的色调|整个场景看起来比自己的屏幕设置更有特色", "f a r", "SCOG_TIMELINE SCOG_MENU SCOG_GAME"),
        ("想重看一小段初代，你更想留着哪个声音或画面？",
         "山姆身后能看到大块阴影的第三人称镜头|兰伯特从通讯窗说话的声音|戴上夜视效果后画面染绿的瞬间", "a o f", "SCOG_HUD SCOG_CAST SCOG_TIMELINE"),
    )),
    ("memory_menu", "存读和手腕界面的长期回顾", (
        ("初代的 OPSAT 让你最割舍不掉的功能是什么？",
         "能把讲过的故事资料重新翻一下|能在游戏中留一个自己好找的档位|随时确认目标，隔天接得上", "s y q", "SCOG_OPSAT SCOG_MENU"),
        ("几个版本的手感你都熟，什么让你想回这个 PC 原版？",
         "想再用旧菜单把自己的存档翻出来|想玩一次训练，感受早期鼠标操作|想听那个版本的开场片头和对白", "y t r", "SCOG_MENU SCOG_GAME SCOG_CAST"),
        ("你是哪时候觉得最容易接上这作的游玩节奏？",
         "能自己从存档跳回看到一半的故事|认清目标、笔记和资料的分栏|知道怎样给影像和声音选一套舒服的设置", "s q y", "SCOG_MENU SCOG_OPSAT"),
    )),
    ("memory_return", "再次打开原版时的真实体验偏好", (
        ("如果能从头再玩这版，你会把时间多留给哪段？",
         "训练开头，多听兰伯特说话|第比利斯的街道和室内布景|OPSAT 里的各份记录，想串起它们", "o w p", "SCOG_GAME SCOG_CAST SCOG_TIMELINE SCOG_OPSAT"),
        ("想用一幕向人介绍初代，你会放哪段？",
         "片头，用最初的故事认识山姆|绿夜视画面和正常颜色的转换|回到主菜单时，重放片头和读档并排的老界面", "r a y", "SCOG_MENU SCOG_TIMELINE SCOG_GAME"),
        ("只给你一小会儿回游戏，你最想做哪件事？",
         "把那段没看清的第比利斯简报读完|看看国防部关的场景和阴影|回训练一段，练练这个老版的鼠标手感", "s a t", "SCOG_GAME SCOG_OPSAT SCOG_MENU"),
    )),
]


PACKS = [pack(
    "splintercelloriginalpc2003", "细胞分裂", ["steam-13560"],
    "2002 初代作品的 2003-02-18 Windows 版，Steam App 13560。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("题目只涉及本体剧情、场景、提示、菜单和可视化偏好，不套用《断罪》《双重间谍》的设定，避开现实潜入、绕过安防和武器用法。",),
)]
PACKS[0]['sources'] = SOURCES
