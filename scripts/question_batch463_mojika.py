from question_authoring import SIGNALS, pack


PREFIX = "MOJIKA"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中本体与角色介绍", "https://store.steampowered.com/app/2697560/Mojika__Truth_Rears_Its_Ugly_Head/?l=schinese", "official_store", "正式简中名、Windows、文字祸、种崎捨、美优、绮罗罗、鸣子、胡颓子、花椿、树望学园和魂正神社。", "原生 Steam 版"),
    reference("STOREEN", "Steam 英文本体功能", "https://store.steampowered.com/app/2697560/Mojika__Truth_Rears_Its_Ugly_Head/?l=english", "official_store", "多个剧情分支和结局、日语配音和原声、文字祸使想法变成文字。", "用于实际 PC 音画和叙事"),
    reference("PRESS", "JAST 与 Nitroplus 发行公告", "https://www.gamespress.com/pl/Nitroplus-Dark-Visual-Novel-Mojika-Truth-Rears-Its-Ugly-Head-Launches-", "official_documentation", "正式 Steam 发行日、120 厘米视野、小说如何呈现想法及限时视线。", "发行团队发布的 PC 版资料"),
    reference("ACH", "Steam 官方本体成就页", "https://steamcommunity.com/achievements/2697560", "official_documentation", "使用文字祸、风铃、五条角色结局、金鱼和折纸鹤是 Steam 记录。", "本体成就，成就名称不当作游戏中选择菜单"),
    reference("DEPOT", "SteamDB Windows 简中分发与公版", "https://steamdb.info/app/2697560/depots/", "community_reference", "Windows 简中分发和正式公版 17949454。", "仅作版本证据"),
    reference("IMPR", "首次实玩，第一人称、声音和单行字幕", "https://www.nookgaming.com/mojika-truth-rears-its-ugly-head-review/", "firsthand_gameplay", "实际按眼形提示抬头或等时限结束、地板和鞋的低视角、黑色圆框、心声铺满画面、教学段短信与放学后约见。", "只用实玩中的表现形式和无露骨情节"),
    reference("CNPLAY", "Steam 简中 PC 版实玩记录", "https://steamcommunity.com/id/pengranxindong/recommended/2697560/", "firsthand_gameplay", "眼睛轮廓是选项、可放弃抬头、封面五个人物对应结局。", "核简中正式 Windows 版的交互"),
    reference("ROUTES", "Steam PC 路线实玩记录", "https://steamcommunity.com/sharedfiles/filedetails/?id=3455765679", "firsthand_gameplay", "游戏说明的眼形操作、存读档、角色和储物柜、神社、观众以及风铃等实际岔路，作者复核未加补丁的路线。", "采用未加补丁的路径，略去其它内容"),
    reference("FLOW", "PC 实玩岔路图与说明", "https://www.nookgaming.com/mojika-truth-rears-its-ugly-head-walkthrough-guide/", "firsthand_gameplay", "储物柜、风铃、金鱼、折纸鹤与有关角色的视线提示，保存、载入和路线选择确实发生。", "只核本体中的非露骨场景与取舍"),
]


SLOTS = [
    ("第一眼看不看", "首次使用虚构视线时，直面未知或保留当下感受。", [
        ("美优在面前，画面第一次出现眼形提示。你会怎么做？", "STORE ROUTES IMPR",
         [("抬头，想知道她怎么想", "w"), ("继续低着头，等故事自己往下走", "r")]),
        ("轮到看向九鬼绮罗罗时，眼形在动。你想试哪种走法？", "STORE ROUTES",
         [("抬头，看看她和说出口的是不是一回事", "p"), ("让提示过去，继续看种崎怎么面对她", "s")]),
        ("到魂正神社时又出现了眼形。你会怎么处理？", "STORE FLOW ROUTES",
         [("抬头，看点没见过的东西", "w"), ("仍低着头，让这一段先过去", "r")]),
    ]),
    ("读到新线索", "同一故事中优先看线索、对话还是自己走出下一段。", [
        ("读到美优约种崎放学后去学校后边的短信。你先留意什么？", "IMPR STORE",
         [("多读一遍，看看跟她平时说话有什么不同", "p"), ("往下读，直接看两个人见面", "s")]),
        ("储物柜那段出现了视线提示。你会继续等，还是抬眼？", "ROUTES FLOW",
         [("抬眼看看画面里还有什么", "w"), ("先让提示结束，看低头会接到哪一段", "i")]),
        ("读到鸣子是学生会长，再遇到她的眼形提示时，你更想？", "STORE ROUTES",
         [("抬头，对照她平时给人的印象", "p"), ("保持低头，先顺着这一轮的读法", "r")]),
    ]),
    ("选法和声响", "在相同视线操作的不同实际提示处选择探索方式。", [
        ("第一次遇到眼形提示时，你还没弄清规则。你会？", "ROUTES IMPR CNPLAY",
         [("先让它走完，观察不按会怎样", "i"), ("试着抬头，看看画面怎么回应", "t")]),
        ("美优那段又能抬头，之前你已经放过一次。你更想？", "ROUTES FLOW",
         [("换一次，看看接下来会不会不同", "i"), ("继续按之前的走法，看能走到哪里", "q")]),
        ("等到第一次听见风铃，你还想读下去。你先做哪件事？", "ACH FLOW",
         [("记下声音出现在哪段，再继续", "c"), ("接着读，看剧情怎么用这个声音", "s")]),
    ]),
    ("岔路中的细节", "按正式版的不同角色及实际非露骨提示做两种选择。", [
        ("眼形出现在四月一日胡颓子这段。你想试哪种？", "STORE FLOW",
         [("抬头，看看她冷淡的语气后面是什么", "s"), ("看看始终低头会怎样接下去", "i")]),
        ("读到金鱼缸那段，接着又能抬头。你会？", "ACH FLOW",
         [("换一次抬头或低头，看看这一段有没有变化", "i"), ("沿用自己的选法，继续看胡颓子这条故事", "r")]),
        ("轮到能看向观众时，你这一轮本来读得很顺。你会？", "FLOW ROUTES",
         [("抬头，看看别人看到了什么", "o"), ("还是低头，把这条路线读完再试", "q")]),
    ]),
    ("把视线留给什么", "同页呈现的信息竞争，先看文本、音画还是走剧情。", [
        ("第一次抬头，心声整个铺开。你通常先看哪部分？", "STOREEN IMPR",
         [("先找跟刚说出口的话有关的字", "p"), ("先让这一幕完整过去，感受它怎么演", "a")]),
        ("看不到脸，只看到地板和鞋时，你会先留意什么？", "IMPR PRESS",
         [("看画面有没有透露是谁走过来", "w"), ("听是谁开口、语气是什么样", "o")]),
        ("发现有些字是心声，这一段你会怎么读？", "IMPR PRESS",
         [("慢下来，把说出口的和没说出口的分开", "p"), ("跟着种崎的感受往前读", "r")]),
    ]),
    ("存档留在哪里", "同一轮阅读中把精力给存档对照或沉浸阅读。", [
        ("眼形提示出现前，你知道抬不抬头可能改路线。会先留档吗？", "ROUTES FLOW CNPLAY",
         [("留个档，想试另一边时能回来", "y"), ("这一轮直接选，一路读下去", "r")]),
        ("沿着胡颓子的分支读，前面有个存档。你还想看别的走法，会？", "STORE ROUTES FLOW",
         [("先把这一路读完，再用旧档", "q"), ("留个当前档，先回去看看岔路", "i")]),
        ("到了白屋那条结尾，手里还有之前的存档。你马上会做什么？", "ACH ROUTES",
         [("回到刚留的地方，换个看法", "t"), ("先停一下，琢磨白屋是怎么接上的", "s")]),
    ]),
    ("怎么往下一条线读", "不同阶段选择当前人物、对照或结局收集。", [
        ("第一遍在树望学园读到美优和九鬼陆续出场。遇到下一次视线提示，你会？", "STORE ROUTES CNPLAY",
         [("照当下最想看的人来决定", "r"), ("试试跟上一次不同的处理", "i")]),
        ("美优的结局已经看过。还想接着玩，你先做哪件事？", "STORE ACH FLOW",
         [("回旧档看看少看一眼会怎么收尾", "p"), ("换条路，想看胡颓子的结局", "c")]),
        ("花椿线读到了神社，眼形又跳出来。你会？", "STORE ROUTES FLOW",
         [("抬头看神社这段还藏了什么", "w"), ("先把这一次的读法保住，之后再试", "y")]),
    ]),
    ("演出和查找", "玩家可按自己节奏读真实素材、查提示并控制剧透。", [
        ("圆框越来越暗，还有声音。屏幕上没有对话选项表，你会？", "IMPR ROUTES",
         [("先观察这次提示会持续到哪", "p"), ("照视线动作马上做决定", "t")]),
        ("第一次用出文字祸，还拿到了对应的 Steam 成就。你会？", "ACH STOREEN",
         [("看看成就页还记了什么", "k"), ("继续读刚才被文字打断的对话", "s")]),
        ("又走进一条已经读过的路线，你还没见过折纸鹤。你会？", "ACH FLOW",
         [("继续自己换选法找那段", "i"), ("对照实玩路线，找折纸鹤在哪里", "q")]),
    ]),
    ("开始时留在脑里的东西", "选择开篇实际画面、关系和氛围。", [
        ("刚进树望学园时，哪种表现最能让你记住种崎？", "STORE IMPR PRESS",
         [("总要低头，画面里经常只有地板", "a"), ("明明能看见心声，却选择低头过日子", "s")]),
        ("回想美优发来的约见短信，你更记得什么？", "STORE IMPR",
         [("那条短信和她平时说话不太一样", "p"), ("看到短信后种崎犹豫起来", "r")]),
        ("初次见到眼形提示时，哪个变化更让你有印象？", "IMPR ROUTES",
         [("画面像只剩眼前那圈光", "a"), ("发现什么都不做，故事也会接着走", "i")]),
    ]),
    ("同学印象", "回忆角色在明确时点的台词、叙事或身份矛盾。", [
        ("回想早期三年级 C 班，谁的出场更容易让你想起来？", "STORE IMPR",
         [("双叶美优，用很轻的语气跟种崎说话", "o"), ("九鬼绮罗罗一出现，班里的气氛就变了", "s")]),
        ("许斐鸣子那几段，你更记得什么？", "STORE ROUTES",
         [("她作为学生会长说话时的分寸", "o"), ("当你能抬头时，开始不只信她的表面", "p")]),
        ("花椿的故事读过之后，你更想起哪边？", "STORE FLOW",
         [("她当巫女、在魔噬祭要做的事", "s"), ("魂正神社在镇中心的样子", "a")]),
    ]),
    ("读过的特殊感觉", "以实际音画和信息差回答，保留两个早期选项。", [
        ("文字从人物身边冒出来时，什么最让你记住这套做法？", "STOREEN IMPR",
         [("原本空空的画面突然被字填满", "a"), ("能把看到的字与刚听到的话放在一起", "p")]),
        ("回想文字祸发作的那几秒，你更在意哪种感觉？", "IMPR CNPLAY",
         [("等不等得到下一眼，全由自己定", "r"), ("声音把短短几秒拉得很紧", "a")]),
        ("折纸鹤和风铃都遇见过的话，你更容易想起哪样？", "ACH FLOW",
         [("风铃响了一声", "a"), ("折纸鹤突然出现", "c")]),
    ]),
    ("读完之后的记忆", "回想第一轮或多路线时，保留无须通关的核心经历。", [
        ("第一次发现同一处可以抬头也可以放过去，你更想记住什么？", "CNPLAY ROUTES IMPR",
         [("记住是哪一个人、哪一幕", "c"), ("记住当时为什么自己想看或不想看", "r")]),
        ("读过胡颓子相关的支线后，什么更让你记得那一段？", "STORE ACH FLOW",
         [("她说话时一贯冷淡的劲头", "o"), ("那只出现在分岔中的金鱼缸", "c")]),
        ("对照几个已读结局时，你更愿意回想什么？", "STOREEN ACH FLOW",
         [("同一个人物在不同路线里怎么变", "s"), ("哪次抬眼或放弃后，读到没见过的结尾", "p")]),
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
            'interpretation_boundary': "Steam 未加装补丁的本体。题目用校园与神社故事、角色台词、第一人称和限时视线、原生存读档及 Steam 结局记录。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.mojika", "丑小鸭与文字祸", ["steam-2697560"],
    "NITRO ORIGIN 开发、JAST 发行的《丑小鸭与文字祸》（Mojika - Truth Rears Its Ugly Head），2025-03-31 Steam Windows 正式版，简中公版 17949454。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("抬不抬头只写在眼形提示明确出现时，固定情节中的视线变化只用于回顾。",
           "没有把角色称呼当可任意选择的章节按钮。岔路取决于前面的选项，后期题给早期替换。",
           "只选公开 PC 原版非露骨场景，不使用补丁独占选项。",),
)]
