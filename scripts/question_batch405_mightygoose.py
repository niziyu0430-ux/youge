from question_authoring import SIGNALS, pack


PREFIX = "MYGOOS"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 暴走大鹅简中正式版", "https://store.steampowered.com/app/1299360/Mighty_Goose/?l=schinese", "official_store", "官方中文、Windows、单人和本地双人、角色、游戏内芯片。", "不要求联机或补交额外费用。"),
    reference("BUILD", "SteamDB Windows public", "https://steamdb.info/app/1299360/depots/", "community_reference", "9072793 正式公开构建。", "早期测试和竞速区别于当前。"),
    reference("CN", "PLAYISM 中文官方介绍", "https://playism.com/cn/game/mighty-goose/", "official_documentation", "空虚王、合作伙伴、街机画面、星球风貌。", "仅引用虚构叙事、造型和模式。"),
    reference("WATER", "PLAYISM 刻托正式发布中英文公告", "https://playism.com/cn/news/2022/0419/1390/", "official_documentation", "水之世界、刻托星球、免费已上、鱼人、本地双人。", "按英文同公告补充明确的通关条件。"),
    reference("GATE", "PLAYISM 刻托英文发布说明", "https://playism.com/en/news/2022/0419/1390/", "official_documentation", "通关后才可以游玩刻托水下关。", "未玩者使用同槽基础替代。"),
    reference("NEWS", "PLAYISM 正式 Steam 更新", "https://steamcommunity.com/app/1299360/allnews/", "official_documentation", "判级、星图、瓦克指挥官、辅助角色和 MegaGoose 芯片。", "忽略已过期赛事和预告。"),
    reference("COOP", "Steam 同版本开发者的本地双人答复", "https://steamcommunity.com/app/1299360/discussions/0/3075377162316244184/", "official_documentation", "第一关找到鸭子后可在暂停页开本地二人。", "只用开发者证实的可用版本，双鹅旧讨论未作为机制。"),
    reference("ACH", "Steam 官方本体成就", "https://steamcommunity.com/achievements/1299360", "official_documentation", "章节、金币总量、评级、追加模式 New Game Plus、空虚王。", "题面不要求取得成绩。"),
    reference("RUN", "Steam PC 初期实录", "https://www.youtube.com/watch?v=BgF7KANIAaY", "firsthand_gameplay", "头几个关卡、星图、普通鸭与画面。", "素材用来确认存在和早期体验，不引用实际动作打法。"),
    reference("STAGE", "实机竞速玩家的关卡索引", "https://www.speedrun.com/mighty_goose/levels", "firsthand_gameplay", "本体空虚监狱、Zandbak、Bugga'Veo、追加关图及刻托。", "不采用竞速攻略。"),
    reference("PLAY", "SecretAgentKiiN 的 PC 实玩记录", "https://steamcommunity.com/profiles/76561198087794419/recommended/1299360", "firsthand_gameplay", "是否带 AI 同伴、每关评级、入口和本体 New Game Plus。", "不假定玩家自订任意按键或有无限续关。"),
]


SLOTS = [
    ("选哪颗星", "以地图、已走过的关和新剧情取舍。", [
        ("星图刚开了 Zandbak 星，空虚监狱也能重玩。你点哪边？", "RUN STAGE NEWS",
         [("去 Zandbak，看看这颗星的新景色", "w"), ("回空虚监狱，把刚上手那关再玩一遍", "t")]),
        ("走到 Bugga'Veo 前，你还有时间重玩一关。你现在怎么选？", "STAGE NEWS PLAY",
         [("先进 Bugga'Veo，看看下一段是怎样的", "w"), ("回已经开过的关，试着把评级提上去", "k")]),
        ("刚回到星图，有条新路也有上次打过的地标。你计划先做什么？", "NEWS STAGE",
         [("去没见过的关卡看一眼", "w"), ("回原路找上次没留意的旁边区域", "c")]),
    ]),
    ("伙伴带谁", "用可选伙伴和单机取舍区分熟悉感、好奇心和试不同组合。", [
        ("普通鸭刚加入，已经能选伙伴了。下一关你想让它跟着吗？", "COOP RUN PLAY",
         [("叫它跟来，想看这对鸟一起跑关", "o"), ("先让大鹅单走一关，熟悉基本手感", "t")]),
        ("瓦克指挥官已在伙伴菜单，普通鸭也没用厌。你带谁去下一站？", "NEWS CN PLAY",
         [("换瓦克，看看新搭档和大鹅的表现", "i"), ("带普通鸭，想留着早期那对搭档", "r")]),
        ("碰到一关想重打，伙伴也能换。你会先改哪项？", "CN NEWS PLAY",
         [("换另一位相伴，看看关卡能不能改出新感觉", "b"), ("伙伴先不动，专心把自己的节奏练熟", "t")]),
    ]),
    ("芯片和外观", "从游戏菜单选一套或微调既有搭配。", [
        ("新芯片已经入菜单，自己常用的那块也在。你这关怎么配？", "STORE NEWS",
         [("装上新的试一局", "i"), ("保留已经顺手的，想先把这关玩好", "t")]),
        ("看到 MegaGoose 芯片时，你想怎么安排接下来的几分钟？", "NEWS PLAY",
         [("带它到旧关，看看新芯片的游戏表现", "f"), ("把时间留给开下一关，先沿用原来那套", "q")]),
        ("同一关重开前，芯片和同伴都能选。你只想改一样，会先动哪个？", "STORE CN PLAY",
         [("留着同伴，只试一套不同芯片", "b"), ("保留芯片，带别的同伴看看", "i")]),
    ]),
    ("本地第二位玩家", "真有同伴可一起玩时才涉及双人，同时保留易答的单机替代。", [
        ("过了第一关，朋友就在旁边。你想现在开本地双人吗？", "COOP WATER GATE",
         [("让朋友接手小伙伴，一起进下一关", "o"), ("先自己多熟悉一关，下次再一起玩", "t")]),
        ("玩到普通鸭加入后，下一关还是你自己玩。你会带着 AI 鸭吗？", "COOP RUN PLAY",
         [("带上，想再看它跟大鹅的互动", "o"), ("先只选大鹅，想看看独自闯关的感觉", "r")]),
        ("已经能本地双人。这次重开哪个更适合两个人？", "GATE COOP STAGE",
         [("先挑熟悉的空虚监狱，让新来的人熟路", "o"), ("挑已经开放但两人都没试的新关", "i")]),
    ]),
    ("读关卡评分", "区分刷一关、继续新景或收集。", [
        ("这关刚结算，等级差一档到 S，下一站也开了。你做什么？", "ACH PLAY NEWS",
         [("回去重打，试着把这个等级提一档", "k"), ("去下一站，先看看新的星球", "w")]),
        ("一关拿到了你能接受的评级，但几路金币没走到。你想怎么继续？", "ACH PLAY",
         [("再开一下，去找漏下的金币", "c"), ("先沿星图往前，不管这一轮的金币", "q")]),
        ("Bugga'Veo 的评级没变，路上表现却已经比之前顺了。你再试吗？", "NEWS ACH PLAY",
         [("重开一次，想确认刚才的进步能不能留下", "f"), ("回星图挑下一项，先把故事走下去", "s")]),
    ]),
    ("后续内容从哪进", "用已开放的免费关、故事起点和重玩入口安排时间。", [
        ("主线打完，星图开了刻托。只空一会儿，你会先去哪？", "WATER GATE STAGE",
         [("开水世界，看看鱼人和水下的颜色", "w"), ("回一关地面的旧地图，回味原来的画面", "r")]),
        ("空虚王这一段结束后，能进入 New Game Plus。你会现在进吗？", "ACH PLAY",
         [("先进，想试一遍关卡会怎么变", "i"), ("先在原本星图里把旧关评级补一下", "k")]),
        ("还没到故事结尾，只够再玩一小会儿。你从星图点什么？", "CN STAGE PLAY",
         [("开新的主线关，看看离空虚王还有多远", "s"), ("挑眼熟的一关短玩几分钟", "h")]),
    ]),
    ("跳过去前看什么", "聚焦游戏像素台阶及视觉，不提供战斗或现实能力动作。", [
        ("刚进新地图，画面有一处高台，也有平路往前。你先看哪边？", "CN RUN STAGE",
         [("去高台看像素背景还画了什么", "w"), ("沿平路继续，看下一块屏幕出现什么", "q")]),
        ("初到星球，连续几处落点的节奏已经摸到一半。你想怎么继续？", "CN RUN",
         [("这段放慢一点，练顺常错的那个点", "t"), ("保持现在的速度，去看下一片景", "w")]),
        ("刚换到水下和地面颜色很不一样的刻托。你怎么跑这趟？", "WATER GATE",
         [("慢一点，留意鱼人和水下的背景", "a"), ("按自己的老节奏一路往前", "t")]),
    ]),
    ("一趟里多想留什么", "用金币、已开关和虚构角色推进决定当前目的。", [
        ("空虚监狱的旧路线还熟，角落有金币没捡到。进场后你想干嘛？", "STAGE ACH PLAY RUN",
         [("去漏掉的地方，顺手补那几枚金币", "c"), ("练原本直通路线，看还顺不顺", "t")]),
        ("要接着追空虚王了，伙伴菜单里还有没看过的角色。你先开哪页？", "CN STORE PLAY",
         [("看看新角色的造型再决定", "a"), ("从星图直接开下一段故事", "s")]),
        ("已经玩了几关，朋友问哪关能看懂这个游戏。你想带他看哪种片段？", "WATER CN RUN STAGE",
         [("星图上第一关和最早加入的普通鸭", "o"), ("挑一关后面的地图，看看另一个星球", "a")]),
    ]),
    ("大鹅和普通鸭留下什么", "区分街机放松、角色身份和同伴投射。", [
        ("回想普通鸭跟上大鹅时，你最先记得哪一点？", "COOP RUN PLAY",
         [("两只鸟跑在一块儿的样子", "o"), ("之后自己能给大鹅换不同搭档", "i")]),
        ("第一次听到大鹅的叫声，有什么让你记住它？", "CN RUN",
         [("角色还没看清，已经听出是它", "r"), ("叫声和这套街机画面放在一块儿很荒唐", "a")]),
        ("回想大鹅穿过几个星球，你想再见到谁？", "CN NEWS RUN",
         [("最早陪它走的普通鸭", "o"), ("作为关卡故事主角到处跑的大鹅", "r")]),
    ]),
    ("最清楚的一块背景", "回忆星球色调、人物与游戏过程。", [
        ("回想空虚监狱一开场，你更记得哪样？", "CN RUN STAGE",
         [("监狱舱里一格一格铺开的像素画面", "a"), ("第一次摸到大鹅动作节奏的时候", "t")]),
        ("到过刻托以后，最想再看哪样？", "WATER GATE",
         [("鱼人和大鹅出现在同一场景", "o"), ("满屏水下和地面不同的颜色", "a")]),
        ("在星图认识到几个地点以后，你最愿意记下哪处？", "CN NEWS STAGE",
         [("最早能重开的空虚监狱", "r"), ("第一颗风格和起点很不一样的星球", "w")]),
    ]),
    ("玩熟一关的记忆", "区分分数、组合和拾取体验的回顾。", [
        ("第一次把一关评级提高，留下的满足来自哪边？", "ACH PLAY",
         [("看见结算字母确实升了一档", "k"), ("知道原本卡过的那段终于变顺了", "f")]),
        ("回想第一次觉得给大鹅配得顺手了，你最先记起什么？", "STORE NEWS PLAY",
         [("一位留了很多关的搭档", "r"), ("换了芯片之后发现还能这样玩", "b")]),
        ("回想走过不止一回的地图，什么推动你再开那一关？", "STAGE ACH PLAY",
         [("还想补回上回漏过的几枚金币", "c"), ("还想把当时的节奏完整再跑一次", "t")]),
    ]),
    ("一趟之后的选择", "从本体还想看的一段、另一局和伙伴回忆落点。", [
        ("终于在星图上走到空虚王那一关，你回头最愿意留哪段记忆？", "CN ACH STAGE",
         [("一路把几个新星球都走过了", "w"), ("最初的伙伴跟大鹅一个个熟起来", "o")]),
        ("以后再进本体，你想怎样重看那只大鹅？", "CN NEWS PLAY",
         [("换一个已经开放的搭档看老画面", "i"), ("带普通鸭回空虚监狱走一圈", "r")]),
        ("这趟游戏关了之后，什么最可能让你想再开一次？", "CN ACH RUN",
         [("试着把常玩的一项评级再提一档", "k"), ("回味曾经过的一片像素星球", "a")]),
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
            'interpretation_boundary': "只问游戏内关卡界面、造型、动作练习、表现和伙伴偏好。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.mighty-goose", "暴走大鹅", ["steam-1299360"],
    "Blastmode、MP2 Games 和 PLAYISM 的 Steam 1299360 Windows 正式作品。采用本体关卡、星图、伙伴、评分、芯片以及零额外收费的正式刻托篇。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2021-06-05 发售，Steam Windows 公开构建 9072793（2022-07-29），官方简繁中文。刻托是通关后免费内容，题位提供原始关卡替换。",
           "本地双人不是全包条件，伙伴由单人玩家或 AI 使用均可。题面不混《捣蛋鹅》等其他鹅主角游戏，也不用公开排行、现实动作或装备手法。",
           "关卡用英文原文及中文意思便于识别。",),
)]
