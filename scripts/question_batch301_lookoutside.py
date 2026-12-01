"""Look Outside, 2025 Steam release and official 2.3 gameplay (3373660)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('LO301_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：Look Outside 原生 Windows 与 Final Vision',
            'https://store.steampowered.com/app/3373660/Look_Outside/?l=schinese', 'official_product',
            '2025 年 PC 商业版|英文游戏界面|在公寓做饭、玩游戏及拜访住户',
            '按 Steam 商业版和现行免费更新；中文评测用于库显示。'),
    _source('DEV', 'Devolver Digital：公寓里的探索与日常',
            'https://www.devolverdigital.com/games/look-outside', 'official_product',
            '整栋楼是活动空间|Sam 的家可以做饭和接待邻居|多种结局',
            '不涉及游戏中暴力细节。'),
    _source('UPD', 'Francis Coulombe 原版 Steam 公告：2.0 Final Vision 与 2.3',
            'https://steamcommunity.com/app/3373660/allnews/?l=english', 'official_release_notes',
            '2.3 增加 Sybil 存档对话、动画地砖选项|第 15 天不能再玩填词或家用游戏|做饭效果修正、Mazes and Wizards',
            '各题按 2.3 已公布规则；随条件而变的难度分开处理。'),
    _source('SAVE', '2.3 实玩对照：Explorer、Survivor、Cursed 存档',
            'https://www.lookoutside.wiki/guide/look-outside-how-to-save-in', 'firsthand_gameplay_reference',
            'Explorer 菜单即时保存及自动存档|Survivor/Cursed 需与 Sybil 聊|危险值条件',
            '避开例外场景和 Ironman，题面限定常规游戏时段。'),
    _source('WALK', '2.3 Steam PC 全程实玩：楼层、门口访客、存档和游戏卡带',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3453162786', 'firsthand_gameplay_reference',
            '各楼层实际到访|Eugene、楼上贩卖机、房东租金|来访、卡带、同伴关系|不同难度',
            '采用当前版本可核的生活、社交和菜单。'),
    _source('HOME', '实玩档案：Sam 的 33 号公寓',
            'https://look-outside.fandom.com/wiki/Apartment_33', 'firsthand_gameplay_reference',
            '床、时钟、日历、冰箱和炉灶|电视、书架和填字|盆栽|和 Sybil 对话',
            '与 2.3 故事、Steam 实玩对照，不使用旧版或测试项。'),
    _source('MEAL', '实玩配方：33 号公寓饭菜与便携零食',
            'https://look-outside.fandom.com/wiki/Meals', 'firsthand_gameplay_reference',
            '面包和蛋可做蛋沙拉三明治|冷冻披萨能做便携片|饭菜提升做饭经验并恢复',
            '只用无需具体数值的游戏内烹饪。'),
    _source('PARTY', '2.3 实玩与可访资料：住户随机事件',
            'https://playtested.guide/look-outside/guides/party-members/', 'firsthand_gameplay_reference',
            '住户在门前出现|Hellen、Sophie、Dan、Morton、Joel|抱回玩具熊等友情支线',
            '条件故事优先按题干声明，回避 Cursed 独有的替换。'),
    _source('SOF', '2.3 实玩：Sophie 在 22 号公寓的重聚',
            'https://www.lookoutside.wiki/characters/look-outside-sophie', 'firsthand_gameplay_reference',
            '同意 Sophie 入内|Harriet 重聚后能从 22 号接回队伍',
            '题面明确已核实对象为普通 Sophie 与 Harriet。'),
    _source('GAMES', '2.01 家用游戏实录与同伴对话',
            'https://www.youtube.com/watch?v=DKdr9MOqKUs', 'firsthand_gameplay_reference',
            '家中玩 Super Jumplad、Madwheels 97、Myrmidon 等|Joel 观看小游戏、Dan 评论藏品',
            '交叉核当前家用游戏依然可用，仅第 15 天前。'),
    _source('TABLE', 'Lyle 的 Mazes & Wizards 实际对话和会话',
            'https://www.youtube.com/watch?v=36y12v-hK8w', 'firsthand_gameplay_reference',
            '桌游会话、让 Lyle 开团、同伴插话和连续几天的进度',
            '与 2.3 修复 Audrey 对话同步核。'),
    _source('PLANT', '实玩：Hellen 的 18 号公寓盆栽支线',
            'https://look-outside.fandom.com/wiki/Hellen', 'firsthand_gameplay_reference',
            'Sam 养好盆栽后与 Hellen 一起看望她的植物|此后可每日照料',
            '只用照料和关系情节。'),
    _source('END', '普通结局实玩：第 15 天的睡觉与离开选项',
            'https://look-outside.fandom.com/wiki/Endings', 'firsthand_gameplay_reference',
            '在指定日睡下前可选择稍等|十五天后门边再次确认|No Going Back',
            '只用文字选项和对公寓生活的回顾；无结局具体伤害。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['LO301_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '以自己玩的难度、当前日期和已经出现的住户为准，可换成已体验的情境。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'lookoutsidepc301', 'Look Outside', ['steam-3373660'],
    '2025 年 Steam 版与原生 2.3，覆盖 Final Vision 免费内容。英文人名和难度名供玩家对照界面。',
    [
        _slot(1, '走一趟要不要留档', '比较自动与主动存档、掌握进度和探索选择。', [
            ('Explorer 普通探索中刚到又一间房门前', 'Explorer 模式进房会自动存档。开下一扇门前，你会再手动存一次，还是直接进去？', 'PC SAVE WALK',
             (('单独存一份，想把自己选的这个时间点留下', 'y'), ('用自动存档就行，想接着看看新房间', 'w'))),
            ('Survivor 探索到危险条第一格并可回卧室', 'Survivor 的危险条已到第一个标记。你会回卧室找 Sybil 存档，还是继续走几间再回去？', 'SAVE WALK UPD',
             (('先回去，刚拿到的进展想留稳', 'y'), ('再走一点，趁着路线还记得清楚', 'g'))),
            ('Cursed 回家前危险条未够第二节点', 'Cursed 模式的存档标记还差一点。你会再看一个新区域，还是先回 33 号公寓补给？', 'SAVE WALK HOME',
             (('再看近处的新区域，想回家时能和 Sybil 存下来', 'g'), ('先回家，安排好手里的食物再决定去哪儿', 'h'))),
        ]),
        _slot(2, '家里这点时间怎么花', '比较看进度、照料家务与分配剩余日程。', [
            ('早上 33 号卧室同时有日历和电视菜单', '早上从床上起来，卧室就有日历。你先算剩几天，还是去客厅玩一会游戏？', 'HOME GAMES UPD',
             (('先看日历，想排一下今天还要做的事', 'y'), ('先玩一会，想在出门前把上次那个游戏接上', 'h'))),
            ('刚回 33 号而淋浴和卧室床都能用', '跑了一天回到 33 号，Sam 又累又脏。你会先洗个澡，还是直接去卧室睡觉？', 'PC HOME SAVE',
             (('先洗澡，想把这一天的事收拾完再睡', 'h'), ('先睡，明早还有想先做的事', 'g'))),
            ('普通十五天结局的最后夜睡觉确认', '等了快十五天，睡前 Sam 问还有没有想做的事。你会说先等等，还是让他睡过去？', 'END UPD',
             (('先等等，想再看看公寓里还有谁', 'r'), ('睡过去，觉得这一轮已经把该做的做完了', 'g'))),
        ]),
        _slot(3, '站在冰箱和炉灶前', '比较在家恢复、料理进展和留出门用的小食。', [
            ('已有鸡蛋、面包且可做鸡蛋沙拉三明治', '冰箱有蛋和面包。你现在做成鸡蛋沙拉三明治带出去，还是先留着食材等晚饭？', 'MEAL HOME',
             (('做三明治，出去手里有能随时吃的东西', 'y'), ('留着，想晚上回来再决定怎么用', 'h'))),
            ('公寓住户在且有足够主料做整桌', '同行的人和你都累了，冰箱还够做一顿。你会做饭一起吃，还是先让 Sam 吃点便携零食？', 'DEV MEAL HOME WALK',
             (('做一顿，想让这些跟出去的人都缓口气', 'r'), ('Sam 先吃两口，想把食材留给下一次回家', 'y'))),
            ('炉灶有冷冻披萨材料，当前尚未出现来访', '冰箱还剩个冷冻披萨。你会在家把它烤成几片留着，还是先出门，回来再处理？', 'MEAL UPD HOME',
             (('现在烤，想省下回家才开始忙的时间', 'y'), ('先出门，眼下更想看看下一层', 'w'))),
        ]),
        _slot(4, '门口来的是谁', '比较招呼住户、保留自己的节奏和扶人一把。', [
            ('33 号公寓门外来访尚未确认谁在敲门', '在 33 号做饭后突然有敲门声。你会停下来应声，还是先留在屋里？', 'PC DEV HOME WALK',
             (('应门，想知道是不是有人找地方待会儿', 'r'), ('继续待在屋里，想先照手头的安排做事', 'h'))),
            ('普通 Sophie 首次来找栖身地点', 'Sophie 到门口，说在找妈妈。你会邀请她先待在公寓，还是选择婉拒？', 'PARTY SOF WALK',
             (('请她进来，觉得等人的时候有处坐更好', 'r'), ('婉拒，想按自己保存物资的方式继续探索', 'y'))),
            ('正常的 Morton 来门口索要废品', 'Morton 又来收你从楼里带回的废品。你会这次就给他，还是先留着以后用？', 'PARTY WALK',
             (('给他，想看看这个总来敲门的人会不会再来', 'r'), ('先留着，暂时还没决定这些要做什么', 'y'))),
        ]),
        _slot(5, '已经认识的邻居还想怎么相处', '比较继续主线、给角色留时间和照顾同伴。', [
            ('Hellen 的 18 号公寓植物支线已开始', 'Hellen 的植物今天还没浇。你会先去 18 号照料，还是先下楼做自己原来想做的事？', 'PLANT WALK PARTY',
             (('先去 18 号，答应她的事情想今天就做好', 'r'), ('先下楼，想先把已经走到一半的探索接上', 'g'))),
            ('和普通 Harriet 重聚后可以从 22 号邀请 Sophie', 'Sophie 和 Harriet 团聚后回住 22 号了。下一次出发，你会先去叫她，还是把这趟留给别的同伴？', 'SOF PARTY WALK',
             (('叫 Sophie，想继续和她一路看看楼里发生什么', 'r'), ('这趟换人，想再听一位新同伴的路上反应', 'w'))),
            ('Lyle 已在家而桌游当天可继续', 'Lyle 今天还能接着带 Mazes & Wizards。你会开下一场，还是把这回的时间留给楼里的事？', 'TABLE UPD WALK',
             (('开下一场，想听大家怎么接上昨天的故事', 'i'), ('先出去，等想走的那条线查清了再回来', 'g'))),
        ]),
        _slot(6, '手头的钱先留给谁', '比较复用物资、从商店买方便和为以后留钱。', [
            ('Eugene 二楼商店所选商品今日仍可讲价', '在 Eugene 的店里看中一样补给，今天还有讲价机会。你会现在问价，还是直接买？', 'WALK DEV',
             (('问问能不能便宜些，想让剩下的钱多顶一趟', 'y'), ('直接买，正好要出发，不再为差价来回挑', 'g'))),
            ('普通敲门商人有两件实际随机货品', '敲门的食品商人正好卖冷冻蔬菜和巧克力棒。钱只够一样，你会买哪种？', 'WALK MEAL',
             (('买蔬菜，回 33 号还能搭一顿热饭', 'b'), ('买巧克力棒，下楼路上就能补一口', 'g'))),
            ('房东开口收可支付的下一笔租金', '房东又问到下一笔租金。你刚好凑齐，会现在交，还是把钱留给公寓里眼下的安排？', 'WALK UPD',
             (('先交，想把这段房东的事推过去', 'g'), ('留着，店里还有更急着补的物资', 'y'))),
        ]),
        _slot(7, '在客厅放松一下', '比较记住老游戏、补看同伴反应与选择小游戏。', [
            ('家用书架上两款初始卡带在第十五天前可用', '电视旁有 Super Jumplad 和 Madwheels 97。你会先玩跳台，还是先上赛车？', 'HOME GAMES WALK',
             (('先跳台，已经上手的几步想一次接顺', 't'), ('先赛车，想换个节奏跑上几圈', 'i'))),
            ('拾到填字册可在家消磨时段且仍有日常可办', '拿回填字册后，客厅已经可以做填字。你今晚会做一轮，还是留在电视前继续熟悉的卡带？', 'HOME WALK GAMES UPD',
             (('做填字，想试试脑子里能不能对上它的词', 'p'), ('打熟悉的卡带，想自在待一会儿', 'h'))),
            ('已收游戏藏品且 Dan 可在客厅聊时', 'Dan 已经住进来了，你也找回了新的游戏卡带。你会先问他这套收藏怎么样，还是直接挑一盒玩？', 'GAMES WALK PARTY',
             (('先找 Dan 聊聊，想听他怎么看那些游戏', 'r'), ('先挑一盒开机，想自己试一下再说', 'i'))),
        ]),
        _slot(8, '出门前后怎么走', '比较逛眼前的地方、照顾已有任务和选择下一层。', [
            ('三楼门厅和贩卖机已有路线且有够用零钱', '刚从 33 号出来，楼道贩卖机就在前面。你会先买袋薯片，还是留零钱直接下楼？', 'HOME WALK DEV',
             (('先买，下楼走久了还可以拿出来吃', 'y'), ('先下楼，想把零钱留给 Eugene 那边的补给', 'g'))),
            ('二楼已探索且可以下到一楼', '二楼已经能逛，一楼路线也通了。你会先下去看看，还是把 Eugene 这一层没走过的地方补完？', 'WALK DEV',
             (('先去一楼，想知道楼梯下面是什么样', 'w'), ('先清一清二楼，免得有能用的物资漏了', 'c'))),
            ('游戏设置可调整动画地砖且当前在公寓过道', '地砖动效能单独关掉。走廊看得眼花时，你会关掉，还是留着看完整的画面？', 'UPD WALK',
             (('关掉，想更清楚地看出路标和门', 'navigation_information_review'), ('留着，走廊动起来让我更想停一下看看', 'a'))),
        ]),
        _slot(9, '楼里最想回到哪一刻', '比较居住感、场地变化和可重复的生活动作。', [
            ('第一次走回带有熟悉门垫的 33 号', '第一次从走廊回到有熟悉门垫的 33 号，你先记住的是回到家的感觉，还是楼道跟家里差得多远？', 'HOME DEV PC',
             (('回到家，好像终于能把刚带的东西放一放', 'h'), ('更记得楼道和客厅的反差，短短几步像变了地方', 'a'))),
            ('和 Sybil 在隔墙对话再见新楼层', '隔着墙听 Sybil 说话的头几次，你更记得她愿意陪 Sam 聊，还是她讲的楼里新情况？', 'HOME SAVE UPD',
             (('记得有人还愿意说几句话，这事本身就挺重要', 'r'), ('记得她说的新情况，后来遇到时想起这句', 's'))),
            ('33 号冰箱前烹饪出现新的生活互动', '第一次给住进来的几个人做一顿饭，回想时你先记得大家坐一起，还是发现做饭真能练熟？', 'PC MEAL HOME UPD',
             (('记得一起吃，像是 33 号真的住了一屋人', 'r'), ('记得练熟之后，出门前的准备一下顺了', 't'))),
        ]),
        _slot(10, '邻居熟了以后才看出来的事', '比较共同经历、人物反差和能继续帮忙的事。', [
            ('找到 Joel 的 Fuzzy 后有玩具熊过场', '看到 Joel 抱着 Fuzzy 后，你更记得这个孩子放松下来，还是没想到一只熊会改变那段对话？', 'PARTY WALK UPD',
             (('记得他整个人松下来，突然特别像个普通小孩', 'r'), ('记得那个物件前后的差别，之前没觉得它会这么重要', 'p'))),
            ('Sophie 住进 33 号后开始找不同的弹珠', 'Sophie 住下后会捡来弹珠。你更记得这些弹珠，还是她刚来到公寓和后来熟起来的变化？', 'UPD SOF WALK',
             (('会，想起她从门口来的时候和后来熟起来的变化', 'r'), ('更常想起弹珠，她拿回来时我会看看有什么新种类', 'c'))),
            ('桌游有多位住户在后续会话中可以插话', 'Mazes & Wizards 多玩了几晚后，你更记得 Lyle 编的故事，还是其他住户插话时大家的反应？', 'TABLE UPD',
             (('记得 Lyle 怎么把几晚的故事连在一起', 's'), ('最记得有人突然插一句，整个桌子都热闹了', 'r'))),
        ]),
        _slot(11, '哪件小东西最能想起这栋楼', '比较小道具用途、小游戏体验和房间布置。', [
            ('回过卧室后实际照料多天的盆栽', '回想 33 号窗边的盆栽，你记得最多的是每天顺手照料，还是它几天后长成的样子？', 'HOME PLANT WALK',
             (('记得每天照料，有件很小的事还可以按自己的节奏做', 'h'), ('记得它后来长成什么样，外面的变化也碰到了屋里', 'a'))),
            ('游戏卡带能被收进家用架并打开时的画面', '想起捡到新卡带回家的时刻，你更喜欢把书架添满，还是第一次看到电视里的游戏画面？', 'GAMES WALK HOME',
             (('喜欢架子上添了新东西，能一盒盒数过来', 'c'), ('喜欢开机那一刻，不知道会玩到什么类型', 'i'))),
            ('三楼避风与较深楼层场景的像素背景对照', '第一回从三楼走下去，你更记得二楼的店和住户，还是那些灯光和墙面慢慢变样的走廊？', 'PC DEV WALK',
             (('记得二楼住着的人，想到他们怎么在这儿过日子', 'r'), ('记得走廊的颜色和光，转个弯就有另一种感觉', 'a'))),
        ]),
        _slot(12, '最后一天之后想留下些什么', '比较经历所有时间、看后续与选择不同流程。', [
            ('普通熬过 15 天结局前门边能稍候', '等满十五天，Sam 站到门边时，你更挂念门外后来会怎样，还是这扇门里一起住过的人？', 'END UPD DEV',
             (('想知道外面让这栋楼变成了什么样', 'w'), ('先想的是那些一起吃饭、在门口说过话的人', 'r'))),
            ('在任意通关后可另起 Explorer 或 Survivor', '走过一轮，再开新档时你更想用 Explorer 补住户故事，还是保留 Survivor 的存档限制再试一次？', 'PC SAVE DEV WALK',
             (('选 Explorer，想把之前没来得及理的住户故事读完', 's'), ('选 Survivor，想看看重新安排出门会走到哪里', 'k'))),
            ('回看 33 号住户与昼夜忙碌的十五天', '回想桌上的日历，你更记得有一天忙得把事情都排满，还是某天只想在 33 号多待一会？', 'HOME DEV END',
             (('记得排满的那天，回家才发现做了好多事', 'y'), ('记得在公寓里没急着出门的那天', 'h'))),
        ]),
    ],
    notes=(
        'Steam 仍以 Look Outside 为正式名，使用原版英文人名。即时存档只放在 Explorer 普通可存情境。'
        'Survivor 和 Cursed 分别依据实际危险条限制。第 15 天题不依赖停用的填字和游戏机。'
    ),
)]
