"""《约翰·卡朋特：毒液突击队》Windows 正式本体专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('TC2026_PC', 'Steam 本体简中名称与 Windows 规格',
           'https://store.steampowered.com/app/2157830/?l=schinese', 'official_store',
           '正式 Windows 本体 2157830，单人与合作，简中字幕和回收模式中文公告。'),
    source('TC2026_LAUNCH', 'Focus 与 Saber 正式发售说明',
           'https://www.focus-entmt.com/en/news/john-carpenters-toxic-commando-is-out-today-prepare-for-relentless-zombie-carnage', 'official_product',
           '莱昂与突击队，80 年代搭档喜剧、泥浆怪物、车辆、半开放地图与合作。'),
    source('TC2026_JOURNEY', '零售版首发主线实玩',
           'https://www.youtube.com/watch?v=9Vq3k98Hkd0', 'gameplay',
           'The Drop、新手抵达基地、Church of the Damned 与后续任务的界面、演出及配音。'),
    source('TC2026_CLASS', 'Saber 职业、技能树及角色选取',
           'https://community.focus-entmt.com/focus-entertainment/toxic-commando/blogs/332-toxic-commando-classes', 'developer',
           '职业不锁角色，单职业经验、技能点、污泥种子、医疗兵、操作员与防御者的游戏技能。'),
    source('TC2026_CARS', 'Saber 车辆与外观详解',
           'https://community.focus-entmt.com/focus-entertainment/toxic-commando/blogs/333-toxic-commando-vehicles', 'developer',
           '有不同外观的 Crest、救护车、Grit，车辆车灯、涂装、涂鸦、喇叭声音及油量。'),
    source('TC2026_2', 'Saber 已发布的 2.0 免费更新',
           'https://community.focus-entmt.com/focus-entertainment/toxic-commando/blogs/418-content-update-with-new-mission-is-live', 'official_release',
           'Urban Blight、Rockbridge、叉车搬货、莱昂的动态挑战终端、人物配件和自定义列表。'),
    source('TC2026_REC', 'Focus 已发布的回收模式说明',
           'https://community.focus-entmt.com/focus-entertainment/toxic-commando/blogs/452-content-update-2-is-now-live', 'official_release',
           '回收模式根据地图收集虚构遗物，首批四张地图，PC 本地服务器与机器人改进。'),
    source('TC2026_HUB', 'Saber 基地、教学与组队说明',
           'https://community.focus-entmt.com/focus-entertainment/toxic-commando/blogs/348-toxic-commando-steam-demo-faq', 'developer',
           'The Drop、莱昂基地、角色外观、任务列表、组队、故事与普通难度；以正式实玩而非试玩限制作准。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('start', '从初次教学或集结中选取今晚的开始方式。', (
        ('The Drop 教学可以跳过。你先走一遍，还是直接去莱昂的基地？', '先走一遍教学|直接进基地选任务', 't q', 'TC2026_HUB TC2026_JOURNEY'),
        ('刚到莱昂基地，你先看任务列表，还是花点时间给角色换个样子？', '先看看莱昂派什么活|挑一套自己顺眼的衣服', 'q a', 'TC2026_HUB TC2026_JOURNEY'),
        ('朋友还要过会儿才到。你先独自开教堂那关，还是留到人齐再玩？', '先自己走一遍教堂|等人齐了再一起进', 'w o', 'TC2026_PC TC2026_HUB TC2026_JOURNEY'),
    )),
    ('class', '在角色独立于职业的规则下选择身份或成长目标。', (
        ('喜欢的角色能选任意职业。下次保留这张脸换职业，还是试新角色保留旧树？', '用熟悉的角色试新职业|换张脸，接着练熟悉的职业', 'b g', 'TC2026_CLASS'),
        ('队伍缺个支援，你更愿意试医疗兵的光环，还是操作员的随身无人机？', '试能给大家回血的光环|试跟着角色的无人机', 'o i', 'TC2026_CLASS'),
        ('防御者那棵树已经点了一些。今晚继续养这棵树，还是开一个没练过的职业？', '继续把防御者练起来|挑一棵没打开过的树', 'g w', 'TC2026_CLASS'),
    )),
    ('growth', '在同一成长线和额外收集之间分配时间。', (
        ('从教堂回来多了技能点。你现在点一项常用能力，还是攒着等后面那一档？', '先点眼下用得上的|攒点等更后面的能力', 'f b', 'TC2026_CLASS TC2026_JOURNEY'),
        ('路上有机会去找污泥种子。你会绕开当前标记去看看，还是先把任务做完？', '绕去找给技能树用的种子|照任务标记把这趟做完', 'w q', 'TC2026_CLASS TC2026_LAUNCH'),
        ('想试新难度，常玩的职业马上升级。先打熟悉的那档，还是现在试高一点？', '跑一局熟关，把职业练上去|试一档更有压力的难度', 'g t', 'TC2026_CLASS TC2026_HUB'),
    )),
    ('garage', '根据当下的车辆、外观或行程在游戏中作决定。', (
        ('给莱昂基地的车换样子，你先挑一道涂鸦，还是先换亮灯的颜色？', '先找一张看着喜欢的涂鸦|先试车灯换色后的样子', 'i a', 'TC2026_CARS TC2026_HUB'),
        ('这辆 Crest 快没油了。你会给它补油，还是换路边另一辆车继续？', '给开熟的 Crest 补油|试试路边那辆车', 'h w', 'TC2026_CARS'),
        ('给 Grit 皮卡定外观，你选朋友一听就知道的喇叭，还是自己喜欢的车漆？', '换个朋友能认出来的喇叭声|把车刷成我喜欢的颜色', 'o a', 'TC2026_CARS'),
    )),
    ('map', '用正式关卡的具体地形和模式说明想体验哪一部分。', (
        ('教堂那关已经过了。你会原图玩回收，还是沿着主线换一张图？', '留在教堂图，找回收模式的遗物|继续看下一张剧情图', 'c w', 'TC2026_REC TC2026_JOURNEY'),
        ('第一次进 Rockbridge，看到搬货叉车。你想亲自接这个活，还是让队友来？', '我试试开叉车搬货|交给队友，跟着看看街区', 'i o', 'TC2026_2'),
        ('下一局准备打回收，你想在熟悉的教堂找遗物，还是去不常玩的 Impasse？', '在教堂把遗物一项项找齐|去 Impasse 看看新的路线', 'c w', 'TC2026_REC'),
    )),
    ('hub', '在更新后的挑战终端和装饰界面之间选购时间。', (
        ('在莱昂的终端看到新挑战。先给下局定一个目标，还是直接选想玩的地图？', '领一个顺手的挑战|选个现在就想去的地方', 'q w', 'TC2026_2 TC2026_LAUNCH'),
        ('车灯、名牌都出了新东西。你先改出门时看见的车，还是改别人看到的名牌？', '先换车灯|先选一张新名牌', 'i a', 'TC2026_2 TC2026_CARS'),
        ('自定义里堆了不少新物品提示。你会一件件试，还是全部标为已读回任务页？', '看看哪件值得留下|一键标已读，接着选关', 'c q', 'TC2026_2'),
    )),
    ('sound', '处理人物语音和环境声音的游戏内偏好。', (
        ('突击队员一路插话。你会留下他们的吐槽，还是关掉闲聊听环境？', '留下队员的吐槽|关掉闲聊，听地图里的声响', 's a', 'TC2026_2 TC2026_LAUNCH'),
        ('莱昂在基地布置下一件事。你愿意听他说完，还是先看任务页怎么写？', '听他把来龙去脉讲完|直接看任务页的安排', 's q', 'TC2026_HUB TC2026_JOURNEY'),
        ('进教堂那关前能换车的喇叭。留下现有的声音，还是试试最不像这车的一款？', '留原来的声音|特地试一款反差大的', 'h i', 'TC2026_CARS TC2026_JOURNEY'),
    )),
    ('evening', '结合自己空余的时间挑一个可完成的游戏体验。', (
        ('只有一局时间。回教堂试刚点的技能，还是接没打过的主线任务？', '去熟关试试新技能|先开新一关', 't s', 'TC2026_CLASS TC2026_JOURNEY'),
        ('刚解锁一个需要继续练的技能层，朋友又想开回收。你今晚先选哪一个？', '先打一局练新技能|先跟朋友玩一趟回收', 'g o', 'TC2026_REC TC2026_CLASS'),
        ('挑战快到领奖的那格，另一张地图还没见过。今天你想先做什么？', '把挑战做完拿那档奖励|先去看没玩过的图', 'q w', 'TC2026_2'),
    )),
    ('faces', '回想同一角色在不同游戏职业中的吸引力。', (
        ('提到最常用的角色，你记得更清的是他说话的样子，还是配了哪棵技能树？', '记得这个人的语气和打扮|记得当时怎么搭的职业', 'r b', 'TC2026_CLASS TC2026_LAUNCH'),
        ('从教学出来见到莱昂，留在记忆里的是他的解释，还是这群人凑在一起的感觉？', '莱昂怎么解释这桩事|这帮人凑成一队挺好笑', 's o', 'TC2026_JOURNEY TC2026_LAUNCH'),
        ('回想第一次学会用职业的特殊能力，最有意思的是它的画面，还是队伍分工顺了？', '新能力终于在画面里跑起来|跟队友一下子配合上了', 'f o', 'TC2026_CLASS TC2026_LAUNCH'),
    )),
    ('place', '回想关卡可亲见的场景设计。', (
        ('回忆第一次进教堂那关，你先想起建筑剪影，还是路上泥里开车的感觉？', '雾里教堂的轮廓|车在泥路里有点难开的手感', 'a f', 'TC2026_JOURNEY TC2026_CARS'),
        ('说到 Rockbridge，最记得的是变了样的城区，还是哪一段突然要上叉车？', '旧街区变得很不对劲|居然要开叉车搬东西', 'a i', 'TC2026_2'),
        ('玩过教堂的回收和剧情后，你更喜欢反复认路，还是顺着突击队的对话看完全关？', '在同一地点慢慢认熟路线|听着小队把这一关演完', 'w s', 'TC2026_REC TC2026_JOURNEY'),
    )),
    ('progress', '回看在技能进度和外观中实际关注的记录。', (
        ('练完一棵技能树，最有成就感的是搭出自己的点法，还是解锁等了很久的能力？', '搭出了顺手的一套技能|等了很久的能力终于亮了', 'b g', 'TC2026_CLASS'),
        ('挑战领奖后，你还常记得当时做了哪些任务，还是更记得换上的那件装饰？', '记得是哪些任务凑到的|记得领完换上的东西', 'q a', 'TC2026_2'),
        ('回基地看到自己那辆改过的车，你先记得那幅涂鸦，还是朋友每次按喇叭的声音？', '我贴上去的那幅涂鸦|朋友开过来就按的喇叭声', 'a o', 'TC2026_CARS TC2026_HUB'),
    )),
    ('essence', '回想这作最具体的吸引力。', (
        ('教堂那关打过几遍，你愿意再回来的理由是把路摸熟，还是想再和朋友闹一回？', '想看看还有哪条路没走|想再跟熟人一起跑一遍', 'w o', 'TC2026_JOURNEY TC2026_LAUNCH'),
        ('隔段时间再想起毒液突击队，脑子里先冒出那群人的台词，还是车钻进泥路的画面？', '队里那些一本正经的胡扯|车开进怪模怪样的泥地', 's f', 'TC2026_LAUNCH TC2026_CARS'),
        ('说起一趟回收，你还记着差一点找全的遗物，还是队伍一起跑完的过程？', '差一点就找齐的那几件遗物|大伙儿一起跑完那趟', 'c o', 'TC2026_REC'),
    )),
]


PACKS = [pack(
    'toxiccommandopc', '约翰·卡朋特：毒液突击队', ['steam-2157830'],
    'Saber 2026 年 Windows 正式本体与已公开发布的免费任务及回收模式。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('测试服离线模式及需要另外购买的外观不作为答题前提。',
           '职业、剧情、地图与基地问题均可用普通游玩作答。'))]
PACKS[0]['sources'] = SOURCES
