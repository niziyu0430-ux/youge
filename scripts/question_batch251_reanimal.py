"""REANIMAL (Steam 2129530): authored scenarios for the Windows base game."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {
        **source('REAN251_' + key, title, url, kind, supports, limits),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source('STEAM', 'Steam 简中商店：生灵重塑 Windows 本体',
            'https://store.steampowered.com/app/2129530/REANIMAL/?l=schinese',
            'official_product', '简中正式商品名与原生 PC 系统要求|徒步与海上探索|单人、本地与在线双人合作、同一镜头',
            '核对 Windows 本体。试玩、好友通行证是进入方式，无须把它们当独立主线或付费内容。'),
    _source('WORLD', 'THQ Nordic Windows 官网：角色、探索与镜头',
            'https://reanimal.thqnordic.com/US/win', 'official_product',
            '兄妹找寻失踪的朋友|船上和陆地探索、线性段落与开放水域|共享导向式镜头与留白叙事',
            '本题包只覆盖本体章节；官网列有后续扩展，扩展情节不入题。'),
    _source('HANDS', 'PlayStation Blog 全游戏第一手实玩',
            'https://blog.playstation.com/2026/02/11/reanimal-hands-on-a-haunting-co-op-platformer-built-on-trust-timing-and-fear/',
            'firsthand_gameplay_reference',
            '开场海上红灯、捞起妹妹|单人 AI 跟随、托举与滚筒开关|手摇轨道车找轮子、冰淇淋车铃声、电影院与检查点',
            '只取 PC 本体共用关卡和游戏行为；不沿用 PlayStation 键位、震动或平台特性。'),
    _source('PCPLAY', 'PC Gamer 正式版实玩：同一镜头与兄妹配合',
            'https://www.pcgamer.com/games/horror/reanimal-review/', 'firsthand_gameplay_reference',
            '单人由玩家控制哥哥，妹妹由游戏接手|双人时可由另一名玩家操作妹妹|固定视角参与探索与叙事',
            '游戏取舍在本体对应场景内发生。没有朋友同玩也可回答含游戏同伴的题。'),
    _source('INTRO', 'GamesRadar+ 前段实玩：厂区遇见戴面具的朋友',
            'https://www.gamesradar.com/games/survival-horror/reanimal-is-as-deliciously-morbid-as-little-nightmares-and-comes-from-the-original-creators/',
            'firsthand_gameplay_reference', '工厂与栅栏后的孩子|废弃场景的尺度和共用开场画面',
            '前段试玩只核对同在正式本体的地点和镜头，由 PlayStation 正式版实玩交叉。'),
    _source('ROUTE', 'PowerPyx 原版流程实玩索引：第 1 至 6 章',
            'https://www.powerpyx.com/reanimal-all-collectible-locations-guide/',
            'firsthand_gameplay_reference',
            '第1章大管子、开关旁椅子、柜间密室、轨道岔口、隧道墙缝|第2章柜台后猪面具、影院锁门与海报、游乐场沙发|第3章洪水村镇、巴士站、旅馆附近岔水路|第5章牵绳过缺口、小钢琴|第6章沉船、潜水头盔与海边暗路',
            '只核对道具同场、交互和可达位置，不采成就数量、特殊收集跨存档条件或任何伤害流程。'),
    _source('RECORD', 'Steam PC 玩家实机录像整理：本体段落时间戳',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3672345614',
            'firsthand_gameplay_reference',
            '本体章节 1 至 3 的杆车、影院和积水镇路线|操场沙发、车站、卷帘门后面具与场内海报|章节重玩入口',
            '只和本体前段时间戳及已查流程比对；不引入 The Prisoner 扩展场景或存档技巧。'),
    _source('MASK', 'Neoseeker 本体实玩：面具菜单和两个角色',
            'https://www.neoseeker.com/reanimal/All_Collectibles', 'firsthand_gameplay_reference',
            '暂停菜单装配已收集面具|角色可分别换面具|过管道后的柜子、首章面具',
            '只采用已拾取和实际可选的面具，不要求预购、豪华版或额外付费。'),
    _source('ACH', 'Steam 官方本体成就列表',
            'https://steamcommunity.com/achievements/2129530', 'official_achievement_list',
            '本体可收集面具、海报与隐藏雕像|可坐下休息|本体隐藏棺椁与秘密结局|船行距离目标',
            '只作本体行动类别的核对；不按完成率、固定数量或者奖杯来定义玩家偏好。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'source_ids': ['REAN251_' + key for key in references.split()],
            'modes': [],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'options': [
                {'id': identifier, 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for identifier, (label, signal) in zip('ABCD', options)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按本人在游戏中已有的进度和亲自体验选择。兄妹二人互助不代表需要真人队友。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


QUESTIONS = [
    _slot(1, '船往哪里开', '比较顺着画面指引走、临时停留和查看周围空间。', (
        ('黑海上的红灯', '开场只有哥哥和小船。黑海上冒出第一盏红灯。你会立刻驶过去，还是先转一下船头？', 'HANDS WORLD', (
            ('对准红灯直接过去，看它指向什么', 'stated_objective_progress'),
            ('先转一圈，看近处还有没有亮光', 'w'),
        )),
        ('雾里开到旅馆前', '洪水淹了城镇。船前面是旅馆，右边还有一道能进去的水路。你先往哪边？', 'ROUTE WORLD', (
            ('往旅馆去，先接上眼前路线', 'stated_objective_progress'),
            ('拐进右边，看水路后头通到哪里', 'w'),
        )),
        ('要在积水镇靠岸吗', '船开到积水镇的沙滩前。你可以停船进镇，也还能沿水面走。你会先做什么？', 'ROUTE RECORD', (
            ('停船上岸，看看镇里发生了什么', 's'),
            ('先沿着岸边开一小段，留意被水淹住的东西', 'w'),
        )),
    )),
    _slot(2, '绕出去找面具', '区分主线推进、收藏补全和探索可疑空间的优先次序。', (
        ('大管子后的柜子', '过了那根大管子，你进了一排储物柜的房间。有个柜门能开，前面的路也能走。你先选哪处？', 'ROUTE MASK', (
            ('开柜门，看看里面是不是通向别处', 'w'),
            ('先走前面，接着找失踪的朋友', 'stated_objective_progress'),
        )),
        ('人偶房柜台后的小洞', '卷帘门后是人偶房。你发现柜台后有个能挤进去的洞。你会怎么走？', 'ROUTE RECORD', (
            ('钻进去，看看是不是还有漏掉的面具', 'c'),
            ('先沿外面的路走，把注意力放在前方', 'stated_objective_progress'),
        )),
        ('第一架梯子走过之后', '爬上厂区的梯子后，路边还有没走过的外侧平台。你先查平台还是继续找人？', 'MASK INTRO', (
            ('沿平台走到底，想看看墙边还藏了什么', 'w'),
            ('沿眼前的路继续找人', 'stated_objective_progress'),
        )),
    )),
    _slot(3, '坐一会还是接着走', '区分停留感受、追求可选收集和推进主线。', (
        ('开关房里的椅子', '大管子的电源开关在小屋里，电脑旁还有把能坐的椅子。你进门先做什么？', 'ROUTE ACH', (
            ('先按开关，把过大管子的路接上', 'stated_objective_progress'),
            ('先坐一下，留意小屋和管道的动静', 'h'),
        )),
        ('游乐场的沙发与海报', '从影院出来后，你看到游乐场中央的沙发，滑梯后围栏上也有张海报。先去哪？', 'ROUTE RECORD', (
            ('到沙发坐一下，看看空荡荡的游乐场', 'h'),
            ('绕到滑梯后，先把海报收下来', 'c'),
        )),
        ('车站没坐下之前', '站台到了。先坐长椅就能接着等车，旁边柱子还有张没收的海报。你会先做什么？', 'ROUTE RECORD', (
            ('去柱子那儿把海报收完再回来', 'c'),
            ('先到长椅坐下，看看兄妹接下来去哪', 's'),
        )),
    )),
    _slot(4, '找对能动的东西', '比较先找现成线索、观察环境和以具体操作检验想法。', (
        ('轨道车缺零件', '手摇轨道车还缺轮子，周围也没搜过。你先看车身，还是先去找轮子？', 'HANDS', (
            ('沿轨道边找能装回去的轮子', 'stated_objective_progress'),
            ('先看车身缺在哪，再认要找的轮子', 'device_status_review'),
        )),
        ('空地上孤零零的锯', '树林里有个被截过的树干，上面还留着一把锯。你先看锯，还是先看前面的树？', 'HANDS', (
            ('先查看锯，试试能不能和它互动', 'p'),
            ('先看前面挡路的东西，再回来找工具', 'navigation_information_review'),
        )),
        ('轨道车院子里的门', '院子里停着轨道车。有扇门上方亮着灯，另一扇在暗处。两边都走得到，你先看哪扇？', 'ROUTE', (
            ('去亮灯那扇门，顺着场景给的线索找路', 'game_reference_first'),
            ('先看看暗处那扇门，看有没被漏掉的地方', 'w'),
        )),
    )),
    _slot(5, '和同伴过障碍', '区分立即投入联动、为配合确认节奏和先弄清机关反馈。', (
        ('高台前等同伴', '厂区前面有一道靠一个人爬不上去的墙，同伴就在身边。你会先做什么？', 'HANDS PCPLAY MASK', (
            ('过去请同伴托一下，先上高处看看', 'stated_objective_progress'),
            ('先看墙上哪处能落脚，再一起上去', 'navigation_information_review'),
        )),
        ('滚筒和短暂停转', '大滚筒转得太快，同伴能暂时让它停下。在开关旁，你怎么准备过去？', 'HANDS PCPLAY', (
            ('先看它停多久，再找迈过去的时机', 'f'),
            ('先请同伴按开关，亲自试一次停转时机', 't'),
        )),
        ('拴在一起走断路', '断路边，两人被绳子拴在一起。你会先看落脚点，还是先看同伴离你多远？', 'ROUTE', (
            ('先找离两个人都近的落脚点', 'navigation_information_review'),
            ('先挨近同伴，再照彼此靠得到的节奏走', 'stated_objective_progress'),
        )),
    )),
    _slot(6, '下车看还是沿路走', '比较支路探索、可选发现和到达已知目的地的优先次序。', (
        ('过桥后轨道分岔', '坐轨道车过桥后，右手还有一条能步行过去的旧轨。你是留在车上，还是下去看看？', 'ROUTE RECORD', (
            ('下车沿旧轨走一段，看看废车后面', 'w'),
            ('留在车上，先沿现在的轨道往前', 'stated_objective_progress'),
        )),
        ('隧道边的墙缝', '你下轨道车走进隧道，发现墙上有道能挤进去的缝。车还在原来的地方。你先做什么？', 'ROUTE RECORD', (
            ('从墙缝挤过去，看看是不是藏了东西', 'w'),
            ('先回到轨道车上，接着找失踪的朋友', 'stated_objective_progress'),
        )),
        ('沉船旁的沙滩', '你开船经过一艘大沉船。旁边有能靠岸的小沙滩，水路也还能走。现在先去哪里？', 'ROUTE WORLD', (
            ('靠岸，想从近处看看沉船里面', 'w'),
            ('先开船往前，等想查的地方再上岸', 'stated_objective_progress'),
        )),
    )),
    _slot(7, '暗处的动静', '区分留意声源、按画面提示推进与适时等待。', (
        ('冰淇淋车的铃声', '场景外传来冰淇淋车的铃声，你还没看见车。脚下暂时安全。你会先做什么？', 'HANDS', (
            ('在原地听清声音从哪边来', 'navigation_information_review'),
            ('继续往前，想看看这声音会引出什么', 's'),
        )),
        ('进了放映厅', '放映厅闪了一下，过道能走。银幕附近还有声响。进门后你会怎么走？', 'HANDS', (
            ('先慢下来听，看看声音和画面是否对得上', 'f'),
            ('沿看得清的过道往下走', 'navigation_information_review'),
        )),
        ('厂房拐角的追逐', '厂房里刚有东西从镜头外经过。拐角还看不清，退到原来的房间也来得及。你怎么选？', 'INTRO HANDS', (
            ('在拐角等一拍，等前面有动静再决定', 'navigation_information_review'),
            ('先退回已走过的房间，把画面看清', 'survival_status_review'),
        )),
    )),
    _slot(8, '顺路做一件小事', '比较外观表达、试一项现场互动和直接推进。', (
        ('暂停菜单新添面具', '你找到新面具，暂停菜单里已经能换。接着走之前，你会怎么戴？', 'MASK ACH', (
            ('换上看一看，想像它在下一段里的样子', 'a'),
            ('保留熟悉的面具，接着走兄妹这段剧情', 'r'),
        )),
        ('影院铁链门旁的海报', '进了影院，你拿着能开铁链门的剪钳。旁边架上还有张海报。你先做什么？', 'ROUTE RECORD', (
            ('先放下剪钳，去把海报取下来', 'c'),
            ('带着剪钳先把铁链门打开', 'stated_objective_progress'),
        )),
        ('楼梯边的小钢琴', '离开追逐后，你走到楼梯边，旁边有架能弹的小钢琴。你先做什么？', 'ROUTE', (
            ('去弹一下，听听地下这段会是什么响动', 'f'),
            ('直接上楼，先看看前面的出口', 'stated_objective_progress'),
        )),
    )),
    _slot(9, '记住的画面', '辨别记住空间布局、音画表现与角色关系的投入。', (
        ('兄妹第一次同框', '回想哥哥把妹妹拉上船的开场。你那时更留意画面里的哪一处？', 'HANDS WORLD', (
            ('海面上那点红光是怎么把目光引过去的', 'a'),
            ('妹妹上船后的反应和哥哥接下来的动作', 's'),
        )),
        ('厂房架子和高差', '回想第一次进大厂房，你曾为什么特意慢下来？', 'INTRO HANDS', (
            ('想看清巨大设备和两个孩子放在一起的画面', 'a'),
            ('想认清脚下和上层平台哪边能过去', 'navigation_information_review'),
        )),
        ('电影院里黑下来的那一刻', '回想你走进放映厅那次，什么细节让你暂时没往出口走？', 'HANDS', (
            ('想看银幕和座椅间的影子会怎么变', 'a'),
            ('想听清刚才的声响是不是来自放映厅', 'f'),
        )),
    )),
    _slot(10, '追过后还想回去吗', '记录实际重玩或多停了一会时的目的。', (
        ('通关后重新选章', '回想你在本体里选已开放章节重玩的一次。你回去主要是想做什么？', 'RECORD ACH', (
            ('补那一章里漏掉的海报或面具', 'c'),
            ('重走记得的那段，看看是否会读出新的剧情', 's'),
            ('再过一次曾经卡住的机关，想练熟那一步', 't'),
        )),
        ('落脚失败后重来', '回想游戏把你送回近处检查点的一次。你从那里起步时做了什么？', 'HANDS PCPLAY', (
            ('照刚才的路线重试，专门调整起跳的时机', 't'),
            ('先在原地看上一眼，再决定这次从哪儿过', 'navigation_information_review'),
        )),
        ('坐过的椅子', '回想厂区开关屋或游乐场里，确实坐下一次之后。你接下来怎么走的？', 'ROUTE ACH', (
            ('多等了一会，想待在这段追逐之间的安静里', 'h'),
            ('很快起身，想去看看后头还藏着什么', 'w'),
        )),
    )),
    _slot(11, '兄妹一路找人', '区分环境线索、角色视角与自己操作的投入。', (
        ('栅栏后的孩子', '回想在厂区管道栅栏后碰到戴面具的孩子。哪一件事更像你的反应？', 'INTRO HANDS', (
            ('记下他跑向哪边，想找路跟过去', 'navigation_information_review'),
            ('记住他见到兄妹时的反应，猜他们过去认识多久', 's'),
        )),
        ('已经找过几个朋友', '回想你和兄妹一路找朋友时，哪件事曾让你愿意多花点时间？', 'STEAM WORLD HANDS', (
            ('想弄清已遇见的朋友为什么不肯留下来', 's'),
            ('多试一次托举，想弄懂两人怎么配合', 't'),
        )),
        ('跟着熟人过机关', '如果你和朋友一起玩过，回想一人等开关、另一人过障碍的那次。你实际先做了什么？', 'STEAM HANDS PCPLAY', (
            ('先和朋友商量谁站哪边，再一起开始', 'o'),
            ('先做自己拿手的那一段，让对方看反应再跟', 't'),
        )),
    )),
    _slot(12, '藏起来的东西', '区分补收集、看场景细节与沿发现追剧情。', (
        ('找到的第一张海报', '回想第一次发现墙上能收的海报时，你留在那儿主要想看什么？', 'ACH RECORD', (
            ('看附近还有没收的海报，想把这一段多搜一遍', 'c'),
            ('看看它画的东西跟这个地方有什么关系', 's'),
        )),
        ('墙后点过的蜡烛', '回想你穿过墙缝找到藏起来的雕像时。是什么让你停下来？', 'ACH ROUTE', (
            ('想把没点过的雕像也找出来', 'c'),
            ('想看看点灯后，这个小房间是什么样', 'a'),
        )),
        ('见到面具之后', '回想你在厂区柜子或人偶房身后找到面具的一次。你拿起它后做了什么？', 'MASK ROUTE', (
            ('打开面具菜单，给兄妹试试不同外观', 'a'),
            ('收下它后接着查附近，想再找一件漏掉的东西', 'c'),
        )),
    )),
]


PACKS = [pack(
    'reanimalpc251', '生灵重塑', ['steam-2129530'],
    'Windows 本体：同一故事可单人或双人，包含徒步、船行与环境谜题', QUESTIONS,
    notes=(
        '单人游戏同伴与双人都可回答协作过关题。遇到专问真人朋友或未到章节的情境，可替换。',
        '核对的是 Steam 本体的关卡，面具仅问本人收集过的道具。',
    ),
)]
PACKS[0]['author_review'] = 'source_checked_and_editorially_revised'
