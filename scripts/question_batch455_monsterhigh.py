from question_authoring import SIGNALS, pack


PREFIX = "MONSHIGH"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 原生 Windows 正式本体简中标题和术语", "https://store.steampowered.com/app/2322340/?l=schinese", "official_store", "倒彩帮、古钥匙、可换定制、怪物点数、吸血鬼跳跃和戈尔贡冲刺。", "独立 Steam Windows 正式版"),
    reference("EPIC", "发行方 Epic Windows 简中同作", "https://store.epicgames.com/p/monster-high-skulltimate-secrets-6caf59?lang=zh-CN", "official_store", "简中《Monster High》之骷髅终极秘密、官方伙伴名、校园技能和购买外观。", "同作品 PC 发行对照"),
    reference("OUT", "Outright Games 与 Mattel 发布资料", "https://outrightgames.com/announcements/mattel-and-outright-games-bring-monster-high-announcement/", "official_documentation", "六种怪物可选，倒彩帮、隐藏房间、古钥匙；Steam Windows 2024-10-29。", "发行方原始资料"),
    reference("OG1", "发行方官方实况之新生与捏人", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1783238125241781", "official_documentation", "初选怪物造型、各部位外观、走过学校走廊。", "Windows 发行者刊登同作系列"),
    reference("OG2", "发行方官方实况之隐藏房间", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1783872412016417", "official_documentation", "学校暗门、隐藏房间和幻想平台。", "本体官方实况入口"),
    reference("OG3", "发行方官方实况之交同学", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1784506359048798", "official_documentation", "Cleo DeNile、Deuce Gorgon、Lagoona Blue 及学校支线角色。", "本体官方实况入口"),
    reference("ACH", "Steam 简中官方成就", "https://steamcommunity.com/achievements/2322340?l=schinese", "official_documentation", "恐惧书、泳池、怪物分数和三位伙伴各自的门。", "精确同一 Windows App"),
    reference("PC", "Windows 首发实玩录像", "https://www.youtube.com/watch?v=mNDutGTgM1o", "firsthand_gameplay", "捏怪物、第一次进校、伙伴和钥匙线索的实机。", "明确 PC 实玩"),
    reference("GUIDE", "同游戏正式流程亲历与关卡名称", "https://scorpioofshadows.com/post/monster-high-skulltimate-secrets", "firsthand_gameplay", "操场花园、校长、恐惧书、场景能量球、特殊门道具、三位好友、古门关卡与支线。", "同一版玩法，保留跨平台共用的剧情和界面"),
    reference("FIRST", "已玩玩家核实换装与实际支线", "https://www.cuteek.com/monster-high-skulltimate-secrets-review/", "firsthand_gameplay", "体型初选后固定、其他外观能随时改；宝箱靴子、泳池委托、肉食花束、集会诗和各特殊能力。", "同一作品正式实玩"),
    reference("BUILD", "Steam 官方安装 App 对照及公开构建", "https://steamdb.info/app/2322340/depots/", "community_reference", "Windows 默认公开分支 15593201。", "Petoons Studio 同应用"),
]


SLOTS = [
    ("新生捏人", "开局角色类型不能随便改，替代是不同外观决策。", [
        ("六种怪物里第一次选，你最先看什么？", "OUT STORE OG1",
         [("看哪一种的样子最像我想演的角色", "r"), ("看哪一种最出乎意料，想试试", "i")]),
        ("捏到发型和妆面，你先定哪个？", "OG1 FIRST",
         [("先定头发，整体轮廓顺眼再配脸", "a"), ("先挑眼妆，留一个看得出的小特点", "i")]),
        ("出门前已经挑了鞋和配饰，你还会改吗？", "OUT PC",
         [("再配一下，让全身像一套", "a"), ("留现在这样，先去认新学校", "w")]),
    ]),
    ("第一次到校", "都是只关乎游戏的可选下一步，开局也能回答。", [
        ("入学先见到校长，你下一步想做什么？", "GUIDE PC",
         [("顺着迎新继续，去见倒彩帮", "q"), ("在建筑门口逛逛，看看学校的样子", "w")]),
        ("刚认识克莱蒂、德库莱拉和弗兰基，你先做哪件事？", "STORE OG2 PC",
         [("接着问她们学校发生了什么", "s"), ("先把学校大厅转一圈再回去", "w")]),
        ("学校一楼看到岔道，你先去哪边？", "PC OG2 GUIDE",
         [("找有线索的地方往下做", "q"), ("拐到隔壁，看看那间门后有什么", "w")]),
    ]),
    ("怪物点数和换装", "题面里点数是游戏货币，之后随时能换装。", [
        ("刚攒到一些怪物点数，你怎么花？", "EPIC ACH",
         [("买件看着喜欢的衣服", "a"), ("先留着，等中意的一整套", "y")]),
        ("宝箱里开了新鞋，你现在换上吗？", "FIRST GUIDE",
         [("马上换，看看在走廊里什么样", "f"), ("先把现有穿搭留到这一段结束", "r")]),
        ("学校商店先看到新衣和饰品，你挑什么？", "EPIC OUT",
         [("先挑最显眼的一件主衣", "a"), ("先添个和旧衣搭得上的小件", "h")]),
    ]),
    ("找什么带走", "宝箱、恐惧书和粉色点数各为独立发现。", [
        ("拐角处冒出紫粉色点数，你绕过去吗？", "ACH GUIDE PC",
         [("绕一下，把这一片点数捡齐", "c"), ("先走任务路，想赶上下一段对话", "s")]),
        ("隐藏房里看见箱子和恐惧书页，你先过去哪边？", "ACH GUIDE",
         [("去箱子边，看看能开出什么穿搭", "a"), ("去拿书页，想把这一段记下来", "c")]),
        ("在校内找出几页恐惧书后，你还会翻角落吗？", "ACH GUIDE",
         [("还想找，看看有没有漏的", "c"), ("先继续主线，等路过再收", "q")]),
    ]),
    ("隐藏房的能量", "游戏内东花园、其他真实特殊区域，不编战斗解法。", [
        ("东花园找到了入口，你进去还是先逛外面？", "GUIDE OG2",
         [("先进去，想知道房间能量怎么回事", "p"), ("先在花园开开视野，再走下去", "w")]),
        ("刚进入有浮台的隐藏房，你先留意哪边？", "OG2 GUIDE",
         [("看接下来哪块浮台接得上", "p"), ("看边上有没有多出来的东西能捡", "c")]),
        ("第一团能量散掉后，你继续去哪儿？", "OG2 GUIDE",
         [("找下一间有能量的房", "q"), ("先回学校，把看到的角色线索接起来", "s")]),
    ]),
    ("门和技能", "三种游戏门标和两个官方幻想技能分开问。", [
        ("走廊上遇到带图案的门，你先怎么查？", "OG2 ACH GUIDE",
         [("看看图案对应哪位怪物好友", "p"), ("先看看这一层还有哪些门", "w")]),
        ("吸血鬼跳跃能用了，你想先去哪试？", "STORE FIRST",
         [("在熟地方试，记住能跳多高", "t"), ("回之前上不去的地方看看", "w")]),
        ("学会戈尔贡冲刺后，你急着试下一间吗？", "STORE GUIDE",
         [("先在普通走廊试两下", "f"), ("下次进隐藏房再顺手用", "q")]),
    ]),
    ("同学的委托", "开局校园支线和可选两个具名故事。 ", [
        ("跟你说话的同学有小委托，你先接吗？", "OG3 FIRST",
         [("接下来，顺路帮同学办了", "o"), ("先查眼下的钥匙，再回来找她", "q")]),
        ("Cleo 说有东西找不到，你先从哪里查？", "OG3 FIRST GUIDE",
         [("问完她的线索，就去找那几件", "o"), ("先收眼下路线的书页，等会再问", "c")]),
        ("有同学想找泳具，你先帮他找吗？", "OG3 FIRST GUIDE",
         [("去看看能不能帮他找回来", "o"), ("先往前找校园谜团的入口", "s")]),
    ]),
    ("回头还是往前", "注意早期即可回校；深层校门是备选。", [
        ("走出一间隐藏房后，你想往哪走？", "OG2 GUIDE",
         [("回刚才略过去的岔路", "w"), ("先看看下一条主线指哪儿", "q")]),
        ("发现泳池就在边上，你会下水吗？", "ACH GUIDE",
         [("跳一下，想试试泳池是什么样", "i"), ("先把校园里的事办完", "q")]),
        ("收齐古钥匙之后，你先开古门吗？", "STORE GUIDE",
         [("开，想知道怪事的源头", "s"), ("先把还没看过的普通房间补一遍", "c")]),
    ]),
    ("开学那天的印象", "本体序章、角色与同学们的校内视觉。", [
        ("第一次看见怪物高中的正门，你记住了什么？", "PC OUT",
         [("校门和建筑像一座古怪的城堡", "a"), ("新生到了就有人来接待", "o")]),
        ("倒彩帮刚来招呼你时，哪一点让你记得最久？", "STORE OG1",
         [("有人一起查校园里的怪事", "o"), ("三个人的造型一眼就能分开", "a")]),
        ("在校园第一次换好自己的怪物造型，哪个部位最满意？", "OG1 FIRST",
         [("没见过这样的妆面或发型", "a"), ("这套穿搭像我给角色想的身份", "r")]),
    ]),
    ("不同房间的乐趣", "普通校园可答；内室和游泳是可选。", [
        ("想起第一次在走廊开箱，你记住了什么？", "PC ACH",
         [("箱里原来有给自己穿的东西", "c"), ("原来随便一拐也能碰见奖励", "w")]),
        ("第一次进隐藏房，哪一面让你印象深？", "OG2 GUIDE",
         [("学校里竟然通向飘着浮台的地方", "a"), ("终于能看明白哪个东西让房间发光", "p")]),
        ("去过学校泳池后，什么最像这所怪物学校？", "ACH GUIDE",
         [("连游泳的成就都拿食人鱼开玩笑", "s"), ("原来普通上课之外还有地方闲逛", "h")]),
    ]),
    ("事情办完之后", "早期摸索、钥匙反馈和诗的支线各异。", [
        ("怪物点数第一次够换衣时，最喜欢哪一刻？", "EPIC ACH",
         [("攒够之后挑中自己一直在等的", "g"), ("试穿那件，马上就看得出变化", "f")]),
        ("拿到一把古钥匙后，什么最让你想接着玩？", "STORE FIRST",
         [("终于能去之前还够不到的地方", "w"), ("能试试这个角色新增的本领", "g")]),
        ("听完克莱蒂在集会上念诗，你记住了什么？", "FIRST OG3",
         [("原来事情会在一首诗里收得这么好", "s"), ("弗兰基嘴硬说自己没哭的样子", "o")]),
    ]),
    ("校园还有什么想看", "始终有可用早期游戏经历。 ", [
        ("只想再逛一小会儿，你会在学校找什么？", "PC STORE",
         [("去附近找几个落下的宝箱", "c"), ("走没看过的小路看里面的布置", "w")]),
        ("看了几页恐惧书后，哪部分给你的感觉最好？", "GUIDE ACH",
         [("缺的页越来越少，能慢慢补齐", "c"), ("通过短短几页重新认识了同学", "s")]),
        ("到古门后的区域后，什么留得最久？", "GUIDE STORE",
         [("倒彩帮和整所学校的谜团终于连起来", "s"), ("之前学到的几种能力都有用上", "g")]),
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
            'interpretation_boundary': "范围为倒彩帮、校园、怪物形象、门与钥匙、收集和随剧情解锁的虚构平台能力。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.monster-high-skulltimate-secrets", "《Monster High》之骷髅终极秘密", ["steam-2322340"],
    "Petoons Studio、Casual Brothers 开发，Outright Games 发行的 Monster High: Skulltimate Secrets，Steam 单人 Windows 正式版，2024-10-29 上线，公版 15593201。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 简中商店接口和 Epic 简中发行均为《Monster High™》之骷髅终极秘密™，去商标写法展示。Steam 简中名有克莱蒂、德库莱拉与弗兰基，此题包统一用这套译名。",
           "发行方原版素材与同一故事的 Windows 实玩、Steam 成就相互核对。外部主机实录仅核同一游戏共通的门、区域和支线，不引用按键。",
           "晚期钥匙、校外分区和礼堂支线均有早期可替。六种怪物体型初选与后续神奇技能解锁分开写。",),
)]
