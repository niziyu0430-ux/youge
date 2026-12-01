"""Original questionnaire for One Finger Death Punch, first Steam PC game."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/264200/?l=schinese'
ACH = 'https://steamcommunity.com/stats/264200/achievements/'
GUIDE = 'https://steamcommunity.com/sharedfiles/filedetails/?id=236424573'
PC = 'https://www.youtube.com/watch?v=CFvzzYoaONU'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'OFDP1_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · One Finger Death Punch Windows 初代', STEAM,
           'Silver Dollar Games 发行，独立 PC 初代于 2014-03-03 上 Steam，正式标题为 One Finger Death Punch，简中评测已超过 50。',
           'Steam 本体未列中文；不是 2019 年二代、移动同名作或模拟器。', 'official_store'),
    source('CN', '中文 PC 玩家文 · 一指死亡拳／一指必杀',
           'https://post.smzdm.com/p/720842/',
           '2018 年简中 PC 文用“一指必杀”并连至本作 Steam；有中文玩家介绍将同一原名写作“一指死亡拳”。',
           '中文名作为通称和搜索辅助，Steam 正式标题保留英文。'),
    source('INPUT', 'Steam PC 游戏实录 · 开场教学与左右键', PC,
           'PC 画面用左右两个输入和角色脚下的时机区域，结算区分正确输入、Miss 等反馈。',
           '只问游戏中的左右鼠标输入和时机，不把各色小人当真人或武术动作。', 'firsthand'),
    source('MAP', 'Steam PC 实录资料 · Level地图和三档', GUIDE,
           'Level 模式有地图，已过关可回访奖牌；三档为 Student、Master、Grandmaster，关卡标记可显示特殊回合和技能。',
           '只问已到过/解锁地图；不规定赢法或任意切换进度。', 'firsthand'),
    source('MEDAL', 'Steam 成就 · 四色奖牌与完美场', ACH,
           '本体 Steam 确认从铜、银、金到白金的奖牌和 Perfect Rounds；PC 流程说明空按和不掉状态是分开统计。',
           '不写具体白金门槛和得分速刷方式。', 'official_store'),
    source('ROUND', 'Steam PC 实录资料 · 地图关的类型', GUIDE,
           '地图含 Mob、Speed、Smash、Multi、Light Sword、Retro Film、Thunderstorm 等正式游戏回合。',
           '只问画面、地图选关和游戏输入，避开任何实物操作。', 'firsthand'),
    source('FILTER', 'Steam PC 实录资料 · 复古片和雷雨关', GUIDE,
           'Retro Film 使用复古影片视觉和不同声音；Thunderstorm 使用偏深蓝的雷雨画面；两者是关卡规则。',
           '不要把复古和雷雨当可设在所有地图的独立选项；只在已开放关卡选用。', 'firsthand'),
    source('SKILL', 'Steam PC 实录资料 · 技能地图与面板', GUIDE,
           '带技能标志的关卡可解锁效果；允许技能的模式有普通 Mob、复古片、雷雨、Multi 和数种生存。',
           '只问是否更换已解锁游戏效果，不介绍属性门槛、伤害或现实操作。', 'firsthand'),
    source('SURVIVAL', 'Steam 成就 · 普通生存、盲生存、No Luca No', ACH,
           'Steam 三种模式各有成绩与解锁成就。盲生存隐藏通常脚下的区域和常规颜色序列提示。',
           '只比较玩家本机已体验的规则、画面与结果，不依靠线上成绩。', 'official_store'),
    source('LUCA', '初代 PC 实录 · No Luca No',
           'https://www.youtube.com/watch?v=UQWMIS7cIcY',
           '2014 年对应 PC 版的无尽特殊模式中，Luca 会从画面一侧进入挡到视线；可用游戏指针与它互动。',
           '互动仅指屏幕里的猫和鼠标，不讨论真实宠物动作。', 'firsthand'),
    source('BOUND', 'Silver Dollar Games · 初代与二代速度选项说明',
           'https://steamcommunity.com/app/264200/discussions/0/4638239892706436012/',
           '官方回复说明可关闭特定降速的设置属于二代；初代的当前节奏、关卡种类与表现仍由实录确定。',
           '不提供名为 Baby Mode 的二代设置，不把游戏适应速度写成初代可自由开关。'),
    source('STYLE', 'Steam 发布资料 · 火柴人视觉和即时输入', STEAM,
           '官方将画面描述为对 Xiao Xiao 火柴人动画的致意，PC 本体讲究直接反馈与色块、左右时机。',
           '题库内容全部限以屏幕反馈和个人偏好作答。', 'official_store'),
]


GROUPS = [
    ('两个输入先看哪边', '用初代屏幕的区域、读反馈和下一轮采用的练习目标。', [
        ('首次普通关看条或看小人', '教学刚过。普通关里你会盯脚下提示，还是先看两边的小人怎么靠近？',
         [('盯提示，想看什么时候按会被算空按', 'navigation_information_review'), ('看小人，想自己感受它们到边上时的节奏', 't')], 'INPUT STYLE'),
        ('Miss 后重来或接着看', '前几下按早了，跳了 Miss。这一轮你想直接重来，还是先打到结算看看？',
         [('直接重来，想趁记得刚才是哪一边按早了', 't'), ('打到结算，想知道后半轮还有没有同样的事', 'management_status_review')], 'INPUT MEDAL'),
        ('跟常见提示或盯彩色变化', '蓝色小人进来了。下一轮你想多看它脚下的提示，还是先辨颜色怎么换？',
         [('看脚下，想把一串左右变化看完整', 'navigation_information_review'), ('看颜色，想把画面变化和自己的按钮对应起来', 't')], 'INPUT ROUND'),
    ]),
    ('地图上今天选哪种关', '采用初代已实装关卡目标，选择不要求具体打法。', [
        ('普通关和限时关', '地图上开了普通关和限时关。现在只打一把，你想挑哪边？',
         [('普通关，想照原先练的节奏再过一轮', 'p'), ('限时关，想看看剩余时间会不会改掉我的节奏', 'i')], 'MAP ROUND'),
        ('多轮关或打碎背景道具', '多轮关和 Smash 都开了。你想接着看几轮怎样越走越快，还是进 Smash 看背景道具？',
         [('选多轮，想知道不同轮次之间我能不能接顺', 't'), ('选 Smash，想看看背景会跟着发生什么变化', 'i')], 'MAP ROUND'),
        ('已开的光剑或另一条老路线', '光剑关刚在地图上开出来。你会立刻试，还是把旁边以前打过的一关重新走完？',
         [('去光剑关，想看看同样两个键会变成什么样', 'i'), ('回老关，想把之前一直差一点的一局打好', 'f')], 'MAP ROUND MEDAL'),
    ]),
    ('两种画面看哪一个', '用正式关卡滤镜对比读屏、节奏和画面感觉。', [
        ('复古影像与普通颜色', '刚玩过复古电影关。下一把会再看一轮黑白画面，还是回平常有颜色的关？',
         [('留在复古关，想再听一遍那个和画面配着的音轨', 'a'), ('回普通关，想看颜色回来后读起来快多少', 'navigation_information_review')], 'FILTER ROUND'),
        ('雷雨和一般地图', '雷雨关的蓝影已经见过。重开时你想接着适应暗画面，还是换个背景清楚的关缓一缓？',
         [('接着雷雨，想看看暗下来以后哪些提示还看得准', 't'), ('换明一点的关，想把注意力放回熟悉的左右时机', 'p')], 'FILTER ROUND INPUT'),
        ('看特效或看轮次进度', '刚过一段多轮关，之前也留了一个没打够的复古关。你愿意接着试多轮，还是回头看复古？',
         [('接多轮，想知道自己从哪一轮开始跟不上', 'management_status_review'), ('回复古，那种像老影片的画面还愿意多看一遍', 'a')], 'FILTER ROUND'),
    ]),
    ('奖牌要补哪一枚', '区分 Miss、完美标记和奖牌记录，避免评成答对或答错。', [
        ('银牌或地图新点', '手上的银牌想补到更高，地图也往前开了一点。你会先重打，还是先看新关？',
         [('重打银牌，刚才那几次空按还记得', 't'), ('先看新关，想知道接下来会换什么规则', 'i')], 'MAP MEDAL'),
        ('完美边圈或先拿白金牌', '一关还差白金，另一关还差 Perfect 的边圈。今天只重打一把，你挑哪个目标？',
         [('补 Perfect，想看看整把能不能保持住', 'f'), ('另挑一关拿白金，想把还没试熟的那段按准', 't')], 'MAP MEDAL'),
        ('首枚金牌检查或挑战另一种回合', '刚拿到第一枚金牌。你会重看这个熟关的结算，还是去地图上挑另一个回合类型？',
         [('先重复这个关，想知道金牌那把哪里打得对', 'game_recording'), ('挑另一类，想看看换规则以后能不能找到新节奏', 'i')], 'MEDAL MAP ROUND'),
    ]),
    ('带不带刚解锁的东西', '只问允许技能的模式里已解锁效果的取舍。', [
        ('技能标记或普通路线', '前面有个带技能图标的关，旁边是熟悉类型的普通关。下一把你想先打哪边？',
         [('试技能标记，想看看那项解锁后界面多出什么', 'i'), ('打普通关，想接着练自己已经熟悉的那条线', 'f')], 'MAP SKILL'),
        ('新配置或保留原配置', '准备开普通生存。刚开的一个技能能装备，你会加进去试一局，还是留原来的组合？',
         [('加进去，想看看屏幕反馈和以前有什么差别', 'creative_edit_trial'), ('留原组合，想先把和上次一样的条件玩稳', 'p')], 'SKILL SURVIVAL'),
        ('复古关改配置或照以前去', '复古电影关能带技能。你想试刚解锁的特效，还是按以前用惯的那套再打一次？',
         [('试新效果，想看看放进黑白关还能不能认出来', 'creative_edit_trial'), ('照旧，想把这张图原先的节奏先找回来', 't')], 'SKILL FILTER'),
    ]),
    ('今天开哪个生存', '初代三种生存逐一使用，不引用二代地图。', [
        ('常规和盲生存', '盲生存开了。你想先把常规生存的记录再推一点，还是体验一下提示少的那项？',
         [('先打常规，想用同样的方式和上次比', 't'), ('去盲生存，想看看少掉脚下提示后有什么不同', 'i')], 'SURVIVAL INPUT'),
        ('Luca 和普通一把', 'No Luca No 已经可以点。你想看看 Luca 是怎么挡画面的，还是先玩普通生存？',
         [('看 Luca，想试试被打断以后还能不能认出画面', 'i'), ('普通生存，就想按已经熟的节奏玩一把', 'p')], 'LUCA SURVIVAL'),
        ('最后一把继续生存或回地图', '生存刚刷新了一次自己的记录。还有时间打一小会儿，你继续这类，还是回地图开个短关？',
         [('再试生存，想看看刚才那个新成绩能不能重现', 'game_recording'), ('回地图，想利落打完一小关就收', 'pace_flexible')], 'SURVIVAL MAP'),
    ]),
    ('下一阶难度还是把旧图收尾', '用已经开的三个梯级做复玩顺序选择。', [
        ('Student 到 Master', 'Student 打通，Master 也开了。你直接上新档难度，还是多补几关以前没拿全的牌？',
         [('试 Master，想看看原来熟的画面多了哪些变化', 'i'), ('补旧牌，想先把 Student 的地图收得齐一点', 'f')], 'MAP MEDAL'),
        ('Master 与 Grandmaster 的一把', 'Grandmaster 已能进。下一把你是开它瞧一眼，还是在 Master 上试一个熟悉的限时关？',
         [('进 Grandmaster，想知道新一档一开局是什么感觉', 'i'), ('留 Master，想把熟限时关的表现稳住', 't')], 'MAP ROUND'),
        ('老关做完或看难度地图', '换难度前还剩一个旧关想打。你会先收尾，还是先打开新难度的地图看看？',
         [('先收尾，上次差一点的那关还在惦记', 'f'), ('先开新图，想知道下一轮从哪里开始', 'navigation_information_review')], 'MAP MEDAL'),
    ]),
    ('继续练一局或回来再试', '把上下局、结算或 HUD 的不同反馈变成游戏内普通决定。', [
        ('开场两键教学或地图回合', '有几天没打，左右时机有点乱。你先回开场教学，还是直接选普通回合找手感？',
         [('回教学，想先看两个键各在什么时候算数', 'navigation_information_review'), ('进普通关，想在完整一轮里把节奏找回来', 't')], 'INPUT MAP ROUND'),
        ('多轮关想过完整或换短关', '上一把多轮关最后一段没接住。现在你想再走一遍整关，还是换一个短关玩？',
         [('再走整关，想知道前后几轮还能不能连起来', 'f'), ('换短关，想先玩一把能够很快看到结果的', 'pace_flexible')], 'ROUND MAP'),
        ('雷雨重来看位置或回普通练颜色', '雷雨关一暗就容易看丢提示。下一把你会留在雷雨盯位置，还是回普通关把颜色先分清？',
         [('留雷雨，想知道本来没看清的标记在什么地方', 'navigation_information_review'), ('回普通，想先把颜色和左右时机一道练熟', 't')], 'FILTER INPUT ROUND'),
    ]),
    ('回想两键游戏里的什么最顺', '从低干扰、按键反馈和读屏回想游戏体验。', [
        ('一连串左右准确或第一枚牌', '最早记住的，是左右接得正好那一串，还是地图上第一次有奖牌？',
         [('左右那一串，记得按到正好的几下是什么感觉', 't'), ('第一枚牌，当时终于在地图上看到了结果', 'game_recording')], 'INPUT MAP MEDAL'),
        ('两键跟住或蓝色读得更清', '回想最舒服的一局，你先想起手上连续按准，还是终于读明白一组彩色提示？',
         [('连续按准，记得后来几乎不用想是左还是右', 't'), ('读懂提示，当时才看清同一屏还有好几种线索', 'navigation_information_review')], 'INPUT ROUND'),
        ('开局普通节拍或多轮加快', '普通关正常推进和多轮关开始加快，哪一种更让你想到这个游戏？',
         [('普通关，喜欢同一个节奏能接得干净', 'p'), ('多轮加快，记得每次突然变快时手上怎么跟', 'i')], 'ROUND INPUT'),
    ]),
    ('哪种画面更像自己玩的那把', '回想初代的真实视觉与声音。', [
        ('复古音乐或雷雨颜色', '复古电影关的声音和雷雨关的蓝光，哪样先想起来？',
         [('复古音乐，听到就想起来黑白画面怎么动', 'a'), ('雷雨蓝光，记得屏幕暗下去后什么特别显眼', 'game_recording')], 'FILTER'),
        ('光剑动画和打碎背景', '光剑关的发光线条和 Smash 里背景物件的变化，你记得哪边更清楚？',
         [('光剑，记得每次按对以后屏幕划过的线', 'a'), ('Smash，喜欢背景也会随着这一局动起来', 'i')], 'ROUND STYLE'),
        ('Luca 挡画面或盲生存少提示', '开过 Luca 和盲生存。哪一种看不清的感觉更会让你回想那一把？',
         [('Luca，出现的时候我第一反应先笑了一下', 'a'), ('盲生存，少了提示后反而更在意自己怎么看时机', 'navigation_information_review')], 'LUCA SURVIVAL'),
    ]),
    ('哪一次想记在成绩里', '让真实成绩目标为本人偏好而非打法考核。', [
        ('第一场 Perfect 或常规生存的新纪录', '第一场有 Perfect 边圈，和常规生存第一次刷新个人结果，哪件更愿意记下来？',
         [('Perfect，记得以前从哪一下开始老是错', 't'), ('生存，记得长长一局最后在表上变成了多少', 'game_recording')], 'MEDAL MAP SURVIVAL'),
        ('奖牌一排或一关单独好成绩', '回看地图上以前攒的奖牌，你先留意一整片都补好了，还是某一关真的特别好？',
         [('看整片，记得自己怎么一点一点补到现在', 'f'), ('看一关，记得之前总是在哪里断掉', 't')], 'MAP MEDAL'),
        ('限时成绩或高难度的新地区', '地图上进了一段新难度，也重做过喜欢的限时关。你更愿意把哪件讲给别人听？',
         [('新难度，喜欢看到原来熟悉的游戏又打开一层', 'i'), ('限时关，更记得最后那一小段怎么刚好赶上', 'game_recording')], 'ROUND MAP'),
    ]),
    ('隔几天会因为什么重开', '回想初代独立的单关、乱入猫与本地游戏目标。', [
        ('少提示再试一轮或回图补牌', '再有空点开初代，你会先打一把盲生存，还是先补地图上的一枚银牌？',
         [('盲生存，想再试一次画面信息少的感觉', 'i'), ('补银牌，想把上回没弄顺的那点收好', 'f')], 'SURVIVAL MAP MEDAL'),
        ('复古声音或无尽猫', '最想念的是复古电影关的音乐，还是无尽里 Luca 突然挤到屏幕前？',
         [('复古音乐，开头像把旧画面一下带回来', 'a'), ('Luca，最记得当时画面突然把我打断', 'i')], 'FILTER LUCA'),
        ('普通短局或奖牌成绩', '只想玩十分钟时，最能让你点回地图的是一张最熟的普通关，还是一个还没达成的小目标？',
         [('最熟的普通关，想不费劲就玩完一轮', 'p'), ('小目标，想趁时间刚好把之前的一枚奖牌补掉', 'f')], 'MAP MEDAL ROUND'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'OFDP1PC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'OFDP1_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 2014 Steam Windows 初代玩过的地图、回合和模式作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='onefingerdeathpunch1pc', title='一指死亡拳（One Finger Death Punch）',
              game_ids=['steam-264200'],
              scope='Steam 原生 Windows 初代：两个输入、地图、奖牌、三档与生存、原版回合及音画。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['英文正式名 One Finger Death Punch，中文通称“一指死亡拳”“一指必杀”。Steam 本体未列中文，简中玩家评测超门槛。',
                               '使用 264200 的原版关卡、菜单和两键游戏，排除手游及二代。题面使用画面节奏、结算与玩家输入，无现实格斗场景或技术。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='一指死亡拳 · Steam PC 初代', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
