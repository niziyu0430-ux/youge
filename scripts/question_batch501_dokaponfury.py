"""托克朋！怒之铁剑 Steam 重制版专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DOKAFURY_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《托克朋！怒之铁剑》简中正式本体",
           "https://store.steampowered.com/app/3077020/?l=schinese",
           "Steam Windows 重制版，转盘移动、不同区域，同盟与天下第一武斗大会、像素和新绘图切换、1–4 本地和单人、可存档，3／5 倍速、自定义回合与历代 BGM。",
           "正式本体，与独立试玩、其他系列分开。"),
    source("SYS", "Sting《怒りの鉄剣》重制版系统",
           "https://www.sting.co.jp/dokapon_sword_of_fury/system.html",
           "转盘点数限定移动距离，格子不同事件，有城镇、商店及可看的各类人物。",
           "跨平台共通格子机制与 PC 页复证；不采 Switch 的输入、下注及犯罪选项。"),
    source("ACT", "Steam 本体成就目录",
           "https://steamcommunity.com/achievements/3077020",
           "同盟、天下第一武斗大会、宝物图鉴、村落发展、恢复局与单局排名。",
           "只确认功能，不要求曾拿对应成就。"),
    source("VERS", "Sting Steam 本体与试玩更新记录",
           "https://steamcommunity.com/app/3077020/allnews/",
           "2026 年 7 月本体 1.2.1，旧更新有中文语言界面修正，另明确区分 Demo。",
           "历史版本边界；题不要求随机触发修复所提的事件。"),
    source("MAP", "官方实机：粉屋顶城堡和转盘",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3077020/a7b40308724d8cb467651429bcb92518adc30459/ss_a7b40308724d8cb467651429bcb92518adc30459.1920x1080.jpg?t=1772703563",
           "地图有城堡、岔路、河道和 0–6 轮盘，各图标外观清楚。",
           "原生 Steam PC 本体简中官方画面；只采用可见菜单和美术。"),
    source("CHAR", "官方实机：Gamamaru 加点页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3077020/3b5b33d3fc538b1d498be5b71283224fce8e2298/ss_3b5b33d3fc538b1d498be5b71283224fce8e2298.1920x1080.jpg?t=1772703563",
           "左侧依次有模式、人数、名称、顺序、角色和点数等，右侧显示 5 剩余点和属性，中央为绿衣 Gamamaru。",
           "原生 Steam PC 本体简中官方画面；只采用可见菜单和美术。"),
    source("NPC", "官方实机：石墙与城堡大厅",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3077020/6fda11cbf31fdcfc2c1c78d0acf56a07a5e02a52/ss_6fda11cbf31fdcfc2c1c78d0acf56a07a5e02a52.1920x1080.jpg?t=1772703563",
           "紫色石墙、红毯阶梯、异形角色及蓝色普通对白框。",
           "原生 Steam PC 本体简中官方画面；只采用可见菜单和美术。"),
    source("MART", "官方实机：木柜台小店",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3077020/d7e39e4c64b519df577d5989f0d9c9e6280d9656/ss_d7e39e4c64b519df577d5989f0d9c9e6280d9656.1920x1080.jpg?t=1772703563",
           "SALE 牌、店主，购买、出售、离开栏和虚构买卖余额。",
           "原生 Steam PC 本体简中官方画面；只采用可见菜单和美术。"),
]


GROUPS = [
    ("开始前怎么设", "真实开局选择让不联机的玩家也能答", [
        ("开局回合数", "开新局时能设回合数，你怎么设？",
         [("少一些，想一次玩完", "pace_flexible"), ("多一些，想逛到不同区域", "w")], "PC"),
        ("一个人也能开", "轮到你挑人数，你想开哪种？",
         [("自己开一局，想熟悉棋盘", "t"), ("和在场朋友一起开", "o")], "PC CHAR"),
        ("角色名字一栏", "选人前看到名称栏，你会？",
         [("改成自己想用的名", "r"), ("沿用现成的，早点看角色", "pace_flexible")], "CHAR"),
    ]),
    ("出发前先把点给谁", "选角色和点数须靠真实可见的面板", [
        ("绿衣Gamamaru", "翻到绿衣 Gamamaru，你先去哪边看？",
         [("看看这个角色画成什么样", "a"), ("看看右边各项初始数值", "management_status_review")], "CHAR"),
        ("五点还没用", "加点页剩五点，你怎么分？",
         [("集中给自己准备主养的那项", "b"), ("分给几项，试试用起来的感觉", "i")], "CHAR"),
        ("名和点都在", "轮到定角色，角色立绘和点数先点开谁？",
         [("确定喜欢的样子，再看该加什么", "r"), ("先看数值差别，再定哪位角色", "p")], "CHAR"),
    ]),
    ("走轮盘的道路", "讨论游戏上的格子、城堡与探索", [
        ("城堡旁路口", "转盘出来后，城堡边两条路都能去。",
         [("沿还没走过的小河绕一圈", "w"), ("朝现在挑好的事件格去", "q")], "MAP SYS"),
        ("路边的格子", "刚转完，看见两个能到的格子。",
         [("选一个还不认得图标的", "i"), ("挑我知道会发生什么的", "t")], "MAP SYS"),
        ("地图出现店", "能进店也能接着往外走，你先？",
         [("去翻翻货架", "c"), ("沿地图认认下一带", "w")], "MAP MART"),
    ]),
    ("小店和藏品", "只选虚构交易菜单、游玩目的", [
        ("店里SALE牌", "进了有 SALE 牌的小店，你先点哪栏？",
         [("看看有哪件东西没见过", "c"), ("翻出售页清清行囊", "management_status_review")], "MART"),
        ("宝物图鉴", "宝物刚收进图鉴，你想？",
         [("打开看看新填的那一页", "c"), ("先接着转盘，图鉴留到后面", "pace_flexible")], "ACT MAP"),
        ("到村子以后", "走到一处村子，你想先看什么？",
         [("看看它在棋盘的哪段路上", "w"), ("看看这个村子以后能变成啥样", "g")], "ACT SYS MAP"),
    ]),
    ("游戏走快还是走慢", "具体使用三倍、五倍与存档判断", [
        ("往下还要轮一阵", "回合正要轮过几个人，你想开倍速吗？",
         [("先开三倍，把等待缩一点", "pace_flexible"), ("保持当前速度，看各人这一轮", "r")], "PC"),
        ("五倍走图", "单人那场你想用五倍跑一阵，主要想？",
         [("快一点回到我自己选格子", "q"), ("赶到还没见过的地方再慢慢看", "w")], "PC MAP"),
        ("保存到下次", "一局走到半途，有事要离开了。",
         [("用存档把棋盘留到下次接", "game_recording"), ("再走一小段，停在自己记得住的点", "pace_flexible")], "PC"),
    ]),
    ("画面和背景音", "和该版实际提供选项相符", [
        ("两种像素风", "重制版给你新版卡通和经典像素，你选？",
         [("切经典，想看老像素的样子", "a"), ("用新版，想看看重画的人物", "creative_edit_trial")], "PC"),
        ("紫墙和红毯", "城堡里出现紫墙和红毯时，你先看？",
         [("看看立绘人物怎么说", "s"), ("看光色和石墙纹路", "a")], "NPC"),
        ("换历代曲子", "设置里能换历代托克朋的背景曲，你会？",
         [("挑一首耳熟的继续听", "h"), ("换一首不认识的听听看", "i")], "PC"),
    ]),
    ("一起玩的事", "本地同桌、同盟与单人适用的既有菜单", [
        ("发来同盟", "同局有人递来同盟邀请，你更想怎么做？",
         [("先同盟，看看两个人一起玩", "o"), ("留着单走，继续按自己的路线", "w")], "PC ACT"),
        ("同桌要开新档", "和朋友当面开过一桌，你想先商量哪件？",
         [("回合设多少比较好收尾", "y"), ("这一局各自想选谁", "o")], "PC CHAR"),
        ("先看新事件", "自己对电脑时碰见新的棋盘事件，你会？",
         [("把这段对白读完再选", "s"), ("先认清这次能选哪几项", "p")], "PC SYS NPC"),
    ]),
    ("哪里还有想看的", "明确到棋盘、活动和自定义入口的下一步", [
        ("大会消息", "看到天下第一武斗大会的提示，你会？",
         [("想去看看这段特别事件", "q"), ("先沿原来的地图路线走", "w")], "PC ACT"),
        ("村和分路", "到了村旁，棋盘另一边有一条岔路。",
         [("留在熟悉村边，看看周边变化", "g"), ("转去新的几格，看看那里有什么", "w")], "ACT MAP"),
        ("回合选完以后", "棋盘已选好，你还有时间翻自定义。",
         [("看看还能调哪种平衡项", "creative_edit_trial"), ("先用当前设置玩一小局", "t")], "PC"),
    ]),
    ("回想哪段棋路", "使不同地图细节和真实开局记忆可见", [
        ("城堡在水边", "回想那座城堡和轮盘，你先记起？",
         [("城堡边和河的粉绿配色", "a"), ("轮盘停下后在想还去哪格", "p")], "MAP"),
        ("第一圈路", "回想刚学会转盘出发时，你喜欢？",
         [("突然发现能自己选岔路", "w"), ("弄明白点数对应能走多远", "p")], "SYS"),
        ("村子长起来", "你见过村落变城后，最在意？",
         [("地图上多了个新样子的地方", "a"), ("看着自己留意的村渐渐发展", "g")], "ACT"),
    ]),
    ("回想玩过的局", "能保留对社会合作和任务的当时印象", [
        ("当年同盟过", "回想一起结过同盟，哪样印象深？",
         [("有人在棋盘上和自己同行", "o"), ("原先那局的发展多了一种变化", "i")], "ACT PC"),
        ("大会看过后", "玩过天下第一武斗大会那段，哪样留得住？",
         [("棋盘里突然冒出个特别事件", "i"), ("觉得自己完成了本局一项目标", "q")], "PC ACT"),
        ("自己慢慢摸", "回想单人绕过城堡时，你最喜欢哪样？",
         [("能慢慢认自己的路和各格", "w"), ("慢慢记住各类格子上的小插曲", "s")], "MAP SYS"),
    ]),
    ("回想美术和角色", "关系到 PC 重制自身的切换与角色画面", [
        ("画风切过", "回想换过新版或经典像素，什么让你停下？",
         [("角色改成另一种画法", "a"), ("我想试着保持喜欢的那套风格", "creative_edit_trial")], "PC"),
        ("记住绿衣", "回想 Gamamaru 初始卡，你最先想起？",
         [("绿衣和大眼罩", "a"), ("当时打算怎么分那五点", "b")], "CHAR"),
        ("换曲子的记忆", "玩过一回先换了历代 BGM，记得哪样？",
         [("听到熟的音乐时的气氛", "h"), ("厘清自己喜欢上了哪一首新曲", "c")], "PC"),
    ]),
    ("回想结算和下次", "具体选择是否留档、回顾收藏或用时", [
        ("续过同一场", "回想重新读档继续那场，你更喜欢？",
         [("上次走到哪还能接上", "game_recording"), ("能隔几天再慢慢一起玩", "o")], "PC ACT"),
        ("结算那一页", "翻过结束名次，你更想记住？",
         [("自己这盘在榜单的位置", "k"), ("这一路遇到了哪些奇怪事件", "s")], "PC ACT"),
        ("小店再想", "回想那家木柜台小店，你还记得？",
         [("店主和柱旁的牌子", "a"), ("当时清背包或收了啥", "c")], "MART"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DOKAFURYS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DOKAFURY_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="回答只描述在此虚构桌游里体验什么和怎么选。游戏内道具和分数不对应现实投资、博彩或行为。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dokaponswordoffurysteam", title="托克朋！怒之铁剑", game_ids=["steam-3077020"],
    scope="Sting 已公开的 Steam Windows 重制本体，使用单人及曾体验的本地桌游、选人、棋盘、存档和视听设定",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2025-01-21 Steam Windows 公开；简中《托克朋！怒之铁剑》，英文 DOKAPON! Sword of Fury，日文 ドカポン！怒りの鉄剣。与《托克朋王国 连结》、早期主机原版及独立试玩分开。",
        "Sting Steam 本体更新记录所见 2026 年 7 月 1.2.1。多人只要求玩过相关场合，保留单人可答替换，不承诺当下远程匹配。",
        "不用游戏含有的赌博选项、作案或现实暴力操作。",
    ],
    modes=[dict(id='default', label="托克朋！怒之铁剑 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
