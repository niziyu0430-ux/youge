from question_authoring import SIGNALS, pack


PREFIX = "BRIDGER"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "GameMaker Steam 官方简中本体和章节边界", "https://store.steampowered.com/app/2745630?l=schinese", "official_store", "GameMaker、序章和第一及第二章、说书人 Xisa、小夜所在世界和地名、C01/C02 与博士背景、鼠标推理。", "独立 Windows 正式本体"),
    reference("INTRO", "官方《开头剧情和推理过程演示》开场 00:00–00:55", "https://video.akamai.steamstatic.com/store_trailers/2745630/680526/5accdad950f746a59ba9822f36181967ec3bcc41/1750896315/hls_264_master.m3u8", "official_documentation", "Xisa 的红色剪影、请玩家当说书人、翻书切场、装置光影、小慕与小夜对话和对装置的疑问。", "官方本体实机片段"),
    reference("SHOP", "官方《开头剧情和推理过程演示》01:00–02:27", "https://video.akamai.steamstatic.com/store_trailers/2745630/680526/5accdad950f746a59ba9822f36181967ec3bcc41/1750896315/hls_264_master.m3u8", "official_documentation", "钱包丢失，小满对 Galil 的陈述、常客和支付习惯，「Galil的厌恶」条目、对话按钮和颜色图标。", "实机中可追问、指证、切换陈述或开菜单"),
    reference("VOICE", "官方证言截屏", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2745630/ss_97affbef35605a6fc84f6b8d0c4f8878011799ae.1920x1080.jpg", "official_documentation", "小满超市证言、上一条下一条、指证、追问和状态栏。", "本体序章实机"),
    reference("PAGES", "官方档案菜单截屏", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2745630/ss_8c5b1297491e1fae9b2025479ae4c58a7058e90c.1920x1080.jpg", "official_documentation", "谜题/势力/证物/证言/线索/角色和分章节档案标签，右侧条目详情。", "同一 Steam 应用实机"),
    reference("LOOK", "官方同作街道画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2745630/ss_0faf2b2756c5c9dc8c6c7afb4ba78f0b5f99bfda.1920x1080.jpg", "official_documentation", "动画风角色立绘、蓝翼人物和当代街景。", "商店正式截图"),
    reference("SAVE", "开发者新增即时保存、日志与证据菜单", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5756237364322347258", "official_documentation", "随时翻证据、非推理环节即时存档、系统设置、日志。", "正式商售版免费功能补丁"),
    reference("RECAP", "开发者修正游戏开始的前情提要", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5762993398267473853", "official_documentation", "本体开篇前情提要现有，并经补丁更新。", "正式 Windows 内容"),
    reference("BUILD", "Steam 公版 14004243 与仅原生 Windows", "https://steamdb.info/app/2745630/depots/", "community_reference", "原生 Windows 64 位简体中文 Depot 2745631，本体公版 14004243。", "与独立试玩 App 区分"),
]


SLOTS = [
    ("说书人接到剧本", "开场 Xisa 交剧本、前情提要、眼前叙事切换。", [
        ("Xisa 把小夜的故事交给你，你怎么开始读？", "INTRO STORE",
         [("先读下去，想看小夜遇到了谁", "s"), ("先弄明白自己在剧本里是什么人", "r")]),
        ("游戏开头跳出前情提要，你会怎么读？", "RECAP STORE",
         [("慢一点，把人和两个世界理清", "p"), ("读过要点，马上进入小夜的故事", "q")]),
        ("Xisa 的剪影切到摊开的书，你先注意什么？", "INTRO",
         [("留意他刚才给说书人交代的事", "s"), ("先看看翻书后出现了什么地方", "w")]),
    ]),
    ("装置旁的两个人", "三条按片段可核的发言、想法或进退。", [
        ("小慕感应到了机器，你先注意哪条线索？", "INTRO STORE",
         [("她怎么确定是刚才感到的那个", "p"), ("小夜看到机器后接下来怎么打算", "s")]),
        ("装置让小慕想起博士，你想先弄懂什么？", "INTRO STORE",
         [("博士为什么能造出这类机器", "p"), ("小慕提到博士时是什么反应", "o")]),
        ("小慕说想留在原地，你当下最想看哪边？", "INTRO",
         [("看小夜独自过去后碰到了谁", "w"), ("弄懂小慕为什么要跟她分开", "o")]),
    ]),
    ("钱包不见了", "序章钱包推理的不同证言，可左右切换或追问。", [
        ("小满说丢钱包的是常客。你先做什么？", "SHOP VOICE",
         [("追问这位常客平常怎么买东西", "p"), ("先往后翻，看看下一条怎么说", "q")]),
        ("小满对刚发生的事说不清，你会怎么办？", "SHOP",
         [("点追问，想看她还记不记得别的", "o"), ("先听完整段，再挑不清楚的地方", "p")]),
        ("小满提到客人平时用手机、今天没用。你会？", "SHOP PAGES",
         [("打开档案找与这句话有关的线索", "p"), ("接着看其他陈述，先听全", "q")]),
    ]),
    ("追问和指证", "有机会尝试不同游戏 UI；问题均是虚构档案。", [
        ("这条证言能追问也能指证，你先按哪边？", "VOICE PAGES",
         [("先追问，把原话背后的意思问明白", "o"), ("先打开指证，看看手上的线索", "p")]),
        ("陈述页滑过去了，你会点左箭头吗？", "VOICE SHOP",
         [("点一下，再确认上一条证言", "t"), ("接着往右看，把后面的先听完", "q")]),
        ("翻到「Galil的厌恶」这条，你接着做什么？", "SHOP",
         [("把说明读全，再想能和哪句连上", "p"), ("先回到小满那句，再对照这条", "f")]),
    ]),
    ("翻哪一页档案", "三个不同页组，全部真实可见。", [
        ("小夜刚听完小满一整段，档案先看哪栏？", "PAGES SAVE",
         [("看证言，找她原来的说法", "p"), ("看角色，先记清这个人是谁", "o")]),
        ("证据页同时列证物和线索，你会先翻哪边？", "PAGES SHOP",
         [("先翻证物，看看手上具体有什么", "c"), ("先翻线索，看怎么跟陈述连起来", "p")]),
        ("打开有「序」标签的档案，你先看什么？", "PAGES",
         [("从序章开始，顺着故事发生的顺序翻", "q"), ("先按谜题找，看看自己要解决哪一条", "p")]),
    ]),
    ("日志和保存", "不同时间实际有菜单功能，不声称推理可存。", [
        ("开场对话还没进推理，你会先即时保存吗？", "SAVE INTRO",
         [("存一下，等会儿可以回到这里", "y"), ("继续读，等换个场景再存", "q")]),
        ("刚读过小夜一句话但没看清，你怎么做？", "SAVE INTRO",
         [("开日志把那句找回来", "p"), ("接着看，等她下一句把意思补上", "s")]),
        ("已经进了钱包推理、这会儿不能即时保存。你会？", "SAVE SHOP",
         [("做完这段，到能存时再停下", "q"), ("先把证据页翻明白再继续", "p")]),
    ]),
    ("注意力放在哪里", "看功能界面、人物显示和场景变化，本体独有画面。", [
        ("超市画面出现「陈述中」提示，你先留意什么？", "SHOP VOICE",
         [("小满的话有没有跟上一句接上", "p"), ("哪个人物现在在说话", "o")]),
        ("推理时顶部出现一排彩色图标，你先看哪里？", "VOICE PAGES",
         [("读清这条证言，晚点再看图标", "q"), ("注意一下图标随操作有没有变化", "f")]),
        ("街上出现带翅膀的人，你会留意什么？", "LOOK STORE",
         [("想看看这个世界的人平时怎么过", "w"), ("先认清立绘，免得后面认错", "r")]),
    ]),
    ("钱包案接上世界设定", "第三世界、前史、反常支付为三个可辨认节点。", [
        ("小夜说这台装置通向第三世界，你想先弄清什么？", "INTRO STORE",
         [("理一下这和她原来去过的地方有没有区别", "p"), ("等看到那边的街道，再认识新地方", "w")]),
        ("档案刚翻到「势力」标签，你会先打开吗？", "PAGES STORE",
         [("先看，想弄清这个世界里各方是谁", "p"), ("先不翻背景，解决钱包那件事", "q")]),
        ("小夜听到手机支付后很意外，你先记住什么？", "SHOP",
         [("记下这是当天的反常细节", "p"), ("想知道不同世界的生活怎么不一样", "w")]),
    ]),
    ("开场记住了什么", "三个独立正篇开场形象和气氛。", [
        ("开篇那段 Xisa 出场，你最记得什么？", "INTRO STORE",
         [("红色剪影和黑底一下就认得", "a"), ("他直接把玩家放进说书的位置", "r")]),
        ("跟小夜看到装置时，你印象最深的是？", "INTRO",
         [("黑暗里那一点圆光", "a"), ("小慕认出东西后两人的对话", "o")]),
        ("小夜走到街上时，什么更让你记得？", "INTRO LOOK",
         [("日光和普通街道跟前面反差大", "a"), ("越像平常城市，越想找不同的地方", "w")]),
    ]),
    ("小夜和小满", "钱包案两个角色各有画面、态度和证词。", [
        ("在超市跟小满说话时，你更记得什么？", "SHOP VOICE",
         [("她答不上来时的反应", "o"), ("柜台边这么日常却要开始推理", "a")]),
        ("读小夜的内心话，你最容易记住哪一类？", "SHOP INTRO",
         [("她一下认出跟自己世界不同的地方", "w"), ("她把不起眼的一句接成线索", "p")]),
        ("想起常客 Galil，哪一处最能带你回到那一幕？", "SHOP",
         [("他对自定义人的态度不合常理", "s"), ("同一个人平日付款和今天不同", "p")]),
    ]),
    ("工具用熟的瞬间", "证据菜单、追问反馈、档案阅读三种亲历感受。", [
        ("第一次打开证据页，你觉得什么最方便？", "PAGES SAVE",
         [("证言和物件分别能找到", "y"), ("想对照时不用把眼下这条读完", "f")]),
        ("按过一次追问后，哪种反馈更有意思？", "SHOP VOICE",
         [("小满补了一点刚才没提的细节", "o"), ("前面听起来平常的话突然有用了", "p")]),
        ("翻过序章的几张档案，什么让你愿意接着翻？", "PAGES",
         [("新收进来的条目一条条多起来", "c"), ("把两条看似无关的记载对起来", "p")]),
    ]),
    ("再读这段会找什么", "考察不同的复看理由和题内场面。", [
        ("想只重看序章一小段，你会回到哪儿？", "INTRO SHOP",
         [("回装置前，再看小夜怎么决定", "s"), ("回超市，看看刚开始漏听的证言", "p")]),
        ("重看钱包案时，你更想确认哪一点？", "SHOP PAGES",
         [("小满什么时候开始觉得不对劲", "o"), ("「Galil的厌恶」是在哪句派上用场", "p")]),
        ("回到前情提要，你还想多看哪条？", "STORE RECAP",
         [("博士发现另一个世界的经过", "s"), ("两个世界的时间怎么对得上", "p")]),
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
            'interpretation_boundary': "商售本体含序章和一、二章。仅用序章可复核的场景及本体功能菜单。归属科幻设定、游戏选项和界面。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.unsolved-mysteries-2-bridger", "未解之谜2：桥师", ["steam-2745630"],
    "GameMaker 的《未解之谜2：桥师》Steam 原生 Windows 简中正式本体，独立 App 2745630，公版构建 14004243。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 简中商店显示 2024-04-01，平台发布时点为 2024-04-02 UTC。Demo 2745640 单独列，覆盖序章和第一章。",
           "商店列出的其余篇章计划不写成已上市或可玩。本题包集中于正式本体和 Demo 都可体验的序章、小夜/小慕/小满和更新菜单。",
           "02:28 官方《开头剧情和推理过程演示》提供逐帧实玩画面；Xisa、Galil·Helgesson、超市陈述和档案名据该录像。推理中不能即时存档，菜单仍可翻证据。",),
)]
