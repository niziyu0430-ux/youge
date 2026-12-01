from question_authoring import SIGNALS, pack


PREFIX = 'LEGION469600'
MANUAL = 'https://beta.legiontd2.com/manual/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'AutoAttack Games Steam 简中商品', 'https://store.steampowered.com/app/469600/Legion_TD_2__Multiplayer_Tower_Defense/?l=schinese', 'developer', '军团战争2的官方中文商品名、2021 年正式发售及 Windows 版。', '与初代魔兽自定义地图分开。'),
    reference('BUILD', 'PC 正式版构建与更新时间', 'https://steamplayerbase.com/469600', 'store_build_history', '2026-11-17 的 Windows 正式构建 26742156。', '排除 public_test_realm。'),
    reference('CURRENT', '2026 年 11 月正式主版本 v26.11', 'https://store.steampowered.com/app/469600/?l=english', 'developer', 'Steam 主版本、独立游戏和本体长期开启的玩法。', '排除限时活动和变动频繁的数值。'),
    reference('MODES', '官方各模式入口', 'https://beta.legiontd2.com/features/', 'developer', '训练、战役、周挑战、人机、排位、经典、自定义、公会与个人记录。', '不以限时玩法为必答。'),
    reference('MASTER', '官方 Mastermind 玩法选项', 'https://beta.legiontd2.com/mastermind/', 'developer', '锁定、混乱、兑现、城堡、存钱罐、借贷、矿工等选项。', '只用可见规则，不固定版本间的加成数字。'),
    reference('RULES', '官方手册｜资源、阵容与局内界面', MANUAL, 'developer', '金币雇工，工人产秘晶，收入、参考造价、AUTO 开关、备选阵容、军团法术、面板比较。', '只用虚构界面和游戏资源。'),
    reference('PROFILE', '官方个人资料和奖杯', 'https://beta.legiontd2.com/features/#progression', 'developer', '个人资料记录、奖杯、收集。', '不绑定段位、数值或付费。'),
    reference('WEEK', '官方周挑战规则', 'https://beta.legiontd2.com/updates/v602-weekly-challenges/', 'developer', '每周用指定棋子完成独立练习、关卡成绩、过关揭示原解。', '只问长期可玩的周挑战。'),
    reference('COAST', '官方水晶海岸本体战役', 'https://beta.legiontd2.com/updates/v704-campaign-imp/', 'developer', 'Crystal Coast 单人或最多四人合作、不同星级、分关卡推进。', '水晶海岸是对原地名的自然中译。'),
    reference('RUN', 'Windows 实玩｜战役 Tommy 与合作入口', 'https://www.youtube.com/watch?v=SlGnPaRYbxI&t=1324s', 'firsthand_gameplay', 'Tommy 关卡、星级、人机、公会和合作战役屏幕。', '不采用实玩者的具体通关布法。'),
    reference('MYRA', '水晶海岸 Mama Myra 三星 PC 实机', 'https://www.youtube.com/watch?v=3Mt0OO6VvTw', 'firsthand_gameplay', '水晶海岸第二关 Mama Myra 与三星画面。', '只用地名、人物与星级。'),
    reference('GUILD', '官方卡片商人和公会公告', 'https://beta.legiontd2.com/updates/v605-shop-guilds/', 'developer', '卡片用作头像、捐给公会或使用游戏内精华兑换，徽章与收藏。', '日常规则以当前手册为准，无真实货币或交易建议。'),
]


SLOTS = [
    ('打开游戏，这次从哪玩起', '以本体几个不同入口比较练习、故事和合作。', [
        ('今晚只想玩一小会。你开水晶海岸的一关，还是试本周挑战？', 'STEAM BUILD CURRENT MODES COAST WEEK',
         [('开战役，想看看海岸上下一位是谁', 's'), ('做周挑战，想把这个指定题试明白', 't')]),
        ('好友第一次来。你们先在人机房熟悉工人和收入，还是开水晶海岸的合作战役？', 'MODES RULES COAST RUN',
         [('先打人机，好把金币和工人弄明白', 'p'), ('直接合作战役，想一起把第一关玩过去', 'o')]),
        ('经典 4 对 4 和排位 2 对 2 都开着。你想试平时没选过的军团，还是找搭档打一局 Mastermind？', 'MODES RULES',
         [('开经典，想试一个不熟的军团', 'i'), ('双排，想和搭档一起选各自的阵容', 'o')]),
    ]),
    ('开局界面放多少随机', '用三组不同的本体 Mastermind 选法做专属情境。', [
        ('Mastermind 开局能锁一个熟悉棋子，也能选混乱，让候选每波变。你今天想玩哪个？', 'RULES MASTER',
         [('锁熟悉棋子，想把那套老开局玩得更顺', 't'), ('选混乱，看新的候选里能搭出什么', 'i')]),
        ('预算玩法里，兑现开局就多给金币，城堡到中盘才加收入。你先拿眼前的，还是等后面？', 'MASTER',
         [('选兑现，开局多一笔就能尽早照自己的想法来', 'f'), ('选城堡，想看收入起来以后盘面能长到哪', 'g')]),
        ('排位抽到一张平时用得顺的棋子，其他格子不熟。你现在重抽部分候选，还是先留着打几轮？', 'RULES MASTER',
         [('先重抽，把看不顺的几格换一下', 'b'), ('先留着，想看看这几张陌生棋子会怎样', 'w')]),
    ]),
    ('本轮的金币怎么花', '工人、储钱罐与借贷分别是实装的虚构预算。', [
        ('这波金币够雇一个工人，也够补个棋子。造价条离推荐值不远，你用在哪？', 'RULES MODES',
         [('先雇工人，后几波能多攒点矿', 'g'), ('先补棋子，眼前的造价想先跟上', 'q')]),
        ('用 Stash 玩的时候，储钱罐能现在开，也能再存几波。你缺一点金币就够升级，你开吗？', 'MASTER RULES',
         [('现在开，让已经看好的升级这回就到位', 'f'), ('让它接着存，等钱更多时再开', 'y')]),
        ('选了 Moneylender，还差几枚金币才能买东西。你借一点、少拿后续收入，还是等自然结算？', 'MASTER RULES',
         [('借一点，我想让这波的计划先落地', 'f'), ('等结算，后几波的固定收入想保住', 'y')]),
    ]),
    ('局内哪条信息先看', '比较波次信息、可信的造价参考和队友界面信号。', [
        ('这波推荐造价升了。你先读波次面板的提示，还是先看看现成阵容的价格差多少？', 'RULES WEEK',
         [('先读波次信息，想知道数字为什么变', 'p'), ('先看价格差，先弄清手头还有多少余量', 'y')]),
        ('队友标了个后面的波次。你先把他的标记翻出来看，还是先确认自己的工人和收入？', 'RULES MODES',
         [('先看标记，想知道队友在留意什么', 'o'), ('看自己的资源栏，明白预算再说', 'r')]),
        ('开着 AUTO 时每波会自动消耗矿来加收入。你继续交给它，还是暂停自动，自己记收入节奏？', 'RULES',
         [('继续开着，想把注意力留在棋子上', 'q'), ('先关，想亲手看看收入怎么滚起来', 'p')]),
    ]),
    ('战役要先抢星还是推进', '为水晶海岸玩家提供星级、重玩及合作决定。', [
        ('Tommy 已过一星，地图有下一关。你回去补星，还是去看 Mama Myra？', 'COAST RUN MYRA',
         [('回去补星，想把 Tommy 那关摸透', 't'), ('去下关，想知道又会遇见谁', 's')]),
        ('Mama Myra 这关单人还差一星。你再试一把，还是约朋友一起从那关进？', 'COAST MYRA RUN',
         [('自己再试，想把前一把没懂的想通', 'r'), ('约人一起玩，想看我们能不能接上彼此', 'o')]),
        ('第一次进水晶海岸前，朋友想直接开第一关，你还有一个教学关没试。你怎么安排？', 'COAST MODES RUN',
         [('直接开海岸，边玩边和朋友一起摸索', 'o'), ('先试教学，把金币和收入看清楚再出发', 'p')]),
    ]),
    ('收藏里拿到的卡怎么用', '使用本体卡牌、个人展示和公会贡献的真实入口。', [
        ('这局掉了一张你熟悉的棋子卡。你给资料页换头像，还是摆成对局里的纪念碑？', 'RULES GUILD',
         [('换头像，我喜欢个人页一眼能认出自己', 'r'), ('摆纪念碑，进游戏还能看到它', 'c')]),
        ('卡片商人两张卡都能用精华换。一张能补收藏空位，一张是常用棋子，你挑哪张？', 'RULES GUILD PROFILE',
         [('补空位，少它一格总是看得见', 'c'), ('挑常用棋子，想给平时一起玩的那个留一张', 'g')]),
        ('你多打出一张同名卡。你留着累积卡框，还是给公会加经验？', 'RULES GUILD',
         [('留给收藏，看这张卡的框慢慢变', 'c'), ('捐给公会，想凑上大家一起做的进度', 'o')]),
    ]),
    ('这轮练习想留下什么', '用人机难度、周挑战原解、抽选候选做可操作练习。', [
        ('刚在人机打完，你是重开同一难度试另一套候选，还是升到下一档？', 'MODES COAST RULES',
         [('留在这档，想单独看看换候选的差别', 'p'), ('升一档，想感觉自己还能跟到哪', 't')]),
        ('周挑战过关后会揭开原来的解法。你先回看自己的摆法，还是打开原解对照？', 'WEEK MODES',
         [('先回看自己，记住这次为何过了', 'r'), ('打开原解，想知道还有哪里能改', 'p')]),
        ('排位结算出了 MVP 提示。你先悬停看理由，还是回个人资料看最近几局的表现？', 'RULES PROFILE',
         [('先看这局理由，想知道哪项影响最大', 'p'), ('看几局的记录，单次高低我想放一起比', 'g')]),
    ]),
    ('这一局要把设置试到哪里', '用本体排位的备选经济和虚构记录做不同取舍。', [
        ('第 11 波给出三种军团法术。眼前有能加收入的，也有能强化常用棋子的，你选哪种？', 'RULES MASTER',
         [('选收入，想看后几波会多出多少余地', 'g'), ('强化棋子，想把已经顺手的搭配做完整', 'b')]),
        ('工人图标提示金币还差一点。你先加入购买队列，还是到下波再决定？', 'RULES',
         [('把工人排上，想让产矿按原计划接着走', 'q'), ('先不排，想看下轮候选再定花在哪', 'i')]),
        ('你能独自排进 2 对 2，也能等常玩的朋友上线一起排。今天你怎么选？', 'RULES MODES',
         [('先单排，今天想看看会遇上怎样的搭档', 'w'), ('等朋友，习惯和熟人接着磨合', 'o')]),
    ]),
    ('什么让你记住水晶海岸', '回顾本体战役的真实场景、合作和读图经历。', [
        ('想起水晶海岸，你最先想到 Tommy 给你的第一印象，还是第一次看到地图上新关亮起来？', 'COAST RUN',
         [('想起 Tommy，那一关是谁我还真记得', 's'), ('想起解锁地图，好奇海岸图还会开到哪', 'w')]),
        ('打过 Mama Myra 后，你对人物印象更深，还是那次重玩补到的星？', 'COAST MYRA',
         [('人物印象深，看一眼就知道是哪关', 's'), ('那颗星印象深，前面几次没过才记得住', 't')]),
        ('和朋友开过战役的话，你更记得一起开新关，还是终于把前一关共同补完？', 'COAST RUN MODES',
         [('记得开新关，一起认识新地挺有意思', 'w'), ('记得补完旧关，回头看才知道配合练熟了', 'o')]),
    ]),
    ('回看一局的哪段变化', '回顾经济表、控制项和 Mastermind 的独特模式。', [
        ('工人一多，矿的数字开始跳得快。想起那局你更记得第一个工人，还是后来那条收入慢慢涨？', 'RULES MASTER',
         [('记得第一个工人，那时还特意留了金币', 'y'), ('记得后面涨起来，前几轮的投入总算有回报', 'g')]),
        ('选过混乱的话，你更记得每波重刷候选的新鲜劲，还是哪几张留下后刚巧搭得上？', 'MASTER RULES',
         [('记得每波刷新，不知道下回是什么很好玩', 'w'), ('记得搭上的那几张，凑出那套真的巧', 'b')]),
        ('哪一幕更让你记住局内提示，队友标的波次，还是自己第一次看懂的推荐造价条？', 'RULES',
         [('记得队友的标记，马上知道他也在看那一波', 'o'), ('记得造价条，看懂以后花金币有底了', 'p')]),
    ]),
    ('卡片和成长还留下了什么', '回看个人页、公会或周挑战三个本体长期成长入口。', [
        ('第一次换上掉落的棋子卡，你更记得它成了头像，还是收藏页终于多了一张稀有卡？', 'RULES GUILD PROFILE',
         [('记得头像，搭配自己的名字挺合适', 'r'), ('记得收藏，点进去还会特意找那一张', 'c')]),
        ('翻公会页时更记得它在对局里显示的徽标，还是大家捐卡后开的奖励？', 'RULES GUILD',
         [('记得徽标，看到就想起总一起玩的几个人', 'o'), ('记得奖励，那一格进度确实攒了挺久', 'g')]),
        ('第一次过周挑战后，你最记得资料里的奖杯，还是过关后看到原来那份答案？', 'WEEK PROFILE',
         [('记得奖杯，难得解出来就想留个记号', 'c'), ('记得答案，那时终于知道它原来是怎么设计的', 'p')]),
    ]),
    ('下次还会想起哪种对局', '回想选择军团、法术和经典或排位的体验差别。', [
        ('经典局里想起某次难忘的开局，你最记得固定军团里熟悉的棋子，还是偶然抽到的新组合？', 'MODES RULES',
         [('记得熟棋子，后来再玩还是会找它', 'r'), ('记得新组合，那几张我以前没一起用过', 'i')]),
        ('想起第 11 波出法术时，你先想到抽到的新效果，还是它刚好能接上原来那套棋子？', 'RULES MASTER',
         [('记得新效果，没见过才一下就想选', 'i'), ('记得接得上，玩之前没想到正好用得上', 'b')]),
        ('打过 4 对 4 经典和 2 对 2 排位以后，你更喜欢一群朋友一起开，还是固定两个人慢慢打出默契？', 'MODES RULES',
         [('想玩经典，四个人有四种想法才热闹', 'w'), ('想双排，两个人有空就接着练', 'o')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《军团战争2》正式独立版作答，没玩过题中模式可换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.legiontd2', '军团战争2', ['steam-469600'],
    'Steam Windows 正式本体（v26.11 系列，public 26742156）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 469600。正式独立 PC 游戏设简中，使用官方商品名“军团战争2”。',
           '水晶海岸、训练、经典、排位与收藏均用正式本体，Mastermind 模式叫法附官方出处。',
           '无资料片独占、临时活动、预测未来数值或魔兽自定义地图的内容。'),
)]
