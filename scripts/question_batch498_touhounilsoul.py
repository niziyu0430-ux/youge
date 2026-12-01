from question_authoring import SIGNALS, pack


PREFIX = "NIL498"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "官方简中 Steam 当前版", "https://store.steampowered.com/app/941300/_/?l=schinese", "official_store", "红雾故事、幻想乡地图、棋盘弧线、道中事件、三类装备、香霖堂和五伙伴", "不据商店未来宣告添加功能"),
    reference("DEV", "Re零官方专题", "https://tns.epicomic.com/", "official_documentation", "窗口、人物、资讯面板、回合制弹幕和香霖堂的历史公开实机", "正式版内容最终以 Steam 更新核准"),
    reference("FINAL", "Re零 1.0.0 完整正式版本公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/2578812118956111257", "official_documentation", "正式难度与早期调整、选择拾起道具的受益人、芙兰朵露与咲夜、后日谈", "不引用未实装组队模式"),
    reference("STAGE", "Steam 官方已实装更新记录", "https://steamcommunity.com/app/941300/allnews/?l=schinese", "official_documentation", "后期伙伴、城镇符卡滑动、实装 replay、实际随机装备", "不用旧版精确掉落数值"),
    reference("UI", "敌我资讯和红美铃更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/2415533798131080271", "official_documentation", "任一角色情报和红美铃在剧情后可入队", "不以简中译名未定的英文公告当 UI 字形"),
    reference("REIMU", "Re零博丽灵梦专题", "https://tns.epicomic.com/chara_reimu.html", "official_documentation", "博丽神社首场、灵梦开场、符卡视觉", "不采用攻略的具体打法"),
    reference("SIDE", "Steam 正式版对话、场次实录", "https://www.bilibili.com/video/BV1xP411N7VL/", "firsthand_gameplay", "博丽神社至红魔馆过场和初段角色关系", "没有实录体现的后日谈留备用"),
    reference("BUILD", "正式 Steam 客户端分支", "https://steamdb.info/app/941300/depots/", "community_reference", "Windows Build 4725670", "不采用其他东方同人 Steam 商品"),
]


SLOTS = [
    ("打开博丽神社往哪走", "地图和首个红雾故事", [
        ("棋盘地图从博丽神社展开。你先怎么弄清下一步？", "STORE REIMU SIDE",
         [("看看周围点开的地点", "w"), ("读完灵梦和魔理沙的这一段", "s")]),
        ("地图上又亮了一站，手里的装备也能整理。你想先去哪？", "STORE STAGE",
         [("打开地图去那一站看看", "w"), ("先回香霖堂把带回的东西收拾好", "y")]),
        ("从神社往红魔馆去时，有一段旧地已经能重回。你现在选哪个？", "STORE SIDE",
         [("走向还没看过的那一段", "w"), ("回到走过的地方补一次挑战", "t")]),
    ]),
    ("初见棋盘上的弹幕", "回合中查看、规划和即时推进", [
        ("选中角色时，棋盘有一片弹幕还在走。你先看哪边？", "STORE UI",
         [("先读资讯面板看角色状态", "y"), ("看下一个回合图案怎么移", "p")]),
        ("场面轮到你操作，两种动作都能继续。你会怎样试下一步？", "STORE FINAL",
         [("先观察这一排弹幕再选", "p"), ("用熟悉的动作推进一回合", "f")]),
        ("关里第一次摆出会变化的弹幕图案。你有时间看一眼，先认哪点？", "STORE REIMU",
         [("认清楚是这位角色放出的什么图案", "a"), ("想一想下一回合格子会变在哪", "p")]),
    ]),
    ("谁来跟灵梦和魔理沙", "角色成长、资讯和阵容页", [
        ("阵容页上已有两个能用的人，还有一些头像是灰的。你先看哪页？", "STORE UI",
         [("查看现有伙伴的能力", "y"), ("看看还有哪些伙伴没解锁", "c")]),
        ("红美铃已经能加入，手里的名单也有熟悉的人。你这一趟怎么选？", "UI STORE",
         [("把红美铃加进去，试试新的配法", "b"), ("先沿用之前的阵容", "t")]),
        ("队伍中多了一个刚解锁的人。你通常先做什么？", "STORE STAGE",
         [("打开她的符卡界面读介绍", "p"), ("把她加进队里，玩的时候熟悉", "i")]),
    ]),
    ("香霖堂里的零魂", "装备用途、随机唤醒和安排不同人物", [
        ("带回几件没唤醒的装备。零魂只打算先用一笔，你怎么挑？", "STORE STAGE",
         [("先处理自己常用角色能穿的", "o"), ("选一件没见过的先看看属性", "i")]),
        ("醒出来一件配饰，好几个人都能用。你先给谁？", "STORE",
         [("给目前配饰还少的那位", "y"), ("给最想多用的伙伴", "o")]),
        ("队伍拿到新装备，香霖堂还有别的装备未处理。你先做什么？", "STORE STAGE",
         [("把已经能用的一件装上", "q"), ("试着再唤醒一件，看看数值", "i")]),
    ]),
    ("进了道中先观察什么", "实机探索的活动节奏", [
        ("道中探索出现可拾取物和该跳过的东西。刚开始你更先顾什么？", "STORE DEV",
         [("尽量连续判对，累一串连击", "k"), ("把各样东西的样子认熟", "t")]),
        ("道中刚跳过一个事件，下一样还没露头。你想怎么接着玩？", "STORE",
         [("专心等下一个提示直接选", "f"), ("先观察几次，摸清出现的节奏", "p")]),
        ("这回道中连续答对了几次，快到正式关卡。你还最在乎哪项？", "STORE",
         [("队长进下一段时的当前状态", "y"), ("这一次能积下怎样的连击奖励", "k")]),
    ]),
    ("选难度也选目的是啥", "最终设定、初期开关、地图和回放", [
        ("正式版进关前能选难度。这一档你想怎么开？", "FINAL STORE",
         [("先用轻松点的，看看红雾故事", "s"), ("选高一点，多琢磨几回合", "t")]),
        ("开下一站前，有一段旧剧情能重看。你接下来做什么？", "STAGE SIDE",
         [("回放几句，看看同伴当时怎么说", "s"), ("继续向没去过的地点走", "g")]),
        ("首个关卡刚过，下一关能开，人物资料也能看。先点哪边？", "STORE STAGE UI",
         [("先开下一段调查", "g"), ("先翻现在能看的角色资料", "o")]),
    ]),
    ("符卡页上还有不同栏", "灵气、说明、角色的实际差异", [
        ("魔理沙的符卡有灵气和冷却说明。你一般先看哪项？", "STORE STAGE",
         [("先认效果和名字", "a"), ("先算下一轮还用得上什么", "y")]),
        ("城镇界面能翻伙伴的符卡。已经会用一张，你想继续干什么？", "STORE STAGE",
         [("把同一个人的其他卡慢慢看完", "t"), ("换去读另一伙伴的不一样的卡", "w")]),
        ("棋盘上刚拿到能分给队友的道具。你会优先给谁？", "FINAL STORE",
         [("当前状态最需要它的人", "q"), ("我想多试她这套符卡的人", "i")]),
    ]),
    ("在关卡之后留哪一步", "奖励、叙事和越过容易的入口", [
        ("一关结了，新拿到零魂和装备，也有新地点能开。你先处理什么？", "STORE STAGE",
         [("把掉落的东西安排好", "y"), ("直接看看下一站有什么", "g")]),
        ("香霖堂还有装备没处理，下一关也开了。你先做什么？", "STORE",
         [("回香霖堂再看一轮装备", "b"), ("接着看红雾调查往哪儿走", "s")]),
        ("打到解锁红魔馆里又一位同伴后，你会先想听什么？", "STORE FINAL STAGE",
         [("这位在对话里会和队里谁说上话", "o"), ("她的阵容和符卡页多了什么", "b")]),
    ]),
    ("博丽神社的开头", "回顾神社剧情、人声表现和地图", [
        ("玩过博丽神社开头，你更记得什么？", "REIMU SIDE STORE",
         [("灵梦和魔理沙说起异变的样子", "s"), ("这一作最早那幅小棋盘", "a")]),
        ("从神社往红魔馆选过几站后，你更想给别人看什么？", "STORE SIDE",
         [("幻想乡各地点连起来的地图", "w"), ("一路遇见的几位熟面孔", "o")]),
        ("第一次看到角色的 3D 棋盘动作和剧情立绘切换，哪块更留得住？", "STORE DEV SIDE",
         [("同一个人在两种画面里的样子", "a"), ("她说到红雾时的反应", "s")]),
    ]),
    ("记下一个角色", "回顾解锁而非定量打法", [
        ("第一次看到灰色头像变成能用的伙伴，你先有哪种感觉？", "STORE STAGE",
         [("遇见的人后来居然能留下", "o"), ("又多了一套想试的符卡", "i")]),
        ("见过一种会扩散的游戏弹幕，什么更让你继续看？", "STORE DEV",
         [("格子上的图案会一步步变形", "a"), ("回合间隔让我有时间想下一手", "p")]),
        ("帕秋莉加入后，她的符卡图标也不同。哪部分更容易记住？", "STAGE STORE",
         [("一摞牌的图案和她读魔法的样子", "a"), ("又能组合出我没遇过的效果", "b")]),
    ]),
    ("从零魂到手上效果", "回顾游戏经营、奖励和消耗", [
        ("第一次在香霖堂唤醒装备后，你更记得什么？", "STORE STAGE",
         [("不知道会醒成什么数值的过程", "i"), ("总算能给常用的人加一件东西", "g")]),
        ("道中有过几次选对的小反馈，什么让你更想多玩一遍？", "STORE DEV",
         [("继续答对下去的连击感觉", "k"), ("各次出来的小事件挺有意思", "i")]),
        ("比较过同样一类配饰的两个属性后，你最欣赏哪个部分？", "STORE",
         [("选出来正好补队里一处空缺", "y"), ("两件外表近，能配出的结果却不同", "b")]),
    ]),
    ("玩完以后还想看哪段", "收束到真故事、关卡开头和后日谈", [
        ("回到地图再开这款游戏时，最想挑哪段重来？", "STORE STAGE SIDE",
         [("重看开头角色怎么碰到一起", "s"), ("挑一关把棋盘节奏再玩顺", "t")]),
        ("想介绍这款东方同人的感觉，你会从哪里开口？", "STORE DEV",
         [("一回合一回合看图案怎么变", "p"), ("灵梦和魔理沙从神社追红雾故事", "s")]),
        ("如果读到了正式版后日谈，你更想留住什么？", "FINAL SIDE",
         [("红雾之后这些人物还会怎样", "o"), ("最后几段剧情把之前的事接起来", "b")]),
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
            'interpretation_boundary': "题目用已核实的灵梦和魔理沙调查红雾、博丽神社至红魔馆、梦零魂棋盘和道中探索、阵容、香霖堂、回放、固定难度选择；避开《红魔乡》原版玩法、其他东方同人、付费 OST 和未实装的道中皮肤。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-nil-soul", "东方梦零魂", ["steam-941300"],
    "Steam App 941300《东方梦零魂》（Touhou Nil Soul），Re零同人社与二色幽紫蝶的简中原生 Windows 正式版。2019 曾早期发行，开发者 2020-02-28 发布最终内容 1.0.0，公开 Windows Build 4725670。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("关卡与界面证据来源以该 App 的官方实际资料和正式流程为主。全为幻想符卡/棋盘机制，不给现实武器、攻击或伤害方法。",
           "后期伙伴、回看和较难模式都备有早期棋盘、香霖堂、地图或基础对话替代。",),
)]
