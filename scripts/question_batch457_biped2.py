from question_authoring import SIGNALS, pack


PREFIX = "BIPED2"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式简中 Windows 本体", "https://store.steampowered.com/app/2560240/?l=schinese", "official_store", "阿古和茜拉、滑翔翼抓钩滑梯、组合手与腿、异星生物、外观、编辑器、单人双人四人。", "Windows 原生正式版"),
    reference("SITE", "Biped 2 官方项目页面", "https://biped2game.com/", "official_documentation", "续作机器人、谜题、组合能力、单人及合作地图。", "同一 PC 本体"),
    reference("ACH", "游戏真实中文关卡与收集成就", "https://steamcommunity.com/achievements/2560240?l=schinese", "official_documentation", "知只训练、发光森林中的小径与边缘、发光莲池、红树林池、冬季、石之神庙、帽子尾巴、星星与创意工坊。", "统计同一 Windows App"),
    reference("WATER", "官方首关水球规则", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1819386365090063", "official_documentation", "移动球门、可推或用水流，计时后看分，挑战低分不挡继续。", "首关 1.9 后正式加的活动"),
    reference("LOTUS", "开发者实录莲花区域彩门、迷宫和拼管", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1824459501604110", "official_documentation", "彩色平台、谜题机关、星星、手腿合体及拼管。", "宣布已加到公开版本中的全新谜题"),
    reference("PATCH", "官方 2.5.0 公版更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165562408", "official_documentation", "巫师在各关解释、挑战显示时间、扩大转镜区域和视角调整。", "公版明确实装"),
    reference("CIRCUIT", "官方 2.2.1 彩球与接电路挑战", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832065502815649", "official_documentation", "彩球挑战可移动游戏球，电路挑战中可旋转手持小方块并接回电路。", "保留至当前公版"),
    reference("FINAL", "开发者 2.0 正式功能说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1828894815555777", "official_documentation", "第 10–17 关新机制与通关统计。", "保留至 2.5.0"),
    reference("GUIDE", "开发团队核心玩法图示", "https://steamcommunity.com/sharedfiles/filedetails/?id=3713347315", "official_documentation", "首段、水球、移动平台、合作机能及不同谜题。", "官方新闻链接对应更新版本"),
    reference("LOOK", "开发团队公布本体角色和装饰", "https://steamcommunity.com/app/1071870/allnews/?l=schinese", "official_documentation", "发布者在前代新闻栏交叉发布本体续作阿古/茜拉、帽子、尾巴、星星、硬币及鸡帽机器猫。", "仅取明确写《知只大冒险2》公告"),
    reference("PC", "简中正式关卡同作实玩", "https://www.gamersky.com/handbook/202511/2042336.shtml", "firsthand_gameplay", "首关移动教学、发光森林和机器人场景。", "原生本体流程录像仅佐证未改变的体验"),
    reference("BUILD", "Steam Windows 公版 25022611", "https://steamdb.info/app/2560240/depots/", "community_reference", "2.5.0 当前公开构建及另列 previousversion。", "实际发布记录"),
]


SLOTS = [
    ("阿古茜拉怎么出发", "开局单人练移动，可以换成选择合作模式或出门前看服饰。", [
        ("知只训练刚开始，你先练哪件事？", "STORE PC ACH",
         [("一脚一脚往前，先走稳", "t"), ("试两次连贯移动，看能不能更快", "f")]),
        ("出发前看到小鸡帽的机器猫，你会怎么挑外观？", "LOOK STORE",
         [("让自己的机器人也戴个有趣的帽", "i"), ("用原来的样子，直接去跑关", "q")]),
        ("要开始跑新图，有朋友在，你选哪种？", "SITE STORE",
         [("自己先跑一趟，想摸清关卡", "t"), ("和朋友一起，边聊边看机关", "o")]),
    ]),
    ("新关里的小游戏", "水球、计时挑战与电路是三种独立已实装游戏场景。", [
        ("首关水球来了，你用腿推还是用水？", "WATER PATCH",
         [("先用腿慢慢把球推过去", "t"), ("试水流，看看球能走出什么角度", "i")]),
        ("彩球能动了，你会怎么试？", "CIRCUIT PATCH",
         [("先推一下，看它往哪边滚", "f"), ("先看清场地，再决定往哪推", "p")]),
        ("接电路的方块拿到了，你是先转还是先看空位？", "CIRCUIT",
         [("先转一转，看每个面有什么", "f"), ("先看看缺口需要哪个方向", "p")]),
    ]),
    ("硬币星星和帽子", "早期虚构币、服饰与路线收集分别权衡。", [
        ("发光森林看漏了一颗星，你要折回去吗？", "ACH PC",
         [("回头，把那颗补到手", "c"), ("先到下一关，回头再来", "q")]),
        ("商店里的帽子先选一件，你怎么挑？", "STORE ACH LOOK",
         [("挑个一眼能认出我的", "a"), ("先买用钱少的，给尾巴留点", "y")]),
        ("路边能捡硬币，前方还有岔路。你往哪儿走？", "STORE LOOK",
         [("把看得到的硬币先拿一下", "c"), ("走开一段新路，看岔路通哪", "w")]),
    ]),
    ("双脚和移动工具", "真实游戏简中功能本体皆可，不做现实方法。", [
        ("练到转弯那段，你先慢走还是滑过去？", "STORE PC",
         [("一步步转，看看哪只脚容易卡", "t"), ("滑过去，试试拐弯的感觉", "f")]),
        ("滑翔翼刚打开，你想先试哪件事？", "STORE SITE",
         [("顺着近处落点试一遍", "t"), ("多飘一会儿，看看远处的风景", "w")]),
        ("抓钩段过不顺，你下次先试什么？", "STORE SITE",
         [("对着已经试过的挂点再来一次", "t"), ("先观察还有没有别的挂点", "p")]),
    ]),
    ("合体和协作", "普通可单人答，加两个已见同屏机制替换。", [
        ("看到合体的手和腿提示，你先弄懂哪一项？", "STORE GUIDE",
         [("看腿，弄清一步能踩到哪里", "t"), ("看手，想试试怎么碰机关", "f")]),
        ("莲池的合体段，你想怎么跟搭档换位置？", "LOTUS STORE",
         [("先商量这一段各做哪边", "o"), ("先试，卡在不同颜色时再换", "f")]),
        ("双人同时看到彩门和路线，你选哪一边做？", "LOTUS",
         [("负责按钮，把够得着的门安排好", "o"), ("先走迷宫，边走边报缺哪扇门", "p")]),
    ]),
    ("遇到不懂的机关", "最新版巫师早期可答，两个具体谜题补问。", [
        ("巫师站在新谜题前面，你要先找他听说明吗？", "PATCH GUIDE",
         [("先听，把这关的规则弄清", "p"), ("先试几下，卡住再回来看", "i")]),
        ("见到镜子旁的操作杆，你先看哪处？", "PATCH FINAL",
         [("看光往哪儿走，再调镜子", "p"), ("先轻转一下，看看会不会有提示", "f")]),
        ("莲池要拼能量管，你先看缺哪一节还是先试？", "LOTUS",
         [("先对着断开的地方看方向", "p"), ("先转一小段，看到反馈再调整", "f")]),
    ]),
    ("这一关没走顺", "可见过关和分数进度，其他是任选。", [
        ("刚过「发光森林中的小径」，你会立刻再跑吗？", "ACH PATCH PC",
         [("会，想走得比刚才顺一点", "t"), ("先看看「发光森林的边缘」", "w")]),
        ("迷宫里有星星，门也能往下开，你先做哪样？", "LOTUS ACH",
         [("进旁边找星，能拿的拿齐", "c"), ("先把下一段彩门走完", "q")]),
        ("通关统计出来了，你更想补哪项？", "FINAL ACH",
         [("补还没拿到的星星", "c"), ("挑一关重新练过关时间", "k")]),
    ]),
    ("游戏关和自制关", "常规单人和公开编辑是三种不同情境。", [
        ("过了教学后，你先去发光森林，还是再练一遍？", "ACH STORE",
         [("去森林，想看头一张真正的地图", "w"), ("回教学，把双脚用得顺一点", "t")]),
        ("开创意工坊了，你先做关还是先下别人的？", "STORE ACH",
         [("自己摆一关，想试试平台能怎么连", "i"), ("先玩别人做的，看看他们想了什么", "o")]),
        ("自己的编辑图刚搭出第一段，你先怎么试？", "STORE ACH",
         [("先自己走一次，改不顺的地方", "t"), ("把整体搭完，再看看前后能否接上", "y")]),
    ]),
    ("第一次看见星球", "序段森林、莲池、冬季三种已实装地区。", [
        ("发光森林第一次跑下来，你先记住了什么？", "ACH PC STORE",
         [("树、路和背景会微微发亮", "a"), ("两只机器人一步一步的样子", "r")]),
        ("到发光莲池，哪点最能让你想起这一关？", "ACH LOTUS",
         [("池子、发光植物和颜色", "a"), ("踩着颜色去找能走的那条路", "p")]),
        ("进入「冬季」地图后，你先记住哪里？", "ACH STORE",
         [("整张图换成了雪地的颜色", "a"), ("机器人在新地面上的移动感", "f")]),
    ]),
    ("手里的动作感觉", "每个变体都是不同本体玩法。", [
        ("第一次双脚配合走过去，你开心在哪儿？", "STORE PC",
         [("总算把脚下的节奏走稳了", "t"), ("刚才那两个动作终于接上了", "f")]),
        ("滑翔时什么最让你想多玩一遍？", "STORE SITE",
         [("从高处看到了之前没见的角落", "w"), ("快落地时刚好落在想去的地方", "t")]),
        ("水球有没有进门，你更在乎哪一面？", "WATER",
         [("进了几个，想留个高点的分数", "k"), ("球蹭着墙反弹时的意外", "i")]),
    ]),
    ("小机器人的新衣", "衣装、星星与作者地图题分别反映实际经历。", [
        ("看到第一批帽子时，你更在意什么？", "LOOK ACH",
         [("哪个造型套上头更好认", "a"), ("已经攒的钱够不够买下一顶", "y")]),
        ("多拿了一颗本来没找到的星，你高兴在哪儿？", "ACH LOTUS",
         [("终于把收集数补上去", "c"), ("原来绕过去还有一条式样不同的路", "w")]),
        ("玩过别人的工坊图，什么会让你记住？", "STORE ACH",
         [("巧用关卡零件，做出没见过的路", "i"), ("走出来能懂作者当时想考什么", "o")]),
    ]),
    ("想和谁再来", "基础独玩和两条合作回顾，勿假定所有人做过联机。", [
        ("发光森林里，哪次最让你想马上再来？", "PC ACH",
         [("自己终于走顺一个总踩偏的地方", "t"), ("本来看不懂的机关突然明白了", "p")]),
        ("双人合体后，哪一刻更好玩？", "STORE LOTUS",
         [("有人顾手、有人顾腿，终于走齐", "o"), ("换过位置才发现另一边也挺难", "i")]),
        ("四人同玩一张图，你回想最多的是？", "STORE SITE",
         [("大家最后能约好往哪边走", "o"), ("手脚对不上时一串小乌龙", "h")]),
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
            'interpretation_boundary': "仅续作阿古、茜拉、异星关卡、单人与本地合作、帽子尾巴、关卡编辑和已发布的更新内容。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.biped-2", "知只大冒险2", ["steam-2560240"],
    "META Publishing、NEXT Studios、PlayJoy Studios 的《知只大冒险2》Steam 独立 Windows 本体，官方简中，2025-11-05 上线，公版 25022611、2.5.0 公开规则。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 简中标题知只大冒险2，英文 Biped 2；和初代 1071870、仅参加好友组局的 Friend’s Pass 分开。独立 Windows 本体一人可玩。",
           "1.9 增首段六关新谜题，等级分支和移动细节以之后 2.5.0 官方修改为准。合作及创意工坊题为可换，每槽有可单人答的普通关卡活动。",
           "第二作的发光森林、水球、莲池、合体、雪区或创意工坊题不使用首发试玩和路线图中特有规则。",),
)]
