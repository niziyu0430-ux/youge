"""Castlevania Dominus Collection (Steam Windows, 2369900)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, support, scope):
    return {**source('CD348_' + key, title, url, kind, support, scope), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简中：Castlevania Dominus Collection', 'https://store.steampowered.com/app/2369900/Castlevania_Dominus_Collection/?l=schinese',
            'official_product', '2024 年 8 月 27 日 Windows 单人本体、三部 DS 游戏、街机原作及新作、简中玩家评测', '游戏没有官中，商店页面提供简中介绍。'),
    _source('OFF', 'KONAMI 本合集产品页与功能', 'https://www.konami.com/games/castlevania/dominus_collection/us/en-us/',
            'official_product', '单作故事、选区服、地区间存档独立、合集资料、播放列表和三部的存档辅助', 'Revisited 的功能例外另核。'),
    _source('INTER', 'Xbox Wire 对开发方的访谈：DS 屏幕与街机重绘', 'https://news.xbox.com/en-us/2024/09/18/castlevania-dominus-collection-interview/',
            'official_product', 'DS 改成多屏布局，大画面＋小地图窗口和状态窗；Revisited 重绘与保留原街机', '用 Windows 实玩交叉核对跨平台功能。'),
    _source('CHN', '3DM 对本合集的中文译名与收录核对', 'https://www.3dmgame.com/news/202408/3902793.html',
            'firsthand_gameplay_reference', '中文通称《恶魔城：统治者合集》《苍月的十字架》《迷宫的画廊》《被夺走的刻印》', '仅用于中文展示，玩法由 Konami 或实玩资料核证。'),
    _source('UP1', 'KONAMI：v1.0.1 补丁', 'https://www.konami.com/games/castlevania/dominus_collection/us/en-us/topics/update_v1_01',
            'official_product', 'Steam 窗口/全屏偏好可保存，刻印篇画廊新增图像', '已实装设置。'),
    _source('UP3', 'KONAMI：v1.0.3 补丁', 'https://www.konami.com/games/castlevania/dominus_collection/us/en-us/topics/update_v1_03',
            'official_product', 'DS 布局增加位置方案，Revisited 通关后可玩首领连战', '不将该首领连战加到街机原作。'),
    _source('PORT', 'Niche Gamer Windows 移植实玩', 'https://nichegamer.com/castlevania-dominus-collection-port-report/',
            'firsthand_gameplay_reference', '原来的 DS 屏幕和触摸转为 PC 指针，原版画册、角色图、不同地区和界面', '不要求主机专用操作。'),
    _source('REVIEW', 'Noisy Pixel PC 版实玩：合集中各作菜单差异', 'https://noisypixel.net/castlevania-dominus-collection-review/',
            'firsthand_gameplay_reference', 'DS 三作和原街机有快存和回退，Revisited 用自己的续关及选关；播放列表、图鉴和按钮设置', '不将游戏运行内辅助写到 Revisited。'),
    _source('DAWN', 'Windows 实玩：《苍月的十字架》地图与魂', 'https://www.neoseeker.com/castlevania-dawn-of-sorrow/walkthrough/The_Lost_Village',
            'firsthand_gameplay_reference', '失落村落、哈默售城堡图和消息、飞天装甲魂、新高台', '专属苍月，位置不当作现实行动。'),
    _source('SOMA', 'Steam 版《苍月的十字架》实玩：魂系统和人物', 'https://note.com/brave_emu1051/n/n5e4f59e06342?hl=en',
            'firsthand_gameplay_reference', '索玛、洋子、尤里乌斯、失落村落和魂种类', '实玩为合集 Steam 版。'),
    _source('POR', '《迷宫的画廊》实玩：地图和画布', 'https://www.vgmuseum.com/mrp/cv-por/stage-por.htm',
            'firsthand_gameplay_reference', '乔纳森、夏洛特、文森特、温德、迷雾之城、杂技方块和后期隐藏画', '用合集实玩确认保留原有路线内容。'),
    _source('WIND', 'Steam 本合集实玩：温德的任务', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3397427488',
            'firsthand_gameplay_reference', '已有任务条件、乔纳森与夏洛特联手、寻找服饰和任务交接', '只采用游戏内资料、人物和收集。'),
    _source('VILLAGE', '本合集实玩：《被夺走的刻印》的村民任务',
            'https://www.neoseeker.com/castlevania-order-of-ecclesia/guides/Villagers_Quests', 'firsthand_gameplay_reference',
            '伍戈尔村、尤金找矿石、劳拉收宝石，以及做任务与回地图的顺序', '无固定步数假设。'),
    _source('SHANOA', '实玩：《被夺走的刻印》米内拉监狱岛', 'https://www.neoseeker.com/castlevania-order-of-ecclesia/walkthrough/Minera_Prison_Island',
            'firsthand_gameplay_reference', '夏诺雅赴岛，阿鲁巴斯对话、多场景宝箱以及返回村子', '不涉及现实潜行或限制人身。'),
    _source('ARCADE', '实玩：Haunted Castle Revisited 选关、难度和背景',
            'https://www.vgmuseum.com/mrp/hcast-rev/game-ginfo.htm', 'firsthand_gameplay_reference',
            '普通、简单和困难，续关点，通关后章节选择，重绘与原街机生命差别', '不采用猜测的原作地区切换。'),
    _source('STAGES', '实玩：Haunted Castle Revisited 六个场景', 'https://www.vgmuseum.com/mrp/hcast-rev/stage-hcast_rev.htm',
            'firsthand_gameplay_reference', '墓地、礼厅的吊灯、地下室的岩台、钟楼和新配乐', '只用于虚构关卡观察和重玩选择。'),
]


def _slot(number, scene, purpose, cases):
    variants = []
    for index, (title, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': title, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['CD348_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《恶魔城：统治者合集》里玩过的版本作答，只玩过部分作品可以换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'castlevaniadominuspc348', 'Castlevania Dominus Collection（恶魔城：统治者合集）', ['steam-2369900'],
    'Konami 2024 年 Steam Windows 合集本体，含《苍月的十字架》《迷宫的画廊》《被夺走的刻印》及 Haunted Castle 原街机版与 Revisited。',
    [
        _slot(1, '从合集哪里进去', '比较资料、地图帮手和主线刚解锁的区域。', [
            ('合集主屏可以直接进入已选作品或打开画廊', '刚打开统治者合集，你会先进入选好的那一部，还是去画廊看看它的旧画稿？', 'PC OFF PORT CHN',
             [('先开游戏，画里的地方更想进去看看', 'w'), ('先翻画廊，好奇人物最开始怎么画的', 'a')]),
            ('苍月 哈默首次摊位图和游戏小报都可买', '《苍月》刚到了哈默店里。你会先买第一张城堡图，还是拿一份 UMA 小报看怪物消息？', 'DAWN SOMA',
             [('买地图，先看清能走的地方', 'y'), ('拿小报，一些不常见的怪物更想先知道', 'c')]),
            ('画廊篇 城堡里的风支线和画中之城开放后可二选', '《画廊》第一幅迷雾之城已经能进了。会直接钻进画里，还是先回去问温德还有什么事可做？', 'POR WIND',
             [('先进去，想知道这幅画里面是什么样', 'w'), ('先回去问温德，愿意把刚遇到的任务理一理', 'q')]),
        ]),
        _slot(2, '游戏画面看哪种最顺', '比较 DS 布局与街机设置。', [
            ('DS 画面布局可以主画面加两个小窗或改回上下', '玩 DS 篇时，你会把动作画面放大、地图摆边上，还是排成旧 DS 的上下两屏？', 'INTER PORT UP3',
             [('放大动作画面，留一个小窗就能看地图', 'y'), ('排成上下两个窗，想保留当年看两屏的习惯', 'a')]),
            ('重绘街机初次打墓地可选正常或简单', '《Haunted Castle Revisited》还没进墓地。你会用默认普通先试，还是调简单，先把场景走一遍？', 'ARCADE STAGES',
             [('默认开局，先感受这版给我的难度', 't'), ('调简单，想先看看关卡画得怎么样', 'a')]),
            ('原街机读取手头状态或允许继续旧街机流程', '街机原版留过快存，手上也还有续关次数。失败后你会读档重练这一段，还是直接续关？', 'REVIEW ARCADE',
             [('读快存，想试一下刚才的地方能不能过好', 't'), ('按街机续关玩，想体验它原来的节奏', 'g')]),
        ]),
        _slot(3, '怎么查到自己漏掉的东西', '比较 DS 图鉴、回村和街机分数物。', [
            ('DS 共用新版图鉴查询当前物件或继续观察房间', 'DS 篇捡到一件陌生道具，你会在合集图鉴查它的用途，还是先带着走，碰到用处再看？', 'OFF REVIEW',
             [('先查图鉴，知道是什么再决定怎么用', 'p'), ('先留着，想靠在地图上碰到的事来猜', 'w')]),
            ('刻印 丢下主线路走有村民任务可同时去做', '《刻印》回伍戈尔村时，尤金和劳拉都已有委托。你会先找尤金要的矿石，还是先追劳拉要的宝石？', 'VILLAGE SHANOA',
             [('找矿石，这次想帮村里多做一件能用的东西', 'y'), ('找宝石，刚好想知道会在哪儿找到没见过的颜色', 'c')]),
            ('重绘街机关内确有金币袋宝石计分，可直接过去', '《Haunted Castle Revisited》路边还有计分宝石。你会绕一下捡起来，还是直接往前？', 'ARCADE STAGES',
             [('捡了再走，想看看这关分数能多多少', 'k'), ('直接往前，先看看下一段有什么新布置', 'w')]),
        ]),
        _slot(4, '一小段没玩好准备怎么再试', '比较合集回退、专有练习和重绘续关。', [
            ('DS 三作与原街机在选错进路时可回退或正常继续', '玩支持回退的篇章时，刚错过一个平台。你会倒回几秒补这一下，还是照现在的位置继续走？', 'OFF REVIEW',
             [('倒回去，想马上把这一下重新做对', 't'), ('继续，落到别处也许会看见另一条路', 'w')]),
            ('画廊篇 温德能要求小练习或可直接走城堡', '《画廊》温德又给了一道示范动作的任务。你会留在他面前试到通过，还是先去还没逛过的城堡房间？', 'WIND POR',
             [('先把动作练出来，刚才弄错的地方还记得', 't'), ('先逛城堡，主路还有好几扇门没进', 'w')]),
            ('重绘街机通关重玩失败可按当前续关点或退出选回关卡起点', '重玩《Haunted Castle Revisited》的礼厅时失败了。你会从中途续关，还是重新选这关从头练？', 'ARCADE STAGES',
             [('从续关处接着玩，先把礼厅后半看完', 'q'), ('从头开始，想把前面的失误也补回来', 't')]),
        ]),
        _slot(5, '从音乐和旧资料里留一样', '比较合集资料、不同来源的记录和具体办公室剧情。', [
            ('合集播放器支持直接播一首或把跨作曲目加到播放列表', '合集音乐播放器里已经找到了喜欢的一首。你会直接听这首，还是做张混进几部作品的播放列表？', 'OFF REVIEW',
             [('直接听这首，刚才有一段还想再听一遍', 'a'), ('做列表，想试试几部曲子接起来是什么感觉', 'i')]),
            ('苍月 失落村落与索玛的战术魂可继续原有搭配或新途径试', '《苍月》索玛刚取得飞天装甲的魂。你会去试它能不能到以前够不着的台子，还是按原先这条路先逛下去？', 'DAWN SOMA',
             [('去试能不能上台子，这事我已经惦记一阵了', 'i'), ('先走原来的路，等看到明显用处再换魂', 'q')]),
            ('刻印 米内拉岛的阿鲁巴斯再次现身后可先回村或继续查岛', '《刻印》在米内拉岛又遇到阿鲁巴斯。你会先回伍戈尔村看看，还是留在岛上把边上的房间继续查完？', 'SHANOA VILLAGE',
             [('回村，想看看营救之后是不是又有人回来了', 'o'), ('留在岛上，一次把已经走到的区域看完整', 'w')]),
        ]),
        _slot(6, '同一个入口想换哪种版本', '比较合集版本、街机原版和重制选关。', [
            ('主选单三个 DS 篇支持在地区变体中选日版与美版', '要重开 DS 篇，合集可以选日版或美版，进度各存各的。你会照熟悉的版本来，还是换一个试试？', 'OFF PORT',
             [('选熟悉的，省得一开始就在菜单里找', 't'), ('换一版，想看看标题和文字有哪些变化', 'w')]),
            ('同一合集入口可在原柜机或重画版选择西蒙故事', '想玩西蒙的街机关。你会开原版 Haunted Castle，还是开重绘版？', 'PC INTER REVIEW',
             [('开原街机，想知道当年在柜机上是什么样', 's'), ('开重绘版，好奇改过的场景还能认出多少', 'a')]),
            ('新版通关解锁关卡选择可挑钟楼或宴会厅等', '《Haunted Castle Revisited》通关后能选关。你会回去练钟楼，还是先回宴会厅看看吊灯那段？', 'ARCADE STAGES',
             [('回钟楼，那段还想再跑顺一点', 't'), ('回宴会厅，最想重新看看吊灯摆过来的样子', 'a')]),
        ]),
        _slot(7, '合集怎么排到玩起来顺眼', '比较读档、PC 设置与个别篇章额外模式。', [
            ('Steam 可存全屏或窗口偏好，合集统一桌面行为', '在电脑上玩统治者合集，你会把全屏存成默认，还是留成窗口，有空就打开玩一段？', 'UP1 PC',
             [('全屏，以后打开就想专心看画面', 'a'), ('留窗口，想在别的事间有空再来玩一段', 'y')]),
            ('刻印 救回人后可选在村里交委托或走到下一张地图', '《刻印》村民回到伍戈尔村后，你会挨个看看有没有新委托，还是直接选下一张地图？', 'VILLAGE SHANOA',
             [('先跟几位村民说说话，看看他们回来后做了什么', 'o'), ('先去新地图，刚解锁的地点还没见过', 'w')]),
            ('重绘街机补丁后通关可选首领连战或普通选关重访', '《Haunted Castle Revisited》通关后出现首领连战。你会试一次连战，还是去选个熟悉的关卡重玩？', 'UP3 ARCADE',
             [('试连战，想知道前面记住的节奏能接上多少', 'k'), ('挑关卡重玩，想把自己喜欢的场景再走一遍', 't')]),
        ]),
        _slot(8, '走到一个新地方想先留下哪点进度', '比较游戏内存档、画布路线和街机关重开。', [
            ('适用快存的 DS 三作与原街机在刚进新场景时可快存或以后留档', '支持快存的那一部里，刚走到一个从没到过的地方。你会现在留档，还是先看完整片场景再存？', 'OFF REVIEW',
             [('先留档，路走错还能从刚进来的地方重新摸', 'y'), ('先进去转一圈，弄清下一站在哪儿再留档', 'w')]),
            ('画廊篇 迷雾之城中拿杂技方块可回城堡试新路线或留画中继续', '《画廊》在迷雾之城拿到杂技方块后，你会先回城堡找能用的地方，还是先把这幅画逛完？', 'POR WIND',
             [('回去试方块，城堡里有地方早就想再走一遍', 'i'), ('先逛画，想把还没走完的房间一次看全', 'w')]),
            ('重绘街机菜单可开启或关闭续关', '重开《Haunted Castle Revisited》时可以关掉续关。你会保留，还是想试一次失败就从头来？', 'ARCADE',
             [('保留，今天想多看几个关卡', 'w'), ('关掉，想试试熟悉的几关能连着过多少', 'k')]),
        ]),
        _slot(9, '这次在大屏上最先认出什么', '回顾合集版保留的画面与角色差别。', [
            ('合集本体显示选中的标题与各作画面风格', '想起第一次在电脑上打开其中一部，你更容易认出它的场景画法，还是人物一动起来的节奏？', 'PC INTER PORT',
             [('场景画法，刚进门就能认出是哪一部', 'a'), ('走跳起来的节奏，一上手更容易想起它', 't')]),
            ('苍月 索玛最初和洋子及尤里乌斯相遇', '《苍月》在失落村落遇到洋子和尤里乌斯时，你更记得他们跟索玛的谈话，还是村子被雪盖住的样子？', 'SOMA DAWN',
             [('那段谈话，想知道几个人是不是还像从前那样', 's'), ('村子的雪，和以前见过的古堡一眼就不一样', 'a')]),
            ('重绘街机第一关墓地的按层滚动背景与配乐', '《Haunted Castle Revisited》一进墓地，你更记得远景跟着慢慢移动，还是第一关的曲子？', 'ARCADE STAGES',
             [('后面好几层景，画面一动就舍不得跳过', 'a'), ('第一关的曲子，后来听到就会想起这一幕', 'f')]),
        ]),
        _slot(10, '喜欢哪种声音和画面对上的瞬间', '回顾资料页之外的剧情声画。', [
            ('播放器已找到对应单作的曲目可用它回忆或单听编曲', '在合集播放器里听到玩过的那一部，你更想重新看一遍那段场景，还是只把曲子多听几遍？', 'OFF REVIEW',
             [('想回场景，音乐一响就记起当时走到了哪儿', 's'), ('多听几遍，移开游戏画面后能留意到别的声部', 'a')]),
            ('画廊篇 城堡色调或从画布过渡到街道', '《画廊》第一次进迷雾之城时，你更记得从墙上那幅画进去，还是走在画里面才发现居然是一整条街？', 'POR INTER',
             [('记得入口，从此以后看见墙上的画都会想试试', 'f'), ('记得那条街，想知道其他画里还能藏多大的地方', 'w')]),
            ('重绘街机地下室沉降岩台和地下水景配乐', '《Haunted Castle Revisited》的地下室，你更记得踩着岩台往下走，还是在那一层听到的曲子？', 'STAGES ARCADE',
             [('岩台，路线跟前面大厅完全换了个方向', 'w'), ('曲子，听见那个声音就知道已经走到地下', 'a')]),
        ]),
        _slot(11, '后来多看一眼才发现什么', '回顾画廊、人物工作和旧场景线索。', [
            ('合集画廊含旧印刷资料和人物设定图', '翻统治者合集的画廊时，你更容易记住早期角色稿，还是那些能看见当年排版的旧说明页？', 'PORT OFF UP1',
             [('早期人设，看得出角色有些地方后来改了', 'a'), ('旧说明页，喜欢连原来的资料一起保留下来', 'c')]),
            ('刻印 村民回到伍戈尔处分工和可再次交谈', '《刻印》原来安静的伍戈尔村慢慢有了人。你更记得村子亮起来的感觉，还是救回来的人愿意跟你说的事？', 'VILLAGE OFF',
             [('村里有声音了，像自己几趟来回真起了作用', 'g'), ('村民说的话，回村才发现每人都还有自己的生活', 's')]),
            ('原街机可把旧像素造型和实际时序留在记忆', '把 Haunted Castle 当原街机玩一遍后，你更记得西蒙走动的节奏，还是那些没经过重绘的背景？', 'INTER REVIEW ARCADE',
             [('西蒙走路跳跃的节奏，手上感觉跟后来那版挺不同', 't'), ('旧背景，画面没有重画也有它自己的样子', 'a')]),
        ]),
        _slot(12, '下回打开合集还想继续哪段', '回顾各作入口与愿意重玩什么。', [
            ('共用选作菜单从单作回到入口可换作或留在已玩篇', '玩完这趟回到统治者合集的选作页，你更想开一部没玩的，还是接着把刚才那一部走深一点？', 'PC OFF',
             [('开没玩的，想看看另一部怎么做同一个系列', 'w'), ('接着玩，刚才那段之后还有很多地方没看', 'g')]),
            ('画廊篇参加足够支线后有关联可选画布与服装任务', '《画廊》温德那些委托里，你更记得自己拼出了要求的装束，还是以后还能解锁画里的隐藏区域？', 'WIND POR',
             [('是凑装束，平常不会拿的几件东西终于有用了', 'c'), ('是画里还有新区域，任务交上去很想看看后面', 'w')]),
            ('重绘街机后段以钟楼和终点场景强区分两幕', '《Haunted Castle Revisited》走到后段，你更想重玩齿轮转个不停的钟楼，还是最后通往房间的长桥？', 'STAGES ARCADE',
             [('回钟楼，想再看一次齿轮和平台怎么交错', 'a'), ('走最后的桥，快走到终点那一刻我印象更深', 'g')]),
        ]),
    ],
    SOURCES,
)]
