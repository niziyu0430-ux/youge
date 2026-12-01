"""SEGA's 2021 Steam port of Yakuza 5 Remastered (1105510)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('YK309_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：人中之龙５ 实现梦想者', 'https://store.steampowered.com/app/1105510/?l=schinese',
            'official_product', '高清版独立 Steam 条目和简中产品名', '以 Steam PC 本体为准。'),
    _source('SEGA', '世嘉官方：五位人物和五个城市', 'https://ryu-ga-gotoku.com/asia_en/story/five/',
            'official_product', '福冈、札幌、大阪、名古屋和东京的主线|众人的梦想', '只取第 5 部剧情。'),
    _source('PORT', 'SEGA 2021 年 Steam 高清版发布实录', 'https://www.youtube.com/watch?v=Cb8jJ1kBheA',
            'official_gameplay', '2021 年 Windows 版|第 5 部人物与舞台画面', '合集里只取第 5 部。'),
    _source('TAXI', '同版实玩：永洲出租车公司任务界面',
            'https://gamefaqs.gamespot.com/pc/308784-yakuza-5-remastered/faqs/72848/taxi-driver',
            'firsthand_gameplay_reference', '聊天任务与普通载客|出租车点数和自由任务列表',
            '只谈游戏内选单、角色聊天和车身外观。'),
    _source('CAR', '同版体验：车身改装和车队语音',
            'https://origin.ludo.guide/guide/yakuza-5/taxi-driver',
            'firsthand_gameplay_reference', '游戏内车漆与车贴|任务列表|车队选曲',
            '车贴只用于已开放的高清自由冒险。'),
    _source('STAGE', '同版实玩：遥的偶像工作完整列表',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/the-road-to-fame',
            'firsthand_gameplay_reference', '握手、合照、电视节目和演出|街舞|事务所等级和来信',
            '与 Steam 的同版演出实录交叉。'),
    _source('STAGEVIDEO', '高清版实录：遥的偶像工作',
            'https://www.youtube.com/watch?v=CH1PvKVmnc8',
            'firsthand_gameplay_reference', '握手会、跑步节目、采访、小舞台和选项实际画面',
            '仅游戏里的工作和粉丝互动。'),
    _source('OSAKA', '高清版第 3 部实玩：遥与秋山骏',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/part-3-haruka-sawamura-amp-shun-akiyama',
            'firsthand_gameplay_reference', '选衣、事务所、屋顶对话、切换角色、T-Set 与第二轮、秋山接餐馆支线',
            '只写两名角色和城市游玩。'),
    _source('NAGOYA', '高清版实玩：品田辰雄的打法菜单及球场',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/the-cost-of-a-swing',
            'firsthand_gameplay_reference', '五十岚教练、白河、球场任务板、练习和运动器材',
            '仅棒球小游戏。'),
    _source('SNOW', '高清版实玩：冴岛的雪祭与寻图',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/saejimas-substories',
            'firsthand_gameplay_reference', '山村、月见野、拉面村和雪祭小游戏',
            '不使用打猎或对抗玩法。'),
    _source('MAP', '高清版实玩：月见野地图碎片',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/treasure-maps',
            'firsthand_gameplay_reference', '月见野拾取发光地图碎片|物品菜单|雪雕',
            '只答游戏搜集。'),
    _source('TOUR', '高清版五城旅游摄影实玩',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/tourist-spots',
            'firsthand_gameplay_reference', '五个街区拍照点|苍天堀的蟹招牌|名古屋摩天轮|神室町地标',
            '与高清版实录互核。'),
    _source('TOURVIDEO', '高清版实录：五城市观光照片',
            'https://www.youtube.com/watch?v=-Au3VyBuu2k',
            'firsthand_gameplay_reference', '五地地标|秋山接苍天堀任务|五张相片交付',
            '保留拍照取舍。'),
    _source('NOODLES', '高清版实玩：永洲街拉面小游戏',
            'https://gamefaqs.gamespot.com/ps4/239457-yakuza-5-remastered/faqs/78213/tatsu-ya-noodles',
            'firsthand_gameplay_reference', '夜间小摊、帮忙煮面、小游戏',
            '只用游戏内小游戏。'),
    _source('FOOD', '同版实玩：达也的探店支线',
            'https://gamefaqs.gamespot.com/pc/308784-yakuza-5-remastered/faqs/72848/tatsuya',
            'firsthand_gameplay_reference', '不同人物可找三家店|进店后再报告|月见野、苍天堀和名古屋',
            '只用游戏里的店和对话。'),
    _source('STEAM', 'Steam 玩家实玩：故事与通关活动',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2411707756',
            'firsthand_gameplay_reference', '出租、舞蹈、棒球的 PC 完成记录|自由冒险和餐馆等同版内容',
            '只取正式 PC 版和常规玩法。'),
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
            'source_ids': ['YK309_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按高清移植版中玩过的角色和城市作答，没玩过可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'yakuza5pc309', '人中之龙５ 实现梦想者', ['steam-1105510'],
    'SEGA 的 2021 年 Steam 高清移植 Yakuza 5 Remastered，题面覆盖五位角色与五城市。',
    [
        _slot(1, '有空接哪份活', '观察喜欢谈人情还是先完成清楚的任务。', [
            ('出租车公司当前接单', '桐生回永洲出租车公司，单子里有聊天任务，也有普通载客。你先接哪个？', 'PC TAXI STEAM',
             [('先接聊天任务，看客人想说什么', 'r'), ('先接普通载客单，把这一趟跑完', 'g')]),
            ('遥的事务所节目任务', '遥的工作表上开放了握手会和跑步节目，你先接哪份？', 'STAGE STAGEVIDEO',
             [('去握手会，见见台下的人', 'r'), ('参加跑步节目，试试那段节奏', 't')]),
            ('品田看球场告示板', '在锦荣町的球场，品田可以先接本垒打挑战，也能先找五十岚练习。你怎么选？', 'NAGOYA STEAM',
             [('先接挑战，打完看看自己行不行', 'k'), ('先找教练练一轮', 't')]),
        ]),
        _slot(2, '再练还是换个内容', '观察面对节奏和成绩，继续精练或尝试新任务。', [
            ('公主联赛第二轮前', '公主联赛第二轮快到了，遥还能去洋子那儿练习。你会直接报名吗？', 'OSAKA STAGE',
             [('去洋子那儿再练一轮', 't'), ('找山浦进赛场，直接和 T-Set 比', 'k')]),
            ('棒球场第一次凑距离', '品田打得到球，可距离总不够。你会看装备，还是用现有球棒再练？', 'NAGOYA',
             [('去球场告示板看看可换的装备', 'p'), ('用这支球棒再熟悉几次', 't')]),
            ('逛月见野的雪祭', '冴岛到了月见野雪祭，先看雪雕，还是报名雪球小游戏？', 'SNOW TOUR',
             [('沿公园散步，把几座雪雕看了', 'a'), ('先参加一场雪球小游戏', 'i')]),
        ]),
        _slot(3, '相机先对哪', '比较构图、城市识别和任务顺序。', [
            ('苍天堀两处摄影点', '苍天堀的观光照片还差两处，你会先拍河桥还是大螃蟹招牌？', 'TOUR TOURVIDEO',
             [('先到桥上拍河面的景', 'a'), ('去拍一眼就认得出的螃蟹招牌', 'c')]),
            ('锦荣町两处观光地', '名古屋的观光任务里，摩天轮和电视塔你先去哪拍？', 'TOUR TOURVIDEO',
             [('先拍摩天轮', 'i'), ('先沿街去找电视塔的角度', 'w')]),
            ('神室町主要地标照', '神室町要交五张观光照，千禧塔和剧场都还没拍，你先去哪？', 'TOUR',
             [('去千禧塔下把地标拍了', 'c'), ('先到剧场那边看一圈', 'w')]),
        ]),
        _slot(4, '手头的点数和进度', '观察保存开支、编辑外观和完成报酬。', [
            ('车身颜色与点数', '出租车点数刚发下来，换个车身颜色已经够了。你会怎么用？', 'TAXI CAR',
             [('换个一直想用的颜色', 'a'), ('先留着点数，等多几个选项再挑', 'y')]),
            ('苍天堀照片给谁交', '苍天堀的五张照齐了，遥和秋山都能去交。你选谁？', 'TOUR TOURVIDEO OSAKA',
             [('用遥去交，她也参与了', 'r'), ('用秋山去交，让他拿这份奖金', 'y')]),
            ('球场买不同装备', '品田只想先添一件装备，你先看球棒，还是换一副手套？', 'NAGOYA',
             [('看球棒，给按下挥棒键留点余地', 't'), ('看手套，先扩大击出本垒打的范围', 'p')]),
        ]),
        _slot(5, '没准备好时先去哪', '观察收集、接触角色和完成状态之间的选择。', [
            ('月见野没凑足一张图', '冴岛捡了几张月见野地图碎片。你会继续找，还是先打开物品栏核一下？', 'MAP SNOW',
             [('沿路再找几个发光点', 'w'), ('先看看已经有哪几片', 'p')]),
            ('苍天堀可用两人切换', '这会儿能在苍天堀切换遥和秋山，如果只玩一段，你用谁？', 'OSAKA STAGE',
             [('用遥，回事务所把想做的活接了', 'g'), ('用秋山，去看他的街区支线', 'w')]),
            ('面摊开始帮忙之前', '永洲的拉面摊可以帮忙，要不要进小游戏做一轮？', 'NOODLES STEAM',
             [('留在摊位帮一次忙', 'r'), ('先沿河逛，等想玩了再回来', 'h')]),
        ]),
        _slot(6, '和谁多待会儿', '观察人物关系、现场互动与独立探索。', [
            ('遥和粉丝的拍照工作', '遥的合照工作能换背景和姿势，你想怎么拍？', 'STAGE STAGEVIDEO',
             [('先挑自己喜欢的背景和姿势', 'a'), ('背景随意，尽量给每位粉丝拍好一张', 'r')]),
            ('和亚香里两人在店里', '舞蹈支线里，遥和亚香里她们进了唐吉诃德，你会先逛还是先和她们说话？', 'STAGE OSAKA',
             [('先看看货架上有什么', 'w'), ('先去跟她们接着聊', 'r')]),
            ('秋山出酒吧遇到美食家', '秋山走出 Crest 酒吧遇到达也，你会顺路把探店任务接了吗？', 'OSAKA FOOD',
             [('先听他说要找什么样的店', 'r'), ('先做眼下的事，有空再来探店', 'g')]),
        ]),
        _slot(7, '在同一城换件事', '比较主线以外找小玩法、钻进店里和收集任务。', [
            ('道顿堀工作选项', '遥的通告里开放了河钓和娃娃机挑战，你今天会接哪一个？', 'STAGE STAGEVIDEO',
             [('去河边钓一会儿', 'h'), ('去娃娃机房试着多抓几件', 'c')]),
            ('月见野公园旁的景点', '月见野地图任务卡住了，你会去看雪雕旁的线索，还是先去拉面村？', 'MAP SNOW',
             [('在雪雕附近继续看地图线索', 'p'), ('先换个地方，去拉面村走走', 'h')]),
            ('名古屋去球场或给达也找店', '品田在锦荣町有空，球场和达也要找的馆子，你先去哪个？', 'NAGOYA FOOD TOUR',
             [('先去球场打一轮', 't'), ('先去找一家店给达也报上', 'w')]),
        ]),
        _slot(8, '给眼前这段留多长', '观察留时间完成角色活动，或推进他自己的故事。', [
            ('桐生夜里的出租车剩余单', '桐生的出租车任务还有几栏没清，你会留在办公室继续接单吗？', 'TAXI STEAM',
             [('再做一项，把想接的单子做完', 'g'), ('先出去逛永洲，换一换内容', 'w')]),
            ('遥事务所的礼物信件', '遥收到粉丝寄来的信和礼物，你会先去看信，还是先接下一份演出？', 'STAGE STAGEVIDEO',
             [('先看看粉丝都写了些什么', 'r'), ('先接下场演出，空了再看信', 'g')]),
            ('旅游五照还是先推主线', '神室町最后一张旅游照还没拍，主线也能接着走。你先做哪件？', 'TOUR SEGA',
             [('把剩下的旅游照补齐', 'c'), ('先接着看五个人的故事', 's')]),
        ]),
        _slot(9, '哪段日常最像这个角色', '观察记住一个角色时更注重平常生活或专长。', [
            ('桐生的新工作', '说起桐生在福冈的这段，你更记得出租车里的乘客，还是夜里的小摊？', 'SEGA TAXI NOODLES',
             [('在车里遇到的各种客人', 'r'), ('从办公室出来就能去看的一排摊子', 'h')]),
            ('冴岛的白色城市', '回想冴岛到了月见野，什么最容易让你想起他这一路？', 'SEGA SNOW MAP',
             [('回到城里，雪祭上突然热闹起来', 'a'), ('慢慢沿街把碎掉的地图收齐', 'c')]),
            ('遥的努力和秋山的帮助', '记得遥和秋山同在苍天堀，你更愿意回味哪部分？', 'OSAKA STAGE',
             [('遥自己在台上一点点撑住表演', 't'), ('两人在事务所屋顶商量接下来怎么办', 'r')]),
        ]),
        _slot(10, '哪一份进展更有感觉', '比较成就、集齐和角色体验留下的印象。', [
            ('五张照片交付看到地标', '五座城市都能交观光照片，你喜欢的是凑齐一组，还是找到照片里的地方？', 'PC PORT SEGA TOUR',
             [('喜欢一座城的五张都凑齐', 'c'), ('喜欢在路上认出上次没见过的地标', 'w')]),
            ('五十岚与白河', '品田重回球场那段，更让你记住的是教练陪他练，还是和白河再打一回？', 'NAGOYA',
             [('五十岚教练重新帮他找到感觉', 'r'), ('和老队友白河站到同个球场上', 'k')]),
            ('遥的数字和舞台', '遥的事务所升级，有更大的工作可以接。哪一刻更能让你觉得她成长了？', 'STAGE STAGEVIDEO',
             [('原先没有的通告开始出现在列表里', 'g'), ('登上小舞台时越来越能跟上整首歌', 't')]),
        ]),
        _slot(11, '记住这城的声音或画面', '了解玩家对地区、节目与舞台氛围的关注。', [
            ('永洲的摊与渡过河街', '回想永洲街，你更喜欢拉面摊的一阵忙，还是沿河走时的灯光？', 'NOODLES TOUR TOURVIDEO',
             [('喜欢小摊一来客就忙起来', 'i'), ('喜欢河边街道慢下来、能看清的灯', 'a')]),
            ('同一舞台的两首歌', '公主联赛的表演里，你更会记得 So Much More! 还是 Loneliness Loop？', 'OSAKA STAGE',
             [('So Much More! 那种热闹开场', 'i'), ('Loneliness Loop 的曲调和舞步', 'a')]),
            ('月见野北边与大阪河边', '月见野的雪街和大阪的苍天堀，哪个让你更有再去逛一圈的念头？', 'SEGA PORT TOURVIDEO',
             [('月见野，想回到雪街走走', 'h'), ('苍天堀，想沿着两座桥看招牌', 'w')]),
        ]),
        _slot(12, '如果挑一段再玩', '观察重玩更想补任务、看人或再次进入熟悉场景。', [
            ('自由冒险里的两份差事', '通关后重开自由冒险，你更想补桐生剩下的单，还是品田的球场挑战？', 'STEAM TAXI NAGOYA',
             [('找桐生，以前没见的乘客还想见一见', 'r'), ('找品田，把没过关的挑战做一遍', 't')]),
            ('重玩街舞或工作互动', '再陪遥回苍天堀一趟，哪种事你更愿意重玩？', 'STAGE OSAKA',
             [('去跟街舞伙伴再跳一次', 't'), ('去参加一场能跟粉丝直接说话的活动', 'r')]),
            ('最后交汇和分开的章节', '回看整部故事，你更愿意从第一章看各人在不同城市，还是重温大家到了神室町以后？', 'PC SEGA PORT',
             [('回去看各自还没遇见彼此时的生活', 'h'), ('看他们原先分开走的几条线聚到一起', 's')]),
        ]),
    ],
)]
