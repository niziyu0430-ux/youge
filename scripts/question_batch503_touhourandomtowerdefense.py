from question_authoring import SIGNALS, pack


PREFIX = "RANDOMTD503"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中本体介绍及截图", "https://store.steampowered.com/app/3990270/_/?l=schinese", "official_store", "六人队伍、能量召唤合成、波次、卡牌点、免费角色附包另计", "不依赖 DLC"),
    reference("FINAL", "SlowWork 正式 1.1.91", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114031470", "official_documentation", "本体已发布补丁", "不以维护列推测模式"),
    reference("INC", "SlowWork 1.1.9 异变关更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846651706689631", "official_documentation", "难度、异变卡、练习要求、普通席位的基础角色", "付费角色资料不采用"),
    reference("PRE", "SlowWork 1.1.7 预设更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1842846814447656", "official_documentation", "可保存阵容预设、统计汇总和锁定选项", "不假定外部共享预设"),
    reference("CHAR", "SlowWork 1.1.6 角色卡公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165573475", "official_documentation", "原技能与被动卡整合成角色卡", "拒用拆分后的旧词形"),
    reference("WAIT", "SlowWork 1.1.5 选卡界面便捷更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165568495", "official_documentation", "选卡暂停、基础攻击效果提示、自带指南", "不写任何实战手法"),
    reference("TRIAL", "SlowWork 1.1.3 试炼与提示更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165549462", "official_documentation", "试炼、符卡冷却结束提示", "只使用最新仍有功能"),
    reference("PLAY", "同 App 正式 Windows 实机演示", "https://www.youtube.com/watch?v=RwlLieUzy20", "firsthand_gameplay", "普通关开局、卡片挑选、棋盘和角色画面", "内容更新时间据 SlowWork"),
    reference("BUILD", "Windows 正式分支", "https://steamdb.info/app/3990270/depots/", "community_reference", "公开 Build 26139053", "不预测后续变化"),
]


SLOTS = [
    ("六个人怎么凑齐", "开局队伍和预设取舍", [
        ("开局要从幻想乡人物里选六位。你先怎么定？", "STORE PLAY",
         [("先挑自己最喜欢的一群", "o"), ("先看各角色卡能不能配一起", "b")]),
        ("灵梦、魔理沙都能选，旧阵容也有预设。你这次先做什么？", "STORE PRE INC",
         [("先开用顺手的阵容预设", "t"), ("换几个喜欢的角色再开局", "i")]),
        ("凑队的时候，最后一个位置还空着。你会怎么填？", "STORE PRE",
         [("选一个一直想玩的新面孔", "i"), ("补个现有队伍缺的功能", "y")]),
    ]),
    ("这点能量先花在哪", "棋盘资源：召唤、留存和已有角色状态", [
        ("有能量召唤新塔，板上也已经有几只角色。你接下来先做什么？", "STORE PLAY",
         [("先召唤一次看看新落点", "i"), ("留着能量，先看手上的怎么合", "y")]),
        ("刚召唤出新角色，眼下能继续花能量。你怎么选？", "STORE PLAY",
         [("暂时留着，看之后的波次", "y"), ("接着召唤，多开一些搭配机会", "b")]),
        ("能量只想先花一部分。你一般怎样开局？", "STORE PLAY",
         [("早一点多看看能召唤谁", "w"), ("等场上有明确要补的再花", "q")]),
    ]),
    ("把棋盘上两座塔合成", "同级合并或留住棋盘覆盖", [
        ("场上已经有两座能合成的塔。你会现在合，还是再等等？", "STORE PLAY",
         [("先合一座，看看升一级的效果", "g"), ("暂时留在场上，先看看下一次抽到什么", "i")]),
        ("同一时间有两组能合的角色。你会先选哪组？", "STORE PLAY",
         [("先动自己熟悉的一组", "t"), ("先试很少合到的那组", "i")]),
        ("棋盘上能先合成，也还能添加一座新塔。你喜欢先做哪步？", "STORE PLAY",
         [("合出一座比现在级别高的", "g"), ("先再添一个人物", "b")]),
    ]),
    ("这一波给的卡", "卡片机会和优先取舍", [
        ("到了第一个给卡牌点的波次。选卡前，你先看什么？", "STORE WAIT PLAY",
         [("找能立刻给现在阵容用的", "q"), ("找一个这局没见过的效果", "i")]),
        ("面板里有契合本局的卡，也有没用过的角色卡。你先挑哪种？", "STORE CHAR PLAY",
         [("接上自己已有的一组效果", "b"), ("选没用过的看能发生什么", "i")]),
        ("出现难得的特殊卡，普通卡也正合你的阵容。你会先投谁？", "STORE INC",
         [("拿少见的试一局", "c"), ("把现有的搭配稳稳补起来", "y")]),
    ]),
    ("暂停选卡还是顺着走", "具体游戏选卡操作和预设时机", [
        ("选卡界面可以暂停。走到一波后，你更想怎么选？", "WAIT STORE",
         [("暂停，读完说明再决定", "y"), ("用熟悉的节奏看完就选", "f")]),
        ("阵容调完，现在也能另存预设。你会给这组留档吗？", "PRE STORE",
         [("保存，下次接着试", "y"), ("先打完这局，遇到新卡再重凑", "i")]),
        ("看到符卡准备好的提示后，马上又到卡牌点的波次。你先注意哪边？", "TRIAL STORE",
         [("先看提示知道现有什么可用", "q"), ("先看这一波给的新卡", "c")]),
    ]),
    ("这几波到底是哪里变了", "状态、基地画面和统计选择", [
        ("拿了几张卡，能打开统计汇总。你最先想查哪件？", "PRE STORE",
         [("看哪些属性确实变了", "y"), ("继续跑一波，看看变化体感", "t")]),
        ("前几波盘面已经能看出成形，你还想多看一眼。先看哪里？", "PRE STORE PLAY",
         [("点角色看眼前这位的效果", "p"), ("从整个棋盘看还有什么能合", "b")]),
        ("选牌时可以先查普通提示。你现在想怎样做？", "WAIT STORE",
         [("看技能说明，弄懂叠了哪项", "p"), ("选出熟悉的一张接着推进", "q")]),
    ]),
    ("普通关和异变关", "明确适用条件的模式，保留普通开局", [
        ("目前只想先打一场。你在普通关里最先定什么？", "STORE PLAY",
         [("准备一组自己常用的角色", "t"), ("按现在想玩的卡先组一队", "b")]),
        ("异变关入口开了，会带一张异变卡。你今天从哪种开始？", "INC STORE",
         [("先开异变关，看看这张卡怎么影响玩法", "i"), ("去普通关，把前几波再走顺", "t")]),
        ("玩到可以试炼，普通进度也还有事。下一局你选什么？", "TRIAL STORE",
         [("碰一次额外试炼", "k"), ("接着比较普通局的阵容", "y")]),
    ]),
    ("过到下一波前留什么", "牌局短节奏拍点", [
        ("这波能结束，场上还留有能合的角色。你会先做什么？", "STORE PLAY",
         [("先把能合的挑一组合掉", "q"), ("先推进，等新招到的再一起看", "g")]),
        ("今天试的是没用过的六人队。打过几波后，你倾向怎么办？", "STORE PRE PLAY",
         [("继续跑完，看看这队能到哪", "k"), ("先把这队的搭配看清再决定", "p")]),
        ("当前盘面和预设越来越不一样。你更想收哪种游戏结果？", "PRE STORE",
         [("继续用临时凑出的方案", "i"), ("下局回到存好的常用阵容", "y")]),
    ]),
    ("看到第一位熟人变成塔", "回顾角色、棋盘和画风", [
        ("刚看见选的东方人物变成小塔时，你先记住什么？", "STORE PLAY",
         [("熟面孔放在格子里的小样子", "a"), ("眼前终于有一组我能自己合的塔", "b")]),
        ("开过几轮选六人以后，你更喜欢哪点？", "STORE PRE",
         [("能带喜欢的角色一起上盘", "o"), ("每次名单的组合可以不同", "i")]),
        ("棋盘上的灵梦、魔理沙跟你原本印象不一样。你更留意什么？", "INC STORE PLAY",
         [("在格子里各有自己的小动画", "a"), ("两个人在这作里能配不同卡", "b")]),
    ]),
    ("牌拿到跟数字变了", "回顾关键加成和商店式脑洞", [
        ("第一次挑到一张让盘面变了的牌，你更记住什么？", "STORE PRE",
         [("效果刚好能接在之前的牌上", "b"), ("数值抬上去的那一下", "f")]),
        ("牌常在特定波次间出现。你回头看哪件比较有趣？", "STORE WAIT",
         [("知道马上有一次选牌的等待", "g"), ("从没见过的牌跳出来那一刻", "i")]),
        ("看过属性汇总以后，你更喜欢哪种反馈？", "PRE",
         [("找得到目前每项变了多少", "y"), ("发现自己没注意到的一项连携", "p")]),
    ]),
    ("凑塔那一阵", "回顾合成反馈和棋盘思路", [
        ("第一次合出高一级的角色塔，最让你乐意继续的是哪点？", "STORE PLAY",
         [("一座角色塔真的升级了", "f"), ("终于看清哪些角色能往下合", "p")]),
        ("能量能换召唤，召唤常常给新组合。哪部分更让你着迷？", "STORE PLAY",
         [("手里能多一位没用过的人", "i"), ("够不够用能提前算一算", "y")]),
        ("打过普通模式后，你最愿意回顾哪一局？", "STORE PLAY",
         [("最后板上合成得很顺的一局", "b"), ("路数没想过却打过去的一局", "i")]),
    ]),
    ("给没有玩过的人看", "一件普通特色或后开界面", [
        ("介绍《东方随机塔防》时，你先说什么？", "STORE PLAY",
         [("东方角色在同一格子盘面上合成", "b"), ("波次到了可以挑牌继续拼一局", "g")]),
        ("一段游戏里不断跳出新角色和卡时，你最先想把哪点留给下次？", "STORE PLAY",
         [("保留最喜欢用的一群角色", "o"), ("再研究一个没玩成的组合", "i")]),
        ("真玩过异变关后，你印象更深的是？", "INC",
         [("开场那张异变卡改了整局的感觉", "i"), ("比普通关多出来的挑战", "k")]),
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
            'interpretation_boundary': "以已实装棋盘抽取、角色、能量、卡牌点、预设、统计和异变模式为限。不会套入另一款同名塔防、线下塔防规则、未装角色包或现实战法。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-random-tower-defense", "东方随机塔防", ["steam-3990270"],
    "SlowWork《东方随机塔防》（Touhou Random Tower Defense），Steam 3990270 原生 Windows 简中单人正式版，2026-03-24 发布，正式 1.1.91、公开 Build 26139053。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("题中召唤、波次、塔、符卡全指幻想乡游戏场景，具体数值与免费扩展不作为条件。",
           "角色卡按 1.1.6 合并后的名字，异变关为 1.1.9 本体内容，对应普通模式替换。",),
)]
