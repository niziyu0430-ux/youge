from question_authoring import SIGNALS, pack


PREFIX = "MINISETT"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中 Windows 本体", "https://store.steampowered.com/app/2521630/?l=schinese", "official_store", "岛屿定居、住宅人口、工业生产、道路和物流。", "Windows 正式本体"),
    reference("PUBLISH", "Goblinz Studio 正式版与开发者说明", "https://goblinzstudio.com/game/mini-settlers/", "official_documentation", "正式发布日期，物流、岛屿、人口与多条供应链。", "Knight Owl Games 正式 Windows 产品"),
    reference("FULL", "开发团队 1.0 简中正式上线公告", "https://steamcommunity.com/app/2521630/allnews/?l=schinese", "official_documentation", "1.0 战役和沙盒规格，雪原和沙漠，配方切换，城市请求、劳动力等级、关卡说明和人口分布。", "5 月 6 日正式更新；亦收录后续公告"),
    reference("PATCH", "开发者 1.3 洞穴地图补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1799088287905299", "official_documentation", "开放实验尺寸洞穴沙盒，金矿和钻石矿界面修复。", "当前正式公开版"),
    reference("LAYERS", "开发者覆盖图、货运行车及照片模式", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6148070194801602538", "official_documentation", "仓库容量、站点、人口、生产、道路各覆盖图、拖置运输、铁路隧道、停机坪、截图和暂停后 UI。", "正式版保留的系统"),
    reference("FREE", "开发者沙盒更新和经营手册", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6341720536499408747", "official_documentation", "沙盒自由建村、纪念碑、即建工具、无限资源生成器、交通筛选及储藏资源说明。", "正式版手段仅限游戏内"),
    reference("CLOCK", "开发者计时显示说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5963414363395262530", "official_documentation", "默认隐藏局内计时、可打开最佳用时显示、关卡不受旧计时限制。", "只引用延续到正式版的选项"),
    reference("ACH", "正式版玩家实测简中成就与城镇", "https://steamcommunity.com/sharedfiles/filedetails/?id=3484382876&l=schinese", "firsthand_gameplay", "真实各生态市中心、面包等级、火车站、和谐岛和沙盒生成器。", "2025 正式版实玩"),
    reference("PLAY", "正式版简中玩家实玩记录", "https://store.steampowered.com/app/2521630/Mini_Settlers/?curator_clanid=44917508&l=schinese", "firsthand_gameplay", "2026 实玩对比道路径流、仓库、暂停、港口、跨岛运输和重复建厂。", "只用明确保留的实玩内容；不采用评论的地图总量"),
    reference("BUILD", "Steam 正式版 Windows 配置及公开构建", "https://steamdb.info/app/2521630/depots/", "community_reference", "本体公开分支 18419775，另列早期和实验分支。", "Windows 正式未删减目录"),
]


SLOTS = [
    ("给小岛落第一块", "城市范围和可选模式，而非一般城市题。 ", [
        ("平原刚开局，你把市中心放哪儿？", "FULL STORE",
         [("贴着资源点，第一趟运得近些", "y"), ("留块大空地，之后方便加房", "g")]),
        ("战役关看完人口目标，你先摆什么？", "FULL STORE",
         [("先开一小排住宅，看看要什么", "g"), ("先把附近资源接上路", "y")]),
        ("能去沙盒后，你下一张图准备怎么玩？", "FULL FREE",
         [("开张沙盒图，试个没搭过的布局", "i"), ("先走战役，按关卡目标慢慢来", "q")]),
    ]),
    ("住宅想要什么", "每道可独立回答，下周期请求与不同等级。", [
        ("住宅开始等补给，你先扩房还是补货？", "STORE LAYERS",
         [("先把现有房屋的需求接好", "y"), ("留些空位，先把有用的住宅排上", "g")]),
        ("市中心能换整片住宅的需求，你现在换吗？", "FULL",
         [("换成仓库现在有货的那一项", "y"), ("保留这项，把欠着的供应理顺", "p")]),
        ("要升到更高级城市，还用低阶劳动力。你先做什么？", "FULL ACH",
         [("先把低阶城的人口养够", "g"), ("先给高阶城留位置，等人齐再建", "y")]),
    ]),
    ("生产线和转产", "模型适用于正式早期资源、可切配方和工作效率。", [
        ("锯木一线来不及，你先停在哪一步看？", "STORE LAYERS",
         [("看上游送来多少木材", "p"), ("先看成品有没有运出厂", "f")]),
        ("一座可切配方的厂，你现在让它转产吗？", "FULL",
         [("切到住宅缺的那种货", "y"), ("先把现在运转顺的配方做完一轮", "q")]),
        ("道路现在通着，但产量还是低。你先改哪边？", "LAYERS PLAY",
         [("查工厂生产效率那一格", "p"), ("看原料从哪里进仓", "y")]),
    ]),
    ("公路和仓库", "仓库容量、路口、筛选都来自正式保留界面。 ", [
        ("屋前这条路开始挤，你先改路还是看覆盖图？", "LAYERS PLAY",
         [("看看交通图，先找到最堵的位置", "p"), ("分出条支路，直接看车会不会散开", "f")]),
        ("一个仓库快满，新货还在往这儿送。你怎么办？", "LAYERS PLAY",
         [("在附近加个仓，让货有地方落", "g"), ("先把已有库存的去向理顺", "y")]),
        ("过滤路牌能指定一种货通过。你现在怎么标？", "FREE",
         [("先只留一种，试试流量变化", "f"), ("暂时放开，先看现有物资怎么走", "p")]),
    ]),
    ("跨图运输", "铁路、港口和公路覆盖；第一题基础运输。", [
        ("两条生产路挤在同一口，你想先改哪段？", "STORE LAYERS",
         [("从最忙的口拆开，让车分路走", "y"), ("先跑一会儿，看是哪条货在排队", "p")]),
        ("开了火车站，山挡在两处之间。你怎么画线？", "LAYERS ACH",
         [("试试把铁路过山的隧道接上", "i"), ("先沿山边铺，看地面还够不够用", "y")]),
        ("另一个岛也囤了货，你先弄港口的哪件事？", "PLAY STORE",
         [("先调筛选，看两岛缺的资源", "p"), ("先接岛上的路，整理到港的车流", "y")]),
    ]),
    ("看哪张覆盖图", "三种不同真实分析入口。 ", [
        ("房屋旁亮起缺货，你先看哪张图？", "LAYERS FULL",
         [("看人口满足度，找受影响的一片", "p"), ("看仓库容量，找哪里还有货", "y")]),
        ("同一条线上几个厂，开哪个面板更有用？", "LAYERS",
         [("看各厂的生产效率", "p"), ("看总需求和目前总生产的差", "y")]),
        ("一座货运站附近卡住了，你先查什么？", "LAYERS",
         [("看站点容量，确定站本身忙不忙", "p"), ("看公路覆盖图，找哪段最堵", "y")]),
    ]),
    ("雪原、沙漠与平原", "常规地图初见、雪原生产和沙漠资源不同情境。", [
        ("战役选图时，关卡描述和地图都在。你先看哪儿？", "FULL",
         [("先读目标和限制，心里有数再进", "q"), ("先看地图，选地形合眼缘的", "w")]),
        ("进雪原看到一片松树，你先把它怎么安排？", "FULL",
         [("把木料一线先接通", "y"), ("先找适合盖房的地，再决定路往哪走", "w")]),
        ("到沙漠后，水和金矿不在一起。你先接哪边？", "FULL PLAY",
         [("先接水，眼下先稳住城市", "y"), ("先把矿那边的通路腾出来", "g")]),
    ]),
    ("节奏和实验", "正常战役可早答，其他是可用的可选工具。", [
        ("战役到人口目标后，你是继续盖还是换地图？", "FULL ACH LAYERS",
         [("留一下，整理城区留下的断路", "y"), ("点回战役，去试下一张图", "q")]),
        ("想比较两次通关的时间，你会打开计时吗？", "CLOCK",
         [("打开，看自己这次快了多少", "k"), ("关着，按自己舒服的速度建", "h")]),
        ("沙盒可放无限生成器，你会怎么试？", "FREE",
         [("用它跳过原料，先试后半条链", "p"), ("还是从资源点开始，一段段接", "y")]),
    ]),
    ("第一条路通了", "初期物流的直观成就。", [
        ("第一批货进了住宅，你哪个瞬间最有劲？", "STORE LAYERS",
         [("看见需求从缺货变成满足", "f"), ("终于有人住进自己摆下的房", "g")]),
        ("第一次缩远看到整个岛，你最爱看什么？", "STORE PUBLISH",
         [("小车沿着搭好的路一辆辆动", "a"), ("从上面看每个区有没有空隙", "y")]),
        ("第一次把原料变成居民要的成品，你记住哪步？", "STORE FULL",
         [("一件东西沿着几座建筑流过去", "p"), ("居民总算拿到自己要的货", "h")]),
    ]),
    ("地区看起来不一样", "初期颜色加两条地区体验。", [
        ("看着初始平原，你更喜欢哪种岛的样子？", "FULL PUBLISH",
         [("房屋挨着绿地，自然长出去", "h"), ("市中心跟生产区分得干净", "y")]),
        ("雪原小城安定下来，什么更让你想截图？", "FULL LAYERS",
         [("白地上能认出一条颜色很清楚的路", "a"), ("房子和松树靠在一起的样子", "h")]),
        ("沙漠配套建齐那会儿，你记得什么？", "FULL PLAY",
         [("原来绕着水源建也能把城撑起来", "p"), ("稀疏的沙地一点点多出建筑", "a")]),
    ]),
    ("一张图能看出什么", "成就感分别来自工具、统计、再施工。", [
        ("第一次用覆盖图找到缺口，哪点最让你舒心？", "LAYERS",
         [("一眼看出问题究竟在哪一区", "p"), ("改一下之后，原来的红提示少了", "f")]),
        ("人口面板分出不同等级，你最常看哪类变动？", "FULL ACH",
         [("哪一级城住的人又多了", "g"), ("各区之间的人口有没有差得太多", "y")]),
        ("重铺一段路以后，你更爱回头看什么？", "PLAY LAYERS",
         [("原来打结的位置，车是否走开了", "f"), ("道路整体是不是比之前顺眼", "a")]),
    ]),
    ("再开一座岛", "普通战役，正式补丁地图和社团沙盒。", [
        ("第一张战役图过完，你还想做哪一件事？", "FULL ACH",
         [("在熟图上重新试一套布局", "i"), ("继续开战役下一张，找新目标", "q")]),
        ("玩过 1.3 的洞穴沙盒，什么让你记得最久？", "PATCH",
         [("在暗色洞里慢慢填出一片城", "a"), ("要在那张地图的空间里试新接法", "i")]),
        ("沙盒造过纪念碑后，你会回头看什么？", "FREE",
         [("看地标和周围房子配不配", "a"), ("看看地图上跑货的变化", "f")]),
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
            'interpretation_boundary': "独立正式本体的战役、沙盒、运输覆盖图和实际生物群落。仅问游戏内方块与经济，不混早期版存档或另列 Prologue。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.mini-settlers", "小小城建 Mini Settlers", ["steam-2521630"],
    "Knight Owl Games 开发、Goblinz Publishing 与 IndieArk 发行的《小小城建 Mini Settlers》，Steam Windows 1.0 正式本体及默认公版 1.3，构建 18419775。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("官方简中标题小小城建 Mini Settlers，Steam 2025-05-06 正式发布。Prologue 2788870 是另一应用。",
           "正式 1.0 有 16 个战役关、三种生态与新版资源请求，1.3 增洞穴实验尺寸沙盒图。早期公开记录只核实继续存在的基础功能。",
           "沙盒工具、特定生态、火车和停机坪仅在已体验时出题，每槽保留入门或普通战役可答的情境。",),
)]
