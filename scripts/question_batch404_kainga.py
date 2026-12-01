from question_authoring import SIGNALS, pack


PREFIX = "KAING"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简体中文正式本体", "https://store.steampowered.com/app/1269710/Kainga_Seeds_of_Civilization/?l=schinese", "official_store", "中文商品、正式日期、Win、思想者、因果、支援包区分。", "不把 Steam 用户标签当功能。"),
    reference("BUILD", "SteamDB Windows 公开 build", "https://steamdb.info/app/1269710/depots/", "community_reference", "公开 build 25706363。", "只用于核对当前 PC 版本。"),
    reference("KIT", "Silk Softworks 开发者资料包", "https://www.silksoftworks.com/kainga-presskit", "official_documentation", "挑地图和目标、灵感、结算后 Skyloft、新科技、思想者、虚构桥船和大型生物。", "仅游戏建造与探索，不含现实作战或生物操作。"),
    reference("DEV", "Silk Softworks 正式游戏页", "https://www.silksoftworks.com/kainga", "official_documentation", "不同思想者有不同开局、节日、起始特性，科技、地图和风格。", "不用付费服饰。"),
    reference("NEWS", "Erik Rempen 正式 1.2 更新及 1.2.30 调整", "https://steamcommunity.com/app/1269710/allnews/", "official_documentation", "兴趣点、可乘睡莲、收藏歌曲、冰脊、潮汐修饰、重播开场和帮助。", "只用标记正式上线的消息；忽略独立新作和预告。"),
    reference("SUM", "Erik Rempen 思想者介绍：Sumac", "https://www.youtube.com/watch?v=lc4mmA4Y73g", "official_documentation", "入门思想者、基础开局、召蜗牛节日。", "名字用英文避免和不确定的本地译名混用。"),
    reference("COMM", "Kainga 2025 年 PC 实玩观察", "https://steamcommunity.com/sharedfiles/filedetails/?id=3449994567", "firsthand_gameplay", "灵感分类、有时可选被动项目、木材/布匹、房舍与食物、节庆看人数。", "不采用战斗类型或做法。"),
    reference("PLAY", "Press AB To Start 的 PC 实际体验", "https://steamcommunity.com/id/ErrorNullFloatValueExpected/recommended/1269710/", "firsthand_gameplay", "先放营火、房型、灵感、回合因果解锁。", "历史国区体验互证本体基础。"),
    reference("DYE", "Kainga 百科的资源与染料罐条目", "https://kainga.wiki.gg/wiki/Materials", "community_reference", "染料罐带回营火解锁配色、木料和食物资源。", "非商店可买付费服装，配色属于村落功能。"),
    reference("HOME", "Kainga 百科的住所条目", "https://kainga.wiki.gg/wiki/Technologies/Shelter", "community_reference", "房屋影响住民空间、不同科技房型、地下住所具有游戏内耐候取舍。", "仅虚构游戏 UI 与随机科技，没有现实建造步骤。"),
]


SLOTS = [
    ("在哪放第一团营火", "用实际第一座建筑和视野决定开局的位置。", [
        ("营火还没放，地图里一处靠树，一处地块更宽。你选哪里？", "PLAY KIT DYE",
         [("放树边，方便拿游戏里的木料", "y"), ("放宽地，给之后的房舍留空", "b")]),
        ("起点旁边就是海边，不过内一点也能建。你把村子摆在哪？", "KIT PLAY DEV",
         [("在海边开村，想试这个地形", "i"), ("先往内挪一点，把营火放在更开阔处", "y")]),
        ("第一次打开新地图，思想者还没找灵感。你会先放营火吗？", "KIT PLAY",
         [("先放，尽快让村庄有个落脚点", "q"), ("先逛起点周围，选定位置再放", "w")]),
    ]),
    ("思想者找灵感", "从看近处、探远处和科技取舍中展现玩法。", [
        ("思想者看到一处灵感点，附近的村子还没多少房。你的第一步是什么？", "KIT DEV HOME",
         [("先去灵感，想知道这局会刷到什么", "w"), ("留在营地把能造的房先补上", "y")]),
        ("已经打开一处移动类灵感。菜单还有被动能力可拿，你偏向哪个？", "COMM DEV",
         [("选新的移动科技，试一种过地形的方式", "i"), ("选被动，让村子按当前办法继续", "y")]),
        ("屋舍科技已经备着，地图另外一侧又出现灵感。今天先忙哪头？", "KIT DEV PLAY",
         [("拉思想者去看新灵感会给什么", "w"), ("先把已经知道的几栋房建起来", "q")]),
    ]),
    ("过水和邻居", "用游戏内探索与建设选择互相联通的方法。", [
        ("对岸有灵感点，本局已经能造桥也能用船。你先试哪个？", "KIT DEV",
         [("建桥，让两边以后还连得起来", "y"), ("坐船过去，先看对岸有什么", "w")]),
        ("这次地图刷到了能骑的睡莲。旁边还有焕新的陆地块可逛，你先去哪？", "NEWS KIT",
         [("坐睡莲，亲自试试新走法", "i"), ("先在岸上看看地貌怎么连起来", "p")]),
        ("隔水的另一片地已经看得到。现在手头还缺建设它的科技，你怎么安排？", "KIT PLAY",
         [("去别处找灵感，等能过水了再去", "w"), ("先在营火周围把这边的村子做起来", "y")]),
    ]),
    ("住处和食物", "在游戏内住所、成长和生产菜单中安排资源。", [
        ("刚到营火边，资源只够先放一座房或一处食物设施。你先造哪个？", "PLAY COMM HOME",
         [("先放房，给之后新住民腾地方", "g"), ("先做食物设施，再看要添多少住民", "y")]),
        ("学到了新房型，老房型也还能接着盖。你准备在哪种上多花些材料？", "HOME NEWS DEV",
         [("试新房型，看村子的布局会怎么变", "b"), ("沿已有布局，用顺手的老房型", "q")]),
        ("这局已有住处，食物也做出来了。你下一步先看哪里？", "HOME COMM KIT",
         [("看看现在的住民还能不能多安排一点", "g"), ("去天边那处灵感点，找之前没用过的科技", "w")]),
    ]),
    ("办节之前", "比较把村庄日常留住、专门准备节庆和试有趣效果。", [
        ("用 Sumac 时，召蜗牛的节庆已经能办。你会先开一回吗？", "SUM DEV",
         [("先开，想看看蜗牛真的会怎样出现", "i"), ("先留着，眼下把村子的房和物资弄齐", "y")]),
        ("这回的节庆需要凑够人，住民还分在两边。你先做什么？", "COMM DEV",
         [("让村民先往节庆地点集合", "o"), ("暂缓节庆，先把建设手头那块做完", "q")]),
        ("这一局的任务不急，你更想先看看哪件事？", "DEV KIT PLAY",
         [("思想者带的特别节庆是什么样", "c"), ("营火周围新房准备怎么铺开", "b")]),
    ]),
    ("因果点要用在哪", "用确实存在的局间解锁、换图或同角色重试。", [
        ("回到 Skyloft，有因果点可以买科技。你会现在换，还是先开一局？", "KIT STORE PLAY",
         [("换个没见过的科技，想在后面刷到它", "c"), ("先开一局，拿现有科技多练一次", "t")]),
        ("Skyloft 上已开了另一位思想者。下一局你想让谁带村子？", "KIT DEV SUM",
         [("用新面孔，看看另一套开始有什么", "i"), ("用熟悉的思想者，继续练这一套", "g")]),
        ("上局挑战刚结束，Skyloft 能重新挑地图和任务。你怎么开？", "KIT STORE",
         [("回熟悉的地图，把刚才的问题改一改", "t"), ("选没玩熟的地图，想看新地形", "w")]),
    ]),
    ("路上的东西要不要拿", "用本体收集、地点和任务之间的空档作决定。", [
        ("这局发现了染料罐，眼前还有一处灵感。你先处理哪个？", "DYE KIT",
         [("先把染料带回去，补一套村庄配色", "a"), ("走向灵感点，先把这局的科技打开", "g")]),
        ("村边有一处 1.2 新加的兴趣点，挑战目标也还有事没做。你先去哪里？", "NEWS KIT",
         [("绕过去看看会遇到谁或什么东西", "w"), ("沿着本局挑战，把还没做好的补上", "q")]),
        ("设置里可以重播开场，下一轮也能开始。你会先做什么？", "NEWS KIT",
         [("回看一次开场，留意当时没看的画面", "a"), ("先开新地图，看看又有什么可以发现", "w")]),
    ]),
    ("新地图怎么适应", "通过地形图和复盘规划表达玩家的选择。", [
        ("新一局点到冰脊地形。开了以后你更想先做什么？", "NEWS KIT",
         [("让思想者逛逛，看什么地方能过去", "w"), ("先在起点根据空地安排营火和住处", "y")]),
        ("这次地图提示有涨潮修饰。你更愿意先看哪儿？", "NEWS KIT PLAY",
         [("看看能盖房的高地能留多少空间", "y"), ("沿水边走走，认一下今天的地图", "w")]),
        ("已经见过这张图一次，再开后发现岩壁和空地换了。你怎么选？", "NEWS KIT",
         [("把第一次的基本布局再试一遍", "t"), ("跟着新地形重新想一个开局", "i")]),
    ]),
    ("记得第一团火", "从成形的房舍、地形和村民活动中选最清楚的体验。", [
        ("回想第一局，星星点点的屋子围到营火边时，你最记得什么？", "PLAY KIT HOME",
         [("屋子一点点有了自己摆出的轮廓", "a"), ("营火空地从空到终于有小村的样子", "g")]),
        ("从没房到开始有住民，哪一下记得更清楚？", "HOME COMM PLAY",
         [("第一个新面孔从房里出来", "o"), ("自己终于弄顺了房、食物和人数", "y")]),
        ("还记得一张局里反复出现的地貌吗？你最想留下哪片？", "KIT NEWS DEV",
         [("看着近岸和树林在风里有变化", "a"), ("走过以后才知道多出一片新地方", "w")]),
    ]),
    ("喜欢哪种思想者", "以可回忆的角色专长、开局和特殊节庆区分。", [
        ("回想 Sumac 的入门局，最有感觉的是哪一刻？", "SUM DEV",
         [("第一套营火和住处分得清楚", "g"), ("办节看到那只大蜗牛的时候", "i")]),
        ("玩过几个思想者之后，哪样会让你想念一位？", "DEV KIT",
         [("认得出他每次开的节庆和村子气质", "r"), ("想再试一次那套起始资源和科技", "b")]),
        ("去过 Skyloft 多次，什么最经常让你在那儿多待一会儿？", "KIT NEWS",
         [("他们在那里聊起前几局的经历", "o"), ("翻翻下一局能带走的新安排", "q")]),
    ]),
    ("一局里发现了什么", "从游戏内配色、灵感和特有地貌回忆乐趣。", [
        ("染料罐终于带回营火，你事后最记得哪个部分？", "DYE PLAY KIT",
         [("找到当时还缺的那罐染料", "c"), ("村落换上颜色后真的变了个样", "a")]),
        ("最喜欢的一次灵感出现时，你记得的是哪边？", "KIT DEV",
         [("走到眼生的地带才遇见它", "w"), ("选了意外的科技，接下来的村子变了", "i")]),
        ("回想建桥接起两岸，一下最有满足感的是什么？", "KIT DEV",
         [("原本分开的小村连起来了", "y"), ("终于能走去原来只能远看的地带", "w")]),
    ]),
    ("下次再开什么", "从具体解锁与地图、过程偏好中选重玩理由。", [
        ("如果回到 Skyloft 再挑一局，哪一项最想带进下回？", "KIT DEV STORE",
         [("开一个还没试过的挑战", "q"), ("换个思想者，看看原来的地图会怎么玩", "i")]),
        ("新一局你更想补回哪段经历？", "NEWS KIT",
         [("去以前略过的兴趣点多看一眼", "c"), ("找一块合意的地，把村子按想要的样子盖出来", "b")]),
        ("完成了这次村庄挑战，结算出来时你最想记下什么？", "STORE KIT PLAY",
         [("已经能挑什么新科技和地图", "c"), ("这次怎么用本来不起眼的灵感把村子办起来", "f")]),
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
            'interpretation_boundary': "选择仅描述你对游戏内村落、角色、地貌或探索的偏好。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.kainga-seeds-of-civilization", "海岸桃源：文明之种", ["steam-1269710"],
    "Erik Rempen 与 Silk Softworks 的 Steam 1269710 Windows 正式本体。采用思想者、村庄、局间休息区 Skyloft、灵感、因果点及本体已发布的地貌与收藏。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2022-12-06 正式版，Steam 公开 build 25706363（2026-10-04），核过 1.2 和开发者 1.2.30 更新。包含简体中文界面。",
           "题目限虚构的村落运作、选址界面、随机灵感、节庆和美术。未混《ShantyTown》、服饰支援包、原声集或未发布机制。",
           "1.2 新的浮叶、重播开场及地图变化都有旧本体场景可在同题位更换。",),
)]
