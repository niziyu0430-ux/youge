"""Original questions for the Windows release of Rollerdrome."""

from question_authoring import SIGNALS


CHALLENGES = 'https://www.powerpyx.com/rollerdrome-challenge-guide/'
ACCESSIBILITY = 'https://caniplaythat.com/2022/08/16/rollerdrome-accessibility-menu-deep-dive/'


def source(key, title, url, fact, limit, kind='firsthand'):
    return dict(id=f'RDR_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中商店 · 酷极轮滑',
           'https://store.steampowered.com/app/1294420/Rollerdrome/?l=schinese',
           'Windows 原版是单人游戏，提供简中界面、音频、字幕；画风为复古未来漫画，有原创合成器配乐与可解锁战役。',
           '取 Steam 官方中文名称和 Windows 版信息；排行榜状态遵循 2K 新版公告。', 'official_store'),
    source('LOCAL', '2K 游戏说明 · 辅助和本地排行榜',
           'https://support.2k.com/hc/en-us/articles/36496058425363-Rollerdrome-Gameplay',
           '2025-09-03 更新说明，线上内容改为不依赖服务器的本地模式，排行榜可与本地机器人分数比较。',
           '不问上传分数、玩家对战或辅助开关下的榜单记录。', 'official_support'),
    source('OPEN', '实际关卡挑战记录 · 四个开场关卡', CHALLENGES,
           '开场为 Matterhorn Arena、Pike’s Canyon、Civetta Summit、Houston Mall，四关各有五枚连击代币；Houston 还有时间目标。',
           '仅引用这些关的虚拟代币、时间和关卡类别。'),
    source('QUARTER', '实际关卡挑战记录 · 四分之一决赛', CHALLENGES,
           'Echo Basin、Barbican Arena、Eiger Resort 均属四分之一决赛；Barbican 有十种不同抓板动作的游戏目标。',
           '只问关卡与界面上的游戏动作名称，不教动作。'),
    source('FINALS', '实际关卡挑战记录 · 半决赛、决赛', CHALLENGES,
           'Green Bay Mall 有时间与五枚代币目标；决赛 Matterhorn Stadium 有五枚代币和技巧代币旁单次技巧逾 2500 分两项挑战。',
           '区分决赛 Stadium 和开场 Arena，避免把两个商场或两个关卡的时间阈值混同。'),
    source('EXTRA', '实际关卡挑战记录 · Out For Blood', CHALLENGES,
           '在 Out For Blood 版的 Matterhorn Arena、Pike’s Canyon、Eiger Resort 等关，实际计时挑战与分数目标独立列出。',
           '以前提为玩家已在本体解锁该战役，不把原始战役的目标套过去。'),
    source('MAPS', 'PC 实录 · 本体关卡与结束画面',
           'https://www.youtube.com/watch?v=bn0EFgRRxoo',
           '录像 0:00、2:53、20:08、26:49 分别进入开场 Matterhorn、Pike’s Canyon、Barbican、Eiger，显示竞技场和不同成绩。',
           '仅参考关卡、软件界面及可见艺术；不使用录像中的现实可模仿内容。'),
    source('TRICK', 'Roll7 创意总监与首席设计师 · Tricktionary',
           'https://blog.playstation.com/?p=365434',
           '开发者确认游戏有技巧字典 Tricktionary，可查基础和进阶的虚拟动作。',
           '只问先看哪类动作、怎样安排时间或看自己分数，无动作或硬件教程。', 'developer'),
    source('ART', 'Roll7 首席设计师 · 主角、虚构赛事与美术',
           'https://blog.playstation.com/2022/07/26/rollerdrome-a-pulse-pounding-clash-of-wheels-and-weaponry/',
           'Kara Hassan 初次参加游戏设定中的锦标赛，背景是复古未来；首席设计师介绍了关卡艺术与分数评价。',
           '只问虚构人物、视觉设计和观赛体验。', 'developer'),
    source('ASSISTS', 'PC 设置实测截图 · Assists', ACCESSIBILITY,
           '实测图和菜单清单显示 Game Speed 与 No Challenges Required 都是可单独选择的设置。',
           '不保证开辅助后参与排行或拿成就。'),
    source('SCREEN', 'PC 设置实测截图 · Video 和 Gameplay', ACCESSIBILITY,
           'PC 菜单有视野范围、亮度预览、屏幕晃动与闪光设置。',
           '仅讨论软件显示偏好，不据此推断人格强弱。'),
    source('AUDIO', 'PC 设置实测截图 · Audio 和 Accessibility', ACCESSIBILITY,
           '可改音乐、音效和界面音量；可调字幕字号或启用高对比字幕。',
           '强调信息偏好，避免将字幕或音量需求当能力。'),
]


GROUPS = [
    ('战役刚开一处新场地', '从已开启的旧图、新图和剩余时间做选择。', [
        ('开场赛场或峡谷', '派克峡谷刚解锁，开场 Matterhorn 还差一项。今晚只玩一轮，你去哪？',
         [('去峡谷，想看看下一站什么样', 'i'), ('留在开场，补掉刚才差的那项', 'f')], 'STORE OPEN MAPS'),
        ('前往 Echo Basin 或回 Civetta Summit', '四分之一决赛的 Echo Basin 已可选。你先试新关，还是回 Civetta Summit 找漏掉的代币？',
         [('试 Echo Basin，先见一见这轮比赛', 'i'), ('回山顶，已经发现那些代币的大概位置', 'f')], 'OPEN QUARTER'),
        ('在四分之一决赛两图中选一图', 'Eiger Resort 和 Barbican Arena 都开了。你想先看雪地度假场，还是回熟悉的 Barbican 再试一轮？',
         [('先看 Eiger，想知道雪地那关怎么玩起来', 'i'), ('先回 Barbican，那里的场地已经熟了', 'p')], 'QUARTER MAPS'),
    ]),
    ('同一局只挑一项挑战', '用实际挑战列表取舍时间、收藏和动作。', [
        ('Houston Mall 计时或五代币', 'Houston Mall 还差五枚代币挑战和限时挑战。下局先冲时间，还是专心找代币？',
         [('冲时间，想知道这关能多快结束', 't'), ('找代币，想看看还漏了场里哪块', 'i')], 'OPEN'),
        ('Barbican 十种抓板或代币', 'Barbican 还缺十种抓板和集齐代币两项。只挑一项，你选哪个？',
         [('十种抓板，想多试些自己很少用的游戏动作', 'creative_edit_trial'), ('集代币，想把漏掉的角落逛一遍', 'i')], 'QUARTER'),
        ('决赛一次高分技巧或五枚代币', 'Matterhorn 决赛里，技巧代币旁的单次高分和五枚连击代币都没打勾。你先做哪项？',
         [('单次技巧，想把一个自己认准的动作做完', 't'), ('集代币，想把这一关的路线找全', 'f')], 'FINALS'),
    ]),
    ('技巧字典什么时候翻', '在软件动作列表、实地试用和战役节奏之间安排。', [
        ('初看 Tricktionary 基础或进阶', '刚打开技巧字典，基础和进阶都能看。你会选一个熟悉的先试，还是找从没用过的？',
         [('挑熟悉的，想先看看自己的游戏手感', 'p'), ('挑没用过的，想知道游戏还能做出什么', 'creative_edit_trial')], 'TRICK'),
        ('Barbican 卡在动作种类', 'Barbican 的抓板种类一直没凑满。你先回字典认几个动作，还是再开一轮边玩边试？',
         [('查字典，先认清还没试过的名字', 'navigation_information_review'), ('直接进场，想到一个就顺手试一个', 'creative_edit_trial')], 'TRICK QUARTER'),
        ('Pike’s Canyon 对照术语或再进下一关', 'Pike’s Canyon 有个 Hunter Grind 挑战，Civetta Summit 也开了。你会先弄懂这个名字，还是先去下一站？',
         [('翻字典，想知道刚漏了什么', 'navigation_information_review'), ('去下一站，今天更想看新场地', 'i')], 'TRICK OPEN'),
    ]),
    ('调慢游戏或放宽这一项要求', '使用已核实的辅助选项与正常战役来安排体验。', [
        ('Game Speed 对第一次新关', '首次进 Eiger Resort，画面一快你就看不清场地。下轮想调慢游戏，还是保持原速先摸熟一小块？',
         [('调慢，让时间多留给看清场地', 'pace_flexible'), ('先摸熟一小块，想在原速度里找到节奏', 'p')], 'ASSISTS QUARTER MAPS'),
        ('出发前是否打开免挑战', '战役还没开下一轮，页面说还差几项挑战。你会打开免挑战要求先看新场地，还是从现有挑战里选一项做？',
         [('先去新场地，有些旧挑战过后再补', 'i'), ('挑一项做，今天想先过这道关', 't')], 'LOCAL ASSISTS OPEN'),
        ('找 Green Bay 代币时是否改变节奏', 'Green Bay 商场还差几枚代币。你会调慢速度专心找位置，还是不改设置，下一局只留心没看过的区域？',
         [('调慢，想一趟仔细看看各处', 'pace_flexible'), ('照原速，想继续用平常玩的节奏逛', 'p')], 'ASSISTS FINALS'),
    ]),
    ('成绩出来先看什么', '本地榜、关卡成绩和目标是不同的操作。', [
        ('本地机器人榜或战役挑战', 'Matterhorn 开场刚打了一把。你会先看本地榜上的机器人分数，还是看这次做完了哪项挑战？',
         [('看本地榜，想知道这一轮放在本地分数里怎样', 'management_status_review'), ('查挑战，想决定回头还补哪一项', 'f')], 'LOCAL OPEN'),
        ('Pike’s Canyon 首次完成或继续', '刚第一次打完派克峡谷，屏幕出了成绩。你更想再玩一轮和这次比，还是回战役地图接着走？',
         [('再来一轮，想看看能不能超过这个数', 't'), ('回战役地图，下一站更让我好奇', 'i')], 'MAPS OPEN'),
        ('Houston Mall 想先查哪一个数', 'Houston Mall 这一局没破目标分，但跑得比上回快。回到挑战页，你会先核时间还是分数？',
         [('核时间，想看看离计时目标还差多少', 'management_status_review'), ('核分数，想看看评分为啥没过线', 'r')], 'OPEN MAPS'),
    ]),
    ('打完战役后回哪里', '原战役和已解锁的附加战役提供不同目标。', [
        ('Matterhorn Arena 两个战役', 'Out For Blood 已解锁。你会在那个战役重回开场 Matterhorn，还是先补普通战役的五代币？',
         [('进新战役，想看看熟悉的场地变成什么样', 'i'), ('补原战役，想把遗漏的目标做完', 'f')], 'STORE EXTRA OPEN'),
        ('Out For Blood 的 Pike’s Canyon', 'Out For Blood 的派克峡谷同时有时间和分数目标。今晚只练一个，你先选哪个？',
         [('练时间，把注意力放在这一轮多久结束', 't'), ('练分数，想先知道之前低在哪儿', 'r')], 'EXTRA'),
        ('Out For Blood 版 Eiger 或正常决赛', 'Eiger 的高难版和普通战役最后一关都能进。你会开更熟的雪场试新目标，还是重回大赛决赛？',
         [('去雪场，想试熟地图上变了的目标', 'creative_edit_trial'), ('回决赛，喜欢最后一场的感觉', 'a')], 'EXTRA FINALS MAPS'),
    ]),
    ('看清赛场先从哪个菜单动手', '使用经过核实的显示设置，评价信息偏好。', [
        ('调视野或在场内熟地方', '在 Barbican 看不全身边的坡道。你想先试试更宽的视野，还是保持现在的画面，回去认一圈？',
         [('试视野，想屏幕里一次多看到一点', 'creative_edit_trial'), ('进场认一圈，想先把场地位置记住', 'navigation_information_review')], 'SCREEN QUARTER MAPS'),
        ('屏震或场地选择', '开始新一轮前，你觉得镜头的震动太抢注意力。你先降屏震试试，还是先去熟悉的开场赛场确认感觉？',
         [('降屏震，想尽快试到自己看得舒服的画面', 'pace_flexible'), ('进熟图，想比清楚变化到底从哪儿来', 'r')], 'SCREEN OPEN'),
        ('亮度预览或闪光选项', '商场关的亮处容易抢眼。只先看一个设置，你会开亮度预览，还是直接看屏幕闪光能否调淡？',
         [('看亮度，想先比一下整张画面', 'navigation_information_review'), ('调闪光，想先处理突然跳出来的效果', 'pace_flexible')], 'SCREEN OPEN FINALS'),
    ]),
    ('给配乐、提示和字幕留多少位置', '在官方配乐和已核实设置间选择。', [
        ('合成器配乐或界面提示', '你想在 Pike’s Canyon 再玩一轮，既喜欢合成器配乐，也想听清界面提示。先抬哪个音量？',
         [('抬音乐，想让那场比赛的气氛回来', 'a'), ('抬界面提示，想更容易注意分数变化', 'navigation_information_review')], 'AUDIO STORE OPEN'),
        ('字幕字号或高对比', 'Kara 的段落里，字幕盖在漫画风背景上有点难读。你会先加大字号，还是先开高对比字幕？',
         [('加大字号，想扫一眼就读完这行', 'pace_flexible'), ('开高对比，想试试让字和背景分开', 'creative_edit_trial')], 'AUDIO ART STORE'),
        ('重回雪场时先动音乐还是别的声音', '再进 Eiger 前，你会保留原音乐音量、稍降音效，还是先压低音乐听这一关的其他声音？',
         [('留音乐，雪场那些画面和旋律我会一起记住', 'a'), ('降音乐，想留意以前没听清的声音细节', 'navigation_information_review')], 'AUDIO STORE QUARTER MAPS'),
    ]),
    ('留在记忆里的是开场哪个片段', '从已玩的早期关卡回顾第一次印象。', [
        ('开场场馆或下一片峡谷', '打过开场 Matterhorn 和派克峡谷之后，你更记得首次进馆的感觉，还是下一站一下子换了地形？',
         [('首次进馆，解说和赛场一起出来时有印象', 'a'), ('换峡谷，发现这游戏还有很不一样的地方', 'i')], 'OPEN MAPS ART'),
        ('Civetta 景色或 Houston 计时', '一想起前几关，你脑里先出来的是 Civetta 山顶的样子，还是 Houston 第一次压过时间线？',
         [('山顶，场地看起来很特别', 'a'), ('商场计时，那次终于看见挑战打勾', 'f')], 'OPEN'),
        ('两个商场的区别', 'Houston 和 Green Bay 都打过。哪个回忆更鲜明，第一次进商场关，还是半决赛回到商场风格时？',
         [('Houston，第一次变化给我的印象更大', 'i'), ('Green Bay，后来已经懂得看懂这类场地', 'f')], 'OPEN FINALS'),
    ]),
    ('印象里的动作和分数', '回看自己的游戏体验，区分新鲜感和完成度。', [
        ('字典打开新做法或已有动作练稳', '翻技巧字典之后，你更记得第一次试出陌生动作，还是熟悉的动作终于有了想要的分数？',
         [('陌生动作，有一刻觉得这游戏还能玩出别的花样', 'creative_edit_trial'), ('熟悉动作，前几轮的变化终于看得出来', 't')], 'TRICK MAPS'),
        ('Barbican 凑项目的体验', '在 Barbican，你已经试过十种抓板和集齐代币。想重玩的话，哪一项更让你愿意多留一轮？',
         [('多种抓板，总有新的动作组合能自己试', 'creative_edit_trial'), ('代币，喜欢把整张场地慢慢走一遍', 'i')], 'QUARTER TRICK'),
        ('决赛自己记得哪项目标', 'Matterhorn 决赛里，你做过单次高分和代币目标。哪一种完成时更有感觉？',
         [('单次高分，之前一直想看到那个数字', 't'), ('集齐代币，终于知道每个角落都有些什么', 'i')], 'FINALS'),
    ]),
    ('看这个虚构赛事的哪一面', '从主角、美术、广播和分数 UI 还原体验。', [
        ('Kara 新人开场或漫画风竞技场', '回想 Kara Hassan 初次参赛，你更在意她作为新人会怎样，还是想看下一站画成什么样？',
         [('她后来怎样，想知道她会怎么走完赛事', 'a'), ('下一站长相，换地方时最有新鲜感', 'i')], 'ART STORE OPEN'),
        ('还记得赛事播报或成绩页面', '重温第一场，你记得更清楚的是场内的赛事播报，还是第一次看见自己的分数？',
         [('播报，听见它就有踏进虚构赛事的感觉', 'a'), ('分数，第一次知道游戏怎么评价一轮表现', 'management_status_review')], 'ART MAPS AUDIO'),
        ('Eiger 或 Barbican 的视觉记忆', '四分之一决赛里，最想再看的是 Eiger 的雪场轮廓，还是 Barbican 的几何场地？',
         [('Eiger，雪地的颜色和那局气氛一起记住了', 'a'), ('Barbican，想重看场地里一层层的结构', 'r')], 'QUARTER MAPS ART'),
    ]),
    ('哪种调整让你愿意回来玩', '结合已使用的设置、目标和本地重玩来回顾。', [
        ('练得明白或换图见新景', '你试过调低游戏速度，也用免挑战要求进过新关。哪个改动让你后来更愿意打开这游戏？',
         [('调速，我想接着把一个场地玩明白', 'p'), ('解锁新关，想继续看看场地还能有多不同', 'i')], 'ASSISTS LOCAL'),
        ('重新看本地榜或开附加战役', '你看过更新后的本地榜，也玩过 Out For Blood。下次重开，哪件事更有吸引力？',
         [('看本地榜，想知道自己的新分数到哪儿', 'management_status_review'), ('进附加战役，想再试熟地图的陌生目标', 'i')], 'LOCAL EXTRA'),
        ('调画面或留原来声音', '玩过降屏震和调低音乐的设置后，哪一项改变你更想留给下一次？',
         [('降屏震，想继续用看画面舒服的设置', 'pace_flexible'), ('降音乐，想把以前没留心的界面声音听清', 'navigation_information_review')], 'SCREEN AUDIO'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RDRPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'RDR_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='适用于本人玩过的 Windows 单人原版关卡、游戏设置及更新后的本地分数界面。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='rollerdromepc', title='酷极轮滑', game_ids=['steam-1294420'],
              scope='Windows Steam 原版单人战役，限关卡、可解锁本体挑战、已更新的本地成绩和游戏设置。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['商店显示官方简中名《酷极轮滑》和简中界面、音频、字幕。',
                               '按 2K 2025-09-03 最新支持说明写本地机器人榜；原版商店中的全球榜宣传属于旧版本。',
                               '只用虚构动作、软件画面和赛场目标，避免现实动作、武器用法和伤害。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='酷极轮滑 · Windows 单人原版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
