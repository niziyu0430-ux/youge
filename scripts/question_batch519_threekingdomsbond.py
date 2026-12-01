"""三国志BOND 的 Steam Windows 本体题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BOND_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · PC 本体与规则",
           "https://store.steampowered.com/app/4375230/?l=schinese",
           "所有模式需联网；序中终三局、城池量条、结算依据、登庸地图提示、Cost 留到下一局、武将计略条件。",
           "同一商店部分旧抢先体验文字仍提及计划，本稿按已实装的常规单人功能。"),
    source("official", "三国志BOND 简中官网",
           "https://sangokushi-bond.com/zh-Hans",
           "盘上演武及通关率、军师战记和过往数据、不同武将和插画、战友模式。",
           "不从名称推定线下可用或实时玩家在线。"),
    source("reorder", "官方更新 · 盘上演武关卡与免费独立版本",
           "https://steamcommunity.com/games/4375230/announcements/detail/1848664643358702?l=schinese",
           "关卡按通关率调整顺序、新增三个关卡，免费版继承数据但限制内容。",
           "仅纳本体已存在内容，不固化关序或限时活动。"),
    source("full", "官方公告 · 标准版解锁内容",
           "https://steamcommunity.com/games/4375230/announcements/detail/1849458702692988",
           "本体能换军师、新获取武将可放进初期阵容，可自定义详细资料。",
           "免费版 App 4816890、付费扩展和活动不入题。"),
    source("profile", "官方补丁 · 称号与头像所在界面",
           "https://steamcommunity.com/games/4375230/announcements/detail/1849827110434165",
           "0.9.4 官方说明称号和头像出现在资料、对战记录等界面。",
           "不采用具体活动奖励和曾受影响的头像。"),
    source("middle", "官方截图 · 中局与连计",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/12d1b76cd0c84cef93dd2122b358e2730ae7e4da/ss_12d1b76cd0c84cef93dd2122b358e2730ae7e4da.1920x1080.jpg?t=1794849730",
           "顶部中局字样、双方城池颜色、倒数与右侧连计文字。",
           "只采用确定的画面反馈。"),
    source("grid", "官方截图 · 棋盘与工具提示",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/a38e2f37d5c5099958411171d4137269b36f9645/ss_a38e2f37d5c5099958411171d4137269b36f9645.1920x1080.jpg?t=1794849730",
           "俯视方格、武将图标、两侧面板和右上角小地图。",
           "截图带版本标注，使用正式店铺证实仍在的图标和自动展示。"),
    source("nodes", "官方截图 · 登庸地图节点",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/50895741ec501415f18047f86ef0c397f3dd2afd/ss_50895741ec501415f18047f86ef0c397f3dd2afd.1920x1080.jpg?t=1794849730",
           "互连据点图、问号或颜色类提示、两边武将卡片。",
           "仅采用本体描述有的节点提示。"),
    source("win", "官方截图 · 胜利立绘",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/387c6cc6a26dc7bfe64c9afb0c29e9c8123b60b0/ss_387c6cc6a26dc7bfe64c9afb0c29e9c8123b60b0.1920x1080.jpg?t=1794849730",
           "胜利大字、橙金色背景和随结果出现的人物立绘。",
           "不把截图人物固定在所有结算。"),
    source("provinces", "官方截图 · 登庸地区界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/3ada46601fc6def7252e462d449631ebe31d32e0/ss_3ada46601fc6def7252e462d449631ebe31d32e0.1920x1080.jpg?t=1794849730",
           "大图上地名及 Cost 提示，两侧各有卡片。",
           "不讲现实地理路线，地区是游戏区域。"),
    source("adviser", "官方截图 · 选择军师",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/41bfc3a4387c94dce8b2722c254477cc837ee6eb/ss_41bfc3a4387c94dce8b2722c254477cc837ee6eb.1920x1080.jpg?t=1794849730",
           "诸葛亮立绘、图标列表及军师天令文字。",
           "静态截图用作界面证据，计略数值不固定。"),
    source("title", "官方截图 · 标题页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4375230/4517d779739daee0e60f7514bf38d6de5c185ef7/ss_4517d779739daee0e60f7514bf38d6de5c185ef7.1920x1080.jpg?t=1794849730",
           "START、OPTIONS、NEWS、QUIT 和三国角色群像。",
           "只证实菜单入口，不猜设置细项。"),
]


GROUPS = [
    ("一局之前", "相同本体下，先了解内容或直进熟悉模式。", [
        ("开屏两个按钮", "进到标题画面，你先点哪里？",
         [("看一眼选项菜单", "navigation_information_review"), ("直接开始去盘上演武", "q")], "title official"),
        ("盘上演武第一条", "进盘上演武挑关，你先看？",
         [("看看哪关的通关率最低", "k"), ("挑关名最让我好奇的一关", "w")], "official store"),
        ("更新后看到关卡", "关卡菜单里多了新面孔，你会？",
         [("刚好试个没打过的", "w"), ("先完成原来卡住的那关", "q")], "reorder"),
    ]),
    ("军师与起手组", "先用可辨认的人物还是试手牌变化。", [
        ("诸葛亮的预览", "军师页一开是诸葛亮，你先看？",
         [("先读军师天令写了什么", "navigation_information_review"), ("先看看羽扇和整张立绘", "a")], "adviser"),
        ("换一位军师", "新军师可用了，要改用他吗？",
         [("换上试试会遇见谁", "i"), ("继续用熟悉的军师过关", "t")], "store full"),
        ("起手阵容", "拿到新武将后，你先做什么？",
         [("塞进下一局的初期阵容试试", "b"), ("先保留原阵容，慢慢收人", "c")], "full store"),
    ]),
    ("登庸图标", "地图提示和人工好奇两种不同路线的理由。", [
        ("问号据点", "据点有问号，也有势力图标，你选？",
         [("选问号，看这次会来谁", "w"), ("选图标明确的，找眼下想要的人", "q")], "store nodes"),
        ("耗点提示", "地图既显示 Cost 又显示势力，你先看？",
         [("先看还负担得起哪些点", "management_status_review"), ("先找想收的那个势力", "c")], "store nodes"),
        ("登庸区域", "登庸画面弹出区域名，你先看哪里？",
         [("看地图上可选地区", "w"), ("先确认旁边卡片里是谁", "r")], "provinces store"),
    ]),
    ("一局里的虚拟点数", "理解游戏 Cost 的取舍以及每阶段结果。", [
        ("手里还剩 Cost", "序局用掉一些 Cost，剩下的怎么用？",
         [("留下给下一局再选", "y"), ("这轮补一张好上手的卡", "b")], "store"),
        ("不能全拿", "两个喜欢的武将不能都拿，你怎么挑？",
         [("先选这局需要的那位", "q"), ("先带以前没选过的那位", "i")], "store"),
        ("卡片上的计略", "刚翻到新武将，计略说明挺长，你会？",
         [("读完触发条件再决定", "navigation_information_review"), ("先用这张试一轮，再看效果", "t")], "store"),
    ]),
    ("棋盘演出节拍", "在排演界面或自动播放中选择注意点。", [
        ("格子确认前", "方格界面准备好了，你还想看什么？",
         [("对一遍棋盘上的角色图标", "management_status_review"), ("直接确认看自动演出", "f")], "grid store"),
        ("中局的计数", "中局自动跑起来，你眼睛跟哪边？",
         [("看倒数和两条城池量条", "f"), ("跟着人物特效看变化", "a")], "middle store"),
        ("跳出的连计", "右边弹出连计时，你会？",
         [("看看场上的字和光效怎么叠", "a"), ("先看上方量条有没有变化", "f")], "middle"),
    ]),
    ("过了一关再做什么", "已体验后围绕单人进度和记录做选择。", [
        ("盘上演武结算", "盘上演武过了一关，你接下来？",
         [("换下一道关试试", "q"), ("回到列表看过关率和难度", "k")], "store official"),
        ("军师的阶级", "军师战记的阶级动了一格，你会？",
         [("接着和下一份过往数据打一场", "k"), ("回去换个军师试起手", "i")], "official full"),
        ("胜利出现了", "胜利字样一出来，你怎么做？",
         [("多看一眼人物立绘", "a"), ("回去继续下一关", "q")], "win official"),
    ]),
    ("资料与任务", "对本体长期追踪和个人表达做离散选择。", [
        ("打完先逛哪", "下线前，你想先开哪个页面？",
         [("先看自己拿到了哪些称号", "c"), ("回盘上演武找个下次要打的关", "q")], "profile official"),
        ("资料页的标记", "资料页有头像和称号可选，你先改哪个？",
         [("换成自己喜欢的头像", "a"), ("换成刚完成任务得的称号", "c")], "profile store"),
        ("认识了新人", "登庸时第一次见到一个武将，你留意？",
         [("记住立绘，下回看到就能认出", "a"), ("看看哪个场合会让我想用他", "b")], "store adviser official"),
    ]),
    ("合适的短局", "在有无具体目标的情况下选择一轮内容。", [
        ("只有一局时间", "只够开一局，你挑哪个？",
         [("解一道盘上演武关卡", "p"), ("打军师战记看看进度", "k")], "official store"),
        ("同一题没过", "盘上演武有一关没过去，你会？",
         [("原军师再跑一遍", "t"), ("改用另一组初期武将", "b")], "store full official"),
        ("试试新计略", "想看一个新计略，你会？",
         [("找盘上演武关卡专门试一次", "t"), ("在下一局等合适的卡再搭", "i")], "store official"),
    ]),
    ("角色呈现回顾", "回忆人物与界面显示后的兴趣。", [
        ("羽扇的军师页", "提起诸葛亮的军师界面，你记得？",
         [("羽扇和那副立绘", "a"), ("他名字下面的天令说明", "b")], "adviser"),
        ("收到一张武将", "第一次有新武将进名单，哪点更让你高兴？",
         [("名单上总算多了个熟名字", "c"), ("起手又能换一种组合", "b")], "full official"),
        ("势力图标回忆", "登庸图你怎么记住那堆小图标？",
         [("按魏蜀吴群雄来记", "r"), ("先记哪种提示最容易认", "f")], "store nodes"),
    ]),
    ("过关画面回想", "区分局内反馈和视觉演出。", [
        ("金色胜利字", "有时会想起金色的胜利字，你记得？",
         [("右边那两个大字一亮", "f"), ("旁边人物像从画里站出来", "a")], "win"),
        ("棋盘自动动起来", "看着棋盘上的小头像动起来，你最爱看？",
         [("原先读过的计略终于亮起来", "b"), ("满屏小人一起演出的场面", "a")], "grid middle store"),
        ("三段分别有名", "序、中、终三局分开，你喜欢哪点？",
         [("每段只用处理眼前一步", "pace_flexible"), ("每段结束有反馈可比较", "f")], "store middle"),
    ]),
    ("关卡进度回顾", "回想自己继续单人玩法时的主要牵引。", [
        ("盘上演武通关率", "你先前打盘上演武时，什么让你多玩一关？",
         [("想解出通关率低的那关", "p"), ("想一路把新关卡打出来", "q")], "official reorder"),
        ("军师战记旧数据", "玩过军师战记，什么让你玩第二次？",
         [("想看不同玩家留下的组合", "o"), ("想把军师阶级再推一格", "k")], "official"),
        ("不到十来分钟", "一局节奏比较快，你更喜欢？",
         [("换一组起手很快就能试到", "i"), ("空一点时间就可过一关", "pace_flexible")], "store full"),
    ]),
    ("再玩这个版本", "回想本体能保持的不同玩法动机。", [
        ("本体军师更多", "本体能用不止一位军师，哪点合你胃口？",
         [("三国人物多，想挨个看看", "r"), ("每换一位能认到不同武将", "c")], "store full"),
        ("牌面插画", "离开游戏后还会想到谁，通常因为？",
         [("画像太好认", "a"), ("他那张牌的计略我玩顺了", "b")], "official store"),
        ("登庸随局变动", "每局登庸名单都变，什么最吸引你？",
         [("总能看到以前没留意过的武将", "c"), ("熟悉计划会被打乱，可以临场试搭", "i")], "store nodes"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BONDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BOND_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的关卡节奏、收藏、美术、登庸卡片和游戏界面偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="threekingdomsbondsteam", title="三国志BOND", game_ids=["steam-4375230"],
    scope="Get Wrapped Up Inc. 于 2026 年 7 月在 Steam 公开发行的《三国志BOND》Windows 抢先体验买断本体。所有游戏模式需要联网。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "采用目前店铺、简中官网与已交付的内容。与另一个 App 4816890 免费版分开。",
        "盘上演武是单人模式但仍需联网；不需要参加有时段的赛事或购入省时包。",
    ],
    modes=[dict(id='default', label="三国志BOND · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
