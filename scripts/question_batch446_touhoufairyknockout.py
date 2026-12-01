from question_authoring import SIGNALS, pack


PREFIX = "THFAIRYKO"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "二色幽紫蝶 Steam 简体中文公开本体", "https://store.steampowered.com/app/1970020/?l=schinese", "official_store", "故事模式、不同妖精结局、道具（大冰棍、海老寿司等）、天气晴雨雷及本体音乐/首领/道具图鉴。", "已公开 Windows EA，结合后续更新"),
    reference("EA", "开发者中文正式开放抢先体验公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5124584686249672464", "official_documentation", "单机剧情与线上大厅已发布。", "Windows EA，不取 2015800 Demo"),
    reference("LOCAL", "开发者 2025 年正式实装更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1793384379348164", "official_documentation", "同机最多四人、第二至第四人用手柄加入、调配色、解锁五妖精/新故事和新地图、成就。", "Windows EA 免费实装"),
    reference("TUTOR", "开发者 RC0.2.0 互动教学", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5141476355671400468", "official_documentation", "新增新手互动关、剧情评级、各关反馈。", "本体已有的教学界面"),
    reference("HINT", "开发者天气和道具提示设置", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5124584686252480402", "official_documentation", "局内天气和道具提示可在设置启用，评价按世界有效，无需旧 PDF。", "正式 EA 更新"),
    reference("ACH", "Windows Steam 正式本体成就", "https://steamcommunity.com/achievements/1970020?l=schinese", "official_documentation", "初次开局、道具猎人、故事模式各人和 S 评级，桑尼、露娜、琪露诺、大妖精等。", "公开 Windows 本体"),
    reference("PLAY", "PC 实玩角色及分线和音乐情境", "https://steamcommunity.com/sharedfiles/filedetails/?id=3675554438", "firsthand_gameplay", "琪露诺线第一处博丽神社、桑尼线第一处迷途竹林、早期曲子及分线演出。", "只取本体可听音乐与路线"),
    reference("COMM", "简中 Steam 玩家实玩", "https://steamcommunity.com/profiles/76561198833296725/recommended/1970020/", "firsthand_gameplay", "首发琪露诺随后按条件开放其他人，小妖精争领头、同一角色分线。", "基础特征与更新交叉确认"),
    reference("BUILD", "Steam Windows 公共构建", "https://steamdb.info/app/1970020/depots/", "community_reference", "Public 23394380；分发为 Windows 本体。", "原生 EA 版本"),
]


SLOTS = [
    ("从琪露诺开始", "琪露诺默认，其余角色按已解锁使用。", [
        ("开局只有琪露诺能选，你先去哪里？", "COMM TUTOR",
         [("先进新手关看看提示", "t"), ("直接进她的故事，看她要做什么", "r")]),
        ("桑尼和琪露诺都能选时，你更想开哪条线？", "ACH PLAY",
         [("桑尼，想看看第一站的迷途竹林", "w"), ("琪露诺，想把她的博丽神社玩顺", "t")]),
        ("解锁莉莉白后，你想先试哪件事？", "LOCAL ACH",
         [("开一趟莉莉白的故事", "s"), ("挑喜欢的配色，再决定要不要开", "a")]),
    ]),
    ("新手关的练法", "教程与评级偏好分开，无需加载联机。", [
        ("新手关还没打完，你最想先练什么？", "TUTOR STORE",
         [("先把妖精飞起来的感觉练顺", "t"), ("先看看场上提示讲的有哪些", "p")]),
        ("刚学会停在空中，你会回教程多练一次吗？", "TUTOR ACH",
         [("回去，让新的飞行手感稳一点", "t"), ("直接进剧情，到真正的场景再试", "i")]),
        ("教程里画面变化太快，你先看哪边？", "TUTOR HINT",
         [("盯住自己妖精的动作", "f"), ("先认清跳出来的物品和天气提示", "p")]),
    ]),
    ("看见随机天气的取舍", "必须屏幕内天气，不涉及现实避险。", [
        ("烈日天气突然出现，你会先确认什么？", "STORE HINT",
         [("先看提示到底改变了哪条规则", "p"), ("先调整这一段的游戏节奏", "t")]),
        ("雷电球一到场，你想先管什么？", "STORE HINT",
         [("看看它在画面里会漂去哪", "w"), ("先把这天气的提示记住", "p")]),
        ("想开天气提示，但画面已经很热闹。开吗？", "HINT",
         [("打开，第一次碰到也能看懂", "y"), ("先不开，想专注看妖精和场景", "a")]),
    ]),
    ("天空落下的道具", "回血与特效选偏好，不写现实用法。", [
        ("大冰棍儿掉下来了，你会马上捡吗？", "STORE",
         [("拿，想给当前妖精留份回复", "g"), ("先继续玩，等碰到更好奇的道具", "w")]),
        ("海老寿司刚到手，你会立即试它吗？", "STORE",
         [("试，想看看它带来的短暂变化", "i"), ("先留一下，等自己想用的时候", "y")]),
        ("同一关已经拿过两次道具，还会多找一次吗？", "ACH STORE",
         [("想补一次，道具猎人差一点", "c"), ("继续这一关，看到什么再捡", "q")]),
    ]),
    ("换人换配色", "2025 正式更新明确实装；单人也能答。", [
        ("选琪露诺已有不同配色，你想先用哪个？", "LOCAL ACH",
         [("还是熟悉的颜色，认人更容易", "t"), ("换个喜欢的，看看像素效果", "a")]),
        ("刚开莉莉黑，你会立刻开她的故事吗？", "LOCAL",
         [("先试她的路线和角色区别", "i"), ("先把现在玩的那位故事接完", "s")]),
        ("同屏几位妖精一起玩，你会先商量配色吗？", "LOCAL",
         [("会，大家一眼分清自己是谁", "o"), ("不用，照自己想选的配就好", "a")]),
    ]),
    ("怎样开一次故事", "单人本体和有条件本地、在线选择。", [
        ("有人坐你旁边拿着手柄，你想单人还是一起？", "LOCAL STORE",
         [("开本地同屏，看几人合作是什么样", "o"), ("先单人进一轮，熟悉故事和提示", "t")]),
        ("大厅有人等联机，你要先来一轮吗？", "EA STORE",
         [("加入一起走，想看合作会变什么", "o"), ("先玩单人，把自己的角色玩顺", "t")]),
        ("只有一个人玩时，你想用琪露诺做什么？", "STORE ACH",
         [("沿她的故事去下一世界", "s"), ("再开一轮，试着把前面的评价提上去", "k")]),
    ]),
    ("赶故事进度还是记图鉴", "内置图鉴及天气道具是早期也能做。", [
        ("第一次见到新天气，你想结束后去翻图鉴吗？", "STORE HINT",
         [("想，看看刚才那种现象叫什么", "c"), ("先走后面的关，哪天再查", "q")]),
        ("关过了，评级却一般。你会继续走吗？", "ACH TUTOR",
         [("继续，想看下一关的剧情", "s"), ("想重磨这一关，试试更高的评分", "k")]),
        ("刚遇到灵梦那段，你会留意什么？", "ACH PLAY",
         [("看她在琪露诺线路里怎么出场", "r"), ("看这处场景会刷出哪些天气", "w")]),
    ]),
    ("哪一条路线值得回去", "先前角色故事与后解锁的新图作为替代。", [
        ("琪露诺线走过一段后，你还想重玩吗？", "COMM ACH",
         [("想试原来没拿到的评价", "k"), ("先开能用的另一位，看另一条故事", "s")]),
        ("新解锁的故事有新地图，你想先去吗？", "LOCAL",
         [("先逛，看看它和初期地图差在哪", "w"), ("先整理已见过的天气和道具", "c")]),
        ("音乐图鉴可以翻，你会先找哪首？", "STORE PLAY",
         [("找故事第一段那首熟悉的", "s"), ("往后翻，听有没有当时没注意的", "a")]),
    ]),
    ("回顾角色出场", "不同分线、首段和外观最易感知。", [
        ("说起琪露诺路线，你留得住哪幅画面？", "ACH PLAY",
         [("她一开始落在博丽神社一带", "a"), ("她带着自己的主意开始这场大会", "r")]),
        ("回想桑尼去过迷途竹林，这条线哪点更有趣？", "PLAY ACH",
         [("从一开始就能看到不同的地方", "w"), ("熟悉的妖精能带出自己的故事", "s")]),
        ("改过颜色之后，你更喜欢这功能帮什么？", "LOCAL",
         [("画面一热闹也认得出自己", "f"), ("我能照喜欢的样子配给那位妖精", "a")]),
    ]),
    ("回顾天气和道具怎么改变局势", "无论单人或多人基本可感。", [
        ("天气变过以后，最容易让你记住哪个时刻？", "STORE HINT",
         [("烈日一下把画面变得很亮", "a"), ("提示一弹出，我立刻知道局面要变", "f")]),
        ("回想大冰棍儿掉下来的那回，你开心的是？", "STORE",
         [("本来还缺体力，来得正好", "g"), ("就想看看和别的道具动画有啥区别", "c")]),
        ("结算前第一次见到陌生道具，你更愿意留住什么？", "STORE ACH",
         [("没搞清是什么，仍想下次再试", "i"), ("图鉴终于多了一格新的内容", "c")]),
    ]),
    ("回顾一起或自己玩", "多人不必经历，单人和评价作替换。", [
        ("和朋友同机玩时，你记得更清楚哪件事？", "LOCAL",
         [("不同颜色都在画面里碰头的时候", "o"), ("商量这轮一起选谁的时候", "r")]),
        ("自己玩一关时，什么更像是你玩顺了？", "ACH TUTOR",
         [("突然飞得比第一次自在", "g"), ("能一边玩一边认出新提示", "f")]),
        ("得到第一个 S 时，最满意哪部分？", "ACH TUTOR",
         [("那关终于玩到想要的评级", "k"), ("用自己喜欢的妖精也做得到", "r")]),
    ]),
    ("回顾大会还想再开哪段", "早期所见、朋友和支线可选。", [
        ("只有十分钟想再玩，你更想做什么？", "STORE ACH",
         [("用琪露诺回到喜欢的故事场景", "s"), ("开新段，顺手看看能见什么天气", "w")]),
        ("游玩图鉴里该留什么作纪念？", "STORE",
         [("自己第一次遇过的奇怪天气", "c"), ("一直想找的那首音乐", "a")]),
        ("如果想拉别人玩这部，你会先提哪一幕？", "STORE LOCAL",
         [("能同机选几位妖精一起出现", "o"), ("天气突然一变，整场都不一样", "i")]),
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
            'interpretation_boundary': "基础故事、互动教程、本体天气和道具、图鉴及已公开本地同机和在线合作。联机、后解锁角色和指定结局仅条件题；不引用 Demo 或付费 OST 的专属功能。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-fairy-knockout", "东方妖精武踏会", ["steam-1970020"],
    "二色幽紫蝶原生 Windows Steam 正式公开抢先体验本体，2023-07-28 已开放，简体中文；当前 public 23394380，包含 2025 年 3 月扩充。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("采用已实装更新而非商店旧角色数量说明。",
           "双人、多人、后期开线均留早期单人替换。",
           "只问卡通飞行与本作界面，不写现实攻击动作。",),
)]
