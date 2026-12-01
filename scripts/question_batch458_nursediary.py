"""《我和她（护士）的研修日志》Steam Windows 独立视觉小说题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("NRDIARY_STORE", "iMel 简中 Windows 本体",
           "https://store.steampowered.com/app/2243920/?l=schinese",
           "official_store", "儿时理想、第一天实习、与护士赤木澪重逢、前辈指导、楼梯转折、病房对话、大学医院、E-mote"),
    source("NRDIARY_IMEL", "iMel 原作产品与 PC 发行信息",
           "https://imel.co.jp/en/bonus_en/",
           "official_product", "日文和官方英语标题对应同一 App，原画、故事、FHD 画面和角色动画"),
    source("NRDIARY_STAIR", "厂商简中实机：楼梯口普通对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2243920/ss_55c150989d64ee82a891d9fdf5583ec343eb6fdc.1920x1080.jpg",
           "official_product", "楼梯靠墙扶手、澪提起两人的小学旧识、粉色文本框、Auto、Skip、Menu"),
    source("NRDIARY_WARD", "厂商简中实机：病房普通对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2243920/ss_c126808447353da0ca9c31d0e8f750d7b763c339.1920x1080.jpg",
           "official_product", "澪在病床前问候，文本框和 Auto、Skip、Menu 的实机显示；床旁用品和窗光"),
    source("NRDIARY_FIRST", "Windows 发行后读者对开场与人物的记录",
           "https://steamcommunity.com/app/2243920/reviews/?browsefilter=toprated&l=schinese",
           "firsthand_gameplay", "天城大学医院、白泽卓也、角山大志和佐佐木早藤、重逢认人、正篇为线性阅读"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("arrival", "实习第一天的已有上下文", (
        ("卓也第一次到天城大学医院，你先想弄明白什么？",
         "他为什么一直想当医生|他和一起来实习的同伴怎么相处", "r o", "NRDIARY_STORE NRDIARY_FIRST"),
        ("读到卓也正式开始实习，三人到了医院门口。你先留意谁？",
         "看看卓也对第一天有什么期待|听听同行的人怎么聊眼前这地方", "r o", "NRDIARY_STORE NRDIARY_FIRST"),
        ("开头提到儿时想成为医生，你会怎样接着读？",
         "先追这句理想后来有没有变化|把注意力放到第一天会碰见谁", "s o", "NRDIARY_STORE NRDIARY_FIRST"),
    )),
    ("recognition", "正式开场的重逢和人物言行", (
        ("澪先认出了卓也。你会停一下看什么？",
         "她是从哪句话把旧识点明的|卓也什么时候认出她的表情", "p a", "NRDIARY_STORE NRDIARY_FIRST"),
        ("走到久别重逢这段，你会多留意哪一边？",
         "听出澪说话里还有没有以前的熟悉感|看卓也如何从当下想起旧事", "o s", "NRDIARY_STORE NRDIARY_FIRST"),
        ("澪提起从小学就认识卓也。你怎么接着读？",
         "先把这句和刚见面的迟疑对起来|跟下去，看他们工作时怎样说话", "p q", "NRDIARY_STAIR NRDIARY_STORE NRDIARY_FIRST"),
    )),
    ("workplace", "不同身份下的同一角色", (
        ("澪一面是旧朋友，一面要带卓也实习。读这段你先看哪边？",
         "看两人工作时怎么相处|等他们再谈起以前认识的事", "o s", "NRDIARY_STORE NRDIARY_FIRST"),
        ("澪以医院前辈的身份跟卓也说话。你会留意什么？",
         "她在工作中表现出来的做事劲头|两个人从生疏慢慢找回熟悉感", "r o", "NRDIARY_STORE NRDIARY_FIRST"),
        ("同事问他们是什么关系时，两人只说高中同学。你更想读哪一面？",
         "他们为什么先保留一部分往事|之后什么时候重新聊得自然", "p o", "NRDIARY_FIRST NRDIARY_STORE"),
    )),
    ("stairs", "楼梯画面、事件与后续", (
        ("楼梯那段改变了卓也接下来的安排。你会在哪儿放慢？",
         "在转折一出时停一下，把前后想明白|等他到了病房，再细看澪的反应", "p o", "NRDIARY_STORE NRDIARY_STAIR NRDIARY_WARD"),
        ("看到实习停下、卓也要住院，你更想先知道什么？",
         "澪为什么把事情怪到自己头上|他怎样面对计划一下中断", "o r", "NRDIARY_STORE"),
        ("如果从楼梯这幕开始重读，你先看什么？",
         "看看意外前后同一个人说话的变化|看画面从台阶切到病房时的感觉", "s a", "NRDIARY_STORE NRDIARY_STAIR NRDIARY_WARD"),
    )),
    ("ward", "病房中具体的一句对话以及处理速度", (
        ("澪到病房问起卓也，神情比工作时沉重。你想怎么读？",
         "停下来听完她这句话再点|跟着两人的对话读到她放松些", "o s", "NRDIARY_STORE NRDIARY_WARD"),
        ("卓也在病房说，见到澪来照看他会高兴。你更想看什么？",
         "她听见这句话后的反应|他怎样让气氛没那么难受", "o r", "NRDIARY_STORE NRDIARY_WARD"),
        ("护士前辈来到熟人住的病房，这次你读到哪儿会多停？",
         "在澪一句普通问候处|在两人关系从工作转回私下以后", "o s", "NRDIARY_STORE NRDIARY_WARD"),
    )),
    ("pace", "已核实的手动、自动、跳过", (
        ("澪在病房说着话，右侧能点 Auto。你怎么读这段？",
         "打开自动，让对白自己往下走|继续一句句点，留意她的表情", "h a", "NRDIARY_WARD NRDIARY_STORE"),
        ("重读楼梯口那段时，前面已经看过。你会怎么用界面？",
         "先用 Skip 过掉熟悉的一段|从旧话题开始照自己的速度读", "y s", "NRDIARY_STAIR"),
        ("打算专心听澪这几句对白，你怎么设置？",
         "把速度交给 Auto，专心听|关掉 Auto，等听完一句再点", "h f", "NRDIARY_STAIR NRDIARY_WARD NRDIARY_STORE"),
    )),
    ("artwork", "文本框、背景、动画与配音的实际对照", (
        ("粉色文本框下还能看见病床和窗光。你最想先看哪边？",
         "停下来看看病房怎么布置|看澪说下一句时的脸", "a f", "NRDIARY_WARD NRDIARY_STORE"),
        ("楼梯口一开始只是普通对白。你会留意哪种细节？",
         "看动态立绘怎样跟着话变|听配音在玩笑和认真间怎么换", "a o", "NRDIARY_STAIR NRDIARY_STORE NRDIARY_IMEL"),
        ("从楼梯读到病房，你会借什么认出气氛变了？",
         "换了背景时画面的变化|澪平时和这时说话的差别", "a o", "NRDIARY_STAIR NRDIARY_WARD NRDIARY_STORE"),
    )),
    ("shortread", "围绕真实剧情段的阅读取舍", (
        ("只有一小段空闲，你打算重读哪里？",
         "进医院后两人刚认出来的地方|楼梯转折之后的那段病房对话", "w s", "NRDIARY_STORE NRDIARY_FIRST NRDIARY_WARD"),
        ("实习日常和病房剧情都读过一次了。你这次想从哪再看？",
         "从实习重逢接着看相处变化|直接找最想重温的一段普通对白", "s h", "NRDIARY_STORE NRDIARY_STAIR NRDIARY_WARD"),
        ("读到熟悉的医院背景，今天要收尾了。你想留下哪件事？",
         "多读两句，把这段关系说清|在这里停一下，下次从感兴趣的段接着读", "s y", "NRDIARY_STORE NRDIARY_WARD"),
    )),
    ("rolesremember", "回想先后身份变化", (
        ("回想赤木澪，你最记得她的哪一面？",
         "带实习生时认真干活的样子|认出小时候玩伴时一下熟络的样子", "r o", "NRDIARY_STORE NRDIARY_FIRST"),
        ("讲起卓也，你先提哪一段？",
         "带着儿时目标到医院报到|变成病人后同澪重新说上话", "r s", "NRDIARY_STORE NRDIARY_WARD"),
        ("这次重逢里，哪点更容易留下来？",
         "曾是同学的人现在成了前辈|分开几年后还能接回从前的话题", "r o", "NRDIARY_STORE NRDIARY_STAIR"),
    )),
    ("turnremember", "复述转折但不复刻实际医疗或伤害动作", (
        ("再想起楼梯那段，你更关心后来发生的哪一件事？",
         "卓也的实习计划如何被打断|澪到病房后怎么处理自责", "q o", "NRDIARY_STORE NRDIARY_WARD"),
        ("和别人说这本短篇怎么转了气氛，你会先提什么？",
         "环境从上班走廊换到病房|同事间的语气换成旧朋友间的语气", "a s", "NRDIARY_STORE NRDIARY_STAIR NRDIARY_WARD"),
        ("病房段落回想起来，你先记住哪类细节？",
         "澪先小心问候的样子|卓也想把她从自责里带开的说法", "o r", "NRDIARY_STORE NRDIARY_WARD"),
    )),
    ("soundremember", "回想 E-mote 动态与实机朗读", (
        ("关掉游戏后你最可能记住哪个表现？",
         "E-mote 让一个停顿显在澪脸上|她那句普通问候的语气", "a f", "NRDIARY_STORE NRDIARY_IMEL NRDIARY_WARD"),
        ("想起粉色文本框旁的几个按钮，你最满意什么？",
         "让自动播放陪自己把一段读完|自己翻一句，能在表情变化处停住", "h f", "NRDIARY_STAIR NRDIARY_WARD"),
        ("推荐这款的表现给朋友，你先说什么？",
         "讲画面里脸和小动作怎么动|讲病房里一句话为什么值得听完", "a s", "NRDIARY_STORE NRDIARY_IMEL NRDIARY_WARD"),
    )),
    ("endingremember", "线性故事读完后记住的部分", (
        ("读完卓也和澪这条故事，你最想再回看哪里？",
         "重新认识时两人还不自然的几句|病房里慢慢恢复熟悉的那段", "p s", "NRDIARY_STORE NRDIARY_FIRST NRDIARY_WARD"),
        ("哪件事让你觉得这段实习日子有意思？",
         "一份从小想做的工作真开始了|多年没见的人又出现在身边", "r o", "NRDIARY_STORE NRDIARY_FIRST"),
        ("用一个画面概括你读这本的感觉，你会选哪个？",
         "医院里两人认出彼此|病房里一段不赶时间的问候", "s h", "NRDIARY_STORE NRDIARY_FIRST NRDIARY_WARD"),
    )),
]


PACKS = [pack(
    "nursediarysteam", "我和她（护士）的研修日志", ["steam-2243920"],
    "iMel 2023-02-01 发行的中文 Windows PC 本体。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("线性正篇。所有行动题问实际播放操作、怎样安排阅读、先看哪些已有的叙事线索，不虚构可选剧情、医学操作或额外内容。",),
)]
PACKS[0]['sources'] = SOURCES
