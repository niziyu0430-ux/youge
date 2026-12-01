from question_authoring import SIGNALS, pack


PREFIX = 'SCT2210770'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'Coffee Stain Steam Windows 本体简中商品', 'https://store.steampowered.com/app/210770/Sanctum_2/?l=schinese', 'developer', '原版四角色、供氧核心、建造阶段、剧情漫画、本体和 245 条简中评测。', '不提供官方中文界面。'),
    reference('BUILD', 'Steam Windows public 780592', 'https://steamdb.info/app/210770/depots/', 'store_build_history', '2015-09-18 当前默认构建和扩展安装区分。', '题包仅用 Windows 本篇。'),
    reference('CORE', 'Coffee Stain 官方角色、漫画、解锁和四人合作', 'https://coffeestain.com/game/sanctum-2/', 'developer', 'LOEK III，四核心守护者、地图逐页解锁、技能和挑战、最多四人。', '不需要另购扩展。'),
    reference('SANDBOX', 'Coffee Stain Steam 官方 7 月 30 日正式补丁', 'https://store.steampowered.com/oldnews/11177', 'developer', '沙盒调整资源和塔上限、队员资源显示、暂停。', '正式 PC 规则，避开攻略处方。'),
    reference('SANDLIVE', 'Coffee Stain 正式沙盒 PC 公告', 'https://www.gamespress.com/SANCTUM-2-ADDS-NEW-SANDBOX-MODE', 'developer', '可对已解锁地图使用沙盒，波次无上限和独立规则。', '只取已上线功能。'),
    reference('COOP', 'Coffee Stain 原生 PC 合作资源补丁', 'https://steamcommunity.com/app/210770/discussions/0/828939163811112253/', 'developer', '合作局资源和塔底座落下，调整塔数量与资源流。', '不在题面依赖早期容易漂移的数值。'),
    reference('PLAY', 'Sanctum 2 PC 单人原篇模式实录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=429468153', 'firsthand_gameplay', '本体地图顺序、正常和挑战模式、波次准备，终章 The End。', '仅取原篇和实际可选项。'),
    reference('MAP', 'PC 本体分区及 Ranks 对照', 'https://sanctum.fandom.com/wiki/Player_Ranks', 'firsthand_gameplay', '设施、岩地、巨树、沼泽四区与原有章节顺序。', '不混 DLC 地图或全扩展升级上限。'),
    reference('PERK', 'PC 正式玩家人物和技能实录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=158096740', 'firsthand_gameplay', 'Skye 二段跳，Rymdskor、弹跳和核心恢复的具体效果。', '只使用初始四人和本体技能。'),
    reference('MODES', 'Windows 原版模式实测', 'https://sanctum.fandom.com/wiki/Game_Modes', 'firsthand_gameplay', '战役有限波次，生存持续增加并可记分，沙盒规则自定。', '不要求排行榜一直联网。'),
    reference('EASTER', 'Steam 本篇 PC 秘密区和六街机实录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=514097708', 'firsthand_gameplay', 'Park 的 Snake、Cliff Lodge 的推箱子、Train Station 的打砖块、Outpost 与 Bio Lab 秘密。', '不教寻找路线或用有问题的榜单调整。'),
    reference('ACH', 'Steam 本体达成记录', 'https://steamcommunity.com/achievements/210770', 'developer', '四人通关 The End、区域和五挑战、秘密区和小游戏。', '不用 DLC 关卡和成就。'),
    reference('OST', 'Coffee Stain 官方原声曲名', 'https://store.steampowered.com/app/335370', 'developer', 'Leonard Hummer、主菜单主题及 Facility、Giant Trees、沼泽的建造和推进曲。', '问本体游戏里放过的曲目，不要求购买 OST。'),
    reference('AUDIO', 'Windows 正式游戏音画实机选项', 'https://www.pcgamingwiki.com/wiki/Sanctum_2', 'firsthand_gameplay', '不同音量滑条，可调第一人称视野。', '只用游戏菜单已有的功能。'),
    reference('DUO', 'PC 本篇具体关卡实玩及画面', 'https://www.youtube.com/watch?v=eorD9AQiAE0', 'firsthand_gameplay', 'Cliff Lodge 两个独立核心。', '不使用线路、武器或攻击建议。'),
    reference('CN', '中文社区本体译名和实机菜单记录', 'https://www.codebay.in/2014/05/sanctum2-cht-mod.html', 'firsthand_gameplay', '繁体用名幽閉聖地2，Steam 商品页简中长评用幽闭圣地2。', '第三方用名，不作为官方语言支持。'),
]


SLOTS = [
    ('这关想换哪位核心守护者', '通过原篇四角和各自游戏手感选择。', [
        ('过完 Park，Bio Lab 已经亮了。你继续用能二段跳的 Skye，还是换 Sweet 看同队另一位角色？', 'STORE CORE PERK MAP',
         [('用 Skye，第一次进新地图先用熟悉的移动', 't'), ('换 Sweet，想趁换场景也试试新人', 'i')]),
        ('四名守护者里，Haigen 和机器人 SiMo 还没玩熟。回一张熟图时，你先带谁去？', 'CORE PERK ACH',
         [('带 Haigen，想把这个人没试玩完的感觉补上', 'p'), ('带 SiMo，四人里最想试这个机器人的操作', 'i')]),
        ('原篇从设施走到了岩地，第一次进 Construction Site。你接着用老角色，还是每换地区就试一位？', 'CORE MAP PLAY',
         [('用老角色，想把注意力放在新地图上', 'r'), ('试一位新人，换区域时一起换感觉更好玩', 'i')]),
    ]),
    ('特长格最后留给谁', '围绕本体二段跳、核心恢复与评级新解锁。', [
        ('特长只剩一个格。你带每波后回核心血的 Resilient Core，还是带能二段跳的 Rymdskor？', 'CORE PERK',
         [('带核心恢复，想看到下一波开始时状态稳一些', 'r'), ('带二段跳，想在地图里多走几个地方', 'w')]),
        ('用 Skye 时已经能跳两段。你把 Rymdskor 也装上试试多一段，还是把格子留给原来常用的特长？', 'PERK CORE',
         [('装上，想用一局看看额外的一跳是什么感觉', 'i'), ('留原来的，这个格子之前就一直用得上', 't')]),
        ('结算刚升了级，解锁一项没用过的特长。你去旧关试它，还是保持原配置接新关？', 'STORE CORE PLAY',
         [('旧关试，地图熟更容易感到新特长差在哪', 'i'), ('继续新关，想先多解锁几页故事', 's')]),
    ]),
    ('这局的规则选故事还是沙盒', '落实可切换的战役、沙盒与独立生存。', [
        ('Giant Trees 那一组图已经开了。想试松一点的建造资源，你改开沙盒，还是用故事规则再玩？', 'CORE SANDBOX SANDLIVE MAP',
         [('开沙盒，把资源放宽了看看能拼成什么样', 'c'), ('打故事，想顺着原来的关卡节奏玩', 't')]),
        ('回到已经解锁的 Park。你开生存看能跑过多少波，还是开有固定结尾的战役？', 'MODES SANDLIVE MAP',
         [('开生存，想看看这张熟图能陪我到哪一波', 'p'), ('开战役，结束时间心里比较有数', 'r')]),
        ('沙盒里能切塔数量上限。你先只把资源调多一点，还是只关上限，留下原资源规则？', 'SANDBOX SANDLIVE MODES',
         [('只调资源，想直接感受多一点资源的变化', 'q'), ('只关上限，想按原资源拼出自己的布局', 'c')]),
    ]),
    ('挑战开关加到哪一档', '选择是否加入本体 Feats of Strength。', [
        ('Facility 已经打完普通故事。你先加一项额外挑战重打一张，还是继续开 Rocky Fields？', 'CORE ACH MAP EASTER',
         [('只开一项，想看看这规则单独有什么影响', 'q'), ('进 Rocky Fields，故事下一段还没见过', 's')]),
        ('准备再玩 Bio Lab。你打开阵亡要等到波次结束的 Hardcore，还是先保留平常的复活规则？', 'CORE PLAY EASTER',
         [('开 Hardcore，想玩一局规则紧一点的', 'k'), ('留原规则，今天想顺一点走完', 'r')]),
        ('朋友想一次打开五个挑战。你跟他从最熟的 Park 起步，还是先过一张没玩过的普通地图？', 'CORE EASTER ACH MAP',
         [('先玩 Park，既然想加难度就从熟图试', 'k'), ('选新图的普通模式，我想一起开新关', 'o')]),
    ]),
    ('下一页漫画先放一放吗', '使用 LOEK III 本体关卡逐页解锁的真实经历。', [
        ('Bio Lab 结束，新漫画页开了。你坐在这儿读完，还是先把 The Gate 打开玩下去？', 'CORE STORE MAP',
         [('读完这页，刚过的这段故事还记得清楚', 's'), ('先去 The Gate，今天还想继续玩下一张图', 'g')]),
        ('Giant Trees 的地图页刚换成沼泽。你先看已经解锁的上一页漫画，还是先进新地区看第一眼的景色？', 'CORE MAP PLAY',
         [('先补漫画，想知道来到这儿前发生了什么', 's'), ('先进沼泽，自己进图看比图卡有意思', 'w')]),
        ('和朋友打完一关，你刚注意到还没有读这段漫画。你请大家等一会儿，还是先行跳过一起进下一张？', 'CORE STORE ACH',
         [('请大家等下，想把等会儿剧情接起来', 's'), ('先一起走，自己以后再回来看漫画', 'o')]),
    ]),
    ('这张图的街机和秘密先看哪样', '使用原篇各自不同的虚构场景、小游戏和所在关卡。', [
        ('回到 Park，在 Diamond Pick 见到一台 Snake 街机。你停下玩一把，还是去下一张还没过的任务？', 'EASTER ACH MAP',
         [('玩一把贪吃蛇，没想到关卡里还有这个', 'i'), ('先接任务，今天想先走完这一段', 'g')]),
        ('Cliff Lodge 里发现了推箱子。你留在这里连着过几题，还是先把这关的正常通关做完？', 'EASTER ACH DUO',
         [('先玩推箱子，想看看小游戏有几种题', 'q'), ('先打主关，推箱子可以下次再来', 'g')]),
        ('你已经玩过 Train Station 的打砖块。今天是去把破关记录补上，还是回 Bio Lab 找从没见过的秘密房？', 'EASTER ACH MAP',
         [('补打砖块，知道差一点就可以做完了', 'p'), ('找秘密房，前一次跑这张图时没有去过', 'w')]),
    ]),
    ('合作一段要怎么安排', '用队伍资源页、局内准备阶段和最多四人原篇模式。', [
        ('在 Cliff Lodge 两个核心的合作局里，队伍页能看大家剩下的资源。你们先对一下各自的余额，还是按现有分工直接准备？', 'SANDBOX COOP CORE DUO',
         [('先对余额，想知道这轮谁的东西还没用', 'q'), ('按分工继续，大家选的活都心里有数', 'o')]),
        ('朋友只熟 Park，你已经玩到岩地了。你带他回 Park 试一次配合，还是直接邀他看已能开的新图？', 'CORE STORE MAP',
         [('回 Park，至少两个人都知道自己在哪儿', 'r'), ('去新图，有人一起第一次看会更好玩', 'o')]),
        ('已经可以玩 The End，朋友有两位还没上线。你等齐四人一起开，还是自己先到本篇结尾？', 'CORE ACH PLAY',
         [('等齐，想和大家一起看到这段收尾', 'o'), ('自己先去，已经惦记故事最后怎么收尾了', 's')]),
    ]),
    ('准备阶段想多留一点时间吗', '将游戏内建造格、等待与模拟光效音乐变成取舍。', [
        ('建造阶段还剩几个底座。你先按喜欢的形状把几格摆出来，还是留着下个准备阶段再用？', 'STORE COOP SANDBOX',
         [('摆几格，想先看看游戏里的形状接起来怎样', 'c'), ('留到下次，下个阶段看情况还有地方改', 'y')]),
        ('Giant Trees 进建造阶段后音乐换了。你先多待一会儿听这一段，还是一准备好就开下一波？', 'OST STORE PLAY',
         [('多待一会，平时很少把这段听完整', 'c'), ('看见准备好就开，手头这段更想继续玩', 'g')]),
        ('第一视角进 Park 后觉得眼前空间太窄。你先到菜单调大视野，还是把这关过了再决定需不需要改？', 'AUDIO CORE PLAY',
         [('先改一下，想把眼前多一点地图纳进来', 'r'), ('先打完，喜欢先试几次再决定要不要换', 'p')]),
    ]),
    ('第一次记住了哪一页', '回忆设施、巨树和 The End 的具体展开。', [
        ('第一次过设施这一章，你先想到最早看到的蓝色供氧核心，还是过图解锁的那一页漫画？', 'STORE CORE MAP',
         [('那颗大核心，一看到就知道是这款游戏', 'w'), ('漫画，让我开始想知道这些人后来怎样', 's')]),
        ('第一次进 Giant Trees 时，你更记得大树和车站的高度，还是听见建造阶段的音乐变了？', 'MAP PLAY OST',
         [('记得画面，站在图里才觉得树是真的大', 'w'), ('记得音乐，这一区是听着旋律认出来的', 'c')]),
        ('过了本篇 The End，你更记得和队友一起走到终章，还是读完 LOEK III 这段自己的感受？', 'CORE ACH PLAY',
         [('和队友做到最后，平时很少几个人一直玩完', 'o'), ('记得剧情，很久之后还会想起那篇漫画', 's')]),
    ]),
    ('哪一项挑战更让你想起那局', '回看高挑战、长局和尝试规则时的不同记忆。', [
        ('一张旧图终于开着五项挑战过了。你更记得最后终于通关，还是开关全亮后原来的图玩着也像新图？', 'CORE ACH EASTER',
         [('终于通关，前几次卡的地方这次过去了', 'p'), ('像换了张图，之前没想到新规则差这么多', 'i')]),
        ('你和朋友玩过有计分的生存。你记得更牢的是坚持到了哪一波，还是中途大家接手准备的默契？', 'MODES CORE SANDBOX',
         [('波数，那一场之前都没到过这里', 'p'), ('默契，到后来谁在忙什么不用再问了', 'o')]),
        ('关闭沙盒塔上限后，你更满意自己终于能把想好的形状全摆上，还是终于看出了上限为什么会左右玩法？', 'SANDBOX SANDLIVE MODES',
         [('把形状摆完，玩这一把就是为了做那张图', 'c'), ('看懂差别，回故事模式时更能理解原规则', 'q')]),
    ]),
    ('原来关卡还有这些小东西', '回顾确切的街机、隐蔽房间和彩蛋。', [
        ('在 Park 听着酒吧里的音乐找到 Snake，你更记得那台街机的分数，还是地图里突然有了像酒吧这种生活角落？', 'EASTER ACH OST',
         [('记得分数，当时多试了几次才满意', 'p'), ('记得酒吧，原来这张图还藏着挺具体的地方', 'w')]),
        ('第一次翻进 Bio Lab 的秘密区，你更记得推开那道门，还是拿到 Lab Rat 时才觉得找对了？', 'EASTER ACH',
         [('记得门，想了半天才发现这里原来能进', 'w'), ('记得成就，看到记录才有事情做成的感觉', 'b')]),
        ('车站的打砖块和山间小屋的推箱子都玩过。你现在更想再玩哪一个？', 'EASTER MAP DUO',
         [('打砖块，喜欢看一整墙块慢慢变少', 'g'), ('推箱子，几步想清楚后按自己那套做挺有意思', 'q')]),
    ]),
    ('为什么又用回这一位角色', '用原篇移动、外形和合作时新特长复盘。', [
        ('换过几个角色后又回到 Skye。更常让你想起她的是多跳一下的手感，还是她在连环漫画里的出场？', 'CORE STORE PERK',
         [('更记得跳起来，别的角色得另想走法', 'i'), ('更记得漫画，从设施往下玩总会等她说话', 's')]),
        ('第一次选 SiMo 进场，你更记得队伍里多了机器人，还是自己终于熟悉了一种和平时不同的角色？', 'CORE PERK ACH',
         [('记得队伍样子，原来四个人差得这么明显', 'c'), ('记得渐渐熟悉，刚开始觉得挺不习惯', 'p')]),
        ('队友装了能给核心恢复的特长。你回想较深的是一波结束后核心回了一点，还是开局前大家商量各带什么？', 'PERK CORE COOP',
         [('核心恢复，第一次明白那项配装实际做了什么', 'q'), ('开前商量，几个常用配置放一起刚好补上', 'o')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《幽闭圣地2》本篇作答。合作、挑战或街机未经历可继续换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.sanctum-2', '幽闭圣地2', ['steam-210770'],
    'Steam Windows 原篇（public 780592）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam 官方英文 Sanctum 2，未附官方中文界面；中文社区有《幽闭圣地2》，Steam 简中评测 245 条。',
           '原篇四守护者、LOEK III 本地漫画、建造、街机与 PC 模式。',
           '只用此前已体验的单人、合作、挑战或沙盒实际功能。扩展角色、独立付费地图、原声购买和已停用网页不是情境要求。'),
)]
