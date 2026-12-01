from question_authoring import SIGNALS, pack


PREFIX = "DAISTRASH"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Square Enix Steam 简体中文正式本体", "https://store.steampowered.com/app/1895810/?l=schinese", "official_store", "迪尔穆林岛、达伊和哈德拉、牵绊记忆、记忆神殿、豪华服装商品区分。", "Windows 正式本体"),
    reference("DEV", "Square Enix 的五个核心玩法", "https://www.square-enix-games.com/en_US/news/5-things-about-infinity-strash-dragon-quest-the-adventure-of-dai", "official_documentation", "故事、波普、玛姆、修凯尔、记录角色记忆、神殿增益及带奖励返回，通关后挑战。", "正式同版核心规则"),
    reference("HUB", "Square Enix 原生 PC 专页", "https://www.jp.square-enix.com/pcgamehub/title/dqdai-is/", "official_documentation", "PC 发布、少年的故事、原著漫画记忆、记忆神殿房间。", "Windows 通常版"),
    reference("VIDEO", "Square Enix 官方 Steam 玩法预告及说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5480373588785600316", "official_documentation", "阿邦弟子、故事与神殿、牵绊记忆装备、初始角色类型与模式应用。", "Steam 正式玩法说明"),
    reference("MANUAL", "Square Enix 发售后攻略节目", "https://www.jp.square-enix.com/presents/info/20231019003753.html", "official_documentation", "挑战模式继续接触本作不同军团及首领。", "通关后本体挑战"),
    reference("ACH", "Steam 本体简体中文成就", "https://steamcommunity.com/achievements/1895810?l=schinese", "official_documentation", "主线 1–7 章、自由任务、记忆琥珀、奖励任务、宝箱、地下 12 层决意房间、牵绊记忆最大级、挑战模式。", "Windows Steam 正式本体"),
    reference("TERMS", "发行商提供简中同作内容说明", "https://www.playstation.com/zh-hans-hk/games/infinity-strash-dragon-quest-the-adventure-of-dai/", "official_documentation", "牵绊记忆还原漫画、材料升级，以及神殿随机房、可选择增益和撤回。", "仅取 PC 已核同版玩法与中文称呼"),
    reference("BUILD", "Steam Windows 本体公开构建", "https://steamdb.info/app/1895810/depots/", "community_reference", "公开构建 12283352 及本体和服装 DLC 分列。", "Steam Windows 正式分支"),
]


SLOTS = [
    ("从迪尔穆林岛出发", "开头剧情动作与在岛上的具体人物和气氛。", [
        ("达伊还在迪尔穆林岛时，你最想先知道什么？", "STORE HUB",
         [("和他一起生活的怪物是什么性格", "r"), ("这座岛以后会把故事带向哪里", "s")]),
        ("看达伊和恩师的故事，你会在意哪件事？", "STORE DEV",
         [("阿邦给达伊留下了什么", "r"), ("达伊接下来会怎么用学来的本领", "g")]),
        ("哈德拉复活，岛上的日子一下变了。你接着想看哪边？", "STORE HUB",
         [("达伊怎么从岛上走出去", "q"), ("以前的平静究竟还能剩多少", "s")]),
    ]),
    ("主线速度和自由任务", "剧情和自由任务并行；挑战明确在通关后。", [
        ("故事下一章开了，也还有自由任务。先做哪边？", "ACH STORE",
         [("接着读达伊和伙伴的故事", "s"), ("先清一项可做的自由任务", "q")]),
        ("第 1 章刚完，你想立刻接第 2 章吗？", "ACH STORE",
         [("想，看看新的伙伴怎么出现", "r"), ("先在能玩的任务里把操作弄熟", "t")]),
        ("挑战模式开放后，你会从哪个目标开始？", "DEV MANUAL ACH",
         [("从第一个军团做起，慢慢往下打", "k"), ("先玩自己最想重试的已开放关", "t")]),
    ]),
    ("阿邦弟子和各自选择", "全员可玩且类型不同，默认仅在解锁后。", [
        ("达伊和波普都能出场时，你先试谁？", "DEV VIDEO",
         [("达伊，先把最初用顺的角色练好", "t"), ("波普，想看看咒文玩起来有什么不同", "i")]),
        ("玛姆加入后，你更想怎么安排她？", "DEV VIDEO",
         [("给她试合用的记忆，看看怎么发挥", "b"), ("先按她本来的方式玩一场", "r")]),
        ("修凯尔可用以后，你会马上试吗？", "DEV VIDEO",
         [("想走一场，看看他跟达伊差多少", "i"), ("接着用这几场一直顺手的达伊", "t")]),
    ]),
    ("牵绊记忆怎么用", "道具装备、漫画和总结，均不依赖额外服装或特典。", [
        ("新拿一份牵绊记忆，你会先看哪边？", "STORE DEV",
         [("先看漫画画的是谁", "s"), ("先看装备它会加到哪项", "b")]),
        ("能给伙伴换个记忆，但旧的已经很好用。换吗？", "STORE TERMS",
         [("换，想看看能不能有另一种搭法", "i"), ("先用回原来那份熟悉的", "t")]),
        ("牵绊记忆升级材料有限，先给谁？", "ACH TERMS",
         [("给上场最多那人的常用记忆", "b"), ("给还没升起来的伙伴补进度", "g")]),
    ]),
    ("神殿进不进和房间怎么选", "早期开放后方可出现，第一题不要求打深层。", [
        ("刚开记忆神殿，主线也能接着走。你先去哪？", "DEV STORE",
         [("先进神殿，看看这一趟能拿什么", "w"), ("先把达伊现在这段故事走完", "s")]),
        ("神殿两扇门前能选效果，你先看哪种？", "TERMS DEV",
         [("找立刻能帮下一间的增益", "y"), ("挑没拿过的，看看能长成什么", "i")]),
        ("故事里过了一个小关，你更愿意回去补什么？", "ACH STORE",
         [("找一项没做的自由任务", "q"), ("整理这一段找到的牵绊记忆", "c")]),
    ]),
    ("决意房间要不要下去", "选择退出和继续是实际机制，浅层或普通剧情可答。", [
        ("神殿提示可以收手，你会带奖励回去吗？", "DEV TERMS",
         [("回去，留住已经拿到的东西", "y"), ("接着下去，看看再一层发什么", "w")]),
        ("进入新一轮神殿，你给自己定什么目标？", "STORE DEV",
         [("把想找的奖励带回来就行", "c"), ("今天想走得比上回再深一点", "k")]),
        ("假如还没到过决意房间，这晚你会先做什么？", "STORE ACH",
         [("推一小段主线看新剧情", "s"), ("把已有的自由任务整理掉一项", "q")]),
    ]),
    ("用有限资源应对进度", "官方核记忆琥珀和强化，早期关联实际资源。", [
        ("刚攒到一批记忆琥珀，想优先投在哪儿？", "ACH TERMS",
         [("当前一直上场那人的记忆", "b"), ("保留些，等拿到想搭的新记忆", "y")]),
        ("打完一小节后没拿到想找的记忆，你准备怎么办？", "STORE DEV",
         [("另外一轮神殿再试试看", "c"), ("先用现有记忆继续故事", "q")]),
        ("目前能强化的记忆里，有我喜欢的漫画一幕。怎么选？", "STORE TERMS",
         [("就强化这份，想让它常带在身上", "r"), ("先升眼下对队伍变化更大的那份", "y")]),
    ]),
    ("练顺手还是打开新章", "题设为切换目标和操作节奏，由官方实录/成就支持。", [
        ("做到第一次精准防御，你会专门练下去吗？", "ACH DEV",
         [("会，还想稳定地做出来", "t"), ("先按现在的节奏往下一章走", "q")]),
        ("故事和挑战都玩过，想回来玩十分钟。怎么选？", "DEV MANUAL",
         [("开挑战，重试还没做顺的关", "k"), ("补一个故事自由任务就收", "q")]),
        ("进神殿前换人和换记忆都能做，你先改哪个？", "TERMS VIDEO",
         [("先决定这次用哪位伙伴", "r"), ("先把手里的记忆组合好", "y")]),
    ]),
    ("回想角色和开头", "早期故事可答，中后期辅助可选。", [
        ("回想迪尔穆林岛，你更记得什么？", "STORE HUB",
         [("达伊跟怪物们相处时的样子", "r"), ("平静的地方突然遇到麻烦", "s")]),
        ("波普和达伊轮流上手后，什么印象最深？", "DEV VIDEO",
         [("咒文和达伊用起来不在一个节奏", "i"), ("同一段故事能跟着不同伙伴玩", "r")]),
        ("达伊想成为勇者，什么让你愿意看他接着走？", "STORE",
         [("阿邦留下的约定还没走完", "s"), ("这一路认识的伙伴让我想跟着走", "o")]),
    ]),
    ("回想记忆材料和画格", "漫画、属性和强化成长各自侧重。", [
        ("把一份牵绊记忆装上后，你更在意哪点？", "STORE TERMS",
         [("那一格原作漫画重新出现", "a"), ("装备改变了常用角色的表现", "b")]),
        ("自己把记忆升起来时，最想看哪个变化？", "ACH TERMS",
         [("常用伙伴的能力终于接近想要的样子", "g"), ("记忆里熟悉的漫画场景一直陪着我", "s")]),
        ("第一次拿到画着旧场景的牵绊记忆，为什么想再找？", "STORE DEV",
         [("想看看还有哪些原作的画面", "c"), ("想弄清哪些能配成新的角色搭法", "b")]),
    ]),
    ("回想为什么愿意重进神殿", "即便没到深层也有初次选择。", [
        ("在神殿的门前停下来，你最享受哪一下？", "DEV TERMS",
         [("估一估还能不能再走下去", "y"), ("发现下一层有没见过的东西", "w")]),
        ("开到宝箱时，最让你愿意继续的奖励是什么？", "ACH DEV",
         [("有可以带出去强化伙伴的东西", "g"), ("奖励没见过，想收下看看", "c")]),
        ("刚结束故事第 1 章，你为什么想再玩？", "ACH STORE",
         [("想看下一段会见到哪个新伙伴", "r"), ("想把达伊刚学会的操作多试几次", "t")]),
    ]),
    ("回想这部改编", "初章、后期鬼岩城和挑战三分。", [
        ("只从首章挑一段，你会给朋友看什么？", "ACH STORE",
         [("达伊离开原本的生活，开始冒险", "s"), ("他第一次能由玩家操控的那段", "f")]),
        ("想起鬼岩城那章，你更想留住哪种体验？", "ACH DEV",
         [("伙伴们一路走到这儿的故事", "s"), ("前面练的角色搭法终于派上用处", "b")]),
        ("第一次打完挑战的一小章，你还愿意玩是为什么？", "ACH MANUAL",
         [("觉得自己比故事模式那会儿顺手", "g"), ("想把下一章挑战也补上", "k")]),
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
            'interpretation_boundary': "题包使用七章故事、可解锁记忆神殿和挑战模式；不要求数字豪华版或先购服装。仅游戏内虚构装备、界面和故事。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.infinity-strash-dragon-quest-dai", "无限神速斩 勇者斗恶龙 达伊的大冒险", ["steam-1895810"],
    "Square Enix 原生 Windows Steam 正式通常版 app 1895810，商店简体中文，公开构建 12283352。Steam 界面发行日会随地区而异。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("队友限定达伊、波普、玛姆、修凯尔在适用情境已加入。",
           "用决意房间、记忆琥珀、牵绊记忆与故事自由任务突出改编本体。",
           "每槽把后期挑战、较深神殿层和早期故事或基础菜单搭配。",),
)]
