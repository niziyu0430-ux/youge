from question_authoring import SIGNALS, pack


PREFIX = "CHAKAK"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式 PC 商品", "https://store.steampowered.com/app/1340260/Labyrinth_of_the_Chaka_King/", "official_store", "Windows、语言、姐妹故事、面向单人、50 余房与收集。", "Steam 手机浏览可能显示时区差异。"),
    reference("BUILD", "SteamDB Windows 与官方中文商品名索引", "https://steamdb.info/app/1340260/depots/", "community_reference", "公开 build 9569674、简繁中文名称和分发目录。", "仅定位 PC 应用与投放记录。"),
    reference("NAME", "Steam 官方发行商商店条目索引", "https://store.steampowered.com/search/?l=schinese&publisher=Waku+Waku+Games", "official_store", "《查卡王的迷宫》是正式简中文商品名。", "此搜索结果为发行商清单，玩法见商店正条。"),
    reference("PUBLISH", "Waku Waku Games 游戏介绍", "https://www.wakuwakugames.com/chakaking", "official_documentation", "查卡王国忽然消失、考古姐妹、妹妹操控，姐姐给提示、移动方块、房间遗物。", "两平台介绍共有内容，具体 PC 规则按开发说明和实玩。"),
    reference("NEWS", "Studio Dragonet 官方 Steam 更新", "https://steamcommunity.com/app/1340260/allnews/", "official_documentation", "已有房名和缩略图的重选、手柄和键盘提示自动切换、已上线简繁语言。", "PC 专用菜单截图信息。"),
    reference("CREATOR", "开发者 Steam 和 Switch 版访谈", "https://game.creators-guild.com/g4c/interview-indiegames-20220503/", "official_documentation", "PC 跟随 Steam 语言、部分房间双路线和解谜／操作的选择。", "只使用开发者明确确认的多种可解路径，不假定每关都行。"),
    reference("PCPLAY", "Steam PC 实录第 6 集", "https://www.youtube.com/watch?v=nGJZjPoSZ0g", "firsthand_gameplay", "从 61 号房至通关的 Steam 单屏方块谜题及房间流程。", "作为后段布局与操作佐证，不要求玩家玩到 61。"),
    reference("RULE", "日语游戏目录的规则实测", "https://w.atwiki.jp/gcmatome/pages/9140.html", "community_reference", "导灯、键与悬空门、能传递的方块、收藏要携带出门、可重试、通信。", "机制与开发者介绍和 Steam 实机互证，不用 Switch 特有变化。"),
    reference("ACH", "Steam 官方成就页", "https://steamcommunity.com/achievements/1340260", "official_documentation", "通关与收齐为不同的目标。", "成就不是参与条件。"),
]


SLOTS = [
    ("导灯第一次要往哪", "比较提前推算、动手辨识和读姐姐提示。", [
        ("看得见钥匙，导灯前摆着两块方块。你打算从哪里试？", "PUBLISH RULE PCPLAY",
         [("先看两块各会滑到哪，再动手", "p"), ("先推近处一块，看发生了什么", "i")]),
        ("一进单屏房间，姐姐说了几句，眼前还有几块能动的方块。你先做什么？", "PUBLISH RULE",
         [("听完姐姐再判断第一块怎么动", "s"), ("先用导灯试一块最容易碰到的", "t")]),
        ("导灯推出的方块一路往前。还有一块没动，你想怎么用它？", "RULE PCPLAY",
         [("等第一块停下，再按结果动第二块", "f"), ("提前想好两块最后的位置，再动第二块", "p")]),
    ]),
    ("拿到钥匙以后", "从明确的通关目标、平台验证和观察整房布局出发。", [
        ("钥匙已经拿到，空中的门前还没有落脚处。你准备先做什么？", "RULE PCPLAY",
         [("用导灯给门下对上一块方块", "y"), ("先试一试调整到门下的那条跳跃路线", "t")]),
        ("门已经能进了，角落还看得见遗物。你会直接出去吗？", "STORE RULE",
         [("先出门，把这间通了再说", "q"), ("留在里面试试，把遗物也一起带走", "c")]),
        ("想拿钥匙的路马上能跳过去，旁边的方块也能搭个落脚处。这间你怎么过？", "RULE CREATOR",
         [("先按熟悉的跳法试过去", "t"), ("移动方块，给自己多留一块踏板", "y")]),
    ]),
    ("方块挤成一团", "比较调整布局、重试和临场判断。", [
        ("方块滑到墙边后推不回来了。这间还没出去，你现在怎么办？", "RULE PCPLAY",
         [("从暂停菜单重试，换个顺序", "t"), ("先看看剩下的方块够不够走通", "i")]),
        ("能动的方块前还有另一块。你想先弄清楚什么？", "RULE PCPLAY",
         [("先看光球能不能把移动传过去", "p"), ("先不试那两块，去看门下还有没有位置", "w")]),
        ("两块会移动的方块眼看要碰上。你还要继续动第三块吗？", "RULE PCPLAY",
         [("先等，看看相碰后停在哪里", "f"), ("去另一侧试第三块，不等那边的结果", "i")]),
    ]),
    ("遗物要带出去", "区分先看结局、互证线索和收藏优先。", [
        ("有些遗物拿到还要顺利出门才算。已经捡到一件，你最先看哪里？", "RULE PUBLISH",
         [("回看出口，想带这件一次走完", "c"), ("先站在原地想一遍方块的顺序", "p")]),
        ("收藏里一条旧记忆提到了还没拿的东西。你怎么找？", "RULE PUBLISH",
         [("按那条记忆重进相关房间", "p"), ("先往前走，沿途自己发现新的遗物", "w")]),
        ("目前已经能继续去新房间，旧房间还漏了东西。空了一会儿，你去哪？", "NEWS RULE STORE",
         [("从标题页回到老房间补那件遗物", "c"), ("先接着走，看看姐妹到了哪里", "s")]),
    ]),
    ("用标题页重回房间", "从已开放房名和缩略图识别布局并决定是否重练。", [
        ("选房间时看得到缩略图。你回去会按哪种线索选？", "NEWS RULE",
         [("看图认回漏了宝物的布局", "c"), ("按房名找没弄懂的那一间", "p")]),
        ("这一间已经通过，今天只够再玩一间。你从标题画面选哪间？", "NEWS RULE",
         [("选这间，把刚找到的走法再走一次", "t"), ("从离开时的进度继续，看看下一间", "w")]),
        ("刚看完姐姐的通话，出了那个房间。你现在打算怎么用剩下的时间？", "PUBLISH RULE NEWS",
         [("接着往前，等下一段通话", "s"), ("回标题页选旧房，把布局再看清楚", "p")]),
    ]),
    ("需要重来的一刻", "用真实再试机制比较完整计划、迭代和再次识别。", [
        ("同一处已经跳空两次，房间可以重试。你第三次想改什么？", "CREATOR RULE",
         [("保留原路线，只重新练那一下跳跃", "t"), ("先挪方块，把那一跳变短些", "y")]),
        ("一间房的门开了，去门的办法还没想顺。你继续吗？", "RULE PCPLAY",
         [("沿手上已有的方块先试到门前", "i"), ("先停一会儿，从钥匙位重新看整间", "p")]),
        ("进房后第一步就把方块推到不想要的位置。你怎么办？", "RULE",
         [("从暂停菜单重来，把第一步换掉", "t"), ("继续看看，能不能用其余方块补回来", "i")]),
    ]),
    ("手柄和键盘之间", "用 Steam PC 的提示与操控变化考察学习习惯。", [
        ("你刚换过手柄，游戏里的提示图标也改了。你先用哪套？", "NEWS",
         [("先用手柄走完这一间，熟悉图标", "t"), ("切回键盘，沿用已经顺手的操作", "q")]),
        ("方块会慢慢滑，妹妹还得跟上。你会在哪一步开始试？", "RULE CREATOR",
         [("先看它停在哪，再决定从哪边跳", "p"), ("在能落脚的位置试着跟上方块", "t")]),
        ("进了个偏重跳跃的房间。前一个房间的导灯用得更顺，你想怎样接着玩？", "CREATOR RULE NEWS",
         [("就练这个房间的几个落脚点", "t"), ("先回熟悉的房间，把导灯和跳跃接顺", "f")]),
    ]),
    ("走谜题还是跟人", "借对话、视觉和游戏规则选择现在关注的内容。", [
        ("姐姐在通信里说起古王国的谜团。你想先关注什么？", "PUBLISH RULE",
         [("接着听她对遗迹的想法", "s"), ("先记住钥匙、门和能动的方块", "p")]),
        ("通门有两种走法，一种靠跳跃，一种先动方块。你更想先试哪个？", "CREATOR RULE",
         [("直接用顺手的跳跃试一遍", "t"), ("先用导灯把落脚点排出来", "y")]),
        ("这次只想玩几分钟。标题页的收藏和已到过的房间都能看，你先开哪边？", "RULE NEWS STORE",
         [("看收藏里国王或居民留下的话", "s"), ("挑一个之前到过的房间再走一次", "i")]),
    ]),
    ("姐妹对话留下什么", "在实际叙事体验中区分世界观、合作和反差。", [
        ("回想姐妹发现地下入口那一刻，你先想起什么？", "PUBLISH STORE",
         [("两位考古学者终于碰到传说里的迷宫", "s"), ("从外面进去后，画面只剩一间间房", "a")]),
        ("你对姐姐的几次通信有印象。最想回听哪种？", "PUBLISH RULE",
         [("她猜查卡王国去了哪儿的时候", "s"), ("妹妹在忙解谜、她却聊别的那几次", "o")]),
        ("妹妹出门后又和姐姐说上话了。回想这件小事，你最记得哪一点？", "PUBLISH RULE",
         [("又能听到这两个人相处时的口气", "o"), ("终于走完一个房间，能放下手里的谜", "q")]),
    ]),
    ("最先想到的方块", "从可见动画、推理过程和练习得到的满足回顾。", [
        ("想起第一次用导灯改变房间，记得最清楚的是哪一下？", "PUBLISH RULE PCPLAY",
         [("方块突然动起来，改变了原来画面", "f"), ("自己意识到它可以变成脚下的一格", "p")]),
        ("回想方块把运动传到另一块，哪一点最想再体验？", "RULE PCPLAY",
         [("一块接一块顺着推过去的画面", "a"), ("看懂规则后，再用它解一个新房间", "p")]),
        ("有扇门脚下得有方块才能进去。想到过门那次，你先记得什么？", "RULE PCPLAY",
         [("最后站上自己弄好的那块方块", "y"), ("试了几次之后，终于把那一跳接上", "t")]),
    ]),
    ("留给古王国的东西", "用收藏和房间完成两种真实目标回顾。", [
        ("拾到第一件查卡遗物以后，你最喜欢它给哪一种回报？", "RULE STORE",
         [("它真的出现在收藏里，有了件能翻的东西", "c"), ("它讲了查卡王国的一小段往事", "s")]),
        ("回想那些没点亮的收藏，你更愿意回头看什么？", "RULE NEWS ACH",
         [("找提示，把漏的那一件拿出来", "c"), ("挑一个有趣的房间把它重新解开", "p")]),
        ("打一段迷宫之后，你更舍不得丢下哪种进度？", "PUBLISH ACH NEWS",
         [("慢慢收齐的遗物和旧记忆", "c"), ("已经走过、在房名里还能选出来的那些房间", "g")]),
    ]),
    ("还想再打开哪一间", "借熟练、风格与剧情决定一趟实际重玩。", [
        ("再进一间旧房，你更想重来什么？", "NEWS CREATOR RULE",
         [("试一条当时没想到的过门方法", "i"), ("按已经顺手的方法再走一遍", "t")]),
        ("还记得最有印象的一关吗？你愿意为了什么再打开它？", "PUBLISH RULE PCPLAY",
         [("再看一次出门后的姐妹对话", "s"), ("再看看方块摆好时那幕单屏布局", "a")]),
        ("如果以后再开《查卡王的迷宫》，哪件事最能让你继续走？", "STORE PUBLISH RULE",
         [("还想弄明白查卡王国留下的谜", "s"), ("还想试从没解过的方块组合", "p")]),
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
            'interpretation_boundary': "这些题反映游戏里解谜、练习和收集的取向。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.labyrinth-of-the-chaka-king", "查卡王的迷宫", ["steam-1340260"],
    "Studio Dragonet、Waku Waku Games 的 Steam 1340260 Windows 正式单人作品。使用 PC 的考古姐妹、导灯谜题、房间重选和收藏。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 2020-07-16 UTC 发售，2022-10-01 公共 build 9569674。Windows 64 位，发行商标注简体和繁体中文界面及字幕。",
           "查卡王国姐妹称为妹妹和姐姐，题面用导灯描述游戏中的魔法光球。基础谜题不依赖后段房间、成就和罕见收藏体验。",
           "开发者说明部分 Switch 房间难度和过场与 Steam 不同。未移植关卡解法，使用同版共同可见的虚构游戏机制。",),
)]
