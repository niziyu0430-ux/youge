from question_authoring import SIGNALS, pack


PREFIX = "FRIES500"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中正式商品", "https://store.steampowered.com/app/4158040/_/?l=schinese", "official_store", "原生 PC、第一人称门店、订单、库存、补货、机器和解锁新菜单", "不把玩家多人标签作为实装"),
    reference("LIVE", "Turquoise 正式发行公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1825093633187717", "official_documentation", "2 月 20 正式版、摆盘、管理、库存、高峰与公开实况", "无早期预定发行日期"),
    reference("LANG", "官方中文界面改进", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1825727806720152", "official_documentation", "修正简中界面文字", "不假定有全中文语音或字幕"),
    reference("PLAY", "同一正式版 PC 实况", "https://www.youtube.com/watch?v=gB5BGgNfmpI", "firsthand_gameplay", "初期厨房、托盘、收银和物件操作", "不引用错误操作"),
    reference("PHONE", "Steam 正式玩家实测", "https://steamcommunity.com/app/4158040/reviews/?browsefilter=toprated", "firsthand_gameplay", "游戏手机菜单用于补货", "不用玩家键位建议"),
    reference("TRAY", "Steam 官方成品格图", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4158040/a388d08553c4e38690f8b5ae9a89f6cdcd8f90cc/ss_a388d08553c4e38690f8b5ae9a89f6cdcd8f90cc.1920x1080.jpg?t=1789049657", "official_documentation", "成品区、游戏内分类、名称提示", "不用于现实完成度"),
    reference("PLATE", "Steam 官方大厅和托盘", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4158040/2f6bf641450766e909653cd59ac67eb5901a018b/ss_2f6bf641450766e909653cd59ac67eb5901a018b.1920x1080.jpg?t=1789049657", "official_documentation", "前台、餐盘、配料小盒和成品", "用画面已证功能"),
    reference("TILL", "Steam 官方收银界面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4158040/1df2ce7667a9500ce4dba9ff47e47da88a47e45f/ss_1df2ce7667a9500ce4dba9ff47e47da88a47e45f.1920x1080.jpg?t=1789049657", "official_documentation", "屏幕中的餐点和总额、顾客、结账按钮", "不拟真实付款建议"),
    reference("BUILD", "Steam 正式发布分支", "https://steamdb.info/app/4158040/depots/", "community_reference", "默认 Windows Build 23645486", "不从分支号推测未公告功能"),
]


SLOTS = [
    ("刚打开店门", "第一张单和手边的准备", [
        ("第一位客人到柜台，厨房还有东西没摆好。你先去哪？", "STORE TILL PLAY",
         [("去收银屏前看第一单", "o"), ("把后厨常用物件先放到手边", "y")]),
        ("店里刚开始接单。前台和后厨都能去，你先看哪边？", "STORE LIVE PLAY",
         [("先看顾客点了什么", "q"), ("先看看后厨缺不缺东西", "y")]),
        ("第一张小票出来了，还有一点空闲。你先做什么？", "STORE TILL",
         [("核对这单的主餐和配料", "q"), ("先把常用托盘拿到手边", "y")]),
    ]),
    ("顾客等了好一会儿", "多单次序和各自缺的东西", [
        ("小票又出了一张，前面一位早就到了。你先顾哪单？", "STORE LIVE PLAY",
         [("把先来那份送出去", "o"), ("先办已经快凑齐的那单", "f")]),
        ("刚备好一单的主餐，下位顾客也点好了。你会先做什么？", "STORE PLATE TILL",
         [("把第一份的配料核齐再送", "q"), ("先看第二份缺什么，免得漏单", "y")]),
        ("柜台又来人，手里的单子快做完了。你先忙哪边？", "STORE TILL",
         [("把已经快好的那份交出去", "q"), ("去前台看新人要点什么", "o")]),
    ]),
    ("手机上先补哪样", "游戏库存风险和采购", [
        ("鸡肉和托盘都快用光，游戏采购暂时只补一项。你先补什么？", "STORE PHONE PLATE",
         [("先把主料补上", "q"), ("先多买托盘，免得餐送不出去", "y")]),
        ("服务间歇能用手机补货。你怎么下单？", "STORE PHONE",
         [("只买这会儿快用完的", "q"), ("多补接下来常用的几样", "y")]),
        ("后厨的蘸料快见底，前台刚收到新订单。你先动哪步？", "STORE PHONE PLATE",
         [("先把缺的蘸料下单", "y"), ("看清这单要什么再补货", "q")]),
    ]),
    ("托盘里差哪件", "游戏内容和小票逐项对应", [
        ("收银屏上有主餐和两小份配料。准备托盘前你先看哪边？", "PLATE TILL",
         [("对一遍屏上每个小图标", "q"), ("先把手里的主餐放进托盘", "f")]),
        ("成品格有好几样，手上的单子还缺一份。你怎么找到该拿的？", "TRAY TILL PLAY",
         [("走到格边，看游戏的名称提示", "p"), ("先读小票，记住要拿的东西", "y")]),
        ("托盘到了前台，柜台那边显示整份金额。你先核对哪项？", "PLATE TILL",
         [("托盘上的配料拿对了没", "p"), ("收银屏现在是不是这单", "q")]),
    ]),
    ("轮到店里没那么挤", "停下来整理后厨或前台", [
        ("客人少了，桌面有点乱。你先做哪件？", "STORE LIVE PLATE",
         [("把常用托盘挪到顺手的位置", "y"), ("腾出一块空台面给下一份餐", "q")]),
        ("收银台附近有东西挡手，后厨也得补货。你先忙哪边？", "STORE TILL PHONE",
         [("把柜台那边收拾顺手", "b"), ("在手机里查缺货", "y")]),
        ("这一班的空档挺短。你更想留给什么？", "STORE PLAY",
         [("看看厨房哪处来回得太多", "b"), ("把下一单常用的东西先收拢", "q")]),
    ]),
    ("钱够一项升级", "设施和菜单往不同方向变", [
        ("攒到了能做一项升级的钱。你先动机器还是菜单？", "STORE LIVE",
         [("升级每天都得用的机器", "g"), ("解锁另一种能卖的餐点", "i")]),
        ("收入到账，库存也没补满。你先把钱放在哪边？", "STORE LIVE PHONE",
         [("留给这几单随时会缺的东西", "y"), ("花在想开的设备升级上", "g")]),
        ("厨房还能改布局，手边还能存钱等新设备。你倾向先干什么？", "STORE",
         [("把常用的几个位置摆顺", "b"), ("为下一项设备多攒一阵", "g")]),
    ]),
    ("要看哪张提示", "收银屏与游戏成品标记", [
        ("小票来了，眼前有收银屏和成品格。你先看哪边？", "STORE TILL TRAY",
         [("看订单，确认整份需要什么", "y"), ("看现成的东西够先上什么", "q")]),
        ("第一份托盘到了柜台，收银屏还开着。你办这单时先看什么？", "TILL PLATE",
         [("在屏幕上确认这一单再结", "q"), ("看看顾客等的是哪份", "o")]),
        ("成品有几样看起来很像。你在游戏里怎么分它们？", "TRAY PLAY",
         [("照着物件高亮的名字挑", "p"), ("按已经记熟的格子位置找", "t")]),
    ]),
    ("班次快告一段落", "收尾、下一轮和余下的物件", [
        ("忙完一串单子才有空歇会儿。你想先留点时间给什么？", "STORE LIVE",
         [("看看自己的店还能怎么布置", "a"), ("确认下一轮还有多少货", "y")]),
        ("有一份托盘能送，另一份差配料。你先办哪份？", "STORE PLATE PLAY",
         [("马上把已经齐的那份送走", "f"), ("先把欠的一样配齐，再一起送", "q")]),
        ("下一波人到之前，刚好能开手机或回前台。你先做什么？", "PHONE TILL STORE",
         [("打开手机看看要补的几项", "y"), ("在柜台把上一轮的单子核清", "q")]),
    ]),
    ("第一次看得见的反馈", "回顾首单和第一视角", [
        ("第一次从后厨端餐走到收银台，你记得哪点？", "STORE PLATE PLAY",
         [("屏幕里真端着一整个托盘", "r"), ("终于把写在单子上的都摆好了", "g")]),
        ("想起最早的几张小票，哪个感觉先回来？", "STORE TILL",
         [("客人已经在前台等着", "o"), ("第一张总算做对了", "k")]),
        ("第一次对着收银屏出餐，你更想练顺什么？", "TILL PLATE",
         [("看清每个小图标要的东西", "p"), ("托盘拿到柜台的那套动作", "t")]),
    ]),
    ("忙到前台来回", "回顾订单速度和当下的画面", [
        ("小票连着出时，什么最让你想再玩一班？", "STORE TILL PLAY",
         [("一单接着一单做好送走", "k"), ("听见店里逐渐忙起来的动静", "a")]),
        ("做过几轮前台后，你最在意的是哪种反馈？", "STORE LIVE TILL",
         [("看客人拿到自己点的东西", "o"), ("看未完成的小票越来越少", "q")]),
        ("玩到厨房一阵忙不过来，你喜欢记住哪一幕？", "STORE PLAY",
         [("赶巧把几样餐配齐了", "f"), ("后来把最卡的地方安顿好了", "y")]),
    ]),
    ("把地方慢慢弄顺", "回顾布局、补货和成品摆放", [
        ("第一次把后厨摆得顺了，什么变化最明显？", "STORE PLATE",
         [("该拿的东西不用来回找", "y"), ("台面留出一块空，看起来清爽", "a")]),
        ("用手机补过货之后，什么最让你愿意提前做？", "STORE PHONE",
         [("要出单的时候手边终于没缺东西", "y"), ("更有把这间店管起来的感觉", "r")]),
        ("手边已经有一格成品时，你多看哪一点？", "TRAY PLATE",
         [("这一轮终于备够了", "g"), ("几个格子整整齐齐的样子", "a")]),
    ]),
    ("最想给人看哪一刻", "回顾店主手感、成品和成长", [
        ("如果给朋友看这家游戏店，你先带他看什么？", "STORE PLATE TILL",
         [("前台一边接单一边结账", "r"), ("后厨一份餐摆到托盘里的过程", "b")]),
        ("玩到店里第一次有新设备或新菜时，什么让你更想开下一班？", "STORE LIVE",
         [("拿新设备试试会不会顺手", "t"), ("看新餐点第一次被客人点到", "i")]),
        ("光是回想早期的店面，你最愿意留哪张画面？", "STORE PLATE PLAY",
         [("刚摆好的一份托盘餐", "a"), ("练过几轮以后可以自己撑起前台", "g")]),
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
            'interpretation_boundary': "只用正式版第一人称厨房、订单、手机采购、库存、托盘、收银、设备和菜单，不从多人标签增加功能，也不写真实刀具、油温、火源或烹饪步骤。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.chicken-fries", "炸鸡主理人", ["steam-4158040"],
    "Steam App 4158040《炸鸡主理人》（Chicken Fries），Turquoise Games 的原生 Windows 单人正式版，2026-02-20 首发，支持简中界面。核中文修补后的默认 Build 23645486（2026-06-09）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("工作就是处理游戏内小票与物件，不要求后段特定升级。",
           "把设备、店内布局、顾客时机、订单确认和班次手感各用不同可答情境。",),
)]
