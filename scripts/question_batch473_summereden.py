from question_authoring import SIGNALS, pack


PREFIX = "SUMMER473"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "SoraPrayer 简中游戏说明与角色介绍", "https://store.steampowered.com/app/2698190/Trajectory_of_summer_flower_II/?l=schinese", "official_store", "正式 Windows 续作、棠下村十年后、马家五口、就学、家务和角色关系。", "限定本作普通日常、故事主题与公开截图。"),
    reference("version", "Steam 公共发行记录", "https://steamdb.info/app/2698190/depots/", "community_reference", "已发行 Windows 与公开分支。", "不使用独立前作、后来短篇或预览。"),
    reference("world", "SoraPrayer 本作专题", "https://sorapray.com/product/natsuhana_no_kiseki2", "official_documentation", "本作身份、村落美术、人物名含林家俊、主题曲。", "仅取已公开的日常剧情与美术。"),
    reference("start", "官方游戏画面：淡色开场", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_a8297697395a67ea91b6339d1a3212caac43f513.1920x1080.jpg", "official_documentation", "以未具名人物、淡色画面、对白与阅读按钮开场。", "不提前指认剪影。"),
    reference("yuan", "官方游戏画面：院里谈话", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_6af9961288faae1587ef66df1b241f91356c01a4.1920x1080.jpg", "official_documentation", "朱倩茵在屋檐下问晓东上学的事。", "阅读节奏可以自行选择。"),
    reference("rain", "官方游戏画面：雨中打伞", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_32e51e45cb7060c0bd54a0c8ec04be27e8bdda77.1920x1080.jpg", "official_documentation", "马敏怡撑伞提出条件，底栏有 SAVE、LOAD、SKIP、AUTO、LOG、CONFIG。", "不判断条件的具体内容。"),
    reference("group", "官方游戏画面：三人同框", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_12b94e8cb60d6592130bc2405a5e6218ffc595bc.1920x1080.jpg", "official_documentation", "马家客厅，朱倩茵和两姐妹同框，晓东的旁白点出紧张。", "只对照实际表情、距离和读屏。"),
    reference("school", "官方游戏画面：教室里的冯国坚", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_e3355104ee187c2e60123f414c1aa3039bbe36b9.1920x1080.jpg", "official_documentation", "冯国坚在教室和主人公说话，及底栏阅读功能。", "不使用对白中的打架安排。"),
    reference("fields", "官方游戏画面：水边村道", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_e4217ac85b9b01e5f2e4de6d753fbd32ae04f969.1920x1080.jpg", "official_documentation", "水边、玉米地及村道在白日场景出现。", "玩家看背景和对白，不能自由移动。"),
    reference("visit", "官方游戏画面：林家俊与马敏怡同框", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_75091c4ce43f02aa551936f98df38bec5d05e4f0.1920x1080.jpg", "official_documentation", "林家俊在带壁炉的室内和马敏怡同框。", "不补写未展示的互动。"),
    reference("dad", "官方游戏画面：马庆晨在客厅", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_6cdc620c28cb18df567844c335cdd144944f55c1.1920x1080.jpg", "official_documentation", "马庆晨在马家客厅强调自己的意见。", "仅取故事叙述、读档和对白，不细述伤害。"),
    reference("lesson", "官方游戏画面：朱倩茵拿笔写字", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_cc1aeadd9b0923032ef7c59f8cfbf165564aea15.1920x1080.jpg", "official_documentation", "朱倩茵桌前拿笔，对晓东讲解的评价；可见读档按钮。", "是阅读章节中的片段。"),
    reference("hat", "官方游戏画面：草帽与水边", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_ec861b46aabfc5910914553f8d7cb808a14730c8.1920x1080.jpg", "official_documentation", "白天村外、戴草帽的敏怡与较长的晓东旁白。", "只取田野视觉和人物随想。"),
    reference("dusk", "官方游戏画面：雯慧在夕阳下", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_53db718c00a8d66a541fef66c1f84d9af421bbcc.1920x1080.jpg", "official_documentation", "马雯慧在暮色中说起想去外面看看的想法。", "不把这句对白当成游戏内立即可选的分支。"),
    reference("money", "官方游戏画面：雯慧在家说话", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2698190/ss_b9a5da397a2db07adc16c0a1e4c2d1b2719acd22.1920x1080.jpg", "official_documentation", "穿便服的雯慧在明亮马家客厅注意到晓东的神色。", "不把这张画面的对白当成借钱场景。"),
]


SLOTS = [
    ("棠下开场的步调", "在具体画面中区分想快些入戏或留意氛围。", [
        ("淡色开场只听见一位没报姓名的女子。你怎么往下读？", "start",
         [("先停一下，看看她的剪影", "a"), ("继续读，等后面交代她是谁", "s")]),
        ("朱倩茵在屋檐下问晓东上学的事。你会怎么过这段？", "yuan",
         [("逐句听她怎么问", "r"), ("开自动，让这段日常顺着走", "h")]),
        ("晓东在村里走到水渠旁。你会怎么读这一幕？", "fields",
         [("先看看水渠和田", "w"), ("先读眼前人的话", "o")]),
    ]),
    ("马家旧事的线索", "在父亲的话和家人同框时选择回看或继续。", [
        ("马庆晨在客厅把话说重了。你没听全前一句，会怎么做？", "dad",
         [("翻对白记录弄清他在说什么", "p"), ("往下看晓东怎么接话", "r")]),
        ("客厅里倩茵和两姐妹都在，晓东说自己很紧张。你先做什么？", "group",
         [("看看三个人各是什么表情", "o"), ("往下读，看看谁先开口", "s")]),
        ("读到马家藏着的旧事，今天只剩几分钟。你会怎么收尾？", "store rain",
         [("先留下本段存档，改天接着看", "y"), ("再读一会，等故事揭开一点", "g")]),
    ]),
    ("晓东的课堂与同学", "在校园情境中区分人物兴趣、快进与背景。", [
        ("冯国坚在教室找上晓东。你上次漏看了几句，这次怎么过？", "school store",
         [("开记录看看他怎么起头", "p"), ("听他把接下来的话讲完", "f")]),
        ("读到冯国坚一开始是为了抄作业才接近晓东。你现在最想追哪段？", "store school",
         [("看看两人后来怎么成朋友的", "o"), ("先看晓东在校里是什么样", "r")]),
        ("林家俊和敏怡在有壁炉的屋里谈话。两人说得很快，你怎么读？", "visit",
         [("关自动，自己逐句看", "t"), ("挨着往下看两人聊到哪", "s")]),
    ]),
    ("家里的对白阅读", "对照实际对白表现，测自己选择的阅读方式。", [
        ("敏怡在雨里撑着伞，话说到一半提了个条件。你怎么往下看？", "rain",
         [("自己按下一句，留心她怎么说", "r"), ("用自动听完整段", "h")]),
        ("倩茵桌前拿着笔，晓东刚给她讲完。你会先留意什么？", "lesson",
         [("看看她说自己懂了没", "o"), ("停一下看桌上那张写过的纸", "a")]),
        ("雯慧在客厅问晓东怎么愁眉苦脸。你没弄清他先前怎么了，怎么办？", "money",
         [("翻记录找之前的话", "p"), ("接着看妹妹怎么把话说开", "s")]),
    ]),
    ("章节存读的取舍", "度量即时推进与标记管理。", [
        ("读到晓东站在棠下村水边，你得离开一会儿。怎么安排？", "fields rain",
         [("留一个存档，下次从田边接着看", "y"), ("先读到这次谈话讲完再停", "g")]),
        ("回读倩茵写字那段时，前面有几行你已经看过。怎么处理？", "lesson",
         [("跳过刚看过的几行", "g"), ("再慢慢读一遍晓东的讲解", "t")]),
        ("想等会再听一次敏怡雨里的条件，但现在也想读下去。你先做什么？", "rain",
         [("存这一幕，再继续看", "c"), ("继续，等需要时再回翻", "f")]),
    ]),
    ("声画的读法", "区分临场节奏、画面细读与线索重看。", [
        ("在夕阳那幕，雯慧说想看看外面。你怎么读她这几句？", "dusk",
         [("跟着配音听，先别翻页", "h"), ("逐句点，留意她说的每个理由", "p")]),
        ("客厅里三个人站在一起。想听清每个人的声音，你会怎么处理自动播放？", "group",
         [("先停自动，等每句听完再点", "t"), ("继续自动，顺着三个人的聊天听", "f")]),
        ("村外戴草帽的敏怡笑了，下面是晓东一长段旁白。你先看哪边？", "hat",
         [("先把整段旁白读完", "r"), ("先看她的表情和田边景色", "a")]),
    ]),
    ("人物线的关注顺序", "让人物与农村题材中的不同兴趣形成具体取舍。", [
        ("晓东出身马家，倩茵却没能去上学。你接着读时，更想弄清什么？", "store yuan",
         [("她自己怎么看待这件事", "o"), ("家里是谁定下规矩的", "p")]),
        ("敏怡常替兄妹缓和矛盾。再碰上马家三人一起说话时，你会留意谁？", "store group",
         [("敏怡什么时候把话接过去", "o"), ("晓东是怎么讲自己的难处", "r")]),
        ("你知道村子在前作十年后还是棠下村。看到林家俊出场时，你先看什么？", "store visit world",
         [("跟着晓东看这次见面", "s"), ("留心林家俊这些年有什么变化", "c")]),
    ]),
    ("遇到没说透的内容", "关注主动回读、短时间暂停与推进。", [
        ("雨中的条件要读下一句才明白，你这时更想怎么办？", "rain",
         [("先猜猜敏怡要什么，再往下读", "i"), ("接着读，听她亲口说清", "f")]),
        ("首回看到独自说话的淡色剪影，你没有听清她那句。你会怎么办？", "start",
         [("点记录把刚才那句看一遍", "p"), ("先不回头，等剧情自己讲明白", "s")]),
        ("晓东在马家客厅犹豫，三个女孩就在对面。你想截在这儿留个印象吗？", "group",
         [("存下这一幕，之后能翻回来", "c"), ("直接往后看这一家怎么聊", "g")]),
    ]),
    ("对家人的印象", "回忆具体人物关系中的分歧点。", [
        ("想起晓东这位马家长子，你记得最牢的是哪一面？", "store dad",
         [("父亲说话时，他看重家规", "r"), ("和倩茵、妹妹们过日常时，他珍惜家人", "o")]),
        ("后来回想倩茵，你先想起哪一幕？", "yuan lesson",
         [("在屋檐下问晓东上学的事", "h"), ("拿起笔，跟着晓东学东西", "b")]),
        ("雯慧给你留下的印象是什么？", "store money dusk",
         [("嘴上不客气，却会察觉哥哥不开心", "o"), ("在夕阳下提起也想看看外面的样子", "w")]),
    ]),
    ("记住的棠下村", "用片段检验视觉、关系和故事压力。", [
        ("你闭上眼想棠下村，先出现哪幅画？", "fields dusk",
         [("白天田边的水渠", "h"), ("雯慧说话时的夕阳", "a")]),
        ("回想那段下雨的场面，你记更久的是哪一部分？", "rain",
         [("伞沿和雨声带来的气氛", "a"), ("敏怡突然开口提条件", "p")]),
        ("马家的同一个客厅，你想起哪种场面更多？", "group dad",
         [("倩茵和姐妹们同时在场", "o"), ("马庆晨进来后气氛一下子变了", "s")]),
    ]),
    ("回想校园与亲友", "用不同早期人物辨别兴趣，不要求通关。", [
        ("记得冯国坚是先因作业接近晓东的。回想他，你更在意什么？", "store school",
         [("他在教室里说话就让人想笑", "h"), ("平时不靠谱，关键时又是朋友", "o")]),
        ("林家俊和敏怡出现在同一间屋里。想起这幕，你在意哪件事？", "visit world",
         [("十年后再见到林家俊", "c"), ("敏怡和他同框时的态度", "r")]),
        ("回想敏怡，你更容易想起她在哪儿？", "store rain hat",
         [("撑着伞，认真跟晓东谈条件", "p"), ("戴着草帽站在水渠旁", "a")]),
    ]),
    ("还想再看的内容", "用实际片段区分故事与可回读的生活细节。", [
        ("如果只挑一幕再读，你会点开哪段？", "start lesson",
         [("开头那位淡色剪影女子的旁白", "p"), ("倩茵坐在桌边写字时的对话", "o")]),
        ("故事又提起村里传下来的旧规矩。哪件事让你读完还在想？", "store dusk",
         [("晓东夹在父亲和家人之间时的选择", "r"), ("雯慧为什么想知道村外什么样", "w")]),
        ("要讲给同样玩过的人听，你最想聊哪段？", "school group",
         [("冯国坚在课堂里那副模样", "h"), ("倩茵和两姐妹都走进客厅的场面", "o")]),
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
            'interpretation_boundary': "选项只问游戏内的阅读选择和对人物、气氛的感受；其余分支和其他作品不计入。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.trajectory-of-summer-flower-2", "夏花的轨迹——That summer of eternal eden", ["steam-2698190"],
    "SoraPrayer 的 Steam Windows 版《夏花的轨迹——That summer of eternal eden》（App 2698190，默认分支 Build 16020820）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("中文题只使用官方简中所示人名、普通日常与家庭线，界面按官方对应截图核对。",
           "开场乡村、家里与课堂均可作替代。仅问可见阅读操作，不虚构对话选项、线索菜单或成就条件。",),
)]
