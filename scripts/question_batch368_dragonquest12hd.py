from question_authoring import SIGNALS, pack


PREFIX = 'DQOD'
MEDIA = 'https://www.square-enix.com/asia/newsportal/zh-CHT/topics/dragon-quest-i-ii-hd-2d/'
FAQ = 'https://gamefaqs.gamespot.com/pc/470902-dragon-quest-i-and-ii-hd-2d-remake/faqs/82279/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Square Enix Steam 简中四项信息与发行', 'https://store.steampowered.com/app/2893570/?l=schinese', 'official_store', '官方名称、Windows 单人、I & II HD-2D 合辑和简中内容。', '只限 Steam 2893570。'),
    reference('BUILD', 'Steam 正式 Windows 分支', 'https://steamdb.info/app/2893570/depots/', 'platform_metadata', 'public 21744054，公开版 2026-03-09 更新应用。', '不采未开版本。'),
    reference('LAUNCH', 'Square Enix 两部重制独立故事发行公告', 'https://press.de.square-enix.com/DRAGON-QUEST-I-II-HD-2D-REMAKE-NOW-AVAILABLE-CONCLUDING-THE-LEGENDARY-', 'publisher', '原生 Steam 和 Windows；一代单独、二代新增角色及海底，III 单独售卖。', '不把第三代通关奖励当作前提。'),
    reference('PATCH', 'Square Enix 官方 1.0.2.0 更新', 'https://www.square-enix-games.com/en_US/documents/notice-of-dragon-quest-i-and-ii-hd-2d-remake-updates', 'developer', '二代船速提高、《旅人提示》补订、初代两档成长参数修改。', '按当前公开版。'),
    reference('TERMS', 'Square Enix 中文队伍、纹章与卷轴', MEDIA + 'post06.html', 'developer', '一代独行、二代四人、两作卷轴、小徽章与五纹章，萨玛尔托利亚、穆恩布鲁克。', '只问游戏内成长、剧情和选择。'),
    reference('PLOT', 'Square Enix 中文故事、萝拉和世界回忆', MEDIA + 'post10.html', 'developer', '落雨祠堂、指引声音、萝拉和萨玛尔托利亚公主、回访与海底世界回忆。', '避免把通关附加奖励当必要内容。'),
    reference('ONE', 'RPG Site 一代 HD-2D 完整实测', 'https://www.rpgsite.net/guide/18688-dragon-quest-i-hd-2d-remake-walkthrough-where-to-go-all-mini-medals-secret-spots-step-by-step-guide', 'firsthand_gameplay', '洛特洞窟、矮人洞窟、妖精村、魔法钥匙、萝拉选路与彩虹桥。', '采用 HD-2D 的可选回访及新增情节。'),
    reference('TWO', 'RPG Site 二代 HD-2D 完整实测', 'https://www.rpgsite.net/guide/18784-dragon-quest-ii-hd-2d-remake-walkthrough-where-to-go-all-mini-medals-secret-spots-step-by-step-guide', 'firsthand_gameplay', '队伍、开船、回声之笛、五纹章和城镇回访。', '只用本体。'),
    reference('ROLA', '简中重制版：送回或继续带萝拉', 'https://www.bilibili.com/opus/1175987927136600068', 'firsthand_gameplay', '拉达托姆、沼泽洞窟、保留萝拉同路或送回、洛特洞窟。', '剧情结果以官方和重制实测交叉。'),
    reference('CNGAME', '简中两部 HD-2D 流程实机', 'https://www.bilibili.com/video/BV1N81NBMEVC/', 'firsthand_gameplay', '小徽章、游戏内地图、索引、两代主要剧情。', '采用简体实机常见名称。'),
    reference('MEDALS', 'Windows 版小徽章和地点记录', FAQ + 'mini-medals', 'firsthand_gameplay', '两作徽章、兑换累积和独立路线。', '不照搬固定位置答案。'),
    reference('SET', 'Windows／Steam 实测系统设置', 'https://steamdeckhq.com/ja/game-reviews/dragon-quest-1-2-hd-2d-remake/', 'firsthand_gameplay', '目的地、宝箱提示、语速、镜头、难度和快速旅行选项。', '以原生 Windows 对应游戏设置，非硬件差异。'),
    reference('RECALL', 'Windows 实测地图、记忆与线索', 'https://ztgd.com/reviews/dragon-quest-i-ii-hd-2d-remake-pc/', 'firsthand_gameplay', '回忆对话、地图标记、二代旧大陆和独立设置。', '取游戏界面和单人游玩。'),
    reference('SEA', '二代海底正式版流程实录', 'https://www.neoseeker.com/dragon-quest-ii-hd-2d-remake/Underwater_Exploration_and_Moving_On', 'firsthand_gameplay', '人鱼圣地、潜航、海底世界回忆与推进。', '完全虚构海底探索。'),
    reference('OPEN', '二代简中早期找王子实机', 'https://www.bilibili.com/video/BV1buyfB4EHs/', 'firsthand_gameplay', '萨玛尔托利亚王子和公主、初始路线、队伍扩充。', '只用已经体验的段落。'),
    reference('TOME', '两作卷轴、地图宝箱和技能组合实录', 'https://gamefaqs.gamespot.com/pc/470902-dragon-quest-i-and-ii-hd-2d-remake/faqs/82240', 'firsthand_gameplay', '卷轴使用有角色选择，宝箱和搜索帮助及初期难度。', '仅 HD-2D 合集的 Windows 范围。'),
    reference('CNVID', 'Square Enix Asia 简中 PC 玩法演示', 'https://www.youtube.com/watch?v=mv1AC9W4H1c', 'publisher', '萨玛尔托利亚公主、两作主线选项、卷轴、小徽章和海底。', '中文术语与正式录像交叉，玩法以 1.0.2.0 确认。'),
    reference('HOLLOW', 'Square Enix 中文一代开场和洛特线索', MEDIA + 'post10.html', 'developer', '一代冒险起头、神秘声音、祠堂、偶遇及矮人和纹章信息。', '考察故事读法、无解谜答案。'),
]


SLOTS = [
    ('合辑打开后怎么走', '标题、前期起点与探索规则分别验证行动习惯。', [
        ('合辑里两部都能开。你是先从一代的独行勇者开始，还是直接玩二代的队伍旅程？', 'PC LAUNCH TERMS',
         [('先一代，想顺着洛特后裔的故事从头看', 's'), ('先二代，想早点玩和伙伴一起上路的部分', 'o')]),
        ('在一代拉达托姆开局，地图可以标出目的地。你会开标记，还是先跟城里的人问清楚再走？', 'ONE SET ROLA',
         [('打开，想沿着方向先把故事接上', 'q'), ('先问人，再照他们提到的地方自己找', 'p')]),
        ('刚进二代的萝蕾西亚，下一站已有提示，顺路也能逛城内。你先去见要找的人，还是把城里转一圈？', 'PLOT OPEN TWO',
         [('按提示先去找人，想知道出发的缘由', 's'), ('先逛城，喜欢先认清队伍从哪里出发', 'w')]),
    ]),
    ('打算和谁继续走', '用可改变的同行、找人和会合前选择。', [
        ('一代救出萝拉后，可以马上回拉达托姆，也能带她继续走。你想怎样安排？', 'ROLA ONE PLOT',
         [('先送回城，想看看她和国王重逢', 's'), ('请她再同行一段，想看看路上多了谁会说什么', 'o')]),
        ('二代找王子时没在预期的地方碰到他。你想沿线索回访旧地点，还是先去新路上的城镇打听？', 'PLOT OPEN TWO',
         [('回访那些熟地方，想知道哪一步刚好错过', 'p'), ('先去新城镇打听，沿路想多看看人们怎么说', 'w')]),
        ('一代往落雨祠堂去之前，途中还有村子能逛。你先去见贤者，还是先停下问问最近出过什么事？', 'HOLLOW PLOT ONE',
         [('找贤者，想弄清一直指引自己的声音', 's'), ('先到村里，说不定有人提到路上没听过的事', 'w')]),
    ]),
    ('小徽章快够了', '用收集、兑换和可选区域切开三种真实玩法。', [
        ('一代的小徽章刚够换下一档奖励。你会现在折回兑换，还是沿路多找几枚再回去？', 'MEDALS ONE TOME',
         [('现在回，想知道下一档奖励用起来怎么样', 'f'), ('再多找几枚，一次能补好几个空位更过瘾', 'c')]),
        ('二代一个洞窟里还有没去的层，队伍已经能到下一座城。你想扫完这一层，还是先去城里？', 'MEDALS CNGAME TWO',
         [('留在洞窟找小徽章，没走完的层还想看一眼', 'c'), ('先去城里，想知道新地点会遇到什么人', 'o')]),
        ('刚学会能查找藏物的咒文。你会回到一代已经打过的城镇找漏项，还是下一站再试？', 'ROLA ONE TOME',
         [('回旧镇，把先前没想到要查的角落补回来', 'c'), ('到新地方先试一次，边走边弄清楚怎么用', 'i')]),
    ]),
    ('线索要怎么记', '用回忆、地图开关和新版提示支持不同搜集方式。', [
        ('一代路人提到一个地名。你会用“回忆”留住这段话，还是看目的地标记直接出发？', 'RECALL SET ONE',
         [('先留对话，等到了地方还能对照他说过什么', 'p'), ('看标记直接走，先让眼前的故事进一段', 'q')]),
        ('二代地图已开出几个码头。你会留着小地图去找下一站，还是关掉它靠港口轮廓认路？', 'SET RECALL TWO',
         [('留小地图，想更快回到先前选好的路线', 'y'), ('关掉，想试试只看地形能不能把船开过去', 'i')]),
        ('重开一代时，宝箱标记可以打开。你是开着来补遗留物品，还是关着回熟悉的洞窟？', 'SET TOME ONE',
         [('开着，这回主要想填上以前漏的地方', 'c'), ('关着，已知的洞窟还想靠自己重新认识一次', 'w')]),
    ]),
    ('新卷轴给谁或何时用', '用单人和多人差异、库存更新和纹章进展出题。', [
        ('二代拿到一本队伍中两个人都能用的卷轴。你给常用那位，还是给还缺一种能力的人？', 'TERMS TWO TOME',
         [('给常用那位，想把现在顺手的队伍继续做扎实', 'y'), ('给另一位，想让这支队伍能有另一种组合', 'b')]),
        ('一代找到了新卷轴，也刚拿到一枚纹章。回到安全地点，你会先学卷轴，还是先看新纹章能做什么？', 'TERMS ONE TOME',
         [('先学新招，把一个新项目加进自己的选择里', 'g'), ('先看纹章说明，更好奇它跟原有技能怎么配', 'p')]),
        ('二代好几本卷轴还在背包里。队中有人刚加入，你会先让他马上学一项，还是走一阵再决定？', 'TERMS OPEN TWO',
         [('先学一项，想看看新人能给队伍带来什么变化', 'i'), ('先多用几次，想弄清他原本缺的是哪一块', 'b')]),
    ]),
    ('从哪里继续搜', '真实的开锁、探图和五纹章推进各有选项。', [
        ('一代刚拿到魔法钥匙。你会先回有锁门的城镇看看，还是先去没到过的下一段？', 'ONE ROLA MEDALS',
         [('回去开门，之前留下的几处一直想补', 'c'), ('往新地方走，想问问那里的人怎么说', 'w')]),
        ('一代矮人洞窟已经走到岔路。你先查另一条路上可能有卷轴的箱子，还是沿主路见下一个人？', 'HOLLOW ONE TOME',
         [('去看箱子，想弄清以前没拿到的用途', 'c'), ('先往主路走，想听矮人说这趟要找谁', 's')]),
        ('二代拿到回声之笛，才能继续按线索找纹章。你先沿主线的目标走，还是带笛子逛旧岛？', 'TWO TERMS RECALL',
         [('先追主线，想知道新纹章会把故事推到哪', 's'), ('先回旧岛，想确认以前转过的地方还有什么', 'w')]),
    ]),
    ('路线可以多拐一点', '以船、人鱼线索和一代地面绕路满足可替换性。', [
        ('二代的船一开，主线目的地和另一座岛都能到。你会顺路上岛看看，还是直奔目的地？', 'TWO PATCH SET',
         [('先去小岛，开船最想看那些原来去不了的地方', 'w'), ('直去目的地，船开通后想尽快接下主线', 'q')]),
        ('二代已经能潜到海底。你会先找人鱼问世界回忆，还是先改道看近处的发光点？', 'PLOT SEA TWO',
         [('先问人鱼，希望听完线索再去找', 'p'), ('先去发光点，想看看海底能捡到什么', 'w')]),
        ('一代走出洛特洞窟时，附近还能找一处没标过的秘密点。你会绕一下，还是先回镇里整理？', 'ONE ROLA CNGAME',
         [('绕去探一探，地图留白的地方最想看', 'w'), ('回镇弄清下一站需要什么，之后再来查', 'q')]),
    ]),
    ('一段故事之后先停在哪', '用地图回城、记忆分类和自己决定进度来区分。', [
        ('一代拿到过桥所需的彩虹之露。你会先去看桥，还是在进入龙王城之前回一个熟悉的镇？', 'ONE CNGAME',
         [('先看桥，想亲眼看看这段路怎样打开', 'w'), ('回趟熟镇，想把旧事和物品先做个收尾', 'q')]),
        ('二代带回一条海底世界回忆。你会先跟历史妖精聊，还是继续凑齐手边这片海的回忆？', 'PLOT SEA TWO',
         [('先聊，想弄明白刚带回来的事和祖先的关系', 's'), ('先找齐这片，再回去把几条内容一起看', 'c')]),
        ('新版本的“旅人提示”多了条目。第一次卡住时，你会翻提示，还是先把附近的人找来问一遍？', 'PATCH SET RECALL',
         [('先翻提示，想弄清是不是漏读了某条说明', 'p'), ('先问附近的人，想用故事里给的线索找路', 'o')]),
    ]),
    ('重制故事最记得的人', '两作不同人物、回访与开局故事都能复答。', [
        ('二代的萨玛尔托利亚公主加入后，你更记得队伍多了一种搭配，还是她一路找哥哥时说的话？', 'PLOT TERMS OPEN CNVID',
         [('队伍变丰富了，原本各自负责的事能换一换', 'b'), ('她说的话，后来见到王子时才更有感觉', 's')]),
        ('一代的萝拉故事结束后，你感触最深的是她怎么陪着勇者走，还是两人终于又回到熟地方？', 'PLOT ROLA ONE',
         [('她说话和回应的方式，最难忘是有人一路同行', 'o'), ('回到熟地方，比一开始来时感觉完全不同', 'h')]),
        ('一代最初那段，王国请勇者出发。你更记得洛特后裔这个身份，还是出城头回见到的新地图？', 'LAUNCH HOLLOW ONE',
         [('这个身份让我一直想知道自己承接了什么', 'r'), ('走出城，看到的地方比想象的大不少', 'w')]),
    ]),
    ('旅程里最有完成感的东西', '分别以纹章、队伍、洞窟收藏回想进展。', [
        ('一代帮妖精推进纹章那段，你最记得手中五枚终于齐了，还是村子里的人让这段变得有故事？', 'ONE TERMS PLOT',
         [('五枚终于齐，地图上的几条线接在一起了', 'c'), ('村子里的人，没他们我可能只记得要凑东西', 's')]),
        ('二代队伍渐渐有四人以后，你更记得摸清哪些卷轴该给谁，还是以前单靠主角没有的热闹？', 'TERMS OPEN TWO',
         [('角色越用越知道怎么配，后来不用纠结选谁', 'b'), ('一路几个人在，有些对话轮到谁说都很有意思', 'o')]),
        ('翻过一代洛特洞窟后，你更记得找齐看的见的宝箱，还是第一次弄懂有些路没走到也能等会再回？', 'ONE MEDALS ROLA',
         [('宝箱终于开齐，回头不用再猜漏了哪边', 'c'), ('知道能回来，后来跑图就敢先顺一条路摸过去', 'w')]),
    ]),
    ('重新打开地图时先记得哪边', '水下、角色回城和地图选项三种体验。', [
        ('二代第一次潜到海底时，最想再看的是人鱼城的样子，还是发现海底真的另有一张可逛的图？', 'PLOT SEA LAUNCH',
         [('人鱼城，建筑周围的光线很久都记得', 'a'), ('另外那张地图，当时就想把它完整看看', 'w')]),
        ('一代再次回到拉达托姆时，你最先想起的是新的谈话，还是同一座城看起来更熟了？', 'ROLA ONE CNGAME',
         [('新的谈话，想听他们在前后两次说得有什么不同', 's'), ('越来越熟，走到一半不用看地图也知道在哪', 'h')]),
        ('二代开船重回阿雷夫戈尔德，你先认出了自己走过的地方，还是第一次看懂旧地图怎样接进新世界？', 'RECALL TWO PLOT',
         [('以前走过的地方，像捡回一段自己有过的经历', 'h'), ('地图接起来的样子，好奇这块世界到底有多大', 'w')]),
    ]),
    ('关上游戏还想记下什么', '给单玩一代、二代或已全通的人各自回忆入口。', [
        ('二代找回几段海底回忆后，你最记得弄清祖先一件事，还是自己能沿线索找到那些亮点？', 'PLOT SEA TWO',
         [('祖先的故事，几段放一起才知道过去怎么走到这里', 's'), ('找到亮点的那趟，以前还觉得海图太大没法找', 'f')]),
        ('一代彩虹桥出现那一刻，你更记得眼前的彩色光，还是一路搜来的东西总算派上了用场？', 'ONE CNGAME',
         [('光一亮就记住了，整个旅程突然有了一个画面', 'a'), ('东西终于用上，几处探索在这时都接到一起', 'g')]),
        ('从合辑的一代开到二代后，你更想再看洛特后裔之间的联系，还是试试哪种队伍能让自己玩得顺？', 'PC LAUNCH TERMS',
         [('想重看后裔，前一代的小细节后来有了别的意思', 's'), ('想配队，每个人学不同东西还有很多试法', 'b')]),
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
            'interpretation_boundary': '按 Steam Windows《勇者斗恶龙 I & II HD-2D Remake》的其中一部或两部实际经历作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.dragon-quest-i-ii-hd-2d', '勇者斗恶龙I & II HD-2D Remake', ['steam-2893570'],
    'Square Enix/ARTDINK Steam Windows 2025 两部重制合辑（1.0.2.0，public 21744054）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('一套题覆盖本合辑中一代和二代各自的经历，未玩到的篇章可以换用同槽情境。',
           '重制新增卷轴、小徽章、队伍及海底内容，限这一游戏 ID。',
           '不以独立第三代、三部曲捆绑包、原始版或存档奖励为答题前提。'),
)]
