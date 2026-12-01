from question_authoring import SIGNALS, pack


PREFIX = "GAMES487"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "开发者官方 Steam 简中现行介绍", "https://store.steampowered.com/app/3148210/99_Games_Puzzle_Action_Strategy_Simulation_Casual_Roguelike_Shooter_Rpg_More/?l=schinese", "official_store", "本体离线；具名子游戏贪吃蛇、怪兽消消乐、汽车巴士站、合成大西瓜、消灭星星、家居设计、家庭农场、掉落高塔、造车、连连看、泡泡龙、麻将、木块。", "只采用明确列名与已有画面；不把另一独立原作当作子游戏内容。"),
    reference("version", "Steam 正式 Windows 公版", "https://steamdb.info/app/3148210/depots/", "community_reference", "Windows public Build 25730568。", "不混同名手机合集。"),
    reference("config", "官方 Steam 分发启动配置", "https://steamdb.info/app/3148210/config/", "community_reference", "Windows 启动 `game/Offline Games.exe` 接一体菜单。", "无独立游戏 App。"),
    reference("sort", "开发商水排序实装公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1845383656388383", "official_documentation", "发布加入 Magic Water Sort；简中商店为水排序。", "只问界面分流颜色。"),
    reference("screw", "开发商解螺丝实装公告", "https://steamdb.info/patchnotes/25730568/", "official_documentation", "已发 PC 公共更新加入 Screw Puzzle。", "仅游戏彩色螺丝，不涉及现实工具。"),
    reference("count", "同 App 玩家目录实数记录", "https://steamcommunity.com/profiles/76561199069207369/recommended/3148210/", "firsthand_gameplay", "2026-09 当期看到 53 项并使用离线合集。", "后来加入新作品；精确数字不是现版题目事实。"),
    reference("play", "同 App 玩家实玩目录、语言与点选", "https://steamcommunity.com/id/zhao-xiaogou/recommended/3148210/", "firsthand_gameplay", "同菜单取子游戏、巴士用点选，窗口大小和语言适配因项目不同。", "评价文字不影响题意；不假设所有项目都有保存或相同设置。"),
    reference("menu", "官方截图：统一菜单的子游戏卡片", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3148210/28f2852f8367a5c823b2f7e700d7413b362ed1b9/ss_28f2852f8367a5c823b2f7e700d7413b362ed1b9.1920x1080.jpg", "official_documentation", "巴士、家居、农场、跳舞、掉落高塔、造车、消除、合成、贪吃蛇及其他入口。", "只就可见卡片，不外推数量。"),
    reference("three", "官方截图：巴士、水果、星星", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3148210/bb3a6cefc346bea265f23b0b0fabfc1b47cf39b8/ss_bb3a6cefc346bea265f23b0b0fabfc1b47cf39b8.1920x1080.jpg", "official_documentation", "巴士同色乘客、圆水果碰合、星星的颜色与步数。", "不猜结算评级之外的机制。"),
    reference("time", "官方截图：怪兽配对和舞蹈", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3148210/2beadbe300e4c7f2e03582223d05e83df2c37bfd/ss_2beadbe300e4c7f2e03582223d05e83df2c37bfd.1920x1080.jpg", "official_documentation", "卡片般的怪兽、三张匹配、舞蹈方向箭头和表现提示。", "可写游戏中练习方式，不声称导入歌曲。"),
    reference("snake", "官方截图：贪吃蛇", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3148210/15664f2f71fdf138ab0276d73121f3f726d9923f/ss_15664f2f71fdf138ab0276d73121f3f726d9923f.1920x1080.jpg", "official_documentation", "皮肤、场地、计时、分数与排行画面。", "榜单不推作在线多人。"),
]


SLOTS = [
    ("打开合集先点什么", "在真目录的卡片与独立小玩法中形成直接取舍。", [
        ("目录里同时能点《汽车巴士站》和《掉落高塔》。你先开哪张卡？", "menu store",
         [("排同色乘客坐巴士", "y"), ("试试能把箱子搭几层", "k")]),
        ("只想在合集里玩几分钟，你会点哪张卡？", "menu store",
         [("《连连看》，先连一对相同图案", "p"), ("《音乐节奏大师》，跟箭头动一轮", "f")]),
        ("看到《家庭农场》和《家居设计消消消》。你先玩哪个？", "menu store",
         [("开一块地看看能种什么", "b"), ("消一轮，看看能改哪个房间", "a")]),
    ]),
    ("颜色和位置怎么取舍", "用不同主机制切换，避免预设同一玩法。", [
        ("《汽车巴士站》里有两个能先点的人。你会怎么选？", "store three play",
         [("先补齐快凑满那辆车的颜色", "q"), ("先理顺人还比较多的那一色", "y")]),
        ("《水排序》里还剩一只空瓶。你打算怎么用？", "sort store",
         [("先留作临时挪动的地方", "y"), ("先拿来凑满一种颜色", "q")]),
        ("《怪兽消消乐》还差一张同样的卡。你会先做什么？", "store time",
         [("先看全场，找缺的那张", "p"), ("先配另一组已经看出来的", "f")]),
    ]),
    ("留一步还是马上合", "真实的摆放、合并与叠加玩法。", [
        ("《合成大西瓜》里两个相同的水果离得不远。你怎么放下一个？", "three store",
         [("先试把那两个碰在一起", "b"), ("先把水果落到还比较空的一边", "y")]),
        ("《木块消除》里这块能补一行，也可以给旁边留空。你放哪儿？", "store",
         [("放到能立刻消一行的位置", "f"), ("先留中央空位给之后的形状", "y")]),
        ("《掉落高塔》这一层已经有点偏。你准备怎么放下一箱？", "menu store",
         [("等更接近中间再放", "t"), ("先落下一箱，看还能不能接着堆", "i")]),
    ]),
    ("清一组还是看整块", "让早期玩家能在明白目标后选择眼前反馈或后续图面。", [
        ("《消灭星星》里有两团可点的同色星。你先点哪团？", "three store",
         [("先点大片，看看分数能涨多少", "k"), ("先点卡在中间的小团，把位置理开", "y")]),
        ("《泡泡龙》上方刚好有两颗同色泡泡。你先打哪边？", "store",
         [("先补上第三颗，消掉这组", "f"), ("先试试能让更多泡泡掉下来的位置", "p")]),
        ("《麻将对对碰》摆着好几对相同的牌。你会先做什么？", "store",
         [("先收掉眼前马上能取的一对", "f"), ("先找移走后能露出别的牌的一对", "p")]),
    ]),
    ("做完局里还做什么", "保持已确认的农场、装修与造车清晰行动。", [
        ("《家居设计消消消》已经清完一局，能量可以用来装修。你想先做啥？", "store menu",
         [("回房间选要改的地方", "a"), ("继续玩一局，再一起改", "g")]),
        ("《家庭农场》想开一块新田，但眼前也有已开好的地。你先做哪边？", "store menu",
         [("再开一块地，看看能怎么安排", "b"), ("先把现在这片田种上", "y")]),
        ("《疯狂造车场》能替换车上配件。你先怎么玩？", "store menu",
         [("只换一件，试试这次有什么不同", "i"), ("先用现在的车再过一关", "t")]),
    ]),
    ("练节奏还是换机柜", "比较音游、蛇、搭箱子玩法中的实际习惯。", [
        ("《音乐节奏大师》刚开始出箭头，你先想练哪件事？", "store time",
         [("盯箭头，把方向按对", "t"), ("跟音乐听拍子，再对上箭头", "a")]),
        ("《掉落高塔》堆得比上次高。结束这一局后怎么安排？", "store menu",
         [("接着再来一次，想超刚才的层数", "k"), ("回目录换个不太一样的玩法", "w")]),
        ("《贪吃蛇》能换皮肤，上一局分数也还有进步。你先选什么？", "store snake",
         [("换一个喜欢的皮肤再玩", "a"), ("留着原来的，先看看能多得几分", "k")]),
    ]),
    ("收集图块的方式", "使用已发行解谜，比较分类、路线和摆法。", [
        ("《解螺丝》刚打开，几种颜色还没归好。你从哪组开始？", "screw store",
         [("从快凑齐的一色开始", "q"), ("先看哪只先移开比较好整理", "p")]),
        ("《连连看》里两个同样图案隔着好几格。你会先干什么？", "menu store",
         [("先看两张之间有没有可连的线", "p"), ("先消眼前确实能连的一对", "f")]),
        ("《怪兽消消乐》前面几组已经凑齐。这时你会先做什么？", "store time",
         [("先找哪些怪兽还少一张", "y"), ("先清掉另一组，看看能露出什么", "i")]),
    ]),
    ("从菜单换种节奏", "用真实玩的不同机柜和一次局内选择作对照。", [
        ("你刚在《汽车巴士站》排完一辆车。你是接着排，还是换个游戏？", "three menu",
         [("在原地把下一种颜色也排好", "t"), ("回目录试试《合成大西瓜》", "w")]),
        ("《贪吃蛇》这局时间还没结束，离想要的分数差一些。你会干什么？", "snake store",
         [("多找点能增加分数的东西", "k"), ("尽量按原来的节奏玩到结束", "t")]),
        ("在《家居设计消消消》刚改完一点，下一步你想做什么？", "store menu",
         [("先看看改动以后的房间", "a"), ("再去消一局，给下次留能量", "g")]),
    ]),
    ("先想起目录哪一块", "用可见玩法和实际不同子游戏形成真实回顾。", [
        ("说到合集那个一体目录，你先想起哪张卡？", "menu store",
         [("《汽车巴士站》彩色小人那张", "y"), ("《掉落高塔》缩略图里的箱子", "a")]),
        ("玩放松类游戏时，你更想起哪一段？", "store three",
         [("《合成大西瓜》两个圆水果碰合", "f"), ("《消灭星星》一片相同颜色消掉", "a")]),
        ("你更愿意回看哪类界面？", "time menu",
         [("几种怪兽卡混在一起的棋盘", "p"), ("角色随箭头跳舞的画面", "a")]),
    ]),
    ("实际玩顺手的一步", "让可替换的子游戏体验对上熟悉动作。", [
        ("回想《掉落高塔》，你更容易记住什么？", "store menu",
         [("刚好落在中间的那一下", "t"), ("终于叠到比之前更高的位置", "k")]),
        ("回想《汽车巴士站》，你印象深的是哪一步？", "three play",
         [("开始留意每一种颜色排在哪", "y"), ("看到坐满的一辆车开走", "f")]),
        ("在《水排序》通关后，最记得哪种过程？", "sort store",
         [("终于把最后一种颜色放进同瓶", "g"), ("一直剩个空瓶来回挪，还能继续想", "p")]),
    ]),
    ("成组消除和变化的喜好", "使用确证实物或画面做回顾。", [
        ("想起《怪兽消消乐》，哪一步更有意思？", "time store",
         [("从相像的怪兽里认出完全一样的", "p"), ("找齐第三张时整组收起来", "f")]),
        ("《木块消除》有好几种形状，玩过后你比较怀念哪一刻？", "store",
         [("凑齐整行，一口气清完", "f"), ("手上的形状刚好嵌进留下的位子", "b")]),
        ("回到《家居设计消消消》，你最愿意继续哪一部分？", "store menu",
         [("继续熟悉的三消盘面", "t"), ("用攒下来的能量改另一个房间", "a")]),
    ]),
    ("还想点进去的地方", "用实际农场、赛车和离线快开体验反思。", [
        ("只挑一款合集中玩过的模式回去，你想做哪件事？", "menu store",
         [("回《家庭农场》，再开一片地", "b"), ("回《疯狂造车场》，再换种搭法", "i")]),
        ("下次离线打开合集，你第一个会找哪块？", "store menu snake",
         [("找《贪吃蛇》，试试爱用的皮肤", "a"), ("找《连连看》，接几对简单图案", "h")]),
        ("玩过归类和消除后，你会回哪一边？", "sort screw menu store",
         [("回《解螺丝》，把颜色理清楚", "y"), ("开《麻将对对碰》，试着把桌子清空", "q")]),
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
            'interpretation_boundary': "仅用中英文目录同义的已发布子游戏和本体操作；问拼图、排队、摆放、颜色、音画与游戏机柜的选择。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.99-games-offline-collection", "99 Games", ["steam-3148210"],
    "Chongqing Xishou Technology 的 Steam Windows《99 Games》一体离线合集（App 3148210，2026-03-24，公开 Build 25730568）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 只启动同一目录应用，目录卡片是子游戏入口，不为同名模式虚构独立 App。",
           "官方简中说明列举部分作品，已有同 App 实玩者的 2026 年 9 月批次计数和之后的新增公告。当前名称中的 99 不能核实为同版实际全量，因此题面不承诺总数量。",
           "未玩过的玩法用每槽另外两个已发行子游戏情境替换；塔防或武器题面不进入此包。",),
)]
