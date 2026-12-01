from question_authoring import SIGNALS, pack


PREFIX = 'GC3226860'
MANUAL = 'https://cdn.akamai.steamstatic.com/steam/apps/226860/manuals/GC3Manual_v103.pdf?t=1449690932'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Stardock Steam Windows 基础版简中商品说明', 'https://store.steampowered.com/app/226860/?l=schinese', 'developer', '中文正文称银河文明III，地图、胜利目标、舰船设计及独立扩展。', 'Steam 无简体或繁体中文游戏界面，译名仅用于题面。'),
    reference('BUILD', 'Steam Windows public 25785517', 'https://steamdb.info/app/226860/depots/', 'store_build_history', '2026-10-07 public 分支；老版本和 4.53 待测分支另列。', '只用公开的三代基础版。'),
    reference('UPDATE', 'Stardock 4.53 正式公告', 'https://forums.galciv3.com/518294/galactic-civilizations-iii-4-53-changelog', 'developer', '正式游戏逻辑 4.53 的公开更新记录。', '不根据较晚启动器构建推断新玩法。'),
    reference('MANUAL', 'Stardock 本体 Windows 操作手册', MANUAL, 'developer', '舰船设计、生产、星球、资料、外交、阵营和胜利条件。', '本体规则有更新时按正式公告。'),
    reference('SETUP', 'Stardock 本体选阵营与设定银河', MANUAL + '#page=15', 'developer', '银河形状、地图大小、选邻居、阵营与胜利条件。', '活动正在运行时的选项范围随关卡而异，题目用新档。'),
    reference('RACE', 'Stardock 本体自定义文明手册', 'https://steamcdn-a.akamaihd.net/steam/apps/226860/manuals/gciii_gamemanual_v1.0.pdf?t=1431541808#page=9', 'developer', '舰船风格、界面配色、头像、文明选择和科技树。', '区别 Crusade 的扩充自定义功能。'),
    reference('DEMO', 'Stardock 三代本体官方实机教程', 'https://www.youtube.com/watch?v=AiMTibbm8lE', 'developer', '殖民、星球和船厂、阵营、胜利、研究、星港与意识形态。', '仅采用已在发行版存在的功能。'),
    reference('DESIGN', 'Stardock 三代本体中级教程', 'https://www.youtube.com/watch?v=h5bCgXkPPf4', 'developer', '本体舰船设计和进阶行星界面。', '只选外观、命名、保存和民用模块。'),
    reference('COMPAT', 'Stardock 基础版与扩展规则说明', 'https://forums.galciv3.com/484890/enormous-v2-5-update-for-galactic-civilizations-iii-and-crusade-expansion-releases-today', 'developer', '基础战役继续采用原版生产轮，无扩展的公民/间谍。', '不使用同页所记付费功能。'),
    reference('PRODUCTION', 'Stardock 基础版星球生产说明', 'https://www.galciv3.com/article/472349/galactic-civilizations-iii-v14-mega-ai-update-is-now-available', 'developer', '制造、研究、财富权重，独立星球管理与公开更新。', '依基础版规则，不用扩展公民。'),
    reference('BASE', 'Stardock 三代开发团队星站记录', 'https://forums.galciv3.com/451607/starbases-in-galactic-civilizations-iii/page/3', 'developer', '经济、采集、文化影响等环和模块的分类。', '只用游戏内民用加成。'),
    reference('STAR', 'Stardock 原版实机星站管理手册', 'https://steamcdn-a.akamaihd.net/steam/apps/226860/manuals/gciii_gamemanual_v1.0.pdf?t=1431541808#page=28', 'developer', '构造站、空间站管理面板和影响覆盖。', '不推算扩展专属资源折算。'),
    reference('IDEO', 'Stardock 发行时原版理念手册', 'https://stardock.cachefly.net/www_galciv3_com-assets/gamemanual/GC3Manual.pdf#page=41', 'developer', '殖民时获取仁慈、务实、恶意理念点，投入各自特征。', '纯虚构选项。'),
    reference('STORY', 'Stardock 官方复述本体战役', 'https://www.stardock.com/games/article/493594/galactic-civilizations-iii-retribution-journal-9---campaign', 'developer', '本体战役名 Crusade、人类第一舰队、地球护盾与剧情结局。', '只采用明确叙述本体的段落，不问独立同名扩展。'),
    reference('MISSIONS', 'PC 三代基础战役三关实录', 'https://galciv3.fandom.com/wiki/Campaign', 'firsthand_gameplay', '三关剧情从返回银河到重返地球。', '只取原篇段落的选择和演出。'),
    reference('CONTENT', 'Stardock 官方本体及 DLC 清单', 'https://www.galciv3.com/store', 'developer', '扩展 Crusade、Intrigue、Retribution 等另有售；基础与地图/造船免费扩展。', '题目不设付费情境。'),
    reference('PACKAGE', 'Steam 标准购买包 406221 清单', 'https://store.steampowered.com/sub/406221/', 'developer', '当前常规购买包包含本体、Mega Events、Crusade 和 Retribution。', '旧本体授权可不含扩展，主问题只用共有的原篇能力。'),
    reference('MAPS', 'Stardock Steam 免费地图包', 'https://store.steampowered.com/app/373980/Galactic_Civilizations_III_Map_Pack_DLC/', 'developer', '免费包需单独领取，含从地球开局的 Milky Way 地图。', '只作替换题。'),
    reference('BUILDER', 'Stardock Steam 免费飞船设计组件包', 'https://store.steampowered.com/app/455460/Galactic_Civilizations_III_Builders_Kit_DLC/', 'developer', '可单独领取的免费外观组件。', '只作替换题，不影响本体造船。'),
    reference('CN', '中文 PC 原版上市实玩介绍', 'https://www.youtube.com/watch?v=NuoRj0mGSxU', 'firsthand_gameplay', '银河文明3（中文常用名），原版阵营、地球与银河界面。', '不作为中文官方游戏界面支持的依据。'),
]


SLOTS = [
    ('这张银河怎样开', '选择本体文明、地图参数和获胜目标。', [
        ('初玩本体时，你先选熟悉的地球人联盟，还是从长得像人类的奥特里安抵抗军开？', 'SETUP MANUAL DEMO',
         [('选地球人，从太阳系开始比较好认', 't'), ('选奥特里安，想了解他们自己的科技表', 'w')]),
        ('新档能同时决定银河大小和对手数量。你先开一张大图慢慢探索，还是缩小地图早点见到邻居？', 'SETUP DEMO STEAM',
         [('开大图，想着先自己逛几个星系', 'w'), ('开小图，想早点看看遇上的都是什么文明', 'o')]),
        ('建档时能勾选不同胜利条件。你保留文化和科技两项，还是把这一局的终点只设成科技？', 'STEAM SETUP DEMO',
         [('两项都留，玩到中途还可以改方向', 'i'), ('只留科技，想专门看这条研究线怎样结束', 'q')]),
    ]),
    ('本体人类战役怎么接', '用原篇战役阶段的稳定剧情和目标单做取舍。', [
        ('人类第一舰队刚回到银河，你先看战役简报了解发生过什么，还是先点开地图认一认新的位置？', 'STORY MISSIONS MANUAL',
         [('读简报，想知道这段时间地球那边怎样了', 's'), ('看地图，想先把第一章的几个地方认熟', 'w')]),
        ('本体战役进入新一章。你先看这章列出的任务，还是先打开现有行星和船厂看看这一章有什么可用？', 'MISSIONS MANUAL DEMO',
         [('先读任务，想知道这一段到底要做成什么', 'q'), ('先看现有家底，想先认清手上的几个界面', 'r')]),
        ('人类战役回到太阳系一段。你马上接地球护盾的目标，还是先把太阳系图上几个熟悉的地方看一圈？', 'STORY MISSIONS MANUAL',
         [('接护盾目标，那个东西之前提了好几次', 's'), ('先逛太阳系，熟悉的地名很久没在地图上看到', 'w')]),
    ]),
    ('生产轮这一格先挪哪', '从基础版制造、研究、财富三种用途做预算。', [
        ('原篇战役的首都能调生产轮。你先偏制造盖建筑，还是先偏研究，让等着的科技早点完成？', 'PRODUCTION COMPAT DEMO',
         [('偏制造，有个项目建好以后会一直用', 'g'), ('偏研究，想尽快把科技树那一页翻过去', 'q')]),
        ('原篇战役的新殖民地开销上去了。你把当地生产偏向财富，还是让别的星多出一点，保留这里的研究？', 'PRODUCTION COMPAT MANUAL',
         [('改财富，想让这颗星先把自己的账管好', 'y'), ('保留研究，别的星能帮忙就不打乱这里', 'r')]),
        ('原篇战役里两颗星各有想做的事。你把一颗专做生产、另一颗专做研究，还是都留点余地？', 'PRODUCTION COMPAT DEMO',
         [('分工，想让面板一眼能看出各自做什么', 'b'), ('保持均衡，后面有事时两颗星都能调整', 'i')]),
    ]),
    ('殖民地第一块地留给谁', '用游戏里的相邻地块、研发和船厂菜单做愿望排序。', [
        ('新殖民地离一座工厂很近的地块还空着。你再建生产设施吃邻接，还是先留这格给计划中的别类建筑？', 'MANUAL DEMO PRODUCTION',
         [('先建生产，想让这几格一起开始运转', 'g'), ('先留给别类建筑，想把这颗星做得均衡一点', 'r')]),
        ('地球有一个船厂，还可以调整资助行星。你把新殖民地也加进去，还是把它先留给自己的地面项目？', 'MANUAL DEMO PRODUCTION',
         [('加给船厂，已有那条制造队列还没走完', 'q'), ('留在新殖民地，想先把那几格地产开出来', 'b')]),
        ('遇到理想但暂时不能落地的特殊行星。你先研究需要的殖民科技，还是让手头的殖民船找可直接进入的世界？', 'STEAM MANUAL DEMO',
         [('先研究，这颗星想留作自己下一站', 'y'), ('继续找，现在想试着经营一颗新的行星', 'w')]),
    ]),
    ('殖民事件的理念点怎么用', '以三个基础理念和殖民事件面板为锚点。', [
        ('新殖民地事件有仁慈和务实两种走向。你沿之前攒的仁慈路线走，还是选这次更贴合眼前的务实选项？', 'IDEO DEMO',
         [('选仁慈，想看这一档一路走成什么样', 's'), ('选务实，先按这一颗星的情况决定', 'q')]),
        ('理念页多出可花的点数。你现在点亮已经能拿的特征，还是攒到能开中意的后续格？', 'IDEO MANUAL',
         [('先点亮，想看看这项拿到之后有什么变化', 'i'), ('攒到后续，眼下这格暂且不用也行', 'y')]),
        ('殖民地能造一栋送理念点的改良设施。你现在排进建设，还是等下一个殖民事件再攒点？', 'IDEO DEMO MANUAL',
         [('现在就建，想让理念从自己能安排的地方慢慢涨', 'g'), ('等下次事件，想先把空地留给别的东西', 'y')]),
    ]),
    ('星际基地功能怎么开', '使用本体经济、采集和文化星站玩法。', [
        ('第一座星际基地附近同时有殖民地和地图资源。你先开经济模块服务行星，还是选采集模块用它旁边的资源？', 'BASE STAR DEMO',
         [('开经济模块，想让附近行星的账面先有变化', 'g'), ('开采集模块，想把地图上留意的资源用起来', 'q')]),
        ('经济星站旁添了新殖民地。你给这座站加一项功能，还是去另一片星域开新站？', 'BASE STAR DEMO',
         [('先扩旧站，想让这一带继续由同一个点服务', 't'), ('开新站，另外一片星域现在有东西值得做', 'w')]),
        ('已经碰到邻近文明。手头这座新站你做文化影响，还是还按原来的计划做经济？', 'BASE STAR STEAM',
         [('做文化影响，想看看边界和颜色怎么变', 'i'), ('做经济，打算把附近几颗星的生产先稳定', 'g')]),
    ]),
    ('飞船设计器这次存什么', '主要用本体自定义，免费组件作为可换情境。', [
        ('第一次做自己的殖民船模板。你先摆完功能件保存，还是留一会儿把船身也改成喜欢的样子？', 'MANUAL DESIGN STEAM',
         [('先保存一版能用的，想让船厂早点试做', 'f'), ('把外观改完再存，想在地图上一眼认出它', 'b')]),
        ('如果领过免费建造组件包，你先试一套新船身零件，还是把常用的殖民船风格继续改细？', 'BUILDER DESIGN',
         [('试新零件，想看看原来做不出的线条', 'i'), ('细修旧风格，手头这艘已经接近想要的样子', 't')]),
        ('自建文明时已经选了头像。下一步你先配整套界面颜色，还是先定它在银河地图上用的飞船风格？', 'RACE MANUAL',
         [('先配界面，点开不同面板也想看起来像同一支', 'b'), ('先定飞船，最在意别的文明会看见什么样子', 'p')]),
    ]),
    ('初次遇到别人先谈什么', '从本体外交、科技交换和游戏内贸易安排选择。', [
        ('第一次打开奥特里安的外交页，双方能换科技。你先谈一直等的科技，还是等自己多研究一项后再谈？', 'MANUAL DEMO STEAM',
         [('现在谈，研究菜单里那条已经在等它', 'f'), ('等等，想先凑出自己更愿意拿来换的一项', 'y')]),
        ('新航线刚开放，能往两个友好文明各选一个目的地。你这回先接熟悉的邻居，还是先试新见面的文明？', 'MANUAL DEMO STEAM',
         [('接熟悉的，想把前面建立的关系继续走下去', 't'), ('接新的，想在另一条线认识更多的人', 'o')]),
        ('文化影响的颜色靠近邻居了。你先看外交页上他们怎么评价你，还是先翻胜利面板确认自己的进度？', 'STEAM MANUAL BASE',
         [('先看外交，想知道他们怎么看这件事', 'o'), ('先看胜利进度，我想看看这条路线还要走多久', 'q')]),
    ]),
    ('人类故事哪一幕留得住', '回顾本体三关关键场面与设定，避免另售同名扩展。', [
        ('人类第一舰队回归那章，你更记得剧本开头说起失联的年月，还是进入地图见到多年后的银河？', 'STORY MISSIONS MANUAL',
         [('记得开头那段话，前因后果终于接上', 's'), ('记得地图，看到熟悉的地名时觉得特别久没见', 'w')]),
        ('本体战役收尾时，你更想留地球护盾还在的画面，还是它降下后终于看到的地球？', 'STORY MISSIONS',
         [('留还有护盾的时候，等了很久才走到这里', 'y'), ('留降下以后，想看故事真正回到地球那一眼', 's')]),
        ('打完三关后再回想，更让你记得住的是塔兰人提到的预言，还是最后看到地球舰队出发？', 'STORY MISSIONS',
         [('记得预言，玩到结尾才更想听他们当时怎么说', 'p'), ('记得舰队出发，终于看到地球那边的人怎么接上', 's')]),
    ]),
    ('新银河里哪颗星最先想到', '用本体地图和免费地图替换回顾星系。', [
        ('第一个殖民船到新世界后，你更记得它在星图上停下，还是打开地表那一格格能建的地方？', 'MANUAL DEMO STEAM',
         [('记得星图，第一次去了地图上之前没碰过的点', 'w'), ('记得地表，从那里开始才有自己的第二份计划', 'b')]),
        ('玩过免费地图包的“银河系”图，你最想再看熟悉的地球附近，还是把镜头切到还没去过的外侧？', 'MAPS DEMO STEAM',
         [('想再看地球附近，地名一看到就想得起来', 't'), ('想看外侧，这张图还有一大片没看全', 'w')]),
        ('玩过不同形状的银河后，你更想留下图上稀疏的星带，还是记得哪颗边远世界最后有了殖民地？', 'SETUP MANUAL',
         [('留那片星带，拉远以后整个银河看得很清楚', 'b'), ('记得那颗世界，走了好多回合才在那里落脚', 'w')]),
    ]),
    ('经营界面哪一项还想看', '回顾具体生产、研究和星站结果。', [
        ('原篇战役第一次把生产轮调顺，你更记得研究结束的回合，还是第一处新建设终于跟上了？', 'PRODUCTION COMPAT DEMO',
         [('记得研究结束，原本等很久的那项终于亮了', 'q'), ('记得新建设，地方轮廓真的是自己一点点填起来', 'b')]),
        ('建好第一座经济星站时，你记得更多的是它在银河图上的样子，还是附近行星的数据终于有变化？', 'BASE STAR DEMO',
         [('记得星站，放在那里以后就总会多看一眼', 'w'), ('记得行星数据，终于能看懂这座站帮了什么', 'p')]),
        ('第一次用自建舰船时，你更记得它从船厂出来的样子，还是设计器里保存的那张模板？', 'DESIGN MANUAL DEMO',
         [('记得出船厂，把自己画的东西放进游戏很有感觉', 'b'), ('记得模板，下次新开时还想找回来继续改', 'c')]),
    ]),
    ('结算后你想重开什么', '回顾本体不同胜利目标、理念事件与自建文明。', [
        ('旧档一路走到技术或文化结算。你重开时想换个终点，还是沿同一条路换一个文明？', 'STEAM SETUP DEMO',
         [('换终点，上次很少翻另一项胜利进度', 'i'), ('换文明，想看看同一条目标会不会长出另一套玩法', 'p')]),
        ('第一次在理念页拿到特征后，你记住的是选项提示里那段殖民故事，还是面板里终于多了新一项？', 'IDEO MANUAL DEMO',
         [('记得殖民故事，当时想了好一阵该选哪边', 's'), ('记得新特征，自己先前做过的选择终于得到结果', 'c')]),
        ('自建文明做完后，你最想保留自己配好的颜色，还是留一张第一次遇见邻居时的地图？', 'RACE DEMO MANUAL',
         [('留颜色，很快就能认出那是自己做的种族', 'b'), ('留第一次地图，那个时候几个名字都还很新', 'w')]),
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
            'interpretation_boundary': '按 Steam Windows《银河文明3》基础版体验作答。免费包场景仅在领过并体验时作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.galactic-civilizations-iii', '银河文明3', ['steam-226860'],
    'Steam Windows 三代基础版（public 25785517）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 226860，官方中文商品正文称《银河文明III》，正式游戏未提供中文界面。',
           '用基础版生产轮、原篇三关、行星、理念板、原创舰船与贸易。免费地图和组件仅是可换场景。',
           'Steam 常规购买包 406221 附 Mega Events、Crusade、Retribution，旧授权可只有本体。',
           '主问题使用共有的原篇。原篇战役名同为 Crusade，依官方本体规则保留生产轮。'),
)]
