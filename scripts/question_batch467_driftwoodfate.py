from question_authoring import SIGNALS, pack


PREFIX = "DRIFT467"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 本体简中页", "https://store.steampowered.com/app/3584100/Driftwood_Fate/?l=schinese", "official_store", "原名、开发和分发、Windows、知安、手串、熟悉的梦与现世恋人。", "独立 Steam 正式本体"),
    reference("RELEASE", "神经传达室正式发布", "https://www.bilibili.com/video/BV1itZQYZEvW/", "official_documentation", "正式中文版、两个结局、第二结局只在二周目解锁，知安的视角。", "实际发布版，不引用宣传中未能游玩的内容"),
    reference("INTRO", "Steam 开发者剧情与角色介绍片", "https://video.akamai.steamstatic.com/store_trailers/3584100/853543/fa49d29243fef8663b290147ac78e410c4862b2e/1750461294/hls_264_master.m3u8", "official_documentation", "约 8–12 秒木雕店手串；14–28 秒古装和当代对话画面；38–48 秒知安、檀心、奇怪的白领和晓橘的角色卡。", "只用实际故事画面、文字与角色介绍"),
    reference("PLAY", "Steam 正式发行后一周目玩家实况", "https://www.bilibili.com/video/BV1Yqo3YiEyb/", "firsthand_gameplay", "原生 Steam 免费短篇，可按知安视角顺读现世与旧关系。", "与《海与鱼》共享设定但为不同作品"),
    reference("DEPOT", "Steam 公版分发", "https://steamdb.info/app/3584100/depots/", "community_reference", "公开版本 18048055。", "用于版本证据"),
    reference("MENU", "公版分发的本体界面资源清单", "https://steamdb.info/depot/3584101/#files", "community_reference", "img/ui/menu 内储存进度、回顾剧情、系统设置、继续游戏、读取进度；img/ui/title 有开始游戏、读取游戏、图鉴；自动、菜单和跳过有实际按钮。", "只用明确的界面标签，与实机图及补丁对照，未推断分支规则"),
    reference("AUTO", "开发者 4 月 5 日正式版更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1795917897375384", "official_documentation", "调整了自动播放速度和部分文本，存在自动播放。", "原生 4 月 Windows 公开版"),
    reference("GALLERY", "开发者 4 月 7 日图鉴更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1795917897454215", "official_documentation", "一周目结束会解锁看到的图鉴内容，修复了首轮结束全图鉴都亮的情况。", "不要把已修故障当常规"),
    reference("PATCH", "开发者 4 月 10 日图鉴维护", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1796631172226245", "official_documentation", "公版图鉴修复。", "正式版图鉴功能存在"),
    reference("CLOSE", "Steam 简中实机特写，檀心近景", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3584100/4c1658027d653bb503998b736546d945ea3dfd6e/ss_4c1658027d653bb503998b736546d945ea3dfd6e.1920x1080.jpg", "official_documentation", "檀心带绿色项饰与知安说话，特殊近景转场。", "只用于表现和剧情回顾，不讲现实操作"),
    reference("EMO", "Steam 实机图，知安与檀心的近景", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3584100/7d6fbdf6f57740f9ae47821e8e55fc0231e721b9/ss_7d6fbdf6f57740f9ae47821e8e55fc0231e721b9.1920x1080.jpg", "official_documentation", "檀心与知安的近景、手链和关系台词；自动/菜单/跳过。", "只描述情感的画面和文本"),
    reference("STAIR", "Steam 实机图，蓝色楼梯间", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3584100/2f6458eead25aa42b7bea89079629b636d753485/ss_2f6458eead25aa42b7bea89079629b636d753485.1920x1080.jpg", "official_documentation", "蓝色楼道的两人同框、知安困惑、实际阅读菜单。", "不推断场景之外发生什么"),
    reference("PAST", "Steam 实机图，昙华在回廊邀请对方留下", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3584100/faa4c94feab0cd47971dcdb2343a111f11c156ac/ss_faa4c94feab0cd47971dcdb2343a111f11c156ac.1920x1080.jpg", "official_documentation", "昙华、古装、花木与回廊，对方的手艺和邀请留下。", "固定剧情，不假设邀请是可点击选项"),
    reference("BRACE", "Steam 实机图，青年为知安戴手串", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3584100/0e714f7288fbd7a1d94fa710f95fe0967b8df6fe/ss_0e714f7288fbd7a1d94fa710f95fe0967b8df6fe.1920x1080.jpg", "official_documentation", "戴手串、知安的婚戒联想、实际阅读快捷项。", "固定剧情，不假设手串可装备"),
]


SLOTS = [
    ("初读看哪边", "第一次处理正式开场的私人感受与异常细节。", [
        ("刚知道手串来自木雕店。你先追哪条线？", "INTRO STORE",
         [("先记住店主和手串的来路", "p"), ("先跟着知安，看看他的日常怎么变", "s")]),
        ("知安身边的人开始让他觉得似曾相识。你想怎么读梦里的那段？", "STORE RELEASE INTRO",
         [("放慢，找和眼前的人相似的地方", "p"), ("顺着读，让那段梦先完整过去", "a")]),
        ("晓橘出现后，知安现在的生活也有了要照顾的人。你比较想看哪边？", "INTRO STORE",
         [("留意两个人怎么相处", "o"), ("留意梦会怎么闯进现在的生活", "s")]),
    ]),
    ("怎么翻下一页", "在不同界面和剧情状态选择自动、手动或跳过。", [
        ("青年给知安戴上手串。你会把自动关掉，一句句读吗？", "BRACE AUTO",
         [("关掉，读清他把手串比成什么", "p"), ("开着，让这一幕按原本节奏过", "a")]),
        ("走到蓝色的楼梯间，知安也不知道发生了什么。你怎样读下一段？", "STAIR AUTO",
         [("我自己点，看看两人各有什么反应", "o"), ("继续自动，看这段怎么接下去", "f")]),
        ("重读到昙华在回廊留人。见过这段之后你会？", "PAST MENU",
         [("点跳过，把时间留给新的地方", "q"), ("手动再读一遍昙华那几句", "s")]),
    ]),
    ("回看什么", "相同的回顾剧情按钮用于不同证据，保留现场继续的选择。", [
        ("看到木雕店的东西又被提起，前面没读仔细。你会怎么做？", "INTRO MENU",
         [("开回顾，确认上一回怎么提手串", "p"), ("先继续读，等故事自己补上", "s")]),
        ("檀心近景一下切了过来。你会先回看字，还是停下看看画？", "CLOSE EMO MENU",
         [("从回顾读一遍刚才的对话", "p"), ("先看画面里他的表情", "a")]),
        ("回廊那段昙华在说手艺，你一时没对上谁做了什么。你会？", "PAST MENU",
         [("回顾这段，确认几个人之前说过什么", "p"), ("先读下去，看两人接下来怎么相处", "o")]),
    ]),
    ("这一页要不要留档", "具体时段的保留和继续，两种都可用原生菜单。", [
        ("木雕店出来后，知安拿着来路奇怪的手串。你会在哪停下来？", "INTRO MENU",
         [("在这个节点留个存档", "y"), ("往后多读一段，看看手串派上什么用", "w")]),
        ("只剩几分钟，刚读到昙华邀请对方留下。你更可能做哪件事？", "PAST MENU",
         [("把这段当今天的收尾，存一下", "q"), ("读完这段对话再留进度", "o")]),
        ("手里有前面楼梯间的存档，眼下又到了梦里的场景。你先做什么？", "STAIR STORE MENU",
         [("先存现在，回旧档和楼梯那段对一对", "y"), ("先把这次梦读完，再决定要不要返回", "s")]),
    ]),
    ("自己想还是一路看", "按人物当场说法、关系和镜头细节选择线索。", [
        ("听到檀心只想留在知安身边。你会先想什么？", "INTRO EMO",
         [("先停一下，想想他为什么这样说", "o"), ("继续读，看知安怎么想", "r")]),
        ("知安身边出现自称前世认识他的人。你会先做哪件事？", "STORE RELEASE",
         [("拿出现过的梦和手串对一对", "p"), ("接着看他和晓橘现在的关系", "s")]),
        ("知安和檀心在楼梯间同框，你第一眼更想看哪里？", "STAIR",
         [("看谁先反应过来", "o"), ("先认清这段换到了什么地方", "a")]),
    ]),
    ("图鉴和插画", "在阅读时看图或通关后使用真实图鉴。", [
        ("戴手串那张插画刚出现，你会停几秒还是继续读？", "BRACE MENU",
         [("停一下，看清那只手和手串", "a"), ("接着读知安心里在想什么", "s")]),
        ("刚看见古装回廊换了整张画面。你先留意什么？", "PAST",
         [("看衣着房子跟现代画面哪里不同", "a"), ("先读昙华为什么想留人", "o")]),
        ("读完第一周目，标题页能进图鉴。你会先做什么？", "GALLERY PATCH RELEASE MENU",
         [("先翻图鉴，看这轮留下了哪些图", "c"), ("赶紧开第二轮，接着读没见过的内容", "w")]),
    ]),
    ("从哪里再读一遍", "一周目内可用读档，二周目本身属另一进入动作。", [
        ("进游戏前你还记不清手串怎么到知安手里。怎么接上？", "INTRO MENU",
         [("读取手串前的进度，把那一幕补上", "p"), ("直接续到上次结束的地方", "q")]),
        ("一周目走完，知道另一个结局要第二轮。你现在怎么安排？", "RELEASE STORE",
         [("接着开第二轮，看看变化", "g"), ("先把第一轮还在想的地方回顾清楚", "s")]),
        ("二周目读到熟悉的手串段落，你会怎么处理？", "BRACE MENU RELEASE",
         [("继续重读，看看第一轮漏过什么", "p"), ("用跳过快一点，去找新内容", "w")]),
    ]),
    ("读到两种意思", "按已经出现的整句动机与故事发展行动。", [
        ("手串像婚戒那句出来时，你先把注意力放哪里？", "BRACE",
         [("先想知安为什么会有这种联想", "r"), ("看手串本身在画里有什么特别", "p")]),
        ("晓橘和檀心的关系线都已读到一点。你这会儿更想跟哪边？", "INTRO STORE",
         [("看知安的现在会怎么走", "s"), ("弄清檀心记住了怎样的过去", "p")]),
        ("檀心和知安那幕，文字说现在没有可能。你会？", "EMO MENU",
         [("先停下看看画面怎么表现两人", "a"), ("往下读，想知道两人的话还有没有转折", "s")]),
    ]),
    ("初见的人与东西", "回想开头的手串、梦和日常。", [
        ("第一次知道木雕店那串东西不一般，你先记住的是？", "INTRO STORE",
         [("手串在画面里很显眼的样子", "a"), ("它怎么突然和知安的日常扯上了关系", "s")]),
        ("玩到晓橘登场那段，你更记得哪一面？", "INTRO STORE",
         [("知安在她面前像个普通大学生", "r"), ("现世关系刚开始，旧事就找上门了", "s")]),
        ("知安的梦为什么吸引你接着读？", "STORE RELEASE",
         [("我想弄清它跟手串有什么关系", "p"), ("我想看醒来后他会用什么眼光看人", "r")]),
    ]),
    ("不同时间的画面", "实际现代和过去场景、角色演出回顾。", [
        ("蓝色楼梯间那一幕，你最能想起什么？", "STAIR",
         [("蓝光下两人都站在楼道的画面", "a"), ("知安一脸没弄清发生了什么", "r")]),
        ("古装回廊里昙华请对方留下。哪点留在你脑子里？", "PAST",
         [("他喜欢对方的手艺，开口留人", "o"), ("花树和回廊衬得那段话很安静", "a")]),
        ("檀心的特写和日常立绘差别很大。你更记得哪边？", "INTRO CLOSE",
         [("镜头一下拉近时的变化", "a"), ("从他表情里看出他说话的态度", "o")]),
    ]),
    ("读法回顾", "在已核实的阅读阶段回忆操作偏好。", [
        ("第一次读到戴手串那页，什么让你想多待一会儿？", "BRACE",
         [("想先看清画上两个人的手", "a"), ("想弄懂知安拿婚戒打比方的感觉", "r")]),
        ("用过自动读知安的梦之后，你最喜欢它哪点？", "AUTO STORE",
         [("画面和文字能顺着一起过去", "a"), ("自己留点注意力想梦里的细节", "p")]),
        ("打开图鉴后，你更想怎么回顾已经看过的剧情？", "GALLERY PATCH MENU",
         [("挑那张最喜欢的图单独再看", "a"), ("数数还有什么画面没解锁", "c")]),
    ]),
    ("读完记住的事", "给只读开头或读完两轮都留真实回顾入口。", [
        ("在前世恋人突然出现的地方停读后，什么最让你想再开游戏？", "STORE RELEASE INTRO",
         [("手串和梦还留着谜", "p"), ("想知道知安接下来怎么面对两段关系", "s")]),
        ("第一轮播完结尾，你更愿意回想哪部分？", "RELEASE STORE",
         [("几个人最后的处境怎么走到这一步", "o"), ("一开始不显眼的线索后来起了什么作用", "p")]),
        ("两轮都读完后，你更看中第二次读带来的什么？", "RELEASE MENU",
         [("能读到另一个实际结局", "g"), ("对第一次读过的人和事有新理解", "s")]),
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
            'interpretation_boundary': "两周目视觉小说本体。只用已有的知安视角、木雕店、手串、檀心和晓橘、梦与现实、回顾剧情、存读进度、图鉴和结局。不混同世界观的《海与鱼》。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.driftwood-fate", "流木缘", ["steam-3584100"],
    "神经传达室《流木缘Driftwood Fate》，2025-04-03 Steam 商店正式发布（团队北京时间 4 月 4 日公告），原生中文 Windows 公版 18048055。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("手串为叙事线索。读者的停读、续读、回看、自动和跳过均以本体按钮为准；原文没有显示选择菜单的台词不写成能点击的分支。",
           "官方只明确第二个结局在第二周目解锁，不承诺某个存档能够直接打开第二个结局。",),
)]
