from question_authoring import SIGNALS, pack


PREFIX = "DRGACAD"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("CN", "简体中文正式商品", "https://store.steampowered.com/app/1074190/Dragon_Spirits/?l=schinese", "official_store", "原生 Windows、梦境和课业设定、故事收集和地图。", "商店页面有系列合辑，所用作品仅初代。"),
    reference("SPC", "蒸汽平台正式本体条目", "https://store.steamchina.com/app/1074190/_/", "official_store", "原生中文商品，本体名、龙魂插画、校园与支线。", "不是独立序章。"),
    reference("EN", "Steam 英文本体", "https://store.steampowered.com/app/1074190/Dragon_Spirits/", "official_store", "龙魂可换的四技能、绘画、群岛和支线体系。", "只用编队与游戏界面。"),
    reference("BUILD", "SteamDB 公开 Windows 分支", "https://steamdb.info/app/1074190/depots/", "community_reference", "正式 build 19378753。", "Steam 分发镜像，不作为机制来源。"),
    reference("RELEASE", "FHNBHJ 的本体发行公告", "https://store.steampowered.com/news/posts/?enddate=1682414883&feed=steam_community_announcements", "official_documentation", "日程可选上课或校外、四圣龙、契约与群岛。", "仅采用 Dragon Spirits Available Now! 公告。"),
    reference("NEWS", "官方本体 Steam 更新", "https://steamcommunity.com/app/1074190/allnews/", "official_documentation", "2 月及 6 月 2024 更新，许愿海滩到可选岛屿、宿舍对白、雷达属性图、临近期中教室。", "不采用其他 App 发布和后续作品内容。"),
    reference("ACH", "Steam 本体官方成就文本", "https://steamcommunity.com/achievements/1074190", "official_documentation", "钨钢龙、鸦龙、四只编队、碎晶、秘密基地、期中期末和契约数。", "只用本体目标与剧情标签，不把成就设为门槛。"),
    reference("GUIDE", "Steam 2023 年龙魂全收集实玩", "https://steamcommunity.com/sharedfiles/filedetails/?id=2972559740", "firsthand_gameplay", "小星龙、学院周次、吕老师作业、巨木林、树屋、双龙城图书馆、登龙飞行塔、加护与龙魂图鉴。", "仅取有明示的场景和菜单，不用推荐招式搭配。"),
    reference("EXAM", "Steam 本体剧情、收集和考试实玩", "https://steamcommunity.com/sharedfiles/filedetails/?id=3750919057", "firsthand_gameplay", "期中和期末、谭欣雅、魏央、许愿沙滩回忆、构想殿安德斯、慧心塔吉拉、无名温室涅迦及衣雪森林。", "只用可能经过的地点及真正公开的游戏内菜单。"),
    reference("START", "Eythen 本体首小时的初始龙实玩", "https://steamcommunity.com/sharedfiles/filedetails/?id=2967154674", "firsthand_gameplay", "开头可选初始龙，后续可换技能。", "作者标明只玩首小时，仅用初始选择。"),
]


SLOTS = [
    ("这周去不去上课", "用自选周次、课业和校外的真实活动体现取舍。", [
        ("新一周到了，吕老师要上课。你更想把这次机会放在哪儿？", "RELEASE GUIDE",
         [("去听课，想知道这周讲哪种龙魂", "s"), ("先去岛上逛，看看能契约谁", "w")]),
        ("作业本已经拿到了，图上还有没去过的地方。你现在先做什么？", "GUIDE RELEASE",
         [("做作业，回教室找吕老师问两句", "t"), ("先出学院，去还没看过的地方", "w")]),
        ("期中复习那周，还能整理龙魂。你先留时间给哪边？", "NEWS EXAM GUIDE",
         [("翻过一遍自己的龙魂编队", "y"), ("回课堂，跟着老师讲的内容复习", "q")]),
    ]),
    ("最先相处的龙魂", "比较初见外形、熟悉龙与一开始就试不同搭配。", [
        ("选第一只龙魂时看到了小星龙和别的选择。你先按什么挑？", "START GUIDE SPC",
         [("按第一眼喜欢的造型选", "a"), ("先看技能，想想哪只自己更容易上手", "t")]),
        ("鸦龙刚签上契约，队里还有自己的初始龙。你先练谁？", "ACH GUIDE",
         [("把鸦龙放进编队，看看新伙伴", "i"), ("继续带初始龙，想看看它后面怎么成长", "g")]),
        ("龙魂终于凑够四只了。你还会马上换进新签的那只吗？", "ACH EN GUIDE",
         [("换一位进去，试试新组合", "b"), ("按现在的四只继续练一阵", "g")]),
    ]),
    ("从校园去哪里", "通过早期路径和看世界的时间安排区分探索与推进。", [
        ("离开树屋前还有点时间。你先看看巨木林，还是回学院？", "GUIDE RELEASE",
         [("去巨木林，把没看完的路走一段", "w"), ("回教室，接着看本周的故事", "s")]),
        ("登龙飞行塔能去双龙城了，学院里还有龙魂没签。你先去哪？", "GUIDE SPC",
         [("飞去双龙城，逛逛新地图", "w"), ("留在学院，找一只先前漏掉的龙魂", "c")]),
        ("双龙城里还没看图书馆，也能去南边的街区。你先看哪处？", "GUIDE SPC",
         [("去图书馆，先看看在那里会遇到谁", "s"), ("去南边走一圈，找新地点和支线", "w")]),
    ]),
    ("给龙魂配四格技能", "在游戏内选择改配、查表和留用自己熟悉的方式。", [
        ("这只已经会五个技能，队伍栏只能带四个。你会怎么换？", "EN GUIDE",
         [("把新技能换进去试一下", "i"), ("先保留顺手的四个，练到更熟", "t")]),
        ("新加护已经拿到，队里两只龙魂都能用。你先给谁？", "GUIDE EN",
         [("给刚入队的，看看搭配能不能玩起来", "b"), ("给一路带来的老伙伴，继续培养它", "g")]),
        ("都调整完了，你还能看龙魂的属性图。你先做哪一步？", "NEWS EN GUIDE",
         [("比较属性图，看看自己更喜欢哪套", "f"), ("按自己想好的组合出发，边玩边改", "i")]),
    ]),
    ("主线和支线怎么排", "使用具体支线、新增地图和既有学院选项。", [
        ("支线栏刚多了一个学院任务，宿舍里也能继续剧情。你先开哪个？", "NEWS GUIDE EXAM",
         [("先看看学院支线还缺什么条件", "q"), ("回宿舍，把同学的下一段故事接上", "s")]),
        ("许愿海滩旁的小船可以去支线岛屿了。你要现在过去吗？", "NEWS EXAM",
         [("趁现在坐船，看看那边的新龙魂", "c"), ("留在这边，先做已经接下的事", "q")]),
        ("在巨木林碰到通往另一片区域的路。这周原本要回学院，你会绕过去吗？", "GUIDE RELEASE",
         [("继续走一段，看看有没有漏掉的龙魂", "w"), ("先按周次走回学院", "y")]),
    ]),
    ("翻图鉴还是赶进度", "在查看图鉴、调整加护与继续签约之间作取舍。", [
        ("补上巨木林那只之后，图鉴还空了一格。你先做什么？", "GUIDE SPC",
         [("留在附近找没签过的那只", "c"), ("先过主线，等后来再专程补", "q")]),
        ("翻到加护图鉴，刚开的龙魂图鉴条目也没细看。你先读哪边？", "GUIDE EN",
         [("看加护有什么特点，想给队伍换一套", "b"), ("看新龙魂的插图和介绍", "a")]),
        ("已有四只可用，学校里还能再遇见别的龙魂。你今天先做什么？", "ACH GUIDE",
         [("多契约一只，回头再慢慢研究", "c"), ("先把队里这几只练顺", "g")]),
    ]),
    ("和同学留多久", "用了解角色、清计划与发现支线选择。", [
        ("谭欣雅在双龙城图书馆。你刚到那里，要见同学还是先去逛城？", "GUIDE",
         [("去找欣雅，想听她这周的话", "o"), ("先逛新地图，晚些再见面", "w")]),
        ("秘密基地快到下个剧情了。这周还有野外探索的机会，你先去哪？", "ACH GUIDE RELEASE",
         [("回基地，想看看大家的下一次商量", "o"), ("先在野外走一段，继续找龙魂", "c")]),
        ("课上吕老师提问，轮到玩家能应答。你怎么跟这节课？", "GUIDE RELEASE",
         [("积极答一回，看看老师会怎么接", "o"), ("把这节课听完，留心哪条信息好用", "p")]),
    ]),
    ("同一页筹备哪件事", "用考试、课程日程和在地图上做准备选择。", [
        ("期末还有魏央和谭欣雅那两段。你想提前准备哪类事？", "EXAM EN",
         [("先看看会用的龙魂配得顺不顺", "b"), ("先把一路的角色对话接着看", "s")]),
        ("第一次来到操场，能用初始龙练一会儿。你现在想怎么做？", "GUIDE START",
         [("留下来练几轮，熟悉出手节奏", "t"), ("先去逛校园，认识班级和新地方", "w")]),
        ("构想殿圣龙支线已经接上，学校也还有没完成的事。你先做哪个？", "EXAM RELEASE ACH",
         [("继续追安德斯，想把这份契约签完", "c"), ("先把学院那边的事情收好", "q")]),
    ]),
    ("从案头到学院", "区分学校题材、梦境故事和人物感情的回忆。", [
        ("开头两个人做的游戏出现在梦里。回想起来，你更记得哪一层？", "CN SPC",
         [("一起做纸上游戏的两个人", "o"), ("走进去才发现梦里就是那个世界", "s")]),
        ("第一次骑钨钢龙去龙魂学院，哪个画面你还记得？", "ACH SPC",
         [("终于飞向新校址的过程", "w"), ("第一次看清大龙和学院的样子", "a")]),
        ("回想秘密基地出现那段，你更想再看什么？", "ACH GUIDE",
         [("同学们聚在一起说话的氛围", "o"), ("让故事拐向下一段的那个决定", "s")]),
    ]),
    ("记得哪一只", "从契约故事、专属外观和使用变化中选择。", [
        ("回顾最早签的几只龙魂，哪种最容易留在记忆里？", "GUIDE START ACH",
         [("第一次带出校门、很久没换的那一只", "r"), ("签约时想不到、后来恰好遇见的那一只", "c")]),
        ("想到初次签鸦龙，你更喜欢这段的哪部分？", "ACH GUIDE",
         [("它怎么一下就走进主角身边", "s"), ("翻开菜单看得到它独特的插图", "a")]),
        ("回忆你花时间选加护的时候，哪种进展最有感觉？", "GUIDE EN",
         [("找到搭配，原本的几只龙能互相补上", "b"), ("一只常带的龙终于慢慢练到自己想要的样子", "g")]),
    ]),
    ("考试和学期留下的事", "回顾不同学业节点、岛屿风貌和熟悉老师。", [
        ("提到期中那周，你更先想起什么？", "NEWS EXAM ACH",
         [("把这几周课堂和作业的事接起来", "s"), ("自己准备好的队伍终于能拿出来试", "t")]),
        ("同一周能去课上也能去岛上。你后来最怀念哪种偶遇？", "RELEASE ACH GUIDE",
         [("跟着老师听到的一次新内容", "s"), ("自己在地图上找到的那只或那条路", "w")]),
        ("玩到期末，回想魏央和谭欣雅的段落，你更愿意留下哪种记忆？", "EXAM ACH",
         [("同学的关系走到这里有了变化", "o"), ("几轮练习之后终于拿得出自己的阵容", "g")]),
    ]),
    ("想多留几天的地方", "以本体可继续的地点、回忆玩法和队伍作为重玩线索。", [
        ("以后想再打开这一作，你会先找什么？", "GUIDE SPC",
         [("看还能契约哪些被漏在校园里的龙魂", "c"), ("去双龙城图书馆，重看同学的故事", "s")]),
        ("想起学院外的地图，你最愿意再走一趟是哪头？", "GUIDE NEWS EXAM",
         [("巨木林的树屋和没看全的岔路", "w"), ("许愿海滩和以前遇见的同学", "o")]),
        ("当作一个学期留个纪念，你更看重哪份成果？", "GUIDE ACH EN",
         [("四只常驻队伍终于调成自己喜欢的样子", "b"), ("图鉴添了很多初见就有印象的龙魂", "c")]),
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
            'interpretation_boundary': "问题用来了解你喜欢的虚构学院生活、地图和龙魂养成。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.dragon-spirits-academy", "龙魂：学院奇闻", ["steam-1074190"],
    "FHNBHJ、indienova 的 Steam 1074190 Windows 正式本体。采用校内外日程、课业、签约、龙魂编队、加护和学院剧情。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2023-04-25 发售，Steam 当前 Windows build 19378753（2025-07-28）。原生中文，也在蒸汽平台以同 App 发布。",
           "保持正式学院主线、考试与可选岛屿，不与序章 App 1363490、《龙魂：魔都异闻》或寻物小作品合并。",
           "期末、圣龙及新岛均可用同题位的第一周或常规校内主题替换。",),
)]
