from question_authoring import SIGNALS, pack


PREFIX = "THFROG"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "SilvaMemoria 中文正式页面", "https://store.steampowered.com/app/3218680/?l=schinese", "official_store", "屋外广告、大妖精、雾之湖、不融冰、角色演出、日志、图鉴、符卡、冰封极境和冰锥。", "正式 Windows 本体"),
    reference("CHAP", "SilvaMemoria 通关回放更新", "https://silvamemoria.itch.io/touhou-fearless-frogslayer/devlog/974138/new-features-sale-and-future-plans", "official_documentation", "回放从额外内容进入；章节重选、战斗回放、可跳对话，能查看蛙图鉴与存档图。", "Steam/Itch 同款正式更新"),
    reference("STPATCH", "通关回放 Steam 更新公告", "https://steamdb.info/patchnotes/19010200/", "official_documentation", "开发者同步给 Steam 的回放、存档与绘图功能更新说明。", "Windows Steam 本体"),
    reference("ACH", "本体成就原文", "https://steamcommunity.com/stats/3218680/achievements/", "official_documentation", "找回笔记本、首场遇蛙、找妖精及其他成就。", "Steam 本体"),
    reference("PLAY", "玩家实机成就图解", "https://steamcommunity.com/sharedfiles/filedetails/?id=3516090686", "firsthand_gameplay", "原生故事后章的神社、古明地恋支线；最终询问继续或放弃、面具选项；冰封极境技能和常规蛙。", "Windows 本体故事"),
    reference("RUSH", "开发者核实限时连战的成就判定", "https://steamcommunity.com/app/3218680/discussions/0/682991799599380835/", "official_documentation", "游戏本篇和 Boss Rush 有不同的无伤成就范围。", "2025 年后续免费模式"),
    reference("CN", "开发者发布简体中文", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1822556746156577", "official_documentation", "本体的对话、场景及界面更新为可选简体中文。", "2026 年正式补丁"),
    reference("BUILD", "Steam Windows 本体公开构建", "https://steamdb.info/app/3218680/depots/", "community_reference", "确认应用、单独原声集及 Windows 公开构建 23506412。", "Steam 正式公开分支"),
]


SLOTS = [
    ("住处附近与冒险开端", "笔记本和屋外广告是可辨识的早期故事节点。", [
        ("琪露诺刚醒来，你会先顾什么？", "STORE ACH",
         [("先把笔记本找回来", "c"), ("更想去看看屋外贴了什么", "w")]),
        ("看完屋外广告，你先记住哪件事？", "STORE",
         [("谁会找琪露诺接这件事", "r"), ("不融冰究竟是不是真的", "p")]),
        ("大妖精要同行，你想先留意什么？", "STORE",
         [("她会怎么评价这趟差事", "s"), ("出了门会走到湖的哪里", "w")]),
    ]),
    ("地图探索节奏", "雾之湖探索和终章神社外支线分开。", [
        ("要往雾之湖深处走，你会怎么逛？", "STORE",
         [("先跟着不融冰的线索走", "q"), ("先看看眼前还没到过的地方", "w")]),
        ("到了神社附近，你会马上进去吗？", "PLAY",
         [("进去看主线接下来怎么说", "s"), ("先绕一圈，看看有没有人", "w")]),
        ("回到旧章节补东西，你会先去哪？", "CHAP STPATCH",
         [("上次漏聊的角色那里", "r"), ("有机会补成就的那段", "c")]),
    ]),
    ("笔记与怪物图鉴", "各场景不同落点，包括前期遭遇与通关画册。", [
        ("过了第一场蛙遭遇，你先想翻哪本？", "STORE ACH",
         [("蛙图鉴，看看新画", "a"), ("笔记本，看看旅途记了什么", "c")]),
        ("日志有新发现，图鉴还差几页。先管哪个？", "STORE",
         [("先把新线索看明白", "p"), ("先记下哪些图鉴还没开", "c")]),
        ("通关后能回看图画，你先看哪种？", "CHAP STPATCH",
         [("存档画面里用过的插图", "a"), ("图鉴里的蛙插画", "c")]),
    ]),
    ("试符卡和冰封极境", "在游戏内魔法菜单作偏好选择，无实际动作技巧。", [
        ("拿到新符卡，你想马上用吗？", "STORE",
         [("有机会就试一下新演出", "i"), ("先留在菜单里，接着用熟的", "t")]),
        ("出了冰封极境，你还想再看看什么？", "STORE",
         [("同一张符卡前后有什么变化", "b"), ("强化后的演出还能怎么搭", "a")]),
        ("刚留意到冰锥也要充能，你会怎么试？", "STORE",
         [("先看它从零开始怎么攒", "y"), ("先看看平常那套符卡能攒多少", "b")]),
    ]),
    ("通关后如何回放", "保留两道游戏前期可以答的观察和操练。", [
        ("额外内容里能重选章节了，你先开哪项？", "CHAP",
         [("回一章，补上次没看细的剧情", "s"), ("重玩一场喜欢的遭遇", "t")]),
        ("第一次留意到屏幕提示，还有角色动画。你先看哪边？", "STORE",
         [("先认出提示长什么样", "p"), ("注意角色动作会怎么变", "a")]),
        ("遇到和前一只表现不同的怪蛙，你想看完吗？", "STORE",
         [("多留一会，认认它的动作", "t"), ("到能继续时就接着探路", "w")]),
    ]),
    ("从一次失误回来", "回放跳对白、无伤挑战及前期普通遭遇各有条件。", [
        ("重玩一场能跳过对白，你会用吗？", "CHAP STPATCH",
         [("会，直接到我想重试的段落", "t"), ("不会，听完前面那几句再来", "s")]),
        ("第一次蛙遭遇打得不顺，过关后你想干嘛？", "STORE ACH",
         [("想弄清哪种提示没注意到", "f"), ("先往下玩，看新的地方", "w")]),
        ("想补无伤成就，你更愿意选哪条路？", "RUSH",
         [("重打一场本篇的首领", "t"), ("专门打一轮连战的最后一场", "k")]),
    ]),
    ("角色对话的节拍", "确认终章可放弃；早期有角色表情与单独对白。", [
        ("终章问要不要坚持下去，你会选哪边？", "PLAY",
         [("继续，看琪露诺怎么应付", "r"), ("选放弃，看看这一路怎样收尾", "i")]),
        ("大妖精的对话有表情和动作，你怎么看？", "STORE",
         [("等她做完表情再翻下一句", "a"), ("先顺着文字把两人的事看明白", "s")]),
        ("行程刚交代清楚，你想把开头再看一眼吗？", "STORE CHAP",
         [("想看看广告有没有忽略的字眼", "p"), ("不回头，往下看雾之湖", "q")]),
    ]),
    ("搜集附加成就", "已确认找妖精、古明地恋和早期笔记本体验。", [
        ("发现有找妖精的成就，你会特地去找吗？", "ACH",
         [("会，想把这一段找全", "c"), ("先往下玩，碰见了再说", "w")]),
        ("见到古明地恋，你接着会做什么？", "PLAY",
         [("停下来聊，看看她为什么在这儿", "r"), ("先去神社，把主线接上", "q")]),
        ("找回笔记本后，你会拿它怎么用？", "ACH STORE",
         [("一有新发现就查一眼", "y"), ("等攒了几件新鲜事再一起看", "s")]),
    ]),
    ("回想雾之湖两人组", "早期即可答，关注角色关系、神秘委托和地方。", [
        ("想起琪露诺和大妖精，哪一点更耐看？", "STORE",
         [("两个人一来一往的对话", "o"), ("两个人结伴走进陌生地方", "w")]),
        ("读到那张广告时，最先勾住你的是什么？", "STORE",
         [("是谁会给琪露诺留这份差事", "s"), ("是什么东西能在湖里一直不融", "p")]),
        ("说到雾之湖，你脑中先跳出哪一幕？", "STORE",
         [("平静的湖景和它后面的未知", "a"), ("琪露诺和大妖精一路继续查", "r")]),
    ]),
    ("回想擅长的部分", "符卡试法、表情和读提示是三种不同回想。", [
        ("哪种变化最让你觉得琪露诺成长了？", "STORE",
         [("原来不懂的符卡现在会用了", "g"), ("原来陌生的蛙现在能认出来", "c")]),
        ("遇见新的幻想乡居民，你最容易记住哪部分？", "STORE",
         [("对话里一句有意思的话", "s"), ("看着就像这人会做的表情", "a")]),
        ("从第一次见蛙到后来，什么更容易让你开心？", "STORE ACH",
         [("自己终于读懂了画面提示", "f"), ("每只新蛙的造型和动作都不同", "a")]),
    ]),
    ("回想图画和兴趣", "位置不同的图画、藏在神社外的人和额外目标。", [
        ("你更想把哪种画面记在这趟旅程里？", "CHAP STORE",
         [("有趣的蛙被画进图鉴", "c"), ("每次存档看到的画", "a")]),
        ("在神社外碰见古明地恋，哪部分让你记得更久？", "PLAY",
         [("原来主线旁边还藏着一场会面", "w"), ("她和琪露诺真的说了几句", "r")]),
        ("见到第一只怪蛙时，什么比结果更有趣？", "STORE ACH",
         [("它跟想象里的普通蛙不一样", "a"), ("要自己先弄懂画面在提示什么", "p")]),
    ]),
    ("如果只玩一小段", "回味不同用途、早期可用的主线和首场遭遇。", [
        ("想重新打开游戏十分钟，你最想做什么？", "CHAP STPATCH",
         [("回一章，把之前急着翻过的话读完", "s"), ("重打一场，试试没用过的符卡", "i")]),
        ("如果给朋友看一次冰封极境，你会挑什么给他看？", "STORE",
         [("同一张符卡强化前后的样子", "b"), ("琪露诺变身那一下的效果", "a")]),
        ("只记得开头一小段，你更想重看什么？", "STORE ACH",
         [("琪露诺看见广告的一幕", "s"), ("第一次蛙遭遇的画面", "t")]),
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
            'interpretation_boundary': "只使用正式本体的单人故事、界面和免费更新。章节重选和战斗重玩仅用于已通关场景；不要求另购原声集。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-fearless-frogslayer", "东方：蛙蛙幻想谭", ["steam-3218680"],
    "SilvaMemoria 2025 年发布的 Steam Windows 正式本体，公开构建 23506412，采用已发布的简体中文。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("8 组看第一步会怎么做，4 组回顾实际体验。",
           "通关后才开放的功能放在有前期替换的题位。",
           "采用商店的中文术语，支线人物与选项另核实机记录。",),
)]
