from question_authoring import SIGNALS, pack


PREFIX = "AKIBA494"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 叙事本体官方简中商品", "https://store.steampowered.com/app/4131220/_/?l=schinese", "official_store", "Windows、正式发行、剪接、ZAPPING、选择、圆周镜头与 FREEZE", "不使用试玩或电视剧运行规则"),
    reference("WEB", "制作方简中官方网站", "https://akibalost.com/zh-CN/", "official_documentation", "虚构游戏发布会、神隐事件、角色职业简中、人际线与游戏操作", "站外首发赠图与游戏内图库区分"),
    reference("LIVE", "IzanagiGames 正式 Windows 发售公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114027385", "official_documentation", "延迟后实际可玩的 Steam 本体、实拍内容", "忽略原计划日"),
    reference("RPG", "正式版完整实玩机制记录", "https://www.rpgsite.net/review/21428-akiba-lost-review", "firsthand_gameplay", "上午下午进度、六线与大辉、坏结局跳转、冻结和激活的区别", "不提供现实案件技巧"),
    reference("ZH", "正式版简中实玩与截图", "https://www.yomiqo.com/akiba-lost-review-2026/", "firsthand_gameplay", "不同视角、角色、旋转照片、跳转、紫字和剧情分岔反馈", "不将角色推理当确定答案"),
    reference("AUTO", "AUTOMATON 正式文本实玩和画面", "https://automaton-media.com/articles/reportjp/akiba-lost-20260916-467790/", "firsthand_gameplay", "剧情首场发表分支、时间线、TIPS、图库、人物档案、360 度", "媒体评测日期不作 Steam 首发日期"),
    reference("AUTOZH", "AUTOMATON 简中实玩回顾", "https://automaton-china.com/all/article/review/20260915-29766-qiu-ye-yuan-mi-zong-ping-ce/", "firsthand_gameplay", "新城与各角色段落、文本历史、存档、真人表演", "不据早期写法定发布日期"),
    reference("BUILD", "Steam Windows 默认分支", "https://steamdb.info/app/4131220/depots/", "community_reference", "公开版 26751620", "不从 SteamDB 猜剧情"),
]


SLOTS = [
    ("谁先讲秋叶原那一天", "挑同一时段一个角度先读", [
        ("六位演员的同一时段能各看一遍。你在时间轴上先点谁？", "WEB STORE RPG",
         [("找新城的妹妹葵", "o"), ("先读主播仓桥佑季美这边", "w")]),
        ("刚看完新城的一段，时间轴上开始出现六个人的线。想先看看什么？", "RPG WEB",
         [("葵怎样看待这部新作", "o"), ("长门心音平时在做什么", "w")]),
        ("同一时段里能读写美食的黑须萌，也能读巫女神保千寻。谁的视角更想先看？", "WEB RPG",
         [("先看萌眼里的秋叶原", "a"), ("先看千寻所见的事", "s")]),
    ]),
    ("发不发表那部游戏", "原作确实提供的首场及普通分支", [
        ("开场游戏展上，大辉可以宣布新作，也可以不公布。这个选择你会点哪项？", "AUTO WEB",
         [("发表，看看他接下来怎么做", "g"), ("暂不发表，想看这条分支变成什么", "p")]),
        ("新城的段落刚出一个明显分岔，你还想稳稳往下看。你会先做什么？", "RPG AUTOZH",
         [("先留一格档再选", "y"), ("选心里那项继续读", "r")]),
        ("在游戏开头遇到第一个能点的选择，出来的后续还有没见过的。时间轴已能返回时，你会先做什么？", "RPG ZH",
         [("沿刚选的那段继续", "s"), ("回去看看另一项把故事带到哪", "p")]),
    ]),
    ("任一视角和整个时段", "剧情地图上的阅读节奏", [
        ("同一上午还没看完，可以读另一个人。你会怎样排顺序？", "RPG ZH",
         [("先把目前这个人的段落读到底", "q"), ("先切给另一个人，看看同一上午", "w")]),
        ("六人各有一段，到下一时段还差几条没开过。你会先做哪一步？", "WEB RPG",
         [("在时间轴看哪些格子还没读", "y"), ("先接眼下最想读的人物线", "o")]),
        ("一段里同一件事刚被两个人说起。你想怎么理清？", "WEB STORE ZH",
         [("来回对照两个人说的差别", "p"), ("沿当前这位继续，看她之后怎么想", "r")]),
    ]),
    ("画面冻结以后", "游戏流程的冻结与激活", [
        ("人物画面出现 FREEZE。你第一步先做什么？", "STORE RPG ZH",
         [("开时间轴找对应的场次标记", "y"), ("换到另一个人，继续读她的段落", "w")]),
        ("在别人的视角里看到了紫色人名。你激活之后准备怎么读？", "STORE AUTO RPG",
         [("切回刚解冻的人物线", "q"), ("先把眼前这段读完", "s")]),
        ("有一条线停住了，别的场次仍能点开。你这次偏向怎么走？", "RPG ZH",
         [("先找能让停住的那条续上的字", "p"), ("把其他还能读的部分先继续", "g")]),
    ]),
    ("坏结局后回到哪里", "直接分支和跨线重读的选择", [
        ("一段走到了坏结局，之前那项选择可以跳回去。你怎么接？", "RPG ZH AUTO",
         [("回上一处分岔换另一项", "p"), ("先看看同一时段的其他人", "w")]),
        ("遇到能回看的坏结局，你会把它怎么处理？", "RPG AUTO",
         [("过一会儿再收，先走进主线", "q"), ("顺手读完，看看多了什么情节", "c")]),
        ("有次坏结局前没让你选。开着游戏时间轴，你第一眼看哪边？", "RPG ZH",
         [("先看看另一条线有没有能改的分岔", "p"), ("先回看自己从哪一段进来的", "y")]),
    ]),
    ("360 度镜头转到哪边", "照片镜头中的真实游戏内浏览", [
        ("人物视角突然变成能环顾的照片。你先做什么？", "STORE WEB ZH",
         [("慢慢转一圈看看空间", "w"), ("看哪里有能点的标记", "q")]),
        ("360°画面已经找到能推剧情的点，还有些地方没转过去。你怎么选？", "STORE AUTO ZH",
         [("把房间看一遍，再点确认", "c"), ("点刚发现的那处，推进当前场次", "q")]),
        ("同一段镜头里看到可读的 TIPS，也能接着看下一幕。你先点什么？", "AUTO ZH",
         [("点那条资料，先记下场景细节", "c"), ("继续当下这条故事", "s")]),
    ]),
    ("人物资料和图库", "可见角色与信息来源", [
        ("刚切到一条新人物线。你想怎样了解这个人？", "WEB AUTO",
         [("先读档案里写的职业和背景", "y"), ("继续看这条线的人怎样说话", "o")]),
        ("一些 TIPS 已经能在游戏内重读。你这次先想找什么？", "AUTO AUTOZH",
         [("看看今天遇到的词或人怎么写", "p"), ("看看还有哪些没收齐", "c")]),
        ("收 TIPS 之后图库多了剧照。你先做什么？", "AUTO",
         [("开图库看哪一帧新解锁了", "a"), ("接着读时间轴上的下一段", "s")]),
    ]),
    ("一段可以怎么重读", "重看文本、全景和同绎视角", [
        ("从时间轴回到读过的段落，这次是回来找人名。你会怎样读？", "RPG AUTOZH",
         [("翻文本历史找刚才提过谁", "p"), ("从那一场的开头顺着读", "s")]),
        ("刚读完黑须萌这一段，另一条线也能点开。你接下来做什么？", "WEB RPG",
         [("回看萌刚提到的细节", "y"), ("直接去看另一个人当时在做什么", "w")]),
        ("游戏把人物照片和对白放在一处。遇到一段表情变化多的内容，你怎么读？", "STORE ZH AUTO",
         [("慢一点，看每张表情有什么变化", "a"), ("顺着文字继续看对话在说什么", "s")]),
    ]),
    ("记住发布会", "回顾戏中戏、开场面孔和十三年前", [
        ("想起大辉在展会上说要做《秋叶原迷踪》，你印象最深的是什么？", "WEB AUTO",
         [("他要把旧案做成游戏这件事", "i"), ("这个人上台说话的样子", "a")]),
        ("第一批角色出场以后，你更想跟人聊哪一面？", "WEB ZH",
         [("这些人各自代表秋叶原的什么", "o"), ("十三年前的事怎么和眼下连上", "s")]),
        ("序章里初次认出新城和葵是一家人时，你更记住哪部分？", "WEB STORE",
         [("两个人的关系让开场更有分量", "o"), ("故事里要拍新游戏的整个安排", "r")]),
    ]),
    ("哪一瞬有切视角的意思", "回顾时间轴、剧情关联和常规对照", [
        ("看过同一时段的两个人之后，什么让你觉得切视角有意思？", "WEB RPG ZH",
         [("另一个人提到前一段没出现的事情", "p"), ("不同人的普通一天都能进去看", "o")]),
        ("你第一次在时间轴上找到紫字所在场次，更留意哪部分？", "RPG ZH",
         [("原来隔着两条线也能接起来", "b"), ("先前那一段对话终于知道在说谁", "p")]),
        ("走过一个坏结局再跳回分岔，你更容易记得什么？", "AUTO RPG",
         [("原来刚才那项会把我带到这儿", "p"), ("那个没走成的故事本身", "s")]),
    ]),
    ("这部真人游戏看起来怎样", "回顾照片、360度和声音", [
        ("你容易记住《秋叶原迷踪》的哪种画面？", "STORE ZH",
         [("同一句对白旁换过的真人表情", "a"), ("能转一圈看周围的场面", "w")]),
        ("角色切成主观视角后的那一段，你更想留下什么印象？", "STORE AUTO",
         [("站在里面能自己看四周", "r"), ("同一个地方拍得很像日剧场景", "a")]),
        ("图文段落切到实拍片段时，你先感到哪点变了？", "STORE ZH LIVE",
         [("人物动起来之后的情绪", "o"), ("照片到动态镜头的节奏", "a")]),
    ]),
    ("留一段给下次", "回顾剧照、人物表现和推进手感", [
        ("想给人看这部游戏，你会先选哪种片段？", "STORE WEB ZH",
         [("两个角色眼里同一时段的差别", "p"), ("一段特别能看到角色表情的场面", "a")]),
        ("玩到一个时段全部读完，由大辉接起故事。你更记得什么？", "RPG",
         [("几个段落终于顺成一件事", "b"), ("一下子知道要进入后面的时间", "g")]),
        ("在人物档案或图库多看一会儿时，什么更能留住你？", "AUTO AUTOZH",
         [("补进档案的一行人物背景", "s"), ("平时只一闪而过的剧照", "a")]),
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
            'interpretation_boundary': "只取 Steam 正式版真人摄影、分支与时间轴、六位女主同一时段、大辉线、360°互动和游戏内资料。旧主机发行日期、同名日剧与另立试玩不作本体依据；事件决策只留虚构剧情和界面。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.akiba-lost", "秋叶原迷踪 (AKIBA LOST)", ["steam-4131220"],
    "Steam App 4131220《秋叶原迷踪 (AKIBA LOST)》，IzanagiGames、Nippon TV 与 AX-ON 的正式原生 Windows 真人交互悬疑本体，含简中。实际 Steam 发售 2026-10-20 PDT（日本 10-21），核默认 Build 26751620（2026-11-19）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("用正式简中写名：新城大辉、新城葵、仓桥佑季美、黑须萌、长门心音、神保千寻、游佐若菜。",
           "各题提到的冻结、紫色关键词、现场调查与结局纯属游戏脚本；不给现实追踪、侵入或伤害操作。",),
)]
