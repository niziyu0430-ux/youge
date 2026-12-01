"""Windows 正式版《魔王的迷宫》专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'LABDK_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Top Hat Steam 简中正式页",
           "https://store.steampowered.com/app/1804010/?l=schinese",
           "简中名、Windows 单人、步卒、主君与城堡的故事起点；原本体复古视觉。",
           "游戏自 2025-05-13 起正式发售，独立体验版不作为题目依据。"),
    source("LIVE", "开发组 1.21 和 New Game+ 正式公告",
           "https://steamcommunity.com/app/1804010/allnews/",
           "1.21 主分支公告列茶屋箱、商人指南针、北向地图、HUD、宽屏、颗粒；二周目正式上线公告列通关门槛和补充故事。",
           "凡依赖新增内容的题明确先决条件。"),
    source("ACH", "Steam 官方成就条件",
           "https://steamcommunity.com/achievements/1804010",
           "完成或跳过教程、泡茶、合成道具等本体功能。",
           "题面不介绍暴力类成就。"),
    source("MAP", "Darklizard 本体探索与房间截图",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3483600720",
           "序章、Shrines、Tower of Repetition 各层纸图、琵琶、雕像、浴场、六边房、末塔画和底座。",
           "一手 Steam 实玩，仅取图示与谜题交互。", "firsthand"),
    source("CAT", "作者 J. R. Hudepohl 谈城堡与猫又",
           "https://www.dreadcentral.com/interviews/491123/labyrinth-of-the-demon-king-j-r-hudepohl-breaks-the-seal-on-the-cursed-castle-to-tell-us-whats-inside/",
           "作者解释茶屋、猫又和城堡依照日本怪谈营造的氛围。",
           "取游戏设定。"),
    source("SOUND", "作曲者 David Remu Daifuku 音景访谈",
           "https://www.pcgamer.com/games/horror/my-favorite-horror-game-of-2025-sounds-like-a-literal-nightmare-because-its-composer-sampled-the-creaking-of-an-old-house-and-a-metal-saw-scraping-an-instrument-that-sounded-horrifying-yet-could-have-been-made-in-feudal-japan/",
           "作曲者说明老房响动、异样弦音及烘托游戏氛围的声音设计。",
           "只谈游戏里的听感。"),
    source("PLAY", "Nitro Rad 正式版实玩画面",
           "https://www.youtube.com/watch?v=EY_dUCGrpMQ",
           "3:20 画面与音景；9:28 探索；18:12 地图与人物；20:56 游戏谜题。",
           "一手录像；以本体可见交互为准。", "firsthand"),
]


GROUPS = [
    ("序章怎么进", "入局时在背景、引导和自己的节奏之间做取舍", [
        ("初次教程", "开局给你完整教程，也能跳过。你怎么开这局？",
         [("先把教程打完", "t"), ("跳过，进村再自己摸索", "w")], "ACH"),
        ("步卒的来历", "序章讲完步卒为什么来找主君，接下来你想先留意什么？",
         [("留意后来谁还提起主君", "s"), ("看看这段故事会把我带到哪", "w")], "STORE"),
        ("洞口村落", "从洞里走到村边，路一下子宽了。你先干嘛？",
         [("沿村边走一小段", "w"), ("先往城堡入口走", "q")], "MAP"),
    ]),
    ("神龛与纸图", "确认位置、保存进度或先去探索", [
        ("入口神龛", "刚进重复之塔就发现神龛，你会怎么安排？",
         [("先存一下，回头有个落点", "pace_flexible"), ("先看看近处房间，再回来存", "w")], "MAP"),
        ("楼层纸图", "桌上捡到这一层的纸图。你会当场打开吗？",
         [("先看楼梯通向哪", "navigation_information_review"), ("到第一个难认的岔口再看", "w")], "MAP"),
        ("更新指南针", "1.21 版的茶屋商人有指南针。你会带上吗？",
         [("带上，走晕了好和纸图对照", "y"), ("继续靠门和房间认路", "w")], "LIVE"),
    ]),
    ("走进茶屋", "在停留、人物和整理物件之间安排先后", [
        ("茶屋的席位", "第一次进茶屋，四下终于安静了。你会先做什么？",
         [("坐下看看泡茶的演出", "h"), ("先跟茶屋里的猫又聊聊", "r")], "CAT"),
        ("茶屋储物箱", "更新后回茶屋，包里还装着旧楼层的物件。怎么整理？",
         [("先把暂时用不上的放进箱子", "y"), ("先核对物品说明再决定放什么", "navigation_information_review")], "LIVE"),
        ("内院的方向", "从第一座塔出来到内院。你下一站想去哪？",
         [("先看看这处院子的各个出口", "w"), ("先去茶屋，在安全处待一会", "h")], "MAP"),
    ]),
    ("解谜从哪里看", "在说明、形状和物件线索中选择起点", [
        ("雕像屋", "屋里摆着几尊能挪动的像，旁边还有纸条。你先看哪样？",
         [("读纸条，看看它在说谁", "s"), ("围着雕像看，找外形差别", "p")], "MAP"),
        ("琵琶座", "碰见琵琶和它的摆放处。你会立刻交互吗？",
         [("放上去，看看屋子有什么动静", "i"), ("先看摆放处周围还有没有提示", "p")], "MAP"),
        ("墙上卷轴", "重复之塔里看到一幅可细看的墙上卷轴。你先做什么？",
         [("停下来读一遍再走", "s"), ("先把旁边走廊看完，再回来看", "w")], "PLAY"),
    ]),
    ("楼层怎么串", "在纸图、门与跨塔路线间分配浏览时间", [
        ("汤池标色", "浴场纸图把水池标成几种颜色。你会怎么认路？",
         [("摊开图，把颜色和房间对上", "y"), ("去池边看一遍，再回来看图", "w")], "MAP"),
        ("六边形房间", "来到四面都是门的六边房。你准备怎么找路？",
         [("认准进来的门，挨着看一圈", "y"), ("挑一扇好奇的门先进去", "w")], "MAP"),
        ("两座塔", "从内院能去浴场，也能走另一边进有六边房的塔。你想先去哪里？",
         [("先去浴场看看不同颜色的池", "w"), ("先探另一座塔的楼层和房门", "p")], "MAP"),
    ]),
    ("景象变化", "选择怎样回应地图空间、线索与演出的变化", [
        ("带像过塔", "在另一座塔找到能带回第一座塔佛龛的雕像。你会什么时候回去？",
         [("现在就带回去，看佛龛会怎样", "p"), ("先探索当前这层，再顺路回去", "q")], "MAP"),
        ("末塔底座", "末塔门厅有木钱底座，也有一幅大画。你先停在哪？",
         [("先看画上画了什么", "a"), ("先看底座怎么摆木钱", "p")], "MAP"),
        ("浴场近路", "浴场里推开的架子露出一条近路。你先做什么？",
         [("穿过去，看看另一头通哪间屋", "w"), ("先翻地图确认连起来的两边", "navigation_information_review")], "MAP"),
    ]),
    ("画面留多少", "在界面提示、构图和颗粒质感中取舍", [
        ("界面开关", "新版可以藏起游玩界面。逛城堡时你会怎么设？",
         [("关掉，想看一张完整清爽的画面", "a"), ("留着，走路时方便扫一眼状态", "management_status_review")], "LIVE"),
        ("画幅选项", "你打算用宽屏重进茶屋。画幅会选哪个？",
         [("用宽屏，把茶屋两边都看开", "a"), ("用原画幅，看那种老游戏构图", "h")], "LIVE"),
        ("颗粒选项", "走廊的画面颗粒挺重。能调淡的时候你会怎么选？",
         [("调淡，走动时看物件更舒服", "management_status_review"), ("留着，就喜欢墙面那层旧录像感", "a")], "LIVE"),
    ]),
    ("整理与暂歇", "游戏内有限时间先做人物、收藏或休整", [
        ("佛龛来回", "第一座塔的佛龛有一处空位，你发现它之后会怎么样？",
         [("先把这个地方记下来，遇到相关物件再回来", "c"), ("继续走，看看这一层还有没有能读的线索", "s")], "MAP"),
        ("存前走廊", "准备收工，存档的祭坛和一条没看的走廊都在附近。你先去哪里？",
         [("去祭坛，当今天的停点", "pace_flexible"), ("把走廊看到头再回来存", "w")], "MAP"),
        ("泡茶演出", "泡茶的成就已经拿到，下次回茶屋还会再泡吗？",
         [("会，回来就想坐一下", "h"), ("有别的事就直接去做", "q")], "ACH"),
    ]),
    ("哪种声音留下来", "回看不同声景的记忆", [
        ("旧宅响动", "现在回想城堡，你先想起哪类声音？",
         [("长廊里像木头在动的细响", "w"), ("忽然响起来、听不出是什么的弦音", "a")], "SOUND"),
        ("茶屋与外面", "茶屋里外的声音反差，你更想重听哪一段？",
         [("茶屋坐下来之后的安静和音乐", "h"), ("离开茶屋，耳边又变复杂那一段", "a")], "PLAY"),
        ("四口钟", "想起那座塔的四口钟，你记住了哪一部分？",
         [("舍不得快走，想再听钟声变化", "a"), ("记得沿几个楼层逐一找到钟", "c")], "MAP"),
    ]),
    ("哪道题最记得", "回想具体谜题中吸引自己的部分", [
        ("木钱进画", "末塔木钱摆好、画后有路，你更记得哪一刻？",
         [("把几个分开的物件终于用到一起", "p"), ("走近那幅画，画里的景真成了下一间", "w")], "MAP"),
        ("浴场拼图", "回头想浴场那张图，什么让你更有印象？",
         [("彩色池子像一张大拼图", "p"), ("一开始只顾着看那座旧浴场长什么样", "a")], "MAP"),
        ("雕像回去", "回去把像放回佛龛时，你觉得哪件事最有意思？",
         [("那么早见过的佛龛，后来又用上了", "p"), ("另一座塔的东西终于回到它该在的地方", "s")], "MAP"),
    ]),
    ("城中人物", "回想故事起点、独处场景和对话", [
        ("主君与城", "玩过以后，步卒的故事是什么留住了你？",
         [("一直想知道主君后来发生了什么", "s"), ("想看看步卒眼里的城还能有多怪", "w")], "STORE"),
        ("猫又与步卒", "茶屋猫又的片段，哪个部分你更想再看？",
         [("对话，对方愿意跟步卒聊些什么", "r"), ("她坐在茶屋里，让整个院落看着有人住", "h")], "CAT"),
        ("通关再进城", "通关后开过二周目的话，哪点让你想继续？",
         [("看看再见到旧面孔时会说什么", "r"), ("把补充的见闻放回第一轮的故事里", "s")], "LIVE"),
    ]),
    ("最后想复看什么", "在构图、记录和搜奇中选择", [
        ("老画面", "如果只留一幅游戏画面，你会挑哪张？",
         [("暗走廊里像旧主机游戏的粗像素", "a"), ("门打开那刻，里面第一次露出的房间", "w")], "PLAY"),
        ("楼层路线回看", "走完几座塔再回想，你最想把哪样留在手头？",
         [("把自己走过的楼层和近路画出来", "game_recording"), ("记下看见过的怪房间和奇怪摆设", "c")], "MAP"),
        ("地下地图", "重复之塔地下也有一张纸图。回想拿到它的那一刻，你更在意什么？",
         [("原来下面还有这么一块能走的地方", "w"), ("又多了一张能和楼上对着看的图", "c")], "MAP"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LABDKS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'LABDK_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="民俗鬼怪只用于虚构故事、像素画面、纸图、茶屋与游戏谜题。专有中文地点采用便于辨识的译名；涉及攻略的出处只用于核对标注的物件、空间或演出。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="labyrinthdemonkingsteam", title="魔王的迷宫", game_ids=["steam-1804010"],
    scope="J. R. Hudepohl 和 Top Hat 2025 年发售的 Steam Windows 本体。已正式加入的 1.21 和二周目内容有明确前提。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "首轮和换题均可用本体内容；遇到未进二周目、未更新或未到某座塔时可切换情境。",
        "以玩家取舍和体验为答题目的，题面不提供谜题解法。",
    ],
    modes=[dict(id='default', label="魔王的迷宫 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
