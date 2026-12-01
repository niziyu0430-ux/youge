from question_authoring import SIGNALS, pack


PREFIX = "NINJA508"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式简中本体", "https://store.steampowered.com/app/3764970/_/?l=schinese", "official_store", "Windows、正式名、简中、新东京、驴之道、宗师、神灵、服饰和调节", "不采用商店表现措辞作为现实行为"),
    reference("LIVE", "Amber 正式发行公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1841579228665674", "official_documentation", "正式版地区、关卡、任务、隐藏服饰和秘密", "不要求全通"),
    reference("FAQ", "发行团队正式版答疑", "https://steamcommunity.com/app/3764970/allnews/", "official_documentation", "正式版过程、局内道具、各次随机、永久升级与外观", "新闻旧试玩另辨"),
    reference("PC", "正式 Steam PC 实玩记录", "https://digitalchumps.com/mexican-ninja-pc-review/", "firsthand_gameplay", "新东京、场景、驴之道长期数值、独立技能树、服饰支线", "不复制街斗打法"),
    reference("REVIEW", "Steam 正式 Windows 体验记录", "https://steamcommunity.com/id/finalbossproject/recommended/3764970/", "firsthand_gameplay", "Mero Mero 宗师、西语和英语、角色出场、永久节点和不同风格", "不搬玩法建议或具体按键"),
    reference("HUB", "游戏实玩回收场和开局记录", "https://mexicanninja.wiki/guides/getting-started/", "firsthand_gameplay", "返回回收场、游戏内商店和新局、分数、金币与当局奖励", "只采用核实界面，不带任何打法"),
    reference("OUTFIT", "实玩服饰的前后局关系", "https://mexicanninja.wiki/tier-list/outfits/", "community_reference", "正式局外服饰、选装备、部分支线外观", "不使用赌局和未核特定服饰能力"),
    reference("BUILD", "Windows 当前公开分支", "https://steamdb.info/app/3764970/depots/", "community_reference", "默认 Build 25041820", "不推断额外玩法"),
]


SLOTS = [
    ("第一次回到落脚点", "开局一路失败与下一次开始的真实节点", [
        ("第一趟回来，回收场里的宗师已经在。你先去做什么？", "HUB STORE",
         [("去看看驴之道能开哪项", "g"), ("马上开下一趟，看看街上还会遇到什么", "w")]),
        ("通道能接着开下一次，手里也有上次攒的金币。你先办哪个？", "HUB FAQ",
         [("把一项能带到下次的成长点上", "g"), ("先不花，开下一趟看看", "i")]),
        ("停在回收场，附近有下一趟的入口，也能和宗师说话。你先选哪边？", "STORE HUB",
         [("先听宗师说一段", "o"), ("先进新东京的街路", "w")]),
    ]),
    ("驴之道的第一笔", "永久菜单里面的选择", [
        ("刚攒够驴之道树的一项。你会先开哪种？", "STORE PC HUB",
         [("先买能立刻感觉到差别的属性", "g"), ("先开一项自己想试的游戏能力", "i")]),
        ("驴之道里有熟悉的方向，还有没看过的节点。你先读什么？", "STORE PC",
         [("看看现在这支再点下去会开啥", "y"), ("翻另一支，看看自己的路能否换一换", "i")]),
        ("要再游一趟，手里有一小笔游戏金币。你怎么安排？", "FAQ HUB PC",
         [("这次就用掉一笔做永久成长", "g"), ("先攒着，等更想点的那一项", "y")]),
    ]),
    ("这一趟新拿到的东西", "神灵馈赠和当局卡片玩法", [
        ("新东京这一趟出现一个没见过的神灵选项。你会先怎么挑？", "STORE FAQ",
         [("留着这趟已经顺手的搭配", "t"), ("选个新效果试一下", "i")]),
        ("两份局内馈赠都能拿，一份接现有选择，一份能另开一种玩法。你先选哪个？", "FAQ STORE",
         [("接上这趟已经有的效果", "b"), ("挑不熟的那一份试试", "i")]),
        ("神灵选择已经出现，这趟刚走到一半。你第一眼先看什么？", "STORE FAQ",
         [("它给当局多出哪项能力", "p"), ("是不是我还没听过的那位", "o")]),
    ]),
    ("衣柜怎么用", "任务、外观和收藏", [
        ("新服装刚解到手，旧的也玩得很顺。下次出门穿哪套？", "STORE OUTFIT",
         [("先用新服装看出场画面", "a"), ("仍穿熟悉的继续开局", "h")]),
        ("在回收场里想到有个支线会给外观。你打算先做什么？", "LIVE PC OUTFIT",
         [("这趟留时间去完成支线", "c"), ("先照自己的进度继续主线", "s")]),
        ("如果先选衣服、再开一趟新东京，你会挑哪种样子？", "STORE FAQ",
         [("挑一套最像自己心里这个忍者", "r"), ("换个没穿过的颜色款式", "a")]),
    ]),
    ("下一次还走同一条吗", "早期重开与区域继续", [
        ("上一次刚到新东京的第一段街。这一趟你先给自己定什么？", "STORE HUB",
         [("把最早那几段再玩顺些", "t"), ("想看看接下来的地区长什么样", "w")]),
        ("刚看过平常没从这儿进的一处街区。你下一段希望先留意哪边？", "STORE LIVE",
         [("新的店招和街景", "a"), ("这趟能遇上什么新的馈赠", "i")]),
        ("一趟结束后看到成绩。你想怎么开下一轮？", "FAQ HUB",
         [("想试试把之前的表现再好一点", "k"), ("想看看换一种选法会走到哪儿", "i")]),
    ]),
    ("把界面调成舒舒服服的", "真实游戏设置、字幕和输入", [
        ("进《墨西哥忍者》前能看字幕和文字大小。你先调哪项？", "STORE FAQ",
         [("先把字调成容易读清的", "y"), ("先把对白字幕弄成自己喜欢的", "s")]),
        ("游戏支持键盘和手柄。第一趟想选哪种来熟悉？", "STORE REVIEW",
         [("用自己习惯的一种", "t"), ("换另一种，看看反馈有什么差别", "i")]),
        ("新的一趟觉得节奏太快时，你先怎么处理？", "STORE REVIEW",
         [("把难度调成我能看清动作反馈的", "h"), ("先留难度，再用熟悉配置多试一次", "t")]),
    ]),
    ("休息时多留一步", "新东京活动、人物对话与选项", [
        ("宗师让你练一下，也有下一段街路可接。你闲下来先做什么？", "STORE HUB",
         [("先把训练里的功能弄懂", "t"), ("先过去看看新的路段", "w")]),
        ("选下一趟前，手头有个没理过的支线，还能先看驴之道。你先开哪块？", "LIVE PC FAQ",
         [("看看支线里的角色想要什么", "o"), ("查看长期进度的下一点", "g")]),
        ("一趟收尾时金币和几项小统计都出来。你会先盯哪个？", "HUB FAQ",
         [("先看带回多少能用的金币", "y"), ("先看这趟的个人表现", "k")]),
    ]),
    ("游戏声音和那个荒诞城市", "可控设置和本体叙事间的取舍", [
        ("到了新街区，画面和人物对白都出来了。你先留意什么？", "STORE REVIEW",
         [("先看看街景怎么做的", "a"), ("先读角色台词，看这是哪里", "s")]),
        ("回收场里刚聊了一点，又能马上出发。你会怎么选？", "HUB STORE",
         [("等这位把刚才的话说完", "o"), ("去看一段还没跑过的街", "w")]),
        ("试过游戏的一种配音以后，下一趟你怎么看对白？", "STORE REVIEW",
         [("继续听这一套的节奏", "a"), ("开清楚字幕，想看角色说的内容", "s")]),
    ]),
    ("回收场第一次出现", "回顾一趟结束和新起点", [
        ("你第一次从街路回到回收场，什么最出乎意料？", "HUB STORE",
         [("游戏用车和落脚点把两趟串了起来", "a"), ("回来可以顺手留住一点成长", "g")]),
        ("回头想到第一次去找宗师，你更先记得哪件？", "STORE HUB REVIEW",
         [("宗师说话时这个人的样子", "o"), ("他那里能把金币变成长期节点", "y")]),
        ("第一趟还没玩远时，是什么让你想再进一回？", "FAQ STORE",
         [("没见过的路和颜色", "w"), ("想按自己学到的再走一次", "t")]),
    ]),
    ("你最像哪一版忍者", "回顾衣装、馈赠和角色", [
        ("找到第一套服装时，你比较在意哪一件事？", "STORE OUTFIT",
         [("终于能穿一个不同的样子跑街", "a"), ("有个外观是自己做完支线得到的", "c")]),
        ("你想起第一次碰到神灵馈赠时，更愿意讲什么？", "STORE FAQ",
         [("遇到的那位神灵和他们的说法", "s"), ("选择之后局里的配置真的变了", "b")]),
        ("回收场里已经换过装，哪种感觉最对脾气？", "STORE OUTFIT",
         [("这是我想象中的那个忍者", "r"), ("每次换换能看到不同细节", "a")]),
    ]),
    ("记住新东京的哪里", "有墨日混合的艺术体验", [
        ("回头想起新东京的第一条街，你先想到什么？", "STORE REVIEW",
         [("墨西哥和日本放到同一街的样子", "a"), ("忍者要去这种地方做事的设定", "s")]),
        ("宗师开始认真交代这趟之前，哪种东西比较留得住？", "STORE HUB",
         [("他说话的腔调", "a"), ("他那几句随手说的游戏提示", "p")]),
        ("西语或英语对白出现时，你第一遍听过后记住什么？", "REVIEW STORE",
         [("声音跟这座新东京的画面很搭", "a"), ("有些人的说话方式很有好感", "o")]),
    ]),
    ("一趟又一趟发生了什么", "个人反馈与下一趟习惯", [
        ("结算看完再开一趟，你最记得上次的什么？", "HUB FAQ",
         [("好几件随机奖励最后配得上", "b"), ("我终于走过前一次没到的地方", "g")]),
        ("在驴之道点上一项永久内容时，你更注意哪边？", "STORE FAQ HUB",
         [("展开之后又有别的选项", "w"), ("上一次从街上带回的金币有去处", "y")]),
        ("选一段给没玩过的人看，你会挑什么？", "STORE REVIEW",
         [("某处最有新东京味道的街景", "a"), ("一次回来再去找宗师的过程", "r")]),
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
            'interpretation_boundary': "使用正式版新东京街景、宗师、局外驴之道树、局内神灵馈赠、服饰、游戏支线、配音、难度和结果。所有忍术均为幻想内容，只问选择游戏配件、界面和美术体验，不提供现实兵器、街斗、犯罪或攻击方式。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.mexican-ninja", "墨西哥忍者", ["steam-3764970"],
    "Steam 3764970《墨西哥忍者》（Mexican Ninja），Madbricks 与 Amber Studio 的简中原生 Windows 正式单人版，2026-08-20 上线，公开默认 Build 25041820（2026-09-03 推送）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("局外保留解锁与单趟随机奖励分开。未核服饰的特定事件条件不用，正式版付费内容以同 App 为准。",
           "关卡题留有常规进门、进展和一两趟体验的变体。",),
)]
