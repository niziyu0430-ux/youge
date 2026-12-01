"""Dedicated questions for the original PC single-player Need for Speed Rivals."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/1262600/Need_for_Speed_Rivals/?l=tchinese'
EA = 'https://www.ea.com/games/need-for-speed-rivals'
MANUAL = 'https://eaassets-a.akamaihd.net/eahelp/manuals/need-for-speed-rivals-korean-manual_PC.pdf'
MAP = 'https://eaassets-a.akamaihd.net/eahelp/manuals/need-for-speed-rivals-manuals-PS4_JP.pdf'


def source(key, title, url, supports, limits, kind='official_gameplay'):
    return dict(id=f'NFSR_{key}', title=title, url=url, supports=supports, limits=limits,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 繁中商店 · Windows 本体、繁中界面与完整版', STORE,
           ['App 1262600、Windows 单人、繁体中文界面', 'Steam 销售完整版，包含 2013 本体'],
           '题包只用原版单人内容，需要先能通过平台正常进入游戏。', 'official_store'),
    source('ZH', 'Epic 简中商店 · 《极品飞车：宿敌》',
           'https://store.epicgames.com/p/need-for-speed-rivals-21b76a?lang=zh-CN',
           ['发行方简中商品标题用《极品飞车：宿敌》', '商品包含本体和六个额外组合包'],
           '中文游戏名不表示游戏提供简体中文界面。', 'official_store'),
    source('PC', 'EA Windows 商品说明 · 本体和六个 DLC 边界', EA,
           ['Windows 本体与 Complete Bundle Pack 分条列出', '发行方列出繁中与英语等支持语言'],
           '不要求任一扩展包、预订内容或省时包。', 'official_product'),
    source('SHUTDOWN', 'EA 正式服务公告 · Rivals 的 Steam 与 EA App 服务器',
           'https://www.ea.com/legal/service-updates/i-q',
           ['EA 公布 2025-10-07 终止包括 Steam、EA App 的联机服务'],
           '不把在线竞赛、好友排行、OverWatch 或联机补丁当成可用。', 'official_support'),
    source('SOLO', 'Rivals 社区单机实玩记录 · 服务器终止后的 PC 单人边界',
           'https://www.speedrun.com/nfsrivals/news',
           ['社区公告确认服务器结束', '记录此前 PC 的 AllDrive Single Player 选项，关服后不再要求展示该设置'],
           '只用于证明本体的 PC 单机玩法及菜单名称，不给出跑法或修改文件步骤。', 'firsthand_gameplay'),
    source('GARAGE', 'EA PC 手册 · 车手藏身处', MANUAL + '#page=6',
           ['藏身处可购买及切换已解锁的车、编辑外观', '离开车库可以换起点，车手一局的 SP 会在藏身处结算'],
           '题面用已解锁车辆及游戏结算；不涉及追逐或现实驾驶。'),
    source('PAINT', 'EA 官方实机 · 车手个性化',
           'https://www.youtube.com/watch?v=H0FqsvRrkOY',
           ['正式车手车库可设置漆面、贴纸、车牌、涂装与轮圈'],
           '只取实机车库外观；视频中的追逐和道具功能不入题。', 'developer'),
    source('DETAIL', 'EA PC 手册 · 整车涂装、轮圈、车牌与条纹', MANUAL,
           ['整车涂装为单一外观设计', '轮圈可选金属效果或单双色', '车牌可选图案和文字', '可单独加条纹'],
           '所有编号和涂装都是虚拟道具，假定对应外观已解锁。'),
    source('ENV', 'EA 发售公告 · 红景郡环境与气候及车辆外观',
           ('https://news.ea.com/press-releases/press-releases-details/2013/'
            'EA-Announces-Need-for-Speed-Rivals-Racing-to-Xbox-One-and-PlayStation-4/default.aspx'),
           ['红景郡为本作场景；有天气和环境画面效果', '车手可改车色、车牌、图案、轮圈'],
           '只回顾已出现的天气与地景，不声称玩家有自定义天气菜单。', 'official_product'),
    source('ICON', 'EA 官方说明 · 车库地图的筛选与赛事标记', MAP + '#page=7',
           ['车库地图可筛选不同符号，提供竞速、计时和藏身处标记', '可在地图点选事件或藏身处'],
           '界面机制用 PC 手册交叉核对，不引用其他硬件的操作键位、好友记录或追逐功能。'),
    source('GPS', 'EA PC 手册 · 车库地图、HUD 与单人事件', MANUAL,
           ['车库地图和小地图记录已解锁事件', '选中事件后游戏可显示导航线', '计时赛向个人表现授牌，竞速有终点和检查点'],
           '只选游戏事件标记和本地目标，不涉及转移路线或现实比赛技巧。'),
    source('COUNTY', 'Rivals 本体 PC 实玩 · Lagoon Trail 等赛事',
           'https://www.speedrun.com/pt-BR/nfsrivals?h=racer-race-lagoon-trail&x=l_ewpz6xz9',
           ['选手有不使用 DLC 的 Lagoon Trail 模式，可查 PC 实玩'],
           '仅核对事件名称与单人玩法，不引入跑法或在线排行。', 'firsthand_gameplay'),
    source('EVENTS', 'Rivals 赛事实录索引 · 竞速与计时的不同事件',
           'https://www.speedrun.com/nfsrivals/levels',
           ['Riverside Run、Lagoon Trail、Sun Valley Run 为 Race', 'Travelling Light、Speed Hunter、Air Space 为 Time Trial'],
           '使用有本体无 DLC 记录的事件，题面不列实际极速或速通指标。', 'firsthand_gameplay'),
    source('IGNITION', '本体车手实录 · 章节 Ignition、首辆 Cayman S 与清单',
           'https://www.youtube.com/watch?v=U_SefttoyTI',
           ['初始 Porsche Cayman S、第一章 Ignition', '可选车手清单，含计时赛拿牌的目标'],
           '仅取章节名、起始车辆、比赛目标及菜单。', 'firsthand_gameplay'),
    source('LIST', 'EA 官方说明 · SpeedList 与 Assignment 的车库界面', MAP,
           ['车手有不同的 SpeedList，可看每条目标，警察生涯用 Assignment', '手册给出第一章 Ignition 的界面'],
           '只讨论两套界面和生涯结构，不用追逐、战术或设备。'),
    source('CARS', 'Rivals 车手生涯实录 · 911 GT3 与 458 Spider 解锁',
           'https://www.youtube.com/watch?v=2Y9YEgpDg2U',
           ['车手生涯中先后展示 Porsche 911 GT3 和 Ferrari 458 Spider 解锁'],
           '只比较存档已解锁的本体车辆，不使用扩展车、警车或升级数值。', 'firsthand_gameplay'),
]


def scene(name, text, choices, keys, limit):
    return name, text, choices, keys.split(), limit


GROUPS = [
    ('藏身处先干什么', '在车手车库的三个不同阶段选择如何使用车辆。', [
        scene('刚选中 Cayman S', '刚到车手藏身处，Cayman S 已经能开。你会直接去跑第一场，还是先挑车色？',
              [('先跑一场，想知道开这台车是什么感觉', 'available_operation_trial'), ('先挑车色，想把第一台车做成自己喜欢的样子', 'a')],
              'GARAGE IGNITION PAINT', 'Cayman S 为本体教程车，开局以已经能进入车库为准。'),
        scene('车库同时有两台保时捷', '911 GT3 已经入库。下场是你跑过的计时赛，要试新车还是用熟悉的 Cayman S？',
              [('换 911 GT3，想用熟悉的赛事感受新车', 'compare_available_setup'), ('用 Cayman S，想试着把上次的时间再缩短一点', 't')],
              'GARAGE CARS IGNITION GPS', '两车均已经可用，不要求游戏自动比较单车记录。'),
        scene('刚够换车的点数', '结算后，SP 刚好够买已解锁的 458 Spider。你现在换车，还是把点数留着？',
              [('换车，之前就想把这辆法拉利放进车库', 'r'), ('先留点数，手头的车我还想多用一阵', 'g')],
              'GARAGE CARS', 'SP 为游戏奖励，不涉真实购买；假定当前车款已解锁。'),
    ]),
    ('外观从哪一步改', '从明确的车色、轮圈、贴纸及车牌内置操作取舍。', [
        scene('车身和轮圈还没配过', 'Cayman S 用的是默认外观。你先换整车涂装，还是先给轮圈上个色？',
              [('先选整车涂装，想把这一台的风格定下来', 'a'), ('先改轮圈，想看看只动一点会有多大差别', 'creative_option_review')],
              'DETAIL PAINT IGNITION', '假定对应涂装已经开放，仅改变车库外观。'),
        scene('换车牌还是留个小图案', '车漆已经合你意了，只想加一个小记号。你会改车牌文字，还是加一张贴纸？',
              [('写在车牌上，想用自己起的小名字', 'a'), ('贴一张图案，想从车身侧面就认出它', 'creative_option_review')],
              'DETAIL PAINT ENV', '只用游戏自带的车牌编辑和贴纸，不用现实牌照或下载素材。'),
        scene('条纹还有另一个颜色', '这辆 911 GT3 的条纹快挑好了。你想改成和车身反差大的颜色，还是选同一色系？',
              [('用反差大的，反正一眼就知道是我那辆', 'a'), ('选近的，想让它看起来像跟车一起做的', 'creative_option_review')],
              'DETAIL PAINT CARS', '使用游戏内已有的合法色彩及条纹选项。'),
    ]),
    ('红景郡地图怎么打开一局', '对屏幕上的已解锁项目及事件入口作出选择。', [
        scene('地图上有钟表也有方格旗', '红景郡地图同时亮着计时赛和竞速。你会先点钟表，还是先点方格旗？',
              [('点钟表，想只看自己这一趟的时间', 'score_goal_attempt'), ('点方格旗，想和电脑车比一次名次', 'k')],
              'ICON GPS', '题设为单机车手地图上实际已解锁的两种事件。'),
        scene('今天想去 Lagoon Trail', 'Lagoon Trail 已解锁。在车库地图里，你会直接选赛事起点，还是从车库开出去再找？',
              [('直接点赛事，想把时间留给这场比赛', 'stated_objective_progress'), ('从车库出去，想先看红景郡这段地图', 'w')],
              'COUNTY GARAGE ICON GPS', '只使用本体地图上的正常虚拟起点选择。'),
        scene('图标一多就找不到', '车库地图上图标挤在一起。下一场只想跑竞速，你会筛出旗子，还是去地图上找熟悉的赛名？',
              [('筛出竞速图标，想看清地图哪块还有比赛', 'navigation_information_review'), ('找熟悉的赛名，打算先重跑那场', 'route_choice')],
              'ICON GPS EVENTS', '第二选项指从地图上查看赛事显示名称，不假定有全局文本搜寻。'),
    ]),
    ('计时牌和时间差', '以本地目标时间、奖牌和真实赛事表达不同偏好。', [
        scene('Travelling Light 已有铜牌', 'Travelling Light 刚跑到铜牌。时间还够一场，你想重跑冲银牌，还是去试 Speed Hunter？',
              [('重跑，想看看这场还能不能更接近银牌', 't'), ('去 Speed Hunter，想先看看另一场的样子', 'w')],
              'GPS EVENTS IGNITION', '两个本地计时赛都已解锁，奖牌仅按本体结算。'),
        scene('Air Space 和清单进度', 'Air Space 已经拿牌，SpeedList 还剩别的目标。你会再跑这场，还是回去挑下一项？',
              [('再跑一遍，今天比较想看看这场的时间', 'score_goal_attempt'), ('回清单，想先把这一组目标做完', 'stated_objective_progress')],
              'GPS EVENTS LIST', '计时拿牌已完成，清单另有真实可查目标。'),
        scene('看计时还是看当场奖牌', '一场计时赛刚结束，屏幕上有成绩和奖牌。你会先记下时间，还是先翻看拿了哪档牌？',
              [('先记时间，想和自己下一次比', 'game_recording'), ('先看牌，想知道这次够到了哪一档', 'objective_requirement_review')],
              'GPS EVENTS', '只使用本次单机结果和肉眼查看的数据。'),
    ]),
    ('车手生涯清单怎么走', '用真实的 SpeedList 和生涯菜单看是先看任务还是推进。', [
        scene('Ignition 的几张清单', '第一章 Ignition 弹出几张 SpeedList。你会把能选的目标都翻一遍，还是先选有计时拿牌的那张？',
              [('先翻目标，想知道各清单这回要做什么', 'objective_requirement_review'), ('先选计时那张，想从自己想跑的项目开始', 'route_choice')],
              'IGNITION LIST', '选择的是本体可列出的目标类别，无需联机。'),
        scene('有一个目标刚画了勾', '这一场结束，SpeedList 刚完成一项。你会回藏身处看还差什么，还是开地图去找下一场？',
              [('回车库看清单，想确认刚才算的是哪一项', 'quest_progress_review'), ('开地图挑下一场，想顺手把进度接下去', 'stated_objective_progress')],
              'LIST GARAGE GPS', '当前选中车手清单，玩家只在正常赛事结束后操作。'),
        scene('清单结束后看到新一阶', '刚结算一张 SpeedList，车库多了新可选车辆。你会先看新车，还是先打开下一组目标？',
              [('先看车库，想知道刚解锁的是哪一台', 'r'), ('先看新目标，想决定下一次开游戏做什么', 'objective_requirement_review')],
              'IGNITION LIST CARS', '以实际会给新车解锁的本体清单为前提。'),
    ]),
    ('这次玩多长', '不同的游戏目标和当次时间如何分配。', [
        scene('只有空玩一场', '今晚想打一小局。地图上有旧的 Riverside Run，也有没跑的 Sun Valley Run，你点哪一个？',
              [('Riverside Run，想让今天在熟悉的一场结束', 'h'), ('Sun Valley Run，想认识一条新赛事', 'w')],
              'EVENTS GPS', '两项都在本作且已解锁，不要求限时内必定完成。'),
        scene('两项都能做的晚上', '挑好的 SpeedList 有计时目标。车库里还没决定轮圈颜色，你会先开计时，还是把轮圈改完？',
              [('先开计时，想把清单上的这一项完成', 'stated_objective_progress'), ('先改轮圈，想让出场画面是自己喜欢的配色', 'a')],
              'LIST GPS DETAIL', '两功能均为当前存档已开的单机入口。'),
        scene('接着跑还是结算', '普通单机赛事结束，车库里可以结算这一局的 SP。你想现在回藏身处，还是再开一场？',
              [('先回去结算，今天想有个收尾', 'pace_flexible'), ('再选一场，手感刚热起来', 't')],
              'GARAGE GPS', '没有追逐或脱离情景；只问比赛结束后的游戏会话安排。'),
    ]),
    ('选赛事先看什么', '区分本地界面的游戏目标、导航、赛事名称等信息如何使用。', [
        scene('还没见过的一个旗子', '地图上有个新解锁的旗子。你会先看赛名和类型，还是从地图开启它再看是怎么比？',
              [('先看赛事信息，确定是今天想玩的类型', 'game_reference_first'), ('先进赛事，看起点界面是什么样', 'available_operation_trial')],
              'ICON GPS EVENTS', '不需读取好友成绩，限已解锁的普通赛。'),
        scene('游戏小地图显示下一场', '在红景郡选好一场计时赛，小地图能显示游戏导航。你想先看大地图上的位置，还是先关地图回游戏？',
              [('先看大地图，想记住它落在哪一块', 'navigation_information_review'), ('先回游戏，需要时看小地图就好', 'available_operation_trial')],
              'ICON GPS', '讨论的只有游戏界面取舍，不给出路线。'),
        scene('车库地图有熟悉的赛事', '回到藏身处，地图两块都在亮。你会挑一个看名字就认得的赛事，还是从没去过的那块选？',
              [('选认得的，想把前一次没有玩够的那场接回来', 'r'), ('选没去过的，想看看游戏还有哪一片', 'w')],
              'GARAGE ICON GPS', '候选均为已经解锁的普通游戏赛事。'),
    ]),
    ('本体档案怎么选', '从两种生涯与每个存档独有的进度判断先看哪边。', [
        scene('两个生涯菜单', '《宿敌》有车手和警察两个生涯入口。你会先读车手 SpeedList，还是看另一个入口有哪些任务？',
              [('读车手清单，挑个自己想玩的目标', 'objective_requirement_review'), ('看另一套菜单，想知道两个入口的任务表有什么不同', 'i')],
              'IGNITION LIST GARAGE', '只比较菜单和目标表，不描述执行警察任务的做法。'),
        scene('回车库续上次进度', '隔了几天再开车手存档。先去车库看选中了哪辆车，还是先检查上回的清单？',
              [('先看车，想知道上回改完外观的是哪一辆', 'creative_option_review'), ('先看清单，想知道做到哪儿了', 'quest_progress_review')],
              'LIST GARAGE DETAIL', '使用自己的单机进度，不需要云档、好友或社区。'),
        scene('想换一种本地项目', '刚玩完几次快速计时，想换个节奏。你会打开车手清单挑目标，还是从地图进普通竞速？',
              [('打开清单，今天想照一组小目标慢慢做', 'stated_objective_progress'), ('从地图选竞速，想马上开始一场有电脑对手的比赛', 'available_operation_trial')],
              'GPS LIST EVENTS', '只用本体车手普通赛事和当前可选清单。'),
    ]),
    ('对哪辆车有印象', '回顾已开过的原版车辆和自己动过的外观。', [
        scene('第一辆 Cayman S', '想到《宿敌》开局的 Cayman S，你先记起自己的配色，还是第一场单机竞速的结果？',
              [('配色，看到就知道是我那辆', 'a'), ('赛事结果，记得第一次跑到终点的心情', 'f')],
              'IGNITION PAINT GPS', '回顾确实玩过的教学车以及已经结束的单人赛事。'),
        scene('看到 458 Spider 的解锁', '回想 458 Spider 刚解锁那次。最有印象的是车库突然多了一台喜欢的车，还是跑完那组清单？',
              [('那台车，想起当时终于见到它在车库里', 'r'), ('那组清单，想起逐项做完的成就感', 'g')],
              'CARS LIST GARAGE', '回顾本体实际达成的车手解锁和清单。'),
        scene('小小的车牌留到最后', '以前你改过一块游戏车牌。想起来，最喜欢的是写上去的文字，还是后来选出来的图案？',
              [('文字，车里算有了自己的小名字', 'a'), ('图案，试了几版才发现那块最配车身', 'creative_option_review')],
              'DETAIL PAINT', '仅回顾实际选过的游戏车牌外观。'),
    ]),
    ('旧赛事记住的是什么', '回顾本体单人赛事里最清楚的成绩和收尾体验。', [
        scene('第一次在 Travelling Light 拿牌', '想起 Travelling Light 第一次拿牌。你记得更清楚的是奖牌颜色，还是自己当时跑了多久？',
              [('奖牌颜色，看到结果就知道这次过了', 'objective_requirement_review'), ('用时，还想用它和下一次比', 't')],
              'GPS EVENTS IGNITION', '不依赖在线记录，按玩家当前回忆作答。'),
        scene('Lagoon Trail 的终点', '回想你跑过的一场 Lagoon Trail。先想到结算时的名次，还是地图上第一次认出那片区域？',
              [('名次，想起最后冲线的那点紧张', 'k'), ('那片地方，下一次在地图上看到马上就认出了', 'w')],
              'COUNTY GPS ICON', '回顾正常结束过的单机竞速和已见到的地景。'),
        scene('重跑一次的收获', '你重跑过一场 Speed Hunter。让你愿意开第三次的是时间更好，还是已经开始记得游戏里的路？',
              [('时间更好，想知道自己下一次能做到多少', 't'), ('记得这张图，比单看数字更让我想再回去', 'r')],
              'EVENTS GPS', '只比较本人单机游戏内经验，无驾驶建议。'),
    ]),
    ('你脑海里的红景郡', '从本体动态场景和地图显示回顾最能让玩家认出本作的部分。', [
        scene('红景郡有雨的一场', '想起游戏里碰过的雨天。你更记得画面里湿亮的路，还是自己的车在雨景里的颜色？',
              [('湿亮的路，一下就认出是红景郡那场', 'f'), ('车的颜色，和在车库里看到的像两种效果', 'a')],
              'ENV PAINT', '回忆实际遇到的游戏天气，只看美术和记忆。'),
        scene('车库地图逐渐被认识', '刚玩时地图上只有几项，后来解锁了更多。你更记得新图标亮起来，还是能凭名字认出老赛事？',
              [('新图标，想点开还没玩过的那一项', 'w'), ('老赛事，几个名字已经能想起当时的样子', 'r')],
              'GPS ICON EVENTS', '只指本体生涯解锁和个人记忆。'),
        scene('从藏身处再次出发', '玩过几处红景郡藏身处后，你记得更久的是车库里的那台车，还是出门看到的那片地景？',
              [('车库里的车，总想回去看看配好的外观', 'a'), ('门外的地景，换个起点还能看见不同地方', 'w')],
              'GARAGE ENV PAINT', '只回顾虚构地图读图和画面，不涉及脱离或转移技巧。'),
    ]),
    ('回想生涯里的几个节点', '回顾普通玩家在车手清单、结算、照料车库时重视的时刻。', [
        scene('Ignition 第一次结算', '回想第一章 Ignition。最想重来的是第一次挑清单的感觉，还是第一次把它做完？',
              [('挑清单的时候，很喜欢在几张里慢慢决定', 'objective_requirement_review'), ('清单做完的时候，终于把第一组目标划完了', 'g')],
              'IGNITION LIST', '只回顾本体车手生涯首章。'),
        scene('SP 终于够了的那次', '想起回藏身处结算，SP 第一次刚够买一台惦记的车。那次更开心的是数字终于够了，还是车出现在车库？',
              [('数字刚够，想起自己一场场攒起来', 'g'), ('车进车库，终于能用自己的配色看它', 'a')],
              'GARAGE PAINT CARS', '只回顾游戏点数和已拥有的车辆。'),
        scene('两个入口的记忆', '两个生涯菜单你都见过。回想《宿敌》，你更记得两边各用一套任务表，还是自己反复打开的那一套？',
              [('各有一套，点进另一个入口看到不同的目标很新鲜', 'i'), ('常开的那一套，回来就知道自己想玩什么', 'h')],
              'IGNITION LIST', '只问曾经看到的两个本体菜单。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'NFSRIPC{number:02d}'
    variants = []
    for index, (variant, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, choices, keys, limit = entry
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append(dict(id=f'{slot_id}.{variant}', scene=title, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'NFSR_{key}' for key in keys], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='needforspeedrivalspc', title='极品飞车：宿敌', game_ids=['steam-1262600'],
              scope='Windows 2013 本体可进入的单机藏身处、普通赛事、地图、计时、清单、虚拟外观。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['EA 通告 Steam 与 EA App 在线服务于 2025-10-07 终止。仅按能正常打开的原版单人体验作答。',
                               'Epic 的中文发行名为《极品飞车：宿敌》，PC 有繁体中文界面。',
                               '12 道专属题和 4 道跨游戏题，最多补问 2 道，每道专属题有 2 道替换。'],
              modes=[dict(id='default', label='极品飞车：宿敌 · PC 单人', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
