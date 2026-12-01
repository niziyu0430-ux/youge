"""《失眠的羊与孤独的狼》Steam Windows 正篇专属题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("SHEEPM_STORE", "Steam Windows 正篇简中人物与发行信息",
           "https://store.steampowered.com/app/2947970/The_Restless_Sheep_and_The_Lone_Wolf_A_Tale_of_Cutthroat_Lovers/?l=schinese",
           "official_store", "旅馆员工、蓟、两名警员、歌舞伎町、李剑荣、云石谷、两种姓名"),
    source("SHEEPM_PUB", "Shiravune 正篇产品信息",
           "https://shiravune.com/archives/6546",
           "official_product", "Steam PC 正篇、实际普通开头、简体繁体、日语配音"),
    source("SHEEPM_ROUTE", "Steam 中文玩家的同版正篇线路结构",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3383320259&l=tchinese",
           "firsthand_gameplay", "一条共通线与三条分支、可选章节结果。只用分支存在与体验"),
    source("SHEEPM_LOOK", "正篇本体实玩观感和鉴赏页",
           "https://store.steampowered.com/app/2947970/_/?l=schinese",
           "firsthand_gameplay", "全身立绘鉴赏、普通场景美术、配音与阅读节奏"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("hotel", "歌舞伎町旅馆的正篇开头", (
        ("开篇的歌舞伎町旅馆里，“我”住店做清洁。你最想先弄清什么？",
         "这份工作怎样安排他的日常|他为何夜夜没法合眼", "r p", "SHEEPM_STORE SHEEPM_PUB"),
        ("第一次读到他住在旅馆外围，你先留意什么？",
         "常与他打交道的老板是谁|房间和街上看起来有哪些差别", "o a", "SHEEPM_STORE"),
        ("故事开头同一个人有两种名字。你怎么读？",
         "先把村木武生和曾黑星对起来|顺着第一人称读，等两种身份慢慢显出来", "p s", "SHEEPM_STORE SHEEPM_PUB"),
    )),
    ("azami", "蓟在最初旅馆及正篇失眠线", (
        ("蓟来了以后，“我”头一次能安睡。你会在哪儿停一下？",
         "在他发现能睡着的那一刻|在蓟对他表现出不同态度的地方", "s o", "SHEEPM_STORE SHEEPM_PUB"),
        ("蓟在旅馆出现时看起来很随性。你先留意什么？",
         "她说话时藏着什么|主人公为什么对这个新来的人上心", "p r", "SHEEPM_STORE"),
        ("两个人见面后，本来平常的旅馆生活有了变化。你想先读哪层？",
         "蓟如何改变他的日常|他刚准备信任蓟时是什么态度", "s r", "SHEEPM_STORE SHEEPM_PUB"),
    )),
    ("names", "角色称呼和叙事线索", (
        ("听见有人叫“我”曾黑星，资料里又有村木武生。你先做什么？",
         "记下同一个人的两种称呼|继续读，看看谁会用不同名字叫他", "p o", "SHEEPM_STORE"),
        ("东仪卫和海江田先后出场，你的阅读重心会放在哪？",
         "先认清他们之间的关系|跟着“我”看他怎样应对熟人", "p r", "SHEEPM_STORE"),
        ("李剑荣外表只是店里的司机，云石谷却和他很熟。你先追哪条线？",
         "想知道两人过去怎么认识|先看他们今天在歌舞伎町怎么交往", "p o", "SHEEPM_STORE"),
    )),
    ("lines", "可选线路与先后", (
        ("共通线出现分支了。你第一次怎么选？",
         "按自己更理解的人物作答|选最想弄明白会发生什么的一边", "r w", "SHEEPM_ROUTE"),
        ("读过一个结局，要回到共通线的选择。你怎么安排？",
         "接着查同一路线有没有没见过的结果|试试另一条路线从哪里开始改变", "c i", "SHEEPM_ROUTE"),
        ("前后两次读分支时，一处选择以前已经试过。你现在怎么选？",
         "保留已经觉得合适的选择|换个方向，看看谁的故事能多读一些", "r w", "SHEEPM_ROUTE"),
    )),
    ("people", "从仁礼、纱雪和美玲的视线读城", (
        ("仁礼春彦常在歌舞伎町出现。你想先知道哪件事？",
         "他到这条街来找什么|街上的人听见他名字有什么反应", "p o", "SHEEPM_STORE"),
        ("鹈饲纱雪在当地警局，和仁礼的处境又不同。你怎么读两边？",
         "先弄清他们各自出现在什么地方|先注意哪一个说话更有自己的立场", "p r", "SHEEPM_STORE"),
        ("读到别所美玲既认识蓟也认识“我”。你更想看什么？",
         "她们两人怎么从认识变得熟悉|她给同一件事带来了什么新看法", "o s", "SHEEPM_STORE"),
    )),
    ("street", "真实舞台和城市氛围", (
        ("从旅馆读到歌舞伎町的街上，你先留意哪一处？",
         "街景的光线、颜色和人物剪影|路上出现的人彼此认不认识", "a o", "SHEEPM_STORE SHEEPM_PUB SHEEPM_LOOK"),
        ("看到云石谷在歌舞伎町一直开着店，你更想先读什么？",
         "店留下来的缘由|这店在街坊眼里是个什么地方", "s w", "SHEEPM_STORE"),
        ("主人公在旅馆的第一人称叙述读过了。你还想看什么？",
         "熟悉场景换个对话时是什么气氛|跟着故事去另一处街景", "a w", "SHEEPM_STORE SHEEPM_LOOK"),
    )),
    ("gallery", "本体鉴赏与普通展示", (
        ("进鉴赏页看到可回看的全身立绘。你会先点谁？",
         "选蓟，看第一次读时没留意的画面|选一个平时只顾听对白的配角", "a w", "SHEEPM_LOOK SHEEPM_STORE"),
        ("读过一条线后，今晚只想再看几分钟。你会怎么用游戏？",
         "打开鉴赏看几张普通场景图|接着读一段之前没读到的支线内容", "a c", "SHEEPM_LOOK SHEEPM_ROUTE"),
        ("在鉴赏里看见熟悉的人物，你最愿意多看哪类细节？",
         "看衣服和剪影的搭配|把立绘和平时说话的印象对一下", "a r", "SHEEPM_LOOK SHEEPM_STORE"),
    )),
    ("voice", "保证非露骨的真实配音与字面细节", (
        ("蓟一句话先读懂了，日语配音还没说完。你怎么办？",
         "等声线落下去，再接下一句|跟着简中字继续读关系的变化", "f s", "SHEEPM_PUB SHEEPM_STORE"),
        ("在对话里听到和原来印象不一样的语气，你会怎么读？",
         "放慢一点，听完整句|看下一段谁会接这个话题", "f o", "SHEEPM_PUB SHEEPM_STORE"),
        ("对白在一段较长的旁白后回来。你想把注意力放在哪？",
         "在叙述里找前后能接起来的词|听人物回到对白时是什么气氛", "p a", "SHEEPM_PUB SHEEPM_LOOK"),
    )),
    ("quietmemo", "回顾失眠与两人对话", (
        ("回想正篇，你最先想起哪一幕？",
         "旅馆里“我”一直睡不着|蓟在身边以后，房间忽然安静下来", "s o", "SHEEPM_STORE SHEEPM_PUB"),
        ("复述主人公的变化，你更愿意先讲什么？",
         "两种名字怎样让人看懂他的处境|与蓟相遇后，为什么他开始想留住一种日常", "p s", "SHEEPM_STORE SHEEPM_PUB"),
        ("想起失眠诉说这条线，你更关心哪件事？",
         "“我”遇到蓟之后怎样重新看自己的生活|故事里的两人怎样从陌生到熟悉", "r o", "SHEEPM_STORE SHEEPM_PUB"),
    )),
    ("castmemo", "回忆人物关系", (
        ("讲起这作除了主角之外的人，你会先提谁？",
         "东仪卫，说话不多却牵着很多关系|李剑荣，看似普通却有一段过去", "r s", "SHEEPM_STORE"),
        ("正篇里最想再回顾一组关系，你会找哪边？",
         "美玲和蓟的来往|云石谷和李剑荣的旧事", "o s", "SHEEPM_STORE"),
        ("哪一条人物线让你回想街上不只是旅馆？",
         "以不同身份出现的两位警察|在同一家店做事的两个人", "p o", "SHEEPM_STORE"),
    )),
    ("branchmemo", "回忆实际分支及选择", (
        ("走完两条分支后，你最愿意聊什么？",
         "当时为什么从同一处做了不同选择|换了分支后哪位人物对我有新印象", "i o", "SHEEPM_ROUTE SHEEPM_STORE"),
        ("要保留一个分支的记忆，你会留下什么？",
         "看不同结局时多出来的一点故事|一个选择让自己明白主角在乎什么", "c r", "SHEEPM_ROUTE"),
        ("想再开一回正篇的理由，会是哪一个？",
         "补没看过的一条普通路线|再读一次最触动的一段人物对白", "c s", "SHEEPM_ROUTE SHEEPM_PUB"),
    )),
    ("nightmemo", "夜景、小说文本和配音", (
        ("说起这款的歌舞伎町，你最记得哪点？",
         "夜色从画面里压到旅馆门外|第一人称的话一下把人带进街里", "a s", "SHEEPM_PUB SHEEPM_LOOK"),
        ("合上正篇后，你最想留取哪种印象？",
         "主角和蓟说话时的声音|普通场景里人物的造型和色彩", "o a", "SHEEPM_PUB SHEEPM_LOOK SHEEPM_STORE"),
        ("如果只重温一小段，你从哪儿开始？",
         "回到旅馆的开头，听一段对白|去路线有变化处，看看故事怎样拐弯", "s p", "SHEEPM_PUB SHEEPM_ROUTE"),
    )),
]


PACKS = [pack(
    "restlesssheeplonewolfmainsteam", "失眠的羊与孤独的狼", ["steam-2947970"],
    "CLOCKUP / Shiravune 2024 年 Steam 中文正篇。独立外传另设题包。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("只使用正篇普通文本、歌舞伎町场景、人物、真实分支、普通鉴赏与语言设置。结构来自 PC 正篇同 App 实玩。",),
)]
PACKS[0]['sources'] = SOURCES
