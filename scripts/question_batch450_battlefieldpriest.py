from question_authoring import SIGNALS, pack


PREFIX = "BPRIEST"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中《战火祭司》，背景和实际四名可选主角", "https://store.steampowered.com/app/2084960/?l=schinese", "official_store", "阴影怪物、王国祭司、四位主角、游戏内拾取技能和分波推进。", "已发布的单人本体"),
    reference("EN", "Steam 官方原文与王子治疗故事", "https://store.steampowered.com/app/2084960/?l=english", "official_store", "年轻王子承担守护责任，善用治愈魔法；人族、森林之子与鱼人。", "相同本体的英文专名"),
    reference("TR", "官方简中实机预告 bp ch", "https://video.akamai.steamstatic.com/store_trailers/2084960/488987/e2a1d0a62cf0030713c01b57321ea2a29c04f0ec/1751073560/hls_264_master.m3u8", "official_documentation", "0:03起早期草地、蓝帐和金币，0:13–0:17 Paladin 技能拖放和自动/手动模式，0:17–0:21 三列星级菜单、价格和单位说明；后接红树林、绿治疗圈、黄树与灰地。", "官方 PC 操作画面"),
    reference("INV", "Steam 官方游戏画面 #3：技能背包及治愈参数", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2084960/ss_c704200940b2ccda5550295571e34c4d63733a30.1920x1080.jpg", "official_documentation", "技能仓、QWER 四格、heal ability、heal range、CD 参数。", "可核实界面"),
    reference("WAVE", "Steam 官方游戏画面 #5：第 2 波倒数", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2084960/ss_8a6c1d6f7f9151a5e48c452e12cd850051bec3b4.1920x1080.jpg", "official_documentation", "早期蓝色帐篷、波数倒计时和可提前开始、召唤、训练、资源栏。", "游戏早期画面"),
    reference("ICONS", "Steam 官方游戏画面 #4：圆球、小龙、小鼠三个图标", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2084960/ss_9f986b4348ec3ee6e450c97faac4a7c3cbd1480d.1920x1080.jpg", "official_documentation", "三面板图标、技能栏、帐篷与发光道具。", "不推断物件未列效果"),
    reference("SAVE", "开发者正式补丁，修正存档、数据和冷却", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4607764924167450550", "official_documentation", "存档功能、技能冷却以及更新范围。", "已发布改动"),
    reference("FX", "开发者正式更新英雄技能特效和切场效果", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4514316500020387247", "official_documentation", "英雄技能的视觉和场景切换。", "已发布改动"),
    reference("ZH", "开发者简体中文发布记录", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4584121659780094561", "official_documentation", "加入全游戏简体中文字。", "同一 Steam 游戏"),
    reference("BUILD", "SteamDB 公开 Windows 分支与本地化标题", "https://steamdb.info/app/2084960/depots/", "community_reference", "Windows single-player、战火祭司、构建 9414819。", "已发布正式分发"),
]


SLOTS = [
    ("四位主角", "角色选择与主线角色身份，选项是玩家真实偏好。", [
        ("头回开《战火祭司》，你先选哪种主角？", "STORE EN",
         [("选会治愈魔法的，试试照顾小队", "o"), ("挑外形最合眼缘的那位", "a")]),
        ("玩过一趟，四位主角里你下次想选谁？", "STORE",
         [("选还没用过的那位", "i"), ("用上次的主角，把技能玩熟", "t")]),
        ("王子的治愈魔法上手了，你想先练什么？", "EN INV",
         [("看绿字，摸清每次能回多少", "f"), ("弄懂范围，记住光圈能罩多大", "p")]),
    ]),
    ("召唤、训练和预算", "只有虚构菜单投资，没有部署或军事指导。", [
        ("开局攒到一点金币，先点召唤还是训练？", "TR WAVE",
         [("先看能召谁，把阵容补起来", "g"), ("先看训练页，想把钱花在解锁上", "y")]),
        ("训练里已有亮图标，也有剪影。你先看哪个？", "TR",
         [("看剪影，找现在还没开的那格", "c"), ("看已亮的，弄清这局能用什么", "q")]),
        ("刚打开三栏单位页，你怎么挑？", "TR EN",
         [("选看过说明、用起来踏实的", "t"), ("挑一个没见过的图标试试", "i")]),
    ]),
    ("技能书和技能槽", "道具被拾取后可在虚构书内装配、拖动及空槽保留。", [
        ("场上捡到新技能，四格已经排满。你会？", "STORE TR INV",
         [("替换最少按的那格试试", "i"), ("先收进书里，技能栏保持顺手", "t")]),
        ("刚打开紫色技能书，你会先摆哪几格？", "TR INV",
         [("把在用的魔法摆到熟悉的位置", "f"), ("留一格给之后捡来的魔法", "y")]),
        ("只拾到一项新魔法，还没看过效果。你怎么做？", "STORE TR",
         [("先看看它的图标和说明", "p"), ("装到空槽，看看用出来的样子", "i")]),
    ]),
    ("治愈栏与冷却", "实机说明证实自动/手动可切换。只问游戏数学和特效。", [
        ("治愈技能可切自动，你开吗？", "TR SAVE",
         [("开，把注意力留给其他界面", "y"), ("保持手动，想自己选什么时候按", "f")]),
        ("治愈页列了能力、范围和冷却，你先看哪项？", "INV SAVE",
         [("看冷却，想知道多久能再用", "t"), ("看范围，弄清能照应多少人", "o")]),
        ("还在等治愈技能冷却，你看哪处？", "TR SAVE",
         [("看键位上那圈进度", "t"), ("看场上角色的绿色恢复数字", "f")]),
    ]),
    ("早期倒数", "等待准备、提前开始都可通过实际 HUD 进行。", [
        ("第二波还有几秒，你现在点提前开始吗？", "WAVE",
         [("早点开，想接着看这局", "q"), ("等等，手头的安排还没理完", "y")]),
        ("下一波在倒数，先看屏幕的哪一栏？", "WAVE TR",
         [("看人数和金币，确认还能加几位", "y"), ("看底下四格，记住装的哪几个", "p")]),
        ("波数提示出来了，你还想翻一次书吗？", "WAVE INV",
         [("打开确认，刚才那格换过了", "p"), ("就用现在这套，先玩完这一波", "q")]),
    ]),
    ("虚构阵容选页", "人族、森林之子、鱼人为英版原文族群，简中按玩家熟悉描述。", [
        ("见到训练页的三栏，你先翻哪类？", "EN TR",
         [("先看人族，想从熟悉的那栏挑", "r"), ("先看森林之子或鱼人，想试点新鲜的", "i")]),
        ("两个训练图标标价不同，你现在会？", "TR",
         [("先开已买得起的那格", "g"), ("留着金币，想开贵一些的", "y")]),
        ("刚解锁一种新单位，介绍有立绘和数值。先看哪边？", "TR",
         [("看立绘，想认出它是谁", "a"), ("看数字，弄清和已有的差在哪", "p")]),
    ]),
    ("这一局接着玩", "继续前一次或再次开局与局内收集，本体有存档。", [
        ("回到《战火祭司》，有以前的存档。你想？", "STORE SAVE",
         [("接着原来的祭司走下去", "g"), ("另开一局，换个主角试试", "i")]),
        ("屏幕弹出三个图标，你先看哪个？", "ICONS TR",
         [("看自己认得的那个", "f"), ("先看小龙、小鼠这类陌生的图标", "w")]),
        ("金币够花，还留有几个位置。你想先怎么用？", "WAVE TR",
         [("加自己已经用熟的角色", "t"), ("试以前没加过的一个", "i")]),
    ]),
    ("继续这段关卡", "不同场景下属于游戏内节奏选择，早期场景可答。", [
        ("还是草地石路那一段，你愿意再玩一轮吗？", "WAVE STORE",
         [("愿意，想把早期的界面顺一遍", "t"), ("接着看变化，想走到红树林那段", "w")]),
        ("蓝帐篷旁刚出来几位队员，你先留意什么？", "WAVE TR",
         [("看看头像和场上的造型能否对上", "c"), ("数一下还空着多少个位置", "y")]),
        ("正切换到下一块像素地图，你是怎么看的？", "TR FX",
         [("看场景变色，记住刚进新地方的感觉", "a"), ("看金币和计时，心里有数就继续", "q")]),
    ]),
    ("王国印象", "首段剧情前提和奇幻表现。 ", [
        ("想到《战火祭司》的开头，你先想起什么？", "STORE EN",
         [("王子靠治愈魔法承担守护的事", "s"), ("安静王国和怪物同框的反差", "a")]),
        ("第一次见到场上的绿色治疗圈，什么好认？", "TR EN",
         [("光圈的样子，一亮就看出来了", "a"), ("跳起来的绿字，终于看懂回了多少", "f")]),
        ("回想红树林后变暗的地方，你记住了哪样？", "TR FX",
         [("鲜红地面接上灰黑地面那一瞬", "a"), ("黄树旁露出另一座绿色巢穴", "w")]),
    ]),
    ("游戏界面印象", "通过真实 HUD、技能书和星级训练页回顾乐趣。", [
        ("第一次看懂技能书，你觉得哪点最顺手？", "INV TR",
         [("把图标拖到想用的键位", "f"), ("用得着的魔法集中放在一起", "y")]),
        ("那排带锁剪影里，哪种变化你更想看？", "TR",
         [("有一格终于从剪影变成了立绘", "c"), ("看懂一栏不同星级的关系", "p")]),
        ("几波之后，哪条小数字让你最有进展感？", "WAVE TR",
         [("金币终于够买之前看中的一格", "g"), ("波数超过上次停下的位置", "k")]),
    ]),
    ("祭司和魔法手感", "只回顾拾取和动画，不涉及实战操作。", [
        ("玩治愈主角时，你更喜欢哪个部分？", "EN TR",
         [("看到几位队员状态渐渐恢复", "o"), ("自己决定魔法栏怎么排", "b")]),
        ("捡到新技能那会儿，你记得什么？", "STORE INV",
         [("新图标跳出来，能收进技能书", "c"), ("换上后第一次看到它亮起来", "f")]),
        ("玩到场上颜色多起来，你觉得什么更有意思？", "TR FX",
         [("认出不同魔法特效各长什么样", "a"), ("记清四格里都有哪几种能力", "t")]),
    ]),
    ("记住哪一局", "一开局就能理解的目标与按进度开放的后续。", [
        ("说起蓝帐篷旁的第一段，你还想看哪面？", "WAVE TR",
         [("把上次看漏的技能书好好翻一翻", "c"), ("看一眼那条石路和草地原来的样子", "a")]),
        ("多开几局后，什么最容易让你想再来一次？", "STORE TR",
         [("某个主角我还没用习惯", "t"), ("还有另一栏的角色没试过", "i")]),
        ("新版切场动画过后，你更舍不得哪种画面？", "FX TR",
         [("下一幕没见过的地面和树色", "w"), ("蓝帐和旗子每波都在那里", "h")]),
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
            'interpretation_boundary': "只问虚构魔法、对话背景、像素场景和实际招募、训练、技能栏、读档界面，关卡只讨论游戏计时和虚构资源。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.battlefield-priest", "战火祭司", ["steam-2084960"],
    "BananaDogGames 自研自发的《战火祭司》BattlefieldPriest，Steam 2084960 公开 Windows 单人正式版，构建 9414819。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 简中正文、简中本地化应用名和开发者公告一致指向《战火祭司》。本体 2022-08-15 发布，公开分支来自 2022-08-30。",
           "开发者官方简中玩法预告 00:13–00:21 可见 Paladin 技能页、切换自动规则和三栏星级训练图，早期波数、金币、人口和继续计时可在同一预告核实。",
           "不将商店英文和简中文案里不一致的兵种、技能总数或旧角色名当定数。题目仅用实机可复核的界面和可选体验。",),
)]
