"""沙滩防线：僵尸来袭的 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BDZI_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Only Fun Games 的 Steam 简中店铺",
           "https://store.steampowered.com/app/4754260/Beach_Defense_Zombie_Invasion/?l=schinese",
           "八档难度、十至十五分钟一局、方格占位、回合、升级国王与士兵、碎片、角色如魔法师巨人钓鱼佬。",
           "本题不讨论付费、随机收益或真实防守。"),
    source("expand", "正式优化 · 开局的额外格子",
           "https://steamcommunity.com/games/4754260/announcements/detail/1835871199311967",
           "每轮开始新增两个额外格，后续回合可有更多；还确认第七章。",
           "只问格盘和已实装章节，不用随机掉落。"),
    source("end", "正式修复 · 第七章的结算",
           "https://steamcommunity.com/games/4754260/announcements/detail/1835236783562082",
           "已修复第七章通关后结算画面。",
           "只问该章是否出现结算，不假设额外面板字段。"),
    source("talent", "正式更新 · 天赋经验",
           "https://steamcommunity.com/games/4754260/announcements/detail/1835236783573280",
           "更新确认关卡进度会有天赋经验。",
           "不写过期加成数值和战术。"),
    source("night", "官方截图 · 夜色海岛",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/c72315c872ecf06a53ed4e3b28aa8c6dee326935/ss_c72315c872ecf06a53ed4e3b28aa8c6dee326935.1920x1080.jpg?t=1795702385",
           "蓝黑海面、关卡指示、岛盘、上下图标和暂停。",
           "夜色是场景美术。"),
    source("warm", "官方截图 · 橙色海岸",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/bb68d35661072ef1484f67422c5005e210f9f477/ss_bb68d35661072ef1484f67422c5005e210f9f477.1920x1080.jpg?t=1795702385",
           "橙色陆地与蓝海的对比，顶部关卡数字。",
           "不推定可改变天气。"),
    source("sand", "官方截图 · 浅沙配青海",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/c26de192df43695d42da8d76e59bf421fcf052f4/ss_c26de192df43695d42da8d76e59bf421fcf052f4.1920x1080.jpg?t=1795702385",
           "浅色沙地、青绿海面、蓝线、海岛格盘、红心量条。",
           "只问可见 UI 和地图。"),
    source("board", "官方截图 · 方格盘和下一回合",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/b7dca6e9b140a16691b72ab8559084e33573ff8a/ss_b7dca6e9b140a16691b72ab8559084e33573ff8a.1920x1080.jpg?t=1795702385",
           "国王卡通头像、彩色格、L 形待放角色卡、刷新/开战、技能和超武入口。",
           "只用 UI 里的形状、按钮，省略实战位置和武器。"),
    source("details", "官方截图 · 士兵详情",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/236605355183859bb65ea3ea388aa0b3dcb5fd04/ss_236605355183859bb65ea3ea388aa0b3dcb5fd04.1920x1080.jpg?t=1795702385",
           "雷电巫师详情有碎片数量、级别、不同颜色特性；底栏天赋、出战、士兵。",
           "未据图假定其它角色的相同门槛或价格。"),
    source("choice", "官方截图 · 激活特性",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/b91dce1ba2e42fd61d7b757f9de0274fd4461b82/ss_b91dce1ba2e42fd61d7b757f9de0274fd4461b82.1920x1080.jpg?t=1795702385",
           "一绿两蓝的特性候选，存在红色推荐标记，屏幕有本关 1/15。",
           "选择属于虚拟游戏紫绿卡，不转述战斗用法。"),
    source("book", "官方截图 · 超武秘籍",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4754260/4c8aa4ffbd5d50669ff876bb48597f09055429de/ss_4c8aa4ffbd5d50669ff876bb48597f09055429de.1920x1080.jpg?t=1795702385",
           "图鉴各角色条目展示锁与等级提示、橙色人物卡。",
           "只问看预览、收藏及进度，不讨论现实装备。"),
]


GROUPS = [
    ("岛盘还有空位", "真实面积和多格道具构成的回合选择。", [
        ("只剩直角槽", "岸边的格盘只剩个拐角，新卡能摆进去，你会？",
         [("直接用这个拐角", "p"), ("挪一挪原来的格子再试", "y")], "board store"),
        ("开局多两个格", "一开局给了两格，你想怎么用？",
         [("先放上两张小格卡", "b"), ("留个整块位置给大卡", "y")], "expand board store"),
        ("单格和大块", "棋盘还有一点空位，你偏向？",
         [("试试塞一张占格大的角色", "p"), ("先把零碎位置都补上", "y")], "board store"),
    ]),
    ("这回合怎么开", "真实屏幕按钮和基本取舍。", [
        ("刷新在左边", "眼前这张卡不合适，你会？",
         [("用本局代币刷新看看", "i"), ("带现在的盘面直接开始", "t")], "board"),
        ("按下一轮前", "准备进入下一轮，你还想检查什么？",
         [("看看岛盘上是不是留着空位", "management_status_review"), ("现在就开，看盘面实际跑出来怎样", "f")], "board"),
        ("夜岛暂停", "夜岛屏幕左上有暂停，你何时用？",
         [("局内信息太多时停一下", "navigation_information_review"), ("就让这一回合跑完再看", "pace_flexible")], "night store"),
    ]),
    ("海岛角色卡", "角色列表或下一轮候选真实可选。", [
        ("钓鱼佬出现", "新见到钓鱼佬，你会？",
         [("把他放进一轮，看看反馈", "i"), ("先留着格子给常用角色", "t")], "store board"),
        ("魔法师和巨人", "魔法师和巨人都可用，你先看哪儿？",
         [("看这两张卡各占几格", "p"), ("先认一认我喜欢的人物造型", "r")], "store board"),
        ("巫师的插画", "选到雷电巫师这张紫卡，你先？",
         [("打开人物详情看它怎么进阶", "g"), ("先把其他角色卡也看一遍", "c")], "details"),
    ]),
    ("激活临时特性", "在有推荐、有多颜色与早期弹窗下选择。", [
        ("出现红色推荐", "三张特性里有一张标推荐，你会？",
         [("先沿用推荐试一轮", "t"), ("试一个自己没选过的", "i")], "choice"),
        ("两种颜色", "特性一绿两蓝，你第一眼看？",
         [("先把具体说明从头看完", "navigation_information_review"), ("先看图标能不能认出效果", "f")], "choice"),
        ("第一轮弹特性", "第一回合就出现特性页，你会？",
         [("挑这轮能看见变化的", "f"), ("挑适合之后一直养的方向", "b")], "choice store"),
    ]),
    ("长期升级", "按资源与当前锁的资讯做真实选择。", [
        ("国王和角色", "刚够做一次成长，你会？",
         [("优先给海岛国王升级", "y"), ("先养一张常用的角色卡", "g")], "store"),
        ("详情碎片条", "雷电巫师离进阶还差碎片，你会？",
         [("先记下还差多少", "management_status_review"), ("先养本来就凑到条件的角色", "g")], "details store"),
        ("锁的橙卡", "秘籍里还有橙色角色锁着，你干什么？",
         [("看看它标的解锁等级", "navigation_information_review"), ("先回去把这一轮走完", "q")], "book board"),
    ]),
    ("在海边看哪", "场景和 HUD 都是同一作的实际画面。", [
        ("青色海面一转", "青绿色海面一出来，你先看？",
         [("多看一眼沙地和海的分界", "a"), ("认清下方国王状态", "management_status_review")], "sand board"),
        ("橙地蓝海", "换了橙色岸边，你先注意？",
         [("看岛的颜色和上一关差多少", "a"), ("看顶部关卡数到哪", "q")], "warm"),
        ("蓝色夜里", "夜里刚开一轮，你眼睛先落哪儿？",
         [("细看夜海里亮着的号角图标", "a"), ("看看哪条进度还在变", "f")], "night"),
    ]),
    ("章节结束准备什么", "实装结算、普通回合和可见难度给出取舍。", [
        ("第七章结束", "第七章跳到结算后，你会？",
         [("接着看看后面的章关", "w"), ("拿结果去继续做一项升级", "g")], "end store"),
        ("早期一轮败了", "早期这轮没过，有资源可以用，你打算？",
         [("先回去用资源养一张卡", "g"), ("先按旧盘重新来一次", "t")], "store board"),
        ("打开下一档", "看到下一档难度可以进了，你会？",
         [("开一局试试难度变化", "k"), ("继续做当前这一档的成长", "g")], "store"),
    ]),
    ("出战前查哪里", "用已证实导航分歧决定先玩还是看说明。", [
        ("技能与底部开始", "技能入口和开战键都在，你先点哪？",
         [("先打开技能页看这轮状态", "navigation_information_review"), ("直接开始看看效果", "f")], "board"),
        ("从士兵页回来", "刚关了士兵详情，你接着想去哪？",
         [("去天赋页看看攒了多少进度", "g"), ("点出战，把当前盘面实跑一遍", "t")], "details talent"),
        ("解锁目标够近", "秘籍上的等级快到了，你会？",
         [("专心养到那个等级看新东西", "c"), ("先试试尚没用过的普通角色", "i")], "book store"),
    ]),
    ("格盘长什么样", "用本作海水环岛和小人形状回忆。", [
        ("岛上多色块", "想起岛上那一小片盘，你记得？",
         [("木格里各种彩色块摆在一起", "a"), ("不同形状拼好了都挤得下", "p")], "board"),
        ("国王在最下边", "看到卡通国王站在岛盘下边，你喜欢？",
         [("角色像小小的棋子", "a"), ("看一眼就知道哪个是国王", "r")], "board store"),
        ("三种海色", "深蓝和青绿两张海滩，哪点最让你记住？",
         [("颜色一换像到了另一个地方", "w"), ("我一眼仍能认出格盘和进度栏", "f")], "night sand"),
    ]),
    ("养成什么最开心", "从已实装的天赋、等级预览、角色收藏选择。", [
        ("到等级以后", "看见秘籍里一个锁消失，你最开心的是？",
         [("能继续收集其它亮橙卡", "c"), ("能把升级结果放进游戏里试", "f")], "book store"),
        ("有两个笃定的目标", "你当时更乐意攒什么？",
         [("一眼就能确认差几片的碎片", "c"), ("能长期推进的天赋等级", "g")], "details talent"),
        ("第一次作了升级", "回想第一次给角色升级，最喜欢？",
         [("看到卡面数值立即增加", "f"), ("觉得那个角色逐步养起来了", "g")], "details store"),
    ]),
    ("一局的节奏", "对实际回合、特性和画面反馈作简短回顾。", [
        ("格盘摆完自己跑", "摆好盘面后游戏自己推进，你最喜欢？",
         [("放好就能看到结果，反馈很快", "f"), ("把空出来的时间留着慢慢想下轮", "y")], "board store"),
        ("每轮激活一项", "看到游戏弹出特性让你选，哪点最有意思？",
         [("原有卡片又能换种搭配", "b"), ("列表总有还没见过的东西", "i")], "choice"),
        ("顶部显示九关", "看见顶部到了 9/15，你更爱哪种感觉？",
         [("知道结束大概还有多远", "q"), ("这一轮又能尝到变化", "i")], "board store"),
    ]),
    ("打开后要做什么", "从本作可玩的碎片时间、角色名单和地图趣味回顾。", [
        ("只玩一小局", "有十来分钟就想开海岛，你最期待？",
         [("可以按自己的时间玩完一轮", "pace_flexible"), ("还想再拼一次不同形状", "p")], "store board"),
        ("角色名单漏一位", "想回去看角色时，你主要惦记？",
         [("以前没认过的一张卡", "c"), ("我最喜欢的小人能否再往上养", "r")], "store details"),
        ("结束了还想看", "关掉游戏后，最容易想到什么？",
         [("想再看看青海和橙岸的画法", "a"), ("想把手边那档关卡做完", "q")], "sand warm store"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BDZIS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BDZI_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作彩色海岛格盘、角色和虚构养成、菜单与游戏进度偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="beachdefensezombieinvasionsteam", title="沙滩防线：僵尸来袭", game_ids=["steam-4754260"],
    scope="Only Fun Games 的 2026 年 Steam Windows 单人《沙滩防线：僵尸来袭》正式本体。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "所有题使用本体实际海岛格盘、彩色卡和菜单。游戏内数值独立于真实战术、医药、武器或金钱。",
    ],
    modes=[dict(id='default', label="沙滩防线：僵尸来袭 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
