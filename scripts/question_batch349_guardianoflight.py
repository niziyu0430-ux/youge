"""Dedicated original Steam Windows questions for Lara Croft and the Guardian of Light."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/35130/Lara_Croft_and_the_Guardian_of_Light/?l=schinese'
OFFICIAL = 'https://www.tombraider.com/products/games/lara-croft-and-the-guardian-of-light'
WALK = 'https://tombraiders.net/stella/walks/LCGOLwalk'


def source(key, title, url, fact, limit, kind='firsthand'):
    return dict(id=f'LCGOL_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · 35130 Windows 本体', STEAM,
           '2010 年 Windows 独立游戏，含单人和同屏双人；商店中文宣传采用《劳拉与光之守护者》，中文评论过 50。',
           'Steam 本体语言未列简中。排除移动移植、续作与追加角色或挑战包。', 'official_store'),
    source('STORY', 'Crystal Dynamics · 烟雾之镜和两位主角', OFFICIAL,
           '劳拉与托特克围绕烟雾之镜一起找路，关卡强调等距视角下的发现、平台和合作解谜。',
           '托特克是剧情角色，单人时没有第二个可操控人物。', 'official_product'),
    source('ENDING', 'Crystal Dynamics · 索洛特和托特克的结尾', 'https://www.tombraider.com/lara-croft',
           '官方本作剧情简述确认索洛特自镜中脱出；结尾被重新封印，托特克回到石像状态。',
           '顺序是剧情固定；不问不存在的结局分支。', 'official_product'),
    source('PC', 'Windows PC 实录 · 神庙与收藏标记', 'https://www.youtube.com/watch?v=nx5EXLzkxls',
           '原版 PC 实录按关展示红骷髅、奖励挑战、挑战墓、神器与圣物，包括神庙和神庙外地面。',
           '只用画面见到的 PC 本体场景与物件。'),
    source('ACH', 'Steam · 红骷髅、分数、墓室和两人动作', 'https://steamcommunity.com/stats/35130/achievements',
           'Steam 确认关内十个红骷髅、最高目标分、两人盾牌联合跳、蜘蛛墓的特别地板目标。',
           '成就只供核实既有规则；不要求依赖排行榜或线上。', 'official_store'),
    source('ITEMS', 'Windows 实录资料 · 两神器槽、一圣物槽',
           'https://www.tombraiders.net/stella/walks/controls/LCGOLcontrols.html',
           '背包能换两件神器和一件圣物，固定等距视角；单人劳拉可用托特克的长矛作墙上跳点，双人只有托特克使用它。',
           '仅游戏墙面互动与 UI，不讲投掷实物或现实动作。'),
    source('TEMPLE', 'Windows 单人实录资料 · 光之神庙', f'{WALK}/SP1-Temple-of-Light.html',
           '光之神庙有七个蜘蛛罐、红灯挑战墓、旋转火焰机关和六分钟过关条目。单人金环由劳拉用钩索，圣物栏随刀形圣物解锁提示。',
           '问选择而非完整机关路线。可选挑战和必须推进分开。'),
    source('TEMPLECO', 'Windows 双人实录资料 · 金环、盾和红骷髅', f'{WALK}/CO1-Temple-of-Light.html',
           '双人神庙分别用劳拉钩索和托特克盾牌跨越游戏机关；托特克走钩索可顺路拿红骷髅，盾可以给劳拉垫脚。',
           '明确标作本地双人情境，排除单人使用托特克盾。'),
    source('GROUNDS', 'Windows 单人实录资料 · 神庙外围', f'{WALK}/SP2-Temple-Grounds.html',
           '神庙外围有背包地图、灌木丛和平台上的红骷髅、四个太阳圆盘及其凹槽、瀑布和可绕行的路。',
           '只写游戏地图与解谜，不写真实探索或危险操作。'),
    source('GROUNDSCO', 'Windows 双人实录资料 · 神庙外围瀑布', f'{WALK}/CO2-Temple-Grounds.html',
           '双人外围同样见到瀑布后的红骷髅、路口宝石和太阳圆盘；两人可约好是否绕到瀑布后。',
           '不把单人同一段的攀爬路线强加给双人。'),
    source('SPIDER', 'Windows 单人实录资料 · 蜘蛛墓', f'{WALK}/SP3-Spider-Tomb.html',
           '蜘蛛墓有计时搭桥挑战、大地板的开门踏板和可单独绕收的红骷髅。',
           '只问先找收藏、先通过或换来挑战；不写实际陷阱制造。'),
    source('FORGOT', 'Windows 单人实录资料 · 遗忘之门', f'{WALK}/SP5-Forgotten-Gate.html',
           '骷髅门前有八个圆踏板；单人可收七球自己补最后一块，集齐八球是另一目标；有圆笼与侧路红灯挑战墓。',
           '七球的替代解只写在单人情境中。'),
    source('FORGOTCO', 'Windows 双人实录资料 · 遗忘之门', f'{WALK}/CO5-Forgotten-Gate.html',
           '合作版六球到位时两位角色可各站一块踏板开门；八球仍是独立收集挑战。',
           '六球方案仅限双人，不互换成单人选项。'),
    source('SWAMP', 'Windows 实录资料 · 毒沼的可选支路', f'{WALK}/CO6-Toxic-Swamp.html',
           '毒沼可从绿祭坛边绕红灯挑战墓，蓝光入口通开门地窖；池水退去后可绕去找红骷髅。对应实录分别注明两种模式的共有路线。',
           '只问游戏地图、是否绕路与虚构挑战，不提供现实生存、毒物或急救方法。'),
    source('BRIDGE', 'Windows 单人实录资料 · 回转之桥', f'{WALK}/SP9-Twisting-Bridge.html',
           'L 形转角通向可选红灯挑战墓或主路；金环下可看见红骷髅，也有死路少量宝石和可用地图。',
           '仅使用转向选择，不介绍本体外的关卡。'),
    source('BRIDGECO', 'Windows 双人实录资料 · 回转之桥挑战墓', f'{WALK}/CO9-Twisting-Bridge.html',
           '第一座侧墓里劳拉用金环维持索线，托特克能走线上拿红骷髅；可选侧墓不阻断完成这关。',
           '明确区分双人合作与单人。'),
    source('LAVA', 'Windows 单人实录资料 · 烈焰深处', f'{WALK}/SP10-Fiery-Depths.html',
           '烈焰深处有熔岩平台、红骷髅、五分钟通关奖励和可选挑战墓的面具。',
           '只问玩家已玩过的 PC 地形、奖励和挑战。'),
    source('EXTRAS', 'Windows 单人实录资料 · 要塞结算', f'{WALK}/SP14-Xolotls-Stronghold.html',
           '最后一章有熔岩平台；通关后本体可解锁 Legend 和 Heavy Jungle 服装。',
           '排除 Xbox 头像奖励和付费角色。'),
]


GROUPS = [
    ('光之神庙往哪边看', '常见首章自由路线，替换题按亲玩模式给不同空间互动。', [
        ('入口红灯门或沿台阶走', '光之神庙碰见红灯门。你会进去看挑战墓，还是顺台阶走主路？',
         [('进红灯门，想先看看藏在旁边的机关', 'i'), ('顺台阶走，我想先把神庙主路走通', 'f')], 'PC TEMPLE TEMPLECO'),
        ('单人先看金环或找地面路线', '单人看到金环旁的红骷髅。你先用劳拉的钩索过去，还是暂时留到重玩？',
         [('现在试，想自己把红骷髅那段找出来', 'i'), ('留到重玩，先把这段主路走熟', 't')], 'TEMPLE'),
        ('双人走索先取红骷髅或先回台阶', '托特克走索到了对面。拿到红骷髅后，你们走索回来，还是从台阶绕？',
         [('走索回，想把刚才顺手的配合再做一次', 'b'), ('从另一边绕，想看看落下去哪边接路', 'i')], 'TEMPLECO'),
    ]),
    ('多试一次限时还是接着走', '用本体独立的奖励挑战问时间投入。', [
        ('七个罐子一次走或先过门', '走到七个蜘蛛罐前。你想连跳一次拿奖励，还是先走下一段？',
         [('试连跳，有一串没碰过的小落点想练', 't'), ('先走下一段，想知道房间另一边通到哪', 'i')], 'TEMPLE TEMPLECO'),
        ('蜘蛛墓的搭桥时间和沿路收集', '蜘蛛墓既能挑战限时搭桥，也有骷髅可收。你会先专心搭桥，还是把路上看见的先收了？',
         [('先搭桥，今天就想看计时能不能过', 'f'), ('先收几个，难得这把看见了，想顺路拿到', 'i')], 'SPIDER ACH'),
        ('光之神庙要赶六分钟或进侧墓', '重玩光之神庙，六分钟目标还没完成。到了侧墓门前，你会直接走，还是进去打一段再说？',
         [('先走主路，想把六分钟这项做掉', 'f'), ('进侧墓，想先看上回没解开的那间', 'i')], 'TEMPLE TEMPLECO'),
    ]),
    ('出口开了还要绕吗', '真实可绕开的地图位置、收藏与下一目标。', [
        ('瀑布后意外看到红骷髅', '神庙外围走到瀑布边。你先绕过去找红骷髅，还是去下一处圆盘？',
         [('去瀑布后，想看看水帘挡了什么', 'i'), ('找圆盘，这趟想先把石门那边打开', 'f')], 'GROUNDS GROUNDSCO'),
        ('毒沼退水后的绕路或蓝光洞口', '毒沼的水退了。你想下去找红骷髅，还是先进泛蓝光的地窖？',
         [('下去看看，刚才过不去的地方终于露出来了', 'i'), ('先进地窖，想把开门机关做完', 'f')], 'SWAMP'),
        ('回转之桥对着哪端', '回转之桥的 L 形平台能接两边。你先转去红灯侧墓，还是先接着过桥？',
         [('去侧墓，想知道另外那条边藏了什么', 'i'), ('接主桥，想先把已经找好的路线走完', 'f')], 'BRIDGE BRIDGECO'),
    ]),
    ('遗忘之门怎么收尾', '锁定同一剧情关的踏板、球笼、可选侧路，按单人和双人事实分开。', [
        ('圆笼旁先落球还是再看踏板', '遗忘之门的圆笼里有一颗球。你先把它送回大厅，还是先回大厅看圆踏板还空几块？',
         [('先送球，想试试圆笼转动时球会落到哪', 'creative_edit_trial'), ('先看踏板，想数清还漏了几颗球', 'management_status_review')], 'FORGOT FORGOTCO'),
        ('单人七球开门或找第八颗', '单人找齐七颗球，劳拉也能站进最后一块踏板。你先开门，还是回去找第八颗？',
         [('先开门，想看看骷髅门后那段', 'i'), ('找第八颗，差一颗了想把收集做完', 'f')], 'FORGOT'),
        ('双人分占两个踏板或继续找', '双人带回六颗球。你会和搭档各站一个踏板先开门，还是继续找齐八颗？',
         [('各站一块，想把这次的双人办法先试出来', 'b'), ('两人接着找，想把这一关的八颗一次带齐', 'f')], 'FORGOTCO'),
    ]),
    ('背包空槽装什么', '以两神器和一圣物、真实修改项和触发条判断换装、读资料与保留。', [
        ('石羽加移动或泥猫头鹰加防御', '石羽加速度，泥猫头鹰加防御。背包只空一个神器槽，你先放哪件？',
         [('放石羽，想感受一段跳台跑起来快一点', 't'), ('放泥猫头鹰，想留点余地多看几间房', 'p')], 'ITEMS GROUNDS TEMPLE'),
        ('换圣物或先看进度条', '刚拿到刀形圣物。你先装上跑一段，还是把背包里的作用和屏幕量表先看明白？',
         [('马上装，想看看这关里会多出什么表现', 'creative_edit_trial'), ('先看说明和量表，知道什么时候会亮才好用', 'navigation_information_review')], 'ITEMS TEMPLE'),
        ('上个圣物继续用还是换加速度的', '六分钟挑战拿了加速度的头饰。接下来你想试头饰，还是先留曾经用顺的圣物？',
         [('换头饰，想看看几段老路线会不会走出新感觉', 'creative_edit_trial'), ('留原来那件，下一段还想照熟悉的节奏来', 'p')], 'ITEMS TEMPLE'),
    ]),
    ('低处有东西要不要拿', '明确可跳过的奖励并在三种平台情境中测先后。', [
        ('蜘蛛墓选择踏板或先绕地板', '到了蜘蛛墓的大地板。你先踩开门那块，还是先试着绕一圈收红骷髅？',
         [('先开门，想把出口摆在眼前再说', 'f'), ('先绕去拿，想看看地板每次怎么变', 'i')], 'SPIDER ACH'),
        ('金环下的红骷髅或桥那头', '回转之桥看见金环下面有红骷髅。这趟你会下去收，还是先往桥那头走？',
         [('下去收，想看看画面底下还有什么', 'i'), ('往前走，这一趟想先弄清桥是怎么接的', 'navigation_information_review')], 'BRIDGE'),
        ('双人侧墓的绳上骷髅', '回转之桥双人侧墓里，托特克可以从索线上顺手拿骷髅。你们先拿，还是先去找开圣物小门的办法？',
         [('先拿，刚好已看清那条索线怎么接', 't'), ('先找小门，想把两人进侧墓的目的做完', 'f')], 'BRIDGECO'),
    ]),
    ('进新区先看地图还是走两步', '只对有地图的露天关问实际 PC 画面，不假定墓室有地图。', [
        ('太阳圆盘该放回哪里', '神庙外围捡到一个太阳圆盘。你先翻地图找回蜘蛛墓入口的路，还是沿刚走过的石道往回？',
         [('翻地图，想先把当前的位置对上', 'navigation_information_review'), ('原路走，我还记得刚才拐弯那几块石头', 't')], 'GROUNDS GROUNDSCO'),
        ('毒沼绿光祭坛的两条路', '走到毒沼的绿光祭坛。你先看地图认蓝光地窖，还是往红灯挑战墓的方向走一段？',
         [('先看地图，我想知道地窖在整关的哪边', 'navigation_information_review'), ('去挑战墓，我想先看这条能错过的小路', 'i')], 'SWAMP'),
        ('转角图标或实际桥头', '回转之桥的地图标了转角。到了路口，你先对着地图认两头，还是直接去桥头看它怎么转？',
         [('先对地图，想弄清另外一头会接到哪', 'navigation_information_review'), ('直接去桥头，站到旁边我比较容易看懂', 't')], 'BRIDGE'),
    ]),
    ('下回重玩想办哪件事', '使用本体章节选择和明确的三类奖励目标安排补玩。', [
        ('高分或齐十个红骷髅', '重玩光之神庙。你会优先拿最高目标分，还是专门找齐十个红骷髅？',
         [('追分，看几段宝石能不能都拿到', 'game_recording'), ('找红骷髅，想看看漏掉的都藏在哪', 'i')], 'ACH TEMPLE'),
        ('烈焰深处的面具或计时', '烈焰深处还有侧墓面具和五分钟目标。你今天只补一项，会挑哪项？',
         [('先找面具，我想回去看清那间侧墓', 'i'), ('先计时，想把熔岩平台走得更顺', 't')], 'LAVA'),
        ('换通关服装再看第一关或补后半', '通关开了 Heavy Jungle 服装。你想换上回第一关看看，还是先去补后半漏的圣物？',
         [('换衣服回第一关，想重新看一眼开头的画面', 'a'), ('补圣物，惦记那段看过但没收完整的路线', 'f')], 'EXTRAS TEMPLE LAVA'),
    ]),
    ('记得跟同伴怎样过关', '主问剧情关系，替换分别回顾亲玩单人与亲玩双人。', [
        ('结尾石像与神庙第一次见到他', '你最记得托特克刚醒来，还是结尾重新变回石像？',
         [('刚醒来，想知道两个人第一次见面会走到哪', 'i'), ('变回石像，喜欢那种一起走完才说再见的感觉', 'r')], 'STORY ENDING'),
        ('单人金环手感和墙上跳点', '单人玩到光之神庙的高处，你还记得钩索往上收时的感觉，还是把长矛变成墙上跳点才看懂路？',
         [('钩索，记得屏幕里的位置突然换到高处', 'a'), ('墙上跳点，想起原来路能由自己铺出来', 'creative_edit_trial')], 'ITEMS TEMPLE'),
        ('双人盾牌与绳上配合', '双人最想再演一次的，是劳拉借盾跳高，还是托特克走过劳拉拉住的钩索？',
         [('借盾，最记得要两个人接上同一个时机', 'b'), ('走索，我喜欢把另一人的动作变成自己的下一步', 'r')], 'ACH TEMPLECO'),
    ]),
    ('最认得哪段画面', '以本体场景的色彩和游戏中看得到的空间回顾。', [
        ('外围水帘与熔岩层', '留一张截图，你会选神庙外围的瀑布，还是烈焰深处的熔岩平台？',
         [('瀑布，最想留住水帘遮了后面东西的画面', 'a'), ('熔岩平台，想留那几块落点挤在一起的样子', 'navigation_information_review')], 'GROUNDS GROUNDSCO LAVA'),
        ('城门和八球大厅或回转之桥', '画两笔就能让朋友认出来的话，你会画遗忘之门那排圆踏板，还是回转之桥的 L 形转角？',
         [('画踏板，我还记得哪些位置当时是空的', 'management_status_review'), ('画转角，印象里桥一变方向，画面也像翻一面', 'a')], 'FORGOT BRIDGE'),
        ('红灯与蓝光区别', '毒沼里，你更记得红灯挑战墓，还是蓝光地窖？',
         [('红灯，一看见就想绕进去看看', 'i'), ('蓝光，看到它就知道开门那条路在前面', 'navigation_information_review')], 'SWAMP'),
    ]),
    ('哪种小目标更想再做', '只问亲玩过的可选挑战、计时和过关表现。', [
        ('开场火焰机关与罐子连跳', '光之神庙最愿意再试的是绕旋转火焰的计时，还是跳过七个罐子的挑战？',
         [('火焰计时，喜欢看这回会不会比上次顺', 'game_recording'), ('罐子连跳，记得最后几下能一口气接起来', 't')], 'TEMPLE TEMPLECO'),
        ('蜘蛛墓地板和红骷髅', '蜘蛛墓让你更想回访的是大地板的变化，还是有几个红骷髅始终漏掉？',
         [('回去看地板，想再看它一块接一块起来的样子', 'a'), ('找丢的骷髅，想把这页收到齐', 'f')], 'SPIDER ACH'),
        ('毒沼绕得远和想省时间', '毒沼重走时，你更想对照自己比上次快多少，还是把退水后两边都探清？',
         [('对照时间，想看看熟了以后少走多少回头路', 'game_recording'), ('探两边，有条小路一直没想明白通去哪', 'i')], 'SWAMP'),
    ]),
    ('通关后留什么印象', '用剧情、圣物面板和真实合作观察回忆主轴。', [
        ('剧情结束和一整关的分数', '索洛特被封回镜中，和一关首次打到最高目标分。哪件更想记下来？',
         [('封回镜中，最记得两个人走到结尾的样子', 'r'), ('目标分，我想记住那一把究竟多拿了什么', 'game_recording')], 'ENDING ACH'),
        ('背包里亮起来的效果和角落找到的物件', '想起某件圣物，你更喜欢它装上后量表亮了，还是在侧墓亲手把它找到？',
         [('量表亮，最记得第一次发现角色哪里变了', 't'), ('亲手找到，绕过去了才知道当时那里还有东西', 'i')], 'ITEMS TEMPLE BRIDGE'),
        ('双人谁先找路和谁会等', '和朋友重聊一次双人过桥，你更记得谁先看出金环能接路，还是谁一直停着等你过完？',
         [('先看懂金环，喜欢后来两人马上都知道要干什么', 'y'), ('等我过桥，记得当时不太顺，有人等着就能慢慢来', 'b')], 'BRIDGECO TEMPLECO'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LCGOLPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'LCGOL_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按 2010 Steam Windows 本体经历作答。标单人或双人的情境只按对应玩法回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='laraguardianoflightpc', title='劳拉与光之守护者', game_ids=['steam-35130'],
              scope='Steam Windows《劳拉与光之守护者》2010 本体，共用关卡、单人和本地双人解谜、收藏和挑战。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 简体中文宣传正式采用“劳拉与光之守护者”，Steam 英文正式名为 Lara Croft and the Guardian of Light。简中评测过 50；本体未列简中支持。',
                               '单人操控劳拉，可把托特克的长矛用于虚构平台。合作时两人分开控制，使用盾、索等独有通路。主问题共享，双人或单人专用题放替代层。',
                               '关卡物件、界面和故事限 PC 本体；排除移动移植、续作、在线服务依赖和付费角色或挑战。'],
              modes=[dict(id='default', label='劳拉与光之守护者 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
