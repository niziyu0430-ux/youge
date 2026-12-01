"""Original PC questions for Sonic & All-Stars Racing Transformed."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/212480/Sonic_AllStars_Racing_Transformed/?l=schinese'
MANUAL = ('https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/212480/manuals/'
          'SART_PC_MANUAL_UK_ESD.pdf?t=1762752125')
TOUR = 'https://www.youtube.com/watch?v=iLGFsOh-lnE'
TRACKS = 'https://www.youtube.com/watch?v=7Znfhpy3bGc'
GUIDE = 'https://gamefaqs.gamespot.com/pc/678650-sonic-and-all-stars-racing-transformed/faqs/65880'
ACH = 'https://steamcommunity.com/achievements/212480'


def source(key, title, url, facts, limit, kind='developer'):
    return dict(id=f'SART_{key}', title=title, url=url, supports=facts, limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('PC', 'Steam 简中商店 · Windows、分屏、变形', STORE,
           ['App 212480 是 Sumo Digital 开发的独立作品', '车辆可在一场中变成车、船、飞机；支持单人和分屏',
            'Steam 简中评测约 470 篇，原版无官方简中界面'],
           '只取 2013 Windows 原作本体，不含前作、手游、Team Racing、CrossWorlds 或 DLC 场地。', 'official_store'),
    source('ZH', '中文玩家全图实录 · 变形赛车常见中文称呼', 'https://www.bilibili.com/video/BV1Ub4y1D7Gj/',
           ['中文玩家用索尼克＆世嘉全明星变形赛车介绍该 PC 作品', '实录为 S 难度'],
           '用于本体识别、中文检索别名证据，不把中文用名表述为发行商翻译。', 'firsthand_gameplay'),
    source('MODES', 'SEGA PC 手册 · 生涯与单人菜单', MANUAL + '#page=8',
           ['Career 下面有 World Tour、Grand Prix、Time Attack 和 Single Race', '主菜单可打开 Licence 和设置'],
           '题面仅用本地菜单。'),
    source('LOCAL', 'SEGA PC 手册 · 本机自定义赛事和分屏', MANUAL + '#page=9',
           ['Custom Game > Local 支持同一台 PC 的二至四人分屏', '可选择游戏模式及相应赛道'],
           '父级菜单另有在线入口，问卷只使用 Local。'),
    source('TRANSFORM', 'SEGA PC 手册 · 蓝色变形环和三种虚拟形态', MANUAL + '#page=6',
           ['经过游戏蓝环可在不同载具形态之间切换', '在游戏空中可做翻滚，游戏道具中有 Boost'],
           '纯架空车船机与视觉提示，避免映射为现实操作。'),
    source('WORLD', 'PC 实录 · 世界巡回赛完整路线与赛事标题', TOUR,
           ['世界巡回分章节、有星星门和不同难度', '盘形地图含 Tricky Traffic、Banana Boost、Snaking Skies 等小事件'],
           '实录覆盖本体菜单中的事件，不取高难度速通操作。', 'firsthand_gameplay'),
    source('EVENT', '本体 PC 实玩 · 三类巡回事件与检查点', GUIDE,
           ['Tricky Traffic 为躲交通道具的单人计时事件', 'Banana Boost 为加速区挑战', 'Snaking Skies 是飞机穿环时间关'],
           '只问是否复跑、查看或更换游戏项目，不翻用攻略的操作或步骤。', 'firsthand_gameplay'),
    source('UNLOCK', '原版 PC 实玩 · 世界巡回赛关卡与角色解锁', GUIDE,
           ['Amigo 在完成相应赛段并达到星数门槛后可解锁', 'Shadow 经过 Seaside Scrap 和星数条件开放',
            '可回打已过的事件，星星数解锁后续赛道和人物'],
           '只描述当前界面实际可选的节点，无需购买或联网。', 'firsthand_gameplay'),
    source('TRACKS', 'PC 实录 · 正篇场地和主题', TRACKS,
           ['Ocean View、Samba Studios、Carrier Zone、Dragon Canyon、Dream Valley、Chilly Castle、Sunshine Tour 均有本体画面',
            'Rogue’s Landing 和 Race of AGES 为原版已实装场地'],
           '录屏里的加送 OutRun Bay 不作题；场景限正篇所示。', 'firsthand_gameplay'),
    source('THEME', 'SEGA 官方实录 · 跨系列场地和变形展示', 'https://www.youtube.com/watch?v=sDMuYz1uV2k',
           ['展示 SEGA 联动场景和游戏载具在陆地、水面、空中切换'],
           '只是原版画面及呈现，不使用后来的赛车系列。'),
    source('CUPS', '本体 PC 实玩 · Dragon、Emerald 和 Classic 等杯赛',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2503586713',
           ['Dragon 发车场地包含 Ocean View、Samba Studios、Carrier Zone、Dragon Canyon', '经典杯含前作回归曲目'],
           '只取实机玩家的项目和赛道记录，不依赖服务器。', 'firsthand_gameplay'),
    source('GHOST', 'Steam 官方成就和 PC 手册 · 单机计时的开发者幽灵', ACH,
           ['Time Attack 有内置 Staff Ghost 及首次击败它的成就', 'PC 手册说明单机计时属于 Career'],
           '不引用玩家榜、线上影子或外挂。', 'official_store'),
    source('LICENCE', '原版实玩记载 · 驾照资料、贴纸和部件',
           'https://www.trueachievements.com/game/Sonic-and-All-Stars-Racing-Transformed/walkthrough/3',
           ['个人 Licence 能翻背面统计，游戏贴纸记录成就', '每名车手能使用本体解锁的内置 Mod'],
           '只问已经到手的内置部件与本地统计；不要求完成可能受额外内容影响的全部收集。', 'firsthand_gameplay'),
    source('MOD', 'Steam 官方成就 · 车手经验、装备预设与世界巡回', ACH,
           ['可提升车手等级，可以带内置 Mod 参加活动', '巡回赛星星及杯赛是独立目标'],
           '这里的 Mod 是游戏中的车辆设置，不是第三方模组。', 'official_store'),
    source('CAST', 'Steam PC 发布公告 · 三位独家本体角色',
           'https://store.steampowered.com/oldnews/?appids=212480&feed=steam_release',
           ['PC 本体包含 Football Manager、Total War: Shogun 和 Team Fortress 2 联动的三位可变形车手'],
           '只谈虚构车手和车身，不涉及原作里的战斗。', 'official_store'),
    source('DETAIL', 'PC 本体实录 · AiAi、赛车动作、曲目和三态',
           'https://www.pcgamer.com/games/racing/sonic-and-all-stars-racing-transformed-review-2018/',
           ['实机作者辨认出索尼克、塔尔斯、AiAi、B.D. Joe、Football Manager 客串，Dragon Canyon 会改变赛段'],
           '只用标准 Windows 的车辆与场景。', 'firsthand_gameplay'),
]


def scene(name, prompt, choices, keys, limit):
    return name, prompt, choices, keys.split(), limit


GROUPS = [
    ('今天想开哪种赛', '选择只打一张图、打完整杯赛以及当场更换赛道。', [
        scene('Ocean View 只想打一场', '今晚只够开一小局。你想单跑 Ocean View，还是开包括它在内的龙杯？',
              [('单跑，想玩完这一场就收工', 'pace_flexible'), ('开龙杯，想知道连打几张图最后排第几', 'k')],
              'MODES CUPS TRACKS', '已解锁的单场和龙杯均可以进入。'),
        scene('龙杯第一张图没拿到好名次', '龙杯第一场不是你想要的结果。你会把杯赛打完，还是退出用单场重跑 Ocean View？',
              [('继续打杯赛，后面还有图想玩', 'g'), ('回单场，想把刚才那张跑得更顺一点', 't')],
              'MODES CUPS TRACKS', '场景发生在已有分数且可离开杯赛时；不假定杯赛可接续。'),
        scene('今晚再开一张不一样的图', '在单场连跑几次 Samba Studios。下一局继续用这张，还是换成已经开放的 Carrier Zone？',
              [('继续同图，想再试一次上轮没看清的那段', 't'), ('换场地，想看看离开舞台后会变成什么画面', 'w')],
              'MODES TRACKS CUPS', '两张图均可在当前单场菜单选择。'),
    ]),
    ('巡回赛地图还剩几个入口', '用内置星星和地图回找真实的节点或继续推进。', [
        scene('新章节差一颗星', '巡回赛下一道门还差一颗星。你会回去提高旧关难度，还是找一个已经亮起的新关？',
              [('打旧关，目标明确，想把它的下一档拿下来', 't'), ('去新关，想看看另一种项目怎么比', 'w')],
              'WORLD UNLOCK MOD', '旧关确有可提升的档位，新关已可打开，但本次不保证得星。'),
        scene('Amigo 的头像已经能点', '巡回地图上 Amigo 的解锁条件都满足了。你会先开这个角色，还是先去打刚亮的下一场？',
              [('先开 Amigo，想看看这次会开出什么车', 'r'), ('先去下一场，想顺着地图多打一关', 'stated_objective_progress')],
              'WORLD UNLOCK', '题设为选人节点的星数条件与前置比赛都已满足。'),
        scene('Seaside Scrap 完成之后', '刚打过 Seaside Scrap，还没够解锁 Shadow 的星。你会先去补星，还是留到以后？',
              [('去补星，下一局就想试用 Shadow', 'self_selected_goal_progress'), ('先打别的巡回项目，改天再回来开这个角色', 'pace_flexible')],
              'WORLD UNLOCK', '项目已结束，别的本地节点可用；角色本体解锁条件仍以实际界面为准。'),
    ]),
    ('巡回关卡想玩哪种', '三个真关卡的时间、环和加速体验。', [
        scene('海空项目还是刚打开的关', 'Snaking Skies 是穿环关。你刚漏了几环，下一局重跑它，还是去打能选的普通赛？',
              [('重跑，想在同一个飞行关多穿几个环', 't'), ('去普通赛，今天想和其他车在同一张图上跑', 'k')],
              'EVENT WORLD MODES', 'Snaking Skies 为已解锁的本地穿环关。'),
        scene('香蕉加速关还可以重开', 'Banana Boost 刚好过关。你会提高一档再试，还是去打这一章别的项目？',
              [('升一档，想看看这张图还留了多少挑战', 'score_goal_attempt'), ('换项目，想接着走本章地图', 'stated_objective_progress')],
              'WORLD EVENT', '下一难度和其他项目均已允许进入。'),
        scene('Tricky Traffic 后的选择', 'Tricky Traffic 倒计时结束了。你会马上再试一次，还是先去看看这章其他赛事？',
              [('马上再来，想在同一局多过一个检查点', 't'), ('先看别的，刚才一直盯着时间，想换个项目', 'pace_flexible')],
              'WORLD EVENT', '只使用架空关卡和个人计时，不谈现实道路。'),
    ]),
    ('单人计时看什么', '真实的开发者幽灵、同一赛道和已开放的玩法。', [
        scene('Ocean View 的开发者幽灵', 'Ocean View 的计时里出现内置幽灵。你想再跟它跑一圈，还是回单场玩有名次的一局？',
              [('跟幽灵再跑，想对照它每一次领先的地方', 't'), ('去单场，想在一群车一起跑时再看看这张图', 'k')],
              'MODES GHOST TRACKS', '使用本体 Staff Ghost，单场有电脑对手。'),
        scene('桑巴计时刚有新纪录', 'Samba Studios 单机计时刚缩短了一点。你想连着再试，还是去试从没计时过的 Chilly Castle？',
              [('再跑一次，想看看刚才那圈能不能重现', 't'), ('去 Chilly Castle，想在计时里熟一张新图', 'w')],
              'MODES GHOST TRACKS', '两图已解锁；只比较游戏内本人结果。'),
        scene('龙峡谷慢了一点', '龙峡谷这次比自己的旧纪录慢。你会保持同一车手重跑，还是换个已解锁的车手试？',
              [('留同一位，想用同样条件比较自己的两圈', 't'), ('换车手，想看看不同的载具怎么过这段', 'compare_available_setup')],
              'MODES TRACKS MOD', '只取本体游戏的计时与选人，不需要排行榜。'),
    ]),
    ('选谁和带什么预设', '围绕本体车手和内置车辆预设做区分。', [
        scene('名单上还有塔尔斯', '单场赛前，索尼克和塔尔斯都能选。你会用熟悉的索尼克，还是看看塔尔斯的变形？',
              [('用索尼克，想接着玩熟悉的角色', 'r'), ('换塔尔斯，好奇他的载具变成什么样', 'i')],
              'DETAIL TRANSFORM MODES', '两名本体车手都在玩家已可用名单。'),
        scene('刚升一级的车辆预设', '常用车手刚解锁一个内置 Mod。下一场你会试这个预设，还是留默认档？',
              [('试新预设，想知道它和默认有什么差别', 'compare_available_setup'), ('留默认，喜欢这辆车之前的感觉', 'h')],
              'MOD LICENCE', '仅选游戏自带的已解锁 Mod。'),
        scene('PC 足球经理客串亮了', 'PC 选人页有《足球经理》客串。你今天想试他，还是把常用的 AiAi 带去跑？',
              [('换客串，想看看足球造型的车怎么变', 'i'), ('留 AiAi，想让熟悉的那位再跑一局', 'g')],
              'CAST DETAIL TRACKS', '两个角色都能在当前 Windows 本体中选择。'),
    ]),
    ('想在同一块屏幕上怎么玩', '比较本机人数、赛道和单机模式。', [
        scene('两个手柄接上了', '朋友坐在同一台电脑前。你会一进本地自定义就选熟图，还是选两个人都没玩过的？',
              [('选熟图，想从两个人都认得的地方开赛', 'o'), ('选新图，想看看谁先认出变化', 'w')],
              'LOCAL MODES TRACKS', '两位都有已配置的本地输入与共同可选的图。'),
        scene('等第三个人准备好了', '本地自定义现在有两个人，还有一个朋友快接好手柄。你会先开始，还是等他一起？',
              [('先打一小局，想把手柄和画面熟一下', 'available_operation_trial'), ('等他，想从第一场就三个人一起玩', 'o')],
              'LOCAL', '本体允许同一台 PC 上的 2 至 4 人，不用线上房间。'),
        scene('本地房间赛道还没定', '本地房间里有人想重跑 Dream Valley，有人没见过 Chilly Castle。你会把第一场留给哪张？',
              [('Dream Valley，想让想重跑的人再打一场', 'o'), ('Chilly Castle，想先看看陌生的一张图', 'w')],
              'LOCAL TRACKS', '两张赛道已经可用于当前本地赛事。'),
    ]),
    ('赛道以后会变成哪一段', '用真实变路感受与下局选择，不教现实驾驶。', [
        scene('龙峡谷最后一圈变了', 'Dragon Canyon 最后一圈的桥和之前不一样。赛后你想重跑看清这个变化，还是换张图？',
              [('重跑，想看清是哪一段把游戏切到了另一种形态', 'navigation_information_review'), ('换图，想看看别的赛道怎么变', 'w')],
              'TRACKS DETAIL TRANSFORM', '回顾本体地图上的实际桥段和环。'),
        scene('想再看水面的桑巴舞台', 'Samba Studios 已经玩过陆地和水面。下一场你想在这张图停留一次，还是换去空中段更多的 Dream Valley？',
              [('留桑巴，喜欢水面和舞台接起来的画面', 'a'), ('换梦之谷，想多体验游戏的飞机形态', 'available_operation_trial')],
              'TRACKS THEME TRANSFORM', '按两处本体不同段落的录屏内容。'),
        scene('Rogue’s Landing 改了线路', '在 Rogue’s Landing 见过几圈路不一样。跑完你会回到巡回图继续，还是单开它再看一遍？',
              [('继续巡回，喜欢随着进度见到新关', 'stated_objective_progress'), ('单开，想再看看这张图的几种样子', 'navigation_information_review')],
              'TRACKS WORLD MODES', '玩家已开放同主题轨道的单场。'),
    ]),
    ('驾照和菜单看哪一面', '用具体菜单区分关注进度、保存可见数据与直接开始。', [
        scene('刚拿到一张贴纸', '巡回结束拿了一张贴纸。你会打开驾照看它，还是马上选下一场？',
              [('去驾照看，想知道游戏给这段体验记了什么', 'game_recording'), ('接下一场，想让今晚的巡回一口气往前走', 'stated_objective_progress')],
              'LICENCE MOD MODES', '获得的贴纸已显示为本地记录。'),
        scene('驾照前后两页', '驾照正面已经看过，背面还有统计。你想翻过去看看，还是回主菜单玩一场？',
              [('翻背面，想看看进度都记录了哪些东西', 'management_status_review'), ('回菜单，想把时间留给再打一场', 'route_choice')],
              'LICENCE MODES', '仅使用本体本地驾照。'),
        scene('音乐跟比赛声音哪边先动', '听过一场 Samba Studios 后，你想先改音乐音量，还是保留音量直接重开？',
              [('先调音乐，想听清楚游戏里自己喜欢的那段', 'creative_option_review'), ('先重开，想留着和上一局一样的声音', 'h')],
              'MODES TRACKS', 'SEGA PC 手册有独立游戏音频设置；不依赖外部播放器。'),
    ]),
    ('第一次看到变形', '回顾蓝环后的形态、视觉及玩家记忆。', [
        scene('Ocean View 从车到船', '想起 Ocean View 第一次变成船。你先记得蓝色大环，还是变完后眼前突然是水面？',
              [('蓝环，后来看到就知道过了会变', 'navigation_information_review'), ('水面，没想到同一场突然换了种画面', 'f')],
              'TRACKS TRANSFORM', '回顾确实玩到的本体蓝环和变形。'),
        scene('Carrier Zone 的天空', 'Carrier Zone 里上过天也回过水面。你记得的是飞出去那一下，还是赛道后来又接回来的样子？',
              [('飞出去的一瞬间，立刻想起游戏第一次给我的感觉', 'f'), ('赛道接回来，几次变形合起来才像一场完整比赛', 's')],
              'TRACKS TRANSFORM THEME', '只回顾本体载具和赛道切换。'),
        scene('梦之谷从哪一幕想起', '回想 Dream Valley。你更记得它像 NiGHTS 的梦境，还是那场用飞机跑完整段的体验？',
              [('记得梦境，颜色和远处的场景很难忘', 'a'), ('记得飞机，第一次想把飞行段多玩几遍', 't')],
              'TRACKS TRANSFORM', '只回顾实际玩的本体赛段。'),
    ]),
    ('最让人记住的巡回奖励', '回顾星门、飞机挑战与杯赛完成体验。', [
        scene('一颗星给地图开了新门', '想起拿到补齐门槛的最后一颗星。你更记得旧关打赢了，还是门后多出一片地图？',
              [('打赢旧关，试了好几次终于拿到那一颗', 't'), ('门后的地图，想起又有一片可以开着看', 'w')],
              'WORLD UNLOCK MOD', '回顾实际完成过的本体星门。'),
        scene('穿环关最喜欢哪一段', '你打过 Snaking Skies。你最记得时间条回了一截，还是飞机钻进下一串环时的画面？',
              [('时间条，终于赶上了这一关的节奏', 'score_goal_attempt'), ('那串环，喜欢飞过去时眼前的颜色', 'a')],
              'EVENT WORLD', '只回顾游戏环给出的当场反馈。'),
        scene('完整玩过龙杯以后', '龙杯的四张图跑完了。你最先想到的是总榜结算，还是其中一张图让你想单开？',
              [('总榜结算，一直想看整杯最后的名次', 'k'), ('其中一张图，想回单场看清那段', 'w')],
              'CUPS MODES TRACKS', '本体四场已完成，无在线积分。'),
    ]),
    ('为什么记住这个车手', '具体角色、团队来历和内置 Mod 的体验。', [
        scene('AiAi 其实来自另一款游戏', '在变形赛车里用过 AiAi。你先记得他是《超级猴子球》的那个角色，还是他开车变形时的样子？',
              [('他的来历，一看到就想起《超级猴子球》', 'r'), ('他那辆车，每次变一下都想看看新角度', 'a')],
              'DETAIL TRANSFORM', '只回忆在游戏中用过的本体角色和载具。'),
        scene('没想到名单上有足球经理', '用过 PC 的《足球经理》客串后，你先记得这位车手完全在意料外，还是比赛时他的载具变化？',
              [('记得这次客串，看到名单时一时没反应过来', 'i'), ('记得载具造型，玩完还想从不同形态再看一次', 'a')],
              'CAST DETAIL TRANSFORM', '不涉及其他游戏的功能。'),
        scene('Mod 用久了以后', '试过常用角色的内置预设后，最记得刚解锁它，还是有天终于用这档跑顺了一整场？',
              [('刚解锁时，觉得这位车手又多了个可以试的东西', 'g'), ('跑顺那场，觉得新预设终于玩习惯了', 't')],
              'MOD LICENCE', '回顾本人实际已解锁并用过的预设。'),
    ]),
    ('下次开游戏想做什么', '单人、同屏和地图内容的长期偏好。', [
        scene('同屏玩完的那一局', '想起和朋友分屏跑的一场。最想再来的是两个人挑图时互相商量，还是各自在画面里追名次？',
              [('一起挑图，想再听听对方会选哪张', 'o'), ('一起比名次，想再跑一局看谁先到', 'k')],
              'LOCAL MODES', '回顾同一台电脑上的对局。'),
        scene('经典杯的旧图', '经典杯见过 Sunshine Tour。你最想再选这张老图，还是从本作新图里找另一个主题？',
              [('再回 Sunshine Tour，喜欢认出以前见过的地方', 'r'), ('去新图，想看看另一个世嘉系列被做成什么样', 'w')],
              'CUPS TRACKS MODES', '以玩家确实知道经典杯和其他本地赛道为前提。'),
        scene('下一次想要哪种结果', '离开游戏一阵后，你更想打开计时再比一次自己，还是回巡回图把下一关打开？',
              [('回计时，想看看自己熟悉的那圈还记得多少', 't'), ('回巡回，想接着把地图的下一处点开', 'stated_objective_progress')],
              'MODES WORLD GHOST', '本体个人记录和巡回进度均为当前存档可见。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'SARTPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, options, source_keys, limit = row
        offset = (number + index - 1) % len(options)
        ordered = options[offset:] + options[:offset]
        variants.append(dict(id=f'{slot_id}.{key}', scene=title, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'SART_{source_key}' for source_key in source_keys], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='sonicallstarstransformedpc', title='索尼克全明星赛车：变形', game_ids=['steam-212480'],
              scope='2013 Windows 本体已安装可开的巡回赛、杯赛、计时、单场、驾照及同屏。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['采用中文社区识别名称及 Steam 英文原名，游戏官方 PC 界面无简中。',
                               '覆盖本体与 PC 预置车手，排除扩展赛道、后续作品、手机和任何联机限定玩法。',
                               '12 道专属、4 道跨游戏，最多补问 2 道，专属题各有两道替换。'],
              modes=[dict(id='default', label='索尼克全明星赛车：变形 · PC 原版', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
