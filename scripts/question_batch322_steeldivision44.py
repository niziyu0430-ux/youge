from question_authoring import SIGNALS, pack


PREFIX = 'SD44572410'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Eugen Steam 简中商品说明', 'https://store.steampowered.com/app/572410/Steel_Division_Normandy_44/?l=schinese', 'developer', '首代钢铁之师：诺曼底 44、Windows、简中界面、原始师名单和单人入口。', '使用本体和免费更新，排除付费扩展、联网依赖和续作。'),
    reference('BUILD', 'Steam Windows public 8198801', 'https://steamdb.info/app/572410/depots/', 'store_build_history', '2022-02-14 公开构建，区别旧回放分支。', '只用正式 PC 本体。'),
    reference('EUGEN', 'Eugen 本作官方概览', 'https://eugensystems.com/games/sd/', 'developer', '1944 年诺曼底背景、旧照片重建地图、俯瞰与近景两种观察方式。', '仅地图、镜头和界面历史呈现。'),
    reference('BOSTON', 'Eugen 官方波士顿任务单人演示', 'https://www.youtube.com/watch?v=uGU9jEzZhUM', 'developer', 'Mission Boston 第一场，波士顿任务和名单跨章延续。', '只看章节叙事、菜单和名单。'),
    reference('CAMPAIGN', 'PC 三战役与章节索引', 'https://steeldivision.fandom.com/wiki/Steel_Division:_Normandy_44_campaigns_and_missions', 'firsthand_gameplay', 'Mission Boston 的美军第 82 空降师、虚构分支 Atlantikwall 和 Operation Epsom 的苏格兰第 15 师。', '只使用三行本体战役，额外历史任务另核官方。'),
    reference('ATLANTIK', '大西洋壁垒第一场 PC 实录', 'https://www.youtube.com/watch?v=2TXshHorMwA', 'firsthand_gameplay', 'Atlantikwall 四章与 Sie kommen! 开场界面。', '仅具体章节、画面与故事。'),
    reference('AUG', 'Eugen 单人结算和语言修订', 'https://store.steampowered.com/news/posts/?appids=572410&enddate=1502288006', 'developer', '单人结算自动选中下一任务，首发简体中文和旧回放界面。', '只问可用的单人界面。'),
    reference('CLOSER', 'Eugen 免费 Closer 更新', 'https://store.steampowered.com/news/posts/?appids=572410&enddate=1509022940', 'developer', '本体免费单人首关重做、次目标保留、单人减速键。', '不引用付费 Second Wave 或实战说明。'),
    reference('FREE', 'Eugen 免费 Bulls on Parade 更新', 'https://store.steampowered.com/news/posts/?appids=572410&enddate=1526561497', 'developer', '免费单人的大西洋行动、关卡史料、预设编组、随机地图和列表筛选。', '不采用 Back to Hell 付费任务。'),
    reference('MAP', 'Eugen 免费 Duellists 地图、回放与个人记录', 'https://store.steampowered.com/news/posts/?appids=572410&enddate=1498648810&feed=steam_community_announcements', 'developer', '圣梅尔埃格利斯及卡尔皮凯地图有免费单人 AI 变体；已有回放页和 Favorite Units 档案。', '只问地图外观和菜单。'),
    reference('PHASE', 'Eugen 开发日志转载：三阶段游戏界面', 'https://www.alienwarearena.com/ucf/show/1565814/boards/gaming-news/News/steel-division-normandy-44-three-phase-gameplay', 'developer', '牌组编辑页显示 A/B/C 三阶段，每分钟点数和卡片解锁栏按师变化。', '只使用游戏面板经济和牌组元数据。'),
    reference('DECK', 'PC 原版自编组按钮记录', 'https://steeldivision.fandom.com/wiki/How_to_Play_Guide_for_Steel_Division:_Normandy_44', 'firsthand_gameplay', '自动填充、分享导入导出、单位信息卡。', '不使用指南中的实际战术。'),
    reference('SAVE', 'Steam 社区单人存档实玩解答', 'https://steamcommunity.com/app/572410/discussions/0/1692659135919750963/', 'firsthand_gameplay', '单人暂停菜单内保存，Solo 的 Load 列出已有存档。', '仅单人档，替换不依赖联网。'),
    reference('REPLAY', 'PC 原版回放观察记录', 'https://steamcommunity.com/app/572410/discussions/0/133262487499323321/', 'firsthand_gameplay', '回放可隐藏 HUD；近景查看与界面浏览用途不同。', '只问相机和可见界面，回避操作战术。'),
]


SLOTS = [
    ('先挑哪条单人战役', '从本体三条战役的身份、时代和章节节奏看偏好。', [
        ('想开一条单人线。你先选美军第 82 空降师的波士顿任务，还是选苏格兰第 15 师的埃普索姆行动？', 'STEAM CAMPAIGN BOSTON BUILD',
         [('选波士顿，想从登陆日的开场看起', 's'), ('选埃普索姆，想认识另一支队伍和后面的诺曼底', 'w')]),
        ('刚打完美军前几关，英军和德军两条线都能开。你先去埃普索姆，还是看《大西洋壁垒》的假想剧情？', 'CAMPAIGN ATLANTIK',
         [('看埃普索姆，想接着了解后来的章节', 's'), ('看大西洋壁垒，想看看游戏把历史改成了什么样', 'i')]),
        ('《大西洋壁垒》有飞马桥一章。你会从第一章顺着玩到那里，还是先从已解锁的飞马桥重玩？', 'CAMPAIGN ATLANTIK AUG',
         [('顺着从头走，想把战役的来龙去脉接上', 's'), ('直接回飞马桥，那一章我还想再试一次', 't')]),
    ]),
    ('同一条线接着打还是回头', '用名单延续、结算和次目标观察单人节奏。', [
        ('波士顿任务的结算刚弹出来。你细看一遍，还是直接回任务列表接下一章？', 'BOSTON AUG',
         [('接下一章，我更想知道这支队伍接下来去哪', 's'), ('看结算，想把刚才那一段对一对', 'f')]),
        ('前一章的队伍变化会带到新章节。你先看这次剩下的名单，还是先把新关简报读完？', 'BOSTON CAMPAIGN',
         [('看名单，就想知道一路过来谁还在', 'g'), ('读简报，我习惯先知道故事到哪了', 's')]),
        ('波士顿第一关重做后还有次目标。你先专心看主目标，还是把次目标也记下来？', 'CLOSER BOSTON',
         [('先记主目标，把当前章节的事弄清', 'q'), ('也看次目标，我喜欢把这一页的事做全', 'c')]),
    ]),
    ('史料页先读哪一份', '用大西洋行动免费档案、预设身份和编年菜单比较兴趣。', [
        ('免费的“大西洋行动”开始前能读背景。你先看史料写的时间和地点，还是先看它给你哪支预设队？', 'FREE CAMPAIGN',
         [('先看时间地点，想知道它在整条时间线的位置', 's'), ('看队伍，想弄清这次游戏里我扮演谁', 'r')]),
        ('“大西洋行动”档案写着加拿大第 3 师和英军“黑牛”师。你先认哪一边的资料？', 'FREE',
         [('先看加拿大第 3 师，想知道这场为何选他们', 'p'), ('先看“黑牛”师，想从没怎么见过的称呼读起', 'w')]),
        ('历史任务里同时介绍了 1944 年的结果和这关的背景。进“大西洋行动”前，你先读哪段？', 'FREE',
         [('读当年结果，想知道关卡结束后要对照什么', 'f'), ('读背景，想跟着关卡的顺序了解这件事', 's')]),
    ]),
    ('去新地图还是留熟图', '只用无实战内容的地图模式、免费变体和画面。', [
        ('在本体 AI 遭遇战里，圣梅尔埃格利斯有原图和免费小图。你先玩哪张？', 'MAP STEAM',
         [('开原图，先认自己熟悉的那片城镇', 'h'), ('开小图，想看看同一个地名换个范围什么样', 'w')]),
        ('卡尔皮凯已经玩过几次。下一局你直接选这张，还是让房间菜单随机抽一张图？', 'MAP FREE',
         [('选卡尔皮凯，我想接着熟悉这张图', 't'), ('随机抽图，想看看地图池还能开出什么', 'w')]),
        ('一局开始时，镜头能切到村庄近景，也能拉高看整片诺曼底地图。你先看哪种画面？', 'EUGEN MAP',
         [('拉近看街景，想认一认建筑的细节', 'a'), ('拉高看全图，想知道这次地图长什么样', 'w')]),
    ]),
    ('编组页怎么整理', '只在虚拟卡表上选择自动填充、列表筛选和分享方式。', [
        ('给 101 空降师新建编组后，菜单能自动填好。你先让它填一版，还是从一张空表开始？', 'STEAM EUGEN DECK',
         [('自动填一版，我想先熟悉现成的卡表', 't'), ('从空表开始，我想自己决定每栏怎么填', 'i')]),
        ('列表里普通和突破编组都在。你先筛出自己常用的那类，还是保留全部一起翻？', 'FREE DECK',
         [('筛出一类，想把常用的几组排清楚', 'y'), ('全部一起翻，可能看到一个很少打开的', 'w')]),
        ('朋友发来一份本体编组代码。你导入看看对方怎么填，还是自己开一套试试？', 'DECK',
         [('导入看看，想知道别人会用什么办法整理', 'o'), ('先自己填，想让这页一看就知道是我做的', 'i')]),
    ]),
    ('三阶段数字先看哪一栏', '用 A/B/C 牌面和游戏点数，不给实际部署建议。', [
        ('编辑页同时显示开局 A 段和后面的 C 段。你先把一段卡片看全，还是先对比两段分别开什么？', 'PHASE EUGEN DECK',
         [('一段一段看，想先把眼前这一页读熟', 't'), ('对比两段，想弄清解锁顺序怎么变', 'p')]),
        ('切换两个师后，每分钟入账和可选卡片都换了。你精细对照点数表，还是先浏览选项卡牌？', 'PHASE EUGEN',
         [('对照点数表，我习惯先把这套数字看明白', 'y'), ('看卡牌，想先看看不同师有什么新卡', 'c')]),
        ('卡片有阶段标记，也能打开具体信息。你先按 A、B、C 看一遍，还是点一张有兴趣的卡读到细节？', 'PHASE DECK',
         [('先扫三段，这样对整组有什么比较有数', 'y'), ('读一张的细节，直觉上就想了解那张卡', 'p')]),
    ]),
    ('一段单人剧情怎样接', '用真实暂停、减速和存档入口选择合适节奏。', [
        ('单人关卡开局后还想看看目标栏。你先暂停读明白，还是把游戏调慢一些接着看？', 'CLOSER SAVE BOSTON',
         [('先暂停，我喜欢读完这段再继续', 'q'), ('调慢，我想保留这段游戏的连续感', 'h')]),
        ('单人战役玩到一半要离开。你先存这段，下次接着读，还是下次从这章开头再来？', 'SAVE AUG CAMPAIGN',
         [('先存当前，我想从现在这个位置接', 'q'), ('下次从头玩，我想让这一章是一整段', 't')]),
        ('读档页有英军和美军的几个旧进度。你接着玩现在这条，还是回头看另一条线的开场？', 'SAVE CAMPAIGN',
         [('接现在这条，想把没完的战役走下去', 'q'), ('换去读另一个开场，想听听不同队伍的故事', 's')]),
    ]),
    ('回放里先留哪个画面', '把回放用途限于观察画面、菜单和界面。', [
        ('在回放里可以藏起 HUD。你关掉界面看村庄，还是留着信息看画面何时换阶段？', 'REPLAY MAP PHASE',
         [('藏界面，想把村庄布景看清楚', 'a'), ('留界面，想知道时间和阶段具体在哪变了', 'p')]),
        ('回放刚打开。你想拉远看完整地图，还是把镜头拉到村里街面停一会儿？', 'REPLAY EUGEN',
         [('拉远，想知道整张图是怎么拼起来的', 'w'), ('拉近，画面里的房子和路我想细看', 'a')]),
        ('主菜单里既可开过去的回放，也可翻“常用单位”记录。你先去哪页？', 'MAP REPLAY',
         [('看回放，想回到还记得的那段场景', 's'), ('看记录，想核对自己是不是总选那一组', 'f')]),
    ]),
    ('想起三条战役里的谁', '让三条本体战役各自有对应回顾入口。', [
        ('想到波士顿任务，你更记得替第 82 空降师接着走的感觉，还是那些老面孔到下一章还在名单里？', 'BOSTON CAMPAIGN',
         [('记得这份角色感，每章都像接着同一段经历', 'r'), ('记得名单，看到一直带下来的人就很有感触', 'g')]),
        ('大西洋壁垒过了几章后，你最记得飞马桥这个地名，还是整条战役是个历史假设？', 'ATLANTIK CAMPAIGN',
         [('记得飞马桥，地图和名字后来能对上了', 'w'), ('记得历史假设，想看看编出来的变化在哪里', 'i')]),
        ('玩过埃普索姆后，你先想到第 15 师走到了新章节，还是不同日期和地点逐渐串起来？', 'CAMPAIGN AUG',
         [('想到第 15 师，最早就认下了这个队伍', 'r'), ('想到日期地点，我喜欢几段慢慢拼成一条线', 's')]),
    ]),
    ('诺曼底地图哪里好记', '回顾地图影像、免费变体及史料画面，不讨论打法。', [
        ('免费“大西洋行动”玩过后，最先想起的是史料里的钢厂，还是同一份简报里提到的两个村？', 'FREE',
         [('先想到钢厂，场景看起来和别处不太一样', 'a'), ('先想到村名，之前没注意过这里', 'w')]),
        ('玩过卡尔皮凯的两种尺寸后，你更记得熟悉的机场被框在哪，还是小地图让你重新发现熟地方？', 'MAP EUGEN',
         [('记得机场长什么样，近景一看就认出来', 'a'), ('记得换了范围，才留意到不同的场景', 'w')]),
        ('你知道地图参照了 1944 年航空照片后，更想俯瞰认地形，还是看镜头拉近时的街屋？', 'EUGEN STEAM',
         [('俯瞰，想弄清实景变成游戏地图是什么样', 'p'), ('拉近，想看街屋和路边那些细节', 'a')]),
    ]),
    ('卡表和点数留了什么印象', '复盘虚拟编组、界面三阶段和资料收藏感。', [
        ('自己填过几套编组后，回想最得意的是一张张挑过的第一套，还是几套表在筛选栏里分得很清楚？', 'DECK FREE',
         [('第一套，有些卡能让我想起当时怎么想', 'i'), ('那几套整理，后来找东西省事不少', 'y')]),
        ('看过几个师的三阶段表，你更记得第一次读懂每分钟点数，还是同一格在另一个师换了东西？', 'PHASE EUGEN',
         [('记得读懂点数，终于知道游戏里的表在算什么', 'p'), ('记得卡片变化，后来就想把各师都翻一遍', 'c')]),
        ('回想第一次把编组导给别人，你更记得对方说的反馈，还是自己终于在列表里存好一整套？', 'DECK FREE',
         [('记得反馈，听到别人怎么看更有意思', 'o'), ('记得存好那套，觉得这页总算做完整了', 'q')]),
    ]),
    ('玩完后舍不得忘掉什么', '用真实结算、可选难度节奏和重开记录回顾体验。', [
        ('完整走过一条线后，你更记得某次结算翻到下一章，还是任务告一段落时的最后一张图？', 'AUG CAMPAIGN EUGEN',
         [('记得切到下一章，觉得终于把事情往前推了', 'q'), ('记得最后一张图，那一段看完还想再看', 's')]),
        ('波士顿第一关再玩过一遍。你更记得新版开场节奏变了，还是终于补上曾经漏掉的次目标？', 'CLOSER BOSTON',
         [('记得节奏，和最初玩时的感觉很好对照', 'f'), ('记得补上的目标，惦记过很久终于做完', 'q')]),
        ('看过那一局的回放以后，你留下的印象更像一幅诺曼底场景，还是具体到一个很熟悉的游戏阶段？', 'REPLAY EUGEN PHASE',
         [('像幅场景，想到那局就想起房子和路', 'a'), ('记得阶段，回放让我知道哪一段最有感觉', 'f')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows 初代《钢铁之师：诺曼底44》单人本体及已开放免费内容作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.steel-division-normandy-44', '钢铁之师：诺曼底44', ['steam-572410'],
    'Steam Windows 原版本体和免费更新（public 8198801）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 572410，Windows public 8198801，Steam 正式简体中文商品描述称《钢铁之师：诺曼底 44》。',
           '覆盖波士顿任务、埃普索姆、大西洋壁垒、免费大西洋行动、活动档案、原版编组页和回放。',
           '只写单人游戏中的任务读法、界面与预算、虚构场景回顾，不采用军事打法、付费扩展或《钢铁之师2》。'),
)]
