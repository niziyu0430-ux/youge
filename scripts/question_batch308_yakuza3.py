"""SEGA's 2021 Steam port of Yakuza 3 Remastered (1088710)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('YK308_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：人中之龙３', 'https://store.steampowered.com/app/1088710/?l=schinese',
            'official_product', '商店简中名和原生 Steam 游戏 ID', '只用 2021 年电脑高清移植。'),
    _source('SEGA', 'SEGA：2021 年 Steam 高清合集发布实机',
            'https://www.youtube.com/watch?v=Cb8jJ1kBheA', 'official_gameplay',
            '初代故事的高清移植|Windows、Steam 正式发行|本作的海滩和神室町画面', '三部合集中只取第 3 部。'),
    _source('VERSION', '世嘉公告：人中之龙３高清版与极３分别发行',
            'https://ryu-ga-gotoku.com/cn/info/detail/003947.html', 'official_update',
            'Remaster 与 2026 新版各有安装条目|原高清版仍在桐生一马整合套装',
            '本题包按高清旧版内容编写。'),
    _source('GUIDE', 'GameFAQs 原版 PC 流程与地图',
            'https://gamefaqs.gamespot.com/pc/308782-yakuza-3-remastered/faqs/55807', 'firsthand_gameplay_reference',
            '孤儿院各章节|牵牛花日常、散步、街区、餐单、出租与存档', '用同版实玩验证。'),
    _source('BEACH', '高清版第 2 章实玩记录',
            'https://gamefaqs.gamespot.com/ps4/239455-yakuza-3-remastered/faqs/77723/chapter-2-the-ryudo-encounter',
            'firsthand_gameplay_reference', '泉晚饭前未回|海边鱼竿|桐生的房间',
            '剧情用 PC 同版流程交叉核对。'),
    _source('CH3', '高清版第 3 章实玩记录',
            'https://gamefaqs.gamespot.com/ps4/239455-yakuza-3-remastered/faqs/77723/chapter-3-power-struggle',
            'firsthand_gameplay_reference', '志郎、邻居、单轨电车、高尔夫三洞|家里开会',
            '剧情用 PC 同版流程交叉核对。'),
    _source('SUB', '高清版第 4 章支线实玩记录',
            'https://gamefaqs.gamespot.com/ps4/239455-yakuza-3-remastered/faqs/77723/chapter-4-substories',
            'firsthand_gameplay_reference', '牵牛花捉迷藏|教小豆坐下|市场鲷鱼及金枪鱼两种途径',
            '只取与 PC 同版流程吻合的支线。'),
    _source('TRUST', '高清版本：遥的信赖实玩对照',
            'https://gamefaqs.gamespot.com/ps4/239455-yakuza-3-remastered/faqs/77723/harukas-trust',
            'firsthand_gameplay_reference', '遥同行的章节和餐店、唱歌、棒球及兴趣物件|奖励',
            '涉及相应档位的题都写明已接到该请求。'),
    _source('VIDEO', 'Steam 实录：遥的信赖',
            'https://www.youtube.com/watch?v=jO-H3cdnfyM', 'firsthand_gameplay_reference',
            '02:42 夹猫玩偶|10:16 Mach Bowl|27:49 琉球 M Store|32:05 牵牛花海边鱼',
            '仅 PC 高清移植实玩。'),
    _source('SIDE', 'Steam 高清版实玩：小游戏、列表和沙滩',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2512675103',
            'firsthand_gameplay_reference', '保龄球、钓鱼、台球、高尔夫、卡拉 OK|海滩清理、自由漫游',
            '不含战斗技术或付费机制。'),
    _source('CH10', '高清版第 10 章实玩记录',
            'https://gamefaqs.gamespot.com/ps4/239455-yakuza-3-remastered/faqs/77723/chapter-10-unfinished-business',
            'firsthand_gameplay_reference', '回牵牛花、早晚变化、绫子帮大家操心|城际切换',
            '只取家庭和地图，使用 PC 同版流程交叉核对。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['YK308_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按人中之龙３高清版的经历作答，没玩过该处可换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'yakuza3pc308', '人中之龙３', ['steam-1088710'],
    'SEGA 2021 年发布的 Steam 高清移植 Yakuza 3 Remastered，独立于 2026 年《极３》。',
    [
        _slot(1, '院里先找谁', '观察优先帮忙、观察和带大家一起行动的取舍。', [
            ('晚饭前泉还没回来', '牵牛花快开饭，泉还没回来。你从哪里找起？', 'PC SEGA BEACH GUIDE',
             [('先去院子看一圈', 'p'), ('和遥一起往海边找', 'r')]),
            ('志郎心情不好', '听说志郎放学后不太开心，你会直接找他还是先问太一他们？', 'GUIDE CH3',
             [('去屋里看看志郎，先听他怎么说', 'r'), ('去海边问问太一和光雄', 'p')]),
            ('开会前分头叫孩子', '要叫孩子们进餐厅开会，你先往厨房找遥，还是去院子叫绘理和泉？', 'CH3 GUIDE',
             [('先找厨房里的遥', 'r'), ('先去院里把两个人叫回来', 'y')]),
        ]),
        _slot(2, '留在牵牛花做什么', '观察喜欢探索、收集或安心做一件小事。', [
            ('捉迷藏绕场', '孩子们在牵牛花玩捉迷藏。你会先扫院子，还是抬头往高处看？', 'SUB GUIDE',
             [('挨着院里的家具找一遍', 'p'), ('先抬头，看屋顶有没有人', 'w')]),
            ('小豆还在学坐下', '泉在院里教小豆坐下。你会停下来看小豆学，还是接着走？', 'SUB GUIDE',
             [('留下帮泉练一轮', 'r'), ('先去办自己的事', 'g')]),
            ('门口海边的清理与鱼竿', '牵牛花门口的海滩上有垃圾，鱼竿也在。你先做哪件事？', 'BEACH SIDE',
             [('沿着岸边清掉几样垃圾', 'c'), ('拿起鱼竿钓一会儿', 'h')]),
        ]),
        _slot(3, '想去镇上做哪件事', '比较按剧情、临时支线和店内娱乐安排路线。', [
            ('议员在球场', '邻居说议员在高尔夫球场，地图上也有支线问号。你先去哪？', 'CH3 GUIDE',
             [('坐单轨电车去球场找人', 'g'), ('先看看街上的新问号是什么', 'w')]),
            ('琉球卡拉 OK 和 Aqua Sky', '在琉球街闲下来，你先去初町唱歌，还是去 Aqua Sky 打台球？', 'SIDE GUIDE',
             [('进卡拉 OK，选首想唱的歌', 'a'), ('去台球桌打一局', 't')]),
            ('夜晚一起逛还是独自出门', '第四章遥问要不要一起逛街。你怎么安排这一段？', 'GUIDE TRUST',
             [('接受，先听她想去哪', 'r'), ('先一个人走，看看有没有支线', 'w')]),
        ]),
        _slot(4, '碰到一道能多试的小游戏', '观察调低目标、换活动与继续练的取舍。', [
            ('球场三洞可以重来一杆', '和议员打三洞时失手，游戏问要不要重来。你会怎么选？', 'CH3 GUIDE',
             [('重来一杆，看看能不能打顺', 't'), ('接受这一杆，接着打下去', 'g')]),
            ('遥在 Mach Bowl 的比赛', '陪遥在 Mach Bowl 打完一场，离想要的分还差一点。接下来呢？', 'TRUST VIDEO SIDE',
             [('再开一局练一练', 't'), ('把保龄球先放下，去逛下一处', 'w')]),
            ('打台球时的九球与八球', '在 Aqua Sky 打台球，你更想先玩九球还是八球？', 'TRUST SIDE GUIDE',
             [('来一局九球，顺着球号往下打', 't'), ('来一局八球，自己选想先处理哪颗', 'p')]),
        ]),
        _slot(5, '手里资源要往哪里用', '比较省游戏币、陪伴角色和积累图鉴。', [
            ('市场里的鲷鱼支线', '市场那条鲷鱼支线，厨师肯收钱，也肯换金枪鱼。你选哪种？', 'SUB GUIDE',
             [('付差价，先把鲷鱼带回去', 'g'), ('去海边钓条金枪鱼再回来', 't')]),
            ('娃娃机补奖品', '中道大街的娃娃机没摆你缺的款。你会怎么办？', 'SIDE GUIDE',
             [('和店员说一声，换一批奖品', 'c'), ('先抓眼前摆着的款，留着下次再找', 'h')]),
            ('鱼卖掉或留着', '在牵牛花海边钓上鱼了，去琉球市场时你会怎么处理？', 'SIDE GUIDE',
             [('去鱼摊卖掉，补点手头零钱', 'y'), ('先留着看钓到的品种，今天不卖', 'c')]),
        ]),
        _slot(6, '满足遥的游戏内请求', '观察完成一件小事、陪伴和追求挑战的选择。', [
            ('剧场前猫玩偶', '遥想要剧场前 SEGA 店的三花猫玩偶，你会现在抓吗？', 'TRUST VIDEO',
             [('进店试着给她抓一只', 'r'), ('先逛别处，过一会儿再回来', 'w')]),
            ('神室町遥想唱卡拉 OK', '遥提出想去唱卡拉 OK，进店后你更想玩哪一种？', 'TRUST SIDE',
             [('给遥伴奏，跟上她的节奏', 'r'), ('先点桐生自己的歌唱一轮', 'a')]),
            ('遥的海葡萄奶昔', '琉球同行时遥想喝海葡萄奶昔。到 Smile Burger 了，你会怎么选？', 'TRUST GUIDE',
             [('现在买给她，休息一下再走', 'h'), ('把请求记着，下一次顺路再买', 'y')]),
        ]),
        _slot(7, '从熟街上找什么', '比较走近看小细节、收集和漫步的优先级。', [
            ('琉球市场两层', '走进琉球公设市场，你先逛一楼鱼摊，还是直接去二楼看看餐馆？', 'GUIDE SIDE',
             [('在一楼看各摊位都卖什么', 'w'), ('去二楼看看游戏菜单', 'h')]),
            ('琉球钥匙与对应储物柜', '捡了琉球的储物柜钥匙，你会立刻去开，还是多找几把一起去？', 'GUIDE SIDE',
             [('先去柜子那边看这把开出什么', 'g'), ('接着逛，攒几把再跑一趟', 'c')]),
            ('空闲时看新信件', '神室町逛到一半，马克发来游戏里的取景提示。你怎么做？', 'GUIDE',
             [('先展开邮件，去看看提到的地方', 'p'), ('沿原路线逛，空下来再回邮件', 'w')]),
        ]),
        _slot(8, '准备离开这一区', '区分继续故事、陪伴和保留本地探索时间。', [
            ('冲绳要去机场前', '要坐单轨电车去机场了，你会直接出发，还是回牵牛花一趟？', 'GUIDE TRUST',
             [('直接选机场，接着玩下一段', 'g'), ('先回院里看看，走前再留一会', 'r')]),
            ('第十章琉球与神室町切换', '到第十章，车站能换去神室町，琉球还有没做的支线。你先留哪儿？', 'CH10 GUIDE',
             [('先留在琉球，把支线补一下', 'c'), ('改去神室町看看那边的事', 'w')]),
            ('神室町的遥和伊达', '后期在新瑟蕾娜见到遥，你想带她继续逛，还是让她留在伊达身边？', 'GUIDE TRUST',
             [('一起出去，看看她想做什么', 'r'), ('让她留在店里，桐生自己去办事', 'g')]),
        ]),
        _slot(9, '孩子们留在记忆里的样子', '比较体会亲情、同伴和日常。', [
            ('牵牛花的餐桌与院子', '回想牵牛花，最先浮现在眼前的是餐桌上的大家，还是孩子们常待的院子？', 'SEGA GUIDE CH3',
             [('餐桌，大家围在一起谈各自的事', 'r'), ('院子，那些孩子自己找乐子的镜头', 'h')]),
            ('志郎听到事情有了着落', '志郎那段里，你更记得哪一处？', 'CH3 GUIDE',
             [('在屋里一点点听他讲学校的事', 'r'), ('从球场回家，说事情有着落了', 'g')]),
            ('绫子帮大家做事', '后面聊到绫子平时帮大家做事，哪一点更让你记住她？', 'CH10 GUIDE',
             [('她一直留意别人有没有事要帮', 'r'), ('她也希望有人问问自己累不累', 's')]),
        ]),
        _slot(10, '地图让你记住什么', '比较建筑氛围、区域差异与行走感。', [
            ('两座城市的视觉反差', '高清版里，你记得更清楚的是冲绳海边，还是神室町亮灯的街道？', 'PC SEGA VERSION',
             [('海边，那块地方空下来就想多停会儿', 'h'), ('神室町，招牌和人都挤在一条街里', 'a')]),
            ('琉球交通和鱼摊', '在琉球闲逛时，你更喜欢公设市场的摊位，还是搭单轨电车来回的感觉？', 'GUIDE CH3',
             [('市场，能逐个转进去看看', 'w'), ('电车，一下就从闹街回到牵牛花附近', 'h')]),
            ('老街的两处熟地标', '说起神室町，你会先想到千禧塔还是剧场前广场？', 'SEGA GUIDE',
             [('千禧塔，一眼就知道自己走到哪了', 'p'), ('剧场前广场，总想再顺路去看看', 'w')]),
        ]),
        _slot(11, '哪件小事玩完会高兴', '区别一起做事、个人进步和放松。', [
            ('遥的奖励之中两类', '陪遥逛街积累信赖时，小点心和她送的护身符，你更记得哪个？', 'TRUST VIDEO',
             [('她愿意把点心分给桐生', 'h'), ('收到还能留在物品栏里的护身符', 'c')]),
            ('球场与台球厅', '琉球的小游戏里，你更容易为了哪种好结果再来一局？', 'CH3 SIDE',
             [('高尔夫的一洞打得比上次顺', 't'), ('台球里看准自己想走的一串球', 'p')]),
            ('牵牛花海岸的琐事', '牵牛花门前的海滩，你回想起来更喜欢哪种收获？', 'SIDE BEACH',
             [('钓上这趟没遇过的鱼', 'c'), ('捡完东西，岸边干净了一些', 'h')]),
        ]),
        _slot(12, '还想再玩的一样', '观察补进度、陪角色和达到分数的重玩动机。', [
            ('通关后的自由漫游', '通关后再开自由漫游，你更想回琉球补支线，还是重温神室町的小游戏？', 'GUIDE SIDE',
             [('回琉球，找以前没碰到的人和事', 's'), ('去神室町，把以前的分数再提高一点', 't')]),
            ('棒球课和屋顶捉迷藏', '回看牵牛花的日常，你更想重玩棒球那一段，还是再跟孩子们捉迷藏？', 'SUB GUIDE',
             [('玩棒球，看看自己能打出什么成绩', 't'), ('捉迷藏，回想他们各自会躲在哪', 'r')]),
            ('唱歌或抓新款', '再到神室町，歌单还有没唱过的，娃娃机也缺收藏。你想先补哪边？', 'SIDE GUIDE',
             [('去卡拉 OK，把没唱的歌点一遍', 'a'), ('去电玩店，找还没收进列表的玩偶', 'c')]),
        ]),
    ],
)]
