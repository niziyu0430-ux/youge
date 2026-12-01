from question_authoring import SIGNALS, pack


PREFIX = "BEFOREFATE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "胖布丁的 Windows 中国语正式本体", "https://store.steampowered.com/app/1866920/Before_Fate/?l=schinese", "official_store", "伊恩、导师亚伯、奥德研究所、克罗诺宝石、时空裂隙，区域、基地、手绘和虚构环境谜题。", "Steam 原生 Windows 本体"),
    reference("LAUNCH", "胖布丁发布的中文正式说明", "https://www.taptap.cn/app/742001", "official_documentation", "开发者正式 PC 上线说明，采集、基地、设备修复、准备下一次行动、时空背景。", "只以原生 Windows 同一正式版为准"),
    reference("ACH", "Steam 正式本体简中成就", "https://steamcommunity.com/achievements/1866920?l=schinese", "official_documentation", "时空的回声、传送门、快速存档、异像素、分解、控制终端、配方研发、档案、仓库和口粮。", "Windows 本体"),
    reference("PATCH", "胖布丁 v1.0.155 已发行说明", "https://steamdb.info/patchnotes/26723336/", "official_documentation", "世界选择、传送、设施升级界面、可移动箱、存档与场景转换。", "公开构建 26723336"),
    reference("INV", "胖布丁 v1.0.154 仓库与交易更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028456", "official_documentation", "背包容量级别、仓库转移分堆、商人、关键物品页签等。", "已包含于 v1.0.155"),
    reference("NEWS", "胖布丁简中本体更新列表", "https://steamcommunity.com/app/1866920/allnews/?l=schinese", "official_documentation", "扫描可看到任务与可交互资源、睡眠舱和界面、异时空补丁。", "公开 Steam 本体免费功能"),
    reference("PLAY", "Windows Steam 玩家实玩基地及区域", "https://steamcommunity.com/app/1866920/reviews/?browsefilter=toprated&l=schinese", "firsthand_gameplay", "储物箱、任务方向、装备升级、探索带回再生产和扫描等 PC 正式实玩。", "原生 PC 基础游戏"),
    reference("BUILD", "Steam Windows 正式公开分支", "https://steamdb.info/app/1866920/depots/", "community_reference", "确认公共分支 26723336、支持者包与独立体验版边界。", "当前正式本体"),
]


SLOTS = [
    ("伊恩第一次离开基地", "出发时可先做哪件事，覆盖导师和世界选择。", [
        ("伊恩第一次用传送门出去，你会先做什么？", "STORE ACH",
         [("看看野外周围有什么", "w"), ("确认这趟要找的东西在哪边", "q")]),
        ("亚伯的线索刚出现，你会先顺着哪部分看？", "STORE LAUNCH",
         [("想从他留下的话弄懂研究所", "s"), ("先走一趟，看看现场有什么", "w")]),
        ("传送界面开了片新区域，旧区域还能去。去哪边？", "PATCH STORE",
         [("试新区域，看有哪些陌生东西", "w"), ("先回认得的地方，把手头任务做完", "q")]),
    ]),
    ("扫描提示与手绘地图", "实装扫描可标交互和任务，不替换成外部攻略。", [
        ("扫出任务和材料提示，你会先跟哪个？", "NEWS PLAY",
         [("先找追踪目标，把任务往下走", "q"), ("绕去拿顺路能找到的资源", "c")]),
        ("刚进手绘沙漠，远处有目标箭头。你会马上走吗？", "STORE PLAY",
         [("跟着箭头，把目的地先找出来", "q"), ("先看看地貌和两侧有没有岔路", "w")]),
        ("来过的区域还有没查过的点，你会继续扫吗？", "NEWS PLAY",
         [("扫一遍看看有没有漏掉的资源", "p"), ("这回不用扫描，按自己认得的路走", "t")]),
    ]),
    ("背包状态和仓库", "真实道具转移、拆分和关键物品独立页。", [
        ("背包快满，去基地的仓库先放什么？", "INV PLAY",
         [("放下短期用不上的采集材料", "y"), ("先把同种东西叠好，看还能挤多少格", "b")]),
        ("刚带回一大堆材料，你会整组收进仓库吗？", "INV",
         [("全放进去，出门资源清楚一点", "y"), ("拆一小份留随身用，其余再存", "b")]),
        ("背包升星变宽敞，你想用空格做什么？", "INV PLAY",
         [("多带回几种经常用到的材料", "c"), ("先留空格，去没去过的地方找新物件", "w")]),
    ]),
    ("控制终端、分解与配方", "所有设备都是游戏界面，选项避免真实工序。", [
        ("第一次能在控制终端升级设施，你先开哪项？", "ACH LAUNCH PATCH",
         [("先升级，看看工作区能做什么", "y"), ("先去激活一张配方，看缺什么", "b")]),
        ("带回一件用不上的东西，你优先怎么处理？", "ACH PLAY",
         [("送到分解装置，回收游戏资源", "y"), ("先进仓库，等以后想配东西再看", "c")]),
        ("新配方快能激活，异像素也能攒着。先花吗？", "ACH PLAY",
         [("花，想早点解开眼前这一项", "g"), ("留作下一次设施准备", "y")]),
    ]),
    ("补给和出发计划", "真实游戏内口粮、商人和储存，不写现实生存操作。", [
        ("要离开基地一阵，口粮和空格你先保哪个？", "ACH INV PLAY",
         [("多带点游戏食物，准备充分再去", "y"), ("带一小份，剩下留格子装材料", "c")]),
        ("首次烹饪成功后，你会多做几份吗？", "ACH",
         [("多做些放仓库，省得每趟都补", "y"), ("先够眼下这趟，到时再做", "q")]),
        ("商人有工具可买，自己也能做。你怎么补？", "INV STORE PLAY",
         [("现在换到手，下次出门能用", "g"), ("先不交易，再去找材料做", "y")]),
    ]),
    ("调查日志和档案", "档案是可解锁功能，早期也能读调查点。", [
        ("第一次看到调查点，眼前也能继续走。先点吗？", "ACH STORE",
         [("先读，想知道这里以前发生什么", "s"), ("先往前，回来再看这条线索", "q")]),
        ("档案系统刚开启，你会先翻哪类记录？", "ACH STORE",
         [("先对上亚伯之前说的事", "r"), ("先找和这块地图有关的线索", "p")]),
        ("路边终端和任务提示都亮着，你先开哪个？", "ACH PLAY",
         [("开终端，看看研究所留下的日志", "s"), ("看任务提示，先弄清下一步去哪", "q")]),
    ]),
    ("门、箱体谜题与存档", "有实际可推动箱、门以及快存；不做真实拆装。", [
        ("角落有能推的箱子，另一边也能走。先干嘛？", "STORE PATCH",
         [("试下箱子会不会让路有变化", "p"), ("沿能走的那边先看一圈", "w")]),
        ("发现一个能互动的机关，你先试还是先看？", "STORE PLAY",
         [("试一下，看看它会改变什么", "i"), ("先看周围提示，再判断该不该动", "p")]),
        ("第一次到陌生区域，你会存一份再继续吗？", "ACH PATCH",
         [("存一下，准备试不同走法", "y"), ("先往前看看，找到合适处再存", "w")]),
    ]),
    ("基地里的不同时间用法", "亚伯睡眠舱、装备配置和退出提示。", [
        ("回到基地看到亚伯的睡眠舱，你会先去看看吗？", "STORE NEWS",
         [("去，想知道互动会带出什么", "s"), ("先料理这趟带回来的材料", "y")]),
        ("带回新工具，下一趟你计划先试什么？", "STORE PLAY",
         [("回早期地点，比比手感差在哪儿", "f"), ("带进新地方，看看能不能找到新物件", "w")]),
        ("想收工了，但新关入口已经开。你先做什么？", "PATCH ACH",
         [("现在快存，下一次从这里继续", "y"), ("再走到新场景，先看看再停", "w")]),
    ]),
    ("回想穿过一道传送门", "各区美术与任务动机。", [
        ("回想第一次穿过基地传送门，最难忘的是什么？", "ACH STORE",
         [("画面突然换成陌生的野外", "a"), ("原来后面要自己找路和线索", "w")]),
        ("离开森林进到工业废墟，你先记得什么？", "STORE",
         [("一下换掉的手绘颜色和物件", "a"), ("看到能问出旧世界真相的设施", "s")]),
        ("伊恩和克罗诺宝石最勾住你的是哪条线？", "STORE",
         [("亚伯为什么一直追着它查", "r"), ("那块宝石和时空裂隙到底怎么连上", "p")]),
    ]),
    ("回想把基地用起来", "终端、分解、储物体验可区分。", [
        ("第一次能用基地控制终端，你最喜欢哪种变化？", "ACH PATCH",
         [("旧地方感觉被一点点修回来了", "g"), ("下趟出发前能做的准备变多了", "y")]),
        ("第一次分解东西，最有用的是哪一步？", "ACH PLAY",
         [("清掉暂时不需要的东西", "y"), ("把回来的材料用于下一份配方", "b")]),
        ("装满一趟背包回来，最有满足感的是什么？", "ACH INV",
         [("终于收集齐自己缺的东西", "c"), ("工作区因这趟材料可以继续发展", "g")]),
    ]),
    ("回想查线索的感觉", "调查点、扫描和机关做区分。", [
        ("看到扫描把东西标起来，你更喜欢它帮什么？", "NEWS PLAY",
         [("一眼看见原本差点漏掉的互动点", "f"), ("找方向少些绕路，能赶上任务", "q")]),
        ("读了研究所的日志后，你最记得哪个感觉？", "ACH STORE",
         [("之前像闲话的细节突然连起来", "p"), ("这个地方以前真有人在这里生活", "r")]),
        ("箱子挪开后能过去了，你觉得最好玩的是什么？", "PATCH STORE",
         [("机关马上给了个看得见的反馈", "f"), ("眼前景色后面藏着另一条路", "w")]),
    ]),
    ("回想准备下一次行动", "早期基地和后来去过的地图皆可答。", [
        ("晚上只想再玩一小段，你想进哪里？", "STORE LAUNCH",
         [("回基地整理仓库和没开的配方", "y"), ("传去熟悉地点，找上次漏掉的东西", "c")]),
        ("想起和亚伯有关的那次停留，你在意什么？", "STORE NEWS",
         [("后续剧情开始能看懂一点他的打算", "s"), ("睡眠舱让旧基地有了具体的样子", "a")]),
        ("如果给朋友看开头，你会挑哪一幕？", "STORE LAUNCH",
         [("伊恩第一次站进手绘的时空环境", "a"), ("物资带回基地，入口和仓库活起来", "y")]),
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
            'interpretation_boundary': "使用伊恩的基地、传送、背包、调查、档案和虚构解谜，不要求 DLC 早期支持者包，也不使用《异星秘语》试玩专属内容。不涉及现实生存、工程或生物操作。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.before-fate", "命运之前", ["steam-1866920"],
    "Cotton Game 胖布丁 Steam Windows 正式本体，2026-04-13，简体中文，v1.0.155 / public 26723336。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("游戏道具、界面上记录的数值和时空剧情均以实际本体为依据。",
           "特定区域或有条件的档案题在同槽保留第一章的基地与传送体验。",
           "背包与存档采用当前正式补丁，不假设早版容量和存档时机。",),
)]
