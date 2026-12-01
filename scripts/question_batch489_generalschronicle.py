"""三国.群英志 Windows 和 macOS 本体专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("GCZ_shop", "Three Kingdoms Heroes Studio 的同 App 商店页",
           "https://store.steampowered.com/app/3693350/?l=schinese",
           "official_store", "十三州、三百余城、名将列传、历史剧本、内政和离线挂机。"),
    source("GCZ_bros", "孙策和周瑜事件原画",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3693350/c19201a8afb8d14df70aeb75e60dba1e16f2d35c/ss_c19201a8afb8d14df70aeb75e60dba1e16f2d35c.1920x1080.jpg?t=1789627073",
           "official_store", "孙策、周瑜结义的同框事件提示和士气反馈。"),
    source("GCZ_lubu", "吕布招降结果原画",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3693350/b18d470abed7d7c12754f5ae2895e966d3043a7f/ss_b18d470abed7d7c12754f5ae2895e966d3043a7f.1920x1080.jpg?t=1789627073",
           "official_store", "吕布专属人物出现与招降结果反馈。"),
    source("GCZ_city", "许昌城原始画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3693350/d3e1cefa6182d978e8ddc81dfa3ba2555223540b/ss_d3e1cefa6182d978e8ddc81dfa3ba2555223540b.1920x1080.jpg?t=1789627073",
           "official_store", "曹操、张辽、民心、收益、在任、外交/返回与俯视城模。"),
    source("GCZ_talent", "张辽招降界面原图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3693350/a2d2def74aee79601259784e3cc12879bc6fb035/ss_a2d2def74aee79601259784e3cc12879bc6fb035.1920x1080.jpg?t=1789627073",
           "official_store", "张辽字文远、雁门马邑、身份、疲劳、坐骑与曹操对话。"),
    source("GCZ_portraits", "双方人物对照界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3693350/b145446f5e5f17006921bafc1c9068e25d52d778/ss_b145446f5e5f17006921bafc1c9068e25d52d778.1920x1080.jpg?t=1789627073",
           "official_store", "夏侯惇、司马懿、赵云和诸葛亮的对照头像与条形读数。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("xuchang", "许昌民心和经营", (
        ("许昌面板刚打开，你先看民心还是收益？",
         "先看民心数值|对照收益目前到哪了", "h y", "GCZ_city"),
        ("许昌在任人数留着空位，你更愿意先做什么？",
         "看现有的人都在忙什么|先去找还没收入名册的人", "y c", "GCZ_city GCZ_shop"),
        ("回到许昌发现收益变了，你先检查哪？",
         "点开城页核对这一项|先看名册里当前的大将", "f r", "GCZ_city"),
    )),
    ("liao", "张辽招降选择", (
        ("张辽的招降页打开了，你会先做什么？",
         "看完他是哪里人再决定|先接着看曹操那段对话", "s r", "GCZ_talent"),
        ("招降页上张辽的疲劳、身份都可看，你先核对什么？",
         "看身份和所在地|看疲劳和当下属性", "s p", "GCZ_talent"),
        ("看到张辽字文远那一页，你是立刻聊招降还是继续读？",
         "先点下去看看对话结果|读完人物栏再接着选", "q c", "GCZ_talent"),
    )),
    ("bonds", "孙策周瑜事件", (
        ("孙策和周瑜出了结义提示，你先往哪看？",
         "读完两人的事件文字|看士气有没有跟着变", "s f", "GCZ_bros"),
        ("结义动画像一张插画，你会停一下吗？",
         "看看两名人物的同框细节|切回游戏看事件后的变化", "a f", "GCZ_bros"),
        ("孙策和周瑜同框结束，你接着想做哪件事？",
         "翻二人的列传|回城继续刚才的经营", "s y", "GCZ_bros GCZ_shop"),
    )),
    ("lubu", "吕布招降反馈", (
        ("吕布入册弹出专属画面，你会留多久？",
         "看完人物画面再回去|确认状态变化就关", "a f", "GCZ_lubu"),
        ("招到吕布后，下一步你更想看什么？",
         "看看类似的稀有武将还差谁|去翻吕布的专属列传", "c s", "GCZ_lubu GCZ_shop"),
        ("吕布的提示刚收起来，今天还有时间，你会去哪？",
         "翻看更多还没遇过的人|回许昌把目前进度收好", "w y", "GCZ_lubu GCZ_city"),
    )),
    ("maptown", "许昌地图阅读", (
        ("许昌的城模夹在山路中，你会先认城形还是找别的城？",
         "近一点看许昌城的屋顶|退回大图找下一个地名", "a w", "GCZ_city GCZ_shop"),
        ("打开城模旁的菜单，你现在只想查一项。",
         "看城市面板的民心|打开外交看看对话入口", "h o", "GCZ_city"),
        ("打开许昌后临时得离开，你会用最后几分钟做什么？",
         "记住城页的收益跟在任人数|把附近地名认清再退出", "y w", "GCZ_city GCZ_shop"),
    )),
    ("pairs", "武将对照页", (
        ("夏侯惇和赵云并在对照页，你先看头像还是看读数？",
         "认清两边是哪位武将|对照两边的状态数值", "r p", "GCZ_portraits"),
        ("诸葛亮和司马懿在两边的副头像栏，你想先看谁的故事？",
         "翻诸葛亮的列传|找司马懿的资料", "s c", "GCZ_portraits GCZ_shop"),
        ("两边都有大头像和小头像，你平时先认哪个？",
         "先认主角的大头像|先看底下那位搭档", "p b", "GCZ_portraits"),
    )),
    ("afk", "离线后的处理", (
        ("回来见到离线增长，你第一件事做什么？",
         "去许昌核对收益涨了多少|打开新进度看看能不能重读一段故事", "f s", "GCZ_shop GCZ_city"),
        ("今天只有碎片时间，你留给什么？",
         "手动打理一下城页|确认离线收益后收工", "y h", "GCZ_shop GCZ_city"),
        ("下线前你要在名册和内政间选一件，你先做哪边？",
         "把在任名册看完|先处理完城里的收益", "c y", "GCZ_shop GCZ_city"),
    )),
    ("scenario", "剧本与列传取舍", (
        ("游戏里能选历史剧本，你今天想看哪种？",
         "沿传统故事走一段|开一个改写过的历史假设", "s i", "GCZ_shop"),
        ("以前只熟诸葛亮，翻到列传时会怎么读？",
         "就从熟悉的隆中故事读起|往外找没听过的人物", "s w", "GCZ_shop"),
        ("今天只有十几分钟，你更想读列传还是走剧本？",
         "看完一位武将的文字|在历史剧本里亲自试一段", "s q", "GCZ_shop"),
    )),
    ("cardart", "入册场面回顾", (
        ("哪张提示你看到一半就知道是谁？",
         "孙策和周瑜并肩那张|吕布出现的那张", "r a", "GCZ_bros GCZ_lubu"),
        ("回想吕布入册，最想再看到哪一瞬？",
         "整张人物图出现的时候|消息提示自己这次招到了人", "a c", "GCZ_lubu"),
        ("角色登场多了以后，你还经常记得什么？",
         "不同角色登场的构图|招完人后列传变得更丰富", "a c", "GCZ_bros GCZ_lubu GCZ_shop"),
    )),
    ("cityrecall", "城市页习惯回顾", (
        ("想到许昌页，你最先想起哪个区域？",
         "左边一列民心收益和在任|右侧山间的许昌城模", "y a", "GCZ_city"),
        ("回想玩到后面，还会常打开许昌哪个字段？",
         "所在势力和大将|民心和当期收益", "r y", "GCZ_city"),
        ("逛三百多城时，哪种收获更让你想记住？",
         "地图上的熟地名真连起来了|看到各城显示的在任武将", "w r", "GCZ_shop GCZ_city"),
    )),
    ("textrecall", "三国人物回顾", (
        ("张辽的招降页让你记住了哪一块？",
         "雁门马邑和文远的身份栏|曹操在对话框里的语气", "c s", "GCZ_talent"),
        ("厂商把长故事写进列传，你通常更记得什么？",
         "读完一段才知道的人物背景|实际入册时的人物图", "s a", "GCZ_shop GCZ_lubu"),
        ("三国人物在屏里各有资料，你更想重温什么？",
         "在列传里看到的陌生经历|孙策周瑜结义的提示", "w s", "GCZ_shop GCZ_bros"),
    )),
    ("pace", "长线玩法回顾", (
        ("玩久以后哪一块最会让你上线复查？",
         "许昌这样的城池数值|之前没读完的列传或剧本", "y s", "GCZ_city GCZ_shop"),
        ("想起某次离线回来，你最开心的是什么？",
         "回来看见进度继续走了|空出时间专心看人和事件", "g s", "GCZ_shop"),
        ("如果明晚只想再玩一点，你会回哪？",
         "沿十三州的大图找新城|整理上次没看完的名册", "w c", "GCZ_shop"),
    )),
]


PACKS = [pack(
    "generalschronicle", "三国.群英志", ["steam-3693350"],
    "Steam Windows、macOS 3693350，Three Kingdoms Heroes Studio 正式本体",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("以同 App 许昌面板、张辽招降画面、孙策周瑜事件与吕布入册为基础；保留官方城池经营、列传与离线成长的已陈列内容，不把相似商店页面的素材当成本作。",),
)]
PACKS[0]['sources'] = SOURCES
