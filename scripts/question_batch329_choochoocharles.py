"""Original Steam PC questionnaire for Choo-Choo Charles."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/1766740/ChooChoo_Charles/?l=schinese'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/1766740'
BASE_RUN = 'https://www.youtube.com/watch?v=NS19pQRTyQ8'
SIDE_RUN = 'https://www.youtube.com/watch?v=MGB7pmJ3GTY'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'CHOOCHARLES_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Two Star Games · Steam 简中本体', STEAM,
           '2022-12-09 正式原生 Windows 单人版，Steam 标题 Choo-Choo Charles，有简中界面和字幕；开放岛图、废料、主支线与可调画面设置。',
           'PC 本体与移动移植、主机版本和社区改版分开；只在软件里讨论路线、涂色、剧情。', 'official_store'),
    source('ALIAS', '中文 PC 实况 · 查尔斯小火车', 'https://www.bilibili.com/video/BV1qG4y137V1/',
           '发布于 PC 正式发售当日的中文全流程实况以“查尔斯小火车”指向 Choo-Choo Charles。',
           '可作为玩家用名和检索别名，Steam 与 Epic 简中店面仍以英文为正式标题。', 'firsthand'),
    source('MAP', 'Two Star 官方介绍 · 环岛地图和任务', STEAM,
           '岛上有相连的游戏路线和居民任务，玩家可以去不同地标、接任务或收集废料。',
           '题面只问优先去的虚构地点，避开实际轨道、换道、控制和驾驶操作。', 'official_store'),
    source('CAB', '正式 PC 游戏画面 · 火车改装蓝图与码头便笺',
           'https://kankiprojects.com/wp-content/uploads/2025/09/PAC2-Tipus-i-categoritzacions-de-la-interficie-Choo-Choo-Charles.pdf#page=14',
           '第14页游戏截图可核车内蓝图的状态、维修、速度、装甲、废料余额，以及码头箱子上的可读便笺。',
           '只使用屏幕截图中游戏内按钮、废料与便笺，不借用文档其他页的控制案例。', 'firsthand'),
    source('ARRIVAL', '原版实录 · Eugene、岛上第一站和黄色火车', BASE_RUN,
           '2:12 起有到岛后跟 Eugene 去找火车的开场；原版黄色车头是初始外观，能访问岛屿与居民。',
           '只涉及虚构人物、开场叙事和外观；并未把预告中的摇头玩偶当成正式版收藏。', 'firsthand'),
    source('LOCAL', 'Steam 存档实录 · Tony、Candice 与 Santiago',
           'https://survivorincognito.co.uk/category/choo-choo-charles/',
           '附原生 Steam 游戏录像日记：Tony 的谷仓废料、Candice 的阳台废料、Santiago 委托取日志及其回报。',
           '仅采用实录可见的本体任务和人物，不套用作者自定的存档挑战规则。', 'firsthand'),
    source('ERRANDS', '正式 PC 全流程 · 泡菜、Santiago 与 Daryl', SIDE_RUN,
           '15:57 泡菜女士、1:06:38 Santiago 的日记、2:04:55 紫漆、2:09:52 Daryl 的委托。',
           '只讨论已看到的任务条目、物件与回报；不讲具体开箱途径或现实工具使用。', 'firsthand'),
    source('PAGES', '原生 Steam 实录 · Sasha 的巨石区画页',
           'https://survivorincognito.co.uk/category/choo-choo-charles/',
           'Log 4 实录中 Sasha 委托收集画页，目标可与泡菜或日志等任务分时做；官方另有该支线成就。',
           '不采用作者自定挑战条件；未要求玩家按照片段顺序或外部攻略走。', 'firsthand'),
    source('PAINT', '正式游戏实录 · 11 罐额外火车油漆', 'https://www.youtube.com/watch?v=3eJS23N8kHs',
           '原生游戏画面见橙、紫、粉、浅绿等油漆收集和车用换色；初始黄色加上 11 种收藏色。',
           '收集和涂色均为虚构火车车身选项，不提供现实涂装流程、取物途径或秘籍。', 'firsthand'),
    source('PATCH', 'Two Star 正式 1.0.2 更新 · 红漆箱与地点',
           'https://store.steampowered.com/news/app/1766740/view/3653013848956661393',
           '正式修复说明列出红漆箱（Red Paint Chest）、Santiago 的港口和 Gale 的房子等明确地点。',
           '只用于校对收集与场景身份，未将修复前错误行为写成玩法。'),
    source('ACH', 'Two Star · Steam 本体任务和收藏成就', ACHIEVEMENTS,
           '有谷仓、Candice 废料、日志归还、泡菜、巨石区画页、灯塔、神殿、废料升级和 11 罐油漆等成就。',
           '没有单靠成就名推断地图路线；超出标题的任务细节对应实录来源。', 'official_store'),
    source('NIGHT', 'Two Star 正式更新 · Nightmare 模式',
           'https://store.steampowered.com/news/app/1766740/view/3710462647271486544',
           '2023-10-26 原生 PC 实装可选 Nightmare：一次游戏机会、更暗的画面、更新曲目与独立难度。',
           '默认模式和后续更新分开，题面只讨论已体验的难度、环境和音乐。'),
    source('ENDING', 'Steam PC 正式实录 · 神殿至片尾彩蛋', 'https://www.youtube.com/watch?v=PqLVr5s3nLQ',
           '原生 Steam 录像含神殿和三枚怪物蛋后的结尾，片尾字幕后有地下洞穴里更多蛋的画面。',
           '仅使用已看过的叙事画面，不解释如何攻击查尔斯或触发破坏场景，不暗示另有可玩结局。', 'firsthand'),
]


GROUPS = [
    ('地图上先选哪一站', '用本体可以先后走访的居民与地点看玩家如何安排。', [
        ('早期谷仓和海岛主线', '刚拿到黄色小火车，已经听说 Tony 的谷仓有废料。你先去谷仓，还是照主线走？',
         [('去谷仓，先为车里攒点能用的东西', 'y'), ('接着走主线，想知道 Eugene 说的怪东西是什么', 'a')], 'ARRIVAL LOCAL ACH'),
        ('Santiago 港口和远处岛民', '地图上有 Santiago 的港口，也有还没见过的岛民。你想先在哪停一下？',
         [('先去港口，听 Santiago 为什么想离岛', 'a'), ('先去见陌生岛民，想知道地图另一边有什么', 'i')], 'MAP LOCAL PATCH'),
        ('下一站找主人还是找新地方', 'Candice 已经告诉你废料在阳台。你这趟怎么安排？',
         [('先去她说的阳台，把眼前的线索做完', 'f'), ('先看地图上的新地点，下趟再来拿', 'i')], 'LOCAL ACH MAP'),
    ]),
    ('火车蓝图上先动哪一项', '看玩家在虚构维修资源里的保留和投入偏好。', [
        ('车况与升级额度', '蓝图上火车耐久掉了一截，废料也够升装甲。你先做什么？',
         [('先修车，出发前想把耐久补回来', 'p'), ('升装甲，先把一直想加的那一档装上', 't')], 'CAB'),
        ('修好以后留废料还是升速度', '蓝图上显示车已经修好。余下的废料够升一级速度，你怎么用？',
         [('升速度，想看看这节车跑起来有什么不同', 'i'), ('留着，下次回来有其他需要再用', 'y')], 'CAB'),
        ('任务刚给废料', '泡菜女士刚给了你一批废料。回到蓝图面板，你想怎么花？',
         [('投到我最在意的一栏，先把那项升起来', 't'), ('等再拿一批，留出修车和升级两笔', 'y')], 'CAB ERRANDS ACH'),
    ]),
    ('在火车里决定要不要换色', '用原版可选的色罐呈现个人外观偏好和收藏行为。', [
        ('紫漆和最初的黄车', '从泡菜洞附近带回紫漆。上车后你想立刻换上，还是继续用黄色？',
         [('换紫色，想看看新颜色在岛上是什么样', 'creative_edit_trial'), ('留黄色，已经认熟这辆车的样子', 'p')], 'ARRIVAL PAINT ERRANDS'),
        ('最新找到的红漆', '拿到红漆回车上。你是先把车涂红，还是出发前留给自己常用的颜色？',
         [('试试红色，想看它实际铺满车身的样子', 'creative_edit_trial'), ('继续用常选的颜色，少花时间在试漆上', 'pace_flexible')], 'PAINT PATCH'),
        ('港口灰漆或者照旧', '港口那罐灰漆带回了车里。下一趟，你准备给火车换成这个颜色吗？',
         [('先换灰漆，想试试那种旧火车的感觉', 'a'), ('挑架子上已经试过的亮色，远看就喜欢', 'p')], 'PAINT LOCAL'),
    ]),
    ('带着一两条支线决定先做什么', '把真实支线放在同一段游玩时间里选优先。', [
        ('泡菜或日记', '泡菜女士在等罐子，Santiago 在等日记。你已经拿齐两样，打算先还谁？',
         [('先还日记，想让他离岛前拿回自己的东西', 'a'), ('先送泡菜，想看看她见到那罐子什么反应', 'i')], 'ERRANDS LOCAL ACH'),
        ('巨石区的画页和下个居民', 'Sasha 说巨石区还有画页。你只想做一件事再收工，选什么？',
         [('就去翻画页，把已经接到的委托做完', 'f'), ('先去一位没见过的居民那里，看看他想说什么', 'i')], 'PAGES ACH MAP'),
        ('Daryl 委托或另一站', 'Daryl 要的东西已经拿到了，还没回去交。你打算先回到他那儿，还是往下一站走？',
         [('先回来，想知道他看到结果会说什么', 'a'), ('去下一站，把箱子这件事放到回程', 'pace_flexible')], 'ERRANDS MAP'),
    ]),
    ('在岛上看见的文字先看哪一段', '在文档、居民对白与已接目标间呈现阅读偏好。', [
        ('码头木箱上的便笺', '码头的箱子上放着一张便笺。你本来准备回车里，这时先做什么？',
         [('拿起来读完，看看是谁把话留在这里', 'a'), ('回车上打开地图，把下一站定下来', 'navigation_information_review')], 'CAB MAP'),
        ('捡到日记后先做哪件事', '在 Santiago 家找到了日记。你先去港口还他，还是看看屋里有没有可用的废料？',
         [('先看看屋里，出这一趟也能攒点废料', 'i'), ('先回港口还他，想听他把故事讲完', 's')], 'LOCAL ERRANDS'),
        ('补读便笺或继续岛图', '岛边有几张游戏便笺没点开，地图上也有新地方。时间只够一趟，你去哪边？',
         [('回记得有便笺的地方，想找齐那段岛上往事', 'a'), ('去一个没去过的点，想看还有什么新场景', 'i')], 'CAB MAP'),
    ]),
    ('让收集进度和岛的故事排个顺序', '辨别影响下一步游玩的收藏、成就和主线目标。', [
        ('油漆只差几罐', '车里的颜色还差几种，岛上主线也还没完。你今晚先怎么花时间？',
         [('补油漆，想让整排颜色都亮起来', 'f'), ('推进主线，想先知道这座岛后来怎么样', 'a')], 'PAINT ACH STEAM'),
        ('红漆或新居民', '知道岛上还有一罐红漆。打开地图时，你更想先做哪件事？',
         [('回有红漆的区域，想把这罐也带回车上', 'f'), ('去一个没聊过的居民那里，看看能问出什么', 'i')], 'PATCH PAINT MAP'),
        ('看正式成就或直接开游戏', '谷仓任务做了，火车也涂过一回。开下一次前，你想先看 Steam 成就还是直接接着玩？',
         [('看看成就，挑一个自己已经差不多做到的', 'management_status_review'), ('先进岛图，按当时想去的方向逛', 'pace_flexible')], 'ACH PAINT LOCAL MAP'),
    ]),
    ('有点紧张时想保留哪种游戏环境', '使用实际难度入口、可见气氛和时间选择。', [
        ('普通与噩梦的开档选项', '决定再开一轮时，菜单里有普通和噩梦。你想把这轮玩成哪种？',
         [('开普通，想把岛上没细看的地方补一补', 'p'), ('开噩梦，想看看更暗的岛和新配乐', 'i')], 'NIGHT STEAM'),
        ('噩梦周目终止', '噩梦这轮结束了，必须从头再开。你下次准备怎么选？',
         [('再开噩梦，想看看第二次能多走多少', 't'), ('开普通，想安心把还没完成的居民任务体验完', 'pace_flexible')], 'NIGHT LOCAL'),
        ('树林画面不太流畅', '普通模式走到岛上林子时，画面有点卡。你是现在调画质，还是先继续这一段？',
         [('先调画质，看同一片树林能不能更顺', 'creative_edit_trial'), ('先接着玩，打算完成手边的委托再调', 'f')], 'STEAM MAP'),
    ]),
    ('剧情接近神殿时的最后安排', '只问玩家如何安排剧情、收藏和菜单。', [
        ('神殿已显示和欠一条支线', '神殿已经标在图上，Sasha 的画页还没找齐。你先去哪？',
         [('先补画页，想把答应她的事做完', 'f'), ('先往神殿，想接着看三枚蛋的故事', 'a')], 'ENDING PAGES ACH'),
        ('终章前整理火车', '快到神殿那段了。是先在车里看蓝图，还是直接跟着剧情走？',
         [('看蓝图，想确认车况和废料都心里有数', 'management_status_review'), ('继续看剧情，想趁还记得前面的事往下走', 'a')], 'ENDING CAB'),
        ('矿井与已拿到的任务物', '从一个矿区回来，下一处矿井已经能去。你是先找下一枚蛋，还是回去交已经拿到的任务物？',
         [('去下一处矿井，想先把神殿这条线串起来', 'f'), ('先把任务物还给岛民，回头再接矿井', 's')], 'ENDING ACH ERRANDS MAP'),
    ]),
    ('回想哪段岛民对白最有印象', '以已见角色和任务留下的记忆为依据。', [
        ('Eugene 带路和岛民求助', '回想刚上岛的 Eugene 和主动给废料的 Candice，哪一段对白更容易想起来？',
         [('Eugene，像被熟人叫去一个完全陌生的地方', 'a'), ('Candice，记得岛上有人把自己剩下的废料让给我', 's')], 'ARRIVAL LOCAL'),
        ('泡菜和日记的差别', '泡菜女士那罐泡菜，和 Santiago 放在家里的日记，你后来更常提起哪一样？',
         [('泡菜，紧张了半天还能碰到这么好笑的一件事', 'r'), ('日记，像是突然听到岛里一个人的生活', 'a')], 'ERRANDS LOCAL ACH'),
        ('收藏画页或识得一位居民', '做过 Sasha 的画页和 Tony 的谷仓。你更记得一张张找画，还是有人给你开口指路？',
         [('记得找画，还记得我怎么一张一张把画找齐', 'f'), ('记得 Tony，刚到岛上就有人愿意帮忙，印象挺深', 's')], 'PAGES LOCAL ACH'),
    ]),
    ('回想车上属于自己的一个细节', '从游戏界面和收藏回顾长期偏好。', [
        ('第一次把车修好或第一次换色', '火车第一次修好，和第一次换成找到的颜色，哪个瞬间你记得更清楚？',
         [('修好，记得我从岛上把需要的废料攒回来了', 'f'), ('换色，改过以后才觉得这辆车是我的', 'creative_edit_trial')], 'CAB PAINT'),
        ('黄色旧车和后来的自选色', '想起自己那辆车，先出现在脑子里的是开场的黄色，还是后来常选的颜色？',
         [('原来的黄，第一次在岛上看到它的样子很清楚', 'a'), ('后来那色，找到并选上它时还挺有成就感', 'f')], 'ARRIVAL PAINT'),
        ('十几次小修或者把一项升上去', '你用过不少次修理，也把一栏升过好几级。哪一种更让你觉得这趟玩得值？',
         [('平时修车，看着它每次都能恢复状态很踏实', 'p'), ('把喜欢的一栏升上去，想看累积起来的变化', 't')], 'CAB ACH'),
    ]),
    ('回想地图画面和难度带来的不同记忆', '回顾实际游戏声音、环境或难度的偏好。', [
        ('第一次过岛和噩梦新配乐', '普通档那座岛和噩梦里的配乐都体验过。哪一种更容易让你想再开一局？',
         [('普通档，比较想沿着记得的地点再逛逛', 'p'), ('噩梦，我想再感受那种音乐一变就不同了的岛', 'a')], 'NIGHT MAP'),
        ('一命挑战和自在看岛', '你打过只能失手一次的噩梦，也在普通档慢慢逛过。哪次更像你喜欢的节奏？',
         [('噩梦，结束前能走多远这件事让我想再来', 't'), ('普通，可以随时换下一个目的地，更合我胃口', 'pace_flexible')], 'NIGHT MAP'),
        ('旧车站与港口', '开场旧车站和 Santiago 的港口都走过。现在哪处更容易想起来？',
         [('车站，找到第一辆车时岛才像真的开始了', 'a'), ('港口，那一带把居民和自己的行程接在了一起', 's')], 'ARRIVAL LOCAL PATCH'),
    ]),
    ('回看本体结尾最在意的部分', '从已经看过的故事里理解玩家想带走的东西。', [
        ('神殿或彩蛋里的蛋', '神殿里的三枚蛋和片尾洞穴的那批蛋，哪个画面让你结束后还在想？',
         [('神殿，之前问到的事到这儿终于接上了', 'f'), ('洞穴，忍不住想这座岛还有什么没露出来', 'i')], 'ENDING ACH'),
        ('岛民待办或终章回收', '打到结尾时，想起来的是还有岛民的事没做，还是终于到了神殿？',
         [('岛民，回想起来比较在意那些人后面怎么办', 's'), ('神殿，想看看一路拾到的线索怎么收住', 'f')], 'ENDING LOCAL ACH'),
        ('开局到片尾的语气变化', '从 Eugene 叫你上岛到片尾那座洞穴，你更想给朋友讲哪一段？',
         [('讲 Eugene 这段，朋友一听就懂我为什么留下', 's'), ('讲洞穴那一眼，想看看朋友会猜到哪里去', 'i')], 'ARRIVAL ENDING'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CHOOCHARLESPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'CHOOCHARLES_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='以自己玩过的原生 Steam 单人游戏、见过的场景和看过的剧情为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='choochoocharlespc', title='Choo-Choo Charles', game_ids=['steam-1766740'],
              scope='Two Star Games Steam 原生 Windows 本体，普通模式及正式 2023 更新的可选噩梦，虚构地图、外观、面板、人物和故事。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 简中仍显示英文正名；中文 PC 实况使用“查尔斯小火车”，可作搜索别名。',
                               '油漆、车况、废料、居民任务和片尾均按正式版；噩梦以 2023 年免费更新并实际体验为前提。',
                               '虚构的主支线只问顺序、看法和游戏界面，未采用现实动作、驾驶、轨道操作或攻击过程。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='Choo-Choo Charles · Steam 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
