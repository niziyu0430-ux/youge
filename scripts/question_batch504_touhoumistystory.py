from question_authoring import SIGNALS, pack


PREFIX = "MISTY504"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "官方简体中文正式游戏说明", "https://store.steampowered.com/app/4300320/_/?l=schinese", "official_store", "Windows 发行、本体、可捡和可出售符卡、回避和越出弹幕框的游戏玩法", "照说明区分未完成的道具文本"),
    reference("UPD", "制作方正式修补公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1823825466503003", "official_documentation", "正式发布后修补文本换行", "不宣称补齐所有物品描述"),
    reference("PLAY", "Steam 发布日 PC 实玩", "https://www.youtube.com/watch?v=87CE99Zeg70", "firsthand_gameplay", "游戏发行与界面、竖屏弹幕、道具调整与基本移动", "只采用正式 Windows 对应内容与官方交叉"),
    reference("PANEL", "Steam 官方 PC 生命和符卡界面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4300320/f2c056e96d61d0eeb7a1bbdcd2cc868ca7ce8225/ss_f2c056e96d61d0eeb7a1bbdcd2cc868ca7ce8225.1920x1080.jpg?t=1769849454", "official_documentation", "右侧生命、符卡、金币、属性数字和多张卡", "不取截图固定数值"),
    reference("PATTERN", "Steam 官方 PC 另一种弹幕界面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4300320/dfe8b32dc804c2ce846d1460df2199c6d34049e1/ss_dfe8b32dc804c2ce846d1460df2199c6d34049e1.1920x1080.jpg?t=1769849454", "official_documentation", "圆和直线交错的抽象图样、数值和侧栏", "不写武器或现实规避"),
    reference("SHOP", "Steam 官方 PC 雾雨（临时）魔法店实景", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4300320/15ef05ff436482e6a627316c0c3d8ca84415b74f/ss_15ef05ff436482e6a627316c0c3d8ca84415b74f.1920x1080.jpg?t=1769849454", "official_documentation", "商店卡片、售价、余额、退出和选中说明", "不假定每件说明齐备"),
    reference("DAY", "Steam 官方 PC 鸟居与树的 3D 画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4300320/f0a58a424561eac6afa6e3a683c2e7a4791e260a/ss_f0a58a424561eac6afa6e3a683c2e7a4791e260a.1920x1080.jpg?t=1769849454", "official_documentation", "主角灵梦、树林、鸟居和风格", "用于艺术回顾"),
    reference("DARK", "Steam 官方 PC 夜景与角色画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4300320/84794606223d26851cfb798e2d9882678a55552a/ss_84794606223d26851cfb798e2d9882678a55552a.1920x1080.jpg?t=1769849454", "official_documentation", "主线场景和草地、灯、角色", "不以图像推断剧情选择"),
    reference("BUILD", "Steam 正式 Windows 发行分支", "https://steamdb.info/app/4300320/depots/", "community_reference", "默认 Build 21835444", "不使用竞赛原型作题"),
]


SLOTS = [
    ("捡起来的符卡怎么处理", "本作掉落、售卖和保留取舍", [
        ("刚捡到一张能让当前机体变强的符卡，也能卖。你怎么处理？", "STORE PLAY",
         [("留下试一段看效果", "i"), ("卖掉，留钱买更合心意的", "y")]),
        ("手里两张掉落，一张很常用，另一张没玩过。只先留下哪张？", "STORE PANEL",
         [("熟悉效果的这张", "t"), ("这轮没试过的那张", "i")]),
        ("又拿到一张符卡，手边原来的组合也不错。你打算怎么用这次掉落？", "STORE SHOP",
         [("留着，看看能不能再加一种效果", "b"), ("换成钱，等魔法店的选择", "g")]),
    ]),
    ("雾雨临时魔法店", "价格、余额和现在或未来", [
        ("来雾雨的临时魔法店时，只够买一件想要的。你先看什么？", "SHOP STORE",
         [("看能直接用上的卡", "q"), ("看最想试的效果", "i")]),
        ("店里两件东西都想要，余额只够买一件。你怎么挑？", "SHOP",
         [("买和手里的符卡能搭上的", "b"), ("省着一些，下一次再买贵的", "y")]),
        ("进店发现原来留的卡也能卖钱。你眼下会怎么做？", "STORE SHOP",
         [("先卖暂时不用的，凑费用", "y"), ("带着原来的，先不换", "t")]),
    ]),
    ("想先了解哪一种回避", "非现实的屏幕操作和初期游玩", [
        ("这作能用回避动作，也能临时移出弹幕画面。你先想弄懂哪个？", "STORE PLAY",
         [("先练回避键会给什么反馈", "t"), ("先试试角色出画面会怎样", "i")]),
        ("竖屏里刚出现一组慢慢变形的图案。你先把注意力放在哪？", "PANEL PATTERN PLAY",
         [("看它图案怎么变，再移动", "p"), ("继续用自己习惯的节奏操作", "t")]),
        ("同一段有机会用回避，也能先按普通移动。你想先试哪边？", "STORE PLAY",
         [("试试新的回避反馈", "i"), ("先摸清普通移动的手感", "t")]),
    ]),
    ("右边这堆数字先看哪个", "严格使用在右侧看得见的 HUD", [
        ("看竖屏旁边那栏时，你先看生命和符卡数量，还是先看零钱？", "PANEL SHOP",
         [("先看看还能用的生命和符卡", "q"), ("看看有没有钱选新东西", "y")]),
        ("屏幕侧栏出现新卡，属性数字也变了。你会先看哪边？", "PANEL PATTERN",
         [("看看新卡夹在什么位置", "c"), ("看看哪项数字跟着动了", "p")]),
        ("刚从商店回到弹幕界面，你会习惯对照什么？", "PANEL SHOP",
         [("记住刚用掉多少钱", "y"), ("找找新加入的那张卡", "c")]),
    ]),
    ("卡片跟自己走一段", "已拥有与全新效果的进一步使用", [
        ("手里一张符卡很合适，你还想留一张没试过的。你会怎么安排？", "STORE PANEL",
         [("保证熟悉的那套继续用", "t"), ("给没试过的留个机会", "i")]),
        ("现有符卡效果看得懂，下一件还要查说明。你什么时候愿意换？", "STORE SHOP",
         [("说明看清合适就换", "p"), ("先让熟悉的组合走完这段", "q")]),
        ("进入下一段之前，刚拿到的卡能继续带，也能留着卖。今天怎么走？", "STORE PLAY",
         [("带一张新的试试这段反馈", "i"), ("不急着换，留给商店处理", "y")]),
    ]),
    ("画面花起来的时候", "帮助玩家表达对形状和反馈的注意", [
        ("出现一圈星形图案，旁边还在跳金币和资源提示。你先看哪边？", "PANEL PATTERN",
         [("看图案下一刻会怎样转", "p"), ("先想眼前掉的值不值得拿", "c")]),
        ("画面里同时有圆弧和直线。你会怎么留意这段？", "PATTERN PLAY",
         [("先认清两种图案怎么变", "p"), ("找自己能看清的一块接着操作", "q")]),
        ("窗口变得很亮。你更愿意怎么读眼前的画面？", "PANEL PATTERN",
         [("先看灵梦在画面哪个位置", "q"), ("先看亮起来的是哪种图案", "a")]),
    ]),
    ("开一段先定什么", "难度、实际短局和自己的目标", [
        ("开新一局时能选游戏难度。你一般先怎么定？", "STORE PLAY",
         [("选能让我先把画面看懂的", "h"), ("选想多试几回的挑战", "t")]),
        ("这一段已经过了，接下来还有卡片想试。你会先做什么？", "STORE SHOP",
         [("照现在这套继续前进", "g"), ("把要留要卖的先分出来", "y")]),
        ("这一局手里一直有用顺的一张，你也想找玩法差更远的另一张。你把什么当下一轮目标？", "STORE PLAY",
         [("用好这张熟牌，看看自己能走到哪", "k"), ("找个没试的新效果再走一次", "i")]),
    ]),
    ("从三维画面到竖屏", "切场时对视觉和操作的先后", [
        ("有鸟居和树的画面过去，竖屏弹幕要接上。你这时更先做什么？", "DAY PANEL PLAY",
         [("记住自己在画面底下那一点", "q"), ("看竖屏两侧显示了什么", "y")]),
        ("从 3D 段落切进下一段时，你先想看界面还是出发？", "DARK PANEL PLAY",
         [("先看看生命、符卡和余额", "y"), ("先跟着这一段节奏动起来", "f")]),
        ("第一张符卡说明和画面转换都挺抢眼。重新玩时你会多留意哪处？", "STORE SHOP DAY",
         [("卡片到底写了哪个用途", "p"), ("两种画面的衔接", "a")]),
    ]),
    ("开场的颜色", "回顾鸟居、雾雨店和 3D 美术", [
        ("第一次看到灵梦站在鸟居旁边，你先记住什么？", "DAY STORE",
         [("粉树和远处天空的颜色", "a"), ("灵梦的衣服和布景一起的样子", "r")]),
        ("玩过从草地和灯光切到弹幕的段落，什么留得更深？", "DARK PANEL",
         [("整个场景用三维呈现", "a"), ("一下换成竖的操作画面", "f")]),
        ("打开雾雨临时魔法店那一刻，你最先记到哪里？", "SHOP STORE",
         [("店里人物只留白色轮廓的画面", "a"), ("想要的卡标出了多少售价", "y")]),
    ]),
    ("自己的第一套卡", "回顾看见的组合、留换和推进", [
        ("玩到保留了一张捡到的卡，哪份感觉更明显？", "STORE PANEL",
         [("刚捡到就想看看新效果", "i"), ("符卡有机会跟现有的配在一起", "b")]),
        ("经历过一次卖掉或留着，你更记得哪类决定？", "STORE SHOP",
         [("留下以后这一段玩起来不一样", "i"), ("把钱放到下一张更想要的卡", "y")]),
        ("第一次让侧栏摆出几张卡时，你更喜欢哪点？", "PANEL STORE",
         [("卡片图排出一列的样子", "a"), ("上面的属性终于和原来不一样", "g")]),
    ]),
    ("对竖屏弹幕印象最深的", "回顾画面、动画和应变", [
        ("玩过第一段图案比较密的画面，哪件更先想起来？", "PANEL PATTERN",
         [("圆和直线交错在一起", "a"), ("自己看懂图案后敢接着操作", "t")]),
        ("第一次用本作的出画面方式后，你会先跟人说什么？", "STORE PLAY",
         [("这作居然能这样操作", "i"), ("有这种选择，我更能掌控哪时出画面", "r")]),
        ("一段弹幕里你看过侧栏和中央两边，哪一边更愿回想？", "PANEL PATTERN",
         [("中间一张张形状推出来的样子", "a"), ("屏幕侧面资源升起来的反馈", "g")]),
    ]),
    ("下次还进不进去", "常规场景和一轮探索可继续", [
        ("再玩一轮《东方绮云谭》，你最希望发生什么？", "STORE PLAY",
         [("这次运气给点不一样的符卡", "i"), ("让相同一段操作得更顺", "t")]),
        ("要给朋友看这作，只够选一小段。你先挑什么？", "DAY PANEL STORE",
         [("3D 的灵梦和鸟居附近", "a"), ("从掉符卡到决定留不留那一段", "p")]),
        ("你愿意留一张游戏截图时，哪种先来？", "SHOP PANEL PATTERN",
         [("临时魔法店的卡片横排", "c"), ("竖屏里形状铺开那一幕", "a")]),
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
            'interpretation_boundary': "覆盖本 App 的掉落符卡、出售和强化、雾雨（临时）魔法店、竖屏游戏栏、回避和移出画面两种特有方式、灵梦 3D 美术。把玩法限制在幻想游戏规则，不写现实射击操作，不混其他东方同人或假定所有收集卡正式文本齐全。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-mistystory", "东方绮云谭", ["steam-4300320"],
    "Steam 4300320《东方绮云谭》（Touhou Mistystory），NekoParty 免费原生 Windows 正式单人本体，2026-01-31 发布，提供简中和英文。当前公开 Build 21835444，为 2026-02-08 正式修正。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("部分道具的正式文字未完，题面不引用未完成描述、卡片名及数值。可见的花与鸟居用于实机体验回顾，不当成可自由选择的开放世界。",
           "优先用初期商店、基本操作、侧栏和风格作每槽的普通替代。",),
)]
