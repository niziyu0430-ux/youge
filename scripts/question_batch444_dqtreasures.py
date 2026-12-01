from question_authoring import SIGNALS, pack


PREFIX = "DQTRES"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Square Enix 简中 Windows 正式一般版", "https://store.steampowered.com/app/2021210/DRAGON_QUEST_TREASURES/?l=schinese", "official_store", "卡缪、玛雅、无尽龙之大地、七龙石、龙之短剑、怪物伙伴、六岛及本体据点、竞争团。", "Steam 正式原生 Windows"),
    reference("PC", "Square Enix Windows 发售公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5124583599318345727", "official_documentation", "确切原生 Steam 分发与发售。", "正式 PC 一般版"),
    reference("DEV", "Square Enix 发布的寻宝与怪物玩法", "https://www.square-enix-games.com/en_GB/tagged/products%3ADRAGON%20QUEST%20TREASURES", "official_documentation", "Windows 寻宝提示、三位怪物视野、滑翔等联手能力、宝物归库与招募。", "只取官方 PC 本体能体验的功能"),
    reference("BASE", "Square Enix 据点设施说明", "https://www.dragonquest.jp/treasures/howto/base.html", "official_documentation", "宝物库展示与磨亮、宿舍管理、团升级后派出伙伴小队、回收素材宝物。", "Windows 同版本功能，成就和实玩对照"),
    reference("PRESS", "Square Enix 中文寻宝实机资料", "https://www.gcores.com/articles/154653", "official_documentation", "发行商公开的中文术语：猫夏和豚布、宝物占卜与吻合度、列车、鉴定及传奇品质。", "同一发行商资料，基本流程适用于 Windows"),
    reference("ACH", "简体中文 Steam 本体成就", "https://steamcommunity.com/achievements/2021210?l=schinese", "official_documentation", "宝物罗盘、鉴定、硬币、给伙伴喂食、换团旗、铁路任务、设施派对、旅行者任务、联手探索。", "官方 Windows 成就"),
    reference("PLAY", "原生 Windows 中文实玩", "https://store.steampowered.com/app/2021210/DRAGON_QUEST_TREASURES/?curator_clanid=36763503&l=schinese", "firsthand_gameplay", "探索各岛、宝物鉴定、轨道和小队能力，Steam 购买用户实际玩法。", "Windows 本体"),
    reference("BUILD", "Steam 公开 Windows 构建", "https://steamdb.info/app/2021210/depots/", "community_reference", "public 11204329；豪华版奖励为另列商品。", "原生 Windows 正式仓"),
]


SLOTS = [
    ("兄妹踏上浮空岛", "以开头、七龙石与龙之短剑为早期实装。", [
        ("卡缪和玛雅登上新岛，你会先关心什么？", "STORE PLAY",
         [("先把附近一圈看看清楚", "w"), ("想弄清精灵为什么带他们来", "s")]),
        ("龙之短剑让你听懂怪物了，你先想试什么？", "STORE",
         [("看看这只怪物愿不愿意跟着走", "o"), ("想弄懂它擅长怎么找东西", "p")]),
        ("听到七龙石的传说，你会先给自己定哪件事？", "STORE PRESS",
         [("先追七龙石的下落", "q"), ("先在这座岛找第一批宝物", "c")]),
    ]),
    ("坐哪趟列车", "出发前可选岛、看吻合及推进铁路主侧任务。", [
        ("占卜说旧岛吻合度高，新岛没去过。上哪趟车？", "PRESS DEV",
         [("去旧岛，把这队擅长的东西找出来", "y"), ("去新岛，想看看那里的地形", "w")]),
        ("猫夏和豚布给了占卜结果，你会为它调整队伍吗？", "PRESS DEV",
         [("会，换上跟目的地更合的怪物", "b"), ("先不换，伙伴用顺比数字重要", "t")]),
        ("龙之铁路的任务还能做，但岛上也有宝。先去哪？", "ACH STORE",
         [("先修路，之后去别处方便", "y"), ("继续寻宝，这一趟就想把包带满", "c")]),
    ]),
    ("罗盘与怪物看见的画面", "近场视野和局内探索真实，两三视角只说明存在。", [
        ("宝物罗盘有方向了，你会立刻跟上吗？", "ACH DEV PRESS",
         [("跟过去，看看那一片有什么", "w"), ("先把周围几个参照物认清", "p")]),
        ("三个怪物视野不太一样，你先用哪一张？", "DEV",
         [("先看有明显地形的那张", "p"), ("多对照另外两张，看清了再挖", "y")]),
        ("同伴突然对附近有反应，你先要确认什么？", "PRESS DEV",
         [("先看罗盘还指是不是同一个方向", "p"), ("到眼前几个看着像的点转一转", "w")]),
    ]),
    ("怪物的联手探索", "滑翔、腾跳和进洞属虚构能力与探索选择。", [
        ("眼前有个缺口，队里有会滑翔的。你想试吗？", "DEV ACH",
         [("滑过去，想看看对面有啥", "i"), ("先绕一圈，把这一侧看清楚", "w")]),
        ("这趟只能带几只怪物，你先补什么能力？", "DEV STORE",
         [("选能帮我上高台或去新路的", "w"), ("选擅长找这座岛的宝物的", "y")]),
        ("才会用一种联手探索，你下一站想先去哪？", "DEV ACH",
         [("在熟悉的地方试试新的走法", "f"), ("带它去没走过的地形看一眼", "w")]),
    ]),
    ("回总部鉴定还是多逛", "宝物需要回总部鉴定，已核实际品质与评估。", [
        ("已经挖到几件宝物，你要先上回程列车吗？", "PRESS DEV",
         [("先回去鉴定，看看值多少", "y"), ("再绕一下，想多挖一件再回", "w")]),
        ("第一次鉴定出传奇，你会先看哪一项？", "PRESS ACH",
         [("先看它在系列里是什么东西", "s"), ("先看鉴定价能帮团升多少", "g")]),
        ("同一件宝物见到另一种品相，你还想带回去吗？", "PRESS",
         [("想，看看两件鉴定出来差多远", "c"), ("先留空位给没发现过的东西", "y")]),
    ]),
    ("招募、喂食和硬币", "正式本体模组，不要求非本体奖励怪物。", [
        ("有新怪物想加入，你会先看它哪边？", "STORE DEV",
         [("看它的联手能力能去哪儿", "b"), ("想招最想带在身边的那种", "r")]),
        ("第一次要喂伙伴时，你想怎么分？", "ACH DEV",
         [("先照顾常用的怪物伙伴", "o"), ("留给下次打算新带的伙伴", "g")]),
        ("刚有一枚能装备的硬币，你先试在哪儿？", "ACH DEV",
         [("配常用队伍，看看有没补到缺项", "b"), ("换一位陪去新岛，试出个新搭法", "i")]),
    ]),
    ("团旗、库房和派遣", "后期派遣留前期团旗或升级。", [
        ("据点能换团旗了，你挑哪一种？", "ACH STORE",
         [("能一眼认出是我们探险团的", "a"), ("把本次最喜欢的图案换上", "c")]),
        ("新团等级能派自己的一队怪物，你先派去哪里？", "BASE DEV",
         [("派到能带回我缺的材料的岛", "y"), ("派到队伍占卜看好的岛碰碰运气", "i")]),
        ("宝物价值凑到进阶了，你最想先看据点哪里？", "STORE BASE",
         [("看看新设施都能做什么", "y"), ("先去宝物库，看这一趟加了什么", "c")]),
    ]),
    ("在收藏与故事之间", "陈列、支线与重新上岛分别可答。", [
        ("宝物库能展示了，你先从带回的东西挑什么？", "BASE DEV",
         [("就摆最喜欢的那个留下看", "a"), ("挑最值得单独记住的那件传奇", "c")]),
        ("想接个旅行者任务，也能继续去找龙石。你先走哪边？", "ACH STORE",
         [("先追布丽莎或者另一位旅人的事", "r"), ("沿七龙石的线索继续", "q")]),
        ("据点和新岛都已开放，你会多留一会儿吗？", "STORE PLAY",
         [("留着整理伙伴，看看团旗和箱子", "y"), ("直接搭车，想看看新岛的样子", "w")]),
    ]),
    ("回顾第一次寻宝", "有入口、开挖和鉴定都可答。", [
        ("第一次拿出宝物罗盘，你哪一刻更兴奋？", "ACH DEV",
         [("它真的把方向指出来时", "f"), ("同伴能看到我看不到的位置时", "p")]),
        ("怪物视野对上地图后，你最满足哪一下？", "DEV PRESS",
         [("两张看似无关的图终于对上", "p"), ("找到旁边平时根本不去的那个点", "w")]),
        ("捧回第一件要鉴定的宝物，你最在意什么？", "PRESS ACH",
         [("揭开名字前那点好奇", "c"), ("把它带回家，这一趟才算收工", "g")]),
    ]),
    ("回顾喜欢的怪物类伴侣", "招入、喂食和联手探索各有意义。", [
        ("第一次招到想要的怪物，你高兴哪件事？", "STORE DEV",
         [("终于能把喜欢的怪物带走", "r"), ("原来到不了的地方能去看看", "w")]),
        ("第一次喂了怪物伙伴，你先想到什么？", "ACH STORE",
         [("这只以后也是我们探险团的人", "o"), ("知道它需要什么，出发更有准备", "y")]),
        ("用联手探索找到一个新点时，你更享受哪边？", "DEV ACH",
         [("怪物能力和地形刚好配起来", "b"), ("转过去才知道原来藏着这些", "w")]),
    ]),
    ("回顾建成自己的据点", "早期团旗、库房和后增设施纪念都可替换。", [
        ("想起第一次立团旗，什么更像是自己的据点？", "ACH STORE",
         [("兄妹俩真的有了个落脚处", "h"), ("能夹进喜欢图案、布置自己东西", "a")]),
        ("宝物库里慢慢排满了，你最喜欢看什么？", "BASE ACH",
         [("小时候见过的道具一件件上架", "s"), ("自己选出来的收藏摆在一起", "c")]),
        ("开完设施庆祝派对，你最记得什么？", "ACH BASE",
         [("一路认识的伙伴都凑到这儿", "o"), ("本来空着的据点又建成了一处", "g")]),
    ]),
    ("回顾浮空岛为何值得返回", "各岛画面、铁路或同一小队均可答。", [
        ("在几座浮空岛里，你为什么回同一座？", "STORE DEV",
         [("风景让我愿意再走一次", "a"), ("还想用这支队把漏的宝找出来", "c")]),
        ("走完龙之铁路的任务，你最想记住哪部分？", "ACH PLAY",
         [("开了新的站，可以少跑一截", "y"), ("车站一点点连上，有了新可去处", "w")]),
        ("想带卡缪、玛雅再玩一小段，你挑什么？", "STORE PRESS",
         [("再和熟悉伙伴掘一次宝", "o"), ("去一座新的浮空岛看它长什么样", "w")]),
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
            'interpretation_boundary': "采用无尽龙之大地的本体单人能力、选岛乘车、宝物罗盘/怪物视野、招募/派遣、鉴定、据点和换旗。无需 Deluxe Edition 或联机。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.dragon-quest-treasures", "勇者斗恶龙 寻宝探险团 蓝色眼眸与天空罗盘", ["steam-2021210"],
    "Square Enix 与 TOSE 的 Steam 原生 Windows 正式一般版 2023-07-14，简体中文，public 11204329。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("卡缪、玛雅、宝物罗盘、联手探索、团旗等按简中本体用词。",
           "可用早期内容替换高级派遣、铁路进度和派对题。",
           "题目仅游戏内虚构寻宝和伙伴操作。",),
)]
