"""Original Windows Steam questionnaire for Tomb Raider: Anniversary."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/8000/Tomb_Raider_Anniversary/?l=schinese'
MANUAL = 'https://cdn.akamai.steamstatic.com/steam/apps/8000/manuals/manual_en.pdf?t=1699905226'
PUZZLES = 'https://www.tombraider.com/news/video-games/top-5-tomb-raider-anniversary-puzzles'
MOMENTS = 'https://www.tombraider.com/news/video-games/top-5-moments-from-tomb-raider-anniversary'
BASE = 'https://tombraiders.net/stella/walks/TRAwalk'
PLAY = 'https://www.youtube.com/watch?v=V9Zr4X91KIQ'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'TRA2007_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · Tomb Raider: Anniversary Windows', STEAM,
           '独立 Windows 本体，2007 年推出，由 Crystal Dynamics 用增强版 Legend 引擎重新制作；Steam 英文标题、简中玩家评论已超过 50。',
           '只指 8000 的周年作，排除 1996 初作、2024 I–III 重制合集、Legend 本体与后来的重制。', 'official_store'),
    source('CN', '北京娱乐通 2007 发行公告转刊 · 古墓丽影：周年纪念',
           'https://www.gamersky.com/news/200707/68360.shtml',
           '大陆当年的版名为“古墓丽影：周年纪念”，Steam 中文用户也称“十周年纪念版”。',
           '大陆发行中文盘的语言不能视作 Steam 自带。', 'publisher_press'),
    source('PERU', 'Crystal Dynamics 本体页 · 秘鲁瀑布齿轮',
           'https://www.tombraider.com/products/games/tomb-raider-anniversary',
           '官方画面展示秘鲁瀑布与齿轮；同站官方回顾另确认失落山谷的霸王龙。',
           '只问本作的室内机关、可玩区和可见景观；不问真实洞穴或机械步骤。', 'official_product'),
    source('MANOR', 'PC 流程与原版截图 · 克劳馥庄园', f'{BASE}/croftmanor.html',
           '庄园独立入口，已有迷宫图和树篱、日晷、书房、可逐步开放的音乐室以及获得本作遗物后的陈列室。',
           'Windows 流程和主菜单；排除其他年代庄园的布局、主机收集项和场外提示指引。', 'firsthand'),
    source('GYM', 'Crystal Dynamics · 周年纪念版庄园健身房',
           'https://www.tombraider.com/news/video-games/wisdom-wednesday-tomb-raider-legend-and-anniversary-gyms',
           '周年纪念版能在庄园用按钮改变障碍设施布局；游泳池需要在游戏中注水；健身房可练平台移动。',
           '仅用游戏平台体验，区分 Legend 健身房。', 'official_product'),
    source('MENU', 'Windows 原版手册 · 重玩、计时、手动抓握', f'{MANUAL}#page=10',
           '主菜单有重玩通关章节、限时挑战、庄园及评论标记；同册第 11 页确认 Manual Grab、章节统计、存档和回到检查点。',
           '只用 Windows PC 本体已有菜单和存档；不会把补丁或修改器当作功能。', 'official_support'),
    source('COLLECT', 'Windows 原版手册 · 收藏与奖励', f'{MANUAL}#page=11',
           '本体 Rewards 包含插画、遗物、服装、音乐和影片；暂停可见关卡时间、文物与遗物数量。',
           '按本人已经收入或解锁的内容回答；章节时间统计与 Time Trial 入口区分。', 'official_support'),
    source('COMMENT', '周年纪念版制作人音轨实录 · 庄园和秘鲁',
           'https://www.youtube.com/watch?v=52ZqfkkJgIo',
           '关卡过关后可通过选项显示制作人讲解标记，Toby Gard 与 Jason Botta 的音轨包括秘鲁、希腊与庄园。',
           '评论来源是本体内置内容，零售版对照，不要求看外部视频。', 'firsthand'),
    source('GREECE', 'PC 流程 · 圣弗朗西斯的高厅与四把钥匙', f'{BASE}/05stfrancis.html',
           '周年版 St. Francis Folly 的中庭有墙跑吊环和四座独立房间，名为 Hephaestus、Atlas、Damocles、Poseidon。',
           '名称以 PC 本作实录核准，保留房间可辨认特征，不给固定解法。', 'firsthand'),
    source('PUZZLES', 'Crystal Dynamics · 波塞冬房、珀尔修斯星图与影像迷题', PUZZLES,
           '波塞冬房可改变水位并使用木筏；圣弗朗西斯门厅有光点壁画；司祭圣殿有方尖碑、光路和圣甲虫机关；失落之岛有模仿劳拉的分身。',
           '以独立 2007 版的虚构机关和体验为准，不写解谜完整步骤或现实机关。', 'official_product'),
    source('EGYPT', 'PC 实录 · 卡蒙神庙和埃及方尖碑', f'{BASE}/09khamoon.html',
           '卡蒙神庙有水池、狮身人面像和用图案对照的柱子；圣殿另有两侧的蓄水方尖碑与 Scion 幻象。',
           '不使用 Wii 独占小游戏，题中光路或水位均为虚构谜题。', 'firsthand'),
    source('SCION', 'PC 实录 · 圣殿两侧、幻象与娜特拉', f'{BASE}/11sanctuary.html',
           '圣殿内的水、四个机关和升起的方尖碑；三块 Scion 合拢出现亚特兰蒂斯旧事，披露娜特拉身份。',
           '使用确有其事的第 11 关过场；不把幻象当成另一个可操作关卡。', 'firsthand'),
    source('MOMENTS', 'Crystal Dynamics 官方回顾 · 米达斯、半人马、娜特拉', MOMENTS,
           '米达斯手可让铅条变化；蒂霍坎墓有两座半人马守卫及皮埃尔；终关娜特拉在金字塔场景出现。',
           '仅用定格画面、变化和剧情回想，不写伤害、武器或现实技巧。', 'official_product'),
    source('RUN', '正式流程影像 · 关卡与收藏', PLAY,
           '实录分章包括山地洞穴虎鲸瓶、失落山谷、米达斯、埃及、废矿和大金字塔；04:40:42 起庄园，含迷宫图与抓钩。',
           '只参考与 Windows 本体共同关卡、正式模型和物品；使用者在本人已玩范围选答。', 'firsthand'),
]


GROUPS = [
    ('庄园门口先去哪里', '三个确有其事的庄园位置和当前可用物件。', [
        ('书房与迷宫', '回到克劳馥庄园。你想先翻书房，还是出去走一趟树篱迷宫？',
         [('去书房，想看看哪处会给下一步的线索', 'navigation_information_review'), ('去迷宫，想先凭自己的印象走一遍', 'i')], 'MANOR RUN'),
        ('庄园泳池与健身房', '庄园的池子已经注满水。你先游一圈，还是去健身房练横杆？',
         [('先游一圈，想看看终于注满水时多出什么地方', 'i'), ('练横杆，想把刚才老接不住的两下接上', 't')], 'MANOR GYM'),
        ('音乐室与陈列室', '音乐室已开，主线也带回了遗物。回庄园时你先去哪间？',
         [('去音乐室，想把上次只听到一点的曲子放完', 'f'), ('去陈列室，想看看新的遗物摆上了没有', 'game_recording')], 'MANOR COLLECT'),
    ]),
    ('秘鲁要继续还是停一会', '瀑布、洞穴遗物和山谷给出真正不同的探索目标。', [
        ('瀑布先看全景或靠近齿轮', '到了秘鲁瀑布。你先拉开镜头看上下几层，还是走近齿轮看一个细节？',
         [('看全景，想先知道这些平台和瀑布怎么连', 'navigation_information_review'), ('走近看，想从手边第一件机关试起', 'creative_edit_trial')], 'PERU MENU'),
        ('山地洞穴重玩和存档', '秘鲁山地洞穴漏了虎鲸瓶。你先重玩补上，还是从主线检查点继续？',
         [('先重玩，想把前面一直空着的一项收回来', 'f'), ('继续主线，想知道眼下这段接着会去哪里', 'i')], 'RUN MENU COLLECT'),
        ('落在旧路或先看山谷伸到哪', '到了失落山谷。前面能看见开阔地，你会先进去，还是把来路的岔口看一眼？',
         [('先进去，想看看从窄路走出去第一眼能见到什么', 'i'), ('先看岔口，想知道后面要回去时该走哪边', 'y')], 'PERU RUN'),
    ]),
    ('圣弗朗西斯的几扇门', '用不同房间机制和入口大厅做选择。', [
        ('波塞冬水池或阿特拉斯房', '波塞冬和阿特拉斯的门都开了。你先去看水位机关，还是先去找石球？',
         [('看水位，想慢慢看木筏在不同高度的样子', 'navigation_information_review'), ('去找石球，想先试那种一下就有反馈的机关', 'i')], 'GREECE PUZZLES'),
        ('珀尔修斯壁画或改看大厅', '看到珀尔修斯壁画上一排光点。你会先留在画前比线索，还是去找另一处图案？',
         [('留在画前，想先把看得出的几个光点认出来', 'navigation_information_review'), ('去找图案，想把路上另一处线索一起带回来', 'i')], 'PUZZLES GREECE'),
        ('已经找到两把钥匙', '圣弗朗西斯还差两把钥匙。你想沿路补完，还是先重走中庭记一下门的位置？',
         [('接着补，想趁顺手把已经开始的事做完', 'f'), ('重走中庭，想把门的位置和楼层连起来', 'y')], 'GREECE'),
    ]),
    ('埃及机关先从哪一侧看', '用柱画、圣殿的方尖碑和清水路线做取舍。', [
        ('对照卡蒙柱子的图', '卡蒙神庙遇到一排带图的柱子。你先看完几个小房间的线索，还是先转一根看变化？',
         [('先看线索，想知道哪幅图能对到哪根柱子', 'navigation_information_review'), ('先转一根，看看它变化之后哪处更明显', 'creative_edit_trial')], 'EGYPT'),
        ('先下水确认方尖碑或去上面环视', 'Scion 圣殿的方尖碑立在水里。你先游过去看近处，还是留在上面看看整个空间？',
         [('游过去，想早点知道下面几块能不能绕过去', 'i'), ('留上面，想记住方尖碑和光路各在什么位置', 'y')], 'PUZZLES SCION'),
        ('顺左侧走或先去另一边', '圣殿的狮身人面像两旁都能走。你会先把一侧的机关走完，还是两边各看一眼？',
         [('走完一侧，想先把一个房间弄明白', 'f'), ('两边都看，想知道它们到底是相同还是不同', 'navigation_information_review')], 'PUZZLES SCION'),
    ]),
    ('这一段怎么练过去', '比较实际抓握、重开与计时开关，把练习放在游戏里。', [
        ('中庭抓钩或庄园先练一轮', '在希腊中庭的吊环那里总没接上。你想在这儿再试，还是晚点回庄园练？',
         [('再试中庭，想弄清真卡住的是哪一下', 't'), ('回庄园，想先在熟地方把跳跃和转镜头接顺', 'y')], 'GREECE MANOR GYM'),
        ('试手动抓握或按原设置', '重玩一关熟悉的秘鲁跳台。你会试手动抓握，还是保留一路用惯的设置？',
         [('试手动，想看看自己主动抓的时候手感差多少', 'creative_edit_trial'), ('留原设置，想先看熟路线现在能走多稳', 't')], 'MENU PERU'),
        ('正篇走一遍或开计时', '刚通关的圣弗朗西斯已经能计时。你下一遍直接开 Time Trial，还是平常走一次？',
         [('直接计时，想知道刚熟的路线能接到什么程度', 't'), ('平常走一次，想看看刚才专注过关漏看了什么', 'i')], 'MENU GREECE'),
    ]),
    ('玩到失落之岛之后', '用废矿、金字塔和分身房可辨认的事实决定下一步。', [
        ('废矿接着找路或先查奖励', '进了娜特拉的废矿。准备先沿矿道走一段，还是暂停看看这关的收藏统计？',
         [('走一段，想知道矿道的空间会怎么变', 'i'), ('看统计，想在走过去前知道还剩几项', 'management_status_review')], 'RUN MENU COLLECT'),
        ('分身一幕先走两步或看全房间', '金字塔里的分身跟着你动。你会先走两步看它怎么跟，还是先转镜头看整间屋子？',
         [('先走动，想看看同一个动作在另一边是什么样', 'creative_edit_trial'), ('先看屋子，想把两个站位和房间形状看清', 'navigation_information_review')], 'PUZZLES RUN'),
        ('最后一关或重看圣殿幻象', '最后一关开了，但埃及圣殿的幻象还想看一次。今晚先去哪个？',
         [('进最后一关，想知道娜特拉这条线怎样收尾', 'f'), ('回看幻象，想弄清三块 Scion 合上后说了什么', 'a')], 'SCION MOMENTS MENU COLLECT'),
    ]),
    ('奖励菜单先看什么', '让关卡统计、实体遗物和角色插画出现在确切菜单。', [
        ('遗物界面或庄园陈列', '刚带回一件遗物。你会先在奖励里细看，还是回庄园找它放在哪？',
         [('在奖励里看，想知道那件小东西的样子和说明', 'navigation_information_review'), ('回庄园找，想看它和以前的东西放一起是什么样', 'a')], 'COLLECT MANOR'),
        ('先看关卡统计或继续找下一个', '米达斯宫殿刚过一段。你先打开统计认一下进度，还是先把宫殿再走深一点？',
         [('看统计，想知道目前是遗物还是文物漏得更多', 'management_status_review'), ('走深一点，想先看看宫殿还会出现什么房间', 'i')], 'MOMENTS MENU COLLECT'),
        ('服装或插画', '领奖后多了一套服装，也开了新插画。你想先看哪一项？',
         [('先看服装，想知道角色换了这套会是什么样', 'creative_edit_trial'), ('先看插画，想留意以前在关里看不清的地方', 'a')], 'COLLECT'),
    ]),
    ('重玩时要听还是自己看', '以版本内置的制作人标记、画面提示和音量设置为准。', [
        ('瀑布听制作人或保留自然声', '秘鲁的讲解标记开了。重玩瀑布时，你会去听一段，还是留着现在的现场声音继续走？',
         [('去听，想知道制作人为什么把瀑布做成这样', 'navigation_information_review'), ('继续走，还想自己听近处的水声和脚步', 'a')], 'COMMENT MENU PERU'),
        ('希腊中庭带提示或靠熟悉路线', '又进圣弗朗西斯大厅。你会开提示图标走一遍，还是照原先的画面找路？',
         [('开提示，想看游戏在什么情况会给提示', 'navigation_information_review'), ('照原样，想看自己已经熟到不用提醒没有', 't')], 'MENU GREECE'),
        ('大厅多留听原声或去音乐室', '回庄园后，想听一段已经解锁的音乐。你去音乐室放，还是在奖励菜单直接听？',
         [('去音乐室，喜欢跟着劳拉进房间再听', 'a'), ('直接听，今天只想把喜欢的那首完整听一遍', 'pace_flexible')], 'MANOR COLLECT MENU'),
    ]),
    ('哪处机关最容易想到', '回想确有其事的影像、设计细节与空间。', [
        ('齿轮与水位的变化', '说到周年版的机关，你先想到秘鲁瀑布旁的齿轮，还是波塞冬房的水位？',
         [('瀑布齿轮，脑子里先浮出水流和石头的样子', 'a'), ('波塞冬房，记得看懂浮筏怎么随水位走那一下', 'navigation_information_review')], 'PERU PUZZLES'),
        ('变成金色或拼出光线', '米达斯的金手和埃及方尖碑的光线，哪个画面让你记得更牢？',
         [('金手，记得同样一个姿势突然改变了整个东西', 'i'), ('方尖碑的光线，喜欢看到几处终于接到一起', 'a')], 'PUZZLES MOMENTS'),
        ('分身或大金字塔', '回想失落之岛，先想起的是分身学劳拉动作的一刻，还是进入金字塔时看到的空间？',
         [('分身，喜欢处在熟悉操作里突然被画面反过来提醒', 'i'), ('金字塔，记得换一个角度又能看到原来没看到的高处', 'a')], 'PUZZLES RUN'),
    ]),
    ('故事路上最在意什么', '用主角与娜特拉、皮埃尔和亚特兰蒂斯幻象回顾剧情。', [
        ('三块 Scion 合起或娜特拉现身', '埃及那段过场，你最记得三块 Scion 合拢，还是劳拉看到娜特拉现身？',
         [('Scion 合拢，记得新线索突然把前面的地方串起来', 'game_recording'), ('娜特拉现身，想起那时才明白她为什么出现', 'a')], 'SCION'),
        ('蒂霍坎墓里人物或守卫', '蒂霍坎墓里，先记起来的是皮埃尔出现，还是两座半人马守卫动起来？',
         [('皮埃尔，记得他让刚取得的东西又有了变数', 'a'), ('守卫，那一刻的场景变化比台词难忘', 'i')], 'MOMENTS'),
        ('失落山谷或终关', '霸王龙跑进山谷和娜特拉出现在最后一关，你会挑哪一幕讲给朋友？',
         [('霸王龙，记得当时先被山谷的变化吓了一下', 'a'), ('娜特拉，那时终于能把埃及后的一连串事接起来', 'f')], 'PERU MOMENTS SCION'),
    ]),
    ('庄园哪一面比较留得住', '只回顾本作庄园室内外差别和实际行为。', [
        ('树篱或读书房', '庄园走熟以后，你先想起树篱间转来转去，还是书房里找线索的安静？',
         [('树篱，喜欢后来已经能认出刚走的是哪一条', 'i'), ('书房，记得能停一会儿看场景里有什么', 'a')], 'MANOR'),
        ('健身房的成就或遗物归位', '同一个庄园里，练顺健身房一段和看到遗物归到陈列室，哪个更值得你记下？',
         [('练顺那段，记得是从哪一下开始接得稳了', 't'), ('遗物归位，喜欢看到主线发现能在家里留下来', 'game_recording')], 'GYM MANOR'),
        ('庄园音乐或开发来历', '想起周年版庄园，你会先记得音乐室里放过的曲子，还是制作人说起树篱迷宫的来历？',
         [('音乐，一放开头就想得起那间房的样子', 'a'), ('迷宫来历，后来重新走那一段时我会多想一层', 'navigation_information_review')], 'COMMENT MANOR'),
    ]),
    ('回去还有什么想完成', '比较已经通关的计时、收藏重玩或画面选择。', [
        ('自己的计时或少了一件藏物', '通关后还有个计时成绩想改，也有一件遗物没找着。哪件更会让你重新开游戏？',
         [('计时，想看看熟路不用停的时候能快多少', 't'), ('遗物，想把当初路过时没认出来的东西找着', 'f')], 'MENU COLLECT'),
        ('再次听评论或不看标记再走', '秘鲁已经听过一轮制作人讲解。以后重玩，你还会开讲解，还是按上次去过的路自己走？',
         [('开讲解，喜欢边走边想当时怎么设计的', 'navigation_information_review'), ('自己走，最想重看画面里变化的地方', 'a')], 'COMMENT MENU PERU'),
        ('大金字塔和早期瀑布', '如果久没开这作，你比较愿意回大金字塔，还是从秘鲁瀑布附近重新走？',
         [('回金字塔，想重新把最费心的一段走顺', 't'), ('回瀑布，喜欢重新见到刚开始时的空间和声音', 'a')], 'RUN PERU'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TRA2007PC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'TRA2007_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 2007 周年纪念版 Steam 本体已经玩过的章节和功能作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='tombraideranniversarypc', title='古墓丽影：周年纪念（Tomb Raider: Anniversary）',
              game_ids=['steam-8000'],
              scope='2007 独立 Windows Steam 周年纪念版：克劳馥庄园、秘鲁、希腊、埃及、失落之岛、评论及重玩。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['中文采用当年大陆发行名“古墓丽影：周年纪念”，常搜词“古墓丽影十周年纪念版”。Steam 本体不列简体中文。',
                               '锁定 2007 用 Legend 引擎全新制作的独立版本，排除初代与后来的合集或重制。使用本体可玩菜单。',
                               '题目只写游戏机关、画面、剧情和路线体验，不给现实动作或机关操作步骤。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='古墓丽影：周年纪念 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
