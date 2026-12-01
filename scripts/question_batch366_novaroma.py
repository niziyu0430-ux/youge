from question_authoring import SIGNALS, pack


PREFIX = 'NVRO'
WIKI = 'https://wiki.hoodedhorse.com/Nova_Roma/'
MANUAL = 'https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/2426530/manuals/a36160f7086baec9628b4fdf9c915d5a7488ab73/NOVA_Review_Guide_Community.pdf?t=1779785962'
NEWS = 'https://store.steampowered.com/news/posts/?appids=2426530&'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Hooded Horse Steam 简中正式抢先体验页', 'https://store.steampowered.com/app/2426530/?l=schinese', 'official_store', '《罗马之城 Nova Roma》、Lion Shield、原生 Windows、2026-03-26 抢先体验。', '按可玩公开分支；不把路线图当已上线。'),
    reference('BUILD', 'Steam 公开版及预览分支元数据', 'https://steamdb.info/app/2426530/depots/', 'platform_metadata', '2026-10-28 public 26284254 和独立 next-version-preview。', '从可见正式分支取值。'),
    reference('VER', 'Lion Shield 0.7.2988 对应正式构建', 'https://steamdb.info/patchnotes/26284254/', 'platform_metadata', '0.7.2988 公开版号。', '用来界定题包适用细节。'),
    reference('UI', 'Lion Shield 操作指南：地块、资源、季节和时间', MANUAL + '#page=4', 'developer', '工具栏、季节和时间控制、游戏内地块、城镇界面。', '版本差异按公开更新核对。'),
    reference('PANEL', 'Lion Shield 操作指南：建筑和住房信息', MANUAL + '#page=6', 'developer', '房屋食物、饮水、幸福和建筑生产界面。', '纯游戏数值。'),
    reference('LAND', '发行商 Wiki：前哨、道路与城区', WIKI + 'Infrastructure', 'community_evidence', '前哨最先建、普通路和石路、桥、神庙。', '与官方指南及实机交叉。'),
    reference('FOOD', '发行商 Wiki：小麦、苹果、鱼与存储', WIKI + 'Food', 'community_evidence', '仓容、作物、鱼和地图内收获状态。', '用虚构产能和建筑面板。'),
    reference('HOME', '发行商 Wiki：住宅、小公寓和农庄', WIKI + 'Residential', 'community_evidence', '各类住房容量、需水、小公寓和农庄。', '不在题中使用可能变动的具体费率。'),
    reference('GODS', '发行商 Wiki：神庙、信仰、任务与节庆', WIKI + 'Favor', 'community_evidence', '小神庙的朱庇特、刻瑞斯、涅普顿和伏尔甘；献奉、任务、神恩和节庆。', '只讨论虚构神恩效果与界面。'),
    reference('GOLD', '发行商 Wiki：税务所游戏数据', WIKI + 'Wages', 'community_evidence', '游戏内区域税务、不同税档、金币和满意度。', '仅模拟游戏，不给现实财税建议。'),
    reference('IND', '发行商 Wiki：工坊与运货车', WIKI + 'Buildings/Industry', 'community_evidence', '陶器与木炭生产、运货车、仓库和加工位置。', '仅游戏内设施与货格。'),
    reference('PLAY', 'Steam 公开抢先体验实玩与指南', 'https://www.youtube.com/watch?v=J4HBVLaQc3Y', 'firsthand_gameplay', '开局选址、仓储、任务、道路、衣食与面板，按 0:00、7:34、12:24、25:27、27:14。', '发布后有变化的菜单以官方更新优先。'),
    reference('LOGIS', 'Lion Shield 更新 13：物流、赛场与地图层', NEWS + 'enddate=1782405333&feed=steam_community_announcements', 'developer', '物流覆盖、货运调度按建筑、存取权限和战车赛场。', '均为城建菜单的公开版本。'),
    reference('WATER', 'Lion Shield 更新 15：水塔优先级和图表', NEWS + 'enddate=1789769318&feed=steam_community_announcements', 'developer', '水塔和浴场补给优先级、输入箭头、供水图和连接。', '使用游戏面板，不提供建筑工程做法。'),
    reference('PHOTO', 'Lion Shield 简中更新 16：照片模式与地图编辑', 'https://steamcommunity.com/app/2426530?l=schinese', 'developer', '照片模式能调光、建镜头路径，创意模式新档前地图编辑；市场可放道路。', '不使用其他题材的更新内容。'),
    reference('ENT', '发行商 Wiki：广场、塑像、剧院和娱乐', WIKI + 'Entertainment', 'community_evidence', '公园、拱门、雕像、喷泉、剧院和游戏内竞速场。', '只是市民设施和画面。'),
    reference('WIKIW', '发行商 Wiki：水塔、住宅和饮水设施', WIKI + 'Water_Supply', 'community_evidence', '水塔覆盖、水井、浴场和喷泉。', '水流分配的具体机制以更新 15 为准。'),
    reference('TEST', '正式发行窗口城镇实玩', 'https://www.pcgamer.com/games/city-builder/if-you-think-the-citizens-in-city-builders-are-grumpy-and-needy-try-pleasing-a-bunch-of-jealous-roman-gods/', 'firsthand_gameplay', '岛屿、初代房屋到市场的取舍、刻瑞斯、涅普顿和行业神庙。', '版本变动以公开更改说明为准。'),
]


SLOTS = [
    ('前哨先放在哪里', '用生成地图、道路和创意编辑给开局选择。', [
        ('新图的前哨还没落。你看中一片靠河的地，也看中一片更大、更好画街区的空地。你选哪边？', 'LAND UI PLAY',
         [('靠河，想让城市今后沿着水面长开', 'w'), ('大空地，想先留出成片的建设空间', 'y')]),
        ('首条路铺到城边。你接着去对岸看看，还是先把要建的房屋附近跑通？', 'LAND HOME PLAY',
         [('铺路过河，想看看对面还适合做什么', 'w'), ('先接住住宅，别让最先搬来的人绕一大圈', 'y')]),
        ('创意模式新档能先改地图。你想保留生成的树林，还是在预计的城区中间先留个广场位置？', 'PHOTO BUILD LAND',
         [('保留树林，城以后顺着原来的地形长', 'w'), ('先留广场空地，想让街区围着它展开', 'a')]),
    ]),
    ('今年先收什么', '种植、谷仓和住房食物表给三种早期选择。', [
        ('快到冬天了，谷仓快满。你先做大一点的谷仓，还是暂停扩田，把进度留给住宅？', 'FOOD HOME UI',
         [('先扩谷仓，把眼下这批作物收住', 'y'), ('先补住宅，今年不再多开田格', 'q')]),
        ('想给新区添一类食物。河边能开渔屋，城外也有地方种苹果。你先建哪个？', 'FOOD LAND TEST',
         [('先开渔屋，想让这一片靠水的地马上有活', 'y'), ('先种苹果，愿意等自己的果园慢慢成形', 'g')]),
        ('住房面板显示有住户的食物种类少。你先看缺哪一格，还是直接把新市场建到这条街？', 'PANEL FOOD TEST',
         [('先看缺项，想弄明白是没产出来还是拿不到', 'p'), ('先添市场，想把几种现有的货都拉近', 'y')]),
    ]),
    ('住宅和街区怎么一起长', '用房型、道路类型与游戏覆盖显示支持取舍。', [
        ('临水的一块地只够先做一个项目。你想上公寓多接几户，还是先放公园给原来的住户？', 'HOME ENT PANEL',
         [('先公寓，想让新区的人口继续上来', 'g'), ('先公园，住宅边上要有个能休息的地方', 'h')]),
        ('普通路已经能从集市走到住房。石料只够改一小段，你先提速主路，还是留料把边上没接的路补通？', 'LAND PLAY HOME',
         [('改主路，看经常来回那段能不能走顺点', 'f'), ('接支路，先让边上的地块也能盖起来', 'y')]),
        ('农田旁能盖农庄，中心区也还能放一套小公寓。你下一步想让哪块地方先长起来？', 'HOME FOOD UI',
         [('先发展农庄，让城外的田边也有一个生活区', 'h'), ('先扩中心，让住户靠着已有的商店进来', 'g')]),
    ]),
    ('图上哪批货先动起来', '实际游戏仓库、物流调度与市场分区各担问题。', [
        ('物流图上，新仓已经有货，运输车还没分配。你会先给市场附近的仓补货，还是先给工坊旁的仓补原料？', 'LOGIS IND TEST',
         [('先给市场附近补货，想让已有住户拿得更方便', 'h'), ('先跑工坊，想让那条刚搭好的生产线动起来', 'y')]),
        ('存储面板能限制市民从一个仓提货，运输车仍能用。待运的东西还少，你会先留给调度，还是继续开放？', 'LOGIS IND',
         [('暂时留给调度，想看这一趟能不能把货送到位', 'y'), ('先开放，城里的人现在也能用上这些东西', 'o')]),
        ('陶器工坊刚能生产。你先开物流图读原料来自哪，还是边让它开工边等头一个出货数？', 'LOGIS IND PANEL',
         [('先看物流，想确认每处仓和工坊已经对上了', 'p'), ('先开工，让产量自己告诉我卡在了哪里', 'f')]),
    ]),
    ('水塔优先让哪里用', '只在当前游戏的覆盖和优先级菜单做决定。', [
        ('水量不足，两个水塔都能改优先级。你会先选老住宅区，还是让刚开的新街区先接到水？', 'WATER WIKIW HOME',
         [('先老街，已有住户的需求先稳住', 'h'), ('先新区，想看看这一段新设施能不能完整运转', 'g')]),
        ('水塔图里有栋楼的用水跳得很厉害。你会先点进楼内查需求，还是先看整条引水线路的流量？', 'WATER PANEL WIKIW',
         [('点进大楼，想知道是哪栋的数字变化大', 'p'), ('看线路图，先弄清哪些格的水流一起变了', 'y')]),
        ('广场在水塔的覆盖里。你想添一座喷泉，还是先保留这段水量，让附近住房有更大的富余？', 'WATER WIKIW ENT',
         [('添喷泉，想把广场变成住户愿意来的地方', 'a'), ('先让住房稳下来，等流量充裕再加装饰', 'y')]),
    ]),
    ('神庙先去见谁', '由实装神明、奖励与节庆给城建方向。', [
        ('第一座小神庙建好了，旁边既有农田也有新住户。你奉给刻瑞斯帮收成，还是奉给朱庇特帮满意度？', 'GODS LAND TEST',
         [('给刻瑞斯，想看看这批田产会多多少', 'f'), ('给朱庇特，想先让住进来的人过得舒服些', 'h')]),
        ('港边和工坊都颇有规模，新神庙打算献给涅普顿或伏尔甘。你想先走哪一边？', 'GODS IND FOOD',
         [('涅普顿，想顺着港边做出更有用的城区', 'w'), ('伏尔甘，想把工坊的产出再推上一截', 'y')]),
        ('神庙能开一场节庆，手里的游戏食品也能留给城市日常。你会现在办，还是晚点办？', 'GODS FOOD TEST',
         [('现在办，想看广场热闹一回，也赚些神恩', 'o'), ('先留库存，等下一批够用再把节庆开起来', 'q')]),
    ]),
    ('哪些数字先往上推', '区分育成任务、神恩使用、模拟税档三种市政动作。', [
        ('新神祇给出的任务已经能查看，仓库也正缺一类常用货。你先追神恩，还是先把缺的货补齐？', 'GODS LOGIS PLAY',
         [('先做神祇任务，想看看还能解锁什么', 'q'), ('先补货，现有工坊先能顺着转更重要', 'y')]),
        ('拿到一笔神恩后，你想先开一种新作物，还是留给看中的建筑解锁？', 'GODS FOOD PLAY',
         [('先开新作物，想给往后的城镇多种一种东西', 'i'), ('留给那栋建筑，想把眼下在等的城区补起来', 'g')]),
        ('税务所可以在本区调高一档税，住户的满意度目前刚好。你会先筹扩建的钱，还是暂时维持这档？', 'GOLD HOME PANEL',
         [('提高一档，想快点把那座新建筑立起来', 'g'), ('留在这档，先保持这一片的生活状态', 'h')]),
    ]),
    ('眼前的广场还差一角', '以剧院、广场装饰和官方照片入口组织末道行动题。', [
        ('广场还有一片空地，可以上小剧院，也能铺成公园连着过去。你更愿意先建哪个？', 'ENT LAND PANEL',
         [('建小剧院，想看到市民开始有个共同去处', 'o'), ('连公园，想让城里的这一段看起来更舒服', 'a')]),
        ('照片模式能定光也能做镜头路线。你先拍一张广场照片，还是沿街安排一段动态镜头？', 'PHOTO VER ENT',
         [('先拍，想找到刚好能看出这片街区样子的角度', 'a'), ('做镜头路线，看几座建筑连起来会有怎样的效果', 'i')]),
        ('神庙旁的广场能放塑像，住户区离现有市场又有点远。你是先做地标，还是把市场补到新街边？', 'ENT PHOTO HOME',
         [('先放塑像，一进广场就能认出这是哪块地方', 'a'), ('补市场，想让新来的住户也能少走一点', 'y')]),
    ]),
    ('村子变成城那一刻', '以初期到扩建过程的地图、日常和住房记忆收束。', [
        ('回想前哨附近变成城区的过程，你更记得第一条街铺通，还是住户慢慢搬进来时的面板变化？', 'UI LAND HOME',
         [('第一条街，原来零散的建筑头一回接起来', 'y'), ('住户变多，空铺子和住房渐渐有人气', 'g')]),
        ('给新区建过桥之后，你最记得旧街和另一岸有了联系，还是终于能到对面安排建筑？', 'LAND UI PLAY',
         [('走动方便，原来绕一大圈的地方连通了', 'y'), ('对面能布成另一块地方，想再试种布局', 'i')]),
        ('第一次对照小公寓的住户和需求面板，你更留意那些搬来的家庭，还是空着和填满的房位？', 'HOME PANEL UI',
         [('住进来的人，感觉我不是只往图里摆房子', 'r'), ('房位怎么慢慢填满，能看出这一带有没有必要再扩', 'f')]),
    ]),
    ('回头看哪个面板最有意思', '分别用水图、供货图和冬库数值做复盘。', [
        ('引水系统改过一次后，你更记得水塔流量图终于稳定，还是原本空着的喷泉终于亮了？', 'WATER WIKIW ENT',
         [('流量稳定，图上看得出前后改动有用', 'f'), ('喷泉亮起来，广场突然有了自己想要的样子', 'a')]),
        ('用过物流图后，你最记得终于看懂哪辆车在跑，还是工坊第一批货送到的那一刻？', 'LOGIS IND PANEL',
         [('终于能看懂箭头和车子的关系，之后就知道从哪查', 'p'), ('第一批货进储存格，之前排的东西真的动起来了', 'f')]),
        ('顺利过完一轮冬季后，想到的是谷仓数字终于留得住，还是来年要试什么新作物？', 'FOOD UI PLAY',
         [('谷仓备下了常用食物，那年的安排终于接上了', 'q'), ('想换一种作物，看看下一轮会怎样', 'i')]),
    ]),
    ('最想再摆一次哪座设施', '神庙设施、宴会和市民竞速活动对应不同体验。', [
        ('神庙给农田带来加成之后，你最记得数值真的涨了，还是从那时起这座庙成了街区的中心？', 'GODS PANEL TEST',
         [('数值涨了，原来这座放在这里真的有用', 'f'), ('庙的样子，后来想起那条街总先想到它', 'a')]),
        ('办过神庙节庆后，你更记得附近的热闹，还是神恩终于够开一直想做的设施？', 'GODS ENT PLAY',
         [('想起广场热闹，城里像真有了节日', 'o'), ('神恩终于攒够，等了很久的建筑能出了', 'g')]),
        ('开出战车竞速场后，你更记得观众聚起来看比赛，还是终于给这座大建筑腾出了地方？', 'LOGIS ENT',
         [('观众来了，城里终于有了全城会聚到一起的事', 'o'), ('场地摆进去，前面留的路和空间总算用上了', 'y')]),
    ]),
    ('再开存档是为了什么', '用照片、创意地形与自然扩建三个理由结束。', [
        ('用照片模式转过自己的城之后，你更想回去补一帧好看的图，还是沿着没拍完的路再扩一条街？', 'PHOTO LAND VER',
         [('想补张光线正好的图，把已经建好的样子留住', 'a'), ('想做下一条街，镜头外那块刚好还有空地', 'g')]),
        ('用创意地图做过一座城后，你最记得移动水源后城区位置变了，还是自己摆出的森林和悬崖？', 'PHOTO BUILD UI',
         [('水源一变，原来打算放城的地方也变了', 'i'), ('森林和悬崖，远看就知道是自己改出来的图', 'a')]),
        ('回来看第一块城区时，你最想把旧广场再布置一下，还是把周边居民和货运的来路理清楚？', 'ENT HOME LOGIS',
         [('补广场，想做成走进城时最先看到的样子', 'h'), ('理货运，看能不能让旧城区和刚开的地方连得更顺', 'y')]),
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
            'interpretation_boundary': '按原生 Steam《罗马之城 Nova Roma》已经公开的抢先体验分支和自己的城镇存档作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.nova-roma', '罗马之城 Nova Roma', ['steam-2426530'],
    'Lion Shield / Hooded Horse 原生 Windows 公开抢先体验 0.7.2988（2026-10-28，public 26284254）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('官方简中名称《罗马之城 Nova Roma》。当前为已可玩的 Steam 公开抢先体验。',
           '采用已上线更新 13 的物流、更新 15 的水塔界面、更新 16 的创意地图及照片。',
           '题面聚焦市政、住宅、虚构神明、供应和装饰。'),
)]
