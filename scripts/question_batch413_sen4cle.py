from question_authoring import SIGNALS, pack


PREFIX = "CS4CLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜英雄传说 闪之轨迹IV", "https://store.steampowered.com/app/1457510/?l=schinese", "official_store", "四代 Windows、繁中/韩文界面和字幕、日语语音、云豹发行。", "1457510"),
    reference("CLE", "云豹娱乐｜闪之轨迹III／IV Windows 亚洲版", "https://www.cloudedleopardent.com/game/sen3sen4/nspc/zh/", "official_documentation", "四代巨硕黄昏后的新旧 VII 组、人物设定和 PC 版发行。", "仅对应四代栏目"),
    reference("OFF", "Falcom｜闪之轨迹IV 作品与玩法", "https://www.falcom.co.jp/sen4/", "official_documentation", "四代的角色、新旧 VII 组、时点和各游戏系统。", "与云豹版共享的四代本篇"),
    reference("GAMES", "Falcom｜闪之轨迹IV 迷你游戏", "https://www.falcom.co.jp/sen4/system/mini_game.html", "official_documentation", "VM 卡牌、波姆消除、钓鱼和米修拉姆游乐设施。", "只写实际已解锁情境"),
    reference("REC", "Falcom｜闪之轨迹IV 游戏功能", "https://www.falcom.co.jp/sen4/system/new_system.html", "official_documentation", "四代新系统和本篇任务。", "不引用主机按键或操作"),
    reference("PLAY", "轨迹系列 Cafe｜闪之轨迹IV 繁中版实玩章节记录", "https://trails-game.com/walkthrough/coldsteel4-walkthrough/", "firsthand_gameplay", "兰花塔序幕、霭灵村、雷克斯写真、帕布罗、第二部卡雷贾斯Ⅱ和体验条件。", "四代共有的游戏、章节和地点；收入条件逐题照原场景"),
    reference("NOTES", "轨迹系列 Cafe｜闪之轨迹IV 实玩收集笔记", "https://trails-game.com/walkthrough/coldsteel4-notes/", "firsthand_gameplay", "人物手册、书籍、鱼和卡牌的位置及收集名词。", "四代本篇"),
    reference("BUILD", "SteamDB｜1457510 Windows public", "https://steamdb.info/app/1457510/depots/", "community_reference", "Windows 公共分支 16258433。", "版本校验"),
]


SLOTS = [
    ("霭灵村最初的空闲", "罗赛工作室推进与自由逛村并存。", [
        ("悠娜在霭灵村醒来。去找罗赛前，你想先去哪儿？", "CLE PLAY",
         [("去杂货店看看有什么", "c"), ("去温泉那边走一趟", "h")]),
        ("开头走到兰花塔岔处，你会怎样走？", "PLAY",
         [("先找没进过的房间", "w"), ("先走往下一层的路", "q")]),
        ("霭灵村拿到钓鱼手册，你怎么用这一点空闲？", "GAMES PLAY",
         [("就在村里试钓", "t"), ("先跟着剧情走，下次到溪边再钓", "s")]),
    ]),
    ("读想读的东西", "书与镇上的推荐菜都是实地可收的物件。", [
        ("雷姆利克杂货店卖《帝国时报》，你会怎样读？", "PLAY NOTES",
         [("买了就在村里打开看", "s"), ("先收着，等旅行告一段落再读", "c")]),
        ("占卜师之家拿到《3和9》第一卷，你会怎么做？", "PLAY NOTES",
         [("现在就想知道故事怎么开头", "s"), ("收起来，下次有新卷再一起读", "c")]),
        ("咖啡屋卖推荐料理。你现在更想？", "PLAY NOTES",
         [("买一份，把食谱记下来", "c"), ("留钱逛下一家店", "y")]),
    ]),
    ("游戏邀约", "第一部帕布罗的牌局、后续约纳和咪西均有独立开启。", [
        ("帕布罗第一次邀你玩 VM，你会怎么接？", "GAMES PLAY",
         [("先拿现有的牌玩一局", "i"), ("琢磨牌组再回来找他", "b")]),
        ("约纳刚开放波姆碰，你会怎么玩第一局？", "GAMES PLAY",
         [("直接开，边玩边摸规则", "i"), ("输了就再试几回，把节奏摸清", "t")]),
        ("在主题乐园碰到能玩 VM 的咪西，你会先做什么？", "GAMES PLAY",
         [("向咪西约一局", "o"), ("先去看旁边的咪西小店", "c")]),
    ]),
    ("菜和食谱", "第一部就有的烹饪，也有后续玛格丽特收集。", [
        ("月影亭给了巧达汤食谱，你第一次会让谁做？", "PLAY NOTES",
         [("让擅长这道菜的人做", "b"), ("随便换个人，看会端出什么", "i")]),
        ("玛格丽特愿意收古怪料理。你会特意再去做吗？", "PLAY",
         [("挑几道没做过的，再拿来交", "c"), ("用旅行时自然碰上的，攒几份再说", "y")]),
        ("休息站有焗饭可买。队伍东西还够，你怎么逛？", "PLAY NOTES",
         [("先买来学配方", "c"), ("先看看店里的人有什么新话", "o")]),
    ]),
    ("路上的照片", "首次教学拍摄与后续回报、村中无门槛探索。", [
        ("雷克斯请你沿途拍照。之后遇到拍摄点，你会怎样处理？", "PLAY",
         [("见到就拍，免得回头找", "c"), ("主线先走，下次经过再拍", "q")]),
        ("给雷克斯拍了蓝星却还没报告，你会？", "PLAY",
         [("及时送过去，看他有什么反应", "o"), ("先收着，等下一张一并交", "y")]),
        ("第一次走出霭灵村到魔森林，岔路和路标你先顾哪边？", "PLAY",
         [("跟着路标去找人", "q"), ("绕一段，把周围认清楚", "w")]),
    ]),
    ("切换路线", "霭灵工房、旧道和桥边皆为前段不同界面。", [
        ("在霭灵的炼成工房，只想先花一点材料，你先看哪边？", "REC PLAY",
         [("看看能不能做个想试的回路", "b"), ("留下来，等队伍再添人", "y")]),
        ("帕尔姆过桥时看到钓点。你是先停一下还是直接出镇？", "GAMES PLAY",
         [("停下钓一条，留个这地方的记录", "c"), ("直接上旧道，想看前面有什么", "w")]),
        ("绿星的人说这段路可以骑马，你会怎么走下一段？", "PLAY",
         [("骑一段，试试走起来什么感觉", "i"), ("步行，顺便看路边还有什么", "w")]),
    ]),
    ("把记录交给谁", "再起度、旅行笔记和体验条件各自确切。", [
        ("塔琪安娜能收几种调查记录，你会怎么报？", "PLAY NOTES",
         [("这趟遇见的都先交上去", "q"), ("等再补几项，集中交一次", "y")]),
        ("出帕尔姆前看了一眼书籍笔记。想补页还是走？", "PLAY NOTES",
         [("逛一圈，确认有没有漏的卷", "c"), ("先去下个地方，有空再找", "q")]),
        ("舰上休息日还有羁绊点，你怎么用？", "CLE PLAY",
         [("找之前就想继续聊的人", "r"), ("看看和常见队友在一起以外的剧情", "s")]),
    ]),
    ("找同伴前做什么", "上下舰及隐居地日常各有完整前提。", [
        ("第一次能在卡雷贾斯Ⅱ号舰上自由逛，你先去哪儿？", "PLAY",
         [("找熟人聊聊他们怎么来的", "o"), ("按甲板走一圈，认认新地方", "w")]),
        ("准备从霭灵村的传送石出发，你会再做哪件事？", "PLAY",
         [("到池边把没钓过的鱼试一遍", "c"), ("跟村里的人打招呼再走", "h")]),
        ("在路上拿到一份合适的礼物，你会怎么处理？", "PLAY NOTES",
         [("去找那位角色，看看反应", "r"), ("先留着，等下次正好碰面", "y")]),
    ]),
    ("两处开场", "兰花塔和霭灵两种视角，可回顾早期即可。", [
        ("四代开头从兰花塔转到霭灵村，你对哪边更上心？", "CLE PLAY",
         [("几位跨系列的老角色再次出现", "r"), ("悠娜醒来之后怎么接过担子", "s")]),
        ("亚尔缇娜和库尔特在藏身处时，你更常留意什么？", "CLE PLAY",
         [("他们怎么跟悠娜商量接下来做什么", "o"), ("两人各自怎么看没有黎恩的日子", "r")]),
        ("离开霭灵那阵，你最想弄明白哪件事？", "OFF PLAY",
         [("新 VII 组怎样重新会合", "s"), ("没见到的老同伴去了哪里", "r")]),
    ]),
    ("记住沿路谁在做什么", "早期城镇和额外专题可替换。", [
        ("在霭灵村认识几个新面孔后，你最记得什么？", "CLE PLAY",
         [("罗赛谈起魔女一族时的口气", "r"), ("工房、杂货店都开在这个小村里", "h")]),
        ("《3和9》让你愿意继续翻下一卷的是什么？", "PLAY NOTES",
         [("书里的人还会碰到什么", "s"), ("在不同地方把零散的卷找齐", "c")]),
        ("给雷克斯沿途拍照时，你喜欢的是哪部分？", "PLAY",
         [("留住自己记得的那些地方", "a"), ("遇到没打算特意去找的拍摄点", "w")]),
    ]),
    ("休息时想再来一次", "真实小游戏或免解锁的村景选择。", [
        ("四代的小游戏里，哪种会让你主动找第二个对手？", "GAMES PLAY",
         [("能自己改牌组的 VM", "b"), ("想把手感练起来的波姆碰", "t")]),
        ("到米修拉姆的主题乐园逛过后，你最想再去找什么？", "GAMES PLAY",
         [("还有没逛过的游乐项目", "w"), ("园里能对话的咪西和伙伴", "o")]),
        ("回看霭灵的第一个晚上，你更想再待在哪儿？", "PLAY",
         [("温泉边，不急着去赶路", "h"), ("月影亭，看看镇里的人聊什么", "o")]),
    ]),
    ("用什么记住这段旅程", "记录、伙伴和进度各一，含本篇前段门槛。", [
        ("从霭灵一路走出来，你最愿意回头补哪段？", "PLAY NOTES",
         [("还没问完的同伴近况", "r"), ("地图上路过却没进的小地方", "w")]),
        ("看到托尔兹再起度因为支线和报告动起来，你最在意什么？", "PLAY",
         [("大家做的小事能留下记录", "q"), ("交上去才知道过程中认识了多少人", "o")]),
        ("后段坐上卡雷贾斯Ⅱ号，你最想留住什么？", "PLAY",
         [("回到舰上就能再找到同伴", "h"), ("旧同学和新 VII 组待在同一个地方", "o")]),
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
            'interpretation_boundary': "以四代单人本篇为准。后段飞艇和主题乐园另有第一部替代，不要求三代继承存档或 DLC。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.sen-no-kiseki-4-cle", "英雄传说 闪之轨迹IV -THE END OF SAGA-", ["steam-1457510"],
    "Steam Windows App 1457510，云豹娱乐《英雄传说 闪之轨迹IV -THE END OF SAGA-》，正式 public Build 16258433。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Windows 商店发行日显示 2021-12-22，云豹东亚当地为 2021-12-23。",
           "繁中和韩文界面、字幕，日语语音。独立地区发行，不与 NIS America 的 PC 1198090 混同。",
           "台词以游戏画面中的繁中专名为参照，对简体玩家保留常见写法。",),
)]
