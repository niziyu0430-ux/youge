"""Original Windows questions for PGA TOUR 2K23 standard edition."""

from question_authoring import SIGNALS


PC_CN = 'https://assets.2k.com/1a6ngf98576c/79Vd1WiXEEGuC9gL9ciuti/c9667e987d9c1f29f437576c527e9779/PGA_Tour_2K23_Online_Manual__Simplified_Chinese__PC__For_HK_.pdf'
PC_EN = 'https://assets.2k.com/1a6ngf98576c/3guOTy0PZbaDMW5SVxuRPY/cff247d63d276d816644329aaf09745c/2KSWIN_PGA2K23_PC_Online_Manual_ENG.pdf'


def source(key, title, url, fact, limit, kind='official_support'):
    return dict(id=f'PGA23_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 正式 Windows 商品页',
           'https://store.steampowered.com/app/1588010/PGA_TOUR_2K23/?l=schinese',
           '原生 Windows《PGA TOUR 2K23》支持简中界面，本体与 DLC 分列。',
           '区分《PGA TOUR 2K21》及《PGA TOUR 2K25》。', 'official_store'),
    source('STATUS', '2K 服务状态 · 仍可使用的离线项目',
           'https://support.2k.com/hc/en-us/articles/33058906107667-2K-Online-Services-Status',
           '本作服务计划到 2027-03-12，官方列保留本地比赛和训练中心。',
           'Topgolf、设计器及生涯只可问本人过去的实际体验。'),
    source('SUNSET', '2K 本作专项停服公告',
           'https://support.2k.com/hc/en-us/articles/49967988861587-PGA-TOUR-2K23-Server-Sunset',
           '数字商店已下架，公告给出 2027-03-12 在线服务结束安排。',
           '不承诺后续商店、进度奖励、联机或在线球场。'),
    source('LOCAL', '2K 原版简中 PC 手册 · 本地比赛', PC_CN + '#page=10',
           'Local Match 在休闲与竞技下，可在同一设备加入本地客人；曾可加幽灵纪录。',
           '不假设服务器维护后还能调用别人的幽灵。', 'official_product'),
    source('MODES', '2K 官方 2K23 游戏模式',
           'https://support.2k.com/hc/en-us/articles/9911719111571-PGA-TOUR-2K23-Game-Modes',
           '可以开本地比赛、练习和回看课程；职业劲敌、Topgolf、设计器为本作曾提供的项目。',
           '正式调度后仅保证状态表中的离线范围。'),
    source('TRAIN', '2K 产品介绍 · 原版训练中心',
           'https://newsroom-uk.2k.com/news/pga-tourr-2k23-brings-more-golf-more-game-with-the-iconic-tiger-woods',
           '训练中心包含校准、课程、练习场、切杆练习和推杆练习。',
           '仅问游戏内时间选择，无实际教学。', 'developer'),
    source('UI', '2K Windows 手册 · 角度、球场地图和计分卡', PC_EN + '#page=5',
           'PC 游戏提供换镜头、球场地图、推杆预览、即时回放、暂停时计分。',
           '题面要求显示已开通的本体选项，不假定所有难度均有预览。', 'official_product'),
    source('SWING', '2K 本体公布 · 3-Click 与 Swing Stick',
           'https://newsroom.2k.com/news/pga-tourr-2k23-now-available-worldwide-bringing-players-more-golf-more-game',
           '正式 PC 本体支持 Swing Stick 与 3-Click 两种输入，可选择真实阵容及职业起点。',
           '只比较电子游戏控制界面，不给打球姿势或操作套路。', 'developer'),
    source('COURSES', '2K 本体首发官方 20 场清单',
           'https://newsroom.2k.com/news/pga-tourr-2k23-reveals-full-list-of-licensed-courses',
           '首发含 TPC Sawgrass、TPC Scottsdale、East Lake、Riviera、The Renaissance Club、Wilmington 南场及 Quail Hollow。',
           '只用本体首发项目；不采用后来云端下载的球场。', 'developer'),
    source('ROSTER', '2K 本体发布前公布标准阵容',
           'https://newsroom-uk.2k.com/news/pga-tourr-2k23-brings-more-golf-more-game-with-the-iconic-tiger-woods',
           '伍兹、贾斯汀·托马斯、莉迪亚·高、莱克茜·汤普森等原版职业球手可用于表演类比赛。',
           '只采用本人菜单已可选职业阵容。'),
    source('TOP', '2K · 2K23 内置 Topgolf 实装十球与本地形式',
           'https://newsroom-anz.2k.com/news/drive-to-dazzle-and-pitch-for-points-in-topgolf-for-pga-tourr-2k23',
           '虚拟 Las Vegas Topgolf 每人十次，亮起的目标给额外分，曾可单人与本地多人。',
           '只问过去实际玩的经历，不把此方式列入保留离线。', 'developer'),
    source('EDITOR', '2K PC 简中手册 · 试打一洞或整场', PC_CN + '#page=13',
           '2K23 球场设计器中曾可改球洞和景物，试打模式可试一洞、全场或任选起点。',
           '只回顾本人曾用过的本体设计器，不要求上传或停服后继续可用。', 'official_product'),
    source('CAREER', '2K PC 手册 · Q-School 和 PGA TOUR 生涯起点', PC_EN + '#page=7',
           'MyCAREER 可从 Q-School、Korn Ferry 或直接 PGA TOUR 进入，赛历取决于选择。',
           '联网体验仅用于回顾性替代题。', 'official_product'),
]


GROUPS = [
    ('时间先给哪条训练入口', '在 2K23 训练中心确认存在的项目中做选择。', [
        ('推杆果岭或完整本地', '训练中心的推杆果岭和本地比赛都能开。只空十分钟，你更想在哪边玩？',
         [('推杆果岭，想用这点时间试几次', 'pace_flexible'), ('本地比赛，想让这段时间串成一局', 'f')], 'TRAIN MODES STATUS'),
        ('切杆练习和回顾课程', '刚用过切杆练习，训练课列表也在。你会接着留在练习场，还是重看一门课程？',
         [('接着练，想看看同个项目会不会出现新结果', 't'), ('重看课程，想把刚才忘掉的提示找出来', 'navigation_information_review')], 'TRAIN MODES'),
        ('练习场和游戏输入校准', '打算换一种输入玩之前，训练中心可以进去试打，摇杆模式也能校准。你今晚先看哪边？',
         [('试打，先感受改动在游戏里的效果', 'creative_edit_trial'), ('先回常用摇杆做校准，方便跟之前对照', 't')], 'TRAIN MODES SWING'),
    ]),
    ('本地列表先挑球场还是搭档', '让本体选场与真实的本地客人设计相遇。', [
        ('Sawgrass 两人或一个人', 'TPC Sawgrass 准备好了，朋友就在旁边。你想请他加入这轮，还是先跑完自己的那轮？',
         [('邀请他，想看两个人打同一张图会怎样', 'g'), ('先一个人打完，想找出自己的节奏', 't')], 'LOCAL COURSES'),
        ('East Lake 和 Riviera', '你们都玩过 East Lake。今天还能选 Riviera，是用旧场做对照，还是两人一起去新场地？',
         [('留 East Lake，上一轮的结果还记得', 't'), ('去 Riviera，想一起认识一个新球场', 'g')], 'LOCAL COURSES'),
        ('挑地图还是先定球员', '本地比赛打开以后，还没选球员，也没定 TPC Scottsdale 或 Quail Hollow。你会先定谁上场，还是先挑最想玩的图？',
         [('先定球员，看看今天最想用名单里的谁', 'a'), ('先挑球场，这次想先换换景色', 'i')], 'LOCAL COURSES ROSTER'),
    ]),
    ('只改哪一项输入方式', '用本体输入菜单和教程作选择。', [
        ('摇杆与三次点击', '你刚看到游戏可切三次点击。回训练中心时，会保留熟悉的摇杆，还是先用三次点击玩几下？',
         [('留摇杆，今天要看看自己习惯的表现', 't'), ('试三次点击，想知道另一套游戏输入是什么感觉', 'i')], 'SWING UI TRAIN'),
        ('一个新设置或整场', '三次点击在训练中心已经试过。你会直接用它进本地比赛，还是继续把这项单独练熟？',
         [('进本地赛，想看完整一轮能不能玩得顺', 'f'), ('多练几次，想先熟悉屏幕给的反馈', 't')], 'SWING UI TRAIN LOCAL'),
        ('回去重看教程或留旧设置', '切换输入刚试了一会儿。你会回去看对应的游戏说明，还是恢复熟的设置开一场？',
         [('看说明，想弄清楚那一格指示是什么意思', 'navigation_information_review'), ('恢复旧设置，今晚主要想打一轮', 'pace_flexible')], 'SWING UI TRAIN'),
    ]),
    ('先从什么画面弄清楚球场', '用现成摄像视点和地图，不给现实技巧。', [
        ('Sawgrass 的球场图和远镜头', 'Sawgrass 第一次进来，游戏能看球场图，也能切到高一点的镜头。你先看哪个？',
         [('看地图，先弄清这一洞在整张图的位置', 'navigation_information_review'), ('看高镜头，想先看到球场是什么样', 'a')], 'UI COURSES'),
        ('Riviera 开预览或直接继续', '在 Riviera，游戏里的推杆预览确实可用。你会花一下看它怎么画，还是直接留在普通镜头？',
         [('看预览，想知道这条提示会给多少信息', 'navigation_information_review'), ('留普通镜头，想让这轮的节奏自然一点', 'pace_flexible')], 'UI COURSES'),
        ('当前镜头和一杆回放', 'Quail Hollow 刚打完一杆，回放还可看。你会换角度看刚才那球，还是跳过画面继续？',
         [('换角度，想看同一球从别的机位是什么样', 'i'), ('继续，想先把这场的比分打到结尾', 'f')], 'UI COURSES LOCAL'),
    ]),
    ('本体球手是谁', '仅从原版名单里选自己想认识或想复用的角色。', [
        ('伍兹和托马斯', '本地球员选择里看见伍兹和贾斯汀·托马斯。想回一张熟悉的球场，这次你选谁？',
         [('伍兹，喜欢把最熟悉的人放回熟悉球场', 'a'), ('托马斯，想同一张图换个人试试', 'i')], 'LOCAL ROSTER SWING'),
        ('莉迪亚·高与汤普森', '你已经用莉迪亚·高打过一场。下一轮会继续用她对照成绩，还是换莱克茜·汤普森？',
         [('继续用她，想看看刚那轮差的几处会不会变', 't'), ('换汤普森，想看看同一场景里的另一套动作', 'i')], 'LOCAL ROSTER'),
        ('两人用同样的方法选手或各选', '你和朋友同机玩，原版多个球员都可选。你会建议挑两个都没玩过的，还是让各自留自己最熟的？',
         [('挑两个新的，想一起看看新组合的过程', 'i'), ('各选各的，留时间让两人都玩得顺手', 'g')], 'LOCAL ROSTER'),
    ]),
    ('趁暂停先看什么', '在原版暂停、辅图和本地比分中做一次决策。', [
        ('比分卡或下一洞', '在 East Lake 的本地比赛已暂停。你会翻看刚打完各洞的计分，还是直接接着看下一洞？',
         [('先看计分，想弄清这轮进度都落在哪些洞', 'management_status_review'), ('接下一洞，今天更想把这一轮完整打完', 'f')], 'UI LOCAL COURSES'),
        ('两人轮到谁前做什么', '同机打一轮，电脑刚把画面交给朋友。你会和他一起看看你俩前面的计分，还是先看他下一段怎么打？',
         [('一起看计分，想把这场各自的结果弄清楚', 'management_status_review'), ('先看他玩，想跟着另一人的节奏看一段', 'g')], 'UI LOCAL'),
        ('用场图和看那一杆的回放', '在 Wilmington 南场刚打了一杆。你会抓紧看游戏回放，还是等这个画面结束再打开球场图？',
         [('先看回放，想把那一杆为什么有印象看清楚', 'game_recording'), ('等地图，下一段更想看整个地方', 'navigation_information_review')], 'UI COURSES'),
    ]),
    ('把还剩的时间留给哪项', '用不依赖限时联网的正当本体入口收尾。', [
        ('练习场转场到 Scottsdale', '练习场玩了一会儿，刚有点找到游戏的节奏。你会把练习多做一次，还是去 Scottsdale 开一局本地？',
         [('再练一次，想确认刚才的感觉', 't'), ('去 Scottsdale，想看这些体验放进一局会怎样', 'f')], 'TRAIN LOCAL COURSES'),
        ('Renaissance 再看或换球场', 'The Renaissance Club 刚打完，另一个本体场地也在列表里。只想再选一局，你会留这张图还是换？',
         [('留这里，想把今天见到的几个地方接着玩明白', 't'), ('换一张，今天还想看到新场地', 'i')], 'COURSES LOCAL'),
        ('跟朋友一局后回训练', '已经陪朋友完成一场本地局。最后几分钟，他还想再开，你也想回练习果岭。你更可能先选哪边？',
         [('开本地局，正好还可以一起玩一小会儿', 'g'), ('回果岭，想把自己之前没看明白的试一次', 't')], 'LOCAL TRAIN'),
    ]),
    ('还想重新看清什么', '在训练菜单和本体显示中选具体反馈。', [
        ('地图和记分的两种信息', '试过 TPC Sawgrass 后，你想再开本地局。你会多翻几次球场图，还是多看几次计分卡？',
         [('多看球场图，想把画面放回整座球场里', 'navigation_information_review'), ('多看计分卡，想知道这次在哪个洞变化最大', 't')], 'UI LOCAL COURSES'),
        ('练习课还是纯练习', '训练中心里，推杆课和推杆练习都已打开过。今晚只有几分钟，你会挑哪一个做收尾？',
         [('先回课程，想再看看某条提示原来怎么说', 'navigation_information_review'), ('先去练习，想按自己的进度试几次', 'pace_flexible')], 'TRAIN MODES'),
        ('有回放时先定看片地点', '你想给朋友看 2K23 的一段游戏画面。会先在熟悉的 Riviera 玩到能看回放的一杆，还是去朋友没见过的 East Lake？',
         [('选 Riviera，想留一个自己也记得清楚的画面', 'game_recording'), ('选 East Lake，想和朋友先看另一座场地', 'g')], 'UI COURSES LOCAL'),
    ]),
    ('想起的是场地、球员还是一局成绩', '只回顾本人已打开的本体项目。', [
        ('East Lake 或 Quail Hollow', 'East Lake 和 Quail Hollow 都玩过。先想重温的是记得景色的那一轮，还是记得分数的那一轮？',
         [('景色那轮，说起名字就有画面', 'a'), ('分数那轮，下一次还能找来比较', 't')], 'COURSES UI LOCAL'),
        ('一段推杆预览的印象', '在本地局看过推杆预览，也换过好几个镜头。现在哪样让你更想下回再打开？',
         [('预览，最想看游戏当时为什么画成这样', 'navigation_information_review'), ('镜头，换了画面之后更记得那个地方', 'a')], 'UI LOCAL'),
        ('谁的游戏外观记得牢', '你玩过伍兹，也玩过贾斯汀·托马斯。回想起来更愿意再选的是让你记得动作的一位，还是那轮成绩更有印象的一位？',
         [('动作留下印象的，选上以后就认得出来', 'a'), ('成绩更有印象的，想看看下一次会怎样', 't')], 'ROSTER SWING LOCAL'),
    ]),
    ('学明白的是设置还是一门课', '回顾自己实际试过的训练项目与输入方案。', [
        ('两种输入各用过一次', '摇杆和三次点击都有用过。最想再开的是很快能上手的那套，还是当初没试够的那套？',
         [('很快能上手的，打开后就想直接玩', 'pace_flexible'), ('没试够的，想看看另一套反馈还能怎样', 'i')], 'SWING UI TRAIN'),
        ('练习场与切杆的先后', '你以前在练习场待过，也专门打过切杆练习。那晚最有印象的是重复做到顺手，还是第一次换成另一个任务？',
         [('做到顺手，能看见自己在游戏里的变化', 't'), ('换任务，原来同个训练中心还能这样玩', 'i')], 'TRAIN MODES'),
        ('球场图什么时候留下作用', '你有一场从地图开始，也有一场进来直接玩。最愿意复用哪套习惯？',
         [('先看图，想在开始前知道这轮分几个部分', 'y'), ('直接玩，想边走边知道画面会怎么变', 'i')], 'UI LOCAL'),
    ]),
    ('记得同机还是自己慢慢玩', '回顾本人玩过的本地情境。', [
        ('同一球场两种座位', '你在 Riviera 一个人打过，也和朋友同机打过。哪一轮现在最想一起重来？',
         [('一个人那轮，想把当时停在一半的感觉找回来', 't'), ('同机那轮，记得我们俩轮流玩到哪儿', 'g')], 'COURSES LOCAL'),
        ('一张计分卡方便想起什么', '你和朋友都打过 TPC Scottsdale。回想那次最先记得轮流看球的过程，还是后来一起翻的计分卡？',
         [('轮流的过程，记得哪次听见他笑了', 'g'), ('计分卡，它给整场比赛一个清楚的结果', 'f')], 'COURSES UI LOCAL'),
        ('以前的 Topgolf 十球', '如果你以前玩过 2K23 的 Topgolf，那轮十球更记得逐个亮起的目标，还是和朋友一起看到的总分？',
         [('亮目标，游戏里每次多出一个想去看的地方', 'i'), ('总分，记得我们怎么一起等最后那个数字', 'g')], 'TOP MODES STATUS'),
    ]),
    ('换个玩法后最想重温哪种自由', '主问题只用稳定本体菜单，替代题回顾过往功能。', [
        ('同一局的练习和本地记忆', '在训练果岭玩过很久，也单人在 Sawgrass 打过一次。再打开时，你最想先接回哪个体验？',
         [('训练果岭，能从上次留下的想法直接试起', 't'), ('Sawgrass，一进场就知道自己在哪儿', 'a')], 'TRAIN COURSES LOCAL'),
        ('训练后进本地的一刻', '自己练了很久，后来才开本地比赛。你从能反复试的训练开始喜欢 2K23，还是从打完第一轮开始？',
         [('训练，喜欢可以反复试同一个游戏环节', 't'), ('第一轮，喜欢从选人选场玩到结束', 'f')], 'TRAIN LOCAL'),
        ('曾经试打一洞或整场', '如果你以前用过本作设计器，试打一洞和试打整场都做过。最记得的成品是哪一种方式试出来的？',
         [('试一洞，很快看出那次刚改的地方', 'creative_edit_trial'), ('试整场，看到自己设计的路串起来了', 'y')], 'EDITOR MODES STATUS'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'PGA23PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        history = number >= 11 and index == 2
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'PGA23_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='仅回顾本人过去实际可用的版本。' if history else '仅指本人 Windows 本体已打开的本地菜单。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='pgatour2k23pc', title='PGA TOUR 2K23（高尔夫）', game_ids=['steam-1588010'],
              scope='Windows Steam 标准本体，本地比赛、训练、球场图或即时回放；两道替代为历史 Topgolf 和旧设计器。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['发行方已将数字版下架，2027 年 3 月 12 日为正式公告的在线结束日期；官方仍保留本地比赛和训练中心。',
                               '保留 Steam 官方原名，支持简中界面，可加“高尔夫 2K23”“美巡赛 2K23”作检索说明。区分 2K21、2K25。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='PGA TOUR 2K23 · PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
