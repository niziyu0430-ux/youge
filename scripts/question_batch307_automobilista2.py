"""Original Windows base-game questions for Automobilista 2."""

from question_authoring import SIGNALS


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'AMS2_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam PC 本体 · 公开单人玩法',
           'https://store.steampowered.com/app/1066890/Automobilista_2/?l=schinese',
           '原生 Windows，支持单人，包含卡丁车、预设和自设锦标赛，Steam 未列简中。',
           '标题沿用英文并附中文玩法说明，付费内容出现在总宣传中不代表本体可用。', 'official_store'),
    source('CN', 'Steam 简中 PC 买家评价',
           'https://store.steampowered.com/app/1066890/Automobilista_2/?curator_clanid=33856034&l=schinese',
           '该简中视图可见 170 篇简体中文评测，玩家使用 Automobilista 2 或 AMS2。',
           '仅作中文受众证明，计数为核对时看到的页面快照。', 'official_store'),
    source('TRACKS', 'Reiza · 2026 普通赛事菜单与可核基础清单',
           'https://forum.reizastudios.com/threads/new-2026-automobilista-2-demo-is-out-now.36085/',
           '示范组合包括 Ibarra、Imola 和 1972 版、Interlagos GP 和卡丁车布局 3、Oulton Park、Velocittá。',
           '仅以演示清单交叉验证对应付费本体本身可进入的标准项目，不引用额外试用 DLC。'),
    source('CARS', 'Reiza · F-Junior、F-V10 Gen2、四冲程卡丁车、G40、P2 组',
           'https://forum.reizastudios.com/threads/new-2026-automobilista-2-demo-is-out-now.36085/',
           '示范基础车组含 Formula Junior、Formula V10 Gen2、四冲程卡丁车、Ginetta G40 Cup、P2 原型车。',
           '卡丁车题只用指定卡丁车布局；其它题仅引用各自车组与汽车赛道。'),
    source('MODES', 'Reiza · 周末赛、试车日、计时三种画面',
           'https://forum.reizastudios.com/threads/new-2026-automobilista-2-demo-is-out-now.36085/',
           'Race Weekend、Test Day 与 Time Trial 是独立已有入口。',
           '计时题只用本人已进入的模式和本机时间，不以排行联网保证为前提。'),
    source('CHAMP', 'Reiza · 自订锦标赛存档及编辑流程',
           'https://forum.reizastudios.com/threads/automobilista-2-v1-2-0-0-racin-usa-pt1-released-now-updated-to-v1-2-1-4.18174/',
           '从已有季表或模板创建自订联赛，可以设置回合、赛道、天气、对手相关选项。',
           '只用已经存在的锦标赛编辑器，不将其描述为职业生涯。'),
    source('WEATHER', 'Reiza · 本机 Date 和 LiveTrack',
           'https://forum.reizastudios.com/threads/automobilista-2-v1-2-0-0-racin-usa-pt1-released-now-updated-to-v1-2-1-4.18174/',
           '单人可以改日期、天气及相应状态预设，支持地名与日期才可使用历史天气。',
           '只在菜单显示该项目时成立；不承诺任何地点都能读历史天气。'),
    source('UI', 'Reiza 1.6 · 界面、展厅环绕镜头、静态赛道图与回放',
           'https://forum.reizastudios.com/threads/automobilista-2-v1-6-developent-update-changelog-release-notes.34256/',
           '包含 Series Preset、按百分比缩放赛程、Showroom 环绕镜头、HUD 静态图、回放速度及镜头。',
           '只改电子游戏界面，不用实车调校。'),
    source('REPLAY', 'Reiza · Replay Gallery 和赛后保存按钮',
           'https://forum.reizastudios.com/threads/automobilista-2-v0-9-2-1-released.10911/',
           '新增赛后保存回放与图库入口。',
           '仅在个人已有文件或赛后能看到保存键时成立。'),
    source('STOCK', 'Reiza 公开版 1.6.9.9 · 巴西车型与公开更新界线',
           'https://forum.reizastudios.com/threads/automobilista-2-v1-6-9-9-historical-endurance-pack-pt2-released-now-updated-to-v1-6-9-91.36488/',
           'Stock Car Pro Series 2019–2024 和 F-Vee Gen1/Gen2 为已更新的车组。',
           '不引用与公开更新一起发布、短期试用后另售的 Historical Endurance。'),
    source('POINTS', 'Reiza 1.6.9.8 · 自订锦标赛前八分制',
           'https://forum.reizastudios.com/threads/automobilista-2-v1-6-9-8-hungaroring-historic-track-pack-pt4-released-now-up-to-v1-6-9-81.36412/',
           '游戏提供新增 Top 8 锦标赛计分选项。',
           '只选择游戏的既定积分方案，无投注；同帖提及的 Historic Track Pack 和 Hungaroring 不采用。'),
    source('PUBLIC', 'Reiza 现行公开补丁 1.6.9.96',
           'https://forum.reizastudios.com/threads/automobilista-2-v1-6-9-95-released-updated-to-v1-6-9-96.36667/',
           '已发布 1.6.9.96，继续更新车辆、场景和网页发布的正式游玩功能。',
           '未采用 1.7 路线图、生涯、体验版专属选项或收费内容。'),
]


GROUPS = [
    ('手头这点时间给哪种模式', '从三个本体入口挑一次所需的体验。', [
        ('Interlagos 的两种开场', 'Interlagos GP 只够玩十几分钟。你会开 Test Day 自己看一圈，还是开一个短周末和 AI 比？',
         [('自己试，想慢慢认一认这里', 'i'), ('短周末，今天想有一张完整成绩', 'f')], 'MODES TRACKS'),
        ('伊巴拉选计时还是试车', '伊巴拉今天还是选 G40。你会开计时模式留下一个圈速，还是开试车日随便看看？',
         [('开计时，有个数字下次好对比', 't'), ('开试车日，先看看这一带长什么样', 'i')], 'MODES TRACKS CARS'),
        ('维洛西塔周末的时长', '你套用了维洛西塔的赛事预设，今晚来不及玩原长度。你会把赛程比例调短，还是暂时只开试车日？',
         [('调短，还是想走完一个赛程', 'f'), ('试车日，留着原长度下次再比', 'pace_flexible')], 'TRACKS MODES UI'),
    ]),
    ('选车要熟悉还是有变化', '把基础车型之间的差异变成一局的选择。', [
        ('同一游戏地点换成卡丁车', '昨天玩的是 Interlagos GP。今天你想保留这条赛道换 Formula Junior，还是换到 3 号布局玩四冲程卡丁车？',
         [('换 Formula Junior，想在熟悉的图上认识新车', 't'), ('换卡丁车，这次想连场地都换一种', 'i')], 'TRACKS CARS'),
        ('奥尔顿的两款车', '奥尔顿已经选好，Ginetta G40 和 P2 都能开。你先选这阵子最熟的 G40，还是很少碰的 P2？',
         [('G40，我知道上次玩到哪儿了', 't'), ('P2，想听听完全不同的声音', 'i')], 'TRACKS CARS'),
        ('G40 和巴西 Stock Car', '维洛西塔先看过 G40 的展车，旁边菜单也能选巴西 Stock Car。你会继续玩 G40，还是先逛一眼 Stock Car 的展厅？',
         [('玩 G40，想把刚起的兴致带到单人赛', 'f'), ('逛 Stock Car 展厅，想看它和 G40 的区别', 'a')], 'TRACKS CARS STOCK UI'),
    ]),
    ('在哪个年代的画面开一局', '围绕基础历史布局与现在布局的选择。', [
        ('伊莫拉今昔', '伊莫拉的现代和 1972 布局都可选。新的一场你会选熟悉的现代版，还是先看看 1972 的场地？',
         [('现代版，想接着上次的节奏', 't'), ('1972 版，想看看老布局哪里不同', 'i')], 'TRACKS MODES'),
        ('老车放进历史场地', '你已经选了 Formula V10 Gen2。要把它放在 1972 版伊莫拉看看画面，还是选熟悉的 Interlagos GP 开周末？',
         [('伊莫拉，想自己拼一次平时见不到的组合', 'creative_edit_trial'), ('Interlagos，熟场地更容易看出这台车的特色', 't')], 'TRACKS CARS MODES'),
        ('Ibarra 与巴西赛道', '自订赛事还有一个场地想换。你会加厄瓜多尔的伊巴拉，还是留巴西的维洛西塔当最后一站？',
         [('加伊巴拉，想把两个地方的场景放在一季', 'i'), ('留维洛西塔，想把熟悉的场地留到最后', 'y')], 'TRACKS CHAMP'),
    ]),
    ('怎么排自己的锦标赛', '围绕已支持的赛历与积分面板安排赛季。', [
        ('前八积分或既定方案', '给巴西 Stock Car 的自订赛季选积分方案。你会试试前八名有分的规则，还是照你常用的方案开？',
         [('前八有分，想看看这季积分表会是什么样', 'creative_edit_trial'), ('常用方案，每一站都有旧经验可以对照', 't')], 'CHAMP POINTS STOCK'),
        ('两条赛道如何放进赛历', 'G40 的小赛季排到了最后一站。你会用已经熟悉的奥尔顿收尾，还是选还没在正式赛里玩过的维洛西塔？',
         [('用奥尔顿，想把熟悉的赛道留到最后', 'y'), ('用维洛西塔，想让最后一站还有新鲜感', 'i')], 'CHAMP TRACKS CARS'),
        ('预设入口还是自订', '你想体验一段巴西 Stock Car 赛季。你会先打开已经排好的锦标赛，还是只挑几站自己熟的场地另建一个？',
         [('开排好的，想看游戏原本怎么组织一季', 'y'), ('另建一季，想让赛历只有自己常玩的几站', 'creative_edit_trial')], 'STORE CHAMP STOCK'),
    ]),
    ('选天气要稳定还是有变化', '只比较单人环境设置本身。', [
        ('固定晴或添加阴天', 'Interlagos 单人周末的天气菜单已经打开。你会整场留在晴天，还是加一段阴天看看前后画面？',
         [('整场晴天，方便和之前那场比较', 't'), ('加阴天，想从回放里看环境怎么变', 'a')], 'TRACKS WEATHER UI'),
        ('历史日期或自己排天气', '你选的单人赛道能读取这天的历史天气。会用现成数据，还是自己排晴、阴这两格？',
         [('读历史数据，想看看游戏还原出什么', 'i'), ('自己排两格，这场想按自己构想的样子开', 'creative_edit_trial')], 'WEATHER'),
        ('1972 伊莫拉的模拟起始时间', '在 1972 版伊莫拉开周末前，你想留游戏预设时间，还是换到傍晚看看老场地？',
         [('留预设，看游戏给老布局配了什么样子', 'navigation_information_review'), ('开到傍晚，想多看一份光线变化', 'a')], 'TRACKS WEATHER MODES'),
    ]),
    ('屏幕要留哪些东西', '选择显示、展车浏览和赛后镜头。', [
        ('HUD 静态赛道图', '奥尔顿已经很熟了。你会给 HUD 留着静态赛道图，还是关掉给画面腾地方？',
         [('留图，想随时知道游戏显示自己在哪一段', 'navigation_information_review'), ('关掉，想多看一点周围的场景', 'a')], 'TRACKS UI'),
        ('Ginetta 展厅角度', '进展厅以后，G40 的原角度能看整车，环绕镜头还能看别的细节。只想看一会儿，你会怎么逛？',
         [('留原角度，看整体配色够不够喜欢', 'a'), ('转一圈，想找第一眼没看到的地方', 'i')], 'CARS UI'),
        ('车内或赛道回放', '你留了伊巴拉一场比赛的回放。现在打开它，会先看整场场地镜头，还是先换车内看看当时的画面？',
         [('场地镜头，想看看同一段旁观是什么样', 'i'), ('车内画面，想先找回自己当时的感受', 'a')], 'TRACKS REPLAY UI'),
    ]),
    ('一局结束后先留什么', '选择即时查看、保存记录或开启新的模式。', [
        ('赛后一份成绩或回放', 'Interlagos 短赛已经结束，成绩和回放都可看。你想先看看排名，还是把回放留给下次？',
         [('先看排名，想知道这场最后怎么结算', 'management_status_review'), ('先存回放，想把这一场本身留下来', 'game_recording')], 'TRACKS REPLAY UI'),
        ('旧赛季影片或下一站', '图库里还有上一站的回放，G40 自订赛季也能开下一站。你今天先补看，还是继续往下玩？',
         [('补看，上一站有一段始终想重看', 'game_recording'), ('继续，今天想推进一点联赛进度', 'f')], 'CARS CHAMP REPLAY'),
        ('计时表或周末赛', '在伊巴拉计时后，已经有个愿意记住的圈速。剩下的时间是再留一笔对照，还是换单人周末？',
         [('再试一轮，想知道这份成绩能不能复现', 't'), ('换周末，同个场地想体验另一种玩法', 'i')], 'TRACKS MODES'),
    ]),
    ('排位和正赛怎么放在一起', '把单人赛事结构用作决策，不提供实际驾驶建议。', [
        ('奥尔顿的排位与短赛', '奥尔顿的单人周末还没开始。时间只够加一个环节，你会先做排位，还是直接留给正赛？',
         [('排位，想看看这次大概排到哪儿', 'k'), ('正赛，今天想从发车看到最后结算', 'f')], 'MODES TRACKS UI'),
        ('Stock Car 预设赛程', '巴西 Stock Car 的赛事预设选好了。你会先按原赛程玩一回，还是用时长比例做个更短的版本？',
         [('原赛程，想体验它按怎样的节奏进行', 'y'), ('调短，需要保证今晚玩得完', 'pace_flexible')], 'STOCK UI'),
        ('选单一车类或混合', '你为周末赛挑了 P2，菜单也能配多组 AI。你会只留 P2，还是另外选一组，看看不同组怎么一起结算？',
         [('只留 P2，想清清楚楚比较同组成绩', 't'), ('再加一组，想看一场有两条成绩线的比赛', 'y')], 'CARS STORE UI'),
    ]),
    ('哪个本体场地最有印象', '回顾在游戏里见过的不同布局。', [
        ('伊莫拉的记忆选哪份', '现代和 1972 的伊莫拉都玩过。现在挑一个写进游戏日记，你会记已经熟起来的现代版，还是头一次看见的老场地？',
         [('现代版，记得自己怎样慢慢摸熟地图', 't'), ('1972 版，记得原来老场地是这个样子', 'i')], 'TRACKS MODES'),
        ('Interlagos 的大赛道与小赛道', 'Interlagos 的 GP 和卡丁车 3 号布局都试过。更想留下哪次的画面？',
         [('GP，习惯这片场地之后还想回去看看', 'a'), ('卡丁车，没想到同个地方能玩得这么不同', 'i')], 'TRACKS CARS'),
        ('哪一站留下完整印象', '奥尔顿和维洛西塔都已玩过。最想重温的一场，是看到熟悉布局的那场，还是名次更意外的一场？',
         [('布局熟的那场，记得比赛经过哪几个地方', 'a'), ('名次意外那场，最记得结算时自己的反应', 'k')], 'TRACKS MODES REPLAY'),
    ]),
    ('排行榜以外最想记住什么', '从个人已完成赛事或赛季回忆偏好。', [
        ('巴西小赛季的两个节点', '给 Stock Car 自订过一季。印象更深的是第一眼看见自己排的赛历，还是最后积分表真正填满的时候？',
         [('赛历排好那刻，已经能想象每站是什么样', 'y'), ('积分填满那刻，终于看得出一季做了什么', 'f')], 'STOCK CHAMP POINTS'),
        ('第一次跨组单人比赛', 'P2 和另外一组同场玩过。现在说起那次，更想聊同组结果，还是两组一起出现在画面的样子？',
         [('同组结果，想到的还是自己在一组里的位置', 'k'), ('同场画面，换了形式以后看起来很新鲜', 'i')], 'CARS STORE UI'),
        ('短赛预设没用够的一次', '你把 Series Preset 缩短玩过。回想这场，最满意的是当天能完整收尾，还是第一次看清它原本由哪些环节组成？',
         [('能收尾，那天终于在空闲里打完一场', 'pace_flexible'), ('弄清环节，之后知道自己更喜欢哪一段', 'y')], 'UI MODES'),
    ]),
    ('回放有没有给出新发现', '回顾现有回放和展车画面，不承诺会场都能保存。', [
        ('同一镜头放慢或换视角', '回看一场有存档的比赛，你是靠换镜头看见了新东西，还是靠往回拉再看一遍才发现细节？',
         [('换镜头，当时只看到自己的那一边', 'i'), ('往回拉，同一个画面也值得再看一次', 'game_recording')], 'UI REPLAY'),
        ('傍晚回放和展厅照片', 'G40 的一局回放和展厅截图都还在。只能留一个画面时，你更想留下车身细节，还是它出现在比赛里时的样子？',
         [('车身细节，看久了更喜欢这个造型', 'a'), ('比赛里的样子，场地也算这段记忆的一部分', 'game_recording')], 'CARS UI REPLAY'),
        ('伊巴拉的变天场景', '你确实保存过一场伊巴拉变天的回放。再打开时，更想找最明显的天气变化，还是自己当时印象最深的一圈？',
         [('找天气变化，想看看是不是自己记得的时间', 'navigation_information_review'), ('找那一圈，想看当时的感受从哪儿来', 'a')], 'TRACKS WEATHER REPLAY'),
    ]),
    ('再开时想完成的事情', '以本人真实体验过的记录为前提。', [
        ('三种入口用过后的惯例', '试车日、单人周末和计时都玩过。熟悉的 Interlagos GP 再开一次，你最先想找个人成绩，还是再做个短周末？',
         [('找成绩，想知道和自己过去相比怎么样', 't'), ('短周末，今天想从几个环节玩到结算', 'f')], 'MODES TRACKS'),
        ('自订第一站改变了什么', '自设赛季里你第一次把伊巴拉放进赛历。最想跟别人聊的是你为什么把它放在那一站，还是第一次比完的结果？',
         [('为什么放那儿，排赛历本身就好玩', 'y'), ('第一场结果，因为比完才知道自己喜不喜欢', 'f')], 'TRACKS CHAMP'),
        ('记得换车还是换模式', '你有一回在伊莫拉既换了车组，又从赛周末改成试车日。回想那次，哪个变化更值得下次再试？',
         [('换车组，想在同一条图上继续看不同车型', 'i'), ('换模式，发现自己有时只想随便看一会儿', 'pace_flexible')], 'TRACKS CARS MODES'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AMS2PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'AMS2_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='仅指本人已打开的 Windows 本体游戏画面或已有本机记录。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='automobilista2pc', title='Automobilista 2（模拟赛车）', game_ids=['steam-1066890'],
              scope='Windows 普通本体，单人周末、试车日、本机可进计时、自订赛季、展厅和回放。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['正式商店名 Automobilista 2，无内置简中；中文 Steam 评测已过门槛，AMS2 为常用简称。',
                               '仅采用已公开正式版本和基础内容，保留相应天气/回放按钮可用性条件，排除付费赛道、多人和职业路线图。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='Automobilista 2 · PC 本体单人', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
