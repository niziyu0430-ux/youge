"""Original questions for the native PC release of 机械狂欢 (Machine Party)."""

from question_authoring import SIGNALS


STORE = 'https://store.steampowered.com/app/4108000/?l=schinese'
RECORDING = 'https://www.youtube.com/watch?v=JM1_vezdP2w'


def announcement(gid):
    return f'https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/{gid}'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'MACHPTY_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 官方简中商品页 · 机械狂欢',
           STORE, 'Mike Klubnika、GDeavid、Oro Interactive 的 Machine Party Windows/Linux 游戏，2026-07-30，简体中文界面。',
           '只用工业风派对本体的虚构任务、画面和菜单；排除同厂其他游戏和主机版。', 'official_store'),
    source('LOCAL', '正式 2.0 · PC 本地玩法和输入',
           announcement('1840944183774444'), '本地菜单有 Original、Custom、Arcade，支持两到四人；可用全手柄或一名键鼠玩家配其它手柄。',
           '不将主机版只能使用手柄的规则套到 PC。'),
    source('LOBBY', '正式 2.0 · 本地大厅、准备和简报',
           announcement('1840944183774444'), '本地输入昵称、选外观再准备；全部就绪后倒数，完赛可带着名称和外观回大厅，局间简报所有人可翻页。',
           '外观与昵称只指虚构形象。'),
    source('ARCADE', '正式 1.5 · 街机与 Original 对照',
           announcement('1839676055897684'), '街机由十项随机模拟和随机回合组成，去掉开场和结尾。',
           '不宣称有 PC 公共自动匹配，题面用自己朋友或本地大厅。'),
    source('SHUFFLE', '正式 2.1.1 · Playlist 随机顺序',
           announcement('1840944183777061'), 'Custom 的 Playlist 界面有 SHUFFLE，启用后随机排列已选模拟。',
           '不把随机顺序混同街机模式的随机内容。'),
    source('END', '开发者同场实录 · 局间和最终成绩',
           RECORDING+'&t=1732s', '录像 13:20 为局间，28:52 有胜负结果与结尾，原始模式表演有故事框架。',
           '只取结算和工业设施的虚构故事，不使用暴力结果。', 'firsthand'),
    source('INTRO', '正式 2.1.2 · 本地 Original 片头',
           announcement('1840944183779517'), '官方修复 Original Local 的开场动画，确认本地也有片头。',
           '提问只谈已看过的开场、时间和画面。'),
    source('ART', '发布商首发 · 工业合成音色、可选行头',
           'https://www.youtube.com/watch?v=MbcdgAZPSzA', '首发确认 Alex Peipman 创作工业风配乐，角色可选游戏行头。',
           '不引用视频中的危险小游戏或写角色武器。', 'publisher_press'),
    source('CUBE', '开发者同场 PC 实录 · Chisel Gauntlet',
           RECORDING+'&t=167s', '2:47 有立方体图案与游戏画面；2.0 本地补丁显示查看大屏会改变分屏布局。',
           '只采用方块轮廓、共享屏和游戏概念，不给伤害或实物加工方法。', 'firsthand'),
    source('FILTER', '开发者同场 PC 实录 · The Filter',
           RECORDING+'&t=1635s', '27:15 有虚构传送带上的相框和机械件分类；2.0 本地可分屏。',
           '只用游戏图形分类，不讲真实工业设施、危险动作或设备控制。', 'firsthand'),
    source('ARROWS', '开发者同场 PC 实录 · Wrong Way',
           RECORDING+'&t=331s', '5:31 有屏幕上的方向序列和游戏输入反馈。',
           '只问游戏提示、复玩和记录，不模仿场景中的危险部分。', 'firsthand'),
    source('BOXES', '开发者同场 PC 实录 · Forklift Certified',
           RECORDING+'&t=1515s', '25:15 有游戏方箱和回合成绩的可区分画面。',
           '只比较虚拟回合数据与画面，不提供司机、叉车或载荷操作。', 'firsthand'),
]


GROUPS = [
    ('这次选哪种派对赛', '用真实三入口和完整或短局取舍。', [
        ('本地 Original 或街机', '三人刚在本地大厅坐齐。今晚想看有片头的 Original，还是直接来一轮街机？',
         [('选 Original，想连进场和收尾一起看', 'a'), ('选街机，今天想直接开始小游戏', 'pace_flexible')], 'STORE LOCAL ARCADE INTRO'),
        ('认识立方体或随机一轮', '朋友第一次来。你会在 Custom 挑一关立方体，让大家认认玩法，还是直接开随机街机？',
         [('挑立方体，先用一关看懂界面', 'navigation_information_review'), ('开街机，大家一起碰新小游戏更有意思', 'i')], 'LOCAL SHUFFLE ARCADE CUBE'),
        ('已经有清单或按原版流程', 'Custom 里选好了喜欢的几项，Original 也能进去。只开一轮，你选哪种？',
         [('用清单，想把大家点过名的都玩上', 'y'), ('选 Original，想照游戏的完整顺序玩', 'a')], 'LOCAL SHUFFLE INTRO'),
    ]),
    ('开局要不要打乱清单', '自定义先选内容、顺序或单项复玩。', [
        ('同清单不同排序', 'Custom 的清单排好了。你会开 SHUFFLE，还是照自己排的先后来？',
         [('打乱，想看看游戏会先翻到哪项', 'i'), ('照清单，想从大家玩熟的一项开始', 'y')], 'SHUFFLE'),
        ('先选方向序列或先接传送带', '自定义可把 Wrong Way 和 The Filter 都加进去。你会先排屏幕箭头那场，还是先排传送带认图？',
         [('先排箭头，想用一项节奏明快的热起来', 'p'), ('先排传送带，想先看图形分类好不好辨认', 'r')], 'SHUFFLE ARROWS FILTER'),
        ('短清单或加回一项喜欢的游戏', '这份清单本来想只留到手熟的几项，朋友又想加方箱那关。你会加进去，还是保持短清单？',
         [('加进去，有人还想玩这一项就试一轮', 's'), ('保持短局，今晚想把时间留给上面几项', 'pace_flexible')], 'SHUFFLE BOXES'),
    ]),
    ('本地大厅开始前先做什么', '使用已发布的本地昵称、外观、准备和键鼠手柄。', [
        ('改昵称或从已有外观挑一套', '第二位朋友已经加入本地大厅。你会先给自己改个好认的昵称，还是先挑外观？',
         [('改昵称，想让同伴一眼认出谁是谁', 'y'), ('挑外观，想看看工业场景里什么颜色最有意思', 'creative_edit_trial')], 'LOBBY ART'),
        ('键鼠还是全手柄', '本地四个人都有位置，一人也能用键鼠。你会选自己熟的键鼠，还是跟大家一起用手柄？',
         [('我用键鼠，进到陌生关也能用熟悉的输入', 'p'), ('大家用手柄，想跟同伴一起用这一套', 's')], 'LOCAL'),
        ('准备倒数还是等人看清行头', '本地大厅大家快点齐准备了。一位朋友还想看看自己的行头，你会一起留一会儿，还是先把自己点成就绪？',
         [('等等朋友，想给大家时间把样子选好', 's'), ('先准备，自己好了就让界面显示出来', 'y')], 'LOBBY ART'),
    ]),
    ('屏幕简报现在要看多细', '按实际局间简报页及可互动的分屏。', [
        ('立方体上先看轮廓还是听朋友说', '轮到 Chisel Gauntlet，简报刚出现。你会先看游戏立方体的轮廓，还是和旁边的人确认各自看见什么？',
         [('先认图，自己看清了更容易接下一页', 'navigation_information_review'), ('先对一下，想听听朋友认出来的部分', 's')], 'LOBBY CUBE'),
        ('The Filter 简报图例或准备按钮', 'The Filter 还没开始，简报能翻。你会再看一眼图形，还是和队友准备开一轮？',
         [('翻回去，先把相框与零件的轮廓认出来', 'navigation_information_review'), ('准备开局，想在游戏画面里边看边认', 'creative_edit_trial')], 'LOBBY FILTER'),
        ('箭头关已看过或再留一页', 'Wrong Way 的指示页已经翻过一次。你会留一会儿等大家一起看明白，还是先用游戏里的准备标记？',
         [('留一会儿，想问队友还有哪页没看懂', 's'), ('先准备，轮到自己就把这一项表明', 'f')], 'ARROWS LOBBY'),
    ]),
    ('短小游戏复盘先看哪件事', '比较游戏画面、指示和得分，避免实际动作指导。', [
        ('传送带关先比图形或分数', '刚玩完 The Filter。你会先想哪类虚拟物件最难认，还是先看看这一局的成绩？',
         [('想物件，想弄清为什么会认错两种图形', 'r'), ('看成绩，想知道这一局大概到了哪儿', 'management_status_review')], 'FILTER END'),
        ('方箱成绩已出或换一关', '方箱那关刚结束，结果已出来。你更想在自定义里再来一轮，还是换成没玩的立方体？',
         [('再来，想跟刚才的成绩直接比一回', 't'), ('换关，想看看同组人换个题型怎样', 'i')], 'BOXES CUBE END SHUFFLE'),
        ('方向箭头刚过后留记录或看下一轮', '箭头那关过去了。你会记住自己最混乱的一段，还是先看下一轮轮到什么图？',
         [('留这段印象，下一回看到相同图就能想起来', 'game_recording'), ('先看下一轮，好奇这次会换成什么', 'i')], 'ARROWS END ARCADE'),
    ]),
    ('同屋分屏怎么一起看', '只在官方确认的 2.0 PC 本地布局里选择。', [
        ('立方体大屏或自己的区域', '本地立方体关看大屏时会换布局。你更想先看公共画面，还是多留意自己这块分屏？',
         [('看公共画面，想知道大家看的原图是哪一块', 'navigation_information_review'), ('看自己那块，想先认清自己那边的画面', 'p')], 'LOCAL CUBE'),
        ('The Filter 本地还是网上同图', '同一组朋友都能玩 The Filter。你会约同屋分屏，还是回到线上那种各看各的画面？',
         [('同屋，能看到旁边的朋友看到什么', 's'), ('线上，每个人想专注时有自己的画面', 'p')], 'LOCAL FILTER'),
        ('上一局回大厅保留名字或换外观', '本地一局结束，人物名字和装扮还留着。下一局你会照旧开，还是先看看能换的外观？',
         [('照旧，喜欢刚玩完能直接接下去', 'pace_flexible'), ('换外观，想给下一轮留一个新的样子', 'creative_edit_trial')], 'LOBBY ART'),
    ]),
    ('片头和音乐想怎么开始一轮', '游戏已有 Original 片头、工业音乐与人物造型。', [
        ('原版片头或街机直开', '有位朋友没看过本地 Original 片头。要先带他看一次，还是按约好的短时间开街机？',
         [('看片头，想让他从最初那个场景进来', 'a'), ('开街机，时间有限更想带他先玩几关', 'pace_flexible')], 'INTRO LOCAL ARCADE'),
        ('在大厅听配乐或先看简报', '工业配乐已经响起来，下一项也能看简报。你会先听一会儿，还是去看下一页写了什么？',
         [('听一会儿，原声让这间房一下有了气氛', 'a'), ('看简报，好奇下轮地图会换成什么', 'navigation_information_review')], 'ART LOBBY'),
        ('整组人选类似或者各自搭', '本地开局前人人都能选行头。你会跟朋友配一套好认的风格，还是和他们各挑各的？',
         [('配一套，想看大家站在一起是什么画面', 's'), ('各挑各的，想做个只有自己会选的样子', 'creative_edit_trial')], 'LOBBY ART'),
    ]),
    ('今天最后一轮给哪件事', '实际街机回合、清单和结尾之间安排剩下时间。', [
        ('结尾看完还是街机再开', 'Original 的结果刚出来。你会留到结尾画面播完，还是回大厅再开一小轮街机？',
         [('看完，想把这一整趟的故事留住', 'a'), ('开街机，还想多玩几个随机小游戏', 'i')], 'END INTRO ARCADE'),
        ('成就列表或自己编次序', '在本地玩过几局。最后一小会儿，你会去 Steam 看刚点亮的成就，还是在 Custom 整一份下次想玩的顺序？',
         [('看成就，想知道刚才记下的是什么', 'management_status_review'), ('排份清单，下次大家来时可以按想法接上', 'y')], 'STORE SHUFFLE'),
        ('少一个熟玩法或只回爱玩那关', '结束前朋友只想再开一次。你会加一项没排进去的游戏，还是留下大家最爱玩的那一项？',
         [('加新的，想看这轮能不能遇到点不同', 'i'), ('留最爱的，想让大家再按熟悉方式玩一次', 's')], 'SHUFFLE LOCAL'),
    ]),
    ('哪种游戏图形最能记起自己在玩', '回顾实际短小游戏的视觉体验。', [
        ('立方体和箭头哪个记得住', '立方体图案和 Wrong Way 的箭头你都玩过。现在想起来，哪一段最容易想起当时盯着什么？',
         [('立方体，记得自己把图案哪里认清了', 'r'), ('箭头，屏幕换起来的节奏特别鲜明', 'a')], 'CUBE ARROWS'),
        ('箱子计数或传送带图形', '你玩过方箱，也玩过 The Filter。哪一项更像你喜欢的短关？',
         [('方箱，想试试同一轮自己的计数能变多少', 't'), ('传送带，喜欢一眼能认出不一样的图形', 'navigation_information_review')], 'BOXES FILTER'),
        ('一类熟练或随机几类', '你有一晚反复玩自己熟的小游戏，也玩过街机的随机安排。哪晚最想回去再来一次？',
         [('反复玩那晚，看自己一项能做到多少挺有意思', 't'), ('随机那晚，每开一项都不知道会来什么', 'i')], 'ARCADE SHUFFLE'),
    ]),
    ('什么让你还记得一起玩的人', '回顾实际大厅设置和同屋合作。', [
        ('大家配了行头或换了画面', '本地时你们选过各自行头，也看过分屏。想到这一桌人，哪个画面更亲切？',
         [('选行头，想起来就知道谁会选什么', 's'), ('分屏，画面同时看到不同人的反应', 'a')], 'LOBBY LOCAL FILTER'),
        ('哪回更想继续约同一组', '你和同一组人试过固定自定义，也开过一次随机顺序。哪回更想约原班人马重来？',
         [('固定，有几项大家都能记得自己怎样玩', 's'), ('打乱，想看再碰到陌生顺序怎么接', 'i')], 'SHUFFLE LOCAL'),
        ('简报一起翻或结果出来一起看', '你们一起翻过简报，也看过同一局的最终成绩。现在更先想起哪一幕？',
         [('简报，几个人在开始前总会互相对一下', 's'), ('最终成绩，知道各个人这晚做到了哪儿', 'management_status_review')], 'LOBBY END'),
    ]),
    ('自己最常在界面留意什么', '回顾 PC 本地说明、已设置清单和圆满完成。', [
        ('街机十项或原版结果', '街机随机十项和 Original 结尾都玩过。哪种节目安排更贴你玩派对游戏的喜好？',
         [('街机，想一口气看到不同种的小游戏', 'i'), ('Original，喜欢看一整场到结果收住', 'f')], 'ARCADE END'),
        ('准备倒数或开了同一套外观', '本地大厅里等过准备倒数，结束也带着原造型回来过。你更记得哪件事？',
         [('准备倒数，知道所有人都准备好了的那刻', 's'), ('原造型，一回来就认得这还是刚才那一桌', 'a')], 'LOBBY ART'),
        ('留一轮简报或记录成就', '你在本地翻过小游戏简报，也点亮过 Steam 成就。哪种更会让你想再把一局完整玩过？',
         [('简报，喜欢先看明白一种新玩法', 'navigation_information_review'), ('成就，想给某次做过的事留个游戏记录', 'game_recording')], 'LOBBY STORE'),
    ]),
    ('游戏作为工业派对记得哪一面', '回顾实际风格、故事边界与首尾。', [
        ('机械声或角色的造型', '过几天想起游戏，先在脑子里响起来的是工业配乐，还是朋友挑的怪行头？',
         [('听见配乐，很快能想起整间设施的气氛', 'a'), ('想到行头，记得每个人都做成不一样', 'creative_edit_trial')], 'STORE ART LOBBY'),
        ('开场场景或结束显示', '你看过 Original 的片头和最后的结果画面。哪一段更容易让你想起这场派对？',
         [('片头，第一次被带进这套虚构设施', 'a'), ('最后，结果出来时才看见整晚玩到哪里', 'management_status_review')], 'INTRO END'),
        ('熟模拟音效或新清单页', '后来你重开过喜欢的模拟，也编过自己的清单。哪一种更像你认识《机械狂欢》的方式？',
         [('熟模拟，一听那些声音就能想起那关', 'a'), ('自己编，清单反映我最愿意约朋友玩什么', 'creative_edit_trial')], 'ART SHUFFLE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MACHPTYPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'MACHPTY_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='只回想本人已玩过的 PC Steam 正式本体虚构图形任务、模式、软件菜单和同伴场景。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='machinepartypc', title='机械狂欢', game_ids=['steam-4108000'],
              scope='Steam Windows/Linux 原生正式本体，官方 1.5 至 2.1.2 公开功能，限虚构分类、视觉任务、角色外观及本地、好友局界面。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 官方简中名《机械狂欢》，原名 Machine Party；开发者 Mike Klubnika 和 GDeavid，2026-07-30 正式版。',
                               '本地两到四人从 2.0 上线，原版、街机和自定义均可用；2.1.1 为清单乱序。PC 使用本体操作，不混主机端设置。',
                               '只采用布景、非暴力图形判别、人物装扮、音乐、简报与游戏结果，不描述武器、伤害机制或现实操作。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='机械狂欢 · Steam PC 正式版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
