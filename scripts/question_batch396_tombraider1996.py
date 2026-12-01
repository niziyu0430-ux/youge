from question_authoring import SIGNALS, pack


PREFIX = "TOMBRAIDER96"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("PC", "Crystal Dynamics Steam 原版商品页", "https://store.steampowered.com/app/224960/", "official_store", "Windows 分发、1996 版权、2012 Steam 发布、原版单人、英语、现有购买入口与 Scion 故事。", "此独立商品在售；官方系列站购买链接另指新合集。"),
    reference("DIST", "SteamDB 原商品启动配置", "https://steamdb.info/app/224960/config/", "platform_record", "1996 PC 游戏和随包 DOSBox.exe。", "只用于版本边界。"),
    reference("BRANCH", "SteamDB 原商品正式分支", "https://steamdb.info/app/224960/depots/", "platform_record", "Steam Windows public 4774071。", "只用于发布状态。"),
    reference("MAN", "Core Design / Eidos 原版 PC 手册", "https://store.steampowered.com/manual/224960", "official_docs", "环形菜单、即显照相片、护照、观看键、立体声播放器、随地存档和物件环。", "只用实际游戏设置。"),
    reference("HOME", "Crystal Dynamics 初代劳拉之家创作回顾", "https://www.tombraider.com/news/video-games/wisdom-wednesday-croft-manor-training-course", "official_material", "第一作现存宅邸、格子跳跃、室内练习方式。", "文章并列复刻与续作，题包只用 1996 段。"),
    reference("PLAY", "Ryan7m 1996 原始 PC 无旁白实录", "https://www.youtube.com/watch?v=S1bC5DKhipA", "firsthand_playthrough", "初代劳拉之家训练和本篇过场、15 关、环境与秘密提示。", "原版辅助兼容修补，不用其转移画面与修改选项。"),
    reference("STORY", "Crystal Dynamics 1996 原篇系列页", "https://www.tombraider.com/products/games/tomb-raider-1996", "official_material", "劳拉受雇找司祭盎和原版宣传画面。", "该页 Steam 按钮目前指向复刻合辑，原版购买以 PC 来源核对。"),
    reference("CLASSIC", "Stella 原版导航与原版存档、秘密说明", "https://tombraiders.net/stella/tomb1.html", "firsthand_playthrough", "原作跨四区域 15 关、手动存档、秘密提示与关末统计。", "各关仅查链接明确写 Classic 的存档页。"),
    reference("CAVES", "Stella 原版山洞 Classic", "https://tombraiders.net/stella/walks/TR1-classic/01caves.html", "firsthand_playthrough", "秘鲁开头、雪地洞口、三处秘密、室内遗迹。", "仅用地名、图景、关卡读数。"),
    reference("CITY", "Stella 原版比尔卡班巴 Classic", "https://tombraiders.net/stella/walks/TR1-classic/02vilcabamba.html", "firsthand_playthrough", "环绕水池的多室结构、小岔路、金偶、关内水下选择。", "不使用真实危险场景流程。"),
    reference("VALLEY", "Stella 原版失落山谷 Classic", "https://tombraiders.net/stella/walks/TR1-classic/03lostvalley.html", "firsthand_playthrough", "瀑布、齿轮、断桥、神庙、五处秘密与多条路线。", "选项停留、存档与路口察看，排除现实危险动作。"),
    reference("FOLLY", "Stella 原版圣方济各堂 Classic", "https://tombraiders.net/stella/walks/TR1-classic/05stfrancis.html", "firsthand_playthrough", "神话标记、中心平台、上层的海神门与四把钥匙。", "仅用游戏的空间与标记。"),
    reference("MIDAS", "Stella 原版弥达斯宫殿 Classic", "https://tombraiders.net/stella/walks/TR1-classic/07midas.html", "firsthand_playthrough", "希腊字门、并行房间、海豚图池、金铅块小游戏和花园。", "谜题与文本保持游戏内概述。"),
    reference("CISTERN", "Stella 原版蓄水池 Classic", "https://tombraiders.net/stella/walks/TR1-classic/08cistern.html", "firsthand_playthrough", "同个大厅的两种水位、储水阁楼和金银钥匙。", "不为真实潜水提供操作。"),
    reference("OBELISK", "Stella 原版哈蒙方尖碑 Classic", "https://tombraiders.net/stella/walks/TR1-classic/11obelisk.html", "firsthand_playthrough", "哈蒙两关衔接、中央柱和四座桥、器物和折返。", "写关内取舍，不讲现实遗迹进入。"),
    reference("SPHINX", "Stella 原版司祭盎圣域 Classic", "https://tombraiders.net/stella/walks/TR1-classic/12sanctuary.html", "firsthand_playthrough", "狮身人面像背面、两安卡符、巨型水下像和碎片。", "只用关卡视觉、剧情、存档操作。"),
    reference("ATL", "Stella 原版亚特兰蒂斯 Classic", "https://tombraiders.net/stella/walks/TR1-classic/14atlantis.html", "firsthand_playthrough", "后段红色墙面、熔岩大厅、多层平台和透明桥。", "只用游戏色彩、形态与探索。"),
    reference("ZH", "古墓丽影中文站作品中文命名目录", "https://gmly.huijiwiki.com/wiki/%E5%8F%A4%E5%A2%93%E4%B8%BD%E5%BD%B1", "community_reference", "1996 原作相对后续重制版的通行中文名。", "仅用于名词索引。"),
]


SLOTS = [
    ("环形菜单与劳拉之家", "开局操作与方向专属入口。", [
        ("初代的环形菜单有护照和劳拉家的照片。你先转到哪一项？", "MAN HOME",
         [("选照片，先在劳拉家练一会儿", "t"), ("翻护照，直接去秘鲁", "w")]),
        ("劳拉家里有室内练习和泳池。听完劳拉介绍，你更想练哪个？", "HOME PLAY",
         [("在垫子边再试几次跳跃", "t"), ("去泳池，熟悉水中的视角", "w")]),
        ("初代的随身听图标能调声音。新开一局，你会先调哪边？", "MAN",
         [("把音乐留得明显，想听它什么时候响", "a"), ("把环境音留得清楚，想听机关有没有变", "f")]),
    ]),
    ("秘鲁第一眼和统计", "洞穴、秘密与关末反馈。", [
        ("第一关《洞穴》顺着石路能往里走。发现一个偏开的小角落，你会？", "CAVES CLASSIC",
         [("进去看看有没有秘密提示", "c"), ("先跟着能认出来的主路走", "q")]),
        ("比尔卡班巴的中央池旁有好几间屋。你怎么开始逛？", "CITY",
         [("沿外圈逐间看，免得混了", "y"), ("先挑最想进去的一间看看", "w")]),
        ("走过秘鲁第一关，关末发现秘密栏还少一处。你会怎么做？", "CAVES CLASSIC MAN",
         [("载入关内手动档再看看", "c"), ("继续去比尔卡班巴看下一关", "s")]),
    ]),
    ("失落山谷的齿轮、瀑布和石桥", "在实际节点改变先后，保存进度或追地景。", [
        ("失落山谷要找三个齿轮。神庙和断桥都看到了，你先从哪边找？", "VALLEY",
         [("去神庙下看看水路", "w"), ("沿断桥那边找上层的路", "p")]),
        ("三个齿轮凑齐了，瀑布旁还有没进过的小洞。你会怎么排？", "VALLEY",
         [("回瀑布边把小洞先逛完", "c"), ("先去机器那里打开下一段", "q")]),
        ("到失落山谷的断桥边，原版 PC 能在这里存档。你会？", "VALLEY CLASSIC MAN",
         [("在桥前先单留一个档", "y"), ("先试着过桥，过去后再存", "t")]),
    ]),
    ("希腊前段的神话门和弥达斯", "选场景的准备、观察或当前目标。", [
        ("进圣方济各堂的中央高厅后，几道门的名字都能看到。你会先做什么？", "FOLLY",
         [("看看神话名和门的位置", "p"), ("先绕中央平台看看上下各层", "w")]),
        ("圣方济各堂四把钥匙快齐了。路上还有可回访的门，你想先做什么？", "FOLLY",
         [("去补齐第四把钥匙", "q"), ("先绕去看看之前没走过的门边", "w")]),
        ("弥达斯宫殿门楣上有一排希腊字。第一次到时你会怎么试？", "MIDAS",
         [("先看几道门的字样有何不同", "p"), ("挑一道门，试着让机关对上", "i")]),
    ]),
    ("蓄水池与希腊后段", "用蓄水池虚构水位变化、可见大厅和线索。", [
        ("蓄水池主厅第一次映入眼帘。你会先停在入口看全厅，还是过去近看？", "CISTERN",
         [("留在入口，先记住两侧的平台", "p"), ("先走到水边再决定从哪找", "w")]),
        ("蓄水池的机关能来回改变水位。找到它后你会怎么做？", "CISTERN",
         [("先把低水位能看的地方看完", "y"), ("先切一次水位，看看哪些地方变了", "i")]),
        ("拿到通向蓄水池出口的钥匙了，华丽阳台边还有岔路。你会？", "CISTERN",
         [("绕去阳台看看有没有漏掉的秘密", "c"), ("想早点看蒂霍坎墓，现在出关", "s")]),
    ]),
    ("哈蒙和狮身人面像", "用发现场景、四件器物和重复辨识路线。", [
        ("看到哈蒙方尖碑中央柱时，已经有一座桥落下。你先看哪里？", "OBELISK",
         [("先记清楚每座桥接的是哪边", "y"), ("先走已落下的一座桥，看看器物", "w")]),
        ("哈蒙方尖碑的四件器物齐了。你准备怎么回到上一关见过的地方？", "OBELISK",
         [("凭印象走，认认旧场景", "w"), ("先看背包里的四件东西，确认完再回", "c")]),
        ("在圣域刚从狮身人面像背上出来。你会先在哪儿停一下？", "SPHINX",
         [("从高处看完整座石像", "a"), ("到下方看两爪之间那道门", "p")]),
    ]),
    ("视角、物件和手动留档", "来自本作菜单、几何平台和存读档的选择。", [
        ("弥达斯宫殿的水渠上方高低差大。劳拉到台边后，你会先怎么判断？", "MIDAS HOME MAN",
         [("开观看视角，大概看清落点", "p"), ("对着踏面的格子估一下距离", "t")]),
        ("司祭盎圣域的背包里已收了两个安卡符。你会先做什么？", "SPHINX MAN",
         [("再看物件环，确认两件都在", "c"), ("留个手动档，直接往神像去", "y")]),
        ("PC 版已经留过一个进入亚特兰蒂斯时的档。走出下一段，你怎么存？", "ATL CLASSIC MAN",
         [("另留一格，想回看开头也行", "y"), ("覆盖这次的旧档，继续往里走", "q")]),
    ]),
    ("秘境中的额外发现与读档", "在有进度依赖的探索中决定先停或继续。", [
        ("弥达斯宫殿找到一间侧屋，门外另有海豚图案的池子。还没去过时先看哪？", "MIDAS",
         [("先去侧屋，看看配着什么图案", "w"), ("先在池边转转，看看水渠往哪走", "a")]),
        ("狮身人面像下见到两座沉在水里的巨像。看清后你先做什么？", "SPHINX",
         [("在画面里多看一眼两座像", "a"), ("去找下一处能继续走的地方", "q")]),
        ("亚特兰蒂斯的透明桥到了眼前，对面红门已经开了。你会？", "ATL MAN",
         [("先停一下，看看半透明的桥底", "a"), ("先继续往红门那边走", "q")]),
    ]),
    ("原版开场的人和景", "从具名的原版过场、方块空间、环境辨认印象。", [
        ("看过娜特拉第一次来找劳拉的过场，哪点让你想接着玩？", "STORY PLAY CLASSIC",
         [("想知道她为什么一定要找司祭盎", "p"), ("想看劳拉接了差事会跑到什么地方", "r")]),
        ("回想初代劳拉之家，更像你第一次学会操作的是哪一段？", "MAN HOME PLAY",
         [("垫子边能一次次重新试的练习", "t"), ("下水后慢慢习惯的原版视角", "w")]),
        ("从秘鲁石洞进到失落山谷，你更想重看哪幅画面？", "CAVES VALLEY",
         [("最早的雪色洞口", "a"), ("山谷那座断桥和后面的大片绿色", "w")]),
    ]),
    ("希腊机关背后的兴趣", "回访具体神话门、明暗与游戏中踏面而非现实技术。", [
        ("回想圣方济各堂，那几道神话门最吸引你的是哪一点？", "FOLLY",
         [("每扇门的名字像在讲一个故事", "s"), ("门和开关分处不同层，得记牢位置", "p")]),
        ("你会回弥达斯宫殿看哪样东西？", "MIDAS",
         [("花园旁断成几截的国王像", "a"), ("看到游戏里铅块变成金块的那一瞬", "f")]),
        ("你留着蓄水池的档，更想回去看哪种画面？", "CISTERN",
         [("水位没升时，一眼能看到层层台面", "a"), ("水位变高后认出刚走过的路", "p")]),
    ]),
    ("埃及和亚特兰蒂斯的画风", "由本作实景比较视觉、叙事和空间记忆。", [
        ("想起哈蒙方尖碑，四座桥和四件器物，哪个印象更深？", "OBELISK",
         [("一座桥接上中央柱的样子", "f"), ("把不同器物带回方尖碑的时候", "c")]),
        ("圣域里如果只重看一幕，你选哪里？", "SPHINX",
         [("第一次看到整座狮身人面像", "a"), ("终于找到最后那块司祭盎", "s")]),
        ("回想从埃及转进亚特兰蒂斯，你愿意再看哪个地方？", "SPHINX ATL CLASSIC",
         [("埃及那片有两座巨像的水下大厅", "a"), ("亚特兰蒂斯熔岩池上层层叠叠的平台", "w")]),
    ]),
    ("通关后的回访方式", "以结算、原版存档和叙事进度讨论重玩。", [
        ("找初代的秘密时，你通常更在意哪一刻？", "CLASSIC VALLEY",
         [("刚进偏房，突然响了提示音", "f"), ("看见关末的秘密终于收满那行", "c")]),
        ("旧的 PC 存档里还有一份希腊关卡，你为什么想再打开？", "MAN FOLLY CISTERN",
         [("想弄懂当时怎么把几个房间连起来的", "p"), ("想顺着老路再慢慢逛一次", "h")]),
        ("如果从原版护照再开一局，你最想换哪种走法？", "MAN CLASSIC PLAY",
         [("每到新关多走几个岔路，补以前的秘密", "c"), ("再走一次整趟故事，把过场连起来看", "s")]),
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
            'interpretation_boundary': "只按原版 PC 的庄园、劳拉、古迹关卡和手动存档偏好选择。允许对没玩到的关卡换题。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.tomb-raider-i-1996", "古墓丽影（1996）", ["steam-224960"],
    "Core Design 1996 年原生 DOS PC 单人本篇，Steam 2012 再发行并随附 DOSBox 环境，公开 Build 4774071。只取最早的 15 关。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("英文 Steam 商品名 Tomb Raider I (1996)，简中常用名《古墓丽影》《古墓丽影1》；官方 PC 原商品仅列英语。",
           "Steam 官方自带 DOSBox 跑当年的 DOS 版，同为 PC 发行，改键、资源位和结算以原作手册为准。",
           "选项避开主机存档水晶、黄金版附加关、周年纪念重制与 2024 三部合集独有功能。",),
)]
