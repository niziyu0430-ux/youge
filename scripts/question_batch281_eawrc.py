"""Dedicated questions for EA SPORTS WRC 2023 base content on Windows."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/1849250/WRC/?l=schinese'
FORUM = 'https://forums.ea.com/discussions/wrc-general-discussion-en/'
DEEP = FORUM + 're-ea-sports%E2%84%A2-wrc-modes--features-deep-dive---discuss/8336087'
LAUNCH = FORUM + 'ea-sports%E2%84%A2-wrc---everything-you-need-to-know/8345018'


def source(key, title, url, supports, limits, kind='developer'):
    return dict(id=f'EAWRC_{key}', title=title, url=url, supports=supports, limits=limits,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中商店 · 2023 Windows 本体和扩展', STORE,
           ['App 1849250、Codemasters、2023 原作、有 PC 单人', '游戏无简体中文界面，Steam 简中买家评测超过 50 篇'],
           '24 为同作后续赛事赛季及扩展，题面限定 2023 本体内容。', 'official_store'),
    source('BASE', 'EA 发售资料 · 2023 赛历和车组', LAUNCH,
           ['2023 WRC、WRC2、Junior WRC 车组和涂装', '蒙特卡洛、葡萄牙、肯尼亚及日本等为发售地点'],
           '使用 2023 配置与已实装的本体玩法。'),
    source('LOCAL', '发售 FAQ 转录 · 拉力学校、单人快速和本地计时',
           'https://steamcommunity.com/app/1849250/discussions/0/3881599433118229516/',
           ['单人快速比赛、拉力学校和计时能离线使用，离线成绩不进入排行榜'],
           '仅指游戏能正常启动后的模式，不保证首次授权可离线。', 'firsthand_gameplay'),
    source('SCHOOL', 'Codemasters 玩法详解 · 拉力学校', DEEP,
           ['相同本体课程可选柏油、砂石和雪地', '课程可重玩，表现决定奖牌'],
           '取游戏界面和成绩，不解释现实驾驶方法。'),
    source('QUICK', 'Codemasters 玩法详解 · 单人快速比赛', DEEP,
           ['能自定级别、季节、天气、时段与赛段数，或快速生成组合', '能建常规或定速拉力，也能混搭'],
           '只选有效的本地比赛和本体地点。'),
    source('REGULAR', 'Codemasters 玩法详解 · 定速拉力', DEEP,
           ['定速拉力按接近目标的程度评分', '采用有别于普通赛段的游戏领航语音'],
           '不列现实速度、技术或操作建议。'),
    source('CAREER', 'Codemasters 玩法详解 · 生涯和车队日历', DEEP,
           ['生涯可由 Junior、WRC2 或顶组开始', '可设车队名字和颜色；有资助人目标、日历、招募队友和工程师'],
           '按当前存档可用的虚拟队伍选项。'),
    source('GOALS', 'EA 1.5.1 更新 · 生涯资助人目标', 'https://www.ea.com/security/news/patch-151',
           ['Benefactor Target 界面记录 WRC2 生涯进度'],
           '只讨论已经可见的游戏目标。', 'official_support'),
    source('CHAMP', 'Codemasters 玩法详解 · 2023 单人锦标赛', DEEP,
           ['选真实车手及车型投入 2023 赛季', '有短版和完整赛季，有 WRC、WRC2 和 Junior WRC'],
           '按 2023 本体界面，不假定具备扩展。'),
    source('BUILD', 'Codemasters 玩法详解 · Builder 外观及组别', DEEP,
           ['可为 WRC、WRC2、Junior 三组建车', '可编辑保险杠、灯、轮圈及内饰，保存后用于比赛'],
           '描述虚拟外观和选择界面，不提供机械参数。'),
    source('LIVERY', 'Codemasters 玩法详解 · 涂装和车手外观', DEEP,
           ['可选基础图案、漆面、贴纸、形状', '可设置本体已有头盔和比赛服，领航员着装配套'],
           '仅已拥有的内置外观。'),
    source('PHOTO', 'Codemasters 玩法详解 · 赛后回放和照片模式', DEEP,
           ['可在每段结束后回看', '从回放进入拍照，可用镜头、滤镜和相框'],
           '使用本地已出现的画面。'),
    source('TIME', 'Codemasters 玩法详解 · 计时赛', DEEP,
           ['计时赛按单车、单段、计时组织；Steam 本体有个人最佳成就'],
           '只使用玩家当场或自行保存的本地成绩。'),
    source('ROUTE', 'EA 赛段索引 · 本体瑞典、日本、希腊等站点',
           'https://www.ea.com/games/ea-sports-wrc/wrc-24/location-and-route-list-hub',
           ['可见瑞典、日本、蒙特卡洛、希腊和克罗地亚场地'],
           '索引中也含 DLC；只使用 2023 已有站点。'),
    source('CARS', 'EA 汽车清单 · 独立列出的 Base Game Cars',
           'https://www.ea.com/security/news/ea-sports-wrc-car-list',
           ['2023 GR Yaris Rally1、i20 N Rally1、Puma Rally1', 'Fabia RS Rally2、C3 Rally2、Fiesta Rally3', 'Lancia Stratos'],
           '仅选页面明确列为本体的车辆。'),
    source('ACCESS', 'EA 辅助功能 · 领航提示和车内视角', 'https://careers.ea.com/able/resources/ea-sports-wrc',
           ['领航提示可选标准或简化，可调播报时机', '驾驶席镜头可显示或隐藏方向盘与车手'],
           '只取本地数字界面；普通领航提示不改变定速赛事专用语音。', 'official_support'),
    source('DLC', 'EA 2024 赛季扩展边界',
           'https://www.ea.com/ea-studios/ea-sports/news/wrc24-gameplay-deep-dive',
           ['额外 2024 车型和赛历与 2023 本体不同，均进入同一个 PC 产品'],
           '只用本体赛历、赛段和车型。'),
]


def scene(title, prompt, choices, keys, limit):
    return title, prompt, choices, keys.split(), limit


GROUPS = [
    ('拉力学校练什么', '地面、奖牌和课程三项真实选择。', [
        scene('柏油课的银牌', '拉力学校的柏油课拿了银牌。还够练一次，要重来冲金，还是换雪地做同一课？',
              [('重来，想看看能不能拿金牌', 't'), ('换雪地，想试试同一课变了什么', 'compare_available_setup')],
              'SCHOOL LOCAL', '同一课程兼有柏油与雪地版本。'),
        scene('砂石练完的下一步', '砂石地上的第一课过了。你想点下一课，还是换柏油把这一课再试一次？',
              [('点下一课，想顺着课表接着学', 'stated_objective_progress'), ('换柏油，想看看换个地面后感觉差多少', 'i')],
              'SCHOOL LOCAL', '下一课已可用，只比较本地课程。'),
        scene('第一次打开课程列表', '学校菜单有课程名和奖牌。你会先随手开一课，还是先翻完课表？',
              [('先开一课，有了手感再接着选', 'available_operation_trial'), ('先看课表，想知道游戏会按什么顺序教', 'game_reference_first')],
              'SCHOOL LOCAL', '只比较本体课程进入方式。'),
    ]),
    ('快速比赛怎么排', '按本体快速比赛设置选择时间、场地和长度。', [
        scene('自选还是快速生成', '只有空玩一小会儿。快速比赛里，你会手选一段蒙特卡洛，还是看看快速生成给你排什么？',
              [('手选，先玩自己正想跑的那段', 'pace_flexible'), ('快速生成，想看看游戏会排出什么组合', 'i')],
              'QUICK BASE LOCAL', '快速生成按游戏当前可用内容生成，长度以结果为准。'),
        scene('日本站选时段', '快速比赛已选日本站。你会留上次的白天，还是改到黄昏换个画面？',
              [('留白天，想在同样条件下再跑一次', 'compare_available_setup'), ('换黄昏，想看同一站在另一种光线下的样子', 'a')],
              'QUICK BASE ROUTE', '使用当前赛段开放的本体时段。'),
        scene('希腊之后加不加一站', '自订赛只排了希腊的一段。今晚就跑这一段，还是再加一站克罗地亚？',
              [('先跑一段，今天想早点结束', 'pace_flexible'), ('加一站，想把两种地面排到同一场活动里', 'systems_builder')],
              'QUICK ROUTE', '克罗地亚为独立一站，两站均来自本体。'),
    ]),
    ('成绩想比较什么', '普通赛、计时、定速三种不同的游戏反馈。', [
        scene('瑞典站是常规还是定速', '选好瑞典站。快速比赛可以开普通拉力和定速拉力，你想比哪种成绩？',
              [('普通拉力，想看这一趟的用时', 'score_goal_attempt'), ('定速拉力，想看能离目标多近', 'objective_requirement_review')],
              'QUICK REGULAR ROUTE', '按本体自定事件中的可用瑞典赛段。'),
        scene('日本计时跑了第一遍', '日本站的一段刚跑完计时。时间还够一次，你会重跑，还是换到同站另一段？',
              [('重跑，拿刚才的成绩和自己比', 't'), ('换一段，想看看日本站另一个地方', 'w')],
              'TIME LOCAL BASE', '只比较自己的本地计时。'),
        scene('定速赛的两种反馈', '一场定速赛刚结束。你会先看最终得分，还是先回想哪段游戏提示让你印象最深？',
              [('先看得分，想知道结果离目标有多远', 'objective_requirement_review'), ('先想提示，有一段播报让我记住了那场', 'f')],
              'QUICK REGULAR', '只比较当前游戏分数与实际播报。'),
    ]),
    ('生涯先做哪一步', '围绕本体车队与资助人的真实选项。', [
        scene('首季从哪一组开始', '给自己的车队开新档。你会从 Fiesta Rally3 的 Junior WRC 起步，还是直接去顶组？',
              [('从 Junior 开始，想看自己的队一点点往上走', 'g'), ('直接进顶组，想一开始就比最高组别', 'k')],
              'CAREER CARS BASE', '新建本体生涯时两类可选，不假定自动晋级。'),
        scene('WRC2 赛后两个页面', 'WRC2 生涯刚结束一站。你先开日历，还是看资助人的目标进度？',
              [('看日历，想先弄清下个周末要做什么', 'work_task_preparation_plan'), ('看目标，想知道刚才那场推进了多少', 'quest_progress_review')],
              'CAREER GOALS', '两个页面都已可访问。'),
        scene('车队还有游戏预算', '本赛季还能招人。你会先看能不能添一位队友，还是先看可招募的工程师？',
              [('先看队友，想多一个人一起跑这个赛季', 'o'), ('先看工程师，想把现在的团队补起来', 'management_status_review')],
              'CAREER GOALS', '存档中两项都开放，预算为游戏资源。'),
    ]),
    ('锦标赛选哪一个开局', '本体赛事长度、车型和车手的选择。', [
        scene('2023 短赛季与完整赛季', '2023 锦标赛可选短版或整季。你第一次会选哪个？',
              [('短版，想先打完一整套看结果', 'pace_flexible'), ('整季，想把本体日历上的各站都走一遍', 'g')],
              'CHAMP BASE DLC', '只取 PC 2023 本体赛历。'),
        scene('顶组遇到熟车和新车', '已经点进 2023 顶组。你会选熟悉的 GR Yaris，还是换没怎么开过的 Puma？',
              [('选 GR Yaris，想用熟车跑完一季', 'g'), ('选 Puma，想试一下这台车配上整季是什么体验', 'available_operation_trial')],
              'CHAMP CARS DLC', '本体的 2023 Rally1 车组已可选。'),
        scene('WRC2 名单怎么翻', '准备开 2023 WRC2。名单上有 Fabia RS Rally2 和 C3 Rally2，你会先按什么选？',
              [('先找喜欢的车型，想开那辆车跑一季', 'r'), ('先找熟悉的车手，想用那位车手的组合', 'o')],
              'CHAMP CARS BASE', '两款均来自本体名单。'),
    ]),
    ('Builder 先做什么', '造车级别、部件外观和涂装中的选择。', [
        scene('造一台 Junior 还是 WRC2', 'Builder 还没选组别。今天想造台 Junior 练手，还是直接做一台 WRC2？',
              [('选 Junior，想先把一台从头做完', 'creative_edit_trial'), ('选 WRC2，想做给常跑的组别用', 'stated_objective_progress')],
              'BUILD CHAMP', '只选游戏内建车允许的组别。'),
        scene('车身选好了', 'Builder 的车身选好了。你会接着看车灯和轮圈，还是切进座舱看看？',
              [('看灯和轮圈，想先定下来车外的样子', 'a'), ('先配座舱，想先改自己玩时一直看到的地方', 'creative_option_review')],
              'BUILD LIVERY', '只选择内外观。'),
        scene('车贴要不要加', '自制车已经有底纹和底色。你会加个标记，还是先用这套涂装去单人比赛？',
              [('加个标记，想让回放里一眼能认出它', 'a'), ('先去跑，想看看它出场是什么样', 'available_operation_trial')],
              'BUILD LIVERY QUICK', '使用已保存的本体车辆和自带涂装。'),
    ]),
    ('终点后留哪一幕', '赛后回放、拍照与继续赛事之间的取舍。', [
        scene('蒙特卡洛结束的一段', '蒙特卡洛刚跑完一段。你会先点回放找想拍的画面，还是看完成绩接下一段？',
              [('开回放，刚才有个画面想留一下', 'game_recording'), ('继续，想把今天排的比赛跑完', 'stated_objective_progress')],
              'PHOTO QUICK BASE', '当前还有下一本体赛段，回放在赛段结束后可进。'),
        scene('日本站雨景的照片', '日本站的雨景停在拍照模式。你先试相框，还是先挑滤镜？',
              [('先试相框，想看车和背景怎么放在一起', 'creative_workflow_plan'), ('先试滤镜，想把刚才的光线留住', 'a')],
              'PHOTO QUICK BASE', '已进入本地内置摄影。'),
        scene('自己的车第一次进回放', '回放看到自制车。你会换个角度看车身另一侧，还是留在这个能看见赛道的远景？',
              [('换角度，想找出自己改过的那几块', 'creative_option_review'), ('留远景，想把车和当时的地方一起记住', 'a')],
              'PHOTO LIVERY BUILD', '回放确有拍到该车和地景。'),
    ]),
    ('希望游戏怎么提示', '真实存在的音画选项，用于表达不同信息偏好。', [
        scene('提示听起来有点密', '普通拉力的领航提示能选标准或简化。上次觉得太密，下一场你会换吗？',
              [('换简化，想先听懂那些主要提示', 'compare_available_setup'), ('留标准，想慢慢认熟完整的提示', 'game_reference_first')],
              'ACCESS BASE', '普通游戏语音界面，不涉及实际驾驶指令。'),
        scene('瑞典一局的播报时机', '上次玩瑞典，你挺喜欢领航的内容。下次想试一下播报时机，还是保持原样？',
              [('只改时机，想比较同一句提示在游戏里会是什么感觉', 'compare_available_setup'),
               ('先照旧，已经习惯这套提示了', 'h')],
              'ACCESS QUICK ROUTE', '只改游戏内提示时机，不给推荐数值。'),
        scene('驾驶席里想看到什么', '车内镜头能显示方向盘和游戏车手。你想只留方向盘，还是两样都看见？',
              [('只留方向盘，车内画面简单一点', 'compare_available_setup'), ('两样都留，想看到角色和车在同一个画面里', 'a')],
              'ACCESS BASE', '使用本体显示选项，无需外设。'),
    ]),
    ('第一次觉得玩懂了', '回顾学校奖牌、定速和跨级生涯。', [
        scene('第一块雪地奖牌', '还记得第一块雪地奖牌吗？更喜欢终于过关，还是发现同一课到雪地像换了一课？',
              [('终于过关，那块奖牌让我想点下一课', 'g'), ('换个地面有新感觉，想接着试别的地面', 'i')],
              'SCHOOL LOCAL', '回顾自己实际完成的本体雪地课。'),
        scene('定速那场不盯最短时间', '想起跑过的定速拉力，你更记得成绩贴近目标，还是一路听见的不同播报？',
              [('成绩贴目标，玩完后记的是离目标多远', 'objective_requirement_review'), ('不同播报，一听就能想起那段游戏', 'f')],
              'QUICK REGULAR', '回顾实际进行过的本地定速事件。'),
        scene('Fiesta Rally3 开始的档', '想起从 Fiesta Rally3 起步的档，你更想念养自己的队，还是第一次打开更高级别的菜单？',
              [('养队那段，想记得一路和谁一起跑过', 'g'), ('换级别的那次，一口气看到新车和新名单', 'w')],
              'CAREER CARS', '曾在本体生涯实际体验过两个级别。'),
    ]),
    ('脑海里还留着哪一站', '从本体地图、天气和照片回顾喜欢的体验。', [
        scene('蒙特卡洛换过两种天气', '蒙特卡洛同一段换过两种天气。让你想再跑一局的是不同天气，还是上次留下的成绩？',
              [('天气，想再看看同一片地方会变成什么样', 'a'), ('成绩，想用相同条件再和自己比一次', 't')],
              'BASE QUICK LOCAL', '仅回顾本地快速比赛和个人结果。'),
        scene('从希腊换到克罗地亚', '希腊和克罗地亚都跑过。你记住的是换站那一下，还是其中一站本身？',
              [('换站，一下子看到另一种地面和画面', 'i'), ('其中一站，只想到名字就能认出那张图', 'r')],
              'ROUTE QUICK BASE', '使用 2023 本体的两站。'),
        scene('日本站留过一张照片', '想起日本站从回放里取的照片。更想记住车身图案，还是旁边的风景？',
              [('车身图案，正好能看出我改的地方', 'a'), ('旁边的景色，光看它就想到那一段', 'w')],
              'PHOTO LIVERY BASE', '回顾实际取过景的本地赛段。'),
    ]),
    ('开过的原版车', '不同年代的本体车型和自己保存过的外观。', [
        scene('兰旗亚 Stratos 开完以后', '开过 Stratos 后，下次更想挑另一辆老车，还是留着它把同一段再跑一次？',
              [('再挑辆老车，想试试别的年代', 'w'), ('留 Stratos，有点熟了，想接着和自己比', 't')],
              'CARS QUICK TIME', 'Stratos 来自本体车表。'),
        scene('顶组最想回忆的那一秒', '在 2023 顶组选过 i20 N。你更记得选到这台车，还是看到熟悉的车手名字？',
              [('选到车，喜欢游戏里这台车的外形', 'a'), ('看到车手，想用熟悉的搭档跑完一季', 'o')],
              'CARS CHAMP BASE', '回顾本体锦标赛使用过的车型及车手。'),
        scene('自制车第一次真的上场', '第一台 Builder 车已经跑过一场。最记得它做好那会儿，还是第一次进赛段看到它？',
              [('做好时，终于把外观配顺眼了', 'creative_option_review'), ('进赛段，看到它出场才觉得这是我的车', 'f')],
              'BUILD LIVERY QUICK', '已保存并使用于本地比赛。'),
    ]),
    ('愿意再开一季的理由', '回顾赛程、经营和个人成绩。', [
        scene('2023 短赛季结束', '你结束过一个 2023 短赛季。让你想再开的是自己的总成绩，还是想换一组车手再跑？',
              [('总成绩，想下次再和这季的自己比', 'k'), ('换车组，想用另一对搭档走过这些站', 'i')],
              'CHAMP CARS BASE', '回顾本地本体短赛季。'),
        scene('赛后看到某个目标进展', '某个生涯周末结束，你记得的是资助人进度动了，还是日历上排的事终于做完？',
              [('资助人进度，总算看到一个目标往前了', 'quest_progress_review'), ('按计划完成从开周末到跑完最后一段', 'g')],
              'CAREER GOALS', '回顾实际玩过的车队日历及目标。'),
        scene('自定赛最值得留下的东西', '你跑过一个多站自定赛。最想留下的是几站的组合，还是其中一段的个人成绩？',
              [('几站组合，下次还想照这个顺序开', 'systems_builder'), ('个人成绩，还想拿那一段单独再比', 'score_goal_attempt')],
              'QUICK TIME LOCAL', '只取自己的本地比赛和成绩。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'EAWRCPC{number:02d}'
    variants = []
    for index, (key, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, choices, sources, limit = entry
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append(dict(id=f'{slot_id}.{key}', scene=title, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'EAWRC_{key}' for key in sources], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='easportswrc2023pc', title='世界拉力锦标赛 EA WRC', game_ids=['steam-1849250'],
              scope='Steam Windows 2023 本体的单人学校、快速比赛、计时、锦标赛、生涯、涂装和回放拍照。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['2024 为原作后续扩展，题用 2023 已实装正篇。',
                               '题目只用能启动游戏后的本地玩法，不要求线上排行、订阅或扩展。',
                               '12 道专属加 4 道跨游戏题，最多 2 道补问，专属题各有两道替换。'],
              modes=[dict(id='default', label='EA SPORTS WRC · 2023 本体单人', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
