"""STAR WARS: Galactic Racer, PC standard single-player content."""

from question_authoring import SIGNALS


OFFICIAL = 'https://starwarsgalacticracer.com'
CN = 'https://store.steampowered.com/app/4078430/?l=schinese'
LAUNCH = 'https://www.starwars.com/news/star-wars-galactic-racer'


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SWGR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Fuse/Secret Mode · Steam 简中本体与剧情名称', CN,
           'Steam App 4078430 支持原生 Windows，2026-10-06 发售。简中用《星球大战：银河赛车手》、幽影、陆行艇、飞行摩托、滑橇艇、飞梭赛车。',
           '只用标准版；三台 Kor Sarun 专享载具和三项街机试炼属豪华版。'),
    source('TC', 'Fuse/Secret Mode · Steam 繁中本体名称', 'https://store.steampowered.com/app/4078430/?l=tchinese',
           '繁中显示《星際大戰：銀河賽車手》，与简中同一 App。',
           '只用于中文检索名。'),
    source('SHIP', 'Lucasfilm · 10 月正式发售公告', LAUNCH,
           'Windows PC 已发售；有战役、情境挑战和街机，七个星球。正式支持幽影、塞布巴、Kestar Bool 与单人飞梭。',
           '当前答题范围为本人玩过的正式标准版。', 'publisher_press'),
    source('OFFLINE', '发行团队 · PC 首启认证和离线模式 FAQ',
           'https://steamcommunity.com/app/4078430/discussions/0/757303296993155447/',
           'Windows 初次启动要求联网认证；之后战役、街机和情境可离线。街机联网排行分开。飞梭车固定，不能自己装件。',
           '题面不要求在线排行榜、匹配、分屏或未来新增选项。', 'official_support'),
    source('TOUR', 'Lucasfilm · 银河巡回的分支与继承', LAUNCH,
           '单人战役每轮可选赛事路线，有不同奖励，出局可重开并带入某些已解锁内容。',
           '不假设任意赛事始终出现在每一轮，也不涉及任何投注。', 'publisher_press'),
    source('DEMO', 'Xbox Wire 实机 · 三幕、弯道词条与动力词条',
           'https://news.xbox.com/en-us/2026/06/23/star-wars-galactic-racer-turns-podracing-into-roguelite/',
           '亲玩确认三幕银河巡回、不固定赛事分支、每站可选加力或弯道升级，多种飞行器各有不同游戏特长。',
           '用来交叉确认正式公告已保留的规则。不把试玩平台当 Windows 产品证据。', 'firsthand'),
    source('GARAGE', 'Fuse · Hibi 维修区、Derven Acos 和飞梭',
           f'{OFFICIAL}/news/official-star-wars-galactic-racer-story-trailer/',
           '每颗星球的休息区有 Hibi 工坊，可在赛前用已得部件。Derven Acos 是综合各地条件的专用赛场。街机一开始可玩飞梭。',
           '只使用已拥有的零件和游戏里的数值；飞梭保持固定车辆。', 'publisher_press'),
    source('RIVAL', 'Fuse · Vranki、Sidon、Q-33N 和 Biddy Blas',
           f'{OFFICIAL}/news/star-wars-galactic-racer-rivals-and-backers/',
           '战役进联赛后从赞助方选择，合同目标影响本轮；Vranki 有虚构飞跃目标，另有 Sidon Ithano、Q-33N。Biddy Blas 会卷入对手叙事。',
           '只问人物和虚构合同目标，不涉及赌注或现实危险行动。', 'official_support'),
    source('BUILD', 'Fuse · 车种、部件、能力和风格组合',
           f'{OFFICIAL}/news/star-wars-galactic-racer-game-tactics/',
           '正式版三个可配置反重力车种的搭配由部件、Racer Style 和能力组成。',
           '只问特性文字、外观与游戏菜单里的搭法。', 'official_support'),
    source('CAST', 'Lucasfilm · 幽影与 Darius Pax 的前史', 'https://www.starwars.com/databank/shade',
           'Pax 招募幽影进入联赛；Kestar Bool 是幽影故乡故事和登顶主线的对手。',
           '以本人已经看到的剧情为准。', 'publisher_press'),
    source('WORLDS', 'Lucasfilm · 赛道中的风景与人物',
           'https://www.starwars.com/news/star-wars-galactic-racer-gameplay-trailer',
           'Sentinel I 有火山区域，Jakku 沙漠和残骸，Ando Prime 冰，Lantaana 丛林；Pax 和 Kestar 的角色。',
           '只用已公开且正式首发出现的星球和环境。', 'publisher_press'),
    source('MODES', 'Steam 首发周原版实机 · 街机和情境关卡',
           'https://www.youtube.com/watch?v=HaApK4KgxnE',
           '实机 00:16:41 Jakku The War Fields 的 Malis Vazosk 情境，00:19:53 Debris Dunes，02:02:24 Crait Crystal Caverns 的 Kestar Bool 情境。',
           '只用于核对已实装单机画面和场景，不用付费车或额外内容。', 'firsthand'),
    source('PHOTO', 'Fuse/Secret Mode · 已实装拍照模式',
           f'{OFFICIAL}/news/secret-modes-star-wars-galactic-racer-photo-mode-competition/',
           '游戏内拍照模式能取景比赛，也能拍非比赛场景。',
           '只问拍照，无参与当年活动、分享或联网要求。', 'official_support'),
    source('MUSIC', 'Fuse · 游戏内配乐创作', f'{OFFICIAL}/news/sounds-of-the-galactic-league-the-score/',
           'Gordy Haab 与 Fuse 创作的管弦配乐属于游戏正式声音；现场录制见官方采访。',
           '只问游戏配乐印象，不用豪华画册。', 'publisher_press'),
    source('PLANNED', '发行团队 · 12 月 Speed Legends 提前说明',
           'https://steamcommunity.com/app/4078430?l=english',
           'Steam 官方公告将私人房间、完整输入重绑和新飞梭情境列作下一次更新。',
           '今次用本体已实装的单人场景，避开任何未来功能。', 'official_support'),
]


GROUPS = [
    ('幽影今天从哪里继续', '正版三个单人模式与可单练的项目。', [
        ('剧情或街机的一次飞梭', '今晚只想玩一小段。你接着跑幽影的战役，还是开一场街机飞梭？',
         [('接战役，想知道幽影现在要见谁', 's'), ('开街机，拿一局的时间体验飞梭', 'pace_flexible')], 'STEAM SHIP GARAGE'),
        ('情境挑战还是接本轮的赛事', '单人菜单里能另开情境挑战。你先练这个，还是接战役下一场？',
         [('先做情境，想把指定任务单独玩明白', 't'), ('接战役，想把银河巡回这次一段段走下去', 'f')], 'SHIP OFFLINE'),
        ('街机时单练或回战役工坊', '想换一种反重力车。你先去街机试车，还是回战役工坊看看手里的车？',
         [('去街机，先看不同车种玩起来怎么样', 'i'), ('去工坊，先看自己已解锁的车和零件', 'management_status_review')], 'OFFLINE GARAGE BUILD'),
    ]),
    ('银河巡回继续走哪边', '走本轮分支、选车与重来。', [
        ('新事件的奖励或熟悉的赛事', '巡回分出两项。一场赛道眼熟，另一场的奖励是你想试的。你选哪场？',
         [('去熟悉的赛事，想先把这轮稳稳接下去', 'f'), ('去另一个赛事，想看看会拿到怎样的部件', 'i')], 'TOUR DEMO'),
        ('出局后新路线还是复跑', '一轮银河巡回结束得比想象早。下一轮你想换条路线，还是再走熟悉的开局？',
         [('换路线，想看看上一轮错过了哪些事', 'w'), ('走熟悉的开局，想知道这次能不能走得更远', 't')], 'TOUR DEMO'),
        ('战役第一辆车', '新一轮要定飞行器。你用熟悉的陆行艇，还是改用飞行摩托？',
         [('用陆行艇，想沿用上回练出来的感觉', 't'), ('用飞行摩托，想知道这轮换车会变成什么样', 'i')], 'STEAM BUILD DEMO'),
    ]),
    ('工坊只装一个变化', '来自已得到零件及现成角色风格。', [
        ('加力或弯道升级', '这站后只能选一个升级。你点加力，还是先改游戏面板里的弯道能力？',
         [('点加力，想把这台车的特点放大一点', 'b'), ('改弯道，想让自己在几种赛道都好上手', 'g')], 'GARAGE DEMO'),
        ('Hibi 工坊用上新部件或者留原组合', '到 Hibi 的工坊了，手里刚多一件战役部件。你装上试试，还是用原搭配进下一场？',
         [('装新的，想知道赛果会怎么变', 'i'), ('留原搭配，想继续用目前顺手的配置', 't')], 'GARAGE BUILD'),
        ('滑橇艇能力或看涂装', '你准备带滑橇艇出场。休息区只留一点时间，你先看能力搭配，还是挑常驻涂装？',
         [('看能力搭配，想知道现有部件和能力怎样接上', 'b'), ('选涂装，喜欢自己的车开出去一眼认得出来', 'a')], 'STEAM GARAGE BUILD'),
    ]),
    ('本轮要和谁打交道', '可选的赞助方和对手只作剧情选择。', [
        ('Vranki 或 Sidon', '银河巡回选赞助方。你想接 Vranki 的表演任务，还是看看 Sidon Ithano 的合同？',
         [('选 Vranki，想看看这轮怎么给观众做一场表演', 'a'), ('看 Sidon，想知道这位新人物会要求什么', 's')], 'RIVAL'),
        ('看 Q-33N 的条款还是去下一场', '休息区看到了 Q-33N 的合同。你先读这份目标，还是留现成的选择去下一场？',
         [('读合同，想知道新路线会多什么要求', 'navigation_information_review'), ('去下一场，想把已经开始的一轮先走完', 'f')], 'RIVAL TOUR'),
        ('Biddy Blas 的对手剧情', '你打到 Biddy Blas 的对手剧情。想继续跟这位老对手较量，还是先走主线赛事？',
         [('继续他这条线，好奇他为什么一直盯着幽影', 's'), ('走主线，想把眼前这轮的计划接着跑下去', 'f')], 'RIVAL TOUR'),
    ]),
    ('情境挑战想先练哪段', '本体单人角色挑战、实际地图与重试取舍。', [
        ('Malis 的战场或熟悉的 Jakku', '单人挑战玩到 Malis 的 The War Fields。你先再试一把，还是回看熟悉的 Jakku 项目？',
         [('再试一把，想把这关的要求做完整', 't'), ('去熟悉的 Jakku 项目，想换个自己一眼认得的地方', 'w')], 'MODES SHIP'),
        ('Kestar 的水晶洞或主战役', '已经玩过 Kestar 的 Crystal Caverns 情境。你先重试这关，还是回幽影的主线？',
         [('重试，想看看同一个对手和场地能不能玩出别的结果', 't'), ('回主线，想知道幽影碰上他以后发生了什么', 's')], 'MODES CAST SHIP'),
        ('只有一点时间，街机计时或情境', '之前两个模式都玩过。只剩一局，你选街机计时，还是情境里未完成的挑战？',
         [('街机计时，想和自己那次显示的时间比', 'game_recording'), ('情境挑战，想看看这关的角色和目标', 's')], 'OFFLINE MODES'),
    ]),
    ('不同车种想试的东西', '四类车的视觉和单机模式边界。', [
        ('滑橇艇和陆行艇先试谁', '两种车都有了。你先用滑橇艇看它的游戏动作，还是留已经熟悉的陆行艇？',
         [('上滑橇艇，我就想看看游戏新加的车种', 'i'), ('上陆行艇，这一场想继续用自己最熟的形态', 't')], 'BUILD STEAM'),
        ('塔图因飞梭或银河巡回的飞行摩托', '塔图因的飞梭玩过了。你现在回这段，还是接着用飞行摩托跑银河巡回？',
         [('回飞梭，想重看双引擎拖着驾驶舱的画面', 'a'), ('接巡回，喜欢每站接上下一站的节奏', 'f')], 'SHIP GARAGE TOUR'),
        ('下一轮留习惯的风格或者换一个', '这台反重力车已经有一套熟悉的车手风格。新开一轮，你延用，还是换已解锁的一套？',
         [('延用，想把那套还没试透的搭配跑完', 'b'), ('换一套，想看看同一辆车会不会像另一台', 'i')], 'BUILD TOUR'),
    ]),
    ('拍照要留比赛还是休息区', '只拍已出现的本体虚构场景。', [
        ('克瑞特红盐地或工坊', '打开游戏拍照模式。你想留一张克瑞特红盐地的画面，还是拍 Hibi 的工坊？',
         [('拍盐地，想留住车和地面撞在一起的颜色', 'a'), ('拍工坊，喜欢那些赛季里一直回去的小地方', 's')], 'PHOTO SHIP GARAGE'),
        ('贾库残骸或飞行器', '跑过贾库残骸，想留一张图。你让残骸占满画面，还是让反重力车当主角？',
         [('拍残骸，想让人一眼认出这是贾库', 'w'), ('拍车，想留下车在这里看起来有多小', 'creative_edit_trial')], 'PHOTO WORLDS'),
        ('安多主星还是兰塔纳拍照', '打过冰地和丛林。只为拍一张游戏画面，你想回 Ando Prime，还是 Lantaana？',
         [('回 Ando Prime，喜欢冰地里的明暗', 'a'), ('去 Lantaana，想找以前只顾比赛没看到的景色', 'w')], 'PHOTO WORLDS'),
    ]),
    ('赛前先确认哪件事', '合同任务、奖励和装备就绪的实际菜单动作。', [
        ('赞助合同详情和下一站位置', '选过赞助方了。出发前，你先重看合同目标，还是看巡回路线的下一站？',
         [('看合同，想知道这一场还有哪一项可以一起做', 'management_status_review'), ('看下一站，想知道接着会到哪个星球', 'w')], 'RIVAL TOUR'),
        ('刚回 Hibi 或继续选赛事', '巡回又经过 Hibi 的休息区。你现在进去对一对手上的部件，还是直接挑下一场？',
         [('去工坊，想弄清已经解锁的部件能做出几种组合', 'b'), ('直接挑，想第一时间看看下一场给了什么', 'i')], 'GARAGE TOUR'),
        ('按赛事本身还是按奖励', '两个可选赛事都没打过。你先挑赛道看着有兴趣的，还是挑奖励正好能用的？',
         [('看赛道，想让这轮多经过一个不同地方', 'w'), ('看奖励，想把这轮选到的零件连成一套', 'b')], 'TOUR DEMO'),
    ]),
    ('幽影的故事先冒出哪一幕', '正式剧情中确定出现的人物与场景。', [
        ('Pax 招人还是 Kestar 竞赛', '提到幽影的战役，你先想起 Pax 请他加入，还是后来和 Kestar 比赛？',
         [('Pax，最记得幽影为什么又回到联赛', 's'), ('Kestar，一直想看两人真在赛道上遇到会怎样', 'k')], 'CAST SHIP'),
        ('塞布巴还是 Hibi', '最记得哪次赛前对话？塞布巴出现讲飞梭，还是让你在工坊搭零件的 Hibi？',
         [('塞布巴，喜欢看到以前认识的人在这里又出现', 's'), ('Hibi，后来想起这轮的车是怎样慢慢变成现在的', 'b')], 'SHIP GARAGE'),
        ('Biddy Blas 或回头重开', '这一轮结束后，脑子里还是 Biddy Blas 的对手剧情，还是重新出发时的另一条巡回路线？',
         [('Biddy Blas，记得他会为了自己的缘由跟你较量', 's'), ('新路线，觉得前一轮出局之后又出现别的走法', 'w')], 'RIVAL TOUR'),
    ]),
    ('七个星球最想记住哪一眼', '三个原版环境对照，题面只描述虚构风景。', [
        ('Crait 红盐还是 Jakku 沉船', '只能留一幕外环竞速，你留 Crait 的红盐地，还是 Jakku 的飞船残骸？',
         [('Crait，地面突然亮出红色那一下记得很清楚', 'a'), ('Jakku，从旧飞船旁边穿过去才认出是这片地方', 'w')], 'SHIP WORLDS'),
        ('Sentinel 火山和 Lantaana 的树', '你更记得 Sentinel I 地上发亮的火山颜色，还是 Lantaana 的丛林从眼前展开？',
         [('Sentinel I，画面一亮就知道自己到了哪', 'a'), ('Lantaana，开进去时最想看前面又会出现什么', 'w')], 'WORLDS'),
        ('Derven 专赛场或安多冰面', '进过 Derven Acos 后，你更记得它把几种地形摆在一起，还是 Ando Prime 的冰地？',
         [('Derven Acos，一场看见前面遇过的好几种地形', 'w'), ('Ando Prime，整座赛场那种偏冷的颜色忘不掉', 'a')], 'GARAGE WORLDS'),
    ]),
    ('觉得到自己变熟是哪一局', '回忆单人挑战、许可证与局内能力。', [
        ('战役巡回或情境分支', '哪次让你觉得自己玩懂了？银河巡回走得比上次远，还是做完以前卡住的情境？',
         [('巡回走得更远，记得这一路几次决定接在了一起', 'f'), ('解掉情境，反复遇到的那项要求终于做出来了', 't')], 'TOUR MODES'),
        ('街机飞梭和战役反重力车', '你更清楚记得街机中第一次玩飞梭，还是反重力车的升级开始顺手？',
         [('飞梭，熟悉的星战车一出来就想多看一会', 'a'), ('升级，第一次觉得自己搭的几项能一起发挥', 'b')], 'GARAGE BUILD OFFLINE'),
        ('继续资格赛或留住的进度', '巡回出局重来时，你更记得再打资格赛，还是看到之前解锁的东西还有一部分能用？',
         [('再打资格赛，感觉上次认出的东西终于派上用场', 't'), ('还有东西能用，喜欢看这几轮一点一点留下变化', 'g')], 'TOUR DEMO'),
    ]),
    ('离开游戏后还会想起来的声音和画面', '配乐、照片与已经形成记忆的界面。', [
        ('比赛配乐或 Hibi 的话', '退出后还会想起来的是竞速里的管弦乐，还是 Hibi 在工坊说话的声音？',
         [('配乐，听到那种声音就想起游戏的赛道', 'a'), ('Hibi，声音一出来就像回到那间工坊', 's')], 'MUSIC GARAGE'),
        ('自己选的车或选过的事件', '翻回自己这轮的游戏记忆，你更想留这台反重力车的截图，还是那条赢下来的巡回路线？',
         [('留车，最爱这台车最后的样子', 'a'), ('留路线，想得起好几站是怎么挑出来的', 'game_recording')], 'PHOTO TOUR BUILD'),
        ('早期飞梭或幽影的人物', '想给没玩过的人讲一句，你先说街机可以马上开飞梭，还是讲幽影和 Kestar 那段？',
         [('说飞梭，只玩一小段就看得出这台车的味道', 'r'), ('讲幽影，他和这个对手之间的事让我想继续跑', 's')], 'GARAGE CAST SHIP'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SWGRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SWGR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=opt, signal=SIGNALS.get(sig, sig))
                     for i, (opt, sig) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='按本人在 Steam Windows 标准版玩过的单人项目、路线和已解锁内容回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='galacticracersteam', title='星球大战：银河赛车手', game_ids=['steam-4078430'],
    scope='2026-10-06 正式发行的 Steam Windows 标准版。单人战役、街机、情境挑战、Hibi 工坊和拍照。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '正式简中《星球大战：银河赛车手》，繁中《星際大戰：銀河賽車手》，英文 STAR WARS: Galactic Racer。',
        '发行团队确认 PC 首次启动需联网认证；单人三个模式此后可离线。本体题不依赖联网排行、多人大厅、分屏、豪华车或 12 月预告新增项目。',
        '反重力陆行艇、飞行摩托和滑橇艇可搭部件，飞梭没有该功能。中文角色、车种按 Steam 简中发行资料，未核实的专有名保留英文。',
    ],
    modes=[dict(id='default', label='星球大战：银河赛车手 · Steam Windows', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
