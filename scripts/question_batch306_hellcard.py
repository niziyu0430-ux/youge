from question_authoring import SIGNALS, pack


PREFIX = 'HC1201540'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('SITE', '《地狱卡牌》Steam 简体中文商品页', 'https://store.steampowered.com/app/1201540/?l=schinese', 'developer', '纸地下城、手牌距离、联机与 AI 同伴、本体及独立 DLC。', '只考察初代的正式 PC 内容。'),
    reference('BUILD', 'Steam Windows 正式公开构建 21781438', 'https://steamdb.info/patchnotes/21781438/', 'store_build_history', '2026-02-04 正式构建时间。', '独立续作和模组均有各自范围。'),
    reference('BASE', 'Thing Trunk 1.0 与本体新卡更新', 'https://store.steampowered.com/news/posts/?appgroupname=HELLCARD&appids=1201540&enddate=1711548659&feed=steam_community_announcements', 'developer', '修补匠、无尽、巧克力盒开局遗物、升级预览和从地点回奖励页。', '只采用公开正式分支已发布内容。'),
    reference('ALLY', 'Thing Trunk 同伴原始功能公告', 'https://store.steampowered.com/news/posts/?appids=1201540&enddate=1677081609&feed=steam_community_announcements', 'developer', '战士、游侠、法师 AI 同伴，卡牌使用与同伴法力。', '使用后续正式版仍保留的基础规则。'),
    reference('CARDS', 'Thing Trunk 法师书页与本体卡池更新', 'https://store.steampowered.com/news/posts/?appids=1201540&enddate=1724345654&feed=steam_community_announcements', 'developer', '法师书本研读、法力消耗、构筑和免费新增卡牌。', 'Bruja 职业付费内容不作为题目条件。'),
    reference('TINKER', 'Thing Trunk 修补匠持续调整', 'https://store.steampowered.com/news/posts/?appgroupname=HELLCARD&appids=1201540&enddate=1736610730&feed=steam_community_announcements', 'developer', '修补匠的螺丝、核心和可选的核心加成。', '不采用已被移除的循环或历史数值。'),
    reference('CAMP', 'Hellcard Almanac 初代实玩规则', 'https://hellcardalmanac.com/guide.html', 'firsthand_gameplay', '当前手牌、法力、层间地点、营地、宝库、铁匠铺和图书馆。', '地点随当前对局而变。'),
    reference('LOC', 'Hellcard 地点菜单实玩记录', 'https://hellcard.fandom.com/wiki/Locations', 'firsthand_gameplay', '营地回血或加上限、宝库、藏身处、遗迹、工坊及图书馆。', '只在题干中的选项均实际出现时作答。'),
    reference('PRESS', '2024 正式版 PC 各层流程实玩评测', 'https://godisageek.com/reviews/hellcard-review/', 'firsthand_gameplay', '不同层地点、宝石、手牌、奖励、同伴和修补匠。', '只借证正式版的结构。'),
    reference('CN', '游民星空发行稿：正式版和修补匠', 'https://www.gamersky.com/news/202402/1705223.shtml', 'developer', '简中职业称谓、修补匠、正式本体和新服装。', '游侠即 Rogue，部分页面译作盗贼。'),
    reference('MODE', 'Thing Trunk 对初代与续篇范围的公开说明', 'https://steamcommunity.com/app/1201540/announcements/', 'developer', '初代三人、初代的服装和卡牌、与后续装备体系的边界。', '只取初代体验。'),
    reference('PLAY', '初代法师 PC 实玩完整流程', 'https://www.youtube.com/watch?v=zItn4yNPmh4', 'firsthand_gameplay', '手牌与法力、同伴牌、不同楼层地点、纸质表现。', '只核对机制与界面。'),
]


SLOTS = [
    ('这次从哪个职业起手', '看玩家选择明确职业风格、团队功能和新机制时的取舍。', [
        ('战士和法师都能选。新一局你更想试给队伍加格挡，还是试法师的研读牌？', 'SITE ALLY CARDS',
         [('选战士，想在同伴需要时能及时补上格挡', 'o'), ('选法师，想从头拼一次书本牌组', 'b')]),
        ('刚解锁修补匠。你这回试螺丝和核心，还是用熟悉的游侠开局？', 'CN BASE TINKER',
         [('试修补匠，想弄清两种资源怎么接起来', 'i'), ('用游侠，想把已经摸到的牌路再走一遍', 't')]),
        ('开局遗物有能改起始牌组的巧克力盒，也有熟悉的另一个。你选哪边？', 'BASE SITE',
         [('选巧克力盒，想自己决定开场那几张牌', 'b'), ('留熟悉的遗物，想看看正常起手能走多远', 'k')]),
    ]),
    ('这手牌先打什么', '看玩家比较先抽牌、补法力或搭配当前手牌。', [
        ('这一手能先抽牌，也有现成能用的格挡牌。法力只够办一样，你先出哪张？', 'CAMP PLAY ALLY',
         [('先抽一张，看看还会不会翻到更合用的', 'i'), ('先打格挡，眼下该留的数值先补上', 'y')]),
        ('手里的书还在研读，打出就耗尽法力。你先读，还是先出别的牌？', 'CARDS PLAY',
         [('先研读，想让后面的回合早点用到书的效果', 'g'), ('先出别的牌，眼前这一轮的需求先做完', 'q')]),
        ('同伴还留着法力，你自己的牌只差一点就能配起来。先看同伴能给什么，还是自己先出？', 'ALLY PLAY CAMP',
         [('先看同伴牌，想让这轮两边的牌接上', 'o'), ('自己先出，用过才好判断接下来还差什么', 'f')]),
    ]),
    ('两个人怎么接同一轮', '看玩家与同伴讨论出牌次序，或先把手中资源明确留好。', [
        ('联机时，队友能让你抽牌，你也有想打的牌。谁先出？', 'SITE PLAY CAMP',
         [('请他先出，想看看补上来的手牌会不会改变计划', 'o'), ('自己先出，想先把当前手牌里的组合做出来', 'b')]),
        ('单人回合里，两位同伴的牌都能用。你先翻战士的格挡，还是先看法师的其他技能？', 'ALLY PLAY PRESS',
         [('先看格挡，想知道这一轮还得补多少', 'y'), ('先看其他技能，想找一种两人的牌能接上的玩法', 'b')]),
        ('两人都快点结束回合，面板上还剩一个可用效果。你先用掉，还是先确认队友手上还留什么？', 'SITE PLAY CAMP',
         [('先用掉，想把这一轮看得到的收益用上', 'q'), ('先问一下，免得把他留的配合提前拆了', 'o')]),
    ]),
    ('宝石想花在哪个地点', '看玩家为楼层奖励选择升级、稀有物和未来机会。', [
        ('铁匠铺和宝库都能去，宝石只够一处。你去升级牌，还是找新遗物？', 'BASE CAMP LOC',
         [('去铁匠铺，把已经常用的牌再升一点', 'g'), ('去宝库，想看看遗物能开出什么新路', 'w')]),
        ('藏身处能删一张牌，图书馆的项目也看得上。宝石不多，你先安排哪一处？', 'LOC CAMP PRESS',
         [('去藏身处，想让真正想抽的牌更常来', 'y'), ('去图书馆，想看看新遗物组合有没有机会', 'i')]),
        ('遗迹面前有增加下场法力和找遗物的选项。你点哪个？', 'LOC CAMP',
         [('加下场法力，想有余量试手里刚凑出的连牌', 'b'), ('找遗物，想先拿一个后面还能用的东西', 'c')]),
    ]),
    ('营地这样休息', '看玩家处理当前生命、上限和队友需求。', [
        ('营地可回血，也能升生命上限。当前还撑得住，你选哪项？', 'LOC CAMP PRESS',
         [('先回血，想把今天还要走的一层稳下来', 'q'), ('提上限，想给后面几层留个更宽的余量', 'g')]),
        ('营地和铁匠铺都开着。你这回更想补生命，还是用同一笔宝石升级常用牌？', 'CAMP LOC BASE',
         [('去营地，下一层前先把状态补一点', 'y'), ('去铁匠铺，想试试这张牌升级之后怎么变', 'f')]),
        ('军械库能帮同伴回血，也能升级你自己的牌。这次你先照顾哪一头？', 'LOC CAMP ALLY',
         [('帮同伴，想让这几个人继续一起往下走', 'o'), ('升自己的牌，之后还能用这张新牌帮队伍', 'b')]),
    ]),
    ('牌组留厚一点吗', '看玩家更愿意加新卡、精简和预览升级。', [
        ('奖励里有想要的新牌，但原来的牌组已经运转得挺顺。你收进来吗？', 'CAMP PRESS PLAY',
         [('收下，想看看新牌和原来的东西能搭出什么', 'i'), ('先跳过，想让关键几张维持现在的上手频率', 'y')]),
        ('能看到牌的升级方向，一张是早就熟的常用牌，另一张是本轮新抽到的。你先升谁？', 'BASE CAMP',
         [('升熟的，后几步准备继续靠它撑起牌组', 'g'), ('升新的，想把一条暂时没成形的组合接上', 'b')]),
        ('藏身处可以删一张牌，也能让一张牌稳定出现在开场。你更想解决哪个问题？', 'LOC CAMP',
         [('删一张，想让不常用的牌少占抽牌机会', 'y'), ('定开场牌，想让本局第一轮更容易接上', 'b')]),
    ]),
    ('修补匠和法师的花费', '看玩家何时用可加成资源、按纸牌前置顺序或保留另一种反馈。', [
        ('修补匠有张牌只用螺丝也能打。你现在加核心，还是留给另一张？', 'TINKER BASE CN',
         [('现在加，想看这一版额外效果值不值', 'f'), ('先留核心，想给手里另一张牌加效果', 'y')]),
        ('法师能继续研读这本书，也能先打零费技能。你怎么靠这一手把顺序接起来？', 'CARDS PLAY CAMP',
         [('先打技能，再把剩下的法力花在书上', 'y'), ('先读书，想先看到研读计数怎么往下掉', 'f')]),
        ('修补匠的工坊有装置升级，也有牌组修改机会。你先选哪个？', 'TINKER BASE LOC',
         [('升装置，想让常出的装置再多做点事', 'g'), ('改牌组，想给装置换一个更合手的搭档', 'b')]),
    ]),
    ('选人和地点之前', '看玩家用可返回奖励选页、同伴和楼层计划做决定。', [
        ('单人楼层愿意加入的同伴有两个，空位只有一个。你选惯用的战士，还是想认识的新同伴？', 'SITE ALLY PRESS',
         [('带战士，想给已经成形的队伍补上熟悉的格挡', 'y'), ('带新人，想知道他的牌会往哪种方式升级', 'w')]),
        ('还没在地点花宝石，可以返回楼层奖励页。你想再比较奖励，还是先留好选定地点？', 'BASE LOC PRESS',
         [('回去比，想再看另一张牌能给队伍什么', 'p'), ('留好地点，想先办已经决定的升级', 'q')]),
        ('普通局打完后，无尽模式已开。下一局你想在无尽用老职业，还是在普通局练新职业？', 'BASE SITE CN',
         [('进无尽，想看原来的牌组能再长到哪里', 'k'), ('留普通局，先把新职业的两三个规则摸清', 't')]),
    ]),
    ('哪张手牌让你记得', '回顾玩家对牌库结构、卡牌反馈和某个新效果的印象。', [
        ('法师第一次把书研读到零费，你记得读完的那刻，还是后来终于能顺手接上的组合？', 'CARDS PLAY',
         [('记得刚读完，当时看到计数没有了就挺高兴', 'g'), ('记得接上，之前组牌的点子终于能在这手用', 'b')]),
        ('修补匠那一手，你更记得用核心加效果，还是后来学会分配螺丝？', 'TINKER CN BASE',
         [('记得核心，看到卡牌换了效果一下想试别的', 'f'), ('记得分螺丝，终于能让设想的出牌顺序走起来', 'y')]),
        ('回想一次删牌后马上抽到想要的牌，你更记得那次抽中，还是自己之前到底删了什么？', 'LOC CAMP PLAY',
         [('记得这次抽中，调整完很快有了反馈', 'f'), ('记得删的那张，当时终于肯放弃不适合的牌', 'y')]),
    ]),
    ('最想回到哪个楼层', '回顾玩家被纸质地图、地点或资源机会吸引的方式。', [
        ('在楼层之间，你更想回看第一次进去的宝库，还是上次挂念着没来得及去的铁匠铺？', 'CAMP LOC PRESS',
         [('回宝库，想看看初见拿到的遗物还有什么', 'c'), ('回铁匠铺，想试这张牌另一种升级后的手感', 't')]),
        ('回想坐进营地，你记得把生命补起来的感觉，还是队友在那时停下来给你看牌？', 'LOC CAMP SITE',
         [('记得终于能缓一口气，下一层可以从头想', 'h'), ('记得和队友看牌，聊完才知道下一层怎么分工', 'o')]),
        ('说起纸做的地下城，你更记得下一层摊开的画面，还是地点奖励浮出来那一刻？', 'SITE MODE PLAY',
         [('记得摊开的画面，整场像一本可以翻的立体书', 'a'), ('记得奖励，每一层结束都想看看拿到什么', 'c')]),
    ]),
    ('记住队友的一轮牌', '回顾队伍中的互补、固定搭档和调整出牌顺序。', [
        ('和朋友第一次接好两套牌，你记得他说先等等，还是记得随后两张牌正好搭上？', 'SITE ALLY PLAY',
         [('记得他说先等等，后来就习惯跟他确认次序', 'o'), ('记得牌搭在一起，才发现两种职业能这样拼', 'b')]),
        ('同伴队通关了。你记得谁的牌最合手，还是怎么用完三个人的法力？', 'ALLY PLAY CAMP',
         [('记得那个人，习惯了他就总想把他留在队里', 'r'), ('记得用法力，后来每轮不用再为先看谁犹豫', 't')]),
        ('想给朋友看一次厉害的牌组，你会展示修补匠的装置，还是战士和别人互相加格挡？', 'TINKER ALLY SITE',
         [('展示装置，想给他看一张牌怎么把资源用起来', 'b'), ('展示格挡配合，几个人同一轮做了不同的事', 'o')]),
    ]),
    ('再开纸牌这局', '回顾玩家想练得更顺、追没见过的机会或收集职业内容。', [
        ('再开无尽，你更愿意保留原职业往下走，还是用刚解锁的修补匠重新试一局？', 'BASE CN MODE',
         [('用原职业，想知道能不能超过上一回的楼层', 'k'), ('换修补匠，好奇装置会把这局变成什么样', 'i')]),
        ('想看初代的旧职业服装，你先换常用角色的，还是去看看别的职业有哪套还没解锁？', 'MODE CN BUILD',
         [('换常用角色，想让下一次上场看起来熟悉又不同', 'a'), ('翻别的职业，想把没见过的服装补出来', 'c')]),
        ('重玩时，你想先改当时花宝石的顺序，还是换个开局遗物让牌组重新长？', 'BASE LOC CAMP',
         [('改花宝石的顺序，想弄清哪次升级最起作用', 't'), ('换开局遗物，想让牌从第一层就往另一个方向走', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《地狱卡牌》本体当局的职业、手牌、宝石和地点作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.hellcard', '地狱卡牌', ['steam-1201540'],
    'Windows Steam 正式本体（public 21781438）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1201540，Windows 正式发布于 2024-02-01，公开构建 21781438（2026-02-04）。',
           '采用本体战士、游侠、法师和修补匠；使用基础三人组、营地、牌组和正式功能。',
           '单机同伴和合作模式都有独立具体选择，不使用 DLC 职业、工坊模组或续作。'),
)]
