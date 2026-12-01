from question_authoring import SIGNALS, pack


PREFIX = "LIZROSE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中商品页", "https://store.steampowered.com/app/3143550/Liz_and_Roses_Alchemy_Factory/?l=schinese", "official_store", "准确版本、Windows、姐妹冒险与欠债、宽广地图和提示、选择与一个结局。", "Steam 原生本体"),
    reference("PUB", "白舟中文产品介绍", "https://shiravune.com/zh-cn/archives/8067", "official_documentation", "姐妹、阶层都市、与蕾米丽亚的故事；官方简中称呼。", "Steam 发行方中文资料"),
    reference("MANIFEST", "Steam 公共分发记录", "https://steamdb.info/app/3143550/depots/", "community_reference", "公版 22880422、Windows 分发记录。", "不用于判断玩法"),
    reference("WALK", "日文 PC 原作玩家实玩，序章与地图攻略", "https://akunaki.jp/archives/2606828.html", "firsthand_gameplay", "古街道行会测验、锻冶铺、蒂塔、归还羽毛、炼金锅、火把、常夜森林、矿车、技能树、提前还款、宝物馆。", "仅原作非露骨冒险功能，以 PC Steam 发行资料、实玩与画面核对；所引内容为序章、地图和普通任务"),
    reference("PCPLAY", "Steam 版实玩评测", "https://steamcommunity.com/app/3143550/reviews/?browsefilter=toprated&l=english", "firsthand_gameplay", "姐妹叙事、炼金与素材采集、任务地图和技能/物品成长。", "仅使用公开 Steam 本体评测中描述的常规冒险"),
    reference("GUILD", "Steam 官方简中实机片，开头行会界面及随后对话", "https://video.akamai.steamstatic.com/store_trailers/3143550/773262/9fe58a5afaec7420d8240b4e7aac26968e0f0bf6/1750874580/hls_264_master.m3u8", "official_documentation", "行会有发布与报告柜台；报告柜台可报告、确认晋级、接受紧急任务、闲话家常；后段雅娅在广场转达蕾米丽亚的委托。", "Steam 商店中文字幕实机，按画面原文"),
    reference("COURT", "Steam 简中实机图，庭院立体影像", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3143550/ss_5dfcbeead37bb2cc389f5efcc4cbef60244f33a8.1920x1080.jpg", "official_documentation", "庭院花树、红毯和水晶，莉兹遇见立体影像。", "用于复盘看到的实际场面"),
    reference("PALACE", "Steam 简中实机图，王家机关", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3143550/ss_6c28c177c9627b24c84029ffab25834ac4807e6f.1920x1080.jpg", "official_documentation", "蓝毯上的方台和亮点，萝洁提到为守护王家秘密设置的机关。", "不假设界面尚余次数的扣除规则"),
    reference("SHOP", "Steam 简中实机图，萝洁的提示", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3143550/ss_8a0da117b7e07dc67dbf697c8d5a39fed679e007.1920x1080.jpg", "official_documentation", "屋内对谈中萝洁怀疑有魔法机关挡住深处。", "不据截图推导触发条件或 NPC 身份"),
    reference("ROOM", "Steam 简中实机图，姐妹炉火边说话", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3143550/ss_cc03d04d8b0e00f070dcccb35b45a264923e6ea1.1920x1080.jpg", "official_documentation", "炉火边姐妹对谈，莉兹感叹时间过得快。", "用于人物回顾"),
    reference("NIGHT", "Steam 简中实机图，夜间报告柜台", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3143550/ss_2e861aa6a56e5098a7d96d40fb26b1536f9b5e10.1920x1080.jpg", "official_documentation", "报告受理人员夜间对话，月亮标记显示尚余三次。", "不假设闲谈或报告扣除次数"),
]


SLOTS = [
    ("初到行会", "同一天先加快进度还是打听路数。", [
        ("行会试验要到古街道第三区。第一次到入口，先做什么？", "WALK PCPLAY",
         [("跟入口的行会员打声招呼", "o"), ("先进第一段看看路", "w")]),
        ("锻冶铺和蒂塔的店都开了。回城后你先逛哪边？", "WALK PCPLAY",
         [("先去锻冶铺看看能添什么", "g"), ("先去蒂塔那里看炼金配方", "b")]),
        ("行会的报告柜台也能闲话家常。刚回来你先点哪项？", "GUILD",
         [("报告任务，把这一趟交了", "q"), ("闲话家常，听听受理员说什么", "o")]),
    ]),
    ("炼金与补给", "眼前缺火把或跑图物资时先保证进度还是囤料。", [
        ("工房的炼金锅开了，也有火把配方。你想怎么备第一趟？", "WALK PCPLAY",
         [("先炼几根火把再出门", "y"), ("先去矿山浅处看看缺什么", "w")]),
        ("常夜森林里变暗了，入口的人也卖火把。你会？", "WALK PCPLAY",
         [("这次直接买，继续往里走", "q"), ("回工房自己做，省下钱", "b")]),
        ("宝物馆要备三把魔法钥匙。发现原料没凑齐，你更想？", "WALK PCPLAY",
         [("按缺的材料逐项去找", "y"), ("在产材料的地图多逛几块", "c")]),
    ]),
    ("手头的钱怎么用", "以更快解锁、花钱省事和还掉债务区分当下投入。", [
        ("手头的钱已经够交这一期欠款。你会马上交吗？", "STORE WALK",
         [("现在交，先把这件事了掉", "y"), ("留到期限前，先攒出点余钱", "i")]),
        ("工房开了之后，冒险又攒了一笔钱。这笔你想先拨给哪边？", "WALK PCPLAY",
         [("买想学的新配方", "b"), ("多留一点给下次还款", "q")]),
        ("刚从古街道回城。身上的钱不宽裕，你先看哪个去处？", "WALK PCPLAY",
         [("去新开的铺子看看价", "c"), ("回行会找下一份委托", "g")]),
    ]),
    ("路线和线索", "择重熟路交付、场景探寻或解谜。", [
        ("在古街道拿到归还羽毛后，你会怎么用？", "WALK PCPLAY",
         [("当场回城，看看行会怎么说", "q"), ("先看看这一段还有什么没拾", "c")]),
        ("矿山的矿车没跑起来。你会先看哪边？", "WALK PCPLAY",
         [("看看动力装置旁的标记", "p"), ("去旁边的岔路找没见过的东西", "w")]),
        ("森林里站上蘑菇就能跳。你会先往哪边看看？", "WALK PCPLAY",
         [("走左边，接着往深处去", "g"), ("试一试右边那块小路", "w")]),
    ]),
    ("进度和闲逛", "同个地图是否折返以及何时办完手头任务。", [
        ("古街道找到那棵大树后，你更想先做什么？", "WALK PCPLAY",
         [("过去看看树旁是谁", "o"), ("先把这一段还没走的地方看一眼", "w")]),
        ("矿山暗处可以摸到装矿车木板的箱子。你喜欢怎么找？", "WALK PCPLAY",
         [("先记着缺几块，再朝箱子找", "y"), ("把没走过的岔路逐个逛完", "c")]),
        ("萝洁怀疑有魔法机关挡住深处。下次到类似地方，你会？", "SHOP STORE",
         [("先查查本作的提示", "p"), ("先按发现的路线自己试试", "i")]),
    ]),
    ("行会和地图目标", "有限注意力给手头事项、进阶或角色故事。", [
        ("刚到冒险者 E 级，森林和矿山同时开了。你先去哪？", "WALK PCPLAY",
         [("去常夜森林，看看新机关", "w"), ("去矿山，试试矿车", "i")]),
        ("行会说能接紧急任务了，你手上还有普通委托。先做哪边？", "GUILD WALK",
         [("收完现有委托再去晋级", "q"), ("接紧急任务，先往下推进", "g")]),
        ("夜里来到报告柜台，界面上写着尚余三次。你第一眼看哪项？", "NIGHT GUILD",
         [("看看等级提升到哪了", "k"), ("看看有没有新紧急任务", "g")]),
    ]),
    ("萝洁和莉兹的成长", "看新能力的先后顺序与使用动机。", [
        ("第一次切到萝洁，看到她能用的本领，你最想先弄清哪一项？", "STORE PUB PCPLAY",
         [("看看她的人偶是怎么回事", "i"), ("看看她会哪些莉兹用不了的魔法", "p")]),
        ("两姐妹开始点各自的技能树。你习惯怎么点？", "WALK PCPLAY",
         [("先把最常用的一种本领点起来", "t"), ("先挑一种还没用过的新本领", "i")]),
        ("古街道拿到冰属性魔法书。你会把注意力先放在哪？", "WALK PCPLAY",
         [("先看它给角色添了什么能力", "p"), ("记下捡到它的位置，再走下一段", "c")]),
    ]),
    ("同一趟的先后", "按已玩功能选择先后，保留多种冒险入口。", [
        ("森林里得让挡路的屏障消失。进这一段后你先找什么？", "WALK PCPLAY",
         [("先找屏障在哪，认清要开的路", "q"), ("先看看附近能互动的妖精", "w")]),
        ("萝洁到蒂塔的店第一次说上话。你更想留意哪边？", "WALK PUB",
         [("她们说了什么，各是什么性格", "o"), ("这家店之后会开哪些配方", "b")]),
        ("行会柜台能查晋级，也能直接报告任务。回来后你通常先看哪项？", "GUILD",
         [("先报告，这趟就算办完了", "q"), ("先查等级，看看离晋级多远", "k")]),
    ]),
    ("人物回顾", "记住互动关系而非人物常识。", [
        ("炉边莉兹说时间过得挺快。你更容易记住哪部分？", "ROOM",
         [("姐妹聊起这一路的语气", "o"), ("城里少见的这间安静屋子", "h")]),
        ("你记得莉兹和萝洁刚出现时的反差吗？哪边更抓你？", "PUB STORE",
         [("莉兹说走就走的劲头", "r"), ("萝洁有不同本领却没她那么冒失", "s")]),
        ("雅娅在广场转达蕾米丽亚的委托时，你更在意什么？", "GUILD PUB",
         [("两姐妹各自是什么反应", "o"), ("下层为什么变成现在的样子", "s")]),
    ]),
    ("地图回顾", "区分画面记忆、探索以及亲手找到办法。", [
        ("回想古街道第一次冒险，哪段更有印象？", "WALK PCPLAY",
         [("看到大树旁的人，知道他是谁", "s"), ("按行会要求走到第三区", "q")]),
        ("森林那一段，你更容易记住什么？", "WALK PCPLAY",
         [("黑里一点亮才看见的小东西", "c"), ("踩上蘑菇之后，路忽然有了高低", "a")]),
        ("哪样最能让你想起王家地图？", "COURT PALACE",
         [("庭院里突然出现的立体影像", "a"), ("蓝毯方台旁那些发亮的地方", "p")]),
    ]),
    ("进展回顾", "问真正获得的资源感、路线体验和日常节奏。", [
        ("第一次用归还羽毛回城，哪一刻更有完成感？", "WALK PCPLAY",
         [("发现出门总算有了省路的办法", "y"), ("回来得知已经升到冒险者 E 级", "g")]),
        ("矿山矿车能继续开时，你觉得最好玩的是哪边？", "WALK PCPLAY",
         [("终于知道刚才那块材料用在哪", "p"), ("坐上去后能看见新的一段地图", "w")]),
        ("第一次到行会报告，哪一项让你觉得事情往前走了？", "GUILD WALK",
         [("手上的委托从待办变成做完", "q"), ("知道自己离下一级又近了点", "g")]),
    ]),
    ("故事与工房回顾", "区分故事线、双视角和手工成品带来的记忆。", [
        ("古街道回来，工房终于能炼金了。你当时更高兴哪件事？", "WALK PCPLAY",
         [("手里的材料总算能做成东西", "b"), ("森林和矿山有地方可以去了", "w")]),
        ("几次切换视角下来，你还想多看哪一面？", "STORE PUB",
         [("莉兹直接赶过去看看会怎样", "r"), ("萝洁怎么看待姐妹的处境", "s")]),
        ("回头想起蕾米丽亚找上姐妹俩，你更在意哪条线？", "PUB STORE",
         [("工房和欠款怎么一步步有了着落", "q"), ("姐妹怎么理解蕾米丽亚的安排", "o")]),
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
            'interpretation_boundary': "Steam 原生本体的工房、城镇、行会、地图谜题和故事。2022 日文原作实玩记录只交叉核对与 Steam 公版机制相符的序章和常规冒险，不纳入另行安装的内容。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.liz-and-rose-alchemy-factory", "莉兹与萝洁的欠金工房", ["steam-3143550"],
    "AQ organization 开发、Shiravune 与 Co-FUN Games 发行的《莉兹与萝洁的欠金工房 ～负债姊妹的炼金日志～》，Steam 2026-04-22 商店日期、Windows 公版 22880422。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("两姐妹视角按剧情切换，不假设可以随时切人。",
           "第三方攻略仅核对非露骨的 RPG 功能、地名与开放顺序；英文材料中游戏地名没有可靠简中对照时采用场景描述。",
           "尚余次数是截图的界面信息，题目不假设每次对话或移动会扣一次。",),
)]
