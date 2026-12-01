from question_authoring import SIGNALS, pack


PREFIX = 'DND318130'
GUIDE = 'https://www.trueachievements.com/game/Doom-and-Destiny/walkthrough/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Heartbit Interactive Steam 初代简中页', 'https://store.steampowered.com/app/318130/Doom__Destiny/?l=schinese', 'developer', '原生 Windows、中文界面字幕、四人小队、可换队长、飞天意面神与独立后作。', 'Steam 商品名仍使用英文。'),
    reference('BUILD', 'Steam Windows 初代 public 9998911', 'https://steamdb.info/app/318130/depots/', 'store_build_history', '2022-11-23 默认 Windows 构建，初代商店包。', '原始 Xbox 上市时间与 Steam 发行分开。'),
    reference('NEWS', 'Heartbit Steam 初代补丁和作品区分', 'https://steamcommunity.com/app/318130/allnews/', 'developer', 'Patch 2.0.5、四人名字、初代和 Advanced 商店分开、2025 留售公告。', '不把 Advanced 或 Worlds 的玩法放进题。'),
    reference('ACH', '初代 Steam 游戏内成就', 'https://steamcommunity.com/achievements/318130', 'developer', '空箱、学招、三种交通、矮人、指环、意面神与秘密进度。', '以这一个 App 的触发说明为准。'),
    reference('CN', '中文产品库中的同作别名', 'https://ku.gamersky.com/2024/e-yun-yu-ming-yun/', 'community_catalog', '《厄运与命运》同指 Heartbit 初代 Doom & Destiny。', '仅作中文检索证据，官方 Steam 英文标题仍保留。'),
    reference('PC', 'Windows 初代完整实机的红戒章节', 'https://www.youtube.com/watch?v=Yz4i0Ss4Yms', 'firsthand_gameplay', 'PC 初代、四色戒指、矮人、金属以及通关后区域。', '只核实相同初代的玩法。'),
    reference('INTRO', 'Steam 初代第一章逐屏实测', 'https://steamcommunity.com/app/318130/discussions/0/135512104778114183/', 'firsthand_gameplay', '本杰明家门口、信箱、空箱、抽屉食品、地窖绳子和红钥匙。', '取实际可交互物件及剧情。'),
    reference('CH1', '初代同作第一章实测', GUIDE + '3', 'firsthand_gameplay', '开场、难度菜单、地窖石像、红钥匙、日志和隐藏收藏。', 'Xbox 对应章，和 Steam 逐屏实测或成就互证。'),
    reference('CH2', '初代同作第二章实测', GUIDE + '4', 'firsthand_gameplay', '马古芬城镇、城镇博物馆的对话、旅店、教招、河镇和国王桥。', 'Xbox 对应章，按本体地区和 PC 技能清单交叉。'),
    reference('CH3', '初代同作第三章实测', GUIDE + '5', 'firsthand_gameplay', '塞尔达森林、仙女、宝物、奥卡里那笛、拼水上木箱、错误先生的钥匙、比力神符。', 'Xbox 对应章，按初代 PC 地图与同名技能交叉。'),
    reference('CH4', '初代同作第四章实测', GUIDE + '6', 'firsthand_gameplay', '死亡山矮人、下雪山道、主路和通往绿管道的剧情。', 'Xbox 对应章，只取初代虚构地点。'),
    reference('CH7', '初代同作第七章实测', GUIDE + '9', 'firsthand_gameplay', '矮人寻回、雪镇和鸣钟一带、奈杰尔的塔、主线收尾。', 'Xbox 对应章，与 Steam 导航及成就互证。'),
    reference('POST', '初代同作通关后实测', GUIDE + '10', 'firsthand_gameplay', '查看日志、河镇披萨人回岗、绿洲训练师、星座塔与灯塔寻宝。', 'Xbox 对应章，仅采用 Windows 实机和 Steam 成就共同证明的内容。'),
    reference('QUESTS', '初代同作青铜至金星支线实测', GUIDE + '11', 'firsthand_gameplay', '日志统计、13 类分档支线、蓝屏、冬季系列和鸟类奖励。', 'Xbox 对应章，与 Windows 成就和 PC 日志交叉。'),
    reference('POWER', 'Windows 角色技能与 PP 清单', 'https://steamcommunity.com/sharedfiles/filedetails/?id=1163921626', 'firsthand_gameplay', '每位角色独立技能、学习地点、主动被动及 PP 字段。', '只使用 Steam 社区初代的记录。'),
    reference('LEAD', 'Windows 初代队长与对话实测', 'https://steamcommunity.com/app/318130/discussions/0/523897653318242538/', 'firsthand_gameplay', '麦克与仙女、弗朗西斯与桥上住客、约翰尼与矮人三项队长对话。', '保留独立角色名，不借用 Advanced 的职业。'),
    reference('MAP', '初代 Windows 全局地图实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=507015363', 'firsthand_gameplay', '王国、河镇、岛屿、沙漠、精灵与雪镇交通。', '原版地表图，不是 Worlds 沙盒。'),
    reference('FLIGHT', '初代 Windows 小船、帆船、热气球实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2884616310', 'firsthand_gameplay', '本体交通三次购入、帆船 9999、热气球 50000。', '仅采实际游戏内的支付与地图变化。'),
    reference('METAL', '初代 Windows 传说金属实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2884648883', 'firsthand_gameplay', '九个材料、金字塔、岛屿及矮人聚居地。', '只采收藏与兑换经历。'),
    reference('DWARF', '初代 Windows 七个矮人实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2884621542', 'firsthand_gameplay', '找齐七位的实际地图和对话。', '没有队友招募玩法。'),
    reference('DOC', '初代 Windows Insano 博士三次见面实测', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2884604714', 'firsthand_gameplay', '博士会面地点、秘密与对应 Steam 成就。', '仅采用剧情记忆及探索。'),
    reference('PASTA', '初代 Windows 飞天意面神实机', 'https://www.youtube.com/watch?v=YJQW7FvT-kQ', 'firsthand_gameplay', '最终可选意面神、世界内容及本体收集。', '仅使用见面与造型的回顾。'),
]


SLOTS = [
    ('本杰明家和地下室怎么逛', '测开场自由探索时先关注细节还是推进。', [
        ('刚到本杰明家，信箱还能点，门口也有人等着进屋。你先看一眼信箱，还是进屋找人？', 'INTRO CH1',
         [('先看信箱，说不定一上来就在埋梗', 'i'), ('先进屋，想知道今晚的跑团怎么开场', 'g')]),
        ('本杰明家的地窖能开一段教程。你会听它把跑团规则讲清楚，还是省掉教程自己试？', 'CH1 INTRO',
         [('听一遍，想弄清地窖里这套规则再上手', 'y'), ('自己试，想边走边发现能做什么', 'i')]),
        ('到马古芬城镇的博物馆，里面还有一段人物对话。你会进去把它听完，还是先出城上大地图？', 'CH2 MAP',
         [('听完，旅行时我挺喜欢看本地人聊些什么', 'o'), ('先出城，想趁刚有地图四处看看', 'w')]),
    ]),
    ('临时换队长还是接着走', '三处初代限定对话分别检验换人试探意愿。', [
        ('在塞尔达森林碰见仙女。你会让麦克领队聊聊，看看能否学到治愈歌，还是让现任队长继续带路？', 'LEAD CH3 POWER',
         [('换麦克，想试试仙女是不是认人', 'i'), ('队长先不换，继续找公主那条路', 'g')]),
        ('国王桥边有人躲着。队长不是弗朗西斯，你会换他去搭话，还是先过桥逛河镇？', 'LEAD CH2 POWER',
         [('换弗朗西斯，想看看会不会冒出特殊对话', 'i'), ('先过桥，去看看河镇街上的人', 'w')]),
        ('在死亡山南面的树林碰见矮人。你会让约翰尼当队长再来聊一次，还是先往山里走？', 'LEAD CH4 DWARF',
         [('让约翰尼去聊，这个独处的矮人让我在意', 'o'), ('先往山里走，想顺着现在这段剧情看下去', 's')]),
    ]),
    ('镇上这一趟先花哪笔', '比较学习、恢复和囤货的实际金币选择。', [
        ('从马古芬的城堡出来，金币只想花一笔。你先在城镇旅店让全队住一晚，还是去找城里的老师学技能？', 'CH2 POWER STEAM',
         [('先住一晚，回满了再考虑接下来去哪儿', 'h'), ('先学新招，想早点看看角色多了什么本事', 'i')]),
        ('到了河镇，一条街上既有装备店也有教技能的人。钱只够先买一样，你现在逛哪边？', 'CH2 POWER STEAM',
         [('先看装备，换掉一个人身上一直穿着的旧货', 'g'), ('先找老师，我更想看看河镇教什么新招', 'i')]),
        ('要离开城镇去走大地图了，手里有一笔余钱。你想在杂货店多备些食物，还是留钱给下一处技能老师？', 'CH2 POWER STEAM',
         [('多备食物，在路上不用总惦记还剩多少', 'y'), ('留着，想到没见过的镇子再决定怎么花', 'w')]),
    ]),
    ('谜题和岔道的优先级', '让玩家在可选的地图交互和当前路线上作决定。', [
        ('本杰明的地窖里，有座像是能挪动的石像。你会停下来推推看，还是先去找红钥匙？', 'INTRO CH1 ACH',
         [('先推推看，这座石像和旁边的都不太一样', 'i'), ('先找红钥匙，想知道门打开以后是什么地方', 'g')]),
        ('塞尔达森林的浅水格子摆得像个箭头。你会照它指的方向查看，还是继续去奥库斯的地盘？', 'CH3 MAP ACH',
         [('去看看，地形刻意摆成这样让我好奇', 'i'), ('继续走，我正想把这段救公主的剧情接上', 'g')]),
        ('奥库斯那一段，你已经能往主门方向走，另一条岔路还有奥卡里那笛的宝箱。你先去哪边？', 'CH3 ACH',
         [('先找笛子，想看看这段还埋了哪些塞尔达梗', 'c'), ('先走主门那边，更想知道公主这事怎么收场', 'g')]),
    ]),
    ('新路打开后先去哪', '用三种实际交通选择开图方式。', [
        ('攒够买第一艘小船的钱了。你现在就买，想看看水上能去哪，还是先把钱留给队伍补给？', 'FLIGHT ACH CH7',
         [('先买小船，得自己划过一趟才知道能去哪里', 'w'), ('先补给，把当前这队安顿好再出水路', 'q')]),
        ('拿到能出海的帆船后，近岸还有地图没看，远处也有岛。你的第一趟会怎么走？', 'FLIGHT MAP POST',
         [('贴着近岸逛，先把眼熟的海岸补一遍', 'q'), ('直奔远岛，想知道离开大陆后能碰到什么', 'w')]),
        ('商人要五万金币才卖热气球。这笔钱也够学不少招，你先买气球，还是继续逛地上的老师？', 'FLIGHT POST ACH',
         [('买气球，想越过地图上一直到不了的地方', 'w'), ('先学招，更想把现在这几个角色玩得顺手', 'p')]),
    ]),
    ('追日志进度还是跟剧情走', '用三条进度记录考察是否愿意回头收尾。', [
        ('日志里已经有一颗支线青铜星。你接着去看这一栏的下一档，还是先顺着国王的委托走？', 'QUESTS ACH CH2',
         [('追下一档，想看看银星以后会送什么', 'b'), ('先走委托，我更想知道被误认成英雄之后会怎样', 'g')]),
        ('第一次拿到雪地掉的白皮毛，日志里开了冬季收集。你会留在雪区再逛逛，还是接着去圣莫里亚兹？', 'QUESTS CH4 CH7',
         [('多逛一圈，想顺手把刚见到的收集做上去', 'c'), ('先去圣莫里亚兹，想进镇看下段是什么', 'w')]),
        ('通关后角色还能行动，日志的秘密一栏却没填满。你先回马古芬一带补旧秘密，还是去没到过的海岛？', 'POST MAP ACH',
         [('先补早期秘密，想知道当时到底错过了什么', 'b'), ('先去新岛，最后一个百分比可以慢慢补', 'w')]),
    ]),
    ('技能菜单怎么分配', '检验 PP、法师塔学招和角色成长的不同取舍。', [
        ('麦克的技能比 PP 多，升级后刚能再装一项。你想留给恢复类技能，还是空着等下一个新招？', 'POWER STEAM',
         [('先装恢复，四个人的基本分工顺了就好', 'b'), ('空着等下一项，想遇到新效果再重配', 'i')]),
        ('升级能分配人物属性点。弗朗西斯这次有了新点数，你沿用自己惯用的加法，还是用这一档试试另一项属性？', 'POWER STEAM',
         [('照惯用的路线加，想把现在这一套继续养起来', 'g'), ('试着加到别处，想知道他换种配法会怎样', 'i')]),
        ('去法师塔找到了奈杰尔的老师，菜单里能学集中和魔法护盾。钱只够先学一项，你挑哪个？', 'CH2 POWER',
         [('先学集中，想把他的施法配法再试一遍', 'p'), ('先学魔法护盾，想给这队多留一个保护选项', 's')]),
    ]),
    ('自由时间选哪一件事补', '让无通关经验者仍可替到具体的中段和探索入口。', [
        ('在森林的屋里翻到了那个名字缺失的住客的钥匙。你会现在绕回他的房子看看，还是先按主线穿过森林？', 'CH2 CH3 MAP',
         [('带钥匙回去，前面那扇打不开的门一直记着', 'b'), ('继续穿森林，想先把眼前这段故事接上', 'g')]),
        ('已经接了找七个矮人的事。下一趟你先回记得有线索的教堂，还是在圣莫里亚兹接着探？', 'DWARF CH7 ACH',
         [('去教堂，想先确认自己记下的这个地方', 'q'), ('接着在雪镇探，眼下还有一片地方没弄明白', 'w')]),
        ('有热气球以后，传说金属能去西南小岛拿，也能去沙漠金字塔找。你会先飞去哪边？', 'METAL FLIGHT MAP',
         [('先到小岛，想看看那座像月球表面的岛', 'w'), ('先看金字塔，喜欢进建筑里一层层找', 'i')]),
    ]),
    ('四个人进了游戏后最记得什么', '回顾四人组、马古芬和跨章节反差。', [
        ('四个人原本去本杰明家跑团，后来真走进了奇幻世界。你更记得刚到朋友家的样子，还是四个人忽然真有了各自的角色？', 'INTRO CH1 STEAM',
         [('朋友家那一段，很像真有人约了局跑团', 'o'), ('角色分工，换个世界以后也认得出谁是谁', 'r')]),
        ('马古芬国王让这四个外来人去救佐娅公主。你更记得被当成英雄时那股荒唐劲，还是他们确实一路把委托做下去？', 'CH2 CH3 STEAM',
         [('被认成英雄那一刻，几个人的处境太荒唐了', 'a'), ('一路去找公主，这帮人还真把事情接过去了', 's')]),
        ('小丑交给队伍大地图时，城堡任务也刚开始。你印象更深的是第一次打开大地图，还是城里这套一本正经的英雄任务？', 'CH2 MAP',
         [('大地图，才看见原来还有那么多地方能逛', 'w'), ('那套委托，回想起来越正经越好笑', 'a')]),
    ]),
    ('哪种编排最合你胃口', '回顾可直接辨识的原作玩笑和布景。', [
        ('本杰明家藏的箱子打开居然什么都没有，Steam 还给成就。你喜欢的是空箱的玩笑，还是小角落也被游戏记下来？', 'INTRO CH1 ACH',
         [('空箱的玩笑，本来真的以为藏了好东西', 'a'), ('有成就那一下，之前绕过去翻这个箱子也算数', 'b')]),
        ('走过塞尔达森林后，你更喜欢地上的绿卢比，还是两枚符物拼成比力神符才开门的玩笑？', 'CH3 MAP ACH',
         [('绿卢比，看一眼就知道在和谁打招呼', 'c'), ('拼成比力神符，我更喜欢梗直接做进关卡里', 'i')]),
        ('如果遇见过飞天意面神，你更记得它第一次出现的模样，还是游戏真给这只面条怪留了通关后的内容？', 'PASTA STEAM ACH',
         [('它现身的那一眼，拿意面当本体就够好笑了', 'a'), ('留了整段内容，想不到这个玩笑还能接着玩', 'i')]),
    ]),
    ('后来为什么又去收集', '用跨地图收藏、最后一项和新能力回顾动机。', [
        ('能坐热气球到后来，你更惦记第一次落到原本不通路的地方，还是拿它飞去找那些没找齐的东西？', 'FLIGHT METAL MAP ACH',
         [('头一次落地，地图边角能进去这件事最开心', 'w'), ('飞去补东西，好几处曾经看见却够不到', 'b')]),
        ('找矮人的路上，你更记得教堂里会眨眼的那个，还是看见寻回的矮人陆续出现在原来的聚居地？', 'DWARF CH7 ACH',
         [('会眨眼的那个，以为只是个静物时最有趣', 'i'), ('陆续回来的样子，绕几趟总算把他们聚到一起', 's')]),
        ('交齐传说金属回矮人那边后，你更记得换到最后那批装备，还是集齐前曾绕去找过的金字塔、小岛和高塔？', 'METAL MAP ACH',
         [('换到装备，全套材料终于有了实在的回报', 'b'), ('跑过那些地方，旅程本身更容易想起来', 'w')]),
    ]),
    ('再开档还想重温哪一段', '反映长线故事、角色成长和额外内容为什么耐玩。', [
        ('后来查看日志，你更喜欢追那几颗还欠着的支线星，还是想把没遇到的 Insano 博士会面补一遍？', 'QUESTS DOC ACH',
         [('追支线星，进度一档档跳上去比较痛快', 'q'), ('补博士的会面，想知道漏掉的那次说了什么', 's')]),
        ('角色学了一大堆技能后，你回想时更在意第一次给四个人配出顺手的一套，还是学会数的成就一路逐个亮？', 'POWER ACH STEAM',
         [('那套顺手的搭配，几个人的分工从那时才好玩', 'p'), ('一路亮的成就，每补上几个就很有进展感', 'b')]),
        ('回看四色魔法戒指，你更记得重新找地方升级手上那枚，还是四枚聚在一起终于像一整套？', 'PC POST ACH',
         [('追着一枚找升级的那段，容易想起在哪儿绕过路', 'w'), ('成套的一刻，这种从第一枚凑到四枚的事有意思', 'c')]),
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
            'interpretation_boundary': '按 Steam Windows 初代 Doom & Destiny 作答。进度未到可以换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.doom-and-destiny', '厄运与命运', ['steam-318130'],
    'Heartbit Interactive Steam Windows 初代本体（public 9998911）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 官方名 Doom & Destiny，简中界面和字幕，《厄运与命运》是中文检索名。',
           '按初代小队、地窖、森林、雪镇、交通和通关后地图出题。Steam 361040 Advanced、953690 Worlds 都是独立后作。',
           '角色和场所的简明中文写法用于指认，技能可对照题源中的初代英文原名。'),
)]
