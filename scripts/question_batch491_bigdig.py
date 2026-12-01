from question_authoring import SIGNALS, pack


PREFIX = "BIGDIG491"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "官方中文 Steam 正式版介绍与画面", "https://store.steampowered.com/app/4304900/_/?l=schinese", "official_store", "Windows、简中、发行日期、海滩湖泊郊区校园、招人、展品和博物馆经营", "不依靠支持者包中装修功能"),
    reference("LIVE", "开发者发行公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846651706690372", "official_documentation", "正式版、买断、支持包及其装饰角色范围", "不用付费功能"),
    reference("PATCH11", "1.1 开发者正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114029255", "official_documentation", "游戏各章、博物馆镜头保存、地图与研究树、游客小任务、化石部件", "不复现其修复或历史问题"),
    reference("PATCH13", "开发者 1.3 后程研究更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114037755", "official_documentation", "末段工人、铲子、游客、挖掘机研究互相可选", "不使用配平数值"),
    reference("PATCH15", "1.5 水晶球与游戏选项", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1848664643349988", "official_documentation", "结局选择、通关回放、博物馆访客小任务、闪亮藏品、博物馆镜头和粒子开关", "不把通关特征加到初期条件"),
    reference("PUBLISHER", "中文发行方全版本上线说明", "https://www.gamersky.com/news/202610/2231174.shtml", "official_documentation", "市长、公路地图区、博物馆与团队的正式功能", "不以早期试玩媒体报道的免费标记代替正式购入状态"),
    reference("PLAY", "中文正式游戏体验与实际馆藏回路", "https://www.taptap.cn/moment/863756815039467090?group_id=2150", "firsthand_gameplay", "手动挖掘、文物重复、展品等级、研究点和四片地区", "保留实测证实的普通道具和界面"),
    reference("BUILD", "Steam 公开 Windows 分支", "https://steamdb.info/app/4304900/depots/", "community_reference", "默认当前 Build 26508359", "不从数字推断玩法"),
]


SLOTS = [
    ("先在这一格开工", "前期游戏地图、点击及店内开门", [
        ("市长让你在海滩先动工。眼前有几处都能点，你会怎么起步？", "STORE LIVE",
         [("沿着眼前这块接着点", "q"), ("挑几处看着不一样的地方试", "w")]),
        ("游戏给了第一件能进馆的东西。你会先做什么？", "STORE PUBLISHER",
         [("先进馆把它陈列出来", "g"), ("在附近再找一样再回去", "c")]),
        ("海滩上能继续点，博物馆也开着。你更愿意把这一段时间放在哪？", "STORE PLAY",
         [("留在场上，多找几件藏品", "c"), ("回馆看看第一批游客", "o")]),
    ]),
    ("馆里添哪样", "普通藏品、展台和不同来源", [
        ("展品位置还少，手里一件是网球，另一件你也喜欢。哪件先摆？", "STORE PLAY",
         [("先摆网球，喜欢这种普通东西变文物", "i"), ("挑一件自己想多看几眼的", "a")]),
        ("新区域刚有第一件藏品，以前的展品也能继续提升。你先做哪件？", "STORE PLAY",
         [("给新东西占个展位", "c"), ("把在展的东西提高一档", "g")]),
        ("博物馆一间新房能开了，你也有想补的藏品。先走哪条？", "STORE PUBLISHER",
         [("先把新展厅开出来", "b"), ("回地图把想要的那件找出来", "c")]),
    ]),
    ("升级前手里那点钱", "画面内优先馆或游戏工具", [
        ("头一笔门票钱够花一次。先投到小铲子那边，还是让博物馆多些收入？", "STORE PUBLISHER PLAY",
         [("升级在场上用的小铲子", "f"), ("投回馆里，先让门票多一点", "y")]),
        ("骨头样的研究点够开一个格子。你会先点哪个方向？", "PLAY PATCH13",
         [("先点让自己挖起来更快的", "f"), ("先点让博物馆多接客的", "y")]),
        ("研究树刚开眼前这一段，可以看几条路线。你先做什么？", "PATCH11 PUBLISHER",
         [("点马上能负担的升级", "g"), ("看看接下来想走向哪一支", "y")]),
    ]),
    ("工人来的时候", "自己做、请小队或解两种游戏工具", [
        ("队里能招到第一个小帮手，自己的铲子也还能升。你先把资源花在哪？", "STORE PUBLISHER",
         [("招个帮手一起挖", "o"), ("先把手里的小铲子升级", "t")]),
        ("场上已有工人在挖。你还会特别想做什么？", "STORE PUBLISHER",
         [("自己也留在这儿看他们挖出什么", "h"), ("先回馆，把新进的东西摆上", "b")]),
        ("可以买挖掘机或继续升级工人。今天先动哪一块？", "STORE PATCH13",
         [("解出新设备看看玩法", "i"), ("给已有的小队再加一点效率", "y")]),
    ]),
    ("同一片先挖到哪", "开放地区、重复件和套组", [
        ("地图上又能去一处，旧地还剩几件东西。你打算先去哪儿？", "STORE PUBLISHER",
         [("去刚开放那片换换景", "w"), ("把旧地方还有的东西找齐", "c")]),
        ("离开海滩前还会挖到重复展品。还剩一点时间，你怎么用？", "PLAY STORE",
         [("继续找，给旧展品加一档", "g"), ("开地图去看下一处", "w")]),
        ("馆里一个多件套差一块，你也能去试新区域。你当下先选哪边？", "PATCH11 STORE",
         [("去找剩下那一块", "c"), ("继续向新区域推", "w")]),
    ]),
    ("看看游客想要什么", "交流和门票的游戏选择", [
        ("馆里头一波游客来了。你先关注他们走到哪儿，还是收到了多少门票？", "STORE PLAY",
         [("看他们在什么展品前停", "o"), ("看门票钱能不能再升一项", "y")]),
        ("碰到一个带任务气泡的参观者，手里也有钱想给研究树。先忙什么？", "PATCH15 PATCH11",
         [("先看看游客想去哪里", "o"), ("先点开研究树花钱", "y")]),
        ("游客多起来以后，你想先处理什么？", "STORE PATCH15",
         [("拉远博物馆镜头，看看全馆", "a"), ("留在常看的展区检查现有陈列", "b")]),
    ]),
    ("找到新的节奏", "游戏设置和重复开掘", [
        ("铲土特效可以关掉，馆里还没碰到新游客。你会怎样玩下一段？", "PATCH15 STORE",
         [("保留特效，看每格动静", "f"), ("关掉粒子，顺着地图往下走", "q")]),
        ("开新区域时你能直接走向目标地，也能先翻地图。你通常怎么选？", "STORE PATCH11",
         [("开地图看看路修到哪了", "y"), ("去眼下能挖的地方试一下", "f")]),
        ("你习惯先在哪里看这局发展到哪了？", "STORE PATCH11",
         [("看馆里展台填上了多少", "c"), ("翻回研究树看下一档还能开什么", "g")]),
    ]),
    ("留下自己做的决定", "市长、终局和可重看过程", [
        ("市长开场说要把路贯过去，你知道眼下要去海滩。你会怎么接这段？", "LIVE STORE PUBLISHER",
         [("听完市长的计划再动手", "s"), ("先去看地图里真能去哪里", "w")]),
        ("通关后，馆里有水晶球能回看剧情。你先点什么？", "PATCH15",
         [("看看当时没选的那个结局", "p"), ("看一段自己玩时印象深的过场", "s")]),
        ("动工路上又碰到一个当地居民，你也能继续找藏品。你会先做什么？", "STORE PUBLISHER",
         [("停下来听听居民怎么说", "s"), ("先挖完眼前找的东西", "q")]),
    ]),
    ("第一次摆出来", "回顾第一批藏品和开馆", [
        ("第一次能把小东西摆进博物馆，你更记得哪一步？", "STORE PLAY",
         [("普通东西也成了展品", "i"), ("空展台终于有东西了", "g")]),
        ("挖过一阵时，你会跟人先说什么？", "STORE PUBLISHER",
         [("有的文物其实是寻常物件", "s"), ("地图往前开了好几处", "w")]),
        ("想起第一批游客进来，你更在意哪种感觉？", "STORE PLAY",
         [("总算有人来看看我的东西", "o"), ("门票的钱马上又能用回去", "y")]),
    ]),
    ("路往前伸的时候", "回顾画风和剧情穿插", [
        ("海滩走到后来的地区，你更容易记住什么？", "STORE PUBLISHER",
         [("场景换了以后长什么样", "a"), ("各地会蹦出来哪些不一样的文物", "c")]),
        ("想起市长在过场里谈那条路，哪边最让你接着玩？", "LIVE STORE",
         [("想听这套修路说辞如何往下圆", "s"), ("想看地图这条路通到哪", "w")]),
        ("郊区或学校地里又出来意想不到的东西。你对什么记得更牢？", "STORE PUBLISHER",
         [("这些怪东西和地点摆在一起", "i"), ("终于把自己的馆藏又添一件", "c")]),
    ]),
    ("看着进度长出来", "回顾工具、工人和升级面板", [
        ("从一把小铲子玩起来，哪个变化最实在？", "STORE PUBLISHER",
         [("点同样一块，节奏明显快了", "f"), ("工人也开始在旁边帮忙", "o")]),
        ("研究树亮起新格子以后，你最常做什么？", "PATCH11 PLAY",
         [("看看能不能串到更想要的一格", "y"), ("回场上试试这个升级有什么变化", "t")]),
        ("博物馆偶尔得到一件闪亮版。你对这种额外收获最在意什么？", "PATCH15",
         [("摆进馆就能看出和普通版不同", "a"), ("收藏进度又多了一个版本", "c")]),
    ]),
    ("离开游戏前的画面", "以一件具体游戏东西来回顾", [
        ("给别人看自己的存档时，你想先选哪页？", "STORE PATCH11",
         [("开博物馆，看看都挖到了啥", "c"), ("开地图，看看路已经到哪儿", "w")]),
        ("第一间展馆开始有点像样时，什么最容易多看一会儿？", "STORE PLAY",
         [("游客和展台在一个画面里", "a"), ("数数还有几个空位置没填", "q")]),
        ("听说能回看另一个结局时，你哪点最有感觉？", "PATCH15",
         [("想看看当初那票的不同结果", "p"), ("更想重温自己实际选出来的收尾", "s")]),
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
            'interpretation_boundary': "只用 2026-10-19 正式本体及已实装的免费更动，不拿先前试玩存档、支持者包中的 Adrien 与其装饰、开发路线图作本体条件。采集、换展品、地图、市长与游客均为动画游戏内容。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.big-dig", "考古致富：挖出个博物馆", ["steam-4304900"],
    "Steam App 4304900 为 Dan Schumacher、Hjalte Tagmose 和 Bird Gang 等发行的 BIG DIG 商业原生 Windows 单人版，官方简中《考古致富:挖出个博物馆》，本库按中文标点显示。发行 2026-10-19，核免费本体 1.5 更新与 Steam 默认 Build 26508359（2026-11-07）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("博物馆回放和通关后的收集对话对应 1.5，上游 1.3 已重做后期研究树，题面去掉精确倍数。",
           "涉及水晶球和结局的题位保留初期开场和基础界面替换。",),
)]
