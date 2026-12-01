"""Ndemic Creations 2021 中国区独立 Windows 抗疫游戏。按官方界面的国家卡、环图与趋势、消息弹窗、研究进度、六角政策面板和任务团队出题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("CURC_STEAM", "Valve 官方中国区 1300620 应用数据",
           "https://store.steampowered.com/api/appdetails?appids=1300620&l=schinese&cc=cn",
           "official_store", "Windows、独立 `game`、无 `fullgame`、国区中文标题和游戏内救助体系"),
    source("CURC_REGION", "中国区独立 PC 包与可分发内容",
           "https://steamdb.info/sub/453676/apps/",
           "community_reference", "单独对应 Steam 1300620、独立中国区发行包"),
    source("CURC_NEWSGAME", "Ndemic 国区官方实际界面，新闻弹窗",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1300620/ss_f1883ce07f20a9603bea6fc917b29f7cf3494f78.1920x1080.jpg?t=1612808132",
           "official_guide", "世界地图、顶部新闻栏、日期、弹窗及研究进度条"),
    source("CURC_POLICY", "Ndemic 国区官方实际界面，六角政策板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1300620/ss_6ac986ed520438c3f93e63a997fe9a2c282b4f8b.1920x1080.jpg?t=1612808132",
           "official_guide", "六角图标、页签、说明卡、游戏内资源消耗和确认"),
    source("CURC_CHART", "Ndemic 国区官方实际界面，国家数据",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1300620/ss_4e527ebbbb1aadca30de192405430e06f9072905.1920x1080.jpg?t=1612808132",
           "official_guide", "示例巴西国家页、南美洲标签、人口环图、统计、政府与趋势窗"),
    source("CURC_WORLD", "Ndemic 国区官方实际界面，世界和地区卡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1300620/ss_1b17deb462107d698394a616081644b75c4324bd.1920x1080.jpg?t=1612808132",
           "official_guide", "可变的世界和地区视图、边界、日期、国家信息卡"),
    source("CURC_TEAM", "Ndemic 国区官方实际界面，任务团队",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1300620/ss_c40b600f758906299f28eb95494715fcec3b240e.1920x1080.jpg?t=1612808132",
           "official_guide", "医疗协调员、卫生局长、经济预测员、危机管理者和雇用栏"),
    source("CURC_TRAILER", "Ndemic 同 App 官方预告，桌面实机",
           "https://video.akamai.steamstatic.com/store_trailers/1300620/344753/265f7f489fd65da0a982cc2dcf65c326cd48c052/1751217947/hls_264_master.m3u8?t=1612808091",
           "official_guide", "页顶消息、世界卡和各国数据窗口、桌面模拟日期滚动"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("team", "任务团队的不同实际职业", (
        ("开局组任务团队，只够先看一个顾问。你会先点谁的介绍？",
         "医药协调员，想知道游戏怎么放入救助工作|经济预测员，想知道资源这块怎么呈现|危机管理者，想认清这个岗位和别的有何不同", "o y p", "CURC_TEAM CURC_STEAM"),
        ("团队列表里有卫生局长，右侧也能切换事务专员。你打算怎么选第一位？",
         "先读卫生局长的介绍再定|先看事务专员，想知道团队还可以有哪些工作|把几张角色说明对过一遍再雇用", "s w y", "CURC_TEAM"),
        ("组建团队后，你还记得有好几个岗位只看过名字。再开局会怎么办？",
         "继续用上回熟悉的团队|专门换一个岗位，看新说明和新界面|先比一比两张说明，再决定动不动", "h i p", "CURC_TEAM CURC_STEAM"),
    )),
    ("map", "可切换的全球地图、国家和底部信息", (
        ("世界地图打开了，下方能看国家小卡，也能保留全球概况。你先看哪边？",
         "先看全球概况，想知道这一局进行到哪|点一个国家，看它自己的卡和数据|在两种视图之间切一下，把各栏目位置认熟", "y w p", "CURC_WORLD CURC_NEWSGAME CURC_TRAILER"),
        ("地图已经框出一个国家，底部换成它的概况。你接下来想做什么？",
         "打开详细数据，看看这张卡省略了哪些|先去看看旁边的国家，知道这里是什么范围|回到世界卡，想看本局整体的表", "p w y", "CURC_WORLD CURC_CHART"),
        ("同一轮你已经看过一张国家卡，地图还能继续拖动。下一步想怎么走？",
         "留着这个国家，把图表慢慢读完|把视角拉开，看看各大洲在一张图上的样子|从新闻里选一个提到的地区，打开它的卡", "p w q", "CURC_WORLD CURC_CHART CURC_NEWSGAME"),
    )),
    ("charts", "环图、统计和社会状态三类实装视图", (
        ("国家页的环图、统计数字和趋势都能看。你想先弄清哪部分？",
         "先看环图的颜色和比例|看图旁边的数字，把各类数对上|先看趋势，想知道这局之前怎么走到这里", "a y p", "CURC_CHART CURC_TRAILER"),
        ("巴西的国家页把城市图、人口环图和数据放在同一屏。你先放大哪个？",
         "先放大地图，想跟世界图的位置对上|先放大环图，看哪一色占多少|先放大趋势，想把走势看清", "w y p", "CURC_CHART CURC_WORLD"),
        ("同一国家的情况换了，右边既有政府条目也有趋势。你平时先翻哪里？",
         "先看条目有什么新变化|先看曲线前后有没有明显不同|先回全球概览，看看变化现在出现在地图哪里", "s p w", "CURC_CHART CURC_WORLD"),
    )),
    ("hex", "实际蓝色六角面板的阅读取舍", (
        ("六角面板里有电视、清单、病床几个图标。只够先看一个，你会点谁？",
         "先看电视图标，想了解游戏怎么写公众信息|点清单图标，想看完它的说明|看病床图标，先了解游戏怎么写医院准备", "o p g", "CURC_POLICY CURC_STEAM"),
        ("点开一项，底下说明和花费都出来了。你会直接确认吗？",
         "先读说明，想知道眼前选的是哪种公共服务|先对照游戏里还剩的资源，再决定|先试一个旁边的图标，对比再选", "s y p", "CURC_POLICY CURC_STEAM"),
        ("六角板新亮了一格，原来用过的项目也还能看。你只够先投资一项，会怎么选？",
         "先读新亮的格子，想试不同的游戏安排|买熟悉的项目，继续上局顺手的做法|等下次新闻出现，再决定用哪一项", "i h y", "CURC_POLICY CURC_NEWSGAME"),
    )),
    ("news", "顶部滚动新闻、弹窗、日期", (
        ("地图还在滚动，左上新闻条突然换了一句。你会怎样看？",
         "把新闻读完再回画面|先看右上的游戏日期，确认到了哪一天|继续当前菜单，过一会儿再看新闻", "s y q", "CURC_NEWSGAME CURC_TRAILER"),
        ("新闻弹窗盖在地图中间，底下还有进度条。你先看哪边？",
         "先读弹窗，再确认这局出了什么事|先扫一眼进度，确认自己一直在看的那项|先去新闻提到的地方看看国家卡", "s q w", "CURC_NEWSGAME CURC_WORLD"),
        ("同一天在新闻里出现好几个地区，你要先弄明白哪种东西？",
         "打开相关国家的状态页|先把几条新闻依日期串起来|先看世界小卡，之后有空再翻具体新闻", "w p y", "CURC_NEWSGAME CURC_WORLD CURC_CHART CURC_TRAILER"),
    )),
    ("support", "清楚的游戏内公益服务偏好", (
        ("游戏提醒医院还需要准备，民众支援也能开。下一笔虚拟资源你愿意给哪边？",
         "先让游戏里的医院有些余地|先给居民支援，想让他们能安心生活|先拉开说明看一眼，弄清两个方案的花费", "g o p", "CURC_STEAM CURC_POLICY"),
        ("国家页上出现了新的经济支援条目，你也看得到总体数据。你先读哪种变化？",
         "先读居民这边有哪些支援|先看国家总表，再回头看条目|先放大趋势，想知道变化是从哪天开始", "o y p", "CURC_CHART CURC_STEAM"),
        ("游戏里还有公众消息和资源支持两类选项。时间只够看一处时，你会怎么选？",
         "先弄清居民能看到哪条通知|先确认支援栏里目前有什么可选|先把游戏画面停一下，把两个面板对上", "o g y", "CURC_STEAM CURC_POLICY CURC_NEWSGAME"),
    )),
    ("progress", "游戏面板的抽象研究进度和管理取舍", (
        ("世界卡右下有一条进度，左边还有资源。刚收到一个游戏里程碑，你第一眼看哪边？",
         "先看进度条往前了多少|看这条通知怎么写这次进展|先看剩多少资源，想安排下一回合", "q s y", "CURC_NEWSGAME CURC_WORLD CURC_STEAM"),
        ("你已经在这局等了一段，地图和数据更新得比提示快。接下来会怎么看？",
         "先把时钟停住，读一次变化|继续看进度动画，等它过到下一段|切去国家页，看自己关注的地方现在怎样", "y f w", "CURC_NEWSGAME CURC_CHART CURC_TRAILER"),
        ("已经有一段进度出现，你可以继续等，也能重新看团队资料。今晚剩的时间怎么分？",
         "让这局继续走，想看进度下一次变化|先看团队名和说明，认全自己带了谁|把这一局的主要新闻过完再接", "q c s", "CURC_TEAM CURC_NEWSGAME CURC_WORLD"),
    )),
    ("interface", "面板的使用节奏和设置", (
        ("同一屏上，进度在右下，新闻在左上，数据还能单独打开。你会怎么安排第一局？",
         "只看世界概况和进度，先走一段|每次有新消息就停一下，再去看相关页面|先打开地区页，弄懂几个主要的图标", "q s p", "CURC_NEWSGAME CURC_WORLD CURC_CHART CURC_TRAILER"),
        ("读完一张国家页，返回能看整球。你更喜欢从哪里接回这局？",
         "留在国家页翻一次具体统计|回地图，看不同地区叠在一屏的样子|跟着右上日期看，把游玩顺序接上", "p w y", "CURC_CHART CURC_WORLD CURC_NEWSGAME"),
        ("你习惯按日期看报告，这次又打开了六角面板。下一步先去哪？",
         "看一项资源说明，之后再继续现场|回地图，等下一条新消息出现|回国家页，把刚才没读清的趋势补上", "y f p", "CURC_POLICY CURC_NEWSGAME CURC_CHART"),
    )),
    ("memory_globe", "回想游戏地图和状态页", (
        ("想起这作的主屏，哪个地方最容易让你一眼认出来？",
         "蓝色海面和有标记的世界地图|每次换国都会变的底部小卡|弹到地图中间的长方形新闻窗口", "a w s", "CURC_WORLD CURC_NEWSGAME CURC_TRAILER"),
        ("回想你第一次点开国家的统计，什么最容易记住？",
         "中间分成几色的环图|边上列着好几项城市或政府状态|一局的变化能放进一张趋势图", "a s p", "CURC_CHART CURC_TRAILER"),
        ("你要跟人讲哪种画面能把这作的节奏说明白？",
         "地图还在走，新闻一条条换|点开一个国家，整个屏幕换成它的统计|右下显示世界进度，左边一直是资源", "f p y", "CURC_WORLD CURC_CHART CURC_NEWSGAME"),
    )),
    ("memory_team", "人物和公共支援的反思", (
        ("你回想组过的团队，什么最让你想换一个岗位重玩？",
         "看到不同岗位的名字，想多认识几种|想用另一种方式调配游戏里的资源|想尝试更着重居民支持的选择", "c y o", "CURC_TEAM CURC_STEAM"),
        ("想起让你更愿意把这一局接下去的时刻，通常是什么？",
         "看见救助相关的界面终于有变化|弄懂了一张之前读不明白的国家页|把任务团队和自己的选择配得更合适", "o p b", "CURC_TEAM CURC_CHART CURC_STEAM"),
        ("你玩这一局时更在意哪种游戏反馈？",
         "一眼看出政府支援和民众数据的变化|记住新闻写了一段怎样的故事|弄明白面板上的资源怎么用得更顺", "o s y", "CURC_CHART CURC_NEWSGAME CURC_POLICY"),
    )),
    ("memory_clicks", "回顾政策板和信息阅读的便利", (
        ("六角面板最吸引你的是哪点？",
         "每个图标都有形状，可以慢慢认|每项都能读说明、看到游戏花费|点不同图标就能了解各类公共服务", "a y c", "CURC_POLICY CURC_STEAM"),
        ("熟悉地图后，你发现自己最常回哪个面板？",
         "全局配置的六角板|只显示一个国家的环图页|出现更新提示的世界地图", "b p w", "CURC_POLICY CURC_CHART CURC_NEWSGAME"),
        ("你是哪时觉得自己真能跟上这作的界面？",
         "手边有新提示时，能看懂去哪找|把统计走势和地图来回切得很顺|自己知道为什么在团队里选那一位", "q y b", "CURC_WORLD CURC_CHART CURC_TEAM CURC_NEWSGAME"),
    )),
    ("memory_return", "复玩独立救助体验的真实动机", (
        ("过阵子想再打开《救世行动》，哪件事能让你回来？",
         "想换一个任务团队，看看岗位介绍|想认真读完一局里的地区新闻|想试着把资源更早留给医院或民众支援", "b s o", "CURC_TEAM CURC_NEWSGAME CURC_STEAM CURC_POLICY"),
        ("这游戏结束之后，什么最可能让你留一张画面？",
         "世界地图和当时一起出现的故事文字|自己读懂的一张国家趋势和环图|几类任务岗位同时出现的团队页", "s p c", "CURC_WORLD CURC_CHART CURC_TEAM"),
        ("如果只想玩一小段，你会选怎样回到这作里？",
         "重开一局，先挑自己想读的岗位|只盯几条新闻，把这段当故事看|先开熟悉的世界页，再对照一张国家图", "i s y", "CURC_TEAM CURC_NEWSGAME CURC_WORLD CURC_CHART"),
    )),
]


PACKS = [pack(
    "cureincsalvation2021cn", "解药公司：救世行动", ["steam-1300620"],
    "Steam App 1300620，2021-02-09 中国时间独立 Windows 正式版本。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("专属题涉及救助、公共服务、信息阅读和桌面模拟的选择，不涉及生物改造、扩散策略、实验程序或其他 App。",),
)]
PACKS[0]['sources'] = SOURCES
