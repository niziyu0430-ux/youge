from question_authoring import SIGNALS, pack


PREFIX = 'PB403190'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Madruga Works Steam 本体', 'https://store.steampowered.com/app/403190/Planetbase/?l=schinese', 'developer', 'Windows 单人版、四颗星球、生物圆顶、移民、机器人与语言支持。', '正式界面无官方简体中文。'),
    reference('BUILD', 'Windows public 20301361', 'https://steamdb.info/app/403190/depots/', 'store_build_history', '2025-10-22 正式 Windows 构建。', '排除 oldversion、试验版与 Planetbase 2。'),
    reference('PATCH', 'Madruga Works 的 1.4.2 本体更新', 'https://store.steampowered.com/oldnews/?appgroupname=Planetbase&appids=403190&feed=steam_community_announcements&l=schinese', 'developer', '1.4.2 实装，初代旧玩法；续作的多基地、载具与科技树单列。', '仅使用正式初代。'),
    reference('CN', '中文玩家实玩《星球基地》', 'https://www.youtube.com/watch?v=tUhznNYwGqQ', 'firsthand_gameplay', '中文通名和教程里的建筑、屋门、定居者进出与界面。', '不把第三方汉化当作本体语言。'),
    reference('FAQ', 'Madruga Works 官方 Planetbase 问答', 'https://steamcommunity.com/sharedfiles/filedetails/?id=577310241', 'developer', '配餐机供给、优先工作、制造上限、零件和工程师工作。', '只用游戏界面中的生产模拟。'),
    reference('GRID', '实玩指南｜落点、粮食与供给面板', 'https://steamcommunity.com/sharedfiles/filedetails/?id=884301987', 'firsthand_gameplay', '经纬落点、游戏内太阳能/风能/储能、用水、气闸、床位和建造。', '只引用设施和界面，不引用统一开局次序。'),
    reference('PADS', 'PC 实玩｜殖民构成与停机坪', 'https://steamcommunity.com/app/403190/discussions/0/483367798514826841/', 'firsthand_gameplay', '移民开关与调整职业比例、餐厅陈设和其他流量。', '不固定具体人口比例。'),
    reference('BOTS', 'PC 实玩｜优先项与机器人工作', 'https://steamcommunity.com/app/403190/discussions/0/2619339453457349383/', 'firsthand_gameplay', '搬运机器人、运输和用优先级把人放到生产。', '存在有争议的优先级讨论，题目只保留已确证按钮和功能。'),
    reference('MARKET', 'Windows 实玩｜专利、交易和制造', 'https://steamcommunity.com/sharedfiles/filedetails/?id=955395928', 'firsthand_gameplay', '大型储能或生物圆顶专利从商船取得、交易零件、制造、不同星球。', '不追求精确价格或随机刷新概率。'),
    reference('CHAL', 'Madruga Works 正式官方挑战更新', 'https://store.steampowered.com/oldnews/?appgroupname=Planetbase&appids=403190&enddate=1514793600&feed=steam_community_announcements', 'developer', '内置挑战、阿尔法矿站、亚特兰蒂斯星港、冰封牢笼、黑暗月球和弗里曼编年。', '排除工坊制作的关卡。'),
    reference('CHALCN', '中文 PC 实玩｜七道内置挑战', 'https://steamcommunity.com/app/403190/positivereviews/?browsefilter=mostrecent&filterLanguage=schinese&l=schinese&p=1', 'firsthand_gameplay', '官方挑战的矿石、访客收入、望远镜和天线条件，同屏中文术语。', '关卡通用中译，版本和目标另与官方资料对照。'),
    reference('AWARD', 'Steam 正式本体里程碑和挑战成就', 'https://steamcommunity.com/stats/403190/achievements', 'developer', '各星球落地与人口、储藏室、机器人、内置挑战与全部里程碑。', '不把 Steam 成就要求混成普通档强制任务。'),
    reference('PLANETS', 'Madruga Works 1.1 风暴星球正式公告', 'https://store.steampowered.com/news/posts/?appids=403190&enddate=1460367577&feed=steam_community_announcements', 'developer', 'Class S 风暴星球、雷雨和游戏内避雷针。', '仅用于虚构地图面板和天气。'),
]


SLOTS = [
    ('第一次落地先选哪片', '用真实选星、经纬及已开放模式问开档偏好。', [
        ('你已能在沙漠星球和冰冻星球着陆。新档你回熟悉的沙漠，还是换去冰冻星球？', 'STEAM BUILD PATCH CN AWARD',
         [('回沙漠，想把以前那座基地再做好些', 't'), ('上冰冻星球，想看看气候不同会怎样', 'w')]),
        ('选着陆点时，一处是熟悉的经纬坐标，另一处你从没看过。你点哪个？', 'GRID CN',
         [('熟坐标，知道落地后好好做大基地', 'y'), ('没去过的，想先看那边长什么样', 'w')]),
        ('风暴星球刚开放，旧档还差一个人口里程碑。你现在开新星球，还是回旧档补上它？', 'PLANETS AWARD STEAM',
         [('去风暴星球，好奇天气给基地加了什么事', 'w'), ('回旧档，这批居民的目标想先完成', 'q')]),
    ]),
    ('扩建时先查哪一条供给', '用初代供电与用水面板问不同的容量取舍。', [
        ('夜里电池只撑到一半，白天又有余电。你先加储电器，还是停一间暂时不用的舱？', 'GRID STEAM',
         [('加储电器，想把白天的余电存下来', 'g'), ('先关闲舱，我想先用现有设施过今晚', 'y')]),
        ('冰冻星球有风可用。要加一处发电设施，你继续补白天供电，还是试风力和已有太阳能搭配？', 'STEAM GRID AWARD',
         [('补太阳能，先把白天缺的那段接上', 'q'), ('试风电，看看两种在不同时段怎么接起来', 'b')]),
        ('生物圆顶亮起缺水提示。你先查供给栏，还是先搁置新圆顶的建造计划？', 'FAQ GRID',
         [('看供给栏，想知道这次红字出在哪', 'p'), ('先不扩了，当前圆顶有水再开新的', 'y')]),
    ]),
    ('绿舱有菜，食堂还要什么', '将圆顶、配餐和粮食生产与其他游戏分开。', [
        ('生物圆顶已经收了一批菜，食堂的配餐机却忙不过来。你先加配餐机，还是先让人把原料送进去？', 'FAQ GRID CN',
         [('先加机器，已有的常常排着队', 'b'), ('先看原料，机器得有人补上才转得起来', 'p')]),
        ('圆顶还能放一个种植盘。你先继续种已有的菜，还是换一种接进配餐机？', 'STEAM GRID FAQ',
         [('继续种熟悉的菜，预算按现在的产量接着算', 'g'), ('种另一种，想让配餐机多一种搭配', 'i')]),
        ('食堂放下一件新设施后就满了。你再补一张餐桌，还是给居民添台电视？', 'GRID PADS CN',
         [('补餐桌，想让用餐的居民多些位置', 'o'), ('放电视，吃完的人也能在这里待会', 'b')]),
    ]),
    ('停机坪今天放谁进来', '把移民开关、职业比例、星港访客做成三条实际安排。', [
        ('休息舱快住满，殖民船还会来。你先关移民，还是先建床位再接着收人？', 'STEAM PADS GRID',
         [('先关移民，看看这批人的床位够不够', 'y'), ('先补床位，想让后来的人也能留下', 'o')]),
        ('零件厂和圆顶都忙。下一批移民配额，你偏向工程师，还是偏向生物学家？', 'STEAM PADS FAQ',
         [('偏工程师，零件制造想先做起来', 'q'), ('偏生物学家，餐厅这几天的原料想供应顺', 'g')]),
        ('亚特兰蒂斯星港主要靠访客赚钱。你先加访客能用的设施，还是留钱把食堂和宿舍补齐？', 'CHAL CHALCN GRID',
         [('先补访客设施，想把这关的收入做起来', 'q'), ('先顾食堂和宿舍，想让留下的人能正常工作', 'o')]),
    ]),
    ('交易船带来的东西怎么买', '分别问专利、替代产能与港口操作。', [
        ('商船带了大型储电器专利和现成零件。这次预算只能买一边，你选什么？', 'MARKET PATCH FAQ',
         [('买专利，之后还能多用几处大储电器', 'g'), ('买零件，手边要维修的先能接上', 'q')]),
        ('仓里多的是淀粉。交易船来的时候，你先换一批金属，还是留给本地做生物塑料？', 'STEAM GRID MARKET',
         [('换金属，正好能继续眼下的工程', 'f'), ('留淀粉，现成的塑料生产不想停', 'b')]),
        ('商船刚落地，仓里同时攒够一笔交易货。你现在开始交易，还是等基地的主要工程完工再等下一艘？', 'FAQ MARKET CHAL',
         [('现在交易，这次到货有自己想要的东西', 'f'), ('先完工程，运输工不用临时从手头活儿撤下来', 'q')]),
    ]),
    ('基地的工作在哪儿卡住', '用优先级、产量限制和工厂资源做三种真实排查。', [
        ('零件库存见底，工程师还在搬货。你设工厂为高优先，还是等搬运机器人先接手运输？', 'FAQ BOTS',
         [('把工厂提上来，零件在今天先做出来', 'q'), ('等机器人接手，想让分工以后也顺畅', 'b')]),
        ('扩建缺金属，机器还在不断领料造半导体。你降制造上限，还是把扩建改到下一轮？', 'FAQ MARKET',
         [('降上限，把金属腾给这次扩建', 'y'), ('缓一缓，半导体这批产量想先做完', 'g')]),
        ('仓里堆着原料，加工舱却没出成品。你先点机器看缺哪样料，还是先点工作人员看他在忙什么？', 'FAQ BOTS',
         [('看机器，可能只是缺另一半材料', 'p'), ('看工人，想知道谁还没空回来做', 'o')]),
    ]),
    ('机器人的活怎样接上', '用三项正式机器人工作与设备选择讨论资源安排。', [
        ('机器人厂只够先做一台。仓库等搬运，建筑也在排队，你先做搬运机器人还是建造机器人？', 'STEAM BOTS GRID',
         [('做搬运型，让大家少往仓库来回跑', 'o'), ('做建造型，想把已经画好的舱先盖出来', 'q')]),
        ('采矿站阿尔法开局没法等新移民。你先花时间看采矿机器的状态，还是先盯矿石目标还差多少？', 'CHAL CHALCN AWARD',
         [('先看机器，想弄清矿站目前能做多快', 'p'), ('先看目标，先算这一段的工作还要多久', 'q')]),
        ('你打算往外再开矿井，机器人厂也能添一台钻矿机。新投入先放矿井，还是先让现有矿井多台机器人？', 'STEAM AWARD BOTS',
         [('开新矿井，想把基地再往外做一块', 'w'), ('先造钻矿机，想把手边的井用起来', 't')]),
    ]),
    ('挑哪一种正式挑战', '让熟悉不同官方挑战和普通开局的玩家有不同替换。', [
        ('想换换口味。你开采矿站阿尔法看矿石目标，还是开亚特兰蒂斯星港做访客收入？', 'CHAL CHALCN',
         [('开矿站，就想看一条产线能做成什么样', 'b'), ('开星港，想试一回靠访客办起来的基地', 'i')]),
        ('《冰封牢笼》还缺望远镜和天线。材料只够先做一边，你先完成哪项？', 'CHAL CHALCN',
         [('先补望远镜，有一项达标再做下一项', 'q'), ('先补天线，想试试反过来做会有什么变化', 'i')]),
        ('普通基地还能补一项里程碑，主菜单也开着正式挑战。你继续养旧档，还是另开一个有明确目标的挑战？', 'AWARD CHAL',
         [('继续旧档，想把熟悉的基地经营完整', 'g'), ('开挑战，想换个起点照目标玩', 't')]),
    ]),
    ('回想落在新星球的一刻', '回顾可确证的星球、地图和基础建设。', [
        ('第一次落沙漠星球，你更记得飞船旁那片空地，还是第一个有人走进去的气闸？', 'STEAM GRID CN',
         [('记得空地，落下来才知道周围有多空', 'w'), ('记得气闸，基地第一次真的有人进出', 'g')]),
        ('冰冻星球的旧档里，你更记得暴风雪过后的地表，还是基地里那片绿起来的生物圆顶？', 'STEAM GRID CHAL AWARD',
         [('记得地表，和沙漠那档差别很大', 'w'), ('记得绿舱，外面再白也有一处活起来', 'b')]),
        ('换到月球后，你更记得第一眼的荒地，还是人口第一次到百人的时候？', 'STEAM AWARD GRID',
         [('记得荒地，开始完全不知道能在那里建成什么', 'w'), ('记得百人，终于把落地的小队经营成一城', 'q')]),
    ]),
    ('这么多舱，最记得哪一间', '回看供电、搬运或食堂的手感。', [
        ('电网第一次能撑完整个夜晚后，你更记得储电器数值终于稳了，还是夜里几间舱都亮着？', 'GRID STEAM',
         [('记得数值，布置前后总算能对上', 'p'), ('记得灯还亮着，那会儿才像真的基地', 'i')]),
        ('搬运机器人多起来后，你更记得仓库进货变快，还是生物学家终于能留在圆顶里干活？', 'BOTS FAQ',
         [('记得仓库，资源不再一直搁在舱门旁', 'b'), ('记得生物学家，终于能做原本要做的事', 'o')]),
        ('第一次看到食堂坐满，你更记得大家同时吃饭，还是配餐机终于供得上这一屋人？', 'FAQ GRID CN',
         [('记得食堂，终于看着像有人长期住在这', 'o'), ('记得配餐机，弄顺了以后才敢接更多人', 't')]),
    ]),
    ('交易和人口最先想到哪次', '回顾专利、移民和交易的正式菜单。', [
        ('你最记得商船第一次带来想要的专利，还是你终于用那张专利盖出了新设施？', 'MARKET PATCH',
         [('记得看到专利，当场就想把它买下来', 'c'), ('记得新设施，拿到以后终于能试自己的计划', 'i')]),
        ('重新打开移民后，你最记得新船落地的画面，还是第一位来接手岗位的专职居民？', 'STEAM PADS CN',
         [('记得船，隔了这么久终于又有人来了', 'w'), ('记得来接班的人，缺的工作总算有人做', 'o')]),
        ('翻看仓库想起早期贸易，你更记得第一次换齐建材，还是终于能稳定有余货给商船？', 'MARKET GRID FAQ',
         [('记得换齐那批建材，给新舱等了好久', 'q'), ('记得一直有余货，生产不用随时抢救了', 'g')]),
    ]),
    ('最后留下的是哪种进度', '回顾正式挑战、里程碑和基地在画面上的变化。', [
        ('玩过官方挑战后，哪项让你记最久，矿站的矿石计数，还是星港访客带来的收入计数？', 'CHAL CHALCN AWARD',
         [('矿石，有一条简单目标可以慢慢做扎实', 't'), ('访客收入，经营思路跟平常那座基地很不同', 'i')]),
        ('在风暴星球建成基地后，你更记得连着几次雷雨，还是人口目标终于达成？', 'PLANETS AWARD STEAM',
         [('记得雷雨，天气一变这个星球就认得出', 'w'), ('记得人口，那段慢慢把站点做大很有劲', 'g')]),
        ('旧档有一间快填满的大储藏室，也还差一项星球里程碑。回头看你更想把哪个做完？', 'AWARD GRID',
         [('填储藏室，想看这一项到底能存到多少', 'c'), ('补里程碑，想到这颗星还有一项没做到', 'q')]),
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
            'interpretation_boundary': '按 Steam Windows《星球基地》本体的基地、星球与正式挑战作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.planetbase', '星球基地', ['steam-403190'],
    'Steam Windows 正式单人本体（1.4.2，public 20301361）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 403190。“星球基地”是本文采用的中文玩家通名，Steam 商品名 Planetbase，官方本体无简中界面。',
           '题包使用正式本体四星球、内置挑战和基地经营逻辑，不依赖第三方汉化、工坊任务或续作资源。',
           '部分挑战名称采用中文玩家通称，设置与目标已对照开发者公告。'),
)]
