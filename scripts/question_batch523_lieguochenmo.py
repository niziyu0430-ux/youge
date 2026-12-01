from question_authoring import SIGNALS, pack


PREFIX = "LIE523"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中正式版与游戏本体功能", "https://store.steampowered.com/app/4937570/?l=schinese", "official_store", "确认猎国沉默专属、Windows 独立商品、大背包、仓库、自动拾取及回收、装备称号和游戏内交易。", "不采信消费、收益、掉率、服务规模或授权推广文案。"),
    reference("BUILD", "正式 Steam 应用的 Windows 公共客户端", "https://steamdb.info/app/4937570/depots/", "community_reference", "独立应用 4937570，Depot 4937571 和 public Build 24504256。", "不据此判断服务器可用、服务共享或玩法情况。"),
    reference("TOWN", "同 App 正式画面：盟重古城及功能入口", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4937570/da81ab3f45e30988db03d1c742b3b0e8095dd497/ss_da81ab3f45e30988db03d1c742b3b0e8095dd497.1920x1080.jpg?t=1787884122", "firsthand_gameplay", "显示六个具名传送门、基础修炼、称号晋升、风物志、盟重老兵、神器悬赏及勋章和盾牌打造；另可见任务栏、拍卖行、大陆传送。", "只据可辨的标签和场景；不推断条件、属性值和功能门槛。"),
    reference("CAVE", "同 App 正式画面：骷髅洞穴和任务栏", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4937570/b89c01d8f029f0d19a816736f14e25b4f70eb9d6/ss_b89c01d8f029f0d19a816736f14e25b4f70eb9d6.1920x1080.jpg?t=1787884122", "firsthand_gameplay", "显示小地图、骷髅征服者计数、盾牌碎片和骷髅风物志奖励、自动模式、世界首件装备提示、掉落和聊天记录。", "不据画面推算掉率、装备门槛或给出具体刷取路线。"),
    reference("GUIDE", "同 App 正式画面：游戏攻略和快捷使用", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4937570/108d8dd8db781cee1f348f43862253f923b07bea/ss_108d8dd8db781cee1f348f43862253f923b07bea.1920x1080.jpg?t=1787884122", "firsthand_gameplay", "显示成长介绍、装备展示、货币获取、本命神弓培养、追梦神器及骷髅兵的手套快捷使用弹窗。", "仅取菜单和可见功能，排除图中商业文字。"),
    reference("WELFARE", "同 App 正式画面：全民福利", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4937570/9af398b5f5390277d36515bfe7bbbd16bdb40d0e/ss_9af398b5f5390277d36515bfe7bbbd16bdb40d0e.1920x1080.jpg?t=1787884122", "firsthand_gameplay", "显示每日在线奖励时长栏、七日签到、全服首爆、个人首爆和征服之路。", "取可见页签和领取状态；不假设连续领取、运营日程、实时奖励内容。"),
    reference("EVENT", "同 App 正式画面：活动中心", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4937570/11277b8793e9ade1d5ac69cca36c76b52ff41aea/ss_11277b8793e9ade1d5ac69cca36c76b52ff41aea.1920x1080.jpg?t=1787884122", "firsthand_gameplay", "显示全民跑酷的简介、时间、奖励三栏与未开放状态，猎国神王显示开启中。", "仅按玩家遇过相应状态时的经历出题，排除运营期承诺。"),
    reference("FISH", "同 App 正式画面：捕鱼达人榜单", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4937570/38d3e13f4dd5577e3850210c04fb1785cc3306e4/ss_38d3e13f4dd5577e3850210c04fb1785cc3306e4.1920x1080.jpg?t=1787884122", "firsthand_gameplay", "四轮榜单并列，显示轮次、斤数、名次和本轮剩余秒数。", "只用轮次、榜单和称量结果，排除商业参与门槛与现实奖励。"),
    reference("PLAY", "同 App 已玩者评测：装备仓库及组队", "https://steamcommunity.com/app/4937570/reviews/?browsefilter=mostrecent&l=schinese", "firsthand_gameplay", "核到同 App 已玩记录，提到背包仓库一键转移、组队副本和装备获得；与商店的仓库、合作及交易互证。", "玩家经历不作运营与掉率保证，不采用涉及现实金额、外挂或收益的描述。"),
]


SLOTS = [
    ("进盟重古城", "用各个具名人物或广场去向判断到城后的优先级。", [
        ("第一次到盟重古城，你先找谁？", "TOWN",
         [("找盟重老兵，听听这段剧情", "s"), ("找风物志，先看看能收集什么", "c")]),
        ("刚从骷髅洞穴回来，还想在城里停一会儿。你去哪？", "TOWN CAVE",
         [("去看基础修炼，接着养角色", "g"), ("沿广场走一圈，看看还有哪些入口", "w")]),
        ("古城里看到称号晋升和神器悬赏，你先看哪边？", "TOWN",
         [("称号晋升，看看下一阶", "a"), ("神器悬赏，先找个目标", "q")]),
    ]),
    ("传送门与地图", "用真实入口与已见的任务、小地图界面确定探索次序。", [
        ("沃玛寺庙和石墓洞穴都能进，你会怎么选？", "TOWN",
         [("先去自己没走过的那张图", "w"), ("回熟悉的图，先做完手头的事", "q")]),
        ("骷髅征服者还差几只，城里又有地图没去过。你先去哪？", "TOWN CAVE",
         [("把骷髅洞穴的进度做完", "k"), ("改逛一张新图，征服者下次做", "w")]),
        ("刚进骷髅洞穴，转了两圈分不清方向。你会怎么走？", "CAVE",
         [("停一下，先看右上小地图", "y"), ("继续走一段，顺便认一认路", "w")]),
    ]),
    ("古城打造与角色成长", "比较角色养成、收藏、装备属性等本作界面。", [
        ("拿到盾牌碎片回城，你先看什么？", "TOWN CAVE",
         [("去盾牌打造，看看还差多少", "b"), ("翻风物志，看看刚拿到的洞穴条目", "c")]),
        ("回到古城，勋章打造和称号晋升都能看。你先点哪一个？", "TOWN",
         [("看勋章，考虑先补哪种属性", "b"), ("看称号，挑一个自己想拿的", "a")]),
        ("本命神弓可以培养，基础修炼也有空间。你想先动哪边？", "TOWN GUIDE",
         [("继续养这把本命神弓", "g"), ("先补基础修炼，再决定", "b")]),
    ]),
    ("背包与仓库", "用实际的快捷使用、自动整理和仓库转移安排物品。", [
        ("背包快满了，自动回收又能用。你怎么整理？", "STORE PLAY",
         [("让系统先回收，回来再看", "y"), ("先挑出想留的，再处理剩下的", "c")]),
        ("打完一轮，背包里有不少暂时不用的物品。你会怎么存？", "STORE PLAY",
         [("先用仓库一键转移", "y"), ("只挑想留的物品存进仓库", "c")]),
        ("骷髅兵的手套弹出快捷使用，你会怎么做？", "GUIDE CAVE",
         [("先用上，看看属性变化", "f"), ("关掉弹窗，过会儿一起看装备", "y")]),
    ]),
    ("游戏攻略页", "从真实指南页签、神器清单和成长建议选方向。", [
        ("打开游戏攻略，你会先点成长介绍还是装备展示？", "GUIDE",
         [("看成长介绍，定下一步", "g"), ("看装备展示，挑件想收的", "c")]),
        ("指南里把追梦神器列成一排，你怎么挑目标？", "GUIDE",
         [("翻完一遍，再选想收的", "c"), ("看见一件喜欢的，就先认准它", "a")]),
        ("第一次需要一种游戏货币，你会怎么找？", "GUIDE TOWN",
         [("翻攻略里的货币获取", "p"), ("回看手头的任务和奖励", "q")]),
    ]),
    ("首爆和眼前进度", "根据可读记录、任务、首爆页签确定游戏内目标。", [
        ("捡到一件没见过的装备，你先看什么？", "CAVE GUIDE WELFARE",
         [("看物品属性，决定要不要换", "b"), ("去个人首爆，看看自己的记录", "c")]),
        ("看到全服第一件装备的提示，你会怎么接着玩？", "CAVE WELFARE",
         [("打开全服首爆，看看掉了什么", "k"), ("接着做自己的骷髅征服者", "q")]),
        ("征服之路有进度，装备展示也有喜欢的东西。今晚追哪个？", "WELFARE GUIDE",
         [("先补征服之路的记录", "q"), ("先追那件看中的装备", "c")]),
    ]),
    ("福利页怎么用", "根据时长、签页与当前任务栏做小的日常安排。", [
        ("全民福利亮了，七日签到和在线奖励都能点。你先看谁？", "WELFARE",
         [("先签今天这格", "q"), ("先看今天在线已到哪一档", "y")]),
        ("在线奖励的下一档还没到，主线进度也还差一点。你偏向哪边？", "WELFARE CAVE",
         [("先去做完手头这段主线", "q"), ("先看看下一档是什么，再决定玩多久", "y")]),
        ("刚回古城，只打算玩一小会儿。你先看哪儿？", "TOWN WELFARE",
         [("看全民福利有没有可领的", "q"), ("看地图门，挑一张顺手的图逛", "w")]),
    ]),
    ("活动与普通游玩", "借当时可见活动或者常规自动模式确认短时间玩法。", [
        ("全民跑酷显示未开放，活动页又有别的项目。你会怎么选？", "EVENT TOWN",
         [("看看标着开启中的活动", "i"), ("关掉活动页，照原计划逛地图", "w")]),
        ("捕鱼达人榜上有四轮，第一次打开先看哪儿？", "FISH",
         [("先看正在进行的轮次", "q"), ("翻榜单，看各轮最大的斤数", "k")]),
        ("骷髅洞穴已开自动模式，你又想仔细看看地形。怎么选？", "CAVE",
         [("先停下来，自己在洞里走走", "w"), ("继续自动，先把任务计数做完", "y")]),
    ]),
    ("地图里最记得什么", "从古城、洞穴和地图门的亲历选记忆支点。", [
        ("想起盟重古城，你脑中先冒出哪一幕？", "TOWN",
         [("广场上亮成一排的传送门", "w"), ("几个功能人物整齐站在一边", "y")]),
        ("离开骷髅洞穴后，你更容易想起什么？", "CAVE",
         [("灰石地面和一簇簇石柱", "a"), ("主线计数一点点往前走", "q")]),
        ("刷完一张地图回来，你更想留下哪种记录？", "TOWN CAVE WELFARE",
         [("风物志里多的那条", "c"), ("征服之路里推进的那一格", "k")]),
    ]),
    ("装备给人的感觉", "分别用基础装备、成长展示和养成动作回看在意的部分。", [
        ("第一次看到「骷髅兵的手套」快捷弹窗，你对什么更有印象？", "GUIDE CAVE",
         [("这副手套的名字和图样", "a"), ("拿到以后能马上试上手", "f")]),
        ("翻装备展示时，你最容易在哪儿多停一会儿？", "GUIDE",
         [("神器图标一排亮起来的地方", "a"), ("本命神弓能一直培养的说明", "g")]),
        ("回头看，哪件事更像你特地跑回城的理由？", "TOWN CAVE",
         [("攒到盾牌碎片，去看打造", "b"), ("捡到地图风物志，去补收集", "c")]),
    ]),
    ("一个人或一起玩", "可从已见组队和世界信息回忆，仓库整理保留为无组队替题。", [
        ("打过组队副本的话，那趟你更记得什么？", "STORE PLAY",
         [("和队友一起进图的过程", "o"), ("结束后清点拿到的装备", "c")]),
        ("在洞里看到别人的首件掉落公告，你通常先想到什么？", "CAVE WELFARE",
         [("有人也在刷图，感觉挺热闹", "o"), ("想看看自己还缺哪些掉落", "c")]),
        ("自动拾取跑完一轮，哪种收尾让你更舒坦？", "STORE PLAY",
         [("把有用的全收进仓库", "y"), ("挑一件最喜欢的装备先留下", "c")]),
    ]),
    ("看进度的记忆", "从实际的计时、属性与活动简介区别界面中主动关注的内容。", [
        ("打开全民福利时，你一般先注意哪一栏？", "WELFARE",
         [("今天已经在线了多久", "f"), ("还有哪一页没看过", "q")]),
        ("骷髅洞穴里，你更常盯屏幕上哪里的变化？", "CAVE",
         [("左上不断变动的任务进度", "q"), ("角色旁边浮出的绿色属性数字", "f")]),
        ("看过活动中心，你还记得全民跑酷页面的什么？", "EVENT",
         [("什么时候开放、会开多久", "y"), ("简介里在场内到处跑的玩法", "i")]),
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
            'interpretation_boundary': "反映玩家在这个游戏场景下的偏好，不依据账号消费、联网次数、榜单名次或操作水平判定人格。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.lieguo-chenmo", "猎国沉默专属", ["steam-4937570"],
    "Steam App 4937570《猎国沉默专属》的独立 Windows 正式版，含发布时可见的盟重古城、骷髅洞穴等流程和已公开的活动界面。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("正式中文名取同 App 简中页面；public 客户端 Build 24504256、Depot 4937571。本题可据曾玩经历作答，不要求登录或确认当前各区开放。",
           "盟重古城、沃玛寺庙、骷髅洞穴等名称取同 App 画面；同类型商品可能出现近似素材，未据此建立版本关系。",
           "涉及活动的替换都配一条常态地图或基础界面；排除消费、现实奖励、外部联络及开区进度假设。",),
)]
