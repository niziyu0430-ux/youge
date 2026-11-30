"""WARNO base-game choices using only its menus and fictional scenario systems."""

from question_authoring import SIGNALS, pack


PREFIX = 'WAR1611600'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Eugen Systems：Steam 本体简体中文页面',
              'https://store.steampowered.com/app/1611600/WARNO/?l=schinese', 'developer',
              ['《预先号令》、军械库模型与数据', '战斗群、单人教学、遭遇战、将军模式和地图编辑器'],
              '仅用本体及免费基础功能，语言以游戏可切换的简体中文为准。'),
    reference('BUILD', 'SteamDB：Windows 本体公开构建 26779245',
              'https://steamdb.info/app/1611600/depots/', 'store_build_history',
              ['Steam App 1611600 正式 public build 26779245，2026-11-19'], '与兼容、测试分支分开记录。'),
    reference('PATCH', 'Eugen Systems：v212400 修订公告',
              'https://steamcommunity.com/app/1611600/allnews/?l=english&snr=2___', 'developer',
              ['2026-11-18 热修公告及随后公开构建'], '只用于当前版本；付费扩展内容不参与题包。'),
    reference('ARMORY', 'Eugen Systems：重制游戏内军械库',
              'https://store.steampowered.com/news/app/1611600/view/514077842005295254', 'developer',
              ['改版后的游戏内军械库列表、详情面板和筛选'], '使用菜单与模型预览，不比较真实装备效能。'),
    reference('DECK', 'Eugen Systems：v183203 的战斗群新版筛选',
              'https://store.steampowered.com/news/posts/?appids=1611600&enddate=1772092668&feed=steam_community_announcements',
              'developer', ['重做战斗群选择界面，加入筛选项', '地图 Factory Duel 的免费版本'],
              '只用本体卡组菜单和免费地图。'),
    reference('MENU', '玩家原版 PC 菜单实测：军械库、卡组与回看',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=2727549821', 'firsthand_gameplay',
              ['卡组自动填充、命名保存、卡槽和激活点', '设置初始资源、收入倍率、结算分数和 AI 难度',
               '虚拟地图简报、回放的中立和玩家视角'],
              '仅使用游戏菜单截图与交互；当前界面按开发者更新复核。'),
    reference('DEMO', '玩家正式版实录：军械库与卡组创建',
              'https://www.youtube.com/watch?v=8rLBaNmUu58', 'firsthand_gameplay',
              ['07:12 军械库；09:38 战斗群编辑'], '只取本体界面，略过实战或推荐卡表。'),
    reference('SETUP', '玩家 2026 年实测：遭遇战的同局参数',
              'https://steamcommunity.com/app/1611600/discussions/0/760682265019828628/', 'firsthand_gameplay',
              ['当前版本仍可选初始资源、收入倍率、分数和时间限制'], '不采用具体数值或对 AI 的主观评判。'),
    reference('MODE', 'Eugen Systems：免费 Kreide 地图及两种计分模式',
              'https://store.steampowered.com/news/posts/?appids=1611600&enddate=1738833478&feed=steam_community_announcements',
              'developer', ['Kreide 有多种地图大小及 Conquest、Destruction'],
              '只在游戏模式菜单说两种计分规则，不涉及对局打法。'),
    reference('AG', 'Eugen Systems：将军模式 Bruderkrieg 与原始战役',
              'https://store.steampowered.com/news/app/1611600/view/3664291872799881958', 'developer',
              ['Bruderkrieg 开场简报、战役双方可选、按回合推进'], '只取游戏内简报和选择。'),
    reference('CAMPAIGNS', 'Eugen Systems：正式版发布的其余四个本体将军战役',
              'https://store.steampowered.com/news/posts/?appids=1611600&enddate=1716449129&feed=steam_community_announcements',
              'developer', ['Fulda Gap、Airborne Assault、The Left Hook、Highway 66 为本体内容'],
              '不使用付费战役。'),
    reference('AGVIDEO', 'Eugen Systems 录屏：将军模式的四项教学',
              'https://www.youtube.com/watch?v=7USw9T9TM1k', 'developer',
              ['将军模式有分开的教学回合单元和说明'], '不涉及实际作战流程。'),
    reference('RESOLVE', '玩家教程实录：将军模式的回合菜单',
              'https://www.youtube.com/watch?v=Tkdf654qPmo', 'firsthand_gameplay',
              ['02:48 演示自动结算与亲自进入对局两个按钮'], '只取两个选择，不取任何对局动作。'),
    reference('OPS', 'Eugen Systems：本体剧本行动与简报',
              'https://steamcommunity.com/games/1611600/announcements/detail/3730713625503996079', 'developer',
              ['Black Horse’s Last Stand、Red Juggernaut 与 Backhand Blow', '本体行动单局剧本，与回合战役区别'],
              '仅用片名、菜单、叙事视角和简介。'),
    reference('BRIEF', 'Eugen 原始画面：行动简介、难度和选择按钮',
              'https://playcraft.space/gallery/warno/operations-list-backhand-blow/', 'game_interface_recording',
              ['Backhand Blow 右侧有简介、Rookie／Trained／Elite 和选择入口'],
              '以发行商原始屏幕录制作为界面材料。'),
    reference('REPLAY', '玩家正式版实录：本地回看入口和界面',
              'https://www.youtube.com/watch?v=C7Ue7a6u8iE', 'firsthand_gameplay',
              ['本体回放列表、加载与播放控制'], '回放与当前游戏构建须兼容；不涉及复盘战术。'),
    reference('EDITOR', 'Eugen Systems：地图编辑器可创建和导出游戏地图',
              'https://steamdb.info/patchnotes/16036979/', 'developer',
              ['发行商说明可从已有地图创建情境，也可新建地图', '游戏内编辑器和美术资源'],
              '使用同步收录的官方公告，不依赖付费地图包。'),
    reference('EDITPLAY', '玩家正式版地图编辑器实录：地图、情境与预览',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=3352892580', 'firsthand_gameplay',
              ['地形、景物、列表预览图、情境参数和初始镜头'], '只取虚拟地图美术和菜单布局。'),
]


SLOTS = [
    ('军械库的第一眼', '区分从模型、分组或详情认识游戏内条目。', [
        ('军械库里点到一张陌生卡，右边能放大模型，也能切详情。你第一眼会看哪边？',
         'STEAM ARMORY DEMO', [('先转一圈模型，记住它和别的卡长得哪里不一样', 'a'), ('先点详情，看看这个条目在游戏里怎么写', 'p')]),
        ('军械库列表很长。你只想看看本体里的候选卡，会怎么缩小范围？',
         'ARMORY STEAM MENU', [('先开筛选，只翻眼下关心的那一类', 'y'), ('先沿名单多翻几页，看看有没见过的模型', 'w')]),
        ('本体军械库里，两个条目画面很像。回到列表前，你想怎样记住它们？',
         'ARMORY STEAM DEMO', [('来回看模型，记住一眼能认出的地方', 'a'), ('切去对比栏，看两张卡片文字有何不同', 'f')]),
    ]),
    ('从空白战斗群开始', '区分使用预设、先搭自己的结构和试另一张卡组。', [
        ('选定一个本体战斗群，编辑页还是空的。你先点自动填充，还是从空表一张张加？',
         'DECK MENU DEMO', [('让游戏先填，改几张就能去试', 'q'), ('从空表开始，按自己思路排每一栏', 'b')]),
        ('自动填充出来的战斗群已经能存。你时间只够先做一件，会怎么用这份卡组？',
         'MENU DEMO DECK', [('起名字、保存，马上进遭遇战试一局', 'q'), ('先停在编辑页，对照点数改一栏再存', 'f')]),
        ('遭遇战开始前还能换战斗群，列表里有官方预设，也有你存的一套。你这次用哪个？',
         'DECK MENU', [('用官方预设，熟悉它怎么分配每一栏', 'h'), ('用自己存的那套，试改过的几个槽位', 'i')]),
    ]),
    ('卡组最后几个激活点', '区分把预算集中在一栏、填多个分类和暂存调整。', [
        ('战斗群还剩几个激活点，够填一个较贵的槽，也够填几个便宜槽。你怎么分？',
         'MENU DECK DEMO', [('补那个一直想留的贵槽', 'b'), ('分给几个栏，把空白处多补几格', 'y')]),
        ('你想塞一张新卡，点数超了。愿意先撤一张旧卡给它腾位置，还是先保持现在这版？',
         'MENU DECK', [('撤旧卡，改出一版试试', 'i'), ('保留这版，等下局试过再换', 't')]),
        ('手上两套战斗群都能用，筛选里还能继续建。今天想调激活点，你会从哪套下手？',
         'MENU DECK DEMO', [('改常用的战斗群，比较改前改后', 'f'), ('另建一套，从不同的卡槽成本开始', 'b')]),
    ]),
    ('遭遇战的点数设置', '区分开局资源、每分钟点数和整局长度。', [
        ('遭遇战还是同一张图。开局资源和收入倍率都能改，这次只改一项，你想先动哪个？',
         'MENU SETUP', [('改开局资源，看初始点数变化有何体验', 'i'), ('改收入倍率，体验整局资源进账速度', 'y')]),
        ('单人遭遇战里，分数上限和时间上限都可设。今晚玩得短一点，你准备先调哪项？',
         'MENU SETUP', [('调低分数上限，到了目标分就收', 'q'), ('设个较短的时间上限，让时钟来收尾', 'y')]),
        ('试完一局，开局简报里的资源数字你想再观察一次。下一场，你会改参数还是先留着？',
         'MENU SETUP', [('保留原参数，好把两次放在一起对比', 'f'), ('换一个初始资源档，看看游戏开头的变化', 'i')]),
    ]),
    ('遭遇战地图与计分选项', '区分规则差异、随机探索和调整自己习惯的对手。', [
        ('Kreide 的遭遇战菜单里，征服和毁灭都能选。同一张图玩过以后，你会想先点哪种计分？',
         'MODE STEAM MENU', [('开征服，想再看目标区怎么进比分', 'y'), ('开毁灭，想看看另一套分是怎么累起来的', 'i')]),
        ('单人遭遇战地图页可以点具体图，也能选随机。卡组已经选好了，你接下来怎么开？',
         'MENU SETUP', [('点上次那张图，熟悉地图后比较卡组', 'f'), ('选随机，等加载后看会遇到什么', 'w')]),
        ('同一个卡组在原难度玩顺手了。下一局只改一项，你会换地图还是调 AI 难度？',
         'MENU SETUP', [('换地图，先看看新地图的界面和尺寸', 'w'), ('保留地图，把 AI 难度调一档再试', 't')]),
    ]),
    ('单场行动的简介', '区分阅读剧本背景、同一剧本调难度和选择下一段体验。', [
        ('行动列表里的 Black Horse 和 Red Juggernaut 都能玩。今晚只开一关，你点哪个？',
         'OPS BRIEF', [('选 Black Horse，从剧情较早的一关进', 's'), ('选 Red Juggernaut，先看另一侧视角', 'i')]),
        ('Backhand Blow 的简介已经读过了，右边难度有 Rookie 和 Trained。再开一次，你会怎么选？',
         'OPS BRIEF', [('选 Rookie，留时间慢慢看剧本事件', 's'), ('选 Trained，换个档再试同一关', 't')]),
        ('玩完一场单局行动，主菜单还有将军模式。你手上的时间只够先开一个入口，你选哪边？',
         'OPS AG CAMPAIGNS', [('再开一场行动，今天看完一个独立剧本', 'q'), ('开将军模式，想从战役开场玩起', 's')]),
    ]),
    ('将军模式里跳出选择', '区分读虚构战役、不间断推回合和自己进入一段对局。', [
        ('你打开本体将军模式。Bruderkrieg 的简报能看，教学也还没做过。你先开哪一个？',
         'AG AGVIDEO', [('看简报，先知道这段架空战役从何开始', 's'), ('先做教学，把回合界面的选项认全', 'q')]),
        ('将军模式弹出选择，可以自动结算，也可以亲自进入实时对局。你这回会点哪个？',
         'AG RESOLVE MENU', [('自动结算，先看下一回合会出现什么', 's'), ('亲自进去，想看看这个游戏场景的变化', 'i')]),
        ('Bruderkrieg 已经从一侧通关了。今晚能换一侧重开，也能新开 Highway 66。你选哪条？',
         'AG CAMPAIGNS', [('换一侧重开，看熟悉的战役怎么换视角', 'r'), ('去开 Highway 66，想看第一次没见过的简报', 'w')]),
    ]),
    ('编辑器中的地图和场景', '区分增添原创景物、修改现有场景和先查看画面。', [
        ('打开 WARNO 地图编辑器，你能套用一张本体地图，也能开新地形。今晚想先做哪种？',
         'EDITOR EDITPLAY STEAM', [('用一张现成图，先动自己熟悉的情境设置', 'y'), ('开新地形，自己放几片林子和屋子', 'a')]),
        ('在编辑器里，地形和布景已经摆好。你先做列表预览图，还是把情境的开场镜头调一下？',
         'EDITOR EDITPLAY', [('先做预览图，让地图列表看得清楚', 'q'), ('先调开场镜头，想从自己选的位置看图', 'a')]),
        ('一张本体地图已经能找到。在编辑器里可留下它的地形，只新做一份情境。你会怎么用？',
         'EDITOR EDITPLAY MODE', [('做一份新情境，想看这张图还能怎样配置', 'i'), ('先从遭遇战打开原图，记住没改时是什么样', 'f')]),
    ]),
    ('回放打开以后', '区分玩家视角、全局画面和从结果回头看设定。', [
        ('刚打完一局 AI 遭遇战，回放能选中立视角或自己的视角。你通常开哪一个？',
         'MENU REPLAY', [('开中立视角，看画面上当时发生的全局变化', 'y'), ('开自己视角，找回当时屏幕上看到的东西', 'f')]),
        ('同一张图还有上一局的回放。你更想开新一局看简报，还是打开回放看旧画面？',
         'MENU REPLAY SETUP', [('开新局看简报，重新确认资源和分数设置', 'y'), ('开回放看全景，把地图和旧画面接起来', 'a')]),
        ('一场遭遇战的录像打开了。你复看这场时，是想慢慢看屏幕变化，还是把播放调快？',
         'MENU REPLAY', [('用原速度细看，免得错过点数的变化', 'f'), ('加快播放，先把整场的大概节奏看完', 'q')]),
    ]),
    ('把这作玩顺手', '区分按教学复习、拿同一套配置观察与保留自选操作。', [
        ('你做过将军模式教程，也用过单人遭遇战的简报页。隔一阵回来，哪里最能找回手感？',
         'AGVIDEO MENU', [('重做教学，按游戏安排再走一个小节', 't'), ('进一局遭遇战，先拿简报和熟悉的卡组认界面', 'h')]),
        ('曾试过自动填充也试过自己配。现在想起第一套卡组，更留恋哪次改动？',
         'DEMO MENU DECK', [('自动填出一版后，试着改掉其中一整栏', 'i'), ('从空卡页算起，第一次把点数排舒服了', 'b')]),
        ('你开过低预算的遭遇战，也开过资源宽松的。回想有意思的一局，哪点最值得再试？',
         'SETUP MENU', [('用少一点的开局预算，重看结算前后的差别', 'f'), ('用资源更宽松的设置，让不同卡组都试一遍', 'i')]),
    ]),
    ('让地图看起来像自己想的样子', '区分看原版环境、创作布景和验证编辑器预览。', [
        ('你看过 Kreide 在地图列表的预览，也进图看过岸边。重开时，哪处更想再看到？',
         'MODE MENU', [('打开地图预览，看整张图是怎么铺开的', 'y'), ('进图转转镜头，看看近处的岸边', 'a')]),
        ('你用过 WARNO 编辑器的原版地形，也试过摆自己的建筑和树。回想做图，哪一步更有意思？',
         'EDITOR EDITPLAY', [('留下原地形，按自己想法把场景排一遍', 'b'), ('在新图上慢慢摆景物，看一小块空地长成什么', 'a')]),
        ('你做过自定义场景，也看过首次载入时的开场镜头。回看成品，你先查什么？',
         'EDITOR EDITPLAY', [('先看地图列表里的成品预览', 'c'), ('进场景，看看开场镜头是否合心意', 'f')]),
    ]),
    ('读过的架空战役', '区分回到某个视角、读完整战役或重温一次短剧本。', [
        ('你读过 Bruderkrieg 的开场，也玩过单局行动。想重新体验一遍，哪种开头更抓你？',
         'AG OPS BRIEF', [('回将军模式，再听一遍横跨几个回合的故事怎么开场', 's'), ('回行动列表，看一场有自己开头和结尾的剧本', 'q')]),
        ('Bruderkrieg 两边的开场简报你都见过。回想这段架空剧情，你更想重读什么？',
         'AG CAMPAIGNS', [('重读第一次选择的那一侧，回想当时的感受', 'r'), ('把两侧简介放在一起，找出叙述里不同的地方', 'p')]),
        ('玩过 Black Horse 和 Backhand Blow 后，你更记得选关配图，还是两关的剧情先后？',
         'OPS BRIEF', [('选关画面里的那段简介和配图', 'a'), ('两个剧本放在一起看的先后关系', 's')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{reference_key}' for reference_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': design_purpose,
            'interpretation_boundary': '只按自己用过的本体菜单、存档和架空关卡作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.warno-pc', '预先号令', ['steam-1611600'],
    'Windows 本体 · 单人菜单与场景',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 1611600，Windows 公开构建 26779245（2026-11-19），核对 v212400 热修和本体基础功能。',
        '题库使用本体预设、免费的地图与编辑器、单人遭遇战、原始行动和将军模式；排除付费战役、地图、部队和模组。',
        '点数与模型是游戏界面的规则和陈设，题目只描述架空场景和可选菜单。',
    ),
)]
