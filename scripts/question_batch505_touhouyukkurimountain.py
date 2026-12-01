from question_authoring import SIGNALS, pack


PREFIX = "MOUNTAIN505"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中正式商品与操作画面", "https://store.steampowered.com/app/4459820/Touhou_Yukkuri_Mountain/?l=schinese", "official_store", "Windows 发行、3D 容器、溢出结算、得分、点数商店、最大尺寸、排行榜、本地多人", "更新后的范围另查 BeXide"),
    reference("LIVE", "BeXide 正式发布公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1833968530886841", "official_documentation", "正式单人与最多四人、语音、堆叠、单购原声另立", "以正式 Windows 为限"),
    reference("ROSTER", "BeXide 2.0.0 实装更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1838407329255440", "official_documentation", "新形象、进化顺序的存取、自带推荐组合、单人中文解说字幕", "仅已拥有角色才能显示含它的推荐"),
    reference("FIX", "BeXide 2.0.1 实装更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1838407329268565", "official_documentation", "最新公开 2.0.1 的自定义页修正", "不把个别设备故障当题"),
    reference("CPU", "BeXide 1.2.0 对战更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835236783556475", "official_documentation", "电脑对手、支持震动手柄的换回合提示", "配字幕取 2.0 的实际公告"),
    reference("ONEBOWL", "BeXide 日文正式更新专题", "https://bexide.co.jp/archives/31844", "official_documentation", "多人共享一只容器的轮流模式、同屏/远程同乐、设定和台词", "不当随机线上匹配"),
    reference("PLAY", "中文玩家实玩内容与截图", "https://store.steampowered.com/app/4459820/Touhou_Yukkuri_Mountain/?curator_clanid=45519015&l=schinese", "firsthand_gameplay", "方向可改角度、容器旋转、遮挡、轮替和多种排行榜", "上线有更多选项，不采用早期收集数"),
    reference("BUILD", "Steam Windows 正式分支", "https://steamdb.info/app/4459820/depots/", "community_reference", "公开 Build 24310799", "不认为 Mac 为 Windows 的另作"),
]


SLOTS = [
    ("第一颗落在什么地方", "前期真实投放动作", [
        ("碗里刚有一颗油库里，新来的正好同款。你准备投到哪里？", "STORE PLAY",
         [("找角度让它们现在就碰上", "p"), ("先放在还空着的一边", "y")]),
        ("刚开局，碗底空得很。第一个你一般怎么放？", "STORE PLAY",
         [("放中间看看怎么滚", "i"), ("先靠一侧，留住另一边空间", "y")]),
        ("下一颗大小跟前面不一样。你怎么选放的位置？", "STORE PLAY",
         [("先找宽一点的空隙", "q"), ("沿着已摆好的小半边接着放", "b")]),
    ]),
    ("转一转再下手", "确切的碗旋转和斜着看", [
        ("碗里那一对被挡住了一点。你现在怎么投？", "PLAY STORE",
         [("先转动容器，看清这对在哪", "p"), ("从看得清的一侧试一次", "f")]),
        ("瞄准线对上两个都能投的角度。你先看什么？", "PLAY STORE",
         [("紧挨着同款的那个落点", "b"), ("不会把边上堆得太高的落点", "y")]),
        ("投过一颗后，油库里还在碗里滚。你会往下怎么接？", "STORE PLAY",
         [("先等它停下来再瞄", "t"), ("先转碗看另一个方向有没有空", "w")]),
    ]),
    ("碗边快满了", "快溢出时普通玩家的操作", [
        ("碗口边的油库里快挤出去，里侧还有个低处。你把下一颗往哪儿放？", "STORE PLAY",
         [("先落到里面还低的位置", "y"), ("试着让边上的两颗滚到一起", "i")]),
        ("一边快堆满，另一边还有个可能连成的空档。你先决定什么？", "STORE PLAY",
         [("留空间，先不去挤高的那边", "q"), ("试试接一下有可能合起来的", "b")]),
        ("碗里有顶到边的地方。出手前你想再花几秒看哪里？", "STORE PLAY",
         [("看另一侧还有没有空位", "w"), ("看大颗旁边有没有可以合的同款", "p")]),
    ]),
    ("合并跳了几次", "想继续连锁还是先整理", [
        ("刚合成一个更大的油库里。你下一步更想怎么投？", "STORE LIVE",
         [("沿这边继续，看能不能接连锁", "b"), ("给另一边留一点空间", "y")]),
        ("上一投出了一次连锁，东西都挪了位置。你先看哪儿？", "STORE PLAY",
         [("看原来那几颗滚到哪里了", "p"), ("看看分数一口气加了多少", "f")]),
        ("眼前有一对能立刻碰上，另一侧有空等之后再连。你选哪个？", "STORE PLAY",
         [("先把能合的合出来", "q"), ("留着做后续的组合", "b")]),
    ]),
    ("这组最后出现谁", "实际自定义进化组与装配选择", [
        ("可以把最喜欢的一位设成最大尺寸。你这次怎么排？", "STORE ROSTER",
         [("让自己最喜欢的角色当最后一个", "o"), ("换一套自己更好辨认的顺序", "y")]),
        ("已有一条能用的进化顺序。新的一局你还打算调吗？", "STORE ROSTER",
         [("保留原来的熟悉顺序", "t"), ("换几个角色的位置再开始", "i")]),
        ("2.0 能保存顺序和载入常用组合。要再开一局时你怎么用？", "ROSTER ONEBOWL",
         [("存一套以后还想重复的", "y"), ("这次临时配，看完就换", "i")]),
    ]),
    ("游戏点数存还是花", "真实商店与收藏的可见取舍", [
        ("这局赚到一些游戏点数，够选一位新油库里。你会怎么选？", "STORE ROSTER",
         [("挑最喜欢的东方角色", "o"), ("挑跟现在差别很大、想看合成的", "i")]),
        ("在商店看上一个新面孔，点数还可以再攒。你怎么处理？", "STORE ROSTER",
         [("这次直接收进山里", "c"), ("攒着等另一位更想要的", "y")]),
        ("买了一个新的油库里后，能立刻改进化顺序。你先做什么？", "STORE ROSTER",
         [("把它排进下一局看看", "b"), ("先保留旧组合，留到以后再试", "t")]),
    ]),
    ("一局合到哪算顺", "单人目标、榜单与真实回合", [
        ("单人开局时，今天你会给自己定什么小目标？", "STORE LIVE",
         [("看看能堆出第一个大个头", "g"), ("试试把过去的分数往上推", "k")]),
        ("上一局溢出来了。你下一步最想干嘛？", "STORE PLAY",
         [("接着开，试刚才没摆顺的地方", "t"), ("先翻排行榜，看看自己在哪儿", "y")]),
        ("现在能查排行榜了。开始另一局前你先做什么？", "STORE PLAY",
         [("看自己最近的成绩", "k"), ("直接开下一局，把盘面再练顺", "t")]),
    ]),
    ("自己练还是轮流", "本体单人、电脑与同屏共享碗", [
        ("2.0 版单人能看灵梦和魔理沙的中文解说字幕。你这局想怎么读这块？", "ROSTER LIVE",
         [("留心她俩说了些什么", "s"), ("先盯容器和下一颗的位置", "q")]),
        ("本地对战有电脑对手，也能开通常的单人。你想怎么练？", "CPU ONEBOWL",
         [("跟电脑轮流练自己的回合", "t"), ("按自己节奏开单人局", "h")]),
        ("和朋友轮流往同一只碗里放，轮到自己时你先看哪边？", "ONEBOWL PLAY",
         [("看上一个人留下的那片", "o"), ("按我自己喜欢的角度投", "r")]),
    ]),
    ("看着小的变大的时候", "回顾第一次合并与有趣画面", [
        ("头一次让两颗同款在碗里碰上，你记得哪点？", "STORE LIVE",
         [("变成另一位时它长的样子", "a"), ("一个落点刚好合上的感觉", "p")]),
        ("第一次看到连锁，你更容易记住什么？", "STORE PLAY",
         [("几颗接着弹起和变大的样子", "a"), ("一串加分马上出现在这局", "f")]),
        ("第一次差点从碗边滚出来，什么感觉更明显？", "STORE PLAY",
         [("还想再看一次它会往哪边滚", "p"), ("这局走到这儿挺紧张", "k")]),
    ]),
    ("每次还能换一批脸", "回顾收集、组合及最大", [
        ("当你第一次换进化顺序时，比较记得什么？", "STORE ROSTER",
         [("偏爱的人能当最大的那一颗", "o"), ("自己选的顺序真的挨个出现在碗里", "b")]),
        ("用游戏点数换了一个新面孔。你更高兴的是哪点？", "STORE ROSTER",
         [("终于把本来想要的角色收进来了", "c"), ("这次还能试一套没玩过的排列", "i")]),
        ("保存过的进化组合里，你会最常回去看哪种？", "ROSTER",
         [("手里特别顺的一套", "t"), ("放了很多喜欢人物的一组", "o")]),
    ]),
    ("声音配画面", "画面、解说和一样核心体验", [
        ("想起灵梦和魔理沙边说边解说时，哪点让你愿意多来一局？", "STORE LIVE ROSTER",
         [("她俩会刚好聊到摆成了什么", "s"), ("她俩互相搭话时让画面更热闹", "a")]),
        ("快溢出的油库里旁边又滚进来一颗。你更记得什么？", "STORE PLAY",
         [("这一幕的声响和跳动", "a"), ("自己终于看清它能滚到哪", "p")]),
        ("短短几轮之后，游戏最像哪一种体验？", "STORE LIVE",
         [("安静地一个个放也能玩", "h"), ("看喜欢的卡通头变大很有意思", "a")]),
    ]),
    ("回头想起最喜欢一局", "从纯单人到个人进步回顾", [
        ("回顾一局高分时，你觉得哪样更值得记住？", "STORE PLAY",
         [("这次的分数确实比以前更好", "k"), ("关键那几颗是怎样连到一起的", "b")]),
        ("和电脑或朋友共享一只碗之后，你更愿意说哪一幕？", "CPU ONEBOWL",
         [("别人前一投让我接上了", "o"), ("轮到自己时才发现想用的新角度", "i")]),
        ("如果只能挑一段给刚认识本作的人看，你会放哪一段？", "STORE LIVE PLAY",
         [("小颗一路合成最大的那幕", "g"), ("灵梦和魔理沙说话时碗里滚个不停", "a")]),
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
            'interpretation_boundary': "按目前正式 3D 容器合成、点数商店、进化顺序、单人配音字幕、可保存预设、排行榜、同屏与电脑对手。与 Steam 5159730《东方馒馒来花园》是不同游戏，不使用该作的花园、养成、装备、对战体系，也不要求付费 OST 或联名包中的另一产品。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-yukkuri-mountain", "东方油库里山", ["steam-4459820"],
    "Steam App 4459820《东方油库里山》（Touhou Yukkuri Mountain／東方ゆっくりマウンテン），BeXide 简中原生 Windows 正式版，2026-05-27 发售。正式公开 2.0.1 / Build 24310799（2026-07-21），已含 2.0 本体更新。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("可自定义最大油库里，角色收集选用本体可得；不引用旧版 30 种数量或购买费用。",
           "本地最多四人的活动适用有体验玩家，同槽常备单人合成/电脑对手或开局可见情境。",),
)]
