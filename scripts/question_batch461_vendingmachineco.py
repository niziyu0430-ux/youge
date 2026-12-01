from question_authoring import SIGNALS, pack


PREFIX = "VENDCO"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中 Windows 本体", "https://store.steampowered.com/app/3622640/?l=schinese", "official_store", "不同客群、日式街区、选址、价格、绿茶/拉面/扭蛋、扫码/加热/制冷。", "原生 Windows 正式版"),
    reference("CITY", "Steam 官方英文同作地区说明", "https://store.steampowered.com/app/3622640?l=english", "official_store", "开局 Komorebi Homes 安静街区和 Otaku Alley 宅宅小巷、机器、地图和小游戏。", "Windows 正式本体"),
    reference("RELEASE", "Rogue Duck Interactive 正式上线变更", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1830797770238287", "official_documentation", "首台机器、快装货箱、货车颜色贴纸、庙宇护符、独立可选 DLC。", "正式本体自带的核心机制"),
    reference("MODES", "1.1 正式游戏模式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1831432155573569", "official_documentation", "休闲、普通、混乱三种不同节奏，休闲自由结束当天，三档存档信息。", "正式版免费更新"),
    reference("BANK", "1.2.2 本体银行和仓库更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1842846814454734", "official_documentation", "仓库丢弃、虚拟银行存取、总额、热浪滤镜。", "当前正式版本"),
    reference("EVENT", "1.2.0 天数和活动覆盖 UI", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835236783563478", "official_documentation", "街头节、宗教节日、不同合作方、卡车与霓虹皮肤。", "正式版本更新"),
    reference("FLOW", "1.0.6 正式节奏、地图报错与维修", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1830797770245493", "official_documentation", "日终选项、价格小步增减、地铁站、机器与地图涂鸦警告。", "正式版本保留"),
    reference("ACH", "Steam 简中正式本体成就", "https://steamcommunity.com/achievements/3622640?l=schinese", "official_documentation", "首次卖货，购机、修理、开区域、西瓜机、喂鸭、漫画、胶囊合作、雨周与漫展。", "本体 141 成就"),
    reference("ZH", "正式版简中玩家售货实录", "https://steamcommunity.com/app/3622640/reviews/?browsefilter=toprated&l=schinese", "firsthand_gameplay", "宅宅小巷、白领中心、码头集市、五商品与单品的定价、租期、补货和分店。", "实际已发售 Windows 体验，取可见机制而不采用攻略数值"),
    reference("BUILD", "公开 Windows 构建 25138529", "https://steamdb.info/app/3622640/depots/", "community_reference", "默认正式版本及另列平台。", "Windows 版本"),
]


SLOTS = [
    ("第一台机器的街区", "两种开局和以后独立选址不同。", [
        ("开第一台，你选安静住宅区还是宅宅小巷？", "CITY ZH",
         [("住宅区，想从熟悉的生活货开始", "h"), ("宅宅小巷，想看看玩具卖得如何", "i")]),
        ("已有第一台，想再加一台。你先去哪儿看？", "STORE ZH ACH",
         [("先看熟街的空位，好一起补货", "y"), ("找新街区，看有没有另一类顾客", "w")]),
        ("白领中心开了，你先在那里布机吗？", "STORE ZH",
         [("去，想试上班族喜欢的货", "i"), ("先把老街机器经营稳", "g")]),
    ]),
    ("放进去的商品", "实际品类和架位限制，另有情景购进。", [
        ("一台机器还有空位，绿茶和拉面先放什么？", "STORE",
         [("先放绿茶，看看平时谁来买", "f"), ("先放拉面，想试一类新商品", "i")]),
        ("宅宅小巷来了不少逛街客，你在玩具栏先选什么？", "ZH CITY",
         [("先上卡牌包，看一款卖得怎样", "p"), ("玩具和卡牌都放些，看看差别", "i")]),
        ("一款货销量不错，隔天还会进货吗？", "STORE ZH",
         [("会，多备些，免得机器空着", "y"), ("先用剩下的库存，别占太多位置", "q")]),
    ]),
    ("卖得慢要调整吗", "游戏内明确可换货、调价格和看数据。", [
        ("一台机的售价设好了，出货却慢。你先动什么？", "STORE FLOW ZH",
         [("把现价调低一点，看看卖得快不快", "f"), ("先留着价，换一款试卖", "i")]),
        ("两台机器都在卖同种饮料，你想怎么定价？", "STORE ZH",
         [("先统一，补货时账也好对", "y"), ("按街区分着设，看哪里的顾客好卖", "p")]),
        ("日终看见一款断货，另一款还剩不少。你先改哪？", "STORE ZH",
         [("给断货的多补一点", "y"), ("试着换掉老剩着的那款", "i")]),
    ]),
    ("该投钱的位置", "本体机器升级、预算和地图维修。", [
        ("攒了一笔钱，你先多摆一台还是升旧机？", "STORE ACH ZH",
         [("先升旧机，想让同一处能多放点", "g"), ("多摆一台，看看另一个点", "w")]),
        ("制冷和扫码支付两项都能装，你先试哪项？", "STORE",
         [("先制冷，想看看饮料会怎样", "b"), ("先扫码，想试机器结算的新变化", "f")]),
        ("地图提示旧机有涂鸦，你先去哪里？", "FLOW ACH",
         [("去那台，先把状况恢复", "q"), ("先把近处的机器补完，再看旧机", "y")]),
    ]),
    ("补货和虚拟库存", "常规上货、回仓丢弃和虚构存取。", [
        ("库存箱子到了，你会先给哪台机补？", "RELEASE STORE ZH",
         [("给已经卖空的那台", "q"), ("先给自己每天先巡的那台", "t")]),
        ("仓里有几箱以后很少用的货，你会怎么清？", "BANK ZH",
         [("把确定不用的一部分丢进垃圾箱", "y"), ("先留着，等开新街区再看看", "i")]),
        ("要留一笔下轮进货的钱，你先看现金还是存款？", "BANK",
         [("看手上现在有多少现金", "q"), ("先看存款，心里有整个预算的数", "y")]),
    ]),
    ("把一天开得快一点", "真实模式换路、普通局日末、天气滤镜。", [
        ("开新档，你选休闲还是普通？", "MODES",
         [("休闲，想自己决定什么时候结束", "h"), ("普通，想按每天的节奏来经营", "q")]),
        ("普通局提示今天可以结束了，你现在按吗？", "FLOW MODES",
         [("结束，想看看下个营业日", "q"), ("再巡一轮，把剩下的货摆好", "y")]),
        ("遇到夏天热浪滤镜，你会把视觉效果调淡吗？", "BANK",
         [("调淡，想把界面和货架看清", "f"), ("保留，喜欢这种夏天的感觉", "a")]),
    ]),
    ("补货路上多做一件事", "普通路上的可选事情、游戏钱包和小活动。", [
        ("出门补货时路边有人，你会先做什么？", "STORE ACH",
         [("停一下，和街坊聊几句", "o"), ("先按补货路线走完", "q")]),
        ("走到庙宇庭院能买护符时，你要试吗？", "RELEASE ZH",
         [("试一个，看看这天多了什么效果", "b"), ("先留钱去补货，之后再看", "y")]),
        ("遇到西瓜街机，你先玩一轮还是回仓？", "ACH RELEASE",
         [("玩一轮，看看水果能合到多大", "i"), ("先回仓，把今日库存清好", "y")]),
    ]),
    ("让机器看着像自己的", "新商品组合、霓虹和货车上色不同。", [
        ("同一台机能放几种商品，你今天怎么搭？", "ZH STORE",
         [("先用自己熟悉的一两款", "t"), ("试几种放一起，看顾客挑哪样", "p")]),
        ("机器能加霓虹外观了，你会选哪种？", "EVENT STORE",
         [("给常去的点装个好认的", "a"), ("这笔先留给补货，外观等下次", "y")]),
        ("本体货车能选颜色，你怎么选？", "RELEASE EVENT",
         [("挑一眼就记得住的颜色", "a"), ("留原色，先继续送这趟货", "q")]),
    ]),
    ("第一次卖货之后", "三种不同早期感受。", [
        ("第一台机卖出第一件货，你记得哪个时刻？", "ACH STORE",
         [("听到钱进来那一下", "f"), ("布好机器，真的有客人过来", "g")]),
        ("头次在宅宅小巷补货，你更喜欢什么？", "CITY ZH",
         [("街机和小店凑成一条热闹路", "a"), ("这个街区想卖的商品和别处不同", "w")]),
        ("给机器装完第一种升级，你最有感觉的是？", "ACH STORE",
         [("机器终于多了一项自己选的功能", "g"), ("改过后能观察顾客反应", "f")]),
    ]),
    ("看到店铺一点点变大", "地图、钱数和售货机造型分开问。", [
        ("地图第一次多了个可开的区，你更在意什么？", "CITY ACH",
         [("新地方会遇到哪类人", "w"), ("能有更多机器一起入账", "y")]),
        ("第一次收回来一大把硬币，你更开心哪点？", "ACH ZH",
         [("库存不知不觉卖出好几盒", "f"), ("终于够给下一台机器留预算", "g")]),
        ("给货车换过贴纸后，你最爱观察哪儿？", "RELEASE EVENT",
         [("停在街边时一眼认得出来", "a"), ("开过熟路时，像是在经营自己的车", "r")]),
    ]),
    ("记住小镇的小活动", "普通邻里、喂鸭和正式节庆各自一景。", [
        ("在城市第一次停下跟人打招呼，你记得什么？", "STORE ACH",
         [("有些顾客会跟我说不同的话", "o"), ("每个街区路上的人和气氛不一样", "w")]),
        ("第一次在游戏里喂鸭，你喜欢哪一面？", "ACH CITY",
         [("一会儿什么都不卖，静静看鸭子", "h"), ("看自己拿的食物有没有被吃掉", "f")]),
        ("赶上街头节以后，你更容易回想哪点？", "EVENT ACH",
         [("菜单跳出节日提醒，街区今天不一样", "a"), ("出现不在平常补货节奏里的活动", "w")]),
    ]),
    ("又开一天做什么", "普通运营、小游戏成长和合作都可分别作答。", [
        ("只开第一条街几天，你最想继续做什么？", "STORE ACH",
         [("看同一台能不能一直有货可卖", "y"), ("留钱换个街区，想试另一种货", "i")]),
        ("西瓜街机已经投过几次水果，你最想看什么？", "ACH RELEASE",
         [("合到自己还没见过的一级", "k"), ("看不同小水果挤在一起是什么样", "a")]),
        ("游戏里的胶囊合作开过后，你记住哪里？", "ACH EVENT",
         [("机器上多了一种我亲自挑进来的货", "b"), ("本地的摊位感觉又多了一点变化", "w")]),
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
            'interpretation_boundary': "只取游戏内售货机供货、区域、景观、小游戏、合作任务和 1.2.2 的虚拟存款、仓库等功能。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.vending-machine-co", "自动售货机模拟器", ["steam-3622640"],
    "Rogue Duck Interactive 与 Gamersky Games 的《自动售货机模拟器》Vending Machine Co.，2026-04-25 Steam 独立正式 Windows 版，1.2.2、公版构建 25138529。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 正式简中名自动售货机模拟器，英文带 Co.，区别 2998750《自动售货机商业模拟器》和角色第一人称同名类商品。",
           "正式 1.1 休闲/普通/混乱、1.2.2 仓库与银行已上线。货车外观用正式本体已有颜色与皮肤，4585810 Supporter Pack 另购内容不入题。",
           "较晚的庙宇、活动、西瓜机和外观都有单机早期替换。商业活动均为具体游戏菜单。",),
)]
