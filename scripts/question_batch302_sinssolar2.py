from question_authoring import SIGNALS, pack


PREFIX = 'SINS21575940'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('SITE', 'Sins of a Solar Empire II Steam 正式商品页', 'https://store.steampowered.com/app/1575940/?l=schinese', 'developer',
              'Windows 本体与付费内容、三原始阵营、动态地图和建设队列。', '中文题包采用中文通称，阵营保留英文标识。'),
    reference('BUILD', 'Ironclad 2.20 正式公告存档，构建 26871593', 'https://steamdb.info/patchnotes/26871593/', 'store_build_history',
              '2026-11-23 正式构建、回放观察窗口与排名显示。', '只用本体已实装的普通对局和回放。'),
    reference('MEDIA', 'Stardock 正式版媒体指南', 'https://archive.stardock.com/sinsofasolarempire/sinsofasolarempire2/press/sins-documents/sinsii_mediaguide_aug2024.pdf', 'developer',
              '三个阵营、开局设置、科技、天体经济、星球槽和航道预览。', '数值按免费更新后的官方公告。'),
    reference('ORB', 'Stardock 开发日志：轨道演示', 'https://www.stardock.com/games/article/527795/sins-ii-dev-journal-13---gameplay-trailer-breakdown', 'developer',
              '星球绕转、相位航道变化和未来轨道预览。', '只是游戏时间和游戏地图。'),
    reference('ECO', 'Stardock 经济指南', 'https://stardock.atlassian.net/wiki/spaces/SSEFW/pages/1740898307/Economy%2BGuide', 'developer',
              'TEC 贸易分配、轨道开采、异质资源调查和精炼、瓦萨里资源构成。', '不沿用规则更新前的收入与各级容量。'),
    reference('FREE', 'Stardock 本体免费 1.5 更新', 'https://www.sinsofasolarempire2.com/article/539838/now-out-v15-diplomatic-repercussions-update-now-available-for-sins-ii', 'developer',
              '更新后人口经济、开采站、轨道穿梭机、科技树及快速开局。', '收入以现行版与游戏内悬浮提示为准。'),
    reference('V210', 'Ironclad 正式 2.10 更新档案', 'https://forums.sinsofasolarempire2.com/542719/october-2026-v2-10-update-change-log', 'developer',
              '盟友转移及收送净额、Advent Unity 范围、起点覆盖、AI 设定。', '仅采用本体玩家可用项目。'),
    reference('V20', 'Ironclad 正式 2.0 更新与免费界面改动', 'https://forums.sinsofasolarempire2.com/542335/september-2026-v2-0-harbinger-update-change-log', 'developer',
              '星球发展各级前后预览、发展面板和 DLC 上线区分。', '不采用 Harbinger 独占种族或地图。'),
    reference('V201', 'Ironclad 2.01 正式变更', 'https://forums.sinsofasolarempire2.com/542392/sins-ii-opt-in-v2-01-change-log', 'developer',
              'Advent 的专注转信用点研究及进入本体大厅的起始模式。', '避免使用后续可能浮动的兑换率。'),
    reference('VAS', 'Stardock 瓦萨里角色与功能指南', 'https://stardock.atlassian.net/wiki/spaces/SSEFW/pages/2061041703/Complete%2BVasari%2BGuide', 'developer',
              '相位共鸣、共鸣位与不同派系经济。', '只涉及不可迁移的游戏资源和研究界面。'),
    reference('ADV', 'Stardock Advent 角色与功能指南', 'https://stardock.atlassian.net/wiki/spaces/SSEFW/pages/2290548749/Complete%2BAdvent%2BGuide', 'developer',
              'Unity 游戏内资源、专注发展和阵营文化。', 'Unity 的范围规则已由 2.10 修订。'),
    reference('PLAY', 'Montu Plays Windows 正式本体 UI 实测', 'https://www.youtube.com/watch?v=QRo8yIjdAF0', 'firsthand_gameplay',
              '6:40 星球，15:04 地图，19:43 贸易，21:24 异质资源，24:03 星球物品及槽位。', '不沿用旧版本经济值。'),
]


SLOTS = [
    ('从哪种星图开局', '观察玩家重视可以重现的开局、陌生地图还是试验自己想验证的系统。', [
        ('开局可以选熟悉地图，也能随机生成。你想用哪张星图？', 'MEDIA SITE PLAY',
         [('熟悉图，换个阵营也能看出经济差别', 't'), ('随机图，想看看开场两边会是什么星球', 'w')]),
        ('标准开局和快速开局都能选。你现在想怎么开？', 'FREE MEDIA',
         [('开标准，从第一颗星慢慢铺资源和科研', 'g'), ('开快速，想早点把几颗星的建设一起试起来', 'b')]),
        ('大厅的起点预览已经出来。你想固定一颗起始星，还是保留地图分配？', 'V210 MEDIA',
         [('固定起始星，想换不同阵营比同一个开局', 'f'), ('保留分配，进图再决定先用哪条发展路线', 'i')]),
    ]),
    ('未来轨道的时间条', '观察玩家如何使用当前星图、未来预览与时间读数。', [
        ('想知道旁边的行星之后会接到哪。你拖未来轨道时间条，还是先按当前航道规划？', 'ORB MEDIA PLAY',
         [('拖时间条，想先看几个未来位置再做打算', 'p'), ('从当前星图开始，把眼下两颗星的发展排好', 'y')]),
        ('同一处轨道能自动预览，也能手动拖时间。你想用哪种看相位航道？', 'ORB MEDIA',
         [('自动播，想看几颗星是怎么慢慢换位置的', 'w'), ('手动拖，想找出连接发生变化前后的时点', 'f')]),
        ('发现一颗行星走得比想象中快。你先看它的整条轨迹，还是放大找它在哪个点接到别的星？', 'ORB MEDIA',
         [('看整条轨道，想弄懂整片星图的变化方向', 'p'), ('查连接点，想找出我原来没注意的那条通道', 'w')]),
    ]),
    ('一颗行星先升什么', '观察玩家在星球人口、经济、轨道空间和界面数值间排序。', [
        ('新球上的人口和采矿都能升一级。资源只够一项，你先点哪条？', 'V20 FREE ECO',
         [('升人口，想让这颗星长期多一点收入', 'g'), ('升采矿，手头几个项目现在就缺矿', 'q')]),
        ('这颗星的轨道设施快没位了，但采矿还能加一级。你先做什么？', 'V20 FREE MEDIA',
         [('扩后勤槽，把已经规划的轨道设施放进去', 'y'), ('先加采矿，下轮想多腾一些资源做别的', 'q')]),
        ('星球发展提示能看升一级的收益，也能看整条发展线。你比较两个选项时先看哪边？', 'V20 MEDIA',
         [('看这一格的前后变化，想清楚现在付钱值不值', 'f'), ('看整条轨道，先定这颗星最后要发展成什么', 'y')]),
    ]),
    ('异质资源从哪拿', '观察玩家在星球调查、精炼、现有需求和古物间的取舍。', [
        ('缺一种异质资源。可以安排精炼，也能调查一颗还没查过的星球。你先做哪边？', 'ECO MEDIA PLAY',
         [('先精炼，想让排在前面的项目尽快拿到材料', 'q'), ('先调查，想知道这颗星还能挖出什么', 'w')]),
        ('星球调查找到了古物，但你正在换这颗星的物品。你先留空槽再挑，还是现在就装？', 'MEDIA ECO PLAY BUILD',
         [('先留空槽，想把现有物品的用途比一遍', 'y'), ('先装古物，想看看装上之后面板有什么变化', 'f')]),
        ('自动队列能替你加上精炼等前置。只剩一份预算，你交给队列，还是把那个长项目挪后？', 'SITE ECO',
         [('交给队列，我现在就想把这项东西排起来', 'q'), ('先挪后，想把预算留给能立刻见效的项目', 'y')]),
    ]),
    ('TEC 把贸易点拨给谁', '观察玩家处理贸易点、币种与行星贸易港。', [
        ('TEC 还剩一个出口点，信用点和晶体都能加。你现在把它拨给哪个？', 'ECO SITE PLAY',
         [('给信用点，想让接下来能选的项目多一些', 'y'), ('给晶体，手头这项研究正差这一点', 'q')]),
        ('要再建一个贸易港，母星和冰行星都能放。你先比较两边的贸易槽，还是先补最方便的那颗？', 'ECO MEDIA',
         [('先比较，两种星球给的贸易槽可能不一样', 'p'), ('先补眼前最方便的星球，早点拿到出口点', 'q')]),
        ('TEC 贸易页可重新分配出口点。现在金属紧张，下个项目还要信用点。你先怎么设？', 'SITE ECO PLAY',
         [('先给金属，短缺消了就可以开始建', 'q'), ('先留在信用点，把后面几件事的开销预留好', 'y')]),
    ]),
    ('另外两族的面板', '观察玩家在相位共鸣与 Unity 专注的虚构系统中如何顾及不同目标。', [
        ('玩瓦萨里时，有资源可研究相位共鸣，也可以多做一处轨道采矿。你想先花在哪？', 'VAS ECO FREE',
         [('研究共鸣，想把这套独有功能早点打开', 'b'), ('补采矿，想让后面的建设都有资源可花', 'y')]),
        ('Advent 的新星球可升专注或人口。你先扩 Unity 范围，还是多留住处？', 'V210 ADV FREE',
         [('升专注，想看看范围会把哪些地方盖进去', 'f'), ('先加人口容量，想让这颗星还可以继续长', 'g')]),
        ('Advent 有几种专注兑换研究，眼下也能改善采矿。你先弄哪条？', 'ADV V201 BUILD',
         [('走兑换，我想看看专注能给信用点补多少', 'i'), ('走采矿，先补本局一直缺的矿物', 'y')]),
    ]),
    ('和盟友换什么', '观察玩家将礼物、虚构资源和外交界面放在哪个优先级。', [
        ('盟友能匀一些晶体给你。你想发一份资源报价，还是等自己的新设施产出？', 'V210 FREE ECO',
         [('发报价，想用两边各多出来的东西互相补', 'o'), ('等新设施，这次想看看自己的收入能不能接上', 'f')]),
        ('盟友报价页显示转出的数量和到账量。你先拿够开工的那份，还是重新商量交换？', 'V210 BUILD',
         [('按报价拿，正好可以把排好的项目开起来', 'q'), ('重新商量，想把双方拿到的量算得更合适', 'o')]),
        ('盟友能送来一种异质材料，自己也可以炼。你先发请求还是先排进精炼队列？', 'V210 ECO',
         [('发给盟友，想看这局能不能分头补材料', 'o'), ('排精炼，想知道升级后的工厂可不可以自己补足', 'f')]),
    ]),
    ('新科技卡在哪', '观察玩家检视科技树、当前资源和行星槽位来安排建设的方式。', [
        ('两个民用研究都等实验室。新槽只够建一处，你把它放在母星，还是安排到新球？', 'MEDIA FREE PLAY',
         [('放母星，先集中实验室照看正在跑的科技', 'y'), ('放新球，想让母星的槽留给别的经济建筑', 'b')]),
        ('科技树有一项等前置，也有一项已经能点。你先排想要的研究，还是让现在能做的先走？', 'SITE FREE MEDIA',
         [('排想要的，想让队列一路把前置接过去', 'y'), ('先点能做的，想早点在地图上用到一种新功能', 'q')]),
        ('有两种星球科技都能研究，你先选开新星球类型，还是升轨道开采？', 'FREE MEDIA ECO',
         [('先开新类型，想去眼前还不能发展的那颗星', 'w'), ('先升开采，想给已有星球多做一条资源线', 'g')]),
    ]),
    ('轨道绕过去的那一刻', '回顾玩家留意的星图细节、时序或视觉氛围。', [
        ('回想第一次看相位航道连法变化，你更记得时间条，还是星球的位置终于对上了？', 'ORB MEDIA',
         [('记得时间条，想把变化前后的几个时点重看一遍', 'p'), ('记得星球靠过去，看起来整张图突然动了', 'a')]),
        ('回到旧星图，你最想看最初的母星周围，还是后来才遇到的那片天体？', 'ORB MEDIA PLAY',
         [('看母星，喜欢熟悉的轨道把小星球连在一起', 'h'), ('看新天体，想想那次是怎么找到那片地方的', 'w')]),
        ('有了轨道穿梭机之后，你印象更深的是航行中的画面，还是星球发展好了以后轨道开始热闹？', 'FREE MEDIA',
         [('是航行的画面，喜欢看小船在星球附近来往', 'a'), ('是星球变热闹，我还记得它刚纳入版图时有多空', 'g')]),
    ]),
    ('记住三个阵营的什么', '回顾玩家想复盘各自独特的资源体系和星球建设。', [
        ('玩 TEC 时，你先记得哪个新贸易港开起来，还是记得贸易点换过之后哪种资源开始变多？', 'ECO SITE PLAY',
         [('记得新港，贸易网是一颗星一颗星连出来的', 'g'), ('记得换点，几条曲线的差别一眼就看出来', 'f')]),
        ('玩过瓦萨里后，你更想再研究一次相位共鸣，还是再试没有常规商业线的星球发展？', 'ECO VAS MEDIA',
         [('去查共鸣，想试这次还没走过的选择', 'i'), ('看星球经济，想弄明白矿物什么时候够用', 'y')]),
        ('回想 Advent 那局，你更记得 Unity 范围扩大，还是先把一个人口中心养起来？', 'V210 ADV FREE',
         [('记得 Unity，刚看懂一颗星可以影响多远', 'f'), ('记得人口中心，几次投入下去看着它慢慢长', 'g')]),
    ]),
    ('用回放看哪一面', '回顾玩家通过官方回放界面辨认自己的经营变化。', [
        ('回放里可开关观察窗口。你想留着帝国面板，还是先看完整星图？', 'BUILD ORB',
         [('留面板，想跟着比较几个时点的经济', 'f'), ('先关掉，想完整看看星球的位置如何变化', 'a')]),
        ('回放开到第一次凑齐古物的节点。你想回看之前调查过哪些星，还是继续到装上物品？', 'BUILD ECO PLAY',
         [('回看调查，想把几次发现的东西连起来', 'c'), ('继续到装上，想核对面板真正改了哪些项', 'f')]),
        ('重放第一次用快速开局的那局，你更想看前几分钟的建设顺序，还是直接看中段的产量？', 'BUILD FREE',
         [('看开头，想弄懂为什么那几项前置接得上', 't'), ('看中段，想确认开局选项有没有影响长期收入', 'f')]),
    ]),
    ('下回还想试什么', '回顾玩家偏好探索新星、把产业接稳或与朋友合力经营。', [
        ('下次摆同一张图，你更想熟悉母星周围的几颗行星，还是带另一阵营来看完全不同的面板？', 'MEDIA ORB SITE',
         [('继续认星球，把几条老路线的来去看清楚', 't'), ('换阵营，想同样的地图用另一种经济试试', 'i')]),
        ('打完一张图想再开，你对和盟友一起补资源印象更深，还是对自己炼出稀有材料更深？', 'V210 ECO FREE',
         [('记得和盟友交换，第一次发现两边缺的刚好不同', 'o'), ('记得自己精炼，想看还有哪些材料没做过', 'c')]),
        ('你已经试过实验室与轨道开采一起发展。再开一局更想按旧办法做顺，还是换一次建设顺序？', 'MEDIA FREE ECO',
         [('想照那套把先后做得更顺，少让研究空等', 't'), ('想换开采和实验室的顺序，看哪一步会变', 'i')]),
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
            'interpretation_boundary': '按 Windows Steam 2.20 本体普通对局中选择的派系、天体、面板与已开放条件作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.sins-of-a-solar-empire-ii', '太阳帝国的原罪2', ['steam-1575940'],
    'Windows Steam 正式本体 2.20（public 26871593）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Windows Steam App 1575940，2024-08-15 发售；正式 2.20 公开构建 26871593（2026-11-23）。',
           '三大原始阵营、普通星图、星球建设以及免费更新后的人口、外交与观察界面。',
           '相位、天体经济及交易均为该游戏独有的模拟界面，涉及派系技能按当局已解锁状态。'),
)]
