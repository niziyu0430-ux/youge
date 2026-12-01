"""《战地风云：硬仗》终极版 Windows 专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source('BFHL2015_PC', 'EA 终极版 Windows 正式商店页',
           'https://store.steampowered.com/app/1238880/?l=tchinese', 'official_store',
           'Steam 1238880 终极版本体，官方繁中标题，游戏语种、四个扩展包与高级会员。'),
    source('BFHL2015_PLOT', 'Visceral 与 EA 的硬仗发售及人物说明',
           'https://www.ea.com/games/battlefield/news/battlefield-hardline-release-date', 'developer',
           '迈阿密、尼克·门多萨、凯·明·道及警局腐败的虚构主线。'),
    source('BFHL2015_SHOW', 'Visceral 主创故事开发日志',
           'https://www.ea.com/games/battlefield/news/the-unique-story-of-battlefield-hardline', 'developer',
           '将十集串成同一个故事的警匪剧结构、片头与人物表演。'),
    source('BFHL2015_MAN', 'EA 的硬仗 PC 版手册',
           'https://eaassets-a.akamaihd.net/eahelp/manuals/battlefield-hardline-manual_PC_us.pdf', 'official_product',
           '战役分集、案件档案、专家评级进度、存档恢复、车内电台、多人自定义。'),
    source('BFHL2015_EP1', '硬仗 PC 第一集完整实玩',
           'https://www.youtube.com/watch?v=D5Z48u7p2n8', 'gameplay',
           '序章及 Back to School 分集的简报、开场演出和案卷界面。'),
    source('BFHL2015_EP3', '硬仗 PC 第三集完整实玩',
           'https://www.youtube.com/watch?v=KG3xtgiTgzg', 'gameplay',
           'Gator Bait 开头前情回顾、迈阿密沼泽、汽船和游戏里的收集档案。'),
    source('BFHL2015_FULL', '硬仗十集实玩与时间轴',
           'https://www.youtube.com/watch?v=seSEqIzOFTs', 'gameplay',
           '正篇章名、第四集的商场、第十集 Legacy 及末尾演出。'),
    source('BFHL2015_STYLE', 'EA 背叛扩展包发布说明和地图',
           'https://www.ea.com/games/battlefield/news/battlefield-hardline-betrayal-reveal', 'developer',
           '终极版内 Betrayal 的恶魔岛、唐人街、墓园、薄冰与制服外观。'),
    source('BFHL2015_MAP', 'EA 的硬仗背叛扩展地图设计图文',
           'https://www.ea.com/games/battlefield/news/battlefield-hardline-betrayal-maps', 'developer',
           '唐人街霓虹、恶魔岛牢房，以及墓园和薄冰的场景美术。'),
    source('BFHL2015_CREDITS', 'EA 原版硬仗演职员及音乐表',
           'https://battlelog.battlefield.com/bfh/credits/', 'official_product',
           '演员表、保罗·伦纳德-摩根的原声与收录的电台曲目。'),
    source('BFHL2015_AUDIO', 'EA 确认硬仗的主题歌 Karma',
           'https://news.ea.com/press-releases/press-releases-details/2014/EA-Teams-with-KIDinaKORNERInterscope-Records-to-Deliver-Heart-Pounding-Title-Track-for-Battlefield-Hardline/default.aspx', 'developer',
           'Jamie N Commons 演唱的 Karma 是硬仗的主题曲，分集战役由多位剧集演员出演。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('episodes', '根据分集故事的具体起点选择如何进入。', (
        ('选到第一集 Back to School。先读分集简报，还是直接看尼克报到？', '先读简报|直接进这一集', 'q r', 'BFHL2015_MAN BFHL2015_EP1'),
        ('隔几天回来，第三集开始播前情。你会看完回顾，还是跳到沼泽那段？', '看完，找回人物关系|直接接着玩沼泽那段', 's f', 'BFHL2015_EP3'),
        ('序章过了，离下线还有一点时间。地点到迈阿密了，你再开一集吗？', '再开一集，看看新搭档|给这一集留到下次整段玩', 'w h', 'BFHL2015_EP1 BFHL2015_SHOW'),
    )),
    ('file', '在虚构事件的附加故事和本集节奏间分配时间。', (
        ('第一集刚收进一份新案卷。现在翻详情，还是让尼克的故事接着走？', '打开看这件东西说明什么|关掉提示继续这集', 'p q', 'BFHL2015_MAN BFHL2015_EP1'),
        ('汽船那集有几栏档案没亮。先回去补齐，还是直接看第四集？', '回第三集补空栏|顺着剧集看下一集', 'c s', 'BFHL2015_EP3 BFHL2015_MAN BFHL2015_FULL'),
        ('一条游戏线索同时添了案卷和专家分数。此时你先看哪一页？', '看看案卷里多了什么|看看专家评级涨了多少', 'p g', 'BFHL2015_MAN'),
    )),
    ('location', '在本作特定地点选择观察还是跟着情节走。', (
        ('开着汽船进迈阿密沼泽，经过水上小屋时，你会多看一眼吗？', '看看两岸的小屋长什么样|顺着这一集的标记继续', 'w q', 'BFHL2015_EP3'),
        ('第四集到了风暴后的商场。你会留意被遗下的店铺，还是跟上凯？', '看一眼关掉的店铺|接着听凯说什么', 'a o', 'BFHL2015_FULL BFHL2015_PLOT'),
        ('玩过《背叛》的几张图，下次想回唐人街看霓虹，还是去恶魔岛看旧牢房？', '回唐人街看那些招牌|再看恶魔岛的建筑', 'a w', 'BFHL2015_STYLE BFHL2015_MAP'),
    )),
    ('replay', '将游戏时间给节奏、补完或成长。', (
        ('分集页显示上一集还有空白。今晚只有一集的时间，你从哪集开？', '重开上一集补掉漏项|接着看新一集', 'c s', 'BFHL2015_MAN BFHL2015_SHOW'),
        ('重开《Back to School》，你想完整看一遍搭档演出，还是顺手补档案？', '完整看两人怎么搭上话|先把这集的档案填全', 'r c', 'BFHL2015_MAN BFHL2015_EP1'),
        ('专家页离下一级很近，尼克的主线也到了后半。今天你给自己定哪个目标？', '凑到下一档专家等级|先把后半段故事走完', 'g q', 'BFHL2015_MAN BFHL2015_FULL'),
    )),
    ('look', '根据故事与自定义内容选择视觉或收藏目标。', (
        ('分集菜单看得到章节图和专家进度。你会先挑想回看的场景，还是看进度条？', '先点那个记得很清的地点|先看哪一集收得最少', 'a c', 'BFHL2015_MAN'),
        ('在《背叛》改制服时，你会给它配唐人街的亮色，还是压成恶魔岛的暗色？', '试配一套醒目的亮色|留偏旧的暗色', 'i a', 'BFHL2015_STYLE BFHL2015_MAP'),
        ('终极版有黄金战斗包。你更想用里面的自定义物品，还是先留经验加成？', '先换喜欢的装饰|先用有目标的经验加成', 'a g', 'BFHL2015_PC'),
    )),
    ('listen', '在可听到的声音与剧情重点之间作决定。', (
        ('车上电台在放歌，凯又开始说话。你会继续听歌，还是关掉电台听她？', '留着车里的歌|关电台听凯把话说完', 'a s', 'BFHL2015_MAN BFHL2015_CREDITS BFHL2015_EP1'),
        ('看硬仗序章后的片头，你先留意主题歌，还是认一认演员和角色的对应？', '听听 Karma 的调子|看看谁演了尼克和搭档', 'a r', 'BFHL2015_SHOW BFHL2015_AUDIO BFHL2015_CREDITS BFHL2015_EP1'),
        ('第三集前情刚播完，这次重看你更想留意哪一层？', '留意声音怎么接进沼泽|听清尼克和凯讲的上一集', 'a s', 'BFHL2015_EP3'),
    )),
    ('clues', '在游戏收藏信号和已有目标之间决定顺序。', (
        ('屏幕提示附近有条可收集线索。你会停在这一段找它，还是先走完情节？', '停下来补这条游戏线索|先走完眼前情节', 'w q', 'BFHL2015_MAN BFHL2015_EP1'),
        ('一个案卷刚拼完整。先看它补上的故事，还是接着挑下一个案卷？', '先看整份卷宗讲了什么|直接开始补下一本', 's c', 'BFHL2015_MAN'),
        ('专家进度到了一档，你现在想回去看评级条件，还是去下一集顺着玩？', '打开进度页看新目标|继续下一集', 'k h', 'BFHL2015_MAN'),
    )),
    ('nick', '面对故事中的角色动机选择继续关注的线索。', (
        ('尼克刚和凯搭档时，你更想跟着他认人，还是多听凯怎么看新搭档？', '先跟尼克认识警局这群人|多听凯对尼克的反应', 'w o', 'BFHL2015_PLOT BFHL2015_EP1'),
        ('过去信任的人翻了脸。接着玩的动力是看尼克选什么，还是把之前漏掉的伏笔找回来？', '跟着尼克看他会怎么选|让先前的线索对得起来', 'r p', 'BFHL2015_SHOW BFHL2015_FULL'),
        ('第十集播完后再回选集页，你会重开结尾，还是回第一集看尼克当初的样子？', '再看 Legacy 的收尾|回第一集看他刚报到', 's r', 'BFHL2015_EP1 BFHL2015_FULL'),
    )),
    ('remember', '回想故事中最有辨识度的场景。', (
        ('回想汽船那一集，先浮现的是沼泽的水声，还是两个人一路说的话？', '水上的声音和景色|尼克和凯的来回对话', 'a o', 'BFHL2015_EP3'),
        ('说到第四集，你先记起停业商场的样子，还是那一集让故事拐了个弯？', '风暴后空下来的商场|这一集把主线推了过去', 'a s', 'BFHL2015_FULL BFHL2015_SHOW'),
        ('想起《背叛》的地图，留在脑中的是霓虹街景，还是薄冰那张的冷色？', '唐人街的灯光|薄冰的冷色画面', 'a w', 'BFHL2015_MAP'),
    )),
    ('finish', '回想收集档案或分集进度给了什么满足感。', (
        ('补上一卷看懂了配角的事，你高兴的是终于说得通，还是整本档案收齐了？', '知道配角为什么那样做|看到一页没有空缺', 's c', 'BFHL2015_MAN BFHL2015_EP1'),
        ('回到十集的选择页，最舍不得删的是完整剧集记忆，还是专家进度？', '那十集串成的一个故事|次次开档累出来的进度', 's g', 'BFHL2015_SHOW BFHL2015_MAN'),
        ('专家升档时，你记得更清的是自己怎样一点点攒到，还是终于打到下一档的提示？', '几集下来一点点攒起来|最终跳到下一档那一刻', 'g f', 'BFHL2015_MAN'),
    )),
    ('people', '回想主要人物及表演给自己留下的东西。', (
        ('尼克和凯头回搭档，你记得较多的是尼克刚来的不熟练，还是凯对新人的态度？', '尼克初来时的样子|凯对新来的人的反应', 'r o', 'BFHL2015_PLOT BFHL2015_EP1'),
        ('知道警局里的关系会反转后，回想前几集，最有意思的是哪一点？', '表现不同的人其实藏着别的打算|之前几句不起眼的话能接起来', 'r p', 'BFHL2015_PLOT BFHL2015_SHOW BFHL2015_FULL'),
        ('看完十集，你更愿意和玩过的朋友聊凯与尼克，还是一起认那些熟面孔？', '聊凯和尼克各自怎么变了|聊哪些演员在别的剧里也见过', 's o', 'BFHL2015_SHOW BFHL2015_CREDITS'),
    )),
    ('after', '用听觉、分集和室内外画面描述这一次的记忆。', (
        ('隔了几天再回来，你记得前情回顾好用，还是记得主题歌一响就进了戏？', '前情帮我接回那条故事线|Karma 一响就有剧里的味道', 'q a', 'BFHL2015_EP3 BFHL2015_AUDIO'),
        ('想给朋友讲硬仗，你更想提十集怎样接成一部剧，还是介绍游戏里的迈阿密？', '聊十集怎么接成一个故事|聊城市一路换到水上和沼泽', 's w', 'BFHL2015_SHOW BFHL2015_PLOT BFHL2015_EP3'),
        ('打完最终集，你记得最牢的是尼克最后得到什么，还是回看时人物前后的变化？', 'Legacy 给尼克的收尾|开头与结尾重看发现的变化', 'r p', 'BFHL2015_FULL BFHL2015_SHOW'),
    )),
]


PACKS = [pack(
    'hardlineultimatepc', '战地风云：硬仗 终极版', ['steam-1238880'],
    'EA 及 Visceral 的 2015 年 Windows《战地风云：硬仗》本体加终极版已发行内容。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('玩家通称保留“硬仗”，官方繁中使用“戰地風雲：Hardline”。',
           '各题位均有可替换的单人战役经历，线上地图及装饰为可选情境。'))]
PACKS[0]['sources'] = SOURCES
