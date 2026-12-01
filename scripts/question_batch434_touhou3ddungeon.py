from question_authoring import SIGNALS, pack


PREFIX = "TH3DDNG"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Rabbit Tail Works 的简中正式商店及实机图", "https://store.steampowered.com/app/1622510/Touhou_3D_Dungeon/?l=schinese", "official_store", "神社醒来、灵梦带路、幻想乡、灵梦与魔理沙及角色切换会影响场面。", "原生 Windows 正式本体"),
    reference("MANUAL", "开发者 Windows 手册", "https://store.steampowered.com/manual/1622510/", "official_documentation", "第 3–11 页讲神社、第一人称视点、各自生命/耐力/道具、P 点、可开道具栏、自动保存和换人。", "Steam 本体手册"),
    reference("DEV", "Rabbit Tail Works 主页操作与自动存档", "https://www.rabbittailworks.com/toho3ddungeon-en.html", "official_documentation", "键位设定、手柄与键盘、视角切换、标题选自动存档，简体中文和 Windows。", "资料注明正式版平台"),
    reference("PLAY", "Windows 玩家实玩及分支记录", "https://steamcommunity.com/app/1622510/reviews/?browsefilter=toprated", "firsthand_gameplay", "首个首领结束所用角色影响第三关、隐蔽赛钱箱、琪露诺洞窟音乐与升降台实玩印象。", "Steam Windows 本体"),
    reference("VIDEO", "博丽神社开头和通关实录", "https://www.youtube.com/watch?v=eb59YWUMz8E", "firsthand_gameplay", "PC 完整记录，首段标注 Hakurei Shrine。", "同一正式 Windows 作品"),
    reference("BUILD", "Steam Windows 公开构建", "https://steamdb.info/app/1622510/depots/", "community_reference", "独立本体 Windows depot 1622511、公开构建 6650707 和原生简中。", "Steam 正式 public"),
]


SLOTS = [
    ("醒在博丽神社", "序章神社在开发者剧情和视频标题均能证实。", [
        ("醒在博丽神社，灵梦说会送你回去。先做什么？", "STORE MANUAL VIDEO",
         [("跟着灵梦，看看她指哪条路", "q"), ("先四处看看，认认这座神社", "w")]),
        ("第一次沿着神社参道走，你会注意什么？", "STORE DEV",
         [("多看看路边和神社的样子", "a"), ("顺着灵梦说的方向往前走", "q")]),
        ("听说自己到了幻想乡，哪件事你想先弄清？", "STORE MANUAL",
         [("这里和原来的地方有什么不同", "w"), ("灵梦为什么会在这儿帮我", "r")]),
    ]),
    ("第一人称观察", "可以进入自己的视点或回到角色背后，注意地形。", [
        ("地牢拐角看不清，你会换成自己的视点吗？", "DEV MANUAL",
         [("会，看看拐进去是什么样", "w"), ("先用角色背后的视角调个角度", "t")]),
        ("神社外视野开阔，你会先怎么转镜头？", "DEV MANUAL STORE",
         [("扫一圈，看看远处有什么", "a"), ("转向目前要走的那条路", "q")]),
        ("走到要判断距离的跳台旁，先做什么？", "MANUAL PLAY",
         [("调镜头，看清前后两边再跳", "t"), ("沿边走走，看有没有别的走法", "w")]),
    ]),
    ("两人加入之后", "两人可切换，魔理沙更快，灵梦操作节奏较密。", [
        ("魔理沙刚加入，你会马上换她吗？", "MANUAL STORE",
         [("会，用她走一小段试手感", "i"), ("接着用灵梦，熟一点再换", "t")]),
        ("要走一段已经认得的路，你会用谁？", "MANUAL STORE",
         [("魔理沙，想试更快的走法", "f"), ("灵梦，路熟、人也顺手", "t")]),
        ("看来要切换负责这段的角色，你怎么选？", "STORE MANUAL",
         [("用操作最习惯的角色", "t"), ("换人，看看这段演出会不会变", "s")]),
    ]),
    ("分开的生命、耐力和成长", "两人有独立的生命/耐力/道具/P 点，不指定战斗法。", [
        ("灵梦的耐力快空了，你会先怎么走？", "MANUAL",
         [("换魔理沙，用她的耐力继续走", "y"), ("放慢一点，照原路线用灵梦走", "t")]),
        ("看到掉出来的 P 点，已经能换人了。给谁拿？", "MANUAL",
         [("让常用那位多拿一点", "g"), ("给数值落后的那位补一点", "y")]),
        ("切换人物后，生命和道具也变了。你先看哪边？", "MANUAL",
         [("先看生命，决定接下来让谁走", "y"), ("看看这个人手里的道具还有什么", "c")]),
    ]),
    ("道具图标和机关", "开道具功能与地图的解谜提示，选项无未核游戏结果。", [
        ("道具栏刚解开，你会什么时候试它？", "MANUAL",
         [("下一处看着有关就试一下", "i"), ("先弄清它会做什么再用", "p")]),
        ("进地下城后遇到第一处卡住你的地方，你先看哪里？", "STORE MANUAL",
         [("看看刚来的路有没有提示", "q"), ("留在这儿，从另一个角度看", "p")]),
        ("看到地牢里像机关的东西，你会先试还是先看？", "STORE MANUAL",
         [("先触发看看画面会怎么变", "i"), ("先看附近地形，猜猜它会影响哪儿", "p")]),
    ]),
    ("赛钱箱和路径取舍", "赛钱箱有隐藏处、第三关有已验证的不同分支。", [
        ("顺路遇到一只赛钱箱，你接着会往哪走？", "PLAY",
         [("再看看附近是不是还藏了别的", "c"), ("继续沿眼前的路走", "q")]),
        ("看得到赛钱箱，但这趟已经走很远。你会绕回去吗？", "PLAY",
         [("绕回去，刚发现的就想拿到", "c"), ("先把这段过了，再考虑折返", "q")]),
        ("知道换另一位收尾能走不同第三关，你会再开吗？", "STORE PLAY",
         [("会，先去看没见过的那条路", "w"), ("暂时不重开，先把原路线的箱子补一补", "c")]),
    ]),
    ("跨区自动存档", "切区自动存档，标题可读档回前一区。无手动存档假设。", [
        ("快要下线了，前面正好能换区。你要过去吗？", "MANUAL DEV",
         [("先换区，留下这一步的进度", "y"), ("就到这里，下次再走一小段", "h")]),
        ("从标题选自动存档，回到上一区。接着怎么走？", "MANUAL DEV",
         [("沿原来熟悉的路接着跑", "t"), ("试试上次匆忙没走过的角落", "w")]),
        ("走完一条新路后发现准备不足，你更愿意怎么办？", "MANUAL STORE",
         [("回现有存档，从熟悉的入口再来", "f"), ("沿当前进度修正，先看周围能去哪", "i")]),
    ]),
    ("手感与场景停留", "可改键、可键盘或手柄，也可先停听洞窟音乐。", [
        ("镜头和切人总按混，你会换键位吗？", "DEV MANUAL",
         [("换到自己最顺手的位置", "y"), ("先用默认键，再试一会儿", "t")]),
        ("手边有手柄，键盘也能玩。你先用哪种？", "DEV",
         [("用手柄试试镜头怎么转", "f"), ("先用本来习惯的键盘走走", "t")]),
        ("进琪露诺的洞窟，你会先停一会吗？", "PLAY",
         [("先听一段这里的音乐", "a"), ("先走两步，看看洞里通向哪儿", "w")]),
    ]),
    ("回想三维幻想乡", "前期可答，参道与洞窟画面差别核证。", [
        ("想起博丽神社，你先想起哪幅画面？", "STORE MANUAL VIDEO",
         [("醒来后跟灵梦说上话", "r"), ("第一次看见神社和外边的路", "a")]),
        ("听到琪露诺洞窟的配乐时，哪一点留下印象？", "PLAY",
         [("洞里画面和音乐搭在一起", "a"), ("难关中居然有这么安静的一段", "h")]),
        ("第一人称看过地下城后，哪一点更有意思？", "DEV MANUAL",
         [("终于能从自己眼里认这条路", "w"), ("从原来的角度看漏的东西显出来了", "p")]),
    ]),
    ("回想换人后变化", "各自技能、资源和分路，共同地图可答。", [
        ("玩过灵梦和魔理沙后，你最先记得哪种不同？", "MANUAL STORE",
         [("一个节奏轻快，一个出手分量更重", "t"), ("换人时连画面里的气氛也变了", "a")]),
        ("两人各有自己的状态条，什么更让你想换个人？", "MANUAL",
         [("想看看能否让两个都成长", "g"), ("想给当前这段换套手感", "i")]),
        ("知道第三关会变，你更愿意记住哪一趟？", "PLAY",
         [("先玩的那条，很多地方是第一次见", "w"), ("重开那条，能看出差别在哪儿", "f")]),
    ]),
    ("回想解谜的满足感", "封闭场景找新线索、隐藏收集及镜头二选。", [
        ("地牢终于走通，你觉得自己做好哪件事？", "STORE PLAY",
         [("看懂那里的机关是什么逻辑", "p"), ("转了一圈，找到之前没看到的路", "w")]),
        ("发现藏住的赛钱箱时，更开心的是哪一点？", "PLAY",
         [("这回又补上了一个", "c"), ("我居然想到去那么偏的地方", "w")]),
        ("你最愿意回看地牢里哪个瞬间？", "STORE DEV MANUAL",
         [("镜头一转，刚好看到该往哪走", "p"), ("切成自己的视点，像真的在那里", "a")]),
    ]),
    ("回顾短流程的吸引点", "独立内容动机、复古外观、回到存档行为。", [
        ("只玩一小段，你最想把哪里介绍给朋友？", "STORE MANUAL",
         [("开头突然跟灵梦走进了幻想乡", "s"), ("拿到两种角色以后能随时换着走", "i")]),
        ("想到这趟复古地下城，你喜欢什么留下来？", "STORE PLAY",
         [("神社、树林这些朴素的三维画面", "a"), ("一点点记熟跳台和镜头的手感", "g")]),
        ("读自动存档再走一遍，你最想留下什么变化？", "MANUAL DEV",
         [("这一回没漏掉路旁想找的东西", "c"), ("这一回一路走得更清楚、更顺", "f")]),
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
            'interpretation_boundary': "围绕博丽神社、地下城、灵梦与魔理沙、镜头、分开计的资源、赛钱箱和自动存档。仅游戏内幻想动作，不混其他东方迷宫作品。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-3d-dungeon", "东方3D地下城", ["steam-1622510"],
    "Rabbit Tail Works / ootan 的 Steam 原生 Windows 正式本体，商店发行日 2021-07-08，简体中文，public 6650707。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("第一人称观察和灵梦、魔理沙切换按官方手册区分。",
           "较晚琪露诺相关洞窟、通关分路和赛钱箱放在有早期替换的题位。",
           "选项保留寻找、熟练、审美、故事和资源偏好的不同方向。",),
)]
