from question_authoring import SIGNALS, pack


PREFIX = 'TTL3596700'
NEWS = 'https://steamcommunity.com/app/3596700/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Payload Studios 简中 Steam Windows 本体商品', 'https://store.steampowered.com/app/3596700/?l=schinese', 'developer', '官方简中名《泰拉科技魇团》，四科技骑手、模块拼装、四星球、独立生存。', 'Steam 2026-04-30 发行的独立游戏。'),
    reference('BUILD', 'Steam Windows public 24221609', 'https://steamdb.info/app/3596700/depots/', 'store_build_history', '2026-07-15 Steam Windows 默认版，unstable 另列。', '不使用待测构建。'),
    reference('LAUNCH', 'Payload Studios 本作发行说明', 'https://store.steampowered.com/news/posts/?enddate=1777568753&feed=steam_community_announcements', 'developer', '四位骑手、四星球名称、对应公司、难度和生存模式。', '正文仅对应 Steam App 3596700 的正式发行。'),
    reference('TRAILER', '本体 PC 官方发行实机预告', 'https://www.youtube.com/watch?v=iSaQUQqgJag', 'developer', '车体方块和实际在局中的拼装界面、星球景观。', '不要求玩家照搬实机搭建。'),
    reference('V107', 'Payload Studios 1.0.7 XP For All 和同日修正', NEWS, 'developer', '技能树通用经验、退点与星级、探索增益、挑战进度、稀有模块。', '只引用 7 月 15 日默认版的记录。'),
    reference('V106', 'Payload Studios 1.0.6 已发布公告', 'https://steamcommunity.com/app/3596700/allnews/?l=english', 'developer', '问号点奖励箱、随机箱、重抽稀有度、小地图箭头、生存计时。', '不使用 1.0.7 unstable 曾回滚的波次设定。'),
    reference('ENC', 'Payload Studios 已有 Blockpedia 的说明', NEWS, 'developer', '9 月说明明确当前 Blockpedia 查一块的数值和标签。', '未上市的 Codex、赛后历史与 Tech Lab 不进入题面。'),
    reference('FUTURE', 'Payload Studios Welcome to the Jungle 上线日期', NEWS, 'developer', '新丛林、Codex、Tech Lab 和 Susan DLC 宣布 12 月 2 日上线。', '截至 12 月 1 日不要求接触。'),
    reference('ACH', '正式本体 Steam 成就', 'https://steamcommunity.com/achievements/3596700', 'developer', '四星球的对应难度、三名可解锁骑手、生存总分。', '不把高分做唯一目标。'),
    reference('PCPLAY', '正式 PC 发行实玩', 'https://www.thesixthaxis.com/2026/04/30/terratech-legion-review-a-worthy-survivorslike-with-immensely-satisfying-mechanics/', 'firsthand_gameplay', '升等级后重排模块、轮子可调换、操控、个人技能树和星球难度。', '发行时角色专属目标以后按 1.0.7 正式规则。'),
    reference('GARAGE', '4 月 30 日发布版 PC 拼装实录', 'https://www.youtube.com/watch?v=cuNf1ygPPaA&t=167s', 'firsthand_gameplay', '游戏内拼装画面、装卸和零件的即时反馈。', '只使用局内已经开放的菜单。'),
    reference('CRATES', 'PC 实机看升级信标与奖励箱', 'https://www.windowscentral.com/gaming/indies-idxbox/terratech-legion-xbox-game-pass-preview', 'firsthand_gameplay', '升级后落下拼装信标、进入信标调整、内部随机三选一。', '跨平台共同玩法引用，Steam 后续调整依发行公告。'),
    reference('STARS', 'Steam PC 星球挑战地图实录', 'https://www.youtube.com/watch?v=Z_HMUpgkMLc', 'firsthand_gameplay', '岩浆星第 3 档和完成星球目标取得星星。', '题目只用挑战记录与任务选页。'),
    reference('INV', 'Steam PC 背包和重置实玩记录', 'https://steamcommunity.com/app/3596700/discussions/0/844005830910144399/', 'firsthand_gameplay', '拼装拆换／重置后的库存可滚动。', '不假定有卖件和回收。'),
]


SLOTS = [
    ('今天换谁的初始载具', '从四名原生角色和各自初始车体选择。', [
        ('刚解锁让·皮埃尔。你马上用他的初始车跑熟图，还是用米凯拉先把下一颗星球打起？', 'STEAM LAUNCH ACH PCPLAY',
         [('换让·皮埃尔，熟图能看出两台车差在哪', 'i'), ('留米凯拉，新地图先用自己会开的车', 't')]),
        ('米凯拉已经玩熟了。新开的山姆和赛沛都能选，你先玩山姆的相位体验，还是试赛沛的等离子轨迹？', 'STEAM LAUNCH ACH PCPLAY',
         [('选山姆，想试另一套跟得上自己的操作', 'i'), ('选赛沛，车开过去留下的轨迹挺吸引人', 'c')]),
        ('这次要回老星球补目标。你继续开熟悉的 GSO 初始车，还是试一局没怎么开的 GeoCorp 车？', 'LAUNCH ACH V107',
         [('留 GSO，还差的目标想一次做完', 'g'), ('试 GeoCorp，老地图正好体验不同的车', 'i')]),
    ]),
    ('这笔共享经验花到哪', '围绕 1.0.7 经验共用、技能点退还和星级。', [
        ('刚用米凯拉攒了一笔经验。你给她继续加点，还是先让刚解锁的另一位骑手点出一项技能？', 'V107 STEAM PCPLAY',
         [('留给米凯拉，平时玩她的次数更多', 't'), ('给新骑手，想让下次换人时有新东西试', 'i')]),
        ('退还技能点可能掉一颗技能档位星，但已开的星球和角色会保留。你重配，还是留着原来的树？', 'V107 STEAM',
         [('重配，原来开的东西还在就想试', 'i'), ('保留，想让已点亮的星级一路留着', 'b')]),
        ('米凯拉技能树能让重抽拾取物兼带修复。你先点它，还是把经验留给另一条还没开的分支？', 'V107 STEAM',
         [('点修复，已经常拿这个拾取物', 'r'), ('留给下一分支，想等更好奇的那个技能', 'y')]),
    ]),
    ('升级信标里怎么改车', '沿正式本体局内拼装、功能件和车轮的取舍。', [
        ('升级信标亮了。部件已经攒了几个，你这次大改车身，还是只补一块就继续开？', 'GARAGE PCPLAY CRATES',
         [('大改，刚攒齐这些块正想拼个新样子', 'c'), ('只补一块，喜欢这把目前的节奏', 'g')]),
        ('拼装页有另一类轮子。你把熟悉的轮组换掉试试，还是保留现在的车身手感？', 'STEAM PCPLAY GARAGE',
         [('换一组，想亲自开出去感觉差别', 'i'), ('留原来的，动作顺的时候先别改', 't')]),
        ('一边接的新模块很多，车看起来不太对称。你拆几块重新排，还是保留这个歪歪的样子？', 'STEAM PCPLAY GARAGE',
         [('重排，想把车拼出自己一眼喜欢的样子', 'c'), ('保留，拼歪的这一把反而特别好记', 'i')]),
    ]),
    ('现有零件取舍先看哪里', '用局内库存滚动、数据变化和原来的模块资料册。', [
        ('接上新模块，整车面板显示速度掉了。你拆下来保留手感，还是先开一会儿再判断？', 'STEAM PCPLAY V107 GARAGE',
         [('拆下来，刚才那台开起来已经很顺', 't'), ('先留着，上路更容易判断差多少', 'i')]),
        ('进拼装页时零件清单已经要滚着看。你先找回熟悉的功能块，还是翻过去试一件从没上车的？', 'INV GARAGE PCPLAY',
         [('先找熟东西，哪一块适合眼前一看就懂', 'r'), ('翻新块，堆这么多正好能找点新玩法', 'w')]),
        ('刚在一局里见到新模块。回菜单，你查模块图鉴的数值和标签，还是开一局等再遇到它时亲自试？', 'ENC STEAM PCPLAY',
         [('查图鉴，想先认清它和原来那块差在哪', 'q'), ('等实试，车开起来比较能感觉作用', 'i')]),
    ]),
    ('奖励箱要稳还是要换', '用三选一、重抽和问号点奖励类别安排体验。', [
        ('升级箱里有一件正能用的，还有一件用途不熟。你按这局的设想拿熟的，还是选新的试上车？', 'CRATES GARAGE STEAM',
         [('拿熟的，这局还有别的地方想完善', 't'), ('拿新的，想看看拼上去有什么变化', 'i')]),
        ('米凯拉还有一次重抽，箱里这几块都能凑合。你用掉重抽，还是从几个里选最容易接的一块？', 'STEAM V106 V107 CRATES',
         [('重抽，愿意用掉一次机会等看新东西', 'k'), ('拿合适那块，想先把这辆成形的车开起来', 'r')]),
        ('做完一个问号点的事件。奖励能选无人机类别箱，也能选随机箱（Wild Card）。你拿哪个？', 'V106 STEAM',
         [('拿无人机箱，想让这局有明确的新方向', 'g'), ('拿随机箱，看看会跳出什么没用过的块', 'i')]),
    ]),
    ('小地图这条线去哪儿', '用探索拾取物、问号标记和星球目标进度选择。', [
        ('刚拿到探索增益，小地图临时标出腐化模块。你转过去看看，还是继续做已经推进一半的目标？', 'V107 STEAM',
         [('先去看标记，地图过会儿就收回来了', 'w'), ('做完手头的，这一项已经推进到一半了', 'g')]),
        ('屏幕边上冒出问号，星球目标进度也有一点没补完。你先去问号点，还是打开暂停页确认目标？', 'V106 V107 STARS',
         [('先去问号，也许能见到没玩过的地点', 'w'), ('先看暂停页，想弄清还差的是哪件事', 'q')]),
        ('上过岩浆星的第二档，第三档也开了。你回第二档接着找腐化模块，还是先开第三档看看？', 'LAUNCH ACH V107',
         [('回第二档，喜欢先把已经惦记的东西收齐', 'b'), ('先上第三档，好奇更高难度的那张图', 'k')]),
    ]),
    ('星球列表怎么继续', '以确有独立难度和目标的原生四星球安排短局。', [
        ('沙地星（Dust Bowl）的一档已经过了。你先补它的二档，还是先尝试刚开的一档新星球？', 'LAUNCH ACH PCPLAY',
         [('补熟图的二档，先看同一张图难度差多少', 'k'), ('去新星球，新场景更能让我想再开一把', 'w')]),
        ('冰封星 Icebound Hollow 刚开，前一颗沼泽星还有没补的任务星。今天只剩一局，你去哪里？', 'LAUNCH ACH V107 STARS',
         [('先去冰封星，想换个地方看看', 'w'), ('回沼泽星，想把当前这一排的事做完', 'b')]),
        ('某颗星已经通关，但暂停页上一个挑战一直没做。你专门开一局就做它，还是继续按自己顺手的玩法走？', 'V107 STARS PCPLAY',
         [('专门做一次，想补齐那个目标', 'q'), ('按手感开，今天不想一路对照清单', 'i')]),
    ]),
    ('要开一局生存吗', '在有任务终点和独立生存成绩之间安排时长与目的。', [
        ('生存模式已经解锁。你开一局无尽看看能撑多久，还是接着做一颗星的任务？', 'LAUNCH STEAM ACH',
         [('开生存，想给现在那条分数再往上推推', 'p'), ('接星球任务，想把这一局有头有尾地玩完', 'g')]),
        ('生存刚有了自己的最好成绩。你同骑手再试一局，还是换一个还没拿他跑过生存的人？', 'STEAM ACH V107',
         [('用同一人，想看看成绩还能不能再高一点', 'p'), ('换人，刚拿了分更想看看另一台车能怎样', 'i')]),
        ('准备再开一局生存，角色页还有没花的共享经验。你先去配技能树，还是拿上局的配置直接开？', 'V107 STEAM ACH',
         [('先去配技能，想用新的点法跑一局', 'y'), ('直接开，想用上次的配置再跑一次', 'p')]),
    ]),
    ('最记得哪次拼装', '回看从初始车到真正自己拼出来的不同经历。', [
        ('第一次在信标里把小车改了个样。你更记得拼完看到整车的那一眼，还是开出来发现手感也变了？', 'GARAGE PCPLAY STEAM',
         [('整车的样子，没想到小方块能拼成这样', 'c'), ('开起来的感觉，和原来差得挺明显', 'i')]),
        ('有一局第一次换了别的轮子。回想起来，你更喜欢车型变好看，还是找到一套开着特别顺的配法？', 'PCPLAY GARAGE STEAM',
         [('车型变好看，拼它时最在意外形', 'c'), ('找到顺手配法，下把还想这么开', 't')]),
        ('哪次更有印象？随手接多了几个块才拼成怪车，还是认真对过面板，最后拆掉了几块不合适的？', 'STEAM PCPLAY INV V107',
         [('那辆怪车，本来没想过会拼成那样', 'i'), ('拆对了模块，调回想要的数值更满意', 'q')]),
    ]),
    ('从箱子和图鉴想起的东西', '回望一件新掉落、图鉴印证和问号点完成的反馈。', [
        ('一次重抽真的出了你想要的稀有模块。你更记得看到它的惊喜，还是自己等到合适机会才用掉重抽？', 'STEAM V106 CRATES',
         [('看到它的那一下，完全没想到会跳出来', 'a'), ('用掉那一下，之前几次都留住了机会', 'y')]),
        ('打完后查过模块图鉴。你印象更深的是发现自己以前看漏的标签，还是想起它装上车时那种变化？', 'ENC STEAM PCPLAY',
         [('图鉴标签，具体写出来才明白缘由', 'q'), ('装车变化，那把车开起来的感觉还记得', 'i')]),
        ('你做完一个地图问号点才见到自选箱。更记得找到那处地点，还是挑到自己想要的类别？', 'V106 LAUNCH',
         [('那处地点，原来在地图上一直没往那边去', 'w'), ('挑对类别，想做的车型刚好需要这种零件', 'g')]),
    ]),
    ('换星球和换角色留下的印象', '以原版星球景观、骑手解锁和挑战星回顾进度。', [
        ('第一次从沙地星换到沼泽星，你先记得这两张图的颜色差很多，还是前一颗星的进度终于可以先放一放？', 'LAUNCH ACH STEAM',
         [('记得颜色，画面一变很想把新地图都逛过', 'w'), ('记得有了进度，可以带着一个完成项往后走', 'g')]),
        ('刚把让·皮埃尔解锁时，你更记得选人页多了一个头像，还是用他开第一局时看到的初始车？', 'STEAM LAUNCH ACH',
         [('多了头像，攒了好一阵才见到它亮起来', 'b'), ('第一台车，一眼能看出这人和米凯拉不一样', 'i')]),
        ('有次你专门回去补了一颗星球挑战星。更记得目标列表终于打勾，还是那一局恰好试成的另一种拼法？', 'V107 STARS PCPLAY',
         [('记得打勾，开这把就是来把它补起来的', 'b'), ('记得新拼法，进来前没想到会玩成那样', 'c')]),
    ]),
    ('收局后还惦记什么', '用生存计时、单局结算与角色成长回看愿意再开的原因。', [
        ('生存模式有一局玩得比平时久。你更记得计时数字到了哪儿，还是最后那辆车堆成了什么样？', 'V106 ACH STEAM GARAGE',
         [('记得时间，想看看下次能不能再多撑一会', 'p'), ('记得车，最后拼出来的样子比记录更有意思', 'c')]),
        ('探索增益把小地图展开时，你先想起突然多出来的几个标记，还是最终挑了一处去看发现了新块？', 'V107 STEAM',
         [('记得多出的标记，突然知道这一带藏了些啥', 'q'), ('记得去看的那处，自己过去以后才有实感', 'w')]),
        ('拿同一个骑手跑过好几局后，你更记得那条越点越满的技能树，还是几次用了完全不同车身的意外？', 'V107 STEAM PCPLAY',
         [('记得技能树，看着逐步解锁很有进展', 'b'), ('记得不同车身，每局拼成别的样子挺有趣', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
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
            'interpretation_boundary': '按 Steam Windows《泰拉科技魇团》本体作答。选尚未体验的角色、星球或生存模式时可换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.terratech-legion', '泰拉科技魇团', ['steam-3596700'],
    'Steam Windows 独立版 v1.0.7.1（public 24221609）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 官方简中名《泰拉科技魇团》，2026-04-30 原生 Windows 独立发行。',
           '包括米凯拉等四骑手和原来的四星球、局内信标、共享经验、星球挑战和生存模式。',
           '截至 2026-12-01 的默认构建。2026-12-02 预定的丛林、Codex、Tech Lab 及 Susan 付费角色不进入题库。',
           '内容仅指本作虚构游戏操作，不混泰拉科技原作、泰拉科技世界或试玩规则。'),
)]
