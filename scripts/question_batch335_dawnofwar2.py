from question_authoring import SIGNALS, pack


PREFIX = 'DOW215620'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Relic Steam 经典周年版商品页', 'https://store.steampowered.com/app/15620/Warhammer_40000_Dawn_of_War_II__Anniversary_Edition_Classic/?l=schinese', 'developer', '15620 是二代经典周年版的原篇应用。', '仅用二代原篇。'),
    reference('BUILD', '15620 Steam Windows 正式构建', 'https://steamdb.info/app/15620/depots/', 'store_build_history', 'Steam Windows public 3346774。', '不取 macOS/Linux 旧分支。'),
    reference('CN', 'PC 周年版的发行商商品中文名称', 'https://store.onstove.com/zh-cn/games/102896', 'developer', '《战锤40K：战争黎明2 - 周年纪念版》的中文名。', '仅用名称，大陆 Steam 简中界面支持情况以 Steam 自身为准。'),
    reference('BASE', 'Feral 官方二代原版战役说明', 'https://www.feralinteractive.com/en/manuals/dawnofwar2/latest/steam/', 'developer', '血鸦、战役和组队界面、小队成长、星图任务、英雄外观功能。', '只使用和 Windows 版相同的游戏机制与剧情。'),
    reference('BASEPLAY', 'PC 原版逐关实玩：星图、装备、设施和部署', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3204884280', 'firsthand_gameplay', '原版星球、主线/可选任务、当日部署上限、阵容、战略设施与剧情。', '不采用实玩帖里的攻击或布局方法。'),
    reference('BASEACH', 'PC 原版实玩成就关联章节', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2256396792', 'firsthand_gameplay', '卡尔德里斯的开场、天使铸造厂、塔丰天文阵列和图勒归队。', '只据实际章名与回顾节点出题。'),
    reference('LIBRARY', 'PC 原篇战团档案室界面记录', 'https://steamcommunity.com/app/15620/discussions/0/364040961438582116/', 'firsthand_gameplay', '不需要的装备可捐出，普通装备会给小队经验。', '不在原篇承诺混沌崛起的特殊捐赠效果。'),
    reference('BRIDGE', 'PC 实玩资料中标注二代原篇的舰桥日志', 'https://www.neoseeker.com/warhammer-40k-dow-ii-chaos-rising/faqs/235303-warhammer-40000-dow-ii-cr.html', 'firsthand_gameplay', '文档在扩展篇新增功能之前记录了原篇舰桥导航、小队装备、日志和档案室。', '只采用前面的原篇界面。'),
    reference('PCMANUAL', 'Relic 2009 Windows 原篇说明书', 'https://cdn.akamai.steamstatic.com/steam/apps/15620/manuals/TQ919_DOW2_MANL_US%20Final.pdf?t=1474629861', 'developer', '建立单人档、指挥官名、难度、战役中的星图、装备栏和小队面板。', '仅原篇单人功能。'),
    reference('CAMPAIGN', '原篇 PC 玩家战役规则实录', 'https://dawnofwar2.wiki.gg/wiki/Dawn_of_War_II/Campaign', 'firsthand_gameplay', '三个星球、支线、难度、各属性和装备栏、原篇结束条件。', '不用现实动作或扩展篇内容。'),
    reference('STORY', 'Windows 二代原篇完整剧情实录', 'https://www.youtube.com/watch?v=GlsBqAa0jcs', 'firsthand_gameplay', '图勒、加百列、德罗莎与三个星球的剧情，录于 PC 原版。', '只问角色、场景、返舰和回顾。'),
    reference('DEROSA', '原篇指挥官事件、德罗莎与天使铸造厂', 'https://dawnofwar2.wiki.gg/wiki/The_Force_Commander', 'firsthand_gameplay', '地方角色德罗莎、天使铸造厂和塔丰阵列的顺序与对白。', '仅取 Dawn of War II 小节，不使用后续内容。'),
    reference('THULE', '二代 PC 原篇图勒回归动画', 'https://www.youtube.com/watch?v=jF7TKEGIU6w', 'firsthand_gameplay', '图勒新形态及开场对白、终局等原篇人物。', '只问原篇角色及画面。'),
]


SLOTS = [
    ('卡尔德里斯的开局', '在二代原篇给指挥官取名、设难度并查看首张星图。', [
        ('开档要给血鸦指挥官起名。你用自己常用的名字，还是为这个角色现想一个？', 'PCMANUAL BASE',
         [('用常用名字，感觉这回也是我带队', 't'), ('现想一个，想把他当这个故事里的新人', 'b')]),
        ('头一回落地卡尔德里斯前，你选新兵难度先看故事，还是保留默认的军士难度？', 'PCMANUAL CAMPAIGN BASEACH',
         [('选新兵，我想先记住故事里都是谁', 's'), ('留军士，想自己摸索几支队的成长', 'i')]),
        ('开场过后，舰桥第一次能看卡尔德里斯地图。你先读下一关简报，还是拖一圈把几个地点认熟？', 'BASEPLAY BRIDGE PCMANUAL',
         [('先读简报，想知道刚才的事接下来怎样', 's'), ('先逛地图，我想看看附近还有哪些地方', 'w')]),
    ]),
    ('舰桥下一站去哪', '使用原篇星图上同时可选的主线、支线与回看信息。', [
        ('原篇舰桥上，卡尔德里斯亮起支线，主任务已经能接。今天只想做一件，你先去哪？', 'BASEPLAY BASEACH BRIDGE',
         [('先看卡尔德里斯，这个地方的支线还没做过', 'w'), ('走主任务，想接着看上次断在什么地方', 's')]),
        ('原篇星图上，塔丰天文阵列和另一条主线都能继续。你先追阵列，还是把已经快完成的那条收尾？', 'BASEACH BASEPLAY BRIDGE',
         [('先追阵列，想早点看到它的新记录', 'p'), ('先收旧线，不想让那边只剩最后一步', 'q')]),
        ('原篇刚做完一关，日志里有新条目，星图又亮了个任务。你先看日志还是点进下一关？', 'BRIDGE BASEPLAY',
         [('先读日志，想知道这一关留下了什么变化', 'p'), ('先去下一关，等下次回舰桥再读', 'f')]),
    ]),
    ('血鸦的装备怎么分', '从原篇档案室、护甲页面和小队养成做决定。', [
        ('原篇库存里有件旧护甲，小队正差一点升级。你捐进战团档案室换经验，还是先留给别的小队？', 'LIBRARY BRIDGE BASEPLAY',
         [('先捐，眼下升级更有用', 'f'), ('先留，另外几个角色还在换装', 'y')]),
        ('原篇第一次拿到终结者护甲，你想优先给一直跟着自己的塔库斯，还是先逐个看谁的面板更合适？', 'BASEPLAY BASEACH BASE',
         [('先给塔库斯，想看看熟悉的角色换上是什么样', 'o'), ('先比面板，想弄清这件护甲会改哪几栏', 'p')]),
        ('舰桥上刚升了一级。你先沿赛勒斯已经投入的那项继续点，还是补他很少加过的一项？', 'BASE BASEPLAY BRIDGE',
         [('沿用原来的，想先把那一列的能力点满', 't'), ('补另一项，想看看他还能长成什么样', 'i')]),
    ]),
    ('这次任务前先准备什么', '用原篇的舰桥名额、任务结算和天使铸造厂故事做选择。', [
        ('图勒回到队里时，任务阵容没有空位。你让他进这次名单，还是维持已经玩顺的四个小队？', 'BASEPLAY BASEACH BRIDGE',
         [('带图勒，想看看新队员回来的不同感受', 'w'), ('保留旧阵容，这几个角色用着顺，也想接着养', 't')]),
        ('原篇结算页给了额外部署。你用来把这个星球的支线做完，还是把时间留给另一颗星球的任务？', 'BASEPLAY BRIDGE',
         [('做这里的支线，想把这一页先清完', 'c'), ('换颗星球，那边也有刚出现的事', 'w')]),
        ('天使铸造厂一线刚收尾。回舰桥后，你先翻塔库斯的装备页，还是看这条任务线更新了什么？', 'BASEACH BASEPLAY BRIDGE',
         [('看塔库斯，想先看看他新拿到的样子和装备', 'o'), ('翻任务，想把刚发生的剧情接明白', 's')]),
    ]),
    ('星区里哪一项值得现在做', '用游戏中的可选目标、天使之门和关卡预览问不同场景。', [
        ('这一天只剩一次部署。你去子午星回应设施求援，还是照原计划走塔丰的主线？', 'CAMPAIGN BASEPLAY BRIDGE',
         [('去子午星，这座设施我前面花过时间', 'o'), ('走塔丰，想把这条长任务线往下接', 'q')]),
        ('“天使之门防卫”结束后，你先记下德罗莎提到的事，还是先看子午星上新亮起的任务？', 'BASEACH BASEPLAY DEROSA',
         [('先想德罗莎说的事，想弄懂她站在哪一边', 's'), ('先看星图，想知道这回开出哪个地点', 'w')]),
        ('塔丰那项可选任务奖励一件护甲。你为了它专门走一趟，还是在结尾继续用现有的那套？', 'BASEPLAY BASEACH CAMPAIGN',
         [('走一趟，想在通关前看看新护甲', 'i'), ('用现有的，自己一路搭出来的已经很顺手', 't')]),
    ]),
    ('这次想把谁养起来', '以原篇技能页、等级要求、小队使用限制问取舍。', [
        ('撒迪厄斯刚入队。你让他占一个名额慢慢升级，还是先带老小队把快到手的能力点出来？', 'BASEPLAY CAMPAIGN STORY',
         [('带撒迪厄斯，新来的我想多认识一下', 'o'), ('带老小队，已经有一项能力只差这一点', 'q')]),
        ('塔库斯刚升级。两点先投耐力让血量变多，还是投意志，往想开的配件栏继续点？', 'CAMPAIGN PCMANUAL BASEPLAY',
         [('投耐力，希望常带的他能稳定一些', 'y'), ('投意志，想看看多一个配件栏能装什么', 'i')]),
        ('阿维图斯已经二十级，队里还有人差一点。下一趟你继续带阿维图斯，还是换个还没满级的队员？', 'PCMANUAL BASEACH CAMPAIGN',
         [('带阿维图斯，这一路都习惯他在名单里', 't'), ('换人，想让另一位也有机会升到二十级', 'o')]),
    ]),
    ('舰桥上的新记录先看哪边', '用原篇不同窗口里的结算评价、战略设施分布与事件日志。', [
        ('一关刚过，结算页出了几个评分。你先看哪一栏拉低了星数，还是回舰桥查看奖励？', 'BASEPLAY PCMANUAL',
         [('先看评分，想知道这次和上次差在哪', 'p'), ('查奖励，刚拿了个东西想早点用上', 'f')]),
        ('三颗星球的舰桥地图都点亮过了。你先看哪颗还缺战略设施，还是看看哪些主线任务快做完了？', 'CAMPAIGN BASEACH BRIDGE',
         [('盘点设施，想把图标少的那片也补起来', 'c'), ('看主线，手头好几条我想先收完一条', 'q')]),
        ('返舰后事件日志有两条新记录。你先看星球的虫群状态，还是翻刚做完那件事的后续？', 'BRIDGE BASEPLAY CAMPAIGN',
         [('先看星球状态，想知道整张图哪里变了', 'g'), ('翻任务后续，想知道当地的人后来怎样', 's')]),
    ]),
    ('这一趟留下什么', '用设施名额、搭配限制和回访任务做三个具体选择。', [
        ('原篇这一趟能选一处战略设施。你先登记铸造厂，还是把位置留给路上那座圣祠？', 'BASEPLAY BASE BRIDGE',
         [('选铸造厂，想增加以后挑任务的余地', 'g'), ('选圣祠，之前一直想看看登记后有什么变化', 'i')]),
        ('队里换上终结者护甲会改可用配件。你保留旧护甲和常用配件，还是换新护甲后再重新配？', 'BASEPLAY CAMPAIGN',
         [('留旧护甲，想继续用那几件一直带着的配件', 't'), ('用新的，这次想重新试着搭一套', 'b')]),
        ('终局已经能开，塔丰还有一件支线没做。你现在去看结局，还是回头把这条线走完？', 'BASEPLAY BASEACH CAMPAIGN',
         [('开终局，想先知道血鸦后来怎么回来', 'f'), ('回塔丰，这件事留到通关后我多半不会回来', 'c')]),
    ]),
    ('原篇的角色哪段还记得', '用三段不同的原篇剧情和角色界面回顾。', [
        ('想起血鸦原篇开场，你先记起卡尔德里斯的第一张地图，还是当时几个小队第一次列在舰桥上？', 'BASE BASEPLAY BASEACH',
         [('记起第一张地图，那颗星球的颜色马上能想到', 'w'), ('记起人，最初几个人我一直带着', 'o')]),
        ('天使铸造厂那段，你更记得塔库斯穿着终结者护甲回来，还是结算后终于能重新安排这套装备？', 'BASEPLAY BASEACH',
         [('记得塔库斯，那一段之后总会多留意他', 's'), ('记得装备页，研究了好一阵该怎么留', 'b')]),
        ('图勒后来出现在舰桥名单上，你更记得看见他的新形态，还是第一次为他重新安排小队名单？', 'BASEPLAY BASEACH BRIDGE',
         [('记得那副样子，和之前的他一眼就能分开', 'w'), ('记得改名单，从那回开始我才常带他', 'o')]),
    ]),
    ('哪些星图记录留了印象', '回看原篇的星球、设施和两种不同的收集痕迹。', [
        ('想到原篇两处新地图，你更想再看塔丰的森林，还是子午星的哥特城市？', 'BASEPLAY BASEACH BRIDGE',
         [('塔丰，想再看那片森林里藏着什么', 'w'), ('子午星，哥特街景比其他地图更让我记得住', 'p')]),
        ('原篇点亮过不少战略设施后，你先想到星图上的一排图标，还是结算时它们给了额外部署机会？', 'BASEPLAY BASEACH',
         [('想到图标，地图上的空处是慢慢补起来的', 'c'), ('想到额外部署，之后每次挑任务都能用上', 'g')]),
        ('回看原篇舰桥，你更想翻任务日志，还是留着曾经让某个队伍升级的那段装备记忆？', 'BRIDGE LIBRARY BASEPLAY',
         [('翻日志，见过的人和事要连起来才好回想', 's'), ('记装备和人，看到面板就知道当初在养谁', 'o')]),
    ]),
    ('故事里谁让你记住这一关', '回顾德罗莎、加百列和血鸦早期角色，各选一个具体片段。', [
        ('子午星这一段，你更记得德罗莎在简报里说的话，还是拿到天使铸造厂那一关的结算？', 'DEROSA BASEACH STORY',
         [('记得德罗莎，起初没想到她会帮血鸦', 'o'), ('记得那次结算，那条主线终于收成一个结果', 'c')]),
        ('原篇结尾，你更记得加百列终于来到塔丰，还是血鸦几个人再次一起到齐的画面？', 'STORY THULE DEROSA',
         [('记得加百列，等了好多关终于见到他本人', 's'), ('记得血鸦几个人，看到他们在一起才像走到最后', 'o')]),
        ('卡尔德里斯的前几关，你先想起塔库斯带的小队，还是后来发现当地发生了什么？', 'STORY PCMANUAL BASEACH',
         [('想起小队，几个人讲话各有自己的样子', 'o'), ('想起事情的来龙去脉，之前以为只是当地的麻烦', 'p')]),
    ]),
    ('原篇最想留下什么', '回看小队满级、原篇难度和两处不同的游戏内进度。', [
        ('第一个小队到二十级时，你更想记下他完整的属性点，还是保留一路换过的盔甲？', 'BASEACH CAMPAIGN PCMANUAL',
         [('记属性点，那几栏是一路自己选出来的', 'r'), ('留盔甲，一看到它就能想起在哪一关拿的', 'c')]),
        ('原篇通关后如果重开，你想换高一档的难度，还是保留熟悉难度，把上次漏掉的支线补回来？', 'BASE BASEACH BASEPLAY',
         [('提高难度，想看看同一组人会玩出什么不同', 'i'), ('留原难度，想把漏过的地图标记慢慢补上', 'c')]),
        ('原篇收尾后，你想留一张塔丰阵列的地图，还是最后一次在舰桥排好的血鸦名单？', 'BASEPLAY BASEACH DEROSA',
         [('留塔丰阵列，当初找这个地方花了好一阵', 'w'), ('留血鸦名单，几个名字跟着我走了很久', 'o')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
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
            'interpretation_boundary': '按 Steam Windows《战锤40K：战争黎明2》的 2009 原篇单人战役作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.dawn-of-war-ii-anniversary', '战锤40K：战争黎明2 - 周年纪念版', ['steam-15620'],
    'Steam Windows 原篇（现由经典周年版发行，public 3346774）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 15620 二代原篇，按 2009 原作完整单人战役出题。',
           'Steam 正式原篇支持繁中，周年版中文商品名称亦见发行商 STOVE 页面。',
           '20570《混沌崛起》和 56400《惩罚》为独立作品范围，周年授权不作出题范围。'),
)]
