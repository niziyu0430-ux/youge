"""Wolfenstein: The Old Blood (Steam Windows standalone prequel, 350080)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('WO320_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：Wolfenstein: The Old Blood',
            'https://store.steampowered.com/app/350080/Wolfenstein_The_Old_Blood/?l=schinese',
            'official_product', '2015 MachineGames Windows 单人、独立前传和章节背景',
            '只写 350080 国际版；商店中不含内置简中。'),
    _source('CN', 'Acer 简中知识库使用的 PC 名称',
            'https://community.acer.com/cn/kb/articles/6757-%E5%BE%B7%E5%86%9B%E6%80%BB%E9%83%A8%E6%97%A7%E8%A1%80%E8%84%89-%E5%AD%98%E6%A1%A3%E4%BD%8D%E7%BD%AE%E5%9C%A8',
            'firsthand_gameplay_reference', '德军总部旧血脉为现有中文名称',
            '只用于标题辨认。'),
    _source('DEV', 'Bethesda：虚构 1946 年和独立前传背景',
            'https://help.bethesda.net/app/answers/detail/a_id/28733/~/when-does-wolfenstein%3A-the-old-blood-take-place%3F',
            'official_product', 'B.J.、巴伐利亚以及两部相连故事', '背景仅描述游戏架空设定。'),
    _source('CHAPTER', 'Bethesda 官方预告：鲁迪篇、海尔嘉篇',
            'https://www.youtube.com/watch?v=LDgaGHXlYhU', 'official_product',
            '城堡、鲁迪、沃尔夫堡、海尔嘉发掘和两篇八章', '不用武器与战斗片段。'),
    _source('MENU', 'Bethesda PC 手册：主菜单、章节、统计与挑战',
            'https://assets.ctfassets.net/rporu91m20dc/4voy9DtWJic0KY8Oa60YyE/c7e92284054d7a7af7b9cdbd1ff22945/manual_wolf-tob_pc_en-us.pdf#page=3',
            'official_manual', '继续、新游戏、重玩章节、挑战、附加与选项', '只取普通 PC 菜单。'),
    _source('JOURNAL', 'Bethesda PC 手册：游戏内日志',
            'https://assets.ctfassets.net/rporu91m20dc/4voy9DtWJic0KY8Oa60YyE/c7e92284054d7a7af7b9cdbd1ff22945/manual_wolf-tob_pc_en-us.pdf#page=4',
            'official_manual', '剧情目标、收藏、已见教学、能力状态', '不涉及对抗或绕开警戒。'),
    _source('RUN', 'Windows 全流程实录',
            'https://www.youtube.com/watch?v=KIQrouq7NxI', 'firsthand_gameplay_reference',
            '登场、城堡、帕德博恩酒馆、皮帕、沃尔夫堡、废墟和发掘地过场',
            '只取角色、环境和普通游戏选择。'),
    _source('LETTERS', 'Steam 同版八章收藏实玩记录',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3149311830&l=english',
            'firsthand_gameplay_reference', '信件地点、金条、梦魇入口、挑战场景名与奖牌',
            '不用游戏中的对抗、出入手段或危害技法。'),
    _source('COLLECT', 'PowerPyx 实玩：章节列表的信件、金条与梦魇记录',
            'https://www.powerpyx.com/guide/wolfenstein-the-old-blood-all-collectible-locations-guide-gold-items-nightmare-levels-letters.html',
            'firsthand_gameplay_reference', '独立收藏只捡一次|可回章节补|具体信件与章节记录',
            '不把梦魇的旧银币和主线金条混算。'),
    _source('RETRO', 'Steam PC 实玩：梦魇中的像素地图与旧银币',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=509836028',
            'firsthand_gameplay_reference', '九个梦魇、旧银币、旅馆床垫和不同像素地图',
            '不提供迷宫解法或战斗路线。'),
    _source('GALLERY', 'PC 游戏截图：角色和概念美术实证',
            'https://www.mobygames.com/game/72602/wolfenstein-the-old-blood/screenshots/',
            'firsthand_gameplay_reference', '游戏内可查看角色和概念图|多处单人场景',
            '采用 PC 版截图，只用于界面与画面。'),
    _source('BRANCH', 'PowerPyx 本体分支与章节挑战实玩',
            'https://www.powerpyx.com/guides/wolfenstein_the_old_blood.html',
            'firsthand_gameplay_reference', '废墟凯斯勒/安妮特二选一、完成同章可换分支、挑战奖牌',
            '不描述营救路径和现实操作。'),
    _source('ACH', 'Steam 本体成就',
            'https://steamcommunity.com/achievements/350080', 'official_product',
            '第六章的两个选择成就、梦魇、所有信件、全部金条与挑战奖励', '仅取成就表明确支持的判定。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['WO320_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam《旧血脉》玩过的游戏画面与菜单作答。没经历过可换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'wolfensteinoldbloodpc320', '德军总部：旧血脉', ['steam-350080'],
    'MachineGames 2015 年的 Wolfenstein: The Old Blood，Steam Windows 单人独立前传。',
    [
        _slot(1, '捡到信先读还是往前', '区分阅读人物细节、继续主要目标与找收集。', [
            ('序章桌上有海尔嘉来信', '阿尔卑斯序章看到桌上的海尔嘉来信。你会打开日志先读，还是先跟韦斯利继续走？', 'PC CN LETTERS JOURNAL RUN',
             [('先读，想知道海尔嘉已经查到了什么', 's'), ('先继续和韦斯利的任务，信稍后再翻', 'g')]),
            ('酒馆下面的苏菲信', '帕德博恩酒馆下，船已经能坐了。桌上还有苏菲的信，你会多停一下吗？', 'LETTERS COLLECT RUN',
             [('停一下看信，想知道镇上别的人怎么过', 'r'), ('先上船，想看看下一章会到哪里', 'w')]),
            ('海尔嘉房间两份不同文件', '在沃尔夫堡酒馆进了海尔嘉的房间。你先找她的文件夹，还是先读另一封信？', 'CHAPTER LETTERS RUN',
             [('先拿文件夹，完成这一章的事', 'g'), ('先拿窗边的信，看看写了什么', 's')]),
        ]),
        _slot(2, '看到一次梦魇机会', '观察愿意留在主线，还是接受像素关的节奏变化。', [
            ('酒馆楼梯上的旧床垫', '安妮特刚带你进酒馆，楼梯上有张能互动的床垫。你现在想试吗？', 'RETRO RUN LETTERS',
             [('试一下，想看看像素梦魇是什么样', 'i'), ('先去见凯斯勒，想听他怎么说', 'r')]),
            ('鱼货车边的梦魇', '在沃尔夫堡看到鱼货车旁那张床垫，你会现在进去，还是接着去找皮帕？', 'RETRO LETTERS COLLECT',
             [('进一次，这次想先把隐藏关玩掉', 'c'), ('接着去找皮帕，想先看她登场', 's')]),
            ('废墟码头的可互动床垫', '玩到废墟的木栈道，那里也有床垫。你会马上进梦魇，还是把这段故事先看完？', 'RETRO LETTERS COLLECT',
             [('先玩木栈道旁的梦魇', 'i'), ('继续废墟章节，想先知道镇上接着怎样', 's')]),
        ]),
        _slot(3, '像素关里拿到一点东西之后', '区分收旧银和尽快完成当前梦魇。', [
            ('阿尔卑斯序章梦魇选停留', '序章的像素梦魇里捡到第一块旧银。你会接着在房间里找，还是只想早点通过？', 'RETRO COLLECT ACH',
             [('多转几间房，想把旧银收得更全', 'c'), ('专心把这次梦魇走完', 'g')]),
            ('码头梦魇房间未查看', '码头梦魇里，有些像素小房间还没看。碰到出口以后，你会先出去吗？', 'RETRO COLLECT',
             [('先回头，看看刚才漏了几间小房', 'w'), ('先出去，想接着玩原来那一章', 'g')]),
            ('旧镇梦魇第二次进入', '第二次进旧镇梦魇，你会按上次记住的路线走，还是专门拐进新房间？', 'RETRO ACH LETTERS',
             [('重走记得的路，看看自己还顺不顺', 't'), ('拐到上次没看的房间', 'w')]),
        ]),
        _slot(4, '章内进度现在查不查', '观察借界面确认已收、读任务和观察景物。', [
            ('码头的一段还差金条', '码头刚捡到一块金条。你会打开收藏页核对，还是继续往前找？', 'JOURNAL COLLECT LETTERS',
             [('展开收藏页，看看已经捡到哪些', 'y'), ('先接着走，沿路看到再捡', 'w')]),
            ('从帕德博恩离开前翻记事', '要离开帕德博恩前，日志里还能看目前目标和已找到的信。你先开哪页？', 'JOURNAL LETTERS RUN',
             [('看任务目标，把眼下要去的地方记住', 'g'), ('看已经捡过的信，把人物的关系再理一下', 's')]),
            ('旧镇的角色和手边发现', '旧镇这一章捡到海尔穆特的信后，你先翻这封信，还是继续去看新见到的街景？', 'JOURNAL LETTERS COLLECT',
             [('去收藏页，把信里那件事读完', 's'), ('接着走，看看旧镇另一头什么样', 'w')]),
        ]),
        _slot(5, '看得见的两件东西先留哪样', '观察收集、读内容与看场景。', [
            ('皮帕房间里的韦斯利信', '在皮帕的房间，韦斯利的信和一块金条都能取。手先伸向哪边？', 'LETTERS RUN COLLECT',
             [('拿信，想知道韦斯利留下了什么', 's'), ('先拿金条，看看这章的收藏进度', 'c')]),
            ('城堡壁炉里的一封信', '城堡走到壁炉边拿到英格丽德的信，你会停下来读完，还是先去看看另一间？', 'LETTERS JOURNAL COLLECT',
             [('先读，想知道鲁迪家里的人怎么想', 'r'), ('去另一间看看，晚点从日志读信', 'w')]),
            ('发掘篇的奥托书信', '发掘篇捡到奥托的信，你会先读这一封，还是回头补刚看到的金条？', 'LETTERS COLLECT CHAPTER',
             [('先读奥托的信，看看遗址有什么前因', 's'), ('回去把那块金条捡了，再慢慢读', 'c')]),
        ]),
        _slot(6, '从主菜单回哪一段', '比较回味剧情、补完收藏和保留眼下进度。', [
            ('两篇都已玩到想重回第一篇', '两个篇章都打过了，你更想从章节菜单回城堡，还是回沃尔夫堡？', 'MENU DEV CHAPTER RUN',
             [('回城堡，多看看古堡的大厅和档案', 'a'), ('回沃尔夫堡，把后半的考古故事串起来', 's')]),
            ('主线未结束却惦记漏掉的信', '停在旧镇的章节，前面城堡的信有遗漏。再打开游戏，你点继续还是点章节？', 'MENU COLLECT',
             [('点继续，把旧镇这一段先走完', 'g'), ('点章节回城堡，把错过的信补上', 'c')]),
            ('废墟章节两条人物分支', '第六章选过凯斯勒，也已经打完。你会重玩去选安妮特，还是继续下一章？', 'MENU BRANCH ACH',
             [('重开第六章，想看安妮特那边的故事', 'r'), ('先把已经选出的线路玩到底', 'g')]),
        ]),
        _slot(7, '玩完一章后看哪项反馈', '比较挑战个人记录、留意收藏差距和欣赏画面。', [
            ('挑战里的监狱码头奖牌', '挑战模式开了监狱码头，你已经拿到银牌。你会接着试金牌，还是先开别的场景？', 'MENU LETTERS BRANCH',
             [('留在这一关，想把银牌变金牌', 'k'), ('开别的场景，看看换关以后什么样', 'w')]),
            ('手册菜单里看统计或概念图', '沃尔夫堡打完回到附加内容，你先看本次统计，还是想看看解锁的概念图？', 'MENU GALLERY RUN',
             [('先看统计，知道这次玩成什么样', 'f'), ('先看概念图，想看小镇原先的设计', 'a')]),
            ('前半故事后的挑战选择', '前半篇结束，菜单里已开放研究中心挑战。你会先试一轮，还是继续第二篇？', 'MENU LETTERS CHAPTER',
             [('先试挑战，看自己这轮能拿什么牌', 'k'), ('先继续，看看海尔嘉去的小镇', 's')]),
        ]),
        _slot(8, '真正分岔或回看时挑哪一边', '观察对人的关注、不同叙事方向和整理习惯。', [
            ('废墟首次遇到安妮特和凯斯勒分岔', '第一次玩到废墟的分岔，只能先去找一位。你选安妮特，还是凯斯勒？', 'BRANCH ACH RUN',
             [('去找安妮特，想看看她接下来能去哪', 'r'), ('去找凯斯勒，想知道他还能怎样帮小镇', 's')]),
            ('城堡结束在附加里再看角色', '城堡已走完，附加收藏里能看角色和美术。你想先点角色档案，还是概念图？', 'MENU GALLERY CHAPTER',
             [('先看角色资料，弄清第一篇里几个人的来历', 'r'), ('先看概念图，多看几眼城堡的空间', 'a')]),
            ('重玩发掘前的章节难度框', '从章节菜单重玩发掘篇，你会挑稍轻松的难度仔细看环境，还是照上次设置？', 'MENU BRANCH COLLECT',
             [('换轻松点，想把注意力留给场景细节', 'a'), ('用原来那档，想看看看自己有没有进步', 't')]),
        ]),
        _slot(9, '故事记住哪个人', '分辨人物互动、当时的氛围与情节悬念。', [
            ('第一次在酒馆看见安妮特和凯斯勒', '第一次到帕德博恩酒馆，你更记得安妮特来迎接，还是凯斯勒随后说的话？', 'RUN LETTERS',
             [('更记得被安妮特领进去的那一刻', 'r'), ('记得凯斯勒说完后，故事的目标变了', 's')]),
            ('在沃尔夫堡见到皮帕', '沃尔夫堡的皮帕登场那段，你更记得她和B.J.说话，还是房间里摆着的东西？', 'RUN LETTERS',
             [('更记得他们原来就熟识的样子', 'r'), ('更记得低矮房间里那些家用摆设', 'a')]),
            ('海尔嘉推进发掘的不同印象', '看完海尔嘉的后半篇，你更好奇她为什么不肯停，还是遗址原本发生过什么？', 'CHAPTER DEV RUN',
             [('想知道海尔嘉是怎么走到这一步的', 'r'), ('更想知道遗址和那些书信的来历', 's')]),
        ]),
        _slot(10, '哪个地方想再看一眼', '区分画面、声音与结构的印象。', [
            ('远看蒂罗尔群山和古堡外墙', '序章里远处的阿尔卑斯山和面前的城堡同时出现，你先想起哪一边？', 'DEV CHAPTER RUN GALLERY',
             [('远处的山，游戏开场一下就有了地方感', 'a'), ('城堡外墙，想起后来在里面跑过好几个地方', 'w')]),
            ('缆车一段的车厢和高处环境', '记得离开城堡的缆车那段时，你更在意车厢的晃动，还是窗外的山？', 'RUN LETTERS GALLERY',
             [('更记得晃起来以后那段节奏', 't'), ('更记得从高处望出去的山景', 'a')]),
            ('先后两章都到过的沃尔夫堡', '先逛到沃尔夫堡，再走一遍废墟。你最想看同一处变了什么，还是回来读人物的信？', 'RUN LETTERS COLLECT',
             [('看原来那条街在后半变成什么样', 'p'), ('重读留信的人都说了什么', 's')]),
        ]),
        _slot(11, '最想带走哪一点收藏体验', '区分收齐、回味复古和阅读补充背景。', [
            ('梦魇与现代画面切换印象', '第一次从本篇切到像素梦魇，你留意的是画风一下变了，还是迷宫走法变了？', 'RETRO GALLERY COLLECT',
             [('先想到颜色和像素一下都换了', 'a'), ('先想到像素迷宫需要重新认路', 'w')]),
            ('九段梦魇的收藏与像素', '补过好几次梦魇以后，你更喜欢集旧银的过程，还是看到每一关保留的旧画面？', 'RETRO ACH COLLECT',
             [('更喜欢看自己又找到了几块旧银', 'c'), ('更喜欢看每次梦魇的老式美术', 'a')]),
            ('书信完整才能串起来', '故事看完再翻十封信，你觉得最值得的是收齐，还是靠它们多看懂几个人？', 'LETTERS ACH JOURNAL',
             [('看到信件列表终于填满时更满足', 'c'), ('我更在意信补全了人物过去的什么', 'r')]),
        ]),
        _slot(12, '通关后还想重回哪里', '区分复练、看不同角色结果和重新整理故事。', [
            ('挑战镀金后的选择动机', '主线看完，挑战模式也拿过几块金牌。最想重温的是记分那一刻，还是章节本身？', 'MENU BRANCH ACH',
             [('想再看这次分数能不能超过上次', 'k'), ('想回章节重看看熟悉的地方', 'w')]),
            ('回想第一次选另一个人物', '两个废墟分支都看过后，你更挂念第一次没来得及找的人，还是想比较两段对话？', 'BRANCH RUN ACH',
             [('还在想第一次没选的那个人后来怎样了', 'r'), ('更想比较之后说话和过场哪里不同', 'p')]),
            ('在旧血脉片尾看到前传的作用', '《旧血脉》片尾接上《新秩序》前的故事。你更想再看序章，还是重读最后收到的线索？', 'PC DEV CHAPTER RUN',
             [('回阿尔卑斯重看开头怎么铺垫', 's'), ('再想想旧血脉给后面的故事留了什么', 'p')]),
        ]),
    ],
)]
