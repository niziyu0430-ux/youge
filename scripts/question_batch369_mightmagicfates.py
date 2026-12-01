from question_authoring import SIGNALS, pack


PREFIX = 'MMCARD'
NEWS = 'https://steamcommunity.com/app/3918850/allnews/?l=schinese'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', '育碧 Steam 简中正式版', 'https://store.steampowered.com/app/3918850/?l=schinese', 'official_store', 'Windows、简中名、牌种、英雄局内成长、模式。', '限 Steam 3918850。'),
    reference('BUILD', 'Steam 正式 Windows 分支', 'https://steamdb.info/app/3918850/depots/', 'platform_metadata', '公开分支 26951917，原生 Windows。', '仅支持版本身份。'),
    reference('LAUNCH', '育碧简中正式版发行与新功能', NEWS, 'developer', '首章命运之海岛屿、Slava、Sandro；制卡、粉碎、闪卡、动态卡，与既有战斗记录、玩家资料、成就、任务。', '限已发售内容。'),
    reference('FORGE', 'Forge Your Legend 正式更新记录', 'https://steamdb.info/patchnotes/26815986/', 'developer', '剧情战役第一章与制卡系统正式上线。', '只采用已上线功能。'),
    reference('FACTION', 'Ubisoft 世界观及六阵营介绍', 'https://www.mightandmagicfates.com/content/lore', 'developer', '圣堂系 Slava、学院系 Nür 与构装体和灯神、墓园 Sandro 等角色与阵营。', '仅作角色和阵营身份来源，不推测未开放阵营。'),
    reference('TYPES', 'Ubisoft 官方五种卡说明', 'https://ubisoft-mobile.helpshift.com/hc/en/60-might-magic-the-card-game/faq/2429-what-are-the-different-types-of-cards/', 'developer', '英雄、生物、法术、建筑与神器的用途。', '匹配 Steam 同一游戏的牌种。'),
    reference('UNLOCK', 'Ubisoft 官方卡牌解锁说明', 'https://ubisoft-mobile.helpshift.com/hc/en/60-might-magic-the-card-game/faq/2430-how-do-i-unlock-more-cards/', 'developer', '新卡可随任务和进度解锁。', '制卡细节以正式版公告为准。'),
    reference('PILOT', 'Steam Windows 牌组、对局资源与匹配实测', 'https://steamcommunity.com/app/3918850/discussions/0/748296282477689545/', 'firsthand_gameplay', '金币由手牌产生、可换牌、跨阵营制约、中立牌、升阶二选一和好友邀请。', '只采用共通局内机制，舍弃早期牌池、赛季和价格信息。'),
    reference('TABLE', '实际牌桌布局、金币与卡面记录', 'https://mmfwiki.com/', 'firsthand_gameplay', '建筑与生物共用五格、金币产出与费用分列、混阵营金币减少、阵营英雄与神器。', '只采用与官方及 Steam 实测相合的基础规则。'),
    reference('NUR', 'Windows 学院 Nür 实机', 'https://www.youtube.com/watch?v=snFKkIyNxm8', 'firsthand_gameplay', 'Nür 的天赋选择与学院神器／灯神牌组。', '不采用早期牌面数值。'),
    reference('POOL', '官方 Unbound 与炼狱更新', NEWS, 'developer', '竞技取消轮换；Jezebeth、Giovanni 等英雄和返场卡可选。', '只问长期开放的牌池，限定已认识英雄。'),
    reference('MAIN', 'Ubisoft 游戏主页玩法总览', 'https://www.mightandmagicfates.com/', 'developer', '阵营各有风格，独立牌组，成套收藏。', '以 Steam 正式客户端和正式公告确认体验。'),
]


SLOTS = [
    ('打开客户端先玩什么', '战役、匹配和英雄入口各换一种有限时间里的安排。', [
        ('今晚只够玩一会儿。你会先跟 Slava 出海，还是拿熟悉的牌组打一局？', 'LAUNCH FORGE PILOT',
         [('进战役，想看看群岛上的故事', 's'), ('开一局，手里这套牌正想再磨一磨', 't')]),
        ('你刚组出第一套跨阵营牌。第一次上桌，先找好友约一局，还是自己进休闲匹配？', 'PILOT TABLE MAIN',
         [('找好友，可以边打边聊哪张牌好用', 'o'), ('去休闲匹配，想遇到没见过的牌组', 'w')]),
        ('准备开一套新牌。会选认识的 Slava，还是先看 Nür 的学院牌？', 'FACTION NUR PC',
         [('用 Slava，想按熟悉的英雄重新组套牌', 'r'), ('看 Nür，想试试学院那套联动', 'i')]),
    ]),
    ('命运之海怎么逛', '限定已发布的首章，牌组、剧情和路线取舍不用操作答案。', [
        ('命运之海第一章能走不止一条岛路。你会接着追 Sandro 的线索，还是先看旁边的岛？', 'LAUNCH FORGE',
         [('追线索，想知道 Sandro 在筹划什么', 's'), ('先看旁边，海图刚开想多走两处', 'w')]),
        ('准备第一次打开单人战役。你想先跟 Slava 入场看剧情，还是先认识他所在阵营的牌？', 'LAUNCH FACTION TYPES',
         [('先看故事，边玩边认识他的牌', 'r'), ('先看牌组，想知道阵营里哪些牌能搭起来', 'b')]),
        ('刚看完群岛一段故事。你准备再走一个岛，还是回首页组一套这段里喜欢的阵营？', 'LAUNCH FORGE MAIN',
         [('继续出海，想把这一段剧情接起来', 's'), ('回去组牌，让这段里喜欢的角色也进我的收藏', 'c')]),
    ]),
    ('牌槽留给什么', '不同来源卡形成实际组牌取舍，绕开随时改动的卡值。', [
        ('学院牌里差一个效果。加外阵营牌能补上，金币产出会降。你愿意加吗？', 'TABLE PILOT NUR',
         [('愿意，先试试多了这个效果能做什么', 'i'), ('维持学院牌，想让每轮金币稳定点', 'y')]),
        ('你给 Nür 组牌，神器和生物都想加，但只想动一个牌位。你会留哪类？', 'NUR TYPES PILOT',
         [('放神器，看看能不能把英雄路线做得更明显', 'b'), ('放生物，想多试一种场上搭配', 'i')]),
        ('旧牌退出竞技后又回来了。你先恢复一套以前喜欢的组合，还是顺手把它拆开重组？', 'POOL MAIN',
         [('按原样组回来，想找回那套熟悉的手感', 'h'), ('拆开重组，想看看它现在还能接上谁', 'b')]),
    ]),
    ('拿到手牌怎么取舍', '比较局内金币、五格共享和保留换牌三种实际约束。', [
        ('手牌刚好有两种花金币的办法。你会打出一张大牌，还是分给两张小牌？', 'PILOT TABLE TYPES',
         [('出大牌，想先看到核心牌上桌', 'q'), ('出两张小牌，想让牌之间先搭起来', 'b')]),
        ('桌上只剩一个空位。你手里有一个建筑和一个生物，哪个先占位置？', 'TABLE PILOT TYPES',
         [('下建筑，想多一个后来能用的效果', 'y'), ('下生物，先看看它能和场上哪张牌搭', 'i')]),
        ('换牌前，手里有张本轮用不起的高费牌。它是想玩的组合的一环，你会留下还是换掉？', 'PILOT TABLE',
         [('留着，想留住这套组合的机会', 'b'), ('换掉，先把这轮金币用起来', 'q')]),
    ]),
    ('让英雄走哪条路', '英雄等级的临场选择与牌组入口都是独立场景。', [
        ('Nür 升级时，一个天赋贴神器牌，另一个能换个打法。你选哪个？', 'PC NUR PILOT',
         [('选神器路线，跟手里的牌更搭', 'b'), ('试另一个，这局想看差别有多大', 'i')]),
        ('Giovanni 已经解锁，Sandro 的牌也早就顺手了。今晚你想拿谁出牌？', 'POOL FACTION PC',
         [('试 Giovanni，想熟悉另一个墓园英雄', 'w'), ('继续 Sandro，先把老组合打得更稳', 't')]),
        ('选牌时看见 Jezebeth。你会保留熟悉的卡试她，还是照着她的方向重组？', 'POOL MAIN PC',
         [('先留几张熟悉的牌，方便看出英雄的差别', 'f'), ('重组，想看看整套炼狱牌能走多远', 'b')]),
    ]),
    ('制卡材料怎么用', '粉碎、功能制卡和外观升级分别给出资源决策。', [
        ('材料够补一张缺的牌，也够把喜爱的牌做成闪卡。你先做哪个？', 'LAUNCH FORGE',
         [('补缺牌，想让刚组一半的牌组能用', 'g'), ('先做闪卡，喜欢那张牌在桌上亮起来', 'a')]),
        ('有几张目前没上过桌的卡。你先粉碎换材料，还是留下来给下一套牌试用？', 'LAUNCH FORGE MAIN',
         [('粉碎，优先把已经开始的牌组补完', 'q'), ('留下，总觉得还能在另一套里派上用场', 'i')]),
        ('想做动态卡。你会选每局都常见的牌，还是平时很少用、但画面最喜欢的那张？', 'LAUNCH FORGE',
         [('选常用牌，想在每局里都看得到', 'h'), ('选最喜欢的画面，偶尔抽到也开心', 'a')]),
    ]),
    ('进度入口先打开哪个', '任务、资料页、卡牌收藏各有具体验证。', [
        ('有个任务快做完，新阵营的牌也已能看。上线后你先补任务，还是先翻新牌？', 'LAUNCH UNLOCK POOL',
         [('补任务，先把这条进度结掉', 'q'), ('翻新牌，想看能不能组一种没用过的套路', 'i')]),
        ('玩家资料能改样式。玩久了你会换成最近玩得最多的阵营，还是留着第一次选的风格？', 'LAUNCH MAIN',
         [('跟着现在的阵营换，资料看上去和我常玩的一样', 'a'), ('留第一次的风格，打开资料还是觉得亲切', 'h')]),
        ('收藏里翻到一张好看的建筑牌，却暂时没有牌组用它。你会照它组一套，还是留在收藏里？', 'MAIN TYPES LAUNCH',
         [('拿它当起点，试着给建筑凑出一套牌', 'b'), ('先收好，收藏里也想有几张只因喜欢才留的牌', 'c')]),
    ]),
    ('打完一局之后做什么', '战斗记录、对局模式和结算进度分别用于复盘。', [
        ('刚输了一盘。你会打开战斗记录对照最近几局，还是沿用这套牌再打一盘？', 'LAUNCH PILOT',
         [('对照记录，想弄清是不是只有这一局没打好', 'f'), ('再打一盘，先多试一回再决定要不要改', 't')]),
        ('一套新牌已经组好。先拿去休闲试几轮，还是直接进排位看它能打到哪？', 'PILOT POOL TABLE',
         [('先休闲，想知道哪几张能真的接起来', 't'), ('进排位，想用实际段位看结果', 'k')]),
        ('好友刚用一套意外的阵营组合赢了你。下一盘你是向他借个思路，还是继续试自己的组法？', 'PILOT TABLE MAIN',
         [('听他讲讲，想弄清没想到的牌怎么搭', 'o'), ('保留自己的组法，想多试一次再动牌', 't')]),
    ]),
    ('英雄与故事哪里最入心', '命运之海第一章、桌面英雄和阵营美术提供不同回忆。', [
        ('跟 Slava 走过群岛后，你还记得 Sandro 那条线多些，还是打开海图时终于能自己选岛的感觉？', 'LAUNCH FORGE FACTION',
         [('Sandro 那条线，想知道他后来还有什么没说', 's'), ('打开海图，看到岛屿就想自己开过去', 'w')]),
        ('学院的构装体和灯神上桌时，吸引你的是插画，还是它们可以与 Nür 搭在一起？', 'NUR FACTION MAIN',
         [('插画，这些牌摆出来就是我喜欢的样子', 'a'), ('配起来的效果，牌单看没感觉，上桌才懂', 'b')]),
        ('用过多位英雄后，最想记住的是一位英雄在世界里的身份，还是他升阶后的手感？', 'PC FACTION PILOT',
         [('那个身份，玩的时候会跟着它来选牌', 'r'), ('升阶的手感，换英雄后同一套牌也会变', 'f')]),
    ]),
    ('收进来的牌留下什么印象', '闪卡、分解和旧牌回归各对应不同的收集理由。', [
        ('第一次做出喜欢的闪卡，你更在意细节终于看清了，还是收藏里多了想补的那一张？', 'LAUNCH FORGE MAIN',
         [('画面细节，用牌时就想多看一会儿', 'a'), ('收齐一张，知道下一张该找什么特别满足', 'c')]),
        ('粉碎卡牌再做出缺牌后，你最记得亲手配齐牌组，还是一张闲置卡终于换到了用途？', 'LAUNCH FORGE',
         [('牌组终于成形，可以去试一直想做的组合', 'b'), ('闲置卡换来了用途，整理收藏变得有意思', 'y')]),
        ('取消轮换后，重看到老牌时你在意的是旧组合又能玩，还是能把它与新牌拼起来？', 'POOL MAIN',
         [('旧组合，打起来像回到刚认识这套牌的时候', 'h'), ('配新牌，想看看早就认识的牌还能怎么用', 'i')]),
    ]),
    ('这局是在哪一刻顺起来的', '实际金币、天赋及记录对应可回忆的反馈。', [
        ('几轮里你终于用顺手牌产金币的规则。最有感的是前几轮更稳了，还是能留出一手给组合牌？', 'TABLE PILOT',
         [('开头更稳，出牌前能早点知道这一轮有多少钱', 'y'), ('等到组合启动，那几张牌终于凑在同一轮', 'b')]),
        ('有一局升级没选常用的那项天赋。你更记得英雄有了什么变化，还是牌组多了种用法？', 'PC NUR PILOT',
         [('英雄本身变了，才知道第二种天赋会做什么', 'f'), ('终于能试出另一套，我喜欢这种临场改法', 'i')]),
        ('翻过几次战斗记录。印象最深的是之前会卡的牌组变稳，还是自己跟熟悉对手多打了几场？', 'LAUNCH PILOT',
         [('牌组变稳，回头对照之前的记录就看得出来', 'f'), ('与熟悉的对手交手，几场的走向各不一样', 'o')]),
    ]),
    ('之后还想回到哪里', '回到岛、牌桌和私人资料，各有已经体验过的依据。', [
        ('已经逛过命运之海的一些岛。想再开战役，是为了把没走的岛逛完，还是想再看 Slava 那段故事？', 'LAUNCH FORGE',
         [('逛没去的岛，想知道海图上还有什么', 'w'), ('重看 Slava，这条主线让我想接着往下读', 's')]),
        ('玩过休闲和排位后，哪个更让你想再开一局？', 'PILOT POOL',
         [('休闲，喜欢试一套连自己也没练熟的组法', 'i'), ('排位，想看到拿手牌组把段位往上推', 'k')]),
        ('打开自己的资料和收藏，你更想看到一直用的资料样式，还是这些日子慢慢做出的卡？', 'LAUNCH FORGE MAIN',
         [('熟悉的资料样式，觉得这是自己的地方', 'h'), ('亲手做出来的卡，每张都记得什么时候补的', 'c')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '依据这款 Steam 原生 Windows 卡牌游戏的实际游玩经历作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.might-and-magic-the-card-game', '魔法门：卡牌游戏', ['steam-3918850'],
    'Ubisoft Steam Windows 正式版（2026-11-24 结束抢先体验，public 26951917）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('本应用曾用名 Might & Magic Fates；与旧作 Duel of Champions 独立。',
           '收录已上线的命运之海首章、对局、收藏和制卡；已体验部分可用来换题。',
           '战役是单人模式，题库不推断离线可用性；不采用商店及未开放阵营。'),
)]
