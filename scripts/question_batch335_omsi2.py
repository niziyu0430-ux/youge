"""Original questionnaire for the Windows OMSI 2: Steam Edition base game."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/252530/OMSI_2_Steam_Edition/?l=schinese'
AEROSOFT = 'https://www.aerosoft.com/en/shop/games/bus-train/simulators/1775/omsi-2?c=2608'
MANUAL = 'https://cdn.steamstatic.com/steam/apps/252530/manuals/Manual_OMSI2_EN.pdf?t=1640159679'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'OMSI2_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 正式 Windows 本体 · OMSI 2: Steam Edition', STEAM,
           'MR-Software 设计、Aerosoft 发行，2013-12-11 原生 Windows，本体单人模拟，店名仍使用原文。',
           '本体不含简中界面，简中相关文案只用作题包描述；不借用独立社区客户端或资料片。', 'official_store'),
    source('ALIAS', '中文 PC 实况 · 巴士模拟2', 'https://www.bilibili.com/video/BV1Pu411R7Bw/',
           '中文 PC 实况为 OMSI 2 使用“巴士模拟2”一称，并展示游戏自带虚构地图 Grundorf 的 76 路。',
           '实录另用非本体车体，来源仅用于中文叫法和原图验证；题目用原版 MAN 车辆。', 'firsthand'),
    source('BERLIN', 'Aerosoft 原版介绍 · 斯潘道线路', AEROSOFT,
           '5 路从 Ruhleben 到 Nervenklinik，本体还包括 92 路以及延伸到 Falkensee 的 137 路。',
           '只按游戏中对应历史年份打开线路，不使用现实当前交通时刻。', 'official_product'),
    source('HISTORY', 'Aerosoft 原版介绍 · 1986 至 1994 年', AEROSOFT,
           '年代系统模拟 1986 至 1994 年的柏林斯潘道，反映德国统一前后街景、线路和建筑变化。',
           '比较游戏两张年代快照时在起始界面选择日期；不允诺载入后换年。', 'official_product'),
    source('RENUMBER', 'Steam PC 随附手册 · 线路号和年代', MANUAL + '#page=75',
           '1991 年 6 月游戏线路更号：5/130、92/137；夜班分别沿用 5N/N30、13N/N33 的对应组合。',
           '只是本体日期和路线关系，不使用真实线路、代码、站点动作和职业规范。', 'official_support'),
    source('GRUNDORF', 'Steam PC 随附手册 · 虚构 Grundorf 76 路', MANUAL + '#page=27',
           'Grundorf 是短小教学图，76 路在北侧农场与 Einsteindorf 医院间；有游戏时刻表与到站报告。',
           '只讨论原图的界面和场景，站名提供便于辨认的简短译意。', 'official_support'),
    source('BUS', 'Aerosoft 原版介绍 · MAN 车型', AEROSOFT,
           '原版四大家族为 SD200、SD202 双层、NL202 单层和 NG272 铰接；不同车辆有可见车身、内饰与不同声音。',
           '只问软件内体验、车型美术；不讲真实机械、操作和维修。', 'official_product'),
    source('GARAGE', 'Steam PC 随附手册 · 选车与涂装', MANUAL + '#page=19',
           '车辆选择面板有制造商、车型、已有车漆和车号。地图上可以观察已有 AI 车辆也可新建自己的车。',
           '未引用车辆操作流程；比较原版已有配置，并以无活动班次为前提。', 'official_support'),
    source('CAMERA', 'Steam PC 随附手册 · 司机、乘客、外部和地图镜头', MANUAL + '#page=22',
           '有司机、乘客、跟车外部和自由地图视角；在乘客视角可换座，例如到双层车的上层。',
           '符合游戏地图查看用途，题面切镜头均以场景开始前或静止时为前提。', 'official_support'),
    source('TIME', 'Steam PC 随附手册 · 时刻表界面', MANUAL + '#page=39',
           '班次菜单可选线路和日期内可用的车次，预览下一班；部分夜班按游戏时刻才显示，司机视角可另看时刻表。',
           '所有选项用相应虚拟日期和菜单显示为条件，不使用真实时刻、导航、速度和驾驶动作。', 'official_support'),
    source('RESULT', 'Steam PC 随附手册 · 报告与游戏导航提示', MANUAL + '#page=31',
           '完成玩家班次可读到站结果并查看与时刻表的偏差；本体有可显示的引导箭头。',
           '只在游戏界面讨论复盘，不教交通操作、追赶时间或实车注意事项。', 'official_support'),
    source('SAVE', 'Steam PC 随附手册 · 保存情景和乘客状态栏', MANUAL + '#page=32',
           '可保存地图、车辆、环境天气、日期时刻并从开始页载入；游戏状态显示允许显示或隐藏乘客请求信息。',
           '不推断跨版本兼容；只问游戏文字和乘客语音选项，不教现实售票。', 'official_support'),
    source('WEATHER', 'Steam PC 随附手册 · 天气与时间设置', MANUAL + '#page=18',
           '天气菜单可选预设；无生效班次时能改当日时刻，跨历史事件用起始日期加载。',
           '仅改变游戏画面气氛，不包含现实天气驾驶或装备技巧。', 'official_support'),
]


GROUPS = [
    ('本体两张图从哪一张开始', '使用确切游戏地图与班线，问玩家先体验的内容。', [
        ('Grundorf 76 或斯潘道', '今天只想玩一班。开 Grundorf 的 76 路，还是进柏林斯潘道？',
         [('开 76 路，熟悉的短线一趟就能收工', 'pace_flexible'), ('进斯潘道，想顺路看看这次会遇见哪些街景', 'i')], 'GRUNDORF BERLIN STEAM'),
        ('斯潘道早年 5 路与 92 路', '斯潘道早年的存档里，5 路和 92 路都能选。你先跑哪条？',
         [('5 路，想从 Ruhleben 那边看看熟悉的街景', 'p'), ('92 路，想去市政厅那边看看另一带的站', 'i')], 'BERLIN RENUMBER TIME'),
        ('76 路先看端点还是选班次', '第一次进 Grundorf。你是先用地图镜头看看农场和医院，还是直接挑 76 路的班次？',
         [('先看两端，想知道这段小镇在图上怎么摆', 'navigation_information_review'), ('先挑一班，想随着游戏流程认识这一段', 'i')], 'GRUNDORF CAMERA TIME'),
    ]),
    ('开斯潘道的新档怎么选年代', '聚焦版本明确的旧市区、路线变化和扩展方向。', [
        ('最早和较晚的斯潘道', '新开斯潘道时，你更想选 1986 年，还是选 1994 年？',
         [('1986，想看看手册里说的老街最早是什么样', 'a'), ('1994，想看后来的扩线和车站画面', 'i')], 'HISTORY BERLIN'),
        ('5 路和后来改名的 130', '熟悉的是老 5 路。今晚重开，你是留在原来的年代，还是选能见到 130 路的年份？',
         [('留老年代，想把已经认熟的一趟跑完整', 'p'), ('换年代，想对比同一线路后来有哪些变化', 'i')], 'HISTORY RENUMBER'),
        ('去过老 92 后的 Falkensee', '已经玩过老 92 路。新开斯潘道时，要不要改去能选到 137 路的年份？',
         [('改年份，想看看 137 延伸到 Falkensee 后的场景', 'i'), ('留原年份，想完成先前没跑完的那一段', 'f')], 'BERLIN HISTORY RENUMBER'),
    ]),
    ('在正式选车菜单里定外观', '通过本体选车、车型与车身颜色呈现选择。', [
        ('Grundorf 的单层或双层', '76 路先到选车界面。你想看看 NL202 单层，还是用熟悉的 SD200 双层？',
         [('选 NL202，想换一种车厢看看这张图', 'i'), ('选 SD200，想用自己最认得的双层样式', 'p')], 'BUS GARAGE GRUNDORF'),
        ('斯潘道铰接还是双层', '斯潘道能选 NG272 铰接车，也能选 SD202 双层车。你先看哪台？',
         [('看 NG272，想先看看长车厢的布局', 'i'), ('看 SD202，想研究自己熟悉的双层车座位', 'navigation_information_review')], 'BUS GARAGE CAMERA'),
        ('涂装和车号留一个细节', '新车已经选好车型。你想先换成喜欢的涂装，还是先挑车号？',
         [('定涂装，想看这套颜色放在地图里是什么样', 'creative_edit_trial'), ('挑车号，想和之前记下的那台配成一组', 'f')], 'GARAGE BUS'),
    ]),
    ('时刻表显示哪些事', '在模拟班次和日常选择中看时间安排。', [
        ('下一班还是晚一班', '76 路的班次菜单里还有几个可选时间。你会开最早那班，还是往后翻一班？',
         [('最早那班，想把这趟先定下来', 'p'), ('往后翻，想看看同条线还有哪些合适的时间', 'navigation_information_review')], 'GRUNDORF TIME'),
        ('按表做一趟或只看城', '今晚打开斯潘道，你会安排一趟有时刻表的游戏班次，还是先用地图镜头逛？',
         [('选有时刻表的一趟，想有个明确的开始和结束', 'f'), ('地图逛一段，想看看白天没留意过的地方', 'i')], 'TIME CAMERA BERLIN'),
        ('到站报告或先结束', '76 路到终点，报告已经出来。你是先看偏差，还是结束这趟收工？',
         [('看偏差，想知道时刻表上哪几站差得最多', 'management_status_review'), ('先收工，记得完成这一趟就挺满足', 'pace_flexible')], 'RESULT GRUNDORF'),
    ]),
    ('镜头先留在车里还是地图上', '只问可见的停靠画面、车内座位和取景。', [
        ('停着的双层车上层或前排', 'SD202 在场景里停着。切乘客视角后，你想先看上层，还是坐到前排看看？',
         [('先上层，想从平时坐不到的位置看街', 'i'), ('看前排，想知道这台车为什么看着这么熟', 'a')], 'CAMERA BUS'),
        ('外部镜头或地图镜头', '刚打开斯潘道，还没开始班次。要看车站附近，你用跟车的外部镜头，还是地图镜头？',
         [('跟车，看公交放在街边时的比例和颜色', 'creative_edit_trial'), ('地图，想弄清周边的几处标志建筑', 'navigation_information_review')], 'CAMERA BERLIN'),
        ('NG272 的尾段或司机位', '选好了 NG272。开始班次前，你想从乘客位看尾段，还是从司机位看看内饰？',
         [('看尾段，想看看铰接车后半截的布局', 'i'), ('看司机位，想把窗口这一边的细节看清楚', 'a')], 'CAMERA BUS GARAGE'),
    ]),
    ('游戏光线和环境怎么设', '只谈模拟画面的时刻与天气。', [
        ('夏日预设或另一个已选天气', 'Grundorf 的天气菜单开着。你想用教程里的夏日预设，还是试另一种天气？',
         [('回夏日预设，想看到上回熟悉的小镇样子', 'p'), ('换天气，想对比同一条路的画面', 'creative_edit_trial')], 'WEATHER GRUNDORF'),
        ('早晨或夜景地图', '斯潘道还没开班次。你准备选早晨看街景，还是换夜里看车站灯光？',
         [('选早晨，想看清沿街那些老建筑', 'a'), ('选夜里，想看看同一带亮灯以后有什么不同', 'i')], 'WEATHER BERLIN HISTORY'),
        ('夜班菜单或先看无班夜景', '游戏里已经到了能选 N33 的夜间时段。你想先看 N33 班次，还是先看一会儿夜景？',
         [('看 N33，想先知道夜班这一趟的安排', 'navigation_information_review'), ('先看夜景，好奇白天熟的地方到了晚上怎样', 'i')], 'TIME RENUMBER WEATHER'),
    ]),
    ('怎么设置乘客的游戏信息', '以实际状态显示、语音和线路符号观察阅读方式。', [
        ('乘客文字或仅听语音', '你能听到游戏乘客说话，也能显示文字。下一趟你会把文字打开吗？',
         [('打开，想看清刚才没听明白的意思', 'navigation_information_review'), ('暂时关着，想专心听这一车人的声音', 'a')], 'SAVE STEAM'),
        ('车外线路牌或车内班次表', '斯潘道的车停好了。想确认是不是刚选的线路，你先看哪块？',
         [('看车外线路牌，想确认画面上能不能一眼认出来', 'creative_edit_trial'), ('看班次表，想把线路号和最后一站一起核对', 'management_status_review')], 'TIME CAMERA BERLIN'),
        ('终点前看看下一班还是记下这一班', '已经在 Grundorf 到了医院终点。你先看下一班信息，还是先把刚才这一趟的结果看完？',
         [('先看下一班，想知道回程能接在什么时候', 'management_status_review'), ('先看结果，想把这一趟怎么完成的记住', 'game_recording')], 'TIME RESULT GRUNDORF'),
    ]),
    ('离开前保存什么样的游戏情景', '使用真实情景保存、续玩和新开。', [
        ('留斯潘道这份历史情景', '刚挑好斯潘道的年代和车。要退出时，你会保存这份情景，还是下回重新搭？',
         [('保存，想原样接着玩这个年代和这台车', 'f'), ('下回重新搭，想每次找到不同的组合', 'i')], 'SAVE HISTORY GARAGE'),
        ('续上次的 Grundorf 或换新预设', '上次把 Grundorf 的天气和车型一起存了。你会读档，还是今天按另一套环境重开？',
         [('读档，想把刚才熟悉的小镇氛围接回来', 'p'), ('重开，想换个时刻看看小镇另一面', 'creative_edit_trial')], 'SAVE WEATHER GRUNDORF'),
        ('选 AI 车标记或自己从菜单加车', '斯潘道还没开时刻表，地图里已经能看到原版 AI 车辆。你先看地图里的车，还是先开选车界面？',
         [('先看地图已有的车，想看看街上现在有什么', 'i'), ('先开选车，想把自己要看的车型和涂装挑出来', 'creative_edit_trial')], 'GARAGE CAMERA'),
    ]),
    ('回想斯潘道年代变化', '根据已体验的历史预设和游戏线路回忆。', [
        ('前后年份的街景和线路', '两个年代的斯潘道都见过。你先想起街面和建筑变了，还是线路号变了？',
         [('街面，想起的是在车窗外看到的背景', 'a'), ('线路号，留意过同一条线路前后是怎么接上的', 'navigation_information_review')], 'HISTORY RENUMBER'),
        ('Ruhleben 或 Falkensee', '回想最能代表本体的一处景，你会选 Ruhleben 附近，还是 Falkensee 那头？',
         [('Ruhleben，记得早些年份从那儿出发的画面', 'a'), ('Falkensee，记得线路延伸后第一次去那一带', 'i')], 'BERLIN HISTORY'),
        ('虚构农场或老市政厅', '玩过 Grundorf 的农场站，也玩过斯潘道市政厅。哪一站更让你想回来看看？',
         [('农场，喜欢认得路以后能慢慢看一遍', 'p'), ('市政厅，想再看看附近没留心的街和车站', 'i')], 'GRUNDORF BERLIN'),
    ]),
    ('回忆车型的样子和声音', '用原版车身、乘客角度与声音回顾车型偏好。', [
        ('双层视野和铰接布局', '双层车上层和 NG272 后半截都看过。哪边会让你想再打开乘客视角？',
         [('双层上面，能看见平时没留意的街景', 'a'), ('NG272 后半截，喜欢对照不同车厢的空间', 'i')], 'CAMERA BUS'),
        ('涂装和声音的记忆', '原版 MAN 车你玩了几种。现在较先想起的是车身涂装，还是某一台车的声音？',
         [('涂装，我记得颜色落在那个年代的街上是什么样', 'creative_edit_trial'), ('声音，听两秒就能让我想起自己常开的那台', 'a')], 'BUS GARAGE'),
        ('上层座位或地图全貌', '你从 SD200 上层看过小镇，也从地图镜头俯看过它。现在先想起的是哪一种？',
         [('上层，场景离窗口有多远我都记得', 'a'), ('地图，喜欢最后能认出整张图各地怎么连起来', 'navigation_information_review')], 'CAMERA BUS GRUNDORF'),
    ]),
    ('时刻和乘客哪一种更留得住', '从可见报告、乘客反馈与游玩选择回顾兴趣。', [
        ('到站报告或乘客的声音', '跑过有时刻表的 76 路。记得更清楚的是抵达后的报告，还是车上说话的声音？',
         [('报告，喜欢知道自己是在哪几站跑顺了', 'game_recording'), ('乘客声，让我记得这一趟有几段特别安静', 'a')], 'SAVE RESULT GRUNDORF'),
        ('短线收尾或较长游览', '短短一班 Grundorf，和在斯潘道多看了几处的那趟，哪种比较像你想复习的 OMSI 体验？',
         [('短班，我会记得刚刚好完整玩一趟的感觉', 'f'), ('多看几处，没照着想好的目的地也挺有意思', 'i')], 'GRUNDORF BERLIN CAMERA'),
        ('同景比较时间或保持熟悉班次', '同一张图的白天和夜里都玩过。后来更想再换时段，还是回自己已经熟悉的班次？',
         [('换时段，想看同一张图还会有什么差别', 'i'), ('回熟班，想再走一趟就知道下一站是哪的路线', 'p')], 'WEATHER TIME BERLIN'),
    ]),
    ('再次打开游戏会想看什么', '用情景存档、地图与车辆配色回想复玩动力。', [
        ('读档续班或再开一个年代', '已经存过一份斯潘道情景。隔几天回来，你通常是接它，还是新开另一个年代？',
         [('接存档，喜欢把已经开始的情景接完', 'f'), ('开新年代，想看看认得的那片街会变多少', 'i')], 'SAVE HISTORY'),
        ('收藏的车型或下一站', '还记得一台自己选过涂装的 SD200。再打开时，你更想找回那台车，还是先选一条不同的本体线？',
         [('找回那台车，认得它时就像回到熟悉的地方', 'a'), ('挑另一条线，想看在另一带的街景里看这台车', 'i')], 'GARAGE BUS BERLIN'),
        ('晚年 137 班次或保存的夜景', '玩过 1994 年的 137 路，也保存过一次斯潘道夜景。哪段更容易让你又想开游戏？',
         [('137，想沿线路再把那几个站连起来', 'f'), ('夜景，想回到当时那盏灯照出来的画面', 'a')], 'RENUMBER BERLIN WEATHER SAVE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'OMSI2PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'OMSI2_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 Steam Windows OMSI 2 本体已玩过的地图、时代、车型和画面回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='omsi2steameditionpc', title='OMSI 2: Steam Edition', game_ids=['steam-252530'],
              scope='Windows Steam 正式本体：Grundorf、斯潘道的年代与线路，四款 MAN，时刻菜单、状态、外观及视角。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 英文正式名 OMSI 2: Steam Edition，简体中文玩家常搜“巴士模拟2”。原版游戏界面为英、德、法等商店已列语言。',
                               '本体地图为 Grundorf 与柏林斯潘道。5/130、92/137 与夜班按年代、游戏时间区别。',
                               '题面仅操作界面、选择历史情景和比较体验，未使用实际驾驶、车辆机械或现实售票流程。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='OMSI 2 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
