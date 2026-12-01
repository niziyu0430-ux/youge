from question_authoring import SIGNALS, pack


PREFIX = "SOLO481"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "斜王真眼 Steam Windows 作品页", "https://store.steampowered.com/app/2981530/_/?l=schinese", "official_store", "精确篇名、正式发售、首章延续、索罗与莉莉丝、农田、养成及形态。", "只取游戏内非露骨画面和普通操作。"),
    reference("version", "历史公开 Windows 分支", "https://steamdb.info/app/2981530/depots/", "community_reference", "Steam Windows App 2981530、2024-07-22、15113917。", "没有记录当前默认仓作为完整无需补丁版本。"),
    reference("launch", "发行日同 App 实玩记录（51小时）", "https://steamcommunity.com/profiles/76561198255340236/recommended/2981530/", "firsthand_gameplay", "2024-07-22 玩家报告开始游玩现代发布版本。", "评论提到作者外部修复；不以此推断当前默认包。"),
    reference("farm", "发售后同 App 实玩记录（21小时）", "https://steamcommunity.com/profiles/76561199081733200/recommended/2981530/", "firsthand_gameplay", "2024-07-23 实玩确认种田、房屋修炼及比初代增加了剧情。", "以当时普通机制为准，不引用精确金钱或完成率。"),
    reference("route", "发售后同 App 前两章实玩记录（22小时）", "https://steamcommunity.com/profiles/76561198332357327/recommended/2981530/", "firsthand_gameplay", "2024-08-04 实玩提及第一章明确任务、后面需自行寻找对话和有游戏内攻略。", "不把玩家主观看法变成机制。"),
    reference("collect", "发售后同 App 实玩记录（32小时）", "https://steamcommunity.com/profiles/76561199528009294/recommended/2981530/", "firsthand_gameplay", "2024-08-20 实玩提到剧情要交记忆碎片、农田途径、阅读找书。", "不涉及付费和遇到伤害的指引。"),
    reference("save", "同 App 玩家回顾（128小时）", "https://steamcommunity.com/profiles/76561199031523082/recommended/2981530/", "firsthand_gameplay", "玩家记得种地、分支存档与探索。", "不提供 游戏外观修订或档案控制。"),
    reference("update", "作者首月系统更新原文", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5963413728333654240", "official_documentation", "简单模式、白樱幻境、第一章后皇宫农田、购房修炼、虚构神界法则、天空之塔。", "只使用常见内容和普通难度选项，不用发放政策、付费或旧精确数值。"),
    reference("field", "作者截图：皇宫菜地", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_c7a2afca411ed2258b07cb091a27759fce940a96.1920x1080.jpg", "official_documentation", "菜地格子、菜行与胡萝卜收获提示。", "根据同 App 实玩核实菜地。"),
    reference("chick", "作者截图：农田里的鸡", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_be7a6b45052d69aac01338fb838c89605c3c6cea.1920x1080.jpg", "official_documentation", "菜地与普通鸡的对白框。", "不加上远处栏舍或额外养鸡功能。"),
    reference("woods", "作者截图：精灵之森", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_c6d16faf992bb2577cdd1c7ae5729515dd0ed88b.1920x1080.jpg", "official_documentation", "地图名精灵之森、像素人物、台阶和树林。", "不虚构按钮、宝箱奖励或支路内容。"),
    reference("hall", "作者截图：房内修炼选项", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_e1e110657a9fe045c9f1bc04b439032d94fdecc3.1920x1080.jpg", "official_documentation", "PC 可选修炼、不修炼，屋内陈设。", "只使用普通的单人修炼和退出。"),
    reference("laws", "作者截图：合成和法则感悟", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_c926bfcf4024b1640a0b4ddb024e1cb1b27d09a0.1920x1080.jpg", "official_documentation", "合成道具、合成饰物、法则感悟材料、黑暗法则和光明法则等菜单。", "后段游戏内虚构项目，不问任何现实本领。"),
    reference("form", "作者截图：白欣技能页", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_046a82dcc00a9fea3c097e3a58b69f53432d33e4.1920x1080.jpg", "official_documentation", "白欣（索罗）、回归本体、变化成萌叶子及人物技能提示。", "用途只限切换虚构外形和读菜单。"),
    reference("equip", "作者截图：装备自动挑选", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_c3e62d9302b612dd9e212a436b14de0102125e0c.1920x1080.jpg", "official_documentation", "装备、最强装备、清除、道具属性与套装提示。", "不写危险行为。"),
    reference("maze", "作者截图：晶石石砖室", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_edd786242ddb3c0c9f9c297f2b2cc2044a208c6b.1920x1080.jpg", "official_documentation", "石砖房、彩色晶石、发光标记和地板图案。", "不按静态截图推测谜题解法。"),
    reference("soup", "作者截图：索罗在厨房端菜", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_17c1965a2ce2bf82c572732b4edc3710a185aad3.1920x1080.jpg", "official_documentation", "普通厨房，索罗端鸡汤时出现对白。", "仅非露骨日常剧情。"),
    reference("sign", "作者截图：草地路牌", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2981530/ss_a9f1c575c8b15c461b010042e3c1b476d0a6c6a4.1920x1080.jpg", "official_documentation", "草地中的路牌、两位角色及秋色树木。", "不推断只由作者添加的关卡内容。"),
]


SLOTS = [
    ("第一次从地图进故事", "用已公开的普通地图与任务选择开局下一步。", [
        ("第一次走进精灵之森，台阶和林间路都在眼前。你先看哪边？", "woods",
         [("沿着台阶走，看看接下来会到哪", "w"), ("先看清草地周围的路，再选方向", "p")]),
        ("走到秋色树旁，画面里有路牌，也有人站着。先看谁？", "sign",
         [("先去看看那块路牌", "p"), ("先过去跟人聊聊", "o")]),
        ("第一章任务栏已经有了目标，旁边还有人能说话。你先做什么？", "route store",
         [("先照任务栏走，把眼下的事做完", "q"), ("先听一听旁边的人怎么说", "s")]),
    ]),
    ("回到皇宫农田", "以具体菜地、虚构收获与剧情推进做取舍。", [
        ("第一章后的皇宫菜地刚开，你会怎么用这段空闲？", "update farm field",
         [("先开几块地，慢慢留收成", "y"), ("先接着看神界篇的主线", "g")]),
        ("菜地上有一排胡萝卜成熟，下一件事还等着做。你先做什么？", "field farm",
         [("先把成熟的胡萝卜收了", "c"), ("先去处理原来的事，等会儿再回来", "q")]),
        ("在皇宫菜地见到鸡，旁边还有作物。你更想先做什么？", "chick field",
         [("点鸡看看会出现什么", "i"), ("看看菜地里哪些已经能收", "y")]),
    ]),
    ("把记忆补齐还是接着探", "使用确证的记忆碎片、图书与早期任务栏。", [
        ("主线要交记忆碎片，手里的不够。你先去哪？", "collect farm store",
         [("回皇宫的田里攒一些", "h"), ("出门继续找，顺便探新地方", "w")]),
        ("找书时房间有很多书可以点，你会怎么挑第一本？", "collect",
         [("按眼前顺序挨本查看", "y"), ("先查最像提示指的那一排", "p")]),
        ("第一章接下来去哪还写在任务栏，你更想怎么找路？", "route sign",
         [("按任务栏直接走", "q"), ("沿途看看路牌和人物，再定方向", "w")]),
    ]),
    ("家里有一段时间", "实际房屋、普通修炼菜单和小说阅读。", [
        ("买好房子，点开修炼菜单。你想怎么安排这会儿？", "farm hall update",
         [("在屋里修炼一会，再去看剧情", "g"), ("先选不修炼，继续前面的事", "q")]),
        ("手头的钱能攒来买房，也能先花在田里。你想先做什么？", "farm update",
         [("先攒房子，以后回去能修炼", "q"), ("先顾田里，过一阵再攒钱", "h")]),
        ("厨房里索罗端出一锅鸡汤。你会怎么过这段对白？", "soup store",
         [("停一会，看看他接下来要说什么", "o"), ("读到下一句，想赶紧看后续", "g")]),
    ]),
    ("切回索罗还是试新形态", "只用幻想外形、UI 和原始状态，无实际冒用。", [
        ("白欣的技能页有“回归本体”，也能换别的形态。你现在怎么用？", "form store",
         [("回到索罗本体再接着玩", "r"), ("选一项还没体验过的形态", "i")]),
        ("看见“变化成萌叶子”已经能选，你会怎么做？", "form",
         [("现在就换过去，看看外观", "a"), ("先留着，把这一段剧情接完", "q")]),
        ("手头的变化技能多起来了。你先做什么？", "form store",
         [("把几项说明看一遍", "p"), ("挑一项用着顺的，先出门", "t")]),
    ]),
    ("新物件用哪一项", "用法则与换装衡量看说明、手配或马上使用。", [
        ("刚拿到装备，界面有“最强装备”按钮。你会怎么换？", "equip",
         [("按按钮自动换，赶紧继续", "f"), ("把套装词条对一对再手动选", "p")]),
        ("合成页左边有道具和饰物。你先开哪个？", "laws",
         [("看道具，想知道有哪些可用材料", "y"), ("看饰物，挑一件想配的", "a")]),
        ("法则页能看到光明和黑暗两栏。材料暂时有限，你先做什么？", "laws update",
         [("先看两边各需要哪些法则感悟", "p"), ("先攒自己更想用的那边", "q")]),
    ]),
    ("从地图上的一个东西开始", "可见石砖、标记和公告确认过的晚期地图。", [
        ("晶石房里有几处发光标记，旁边的地板也有图案。你先查什么？", "maze",
         [("先看看石板图案有啥不同", "p"), ("先沿发亮的标记走过去看看", "w")]),
        ("白樱幻境出现跑图段，你打算先做什么？", "update",
         [("多走一次，熟悉这个场景", "t"), ("先朝能继续剧情的方向走", "g")]),
        ("你正路过精灵之森的长台阶，接下来怎么逛？", "woods",
         [("停一下看树林和石柱", "a"), ("继续沿台阶走到下一处", "w")]),
    ]),
    ("决定什么时候慢下来", "用实装难度、存档和虚构试探索选择持续节奏。", [
        ("刚进游戏，要在难度里选一档。你怎么开这一回？", "update launch",
         [("用简单，想把索罗的故事看下去", "s"), ("用默认难度，先体会开局怎么玩", "t")]),
        ("刚看完第一次关键对话，前面还有些路没去过。你先干嘛？", "save route",
         [("留个存档，待会儿还能回来", "y"), ("现在接着走，想看看下个地点", "w")]),
        ("看到不在主线里的试炼入口。你今天还有一点时间，怎么走？", "update route",
         [("进去看一眼，试试自己能走多远", "k"), ("留着下回，先接着看主线", "s")]),
    ]),
    ("难忘的早期场景", "回忆官方画面和主线故事的独特元素。", [
        ("说起索罗的开头，你先想起哪一点？", "store",
         [("他最后只能留在那枚戒指里", "r"), ("他为什么一直追问莉莉丝的动机", "s")]),
        ("回想走进精灵之森时，哪边更容易记住？", "woods",
         [("青色树林里透进来的光", "a"), ("从草地走到石头台阶那一段", "w")]),
        ("在冒险之外，哪段闲事让你更容易记住？", "chick soup",
         [("皇宫田边点到鸡的那句对白", "h"), ("索罗突然在厨房端来鸡汤", "o")]),
    ]),
    ("自己养出来的结果", "用花时间积累和开新路线的正真实况作回顾。", [
        ("想到皇宫的菜地，你最常怎么安排？", "field farm",
         [("一排胡萝卜成熟就去收", "h"), ("看积起的东西能不能补主线", "q")]),
        ("玩到买房和修炼那一段，哪件事记得更牢？", "farm update hall",
         [("攒够钱，终于有个自己的落脚处", "g"), ("点开修炼菜单，后来常回来待一会", "h")]),
        ("回看装备界面，你当时最常用哪种方法？", "equip",
         [("点最强装备，省下走图的时间", "f"), ("按套装提示一件件比较", "b")]),
    ]),
    ("更愿意摸索哪个新东西", "以确切物件和成长选择度量自己喜好。", [
        ("刚发现能改变外形时，你最在意的是哪部分？", "store form",
         [("切回索罗时那个熟悉的样子", "r"), ("试之前没玩过的外形", "i")]),
        ("回想光明、黑暗两条法则，你更记得什么？", "laws",
         [("看到法则分出好几层", "g"), ("先在页面里看要什么材料", "y")]),
        ("玩过石砖和晶石的房间，你印象里哪个细节最清楚？", "maze",
         [("地上排成块的彩色晶石", "a"), ("走到各处去查发光标记", "w")]),
    ]),
    ("还会回头看什么", "用历史实际游戏城市和主线顺序衡量再投入偏好。", [
        ("如果重看第一章，你最想补哪一段？", "store route save",
         [("没仔细听完的一段普通对白", "o"), ("接下却没一路做下去的任务", "q")]),
        ("想起自己第一次补记忆碎片，哪段让你记得更牢？", "collect farm",
         [("回到自己的田里攒够再走", "h"), ("走出主线做事，找到别的入口", "w")]),
        ("知道故事要继续往神界走时，你哪点最想追？", "store update laws",
         [("莉莉丝和索罗各自的想法", "s"), ("神界又出现哪些不同的法则", "i")]),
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
            'interpretation_boundary': "问题以历史玩家玩过的普通地图、支线、养成、家中修炼、农田及神界菜单为范围。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.solo-soul-ring-divine-realm", "索罗灵魂之戒—神界篇", ["steam-2981530"],
    "斜王真眼 2024-07-22 已发行的《索罗灵魂之戒—神界篇》历史 Windows 题包（App 2981530）。按作者公开 PC 画面和当年该应用玩家的实际体验。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2024-07 的 Steam Windows 初版与本 App 早期实玩资料齐全。公开默认仓 Build 15113917 的文件清单和作者后续站外更新存在差异，因此可用于已玩过的历史版本，不承诺当前默认下载的可玩范围。",
           "不依赖额外补丁的专属结局或非普通剧情。只写同一正式版本经作者与玩家记录交叉验证的日常和基础虚构系统，不写补丁取得或安装。",
           "本作含旧篇早期内容并继续往神界发展，与独立前作 App 1917630 分开。",),
)]
