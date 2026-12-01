from question_authoring import SIGNALS, pack


PREFIX = 'PH1937780'
DIARIES = 'https://commons.wikimedia.org/wiki/TimedText:Total_War-_PHARAOH_-_'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', '世嘉官方简中 Steam 原版', 'https://store.steampowered.com/app/1937780/Total_War_PHARAOH/?l=schinese', 'developer', '《全面战争：法老》原版范围。地图从尼罗河到安纳托利亚，开局可调整位置、灾害和资源。', '王朝版另有独立应用。'),
    reference('BUILD', '原版 Steam 正式构建', 'https://steamdb.info/app/1937780/depots/', 'store_build_history', 'Windows public 17040191 和简中数据包。', '不混用王朝版构建号。'),
    reference('SEPARATE', 'Creative Assembly 的原版与王朝版区分公告', 'https://steamcommunity.com/app/1937780/discussions/0/4515505814162186733/', 'developer', '原版和王朝版独立安装，存档互不通用。', '只写该说明指定的原版。'),
    reference('LAUNCH', '世嘉原版发售新闻稿', 'https://sega.prezly.com/total-war-pharaoh-is-out-now', 'developer', '八名首发角色、埃及/迦南/赫梯、梅尔涅普塔留下权力空缺。', '不以历史记载推导游戏规则。'),
    reference('FAQ', '世嘉玩家支持原版角色列表', 'https://support.sega.com/hc/en-us/articles/18985574574865-TOTAL-WAR-PHARAOH-UPDATED-FAQ-DECEMBER-2023', 'developer', '原版十个领袖的派系和角色名。', '此 FAQ 后半是未来计划，不作为原版现有内容。'),
    reference('TIDE', '开发者 High Tide 官方演示', 'https://www.youtube.com/watch?v=i6FHAqyyW-U', 'developer', '海上民族的舍尔登和佩列塞特免费开放，有两个可选领袖。', '不引用 DLC 或现实军事内容。'),
    reference('PATCH', 'Creative Assembly 原版 1.1.0 公告', 'https://store.steampowered.com/news/posts/?enddate=1706108852&feed=steam_community_announcements', 'developer', 'High Tide 免费追加、胡夫和哈特谢普苏特的遗产、前哨。', '仅使用原版已实装内容。'),
    reference('SETUP', '原版战役设置官方演示字幕', DIARIES + 'Campaign_Customisation.webm.en.srt', 'developer', '随机起点、开局储备、地图资源、灾害和研究速度。', '不引用王朝版后加的寿命菜单。'),
    reference('LEGACY', 'Creative Assembly 原版开发日志第 2 篇', 'https://store.steampowered.com/news/posts/?enddate=1689085232&feed=steam_community_announcements', 'developer', '原版古代遗产和降低建设成本、提高产出的研究命令。', '限原版的游戏研究和传统。'),
    reference('KHUFU', '原版胡夫遗产实机机制记录', 'https://totalwar.fandom.com/wiki/Ancient_Legacies/Khufu', 'firsthand_gameplay', '只在各奇观指定的前哨位置动工，奇观面板列出各处效果。', '不用王朝版额外建筑。'),
    reference('EXPEDITION', '原版 Steam PC 玩家记录的商旅操作', 'https://steamcommunity.com/app/1937780/discussions/0/4036977035353284739/', 'firsthand_gameplay', '哈特谢普苏特的派遣路线、多个聚落和各站商品选择。', '分别是运行中实见的贸易选项，不声称每站交易相同。'),
    reference('OUTPOST', '原版开发日志第 1 篇官方字幕', DIARIES + 'Dev_Diary_-1.webm.en.srt', 'developer', '省份前哨的纪念碑、神龛、资源和拜访效果。', '不写军队行军或布置。'),
    reference('OUTPOSTPLAY', '2023 原版 PC 前哨实机', 'https://www.youtube.com/watch?v=k9H-6-Egyuc&t=12s', 'firsthand_gameplay', '预设地块、贸易前哨、纪念碑、神龛、同省建筑选择。', '限游戏内建设栏作用。'),
    reference('TAUSRET', '陶斯瑞特原版战役官方演示字幕', DIARIES + 'Tausret_Gameplay_Showcase.webm.en.srt', 'developer', '拜访奥西里斯祭祀中心、地方神祇、前哨祈祷、陶斯瑞特和赛提的议价。', '限虚构行动和人物演出。'),
    reference('CIV', '原版开发日志第 4 篇官方字幕', DIARIES + 'Dev_Diary_-4.webm.en.srt', 'developer', '繁荣、危机和崩溃的地图变化，两种王权传统和王冠。', '无王朝版的爱琴海和美索不达米亚宫廷。'),
    reference('COURT', 'GameWatcher 原版 PC 前 50 回合实玩', 'https://www.gamewatcher.com/previews/total-war-pharaoh-preview/13399', 'firsthand_gameplay', '宫廷请求、觐见日、头衔、王室命令、埃及与赫梯的王室传统。', '不用预览版面板数值推定当前平衡。'),
    reference('CROWN', '原版王室传统与王冠实玩记录', 'https://totalwar.fandom.com/wiki/Royal_Tradition', 'firsthand_gameplay', '埃及王冠、加冕条件、外观和界面被动效果。', '只问原版王冠，不使用王朝版追加王权。'),
    reference('ACH', '原版 Steam 官方成就', 'https://steamcommunity.com/stats/1937780/achievements/', 'developer', '建筑奇观、贸易遗产、阿肯那顿创建新神及王权目标。', '成就仅用来印证机制存在。'),
]


SLOTS = [
    ('原版战役怎么开', '以实际派系、地理和免费内容选开局。', [
        ('想从埃及开新档。这次选陶斯瑞特经营城市，还是选拉美西斯走另一段开场？', 'STEAM LAUNCH TAUSRET',
         [('选陶斯瑞特，想看看她能把几座城发展成什么样', 'g'), ('选拉美西斯，想走一遍他的继位故事', 's')]),
        ('原版开档时，你更想去安纳托利亚看赫梯宫廷，还是从迦南的 Bay 开始？', 'STEAM LAUNCH CIV COURT',
         [('去安纳托利亚，想换一套宫廷规则', 'p'), ('从迦南开始，想玩 Bay 的开场和人际关系', 'o')]),
        ('第一次试免费《High Tide》，你想开 Iolaos 的舍尔登，还是 Walwetes 的佩列塞特？', 'TIDE PATCH FAQ',
         [('选舍尔登，想看 Iolaos 的开场', 'w'), ('选佩列塞特，想看 Walwetes 怎么安顿自己的人', 'o')]),
    ]),
    ('新档这项规则改不改', '用原版的地理、资源和环境三个独立设置。', [
        ('还想玩上次那名领袖。开局位置选默认，还是打乱重来？', 'STEAM SETUP',
         [('默认，想从熟悉的城把上次的事做完', 't'), ('打乱，想看看同一个人会落到哪里', 'w')]),
        ('自定义战役时只想放宽一项。你多给开局一笔资源，还是让地图上的资源更足？', 'SETUP STEAM',
         [('多给开局储备，前几回合就能修想修的东西', 'f'), ('给地图加资源，让后面每处聚落都有点盼头', 'g')]),
        ('上次印象最深的是缺粮那几年。这次你把灾害调少，还是保持默认？', 'SETUP STEAM CIV',
         [('调少，想专心经营有好几处工地的省', 'g'), ('保留默认，想等灾害到了再看自己会怎么改', 'i')]),
    ]),
    ('这个王权目标怎么挑', '对比埃及和赫梯原版传统、正统性及王冠的用法。', [
        ('Bay 的档刚开放王室传统。你去争埃及法老的位置，还是试赫梯大王这条线？', 'CIV COURT LAUNCH',
         [('去埃及，想把原来比较熟的宫廷走完', 't'), ('试赫梯，想看看另一套王室权力怎么用', 'p')]),
        ('离下一档正统性还差一点。你先去宫廷争一项有加成的职位，还是在现成的空前哨建纪念碑？', 'COURT CIV OUTPOSTPLAY',
         [('先问职位，想先把熟悉的宫廷关系用起来', 'o'), ('先立碑，想给这片地方留下一处看得见的建筑', 'b')]),
        ('拿到埃及王冠菜单后同时有两顶可戴。你先试效果最贴合当前目标的，还是先戴最想看的那顶？', 'CROWN CIV ACH',
         [('挑效果，眼前正好有一件事用得上', 'q'), ('戴想看的，有机会就想看看角色换上是什么样', 'p')]),
    ]),
    ('古代遗产怎么走', '用遗产选择、固定奇观地点和贸易路线作不同决定。', [
        ('选埃及古代遗产。你跟哈特谢普苏特做商旅，还是跟胡夫建奇观？', 'LEGACY PATCH ACH',
         [('选商旅，想看看沿路能换回些什么', 'w'), ('选胡夫，想在地图上留下几座自己挑的建筑', 'b')]),
        ('拿到胡夫遗产后，一处指定前哨可以建奇观，省会也等着升级。材料这回先给哪边？', 'LEGACY KHUFU PATCH',
         [('给奇观，想先看看指定地点竣工后的样子', 'b'), ('给省会，先把每天用着的那座城办好', 't')]),
        ('哈特谢普苏特的商队可以顺路多停几站。你加一站找缺的货，还是尽早让它带着现成的货回来？', 'EXPEDITION LEGACY ACH',
         [('加站，缺的那种货绕一下也值得', 'i'), ('按原路早回来，家里马上用得上已有的东西', 'f')]),
    ]),
    ('地方神祇这次怎么安排', '使用神祇发现、前哨祈祷和阿肯那顿遗产三个菜单。', [
        ('大地图上找到了奥西里斯的祭祀中心。你先过去认这位神，还是先让手头那条城市建设线走完？', 'TAUSRET OUTPOST',
         [('先过去，想弄清这地方能给什么新选择', 'w'), ('先修城，等这批建筑完工再改安排', 'g')]),
        ('已经信奉了一位神，邻近聚落有一个空前哨。这里造神龛供祈祷，还是造贸易前哨补产出？', 'TAUSRET OUTPOST OUTPOSTPLAY',
         [('造神龛，这一带终于能用上选的神', 's'), ('做贸易前哨，这座城眼下更缺稳定产出', 'q')]),
        ('已经走阿肯那顿遗产，面板上有可用神祇的不同效果。你先去找新神扩充选择，还是用已知的开始选？', 'LEGACY TAUSRET ACH',
         [('先找新神，想看还有哪种效果能留下', 'i'), ('先用已知的，有两个效果正合目前的档', 'r')]),
    ]),
    ('这笔资源先用在哪', '让同一回合里可做的前哨、交换和省内建设形成取舍。', [
        ('省里最后一块空前哨只能再放一栋。你选能补资源的贸易前哨，还是能加正统性的纪念碑？', 'OUTPOST OUTPOSTPLAY CIV',
         [('选贸易前哨，想先缓解每回合的缺口', 'q'), ('选纪念碑，想先把自己在这儿的名位立住', 'b')]),
        ('赛提手上有你缺的木材，你也有富余的食物。你想先谈一笔交换，还是留着粮食等下一回合？', 'TAUSRET LAUNCH',
         [('现在换木材，好让等开的工地能动起来', 'f'), ('先留粮，想等下一轮收成再重新算', 'y')]),
        ('省内小聚落产资源，省会也有新建筑可造。钱只够动一个，你先补当前缺的材料，还是先给省会增加一种功能？', 'OUTPOST TAUSRET STEAM',
         [('先补材料，后面几个工地都在等它', 'q'), ('先修省会，我想早点看到那栋楼能做什么', 'i')]),
    ]),
    ('地图开始变样之后', '把原版文明支柱、灾害与仍可用的开档设置写进不同场景。', [
        ('战役从繁荣转成危机，地图颜色也变了。你先读文明支柱面板，还是先打开家里那几个聚落的产出表？', 'CIV STEAM',
         [('看文明支柱，想知道这次为什么会变', 'p'), ('看产出表，先弄清哪处城最需要补资源', 'q')]),
        ('尼罗河边刚遇到旱情。你先把眼前那栋建筑缓一回合留资源，还是按原计划把它修起来？', 'CIV STEAM OUTPOST',
         [('先缓一回合，想等产出稳一点再花', 'y'), ('照修，那栋楼已经等了好几个回合', 'f')]),
        ('地图已经进了危机，当前研究可以补生产，也有一项能省下修城的材料。这次你先做哪边？', 'CIV LEGACY STEAM',
         [('先补生产，让接下来每回合多一点进账', 'g'), ('先省建材，有几栋楼我正在等它开工', 'f')]),
    ]),
    ('在宫廷里先办什么', '以觐见日、宫廷职位和王室命令作选择，避免复述文本。', [
        ('离下次觐见日还有一阵。你先用这回合的宫廷机会做一件小事，还是等觐见日再正式请求？', 'COURT CIV',
         [('先做小事，把眼下能办的办了', 'f'), ('等觐见日，想把机会留给更重的请求', 'y')]),
        ('宫廷里空出一个你能争取的职务。你试着争它，还是先把跟现任官员的关系处好？', 'COURT CIV',
         [('先争职务，看看拿到后可以办哪些事', 'i'), ('先顾关系，想让认识的人以后还愿意相帮', 'o')]),
        ('宫廷里有位官员愿意欠你一个人情。你现在开口请他帮忙，还是先把这笔人情留着？', 'COURT CIV',
         [('现在开口，手头有个目标正好用得上', 'f'), ('先留着，后面应该会有更想办的事', 'y')]),
    ]),
    ('最记得哪段遗产', '回想商旅、奇观和可亲自定神的不同落点。', [
        ('哈特谢普苏特的第一趟商旅回来后，你更记得带回了什么，还是路上停过哪几座城？', 'LEGACY EXPEDITION PATCH',
         [('记得货物，当时有样东西终于凑齐了', 'q'), ('记得那几站，原来没留意过那些地方', 'w')]),
        ('胡夫的第一座奇观完工那刻，你对照的是地图上终于有了它，还是面板那项一直在等的收益？', 'KHUFU LEGACY ACH',
         [('记得地图，想了好几回合才让那儿有了样子', 'b'), ('记得收益，面板里一直空着的效果终于有了', 'q')]),
        ('玩过阿肯那顿档的话，你更记得为新神选效果，还是新神终于有自己祭祀地点那一刻？', 'LEGACY ACH OUTPOST',
         [('记得选效果，第一次能自己决定信仰给什么', 'r'), ('记得祭祀地点，地图上开始有人敬这位新神', 's')]),
    ]),
    ('哪个角色和宫廷留了印象', '从原版开场、外交条目与两类宫廷回看角色。', [
        ('原版埃及开场，你先想起梅尔涅普塔走后起的争端，还是看到第一顶能戴的王冠？', 'LAUNCH CIV CROWN',
         [('记得开场，王位空出来后那些熟面孔各有打算', 's'), ('记得王冠，选出来以后角色的样子变了', 'p')]),
        ('陶斯瑞特那一档，你更记得跟赛提谈条件，还是回自己城里看新建筑带来了什么？', 'TAUSRET LAUNCH',
         [('记得赛提，和她有关的对话比数字更留得住', 'o'), ('记得自己的城，几个建筑的变化都还想得起来', 'g')]),
        ('玩过赫梯大王和埃及法老的话，你到现在更想重开哪边？', 'CIV COURT',
         [('想回赫梯，那边的宫廷让我还想再试一次', 'p'), ('想回埃及，已经选过的王冠和制度有种熟悉感', 't')]),
    ]),
    ('哪处地图或更新最想重看', '从地貌、版本内两种开场和祭祀地点回顾具体画面。', [
        ('原版大地图里，尼罗河沿岸和安纳托利亚高地，你更想把镜头拉近看哪里？', 'STEAM LAUNCH CIV',
         [('看尼罗河，想再看河两旁一座座城怎么排', 'g'), ('看安纳托利亚，想再逛一遍旧档没走完的地带', 'w')]),
        ('玩过佩列塞特后，更想重看他们刚出现的海边，还是他们后来安顿下来的聚落？', 'PATCH TIDE FAQ',
         [('重看海边，刚开档时还不知道会去哪儿', 'w'), ('重看安顿的地方，那些城是自己一点点选出来的', 'g')]),
        ('用过地方神祇后，你更记得奥西里斯的祭祀中心，还是离自家聚落最近的那座神龛？', 'TAUSRET OUTPOST',
         [('记得祭祀中心，第一次知道可以去那儿发现新神', 'w'), ('记得自家附近的神龛，经过好多次都能想起它', 't')]),
    ]),
    ('回看这一档是怎么变化的', '以文明状态、灾害和本来不同的开档结果收尾。', [
        ('繁荣时地图明亮，到崩溃后灰暗了许多。这两段里你更想留哪一张地图画面？', 'CIV STEAM',
         [('留繁荣，那时修起来的聚落还看得清楚', 'b'), ('留崩溃，很少有一整张游戏地图变化这么明显', 'p')]),
        ('老档遇到过一次让几座城一起难起来的旱季。你更记得地图上那块地方变了，还是自己怎么算剩下的一点资源？', 'CIV OUTPOST',
         [('记得地图，换季以前没想到那边会变成这样', 'w'), ('记得结余，当时靠取消几件事才把资源留住', 'y')]),
        ('用过随机起点后，你更想再看同一个领袖在别处怎么开，还是把这次抽到的地方从头再玩一次？', 'SETUP STEAM',
         [('再随机一次，两个开局很可能就是两段不同的故事', 'i'), ('留这张地图，上次还有些事没办完', 't')]),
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
            'interpretation_boundary': '按 Steam Windows《全面战争：法老》2023 原版及免费 High Tide 更新体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.total-war-pharaoh', '全面战争：法老', ['steam-1937780'],
    'Steam Windows 2023 原版正式内容（public 17040191；含免费 High Tide）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1937780，官方简中原版，使用埃及、迦南、赫梯和免费海上民族战役。',
           '仅使用原版地图和埃及、赫梯的王室传统，以及原版可用古代遗产。',
           '与 Steam App 2951630 的王朝版分别出题，不互用选项、地图及存档。'),
)]
