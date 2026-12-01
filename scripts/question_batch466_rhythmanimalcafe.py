from question_authoring import SIGNALS, pack


PREFIX = "RHYCAFE466"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中本体", "https://store.steampowered.com/app/3859210/Rhythm_Animal_Cafe/?l=schinese", "official_store", "简中名称、Windows、35 首、手绘提示、角色动作与音乐，编辑器计划。", "独立 Windows 正式本体"),
    reference("LAUNCH", "官方正式发售公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067940817", "official_documentation", "街角开店、黄尚进等角色故事与 35 首小游戏，包含炒菜、送餐、打工、摸鱼。", "正式发售，不取仅试玩的功能"),
    reference("AWARDS", "官方正式版剧情回顾", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1850460852984528", "official_documentation", "黄尚进和老板、潘有闲做饭维修、白乐美当明星、漏拍也有演员反馈。", "正式版已上线后的开发者说明"),
    reference("NOV", "11 月 6 日官方更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1848664643344901", "official_documentation", "恢复常规店面、修复本地化。", "仅核当前本体边界"),
    reference("OCT30", "10 月 30 日官方更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847920302237917", "official_documentation", "正式版选关缩略图、萌友圈浏览和重新校准。", "以本体常规功能为准"),
    reference("OCT22", "10 月 22 日官方更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114035747", "official_documentation", "结算取消回店、难度显示、换角色的默认选中、确认加快片尾。", "正式公开版更新"),
    reference("FURN", "10 月 16 日官方更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846651706681063", "official_documentation", "正式版的家具菜单、教学和不同的关卡音乐。", "不把修复过的异常当玩法"),
    reference("DEPOT", "Steam Windows 公版记录", "https://steamdb.info/app/3859210/depots/", "community_reference", "Steam 公版 26449807。", "仅用作 Windows 分发证据"),
    reference("ALL", "正式 Windows 整部通关实机", "https://www.bilibili.com/list/ml3453715940", "firsthand_gameplay", "老板画饼、接电话、梦中加班、上班摸鱼、包修好、组乐队、安慰闺蜜、时尚女王、另一种化学等准确关卡与加急菜单。", "正式公版非商店试玩，按分 P 核对"),
    reference("HOW", "TapTap 正式版玩家记录", "https://www.taptap.cn/moment/861175820868128703", "firsthand_gameplay", "教学、标准、加急、教学提示，开关小漫画、殷悦悦和萌友圈。", "仅核正式 PC 玩法"),
    reference("CNY", "Steam 中文正式版实玩评测", "https://store.steampowered.com/app/3859210/Rhythm_Animal_Cafe/?curator_clanid=41690569&l=schinese", "firsthand_gameplay", "殷悦悦、店中交到更多朋友、萌友圈照片、店铺人气和装饰解锁。", "核正式版社区实玩模块"),
    reference("CNSET", "Steam 本体简中社区实玩", "https://steamcommunity.com/app/3859210?l=schinese", "firsthand_gameplay", "Perfect、加急 S、课前漫画、角色动作，主线及动态照片不要求指定评分。", "不据个别实玩判断具体数值"),
    reference("PHONE", "Steam 简中实机图，接电话", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3859210/467e7aebf9475762371ada9fb71498a067e2a3a0/ss_467e7aebf9475762371ada9fb71498a067e2a3a0.1920x1080.jpg", "official_documentation", "黄尚进接电话，画面提示用颜色和角色反馈，Miss 显示。", "不据一张截图推断所有铃声"),
    reference("FRIEND", "Steam 实机图，咖啡馆的兔子和猫", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3859210/e68f42d2015b2c52f108a0be627aaf4825cba883/ss_e68f42d2015b2c52f108a0be627aaf4825cba883.1920x1080.jpg", "official_documentation", "闺蜜在吧台，气泡、对话与 Perfect 反馈。", "与关卡实机联用"),
    reference("CAT", "Steam 实机图，白乐美走秀", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3859210/26c4592c26a64a5e3bdc33b2b8aa48b957d6d815/ss_26c4592c26a64a5e3bdc33b2b8aa48b957d6d815.1920x1080.jpg", "official_documentation", "秀场白乐美、摄影灯、放大的照片、Perfect。", "与正式版通关和故事核对"),
    reference("BAND", "Steam 实机图，动物乐队", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3859210/7f6ee23083572a42feb4fb45ee76bc678f45e67d/ss_7f6ee23083572a42feb4fb45ee76bc678f45e67d.1920x1080.jpg", "official_documentation", "潘有闲、鼓手和乐队，打错会显示 Miss 及表情旋律反馈。", "不推定乐手位置可改"),
    reference("FEED", "Steam 简中实机图，萌友圈", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3859210/4a26cb238e489108592edbc2b893f52ac03ba0f7/ss_4a26cb238e489108592edbc2b893f52ac03ba0f7.1920x1080.jpg", "official_documentation", "萌友圈的官方号开业通知、人气值、动态图文。", "用公开正式界面"),
    reference("CAST", "发售采访报道与简中人名", "https://onetable.sw4u.kr/zh/b/rhythm-games/1343", "community_reference", "黄尚进、潘有闲、白乐美及职业，接受制作方发售公告和本体画面对照。", "不使用其中对编辑器进度的预测"),
]


SLOTS = [
    ("第一份节奏活", "已核实场景里的教学、标准和人间日常。", [
        ("第一次打开《老板画饼》。你会先看教学，还是直接进标准？", "ALL HOW",
         [("先看教学，把黄尚进的点头节奏听明白", "t"), ("直接进标准，边听边试", "i")]),
        ("《接电话》开场，电话和旁边的提示一起出现。你更先跟哪样？", "PHONE ALL",
         [("先听电话相关的声音", "p"), ("先看黄尚进手上怎么动", "a")]),
        ("《上班摸鱼》之前的小漫画出来了。你会？", "ALL HOW",
         [("先把这段职场故事看完", "s"), ("看懂大意就准备听下一拍", "q")]),
    ]),
    ("拍子松了怎么办", "不同角色出现了失误，练习、对照或顺着故事。", [
        ("《梦中加班》有一小段总按早。你下一遍先改哪件事？", "ALL HOW",
         [("专门等那段提示音，再跟拍", "p"), ("先把整首听顺一遍，找回节奏", "t")]),
        ("《包修好》里潘有闲刚修到一半，你漏了一拍。你会？", "ALL LAUNCH AWARDS",
         [("把这回做完，看他会有什么反应", "f"), ("打完就回来，补练刚漏的那段", "t")]),
        ("《猛火炒》刚漏了第一拍。你接下来想？", "ALL LAUNCH",
         [("等下一个好辨认的声音再跟回去", "p"), ("先按自己记住的节拍往下走", "i")]),
    ]),
    ("难度和分数", "同关切标准、加急或结合准确判定自己练。", [
        ("《老板画饼》标准打完了。你更想先做哪件事？", "ALL HOW",
         [("同一关再打一次，把按错的补回来", "t"), ("切加急，听听它怎么改节奏", "i")]),
        ("打完《欢迎光临》，中间还有几个 Miss。你更想？", "ALL HOW CNSET",
         [("重试，把那些失误改成 Perfect", "t"), ("接着看《欢迎再来》的新故事", "s")]),
        ("已经能过《双人幻想》。这次你是冲成绩，还是接着玩？", "ALL CNSET",
         [("留在同一关冲高一个等级", "k"), ("先玩别的关卡，等想回来时再打", "w")]),
    ]),
    ("接下来的角色", "同一店里的生活线、切换角色和故事两面。", [
        ("刚打过黄尚进的几关，有新客人的关卡能玩。你会？", "ALL LAUNCH OCT22",
         [("接着听黄尚进把上班的事讲下去", "s"), ("先切换角色，看看潘有闲忙什么", "w")]),
        ("白乐美的《安慰闺蜜》开场有漫画。你先留意什么？", "FRIEND ALL HOW",
         [("先看闺蜜遇到了什么", "o"), ("先认两人动作里将要出现的节奏", "p")]),
        ("在选关页看到潘有闲又修东西又去组乐队。先玩哪边？", "BAND ALL CAST",
         [("先玩《包修好》，看他怎么修", "p"), ("去《组乐队》，听听这群人合奏", "a")]),
    ]),
    ("打完要留在店还是回关卡", "按更新后的实际入口、选关和萌友圈顺序。", [
        ("《接电话》刚结算，能按取消回店。你先留着还是出去？", "OCT22 PHONE ALL",
         [("留在关卡这边，再试一遍电话节奏", "t"), ("回咖啡馆，先看看新动态", "o")]),
        ("选关页有缩略图。你想找前面玩过的一关，会先认什么？", "OCT30 ALL",
         [("看哪张图是刚才那段故事", "a"), ("看关号和名字，直接选过去", "y")]),
        ("《时尚女王》照片很好认。看见它的缩略图，你想做什么？", "OCT30 CAT ALL",
         [("重打一回，看看还能按准多少", "t"), ("去找白乐美另一张还没玩过的图", "w")]),
    ]),
    ("咖啡馆的两件小事", "萌友圈、主线和店内家具都有已核实入口。", [
        ("开业通知已经刷到了。你会先翻完萌友圈，还是去打第一首？", "FEED LAUNCH ALL",
         [("看看店里刚开张时的动态", "o"), ("直接去接黄尚进的第一关", "q")]),
        ("人气到新里程碑，店装饰解锁了。你这会儿更想？", "FEED FURN CNY",
         [("回店试试新装饰怎么摆", "b"), ("去翻角色发来的新近况", "o")]),
        ("刚打过一关，成绩一般，新动态也出来了。你想先？", "CNSET CNY FEED",
         [("去萌友圈看看这次留下了什么照片", "c"), ("留在这一关练一把，再回来刷", "t")]),
    ]),
    ("跟哪一种提示走", "选角色动作提示、音乐、调整输入安排。", [
        ("《庆功宴》的教学里，提示和音乐都在。你先跟哪一个？", "ALL HOW",
         [("听音乐，记住哪拍该按", "t"), ("看提示怎么对上角色动作", "p")]),
        ("《组乐队》里几种声音叠一起，你这一遍先找什么？", "ALL BAND",
         [("先认鼓声，找出能跟住的拍子", "p"), ("先跟完整旋律，熟了再找具体的点", "a")]),
        ("几关都觉得按键比音乐慢一点。你现在先做什么？", "OCT30 HOW",
         [("回菜单重新校准输入", "y"), ("回教学试一遍，确认是哪里慢了", "t")]),
    ]),
    ("控制你自己的步子", "选择首次体验的重试、下一关和播放节奏。", [
        ("今天只想玩几分钟。你会开《老板画饼》复习，还是看下一关？", "ALL LAUNCH",
         [("打一遍熟悉的《老板画饼》放松", "h"), ("去《接电话》，试一种新提示音", "w")]),
        ("《办公半自动化》打着打着接连漏拍。你会？", "ALL HOW CNSET",
         [("把这局玩完，看能不能跟回来", "q"), ("结算后回教学，重听容易漏的地方", "t")]),
        ("片尾能按确认加快。你看过一遍后会怎么做？", "OCT22",
         [("慢慢看完，让这段音乐播下去", "a"), ("加快播完，再回店看看", "q")]),
    ]),
    ("认识动物的那一刻", "从开篇的职场、维修和角色谈话回忆。", [
        ("黄尚进第一次听老板讲话，哪点让你更记得这段？", "ALL LAUNCH CAST",
         [("他把老板的话当真的样子", "s"), ("点头动作和音乐撞得刚刚好", "a")]),
        ("《安慰闺蜜》你更记得吧台上的什么？", "FRIEND ALL",
         [("白乐美接过话时的表情", "o"), ("拍子搭进一段普通聊天的感觉", "a")]),
        ("回想《包修好》，你最容易记住哪一面？", "ALL AWARDS CAST",
         [("潘有闲什么东西都能上手修", "r"), ("声音和修东西的动作怎么对在一起", "p")]),
    ]),
    ("唱、打与按错", "回忆正式乐曲的反应、表现和手感，含序章。", [
        ("《接电话》第一次出现 Miss 时，什么更让你记得？", "PHONE ALL",
         [("黄尚进慌起来的样子", "a"), ("后来听清了铃声才按对的那拍", "t")]),
        ("《组乐队》播到合奏时，你更享受哪一部分？", "BAND ALL",
         [("台上几个动物忙成一团", "a"), ("在好多声音里找到了自己该按的那拍", "p")]),
        ("《梦中加班》打完以后，哪种记忆留下来了？", "ALL CNY",
         [("睡着还在上班，剧情挺离谱", "s"), ("再玩一遍突然就跟得住了", "t")]),
    ]),
    ("店铺的来来往往", "从真实店内、新动态和角色去向回想。", [
        ("萌友圈一开始只有开店通知。最早你更想记住什么？", "FEED CNY",
         [("殷悦悦刚开小店的样子", "s"), ("后来谁最早来给店里添了热闹", "o")]),
        ("萌友圈越来越热闹后，哪样更让你想回店？", "FEED CNY FURN",
         [("看上一关的朋友又发了什么", "o"), ("店里解锁了新的摆设", "b")]),
        ("你更记得白乐美走秀时哪点？", "CAT ALL AWARDS",
         [("镜头一闪，出现她的照片", "a"), ("看到她从店员走到了台前", "s")]),
    ]),
    ("哪种满足最明显", "从表现反馈、判定与补完正轨中回忆玩家动机。", [
        ("第一次把几个节拍拍成连着的 Perfect，你当时喜欢什么？", "HOW CNSET ALL",
         [("听一声就知道该按哪拍了", "p"), ("看见连续几个 Perfect 跳出来", "k")]),
        ("打一首加急之后，哪件事更有意思？", "ALL CNSET",
         [("原来旧关卡能把节奏改成那样", "i"), ("终于把之前老漏的地方按过了", "t")]),
        ("第一次读完关卡前的手绘小漫画，你更期待哪一部分？", "HOW LAUNCH STORE",
         [("进关后还能看到角色怎么演这件事", "s"), ("马上听这次的动作怎么配音乐", "a")]),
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
            'interpretation_boundary': "Steam 正式本体的 35 首、五章、教学/标准/加急、装饰与萌友圈。只用现有常规场景，制作组已撤下的万圣节布置和计划中的关卡编辑器均不作为可访问体验。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.rhythm-animal-cafe", "动物城咖啡店", ["steam-3859210"],
    "Salt Game Studio 开发、XD 发行的《动物城咖啡店》Rhythm Animal Café，Steam 商店 2026-10-12、官方北京时间 10-13 正式开放，Windows 公版 26449807，含 11 月 6 日更新。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("小游戏按实况的简中关卡名。加急、高分及后段角色的题位同时留有早期常规玩法可换。",
           "玩家选择的是如何游玩或读剧情，未声称评分会锁主线或失误会强制重开。",),
)]
