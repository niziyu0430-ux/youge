"""Original Steam PC questionnaire for Phantom Breaker: Battle Grounds Classic."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/329490/Phantom_Breaker_Battle_Grounds_Classic/?l=schinese'
MAGES = 'https://game.mages.co.jp/pbbg/en/'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'PBCLASSIC_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Rocket Panda Games · Steam Classic 本体', STEAM,
           '当前标题 Phantom Breaker: Battle Grounds Classic；原生 Windows，保留 2015 年发售，简中界面字幕、日语配音，本地合作和对战最多 4 人。',
           '仅 329490 本体，不套用重制版系统、跨平台、DLC 或在线可用性。', 'official_store'),
    source('OLDID', 'MAGES 原始发行资料 · Battle Grounds', MAGES + 'info.html',
           'MAGES 资料将 Windows PC 的 Phantom Breaker: Battle Grounds 直接链接到 Steam 329490。',
           '旧标题和现行 Classic 是同条目；主机 Overdrive 独立。', 'official_product'),
    source('RENAME', 'Rocket Panda 正式声明及发行人访谈 · 旧版下架与改名',
           'https://www.kirikiribasara.com/2025/04/18/interview-mike-mcnamara-sakari-p/',
           '发行人 2025-04-18 访谈谈到原版退市，并提及可能以 Classic 名称让 Steam 版本回归；现行 Steam 页确认使用该名称。',
           '采访表达当时计划，不能单独确定重新上架日期；购买和可用性按同 App ID 当前页。', 'firsthand'),
    source('EDITION', 'Rocket Panda 官方说明 · 原版与 Ultimate 引擎',
           'https://rocketpandagames.com/news/important-update-regarding-legacy-versions-of-phantom-breaker-battle-grounds/',
           '2024-03-04 原版计划下架，已拥有玩家保留离线内容；Ultimate 是不同引擎开发的发行版本。',
           '与已重新可见的 Classic 商店页交叉核对，不将当年公告当作今天仍下架。'),
    source('MODES', 'MAGES 本体手册 · 剧情、街机、合作与战场', MAGES + 'mode.html',
           '剧情从阶段 0 教学开始，四位默认角色有对白；街机从阶段 0 连打少对白；合作可选择已打到的关；战场最多四人。',
           '用 Steam 本体对照同版本共用模式，主机按键、在线和平台专有规则不采用。', 'official_product'),
    source('CAST', 'MAGES 本体手册 · 美琴、稚、唯月和柚叶', MAGES + 'character.html',
           '四名初始角色：仁科美琴、九纹稚、神埜唯月和藤林柚叶；唯月是想当英雄的女仆，柚叶在游戏中以灵活见长。',
           '只用正式角色档案和虚构动画表现，不讲现实动作。', 'official_product'),
    source('STORY', 'MAGES 本体手册 · 四人寻找凪的剧情', MAGES + 'story.html',
           '幻影让九纹稚的妹妹凪失踪，美琴与稚同行，唯月和柚叶加入寻找她。',
           '只在游戏故事层面谈关系，不假定存在独立分支或可变结局。', 'official_product'),
    source('LOCATION', 'MAGES 本体手册 · 东京八个关卡', MAGES + 'system_2.html',
           '阶段 0 秋叶原，1 音乐大学，2 船形展馆，3 池袋，4 新宿，5 神社，6 魔法天空，7 逃脱；各有官方像素截图。',
           '名称为手册意思转写，题目使用常见地名；不使用 Ultimate 隐藏另版关卡。', 'official_product'),
    source('GROWTH', 'MAGES 本体手册 · 技能面板', MAGES + 'system_3.html',
           '角色升级得技能点，可选攻击、防御、速度或解锁技能，如高跳；Steam 确认各模式继承角色等级。',
           '不写未核实的重置菜单或 DLC 提升等级上限；只用游戏参数与已满足的解锁条件。', 'official_product'),
    source('LOOT', 'MAGES 本体手册 · 游戏食物、得分物与宝石', MAGES + 'system_4.html',
           '地图有回血食物、得分物、增加经验的红宝石、回复游戏能量的蓝宝石。',
           '只取象征性拾取的功能，不推断可以把物件送给队友或从物件换取真实价值。', 'official_product'),
    source('KEYS', 'Steam PC 控制参考卡 · 键盘、手柄与换线',
           'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/329490/manuals/READMEPhantomBreakerControls.pdf?t=1752532493#page=1',
           'Steam PC 参考卡列有键盘、本地手柄和游戏的平面切换；选择适合自己的输入。',
           '只讨论屏幕里两条道，未采用主机键位或现实操作。', 'official_support'),
    source('PARTY', 'Steam PC v1.04 · 键盘加一个手柄同屏',
           'https://store.steampowered.com/news/posts/?appids=329490&enddate=1466124129&feed=steam_community_announcements',
           '正式 v1.04 已支持使用键盘和一个手柄本地两人；首先使用的设备分配为玩家一。',
           '只问这组核实的本地设备，不把一个键盘当四人输入，也不保证任一硬件兼容。'),
    source('OPENING', '原生 Steam 实录 · 唯月的秋叶原开场', 'https://www.youtube.com/watch?v=ZGI5jrNSOB4',
           '2015 首发时期实录，唯月剧情在秋叶原教学后转为常规升级，街机开局方式有区别。',
           '只用实录能核的画面与教程体验，不复制玩家阵容建议。', 'firsthand'),
    source('CHINESE', 'Steam 简中页面与开发者中文补丁', 'https://steamcommunity.com/app/329490/allnews/',
           '开发者在 2017 年 v1.3.02 添加简中，Steam 简中已有逾 50 则评测且店面仍用英文标题。',
           '中文圈有多种叫法，保留英文主标题，中文只写横版像素动作说明，不把 Ultimate 通称当别名。'),
]


GROUPS = [
    ('选择谁进入这趟东京剧情', '用各具设定的四位初始角色，问实际的开局取舍。', [
        ('从稚去找凪或从美琴出发', '第一次玩剧情。你会选去找妹妹的九纹稚，还是和她同行的美琴？',
         [('选稚，想从最在意凪的人开始看这段', 'a'), ('选美琴，想从陪稚上路的人看故事', 's')], 'MODES CAST STORY'),
        ('唯月的秋叶原教学', '刚用唯月打完秋叶原教学。你想接着用她走剧情，还是再试一次柚叶开场？',
         [('接着用唯月，想看看熟了她之后能怎么养', 't'), ('换柚叶重开，想试试更轻快的角色', 'i')], 'OPENING CAST MODES'),
        ('回本体试四位开局角色', '美琴已经玩过几关，稚、唯月和柚叶还没怎么碰。下次开游戏先做什么？',
         [('继续美琴，想把这一趟走到下一站', 'f'), ('先换一位试一关，想找自己最喜欢的手感', 'i')], 'CAST MODES STEAM'),
    ]),
    ('升级菜单的第一笔点数', '采用明确的速度、防御、技能点界面，保留可行的取舍。', [
        ('柚叶的速度和防御', '柚叶升级了。现在先加速度让她更轻快，还是加防御让这一趟稳一点？',
         [('加速度，想看看熟角色变得更快是什么感觉', 'i'), ('加防御，想把已经习惯的节奏保持住', 'p')], 'CAST GROWTH'),
        ('稚解锁高跳或加属性', '九纹稚的技能点够解锁高跳。你是先开高跳，还是把点数继续投给常用属性？',
         [('开高跳，想看看换层以外还有什么新动作', 'creative_edit_trial'), ('加常用属性，想先把熟手的玩法玩顺', 't')], 'CAST GROWTH KEYS'),
        ('集中养唯月或练第二个人', '唯月已经攒了几级，柚叶才刚上手。今晚你把时间留给谁？',
         [('接着养唯月，想看到之前加的能力起什么作用', 'f'), ('开始练柚叶，想把两种不同的节奏都试过', 'i')], 'STEAM CAST GROWTH'),
    ]),
    ('同一条路要看角色还是看街机表现', '把剧情与街机上的真实差别转成可选行动。', [
        ('从故事换到没有剧情的街机', '已经用美琴读过几段剧情。现在想重走这条路，你会选剧情还是街机？',
         [('剧情，想再留意几个人上路时说了什么', 'a'), ('街机，想不中断地过几关看分数', 't')], 'MODES CAST'),
        ('冲分或缩短街机时间', '街机再开一趟，你今天更想提高总分，还是少花一点通关时间？',
         [('试总分，想看看自己在哪几关能打得更完整', 't'), ('试时间，只想看这条熟路能走得多顺', 'pace_flexible')], 'MODES STEAM'),
        ('音乐大学看对话或接着练分', '刚打完音乐大学。你想回剧情看看当时的人物对白，还是另开一趟街机练熟？',
         [('回剧情，想把音乐大学的人和事记住', 'a'), ('另开街机，再玩到这里看表现有没变', 't')], 'MODES LOCATION STEAM'),
    ]),
    ('合作开局时从哪一站开始', '使用已开放关卡与最多四人房的真实取舍。', [
        ('选早段或池袋', '同屏合作能选秋叶原和池袋。朋友刚加入，你们第一关开哪儿？',
         [('开秋叶原，从熟悉的一段试试怎么一起玩', 'c'), ('开池袋，想跟他一起接着打已经到过的地方', 'i')], 'MODES LOCATION STEAM'),
        ('旧地图或这队没打过的关', '合作里的船形展馆和新宿都已经能选。你想和朋友先去哪？',
         [('船形展馆，想一起把那一段配合打顺', 't'), ('新宿，想和这个搭档试试另一张图', 'i')], 'MODES LOCATION'),
        ('同屏合作或战场对打', '四个人都坐好了。要先一起打关卡，还是开 Classic 的战场模式？',
         [('先打合作，想四个人一起过一段东京关卡', 's'), ('先开战场，让每个人先玩出自己的节奏', 'r')], 'MODES STEAM'),
    ]),
    ('在两个游戏平面里怎么继续', '用确有的双线画面与同屏空间作当下选择。', [
        ('秋叶原的两层像素街', '秋叶原第一次看到画面前后两条线。你是先原地试一次换线，还是顺着眼前继续？',
         [('先试换线，看角色切到另一层是什么样', 'i'), ('先沿现在这层走，想把眼前这一段看完', 'p')], 'KEYS LOCATION OPENING'),
        ('和朋友各试一条线', '合作到神社，你和朋友想试试两条线。你会建议一人一条，还是先排在一条？',
         [('一人一条，想看看两边同时开走是什么感觉', 'i'), ('在一条，想先跟搭档把这段走顺', 's')], 'KEYS MODES LOCATION'),
        ('换线读画面或沿熟线走', '新宿画面里前后都看得见。再打这一段，你想怎么走？',
         [('切去远处那条，看看熟街道换一层有什么不同', 'creative_edit_trial'), ('沿熟的那条，注意下回合接在哪儿', 'p')], 'KEYS LOCATION'),
    ]),
    ('游戏掉落里先捡什么', '只使用实际会出现的虚构食物、得分物和宝石。', [
        ('红宝石与回血食物', '刚过一小段，地上有红宝石和食物，角色也掉了点血。你先捡哪个？',
         [('先拿红宝石，想把离下一级差的那点补上', 'f'), ('先吃食物，想把这一关先稳稳打完', 'p')], 'LOOT GROWTH'),
        ('街机得分物或蓝宝石', '街机这一趟主要想练顺。看到得分物和蓝宝石，你会先去拿哪一个？',
         [('先收得分物，想留个能和下一趟比的分数', 'game_recording'), ('先拿蓝宝石，想接着试游戏里那种能量用法', 'i')], 'LOOT MODES'),
        ('音乐大学分数或经验', '音乐大学地上有得分物和经验宝石。要先拿一类，你会选什么？',
         [('得分物，想看看这段自己能打到多少分', 't'), ('经验宝石，想让手里这位角色早点成长', 'f')], 'LOOT LOCATION GROWTH'),
    ]),
    ('同屏开打前怎么分设备和角色', '用官方 PC 本地输入支持和真实角色上手选择。', [
        ('一个键盘一个手柄', '只有一把键盘和一只手柄，你们要本地两人玩。你们打算怎么分？',
         [('我先用自己熟的，想尽快和对方把合作开起来', 'p'), ('先让朋友挑，我愿意用剩下的试一局', 'c')], 'PARTY KEYS MODES'),
        ('带角色等级进入战场', '朋友要开同屏战场。你是选剧情里养好的角色，还是让新角色也上场试一局？',
         [('用养好的，把平时用顺的那位带过去', 'p'), ('试新人，想看看换个手感能玩出什么', 'i')], 'MODES GROWTH STEAM'),
        ('先看键位提示或开始合作', '朋友第一次用手柄。是先看 Classic 的按键图，还是一起进早期关熟悉？',
         [('先看按键图，让他知道横版两个平面怎么换', 'navigation_information_review'), ('一起先进一关，他想问哪一个就边玩边聊', 's')], 'KEYS OPENING MODES'),
    ]),
    ('在一个固定时间里收尾今晚的进度', '用可见的关卡、角色保存与已开启内容做取舍。', [
        ('神社之后继续剧情或先养角色', '神社打完了，手里有可用技能点。你是先去技能面板，还是顺故事继续？',
         [('先进面板，想马上看看角色现在能解锁什么', 'management_status_review'), ('接着看故事，想先知道离找回凪还有多远', 'a')], 'LOCATION GROWTH STORY'),
        ('逃脱前再看一处东京关卡', '离逃脱关还有一点。朋友问要不要回合作看一眼已开的新宿，你怎么选？',
         [('去新宿，想和朋友一起把那个街景再走一遍', 's'), ('继续原进度，想先把逃脱那一段打完', 'f')], 'LOCATION MODES'),
        ('切回街机或继续试新动作', '刚在技能面板点出一个想试的技能。现在开街机跑分，还是回故事多试几次？',
         [('跑分，想在整条路线里看看新技能用不用得顺', 'i'), ('回剧情，想把这一下练到自己觉得顺', 't')], 'GROWTH MODES STEAM'),
    ]),
    ('回想东京关卡里的像素画面', '用确实出现的地区与游戏原声回顾记忆。', [
        ('秋叶原或池袋', '秋叶原和池袋都打过。哪个像素街景你现在还记得比较清楚？',
         [('秋叶原，想到第一场教学就想起那条街', 'a'), ('池袋，后来和朋友配合过的画面更容易想起', 's')], 'LOCATION OPENING MODES'),
        ('音乐大学或船形展馆', '打过音乐大学和船形展馆。现在只想重玩一站，你更愿意回哪儿？',
         [('音乐大学，熟悉之后还想把那段再练顺', 't'), ('船形展馆，想再看看舞台在像素画面里怎样展开', 'a')], 'LOCATION MODES'),
        ('神社画面或逃脱的音乐', '神社的画面和逃脱那段的配乐，你比较容易想起哪一个？',
         [('神社画面，最先想到的是它是什么样子', 'a'), ('逃脱的音乐，一响就能想起正在打哪一段', 'game_recording')], 'LOCATION STEAM'),
    ]),
    ('回过头看一位练熟的角色', '用确有的开局角色技能发展和成长留存回顾偏好。', [
        ('柚叶新动作或唯月稳定', '已经练过柚叶和唯月。更愿意再试柚叶的新动作，还是用最顺的唯月继续？',
         [('练柚叶，想看看下一次还能搭出什么动作', 'i'), ('用唯月，喜欢一次次把熟的手感练稳', 't')], 'CAST GROWTH'),
        ('升数值或点一项新技能', '你既给美琴加过基础属性，也点出过一项新技能。哪次最记得？',
         [('加属性，记得原来一步步积起来的变化', 'f'), ('新技能，实战前总想先看看它是什么样', 'creative_edit_trial')], 'CAST GROWTH'),
        ('一位角色走完或四位都上过', '完整用过一位，也试过四位初始角色。哪件事更让你想起刚开始玩的感觉？',
         [('把一位玩完，记得从开场到后面她变了多少', 'f'), ('四位都试，我最喜欢发现不同角色的节奏', 'i')], 'CAST MODES STEAM'),
    ]),
    ('回忆与朋友同屏的方式', '基于游戏本体的本地体验组织社交回顾。', [
        ('最早一关或用养好的角色再战', '和朋友从秋叶原开始合作，也用养好的角色进过战场。哪一段更想再来？',
         [('合作，喜欢和他一路聊着把地图打过去', 's'), ('战场，想再看看同一屋的人会怎么选角色', 'r')], 'LOCATION MODES GROWTH'),
        ('互换设备或固定分配', '用过键盘加手柄的本地合作。你更想再试一次交换设备，还是沿用当时的分工？',
         [('交换设备，想知道朋友熟悉的是哪种手感', 'i'), ('照当时分法，想把时间直接用在一起打关', 'p')], 'KEYS PARTY'),
        ('神社一局或一直打到最后', '同屏在神社短玩过一轮，也约过一次想一直打到逃脱关。哪一种更适合你？',
         [('短玩一轮，容易约上人，也可以随时收工', 'pace_flexible'), ('一路打下去，和同一批人等到最后一关很过瘾', 's')], 'MODES LOCATION STEAM'),
    ]),
    ('回想原版吸引你再次开游戏的地方', '使用游戏固有配乐、故事和成绩保留个人所爱。', [
        ('回看凪的故事或重走街机', '整个寻找凪的故事看过了。再回 Classic，你想先开剧情还是街机？',
         [('剧情，想看看再遇到她们时会不会注意到新细节', 'a'), ('街机，想重走一条熟路对比分数和时间', 't')], 'STORY MODES STEAM'),
        ('复古配乐或像素角色', '想起 Classic 的时候，先冒出来的是芯片风格的音乐，还是像素小人动作？',
         [('音乐，想起的是哪一段我一听就能认出来', 'a'), ('角色，场上换一线的几个像素动作我还记得', 'game_recording')], 'STEAM KEYS'),
        ('街机分数或朋友的关卡进度', '打过自己的街机分数，也和朋友磨过合作关。下次你更惦记哪件事？',
         [('分数，想看看自己再打一趟能改进多少', 't'), ('合作关，想找回当时那个人接着打一轮', 's')], 'STEAM MODES'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'PBCLASSICPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'PBCLASSIC_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人玩过的 Steam Windows Classic 本体及当时已经能选的角色、关卡和本地方式回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='phantombreakerbattlegroundsclassicpc', title='Phantom Breaker: Battle Grounds Classic',
              game_ids=['steam-329490'],
              scope='MAGES 原生 Steam Windows 早期本体，现行 Classic 同 App ID，剧情、街机、成长和同屏。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['同 App ID 下先称 Battle Grounds，现称 Battle Grounds Classic；原生 PC 2015 年发售，2017 年游戏正式支持简中。',
                               'Steam 简中仍用英文正式名，中文展示可以附“横版像素动作”说明。不同中文俗名有跨版本混用。',
                               '采用原本体的同屏最多四人，键盘加一手柄限已核两人方案；Ultimate 和 Overdrive 内容、跨平台及收费 DLC 不进题面。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='Phantom Breaker: Battle Grounds Classic · Steam PC', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
