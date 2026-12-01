from question_authoring import SIGNALS, pack


PREFIX = "TDFDEF"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 中文本体", "https://store.steampowered.com/app/1839950/?l=schinese", "official_store", "官方简中名称、单人、Windows 及本体三个独立 DLC。", "Steam 英文术语只在容易混淆时提示。"),
    reference("BUILD", "SteamDB 本体 Windows depots", "https://steamdb.info/app/1839950/depots/", "community_reference", "公开 build 26379354 及时间。", "仅分发程序版本。"),
    reference("START", "Slitherine 官方手册第 9–10 页：主菜单", "https://ftp.matrixgames.com/pub/TerminatorDarkFate-Defiance/TerminatorManualEBOOK.pdf#page=9", "official_documentation", "开新档、继续、存档列表、故事难度、单人遭遇战地图。", "本体战役与后续 DLC 的保存规则分开。"),
    reference("BOOK", "Slitherine 官方手册第 15–16 页：百科", "https://ftp.matrixgames.com/pub/TerminatorDarkFate-Defiance/TerminatorManualEBOOK.pdf#page=15", "official_documentation", "百科阵营、角色单位条目、教程、丘奇主线及训练。", "不用游戏内武器描述。"),
    reference("HUD", "Slitherine 官方手册第 19–21 页：菜单和目标", "https://ftp.matrixgames.com/pub/TerminatorDarkFate-Defiance/TerminatorManualEBOOK.pdf#page=19", "official_documentation", "本体任务可手动命名存档、教程、百科、查看任务列表、暂停及镜头。", "不含游戏操作打法和攻击设置。"),
    reference("MAP", "Slitherine 官方手册第 27–28 页：总览地图", "https://ftp.matrixgames.com/pub/TerminatorDarkFate-Defiance/TerminatorManualEBOOK.pdf#page=27", "official_documentation", "目标分主次，地点受既往剧情影响；聚落和角色管理页。", "只用虚构剧情地图标记。"),
    reference("NUM", "Slitherine 官方手册第 29–30 页：交换与行程", "https://ftp.matrixgames.com/pub/TerminatorDarkFate-Defiance/TerminatorManualEBOOK.pdf#page=29", "official_documentation", "好感、储备、补给、天数、预览和不同地点的可用菜单。", "数值及花费可随版本变，仅问取舍。"),
    reference("RECAP", "Slitherine 复盘原本战役的开发日记", "https://www6.slitherine.com/news/terminator-dark-fate-defiance-we-are-legion-dev-diary-3", "official_documentation", "史蒂文斯、丘奇、黑文、抵抗组织、整合者、维加、显明的关系和结尾。", "原本故事复盘，第 60 行后 DLC 叙事不用。"),
    reference("PLAY", "Michael J 的 2024 年本体实录", "https://www.youtube.com/watch?v=usk7WkSvfLo", "firsthand_gameplay", "序章、黑文基地、圣菲和新托尔图加地点和实机体验。", "只问场景、人物、界面。"),
    reference("PLACE", "2024 年实玩逐章的菜单记录", "https://steamcommunity.com/sharedfiles/filedetails/?id=3231470669", "firsthand_gameplay", "前往新托尔图加途中与 Jessica 的剧情；聚落奖励有好感/补给，途中有可选聚落。", "仅采用对话和结算界面，不引用具体行动攻略。"),
    reference("SEE", "制作人官方本体体验导览", "https://www.matrixgames.com/news/terminator-dark-fate-defiance-spotlight-1-strategic-gameplay", "official_documentation", "不同阵营造型及程序内营地交接。", "只使用视觉和体验事实。"),
    reference("EARLY", "Slitherine 原版介绍", "https://forum.slitherine.com/viewtopic.php?t=113315", "official_documentation", "开头三方、多个剧情选择、可选任务、单人和遭遇战。", "仅互证与零售版相同的开头，不用 Demo 独占内容。"),
]


SLOTS = [
    ("地图下一站", "用行程卡、场景探索和次目标在游戏内作取舍。", [
        ("总览图多了个可选小聚落，主线也在前面。你先点哪边？", "MAP NUM",
         [("先去小聚落，看那里的人和交换菜单", "w"), ("先去主线地点，接着看丘奇的故事", "s")]),
        ("行程弹窗显示天数比你以为的长。你想先看什么？", "MAP NUM",
         [("回角色管理页查剩余补给", "y"), ("看看近一点的可选地点有什么", "w")]),
        ("离开黑文基地后，地图刚给了下一批目标。你先看哪种？", "RECAP PLAY MAP",
         [("看丘奇接下来要前往哪儿", "s"), ("翻出可选目标，看看有没有见不到的场景", "q")]),
    ]),
    ("聚落的交易页", "区分保留交换筹码、补充数值和找具名地点。", [
        ("聚落能把好感点换成补给或后备人员。当前预算只够选一个，你选哪个？", "NUM",
         [("换补给，让地图上的剩余天数更宽裕", "y"), ("换后备人员，留给以后名册缺人时", "g")]),
        ("供应商这回给你在好感点和现成补给之间选一种。你选什么？", "PLACE NUM",
         [("收现成补给，马上添进存量", "q"), ("收好感点，留到别的聚落再花", "y")]),
        ("在聚落里，人员和补给分页都还没开。只有一个想先看，你点哪个？", "NUM",
         [("先看招募页，看看有没有新面孔", "c"), ("先看补给页，确认还有多少可交换", "y")]),
    ]),
    ("名册的下一步", "以角色连续成长、整理现有班底和欣赏造型区分。", [
        ("常用的小队到了聚落，可买训练，也可暂时把点数存起来。你怎么选？", "BOOK NUM",
         [("给老小队加一项已开放的训练", "g"), ("先存着，留给下一处聚落", "y")]),
        ("队伍回到管理页，既能看已有班底，也能看新加入的成员。你先翻谁？", "BOOK MAP",
         [("翻跟了丘奇好几章的老面孔", "r"), ("看刚加入的，记住他们从哪边来", "c")]),
        ("准备换章节，角色管理页有整队处理的快捷按钮。你先做什么？", "MAP NUM BOOK",
         [("一次把名册里需要处理的状态清掉", "y"), ("打开刚加入角色的单独页面看看", "c")]),
    ]),
    ("保留这个故事档", "通过命名保存、自动档和章节切换选择重看体验。", [
        ("丘奇的故事刚转到新地点。打算下次再继续的话，你怎么留档？", "START HUD RECAP",
         [("给手动档起名，记下这是哪个故事段落", "s"), ("下次点继续，从最近记录进", "q")]),
        ("离开黑文之后，你还记得旧档在列表里。现在想怎么重看？", "PLAY HUD START",
         [("读旧档，再看史蒂文斯和丘奇的开头", "s"), ("留在新版图，继续认识后来的人", "w")]),
        ("一条次要目标做过了，下一条还没开始。你会怎么安排两个档？", "HUD MAP",
         [("另留一份，想回来时好找这段", "y"), ("保留当前自动保存，直接接下个目标", "q")]),
    ]),
    ("资料页与教程", "在同一界面区分世界观查阅、练习和立即继续。", [
        ("刚遇到整合者，又听见他们说话像机器。你怎么多了解一点？", "RECAP BOOK HUD",
         [("先开百科翻阵营页", "p"), ("先接着玩，从对话里认识他们", "s")]),
        ("在总览地图上没看懂好感点的用途。你接下来从哪个界面找答案？", "BOOK NUM START",
         [("从教程里把这页弄懂", "t"), ("到有供应商的聚落看看能换什么", "i")]),
        ("回到主菜单，百科和战役都能点。只剩几分钟，你去哪边？", "BOOK START",
         [("先看 Founders 和 Movement 的资料", "c"), ("继续丘奇的存档，听下一段台词", "s")]),
    ]),
    ("场景和游戏镜头", "通过游戏视角和地图读法分辨美术与记录兴趣。", [
        ("到了圣菲郊外，画面中有没仔细看过的旧建筑。你先看什么？", "PLAY HUD",
         [("挪镜头看一眼成片的街景", "a"), ("先展开画面边上的本章目标", "q")]),
        ("任务暂停时还能动镜头。你想怎样用这一会儿？", "HUD PLAY",
         [("拉远一些看地点的整体景色", "a"), ("打开百科，对上刚见到的阵营标记", "p")]),
        ("新地点的面板既有简短介绍，也标了要走多少天。你先看哪一栏？", "MAP NUM",
         [("先读介绍，想知道住着哪些人", "s"), ("先核天数，再去看自己有多少补给", "y")]),
    ]),
    ("选一种本体游玩方式", "在主菜单做真实的单机选择，不依赖联机。", [
        ("还没开新战役，难度页有故事和普通。你打算选哪档？", "START",
         [("选故事，今天想顺顺当当看剧情", "s"), ("选普通，想从默认节奏开始摸索", "t")]),
        ("只空一小会儿，主菜单有一局遭遇战，也有丘奇的战役档。你点哪边？", "STORE START",
         [("开单人遭遇战，试个不同阵营", "i"), ("读丘奇的档，看看刚开的下一段", "s")]),
        ("遭遇战列表有黑文和维加。只想再看一张地图，你选哪个？", "START RECAP PLAY",
         [("黑文，想再看最早认识的基地", "r"), ("维加，想换个更眼生的地方看看", "w")]),
    ]),
    ("哪段支线先看", "以人物关系和主线衔接选择真实的地图机会。", [
        ("第一次走到新托尔图加之前，你想先知道什么？", "PLAY PLACE MAP",
         [("留在路上先把 Jessica 那段对话看完", "s"), ("开目的地面板，看看城镇写了哪些变化", "p")]),
        ("总览上出现了与主线平行的次要目标。你会把空档留给哪边？", "MAP",
         [("点过去看看会遇见哪群人", "w"), ("想先把眼下的主线读完", "s")]),
        ("回到商人所在的聚落，附近刚标了一个新地点。你先做什么？", "MAP NUM",
         [("在交易页把准备买的项目看完", "y"), ("开地图看附近那个地方是什么", "w")]),
    ]),
    ("丘奇和史蒂文斯", "从本体前段回忆区分关系、环境和角色走向。", [
        ("十年后又见到史蒂文斯时，哪件事让你记住了这段？", "RECAP PLAY",
         [("他从开头的警员变成了少校", "s"), ("他领着丘奇去赴任时的相处", "r")]),
        ("想到黑文基地，你更常想起什么？", "RECAP PLAY",
         [("它原本是丘奇带人回去的地方", "s"), ("一群人围着这处基地生活的氛围", "a")]),
        ("丘奇离开见惯的人后，和 Movement 慢慢熟起来。哪一段你更想重看？", "RECAP PLAY",
         [("双方还不了解时第一次见面", "o"), ("丘奇更清楚自己想带队去哪里的时候", "r")]),
    ]),
    ("几方留下的印象", "观察更受人物声音、形状还是社会设定打动。", [
        ("第一次碰见整合者，你先记下的是哪件事？", "RECAP SEE",
         [("他们说话像机器的口吻", "r"), ("他们把旧技术凑在一起的造型", "a")]),
        ("回想穿过圣菲一带时见的两个群体，你先想到什么？", "PLAY RECAP SEE",
         [("Movement 聚落像居民凑起来的样子", "o"), ("Founders 来往时熟悉的名册和角色", "r")]),
        ("回想初代单人看过的三个阵营，你更愿意回到哪种体验？", "STORE BOOK SEE",
         [("在百科里翻它们各自的来历", "p"), ("去单人遭遇战看几边不同的美术", "a")]),
    ]),
    ("在地图上留下多久", "回忆游戏里的旅程、资料和消耗带来的满足。", [
        ("总览终于又开了一个聚落。你更记得哪种小成就？", "MAP NUM",
         [("有些先前的选择，后来真的打开新地点", "s"), ("补给账算得明白，能继续走好几站", "y")]),
        ("好感点慢慢累起来时，你最愿意回想第一次做的哪个决定？", "NUM PLACE",
         [("换了正缺的补给，马上就能继续那章", "q"), ("省到后来，在另一个聚落才花掉", "y")]),
        ("回忆本体刚开始到处走的那几次，你先记得哪张画面？", "MAP PLAY",
         [("总览上想去的地名一点点都出现了", "w"), ("走了几段后，一直留在手头的老队员", "g")]),
    ]),
    ("值得再走一次的章节", "区分结局所在的角色线、本体的游览和开始方式。", [
        ("走完加尔维斯顿一章，你想回头补看哪一段？", "RECAP",
         [("早期打过交道的人为什么又出现在故事里", "o"), ("丘奇和 Actual 是怎么慢慢想法分开的", "s")]),
        ("重开本体战役，你更想先找回哪种体验？", "START RECAP PLAY",
         [("从亚特兰大的开场看史蒂文斯后来变成谁", "s"), ("看后面去过的聚落还能碰上哪些对话", "w")]),
        ("现在想到初代结算和菜单，你最想为哪件事再开一次？", "BOOK MAP NUM",
         [("换个方式花好感点，试角色名册变化", "i"), ("再走一遍地图，把先前错过的地点看完", "c")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "选择用来了解你喜欢的虚构角色、地图和界面体验。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.terminator-dark-fate-defiance", "终结者：黑暗命运 - 反抗", ["steam-1839950"],
    "Steam 1839950 的 Windows 正式本体。仅用亚历克斯·丘奇的 Founders 原本战役、本体单人遭遇战、选单和百科。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2024-02-21 上市，2026-11-02 Steam Windows 公开构建 26379354。商店列官方简中界面、字幕。",
           "三个收费《We Are Legion》《Uprising》《Evolution》都不参与题包。开发者日记只用于明确标记的原本战役回顾。",
           "离线可答，场景只讨论游戏资料页、数值交换、人物关系、菜单选择和画面。",),
)]
