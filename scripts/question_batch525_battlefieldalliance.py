"""Battlefield Alliance（战地联盟）的 Steam Windows 原版问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BFA_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中本体 · 战地联盟",
           "https://store.steampowered.com/app/681350/Battlefield_Alliance/?l=schinese",
           "Windows 简中独立单人、角色类型、有限基地能量、关卡列队；简中商品文字称外星实验基地。",
           "用 2017 本体，舍弃与本体图像或另一语言文案相冲突的故事细节。"),
    source("english", "Steam 英文商店 · AI 敌人与多种关卡模式",
           "https://store.steampowered.com/app/681350/Battlefield_Alliance/",
           "LIUTING、对应版本、多个关卡模式、角色成长技能及多语言清单。",
           "英文剧情说法不同，题面使用共享的界面与场景。"),
    source("patch", "开发者正式更新说明",
           "https://steamcommunity.com/games/681350/announcements/detail/2442505391489816638",
           "更新说明左侧技能图标、角色脚下网格图标为升级入口，美术与难度调整。",
           "只问虚构角色面板与状态图标，不提供战斗操作。"),
    source("menu", "官方 Steam 实机 · 主菜单与游戏界面",
           "https://store.steampowered.com/app/681350/Battlefield_Alliance/?l=schinese",
           "第二段影片 0 秒为语言页；6 秒为 1–10 的火色关卡菜单、有星与 INTRODUCE；12 秒为圆台与 +100；18–36 秒为发光树根、绿晶；42–60 秒为沙城和绿蜥蜴。",
           "只问画面确证的入口与观察，不推定星级解锁、计分方式或固定地点。"),
    source("purplevideo", "官方 Steam 实机 · 紫色关卡",
           "https://store.steampowered.com/app/681350/Battlefield_Alliance/",
           "第一段影片 0、12、24、36 秒可见多个圆形场景出口和价格小面板；42 秒绿色光线；48 秒白色圆环。",
           "装备、角色和选择纯虚构，不讲打法或具体配备。"),
    source("language", "官方图 · 语言页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_215bd302ba25f68b5bbf72ca9ecaefa6ccd85cb8.1920x1080.jpg?t=1510748638",
           "沙漠背景、中文/English 及其他语言、OK 确认。",
           "只证实实际按钮。"),
    source("sand", "官方图 · 沙色城中与字幕",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_5a02a3dd39e01d6809de398049ed43e83847a530.1920x1080.jpg?t=1510748638",
           "沙色石楼、绿蜥蜴、淡金色圆圈及屏幕底部字幕。",
           "不抄录识别和攻击类提示，只讨论字幕可读性。"),
    source("purple", "官方图 · 紫洞地貌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_6ae4012082f84fd3f5407e72ee20e7f1a7912596.1920x1080.jpg?t=1510748638",
           "紫色岩地、绿色柱顶、木台阶、底下红色发光图案。",
           "不命名地图或图案功能。"),
    source("ruin", "官方图 · 另一面沙色残城",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_73b34062cb8d08ac22a01eacf0cf7d9d2aa47054.1920x1080.jpg?t=1510748638",
           "斜坡、黄色古建筑、绿晶与顶部状态计数。",
           "不用地形制定策略。"),
    source("blue", "官方图 · 蓝晶的暗场",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_171f6fb26c19fae4897f64aae5ad369d721f3e86.1920x1080.jpg?t=1510748638",
           "岩壁、蓝色小晶体、圆柱和左侧四个图标，底部有日文字幕。",
           "不猜图标具体名称。"),
    source("forest", "官方图 · 深绿森林砖路",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_97f0c98ca91fa5b22bfb6cfcd2c70a68d308c5ba.1920x1080.jpg?t=1510748638",
           "砖路、绿树、河色画面和红绿粒子。",
           "只问场景与反馈。"),
    source("roots", "官方图 · 盘根发光树",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/681350/ss_7ad4c88f5dba7b039bef65698810e402df205b7e.1920x1080.jpg?t=1510748638",
           "黄色亮窗状树洞、裸露的树根、紫晶、石路和绿色亮环。",
           "只描述可见对象。"),
]


GROUPS = [
    ("启动先看什么", "从已实装语言与普通关卡菜单中选择一件事。", [
        ("沙场的语言页", "启动后看见一排语言，你会？",
         [("选中文，能快点看懂页底提示", "navigation_information_review"), ("沿用自己熟悉的界面用语", "pace_flexible")], "language sand"),
        ("火色地图菜单", "火色菜单出现关卡号，你先点哪儿？",
         [("先打开介绍看看", "navigation_information_review"), ("先点已经熟悉的一个关卡", "t")], "menu"),
        ("看星之后", "关卡编号边有星，你先干什么？",
         [("选一关看看能不能添个星", "k"), ("开始自己还没见过的场景", "w")], "menu english"),
    ]),
    ("顶部和左侧", "在可见 HUD 里选择读状态或感受局面。", [
        ("左侧四个色块", "局内左边亮着几个颜色，你目光先去哪？",
         [("先把左边的提示都认熟", "navigation_information_review"), ("看场景后再回来看面板", "w")], "patch blue"),
        ("顶栏三块", "顶上几个数字都动了，你先怎么读？",
         [("逐个看哪项发生了变化", "f"), ("只随手看一眼，就继续关卡", "pace_flexible")], "sand forest"),
        ("绿色图标发亮", "左边绿图标亮着，你准备？",
         [("弄清这个图标的游戏效果", "navigation_information_review"), ("先看画面里怎样亮起来", "a")], "blue purplevideo patch"),
    ]),
    ("角色的小菜单", "根据已证实的角色升级与资源界面选择。", [
        ("地上的网格图标", "看见角色下面冒出网格，你会？",
         [("打开升级卡看看", "g"), ("先沿用当前角色，接着玩", "t")], "patch menu"),
        ("一角跳出几个价格", "打开紫洞关的角色格子，你先看哪里？",
         [("先看哪张卡手里付得起", "management_status_review"), ("先看以前还没用过的头像", "r")], "purplevideo"),
        ("基地能量的次数", "基地的能量选项次数有限，你会？",
         [("先留着，看看这一轮的进度", "y"), ("先试一次，认认游戏画面变化", "i")], "store english"),
    ]),
    ("实际风格地标", "不同地图装饰里的观察取舍。", [
        ("古城斜坡", "到沙城坡上，你先多看哪里？",
         [("看路边的绿色晶体", "a"), ("看坡后还有什么建筑", "w")], "ruin"),
        ("紫洞中的木台阶", "进了紫洞看到木梯，你更想？",
         [("看看台阶通到哪块地景", "w"), ("看紫地上的圆形红图案", "a")], "purple"),
        ("森林的方砖", "到深绿森林前，你先认什么？",
         [("认砖路在画面里的走向", "w"), ("认这关顶上几项进度", "f")], "forest"),
    ]),
    ("先读游戏提示", "在证实有文字的小窗或截图环境决定先读什么。", [
        ("沙地一行字", "沙场底下弹出一行提示，你会？",
         [("停一下读完再看画面", "navigation_information_review"), ("先看明白眼前出了什么", "f")], "sand menu"),
        ("蓝晶的字幕", "暗处蓝晶那段也有字幕，你先看？",
         [("看字幕指的是什么游戏物件", "navigation_information_review"), ("先看蓝光旁边的造型", "a")], "blue"),
        ("介绍还是试一遍", "还不熟悉编号菜单，你会？",
         [("先读介绍再选关", "navigation_information_review"), ("先进一关用熟悉的方式试试", "t")], "menu english"),
    ]),
    ("间歇和重玩选择", "已玩基础关、重复挑战与菜单入口的选择。", [
        ("没打到下关", "这关没过，你打算？",
         [("重来一次，把界面节奏理顺", "t"), ("退回地图看看别的开放关", "w")], "english menu"),
        ("重新选要玩哪关", "菜单还有好几个编号，你先点哪种？",
         [("上次有把握的那一关", "t"), ("还不认识的一关", "w")], "menu english"),
        ("星星还没亮", "发现一个玩过的编号边没星，你接下来？",
         [("先重打这一关", "k"), ("先看新的关能给什么体验", "w")], "menu"),
    ]),
    ("关注虚构角色", "同一作的造型、升级说明或游戏符号。", [
        ("绿蜥蜴过沙地", "沙地第一次见到绿蜥蜴，你在意？",
         [("先看它的颜色和动作", "a"), ("先读旁边出现的游戏提示", "navigation_information_review")], "sand menu"),
        ("发光树根前", "进入发光树根那关，你会？",
         [("先留意角色在这边的显示", "r"), ("转眼去看树根和石路", "w")], "roots menu"),
        ("暗洞里新角色图标", "看到没点过的角色头像，你要？",
         [("打开看能不能成长", "g"), ("用熟悉的角色继续这一关", "t")], "patch blue purplevideo"),
    ]),
    ("知道结尾以后", "在局内反馈、游戏菜单和构筑尝试间选择。", [
        ("快到一关最后一格", "顶部关卡数字快到最后，你会？",
         [("主要看本局有没有完成", "q"), ("再看两眼这关特效怎样显示", "a")], "forest purple"),
        ("下次重开想试", "去下一关前，你想过去先试什么？",
         [("换别的虚构角色看看反馈", "i"), ("让刚养过的角色继续用", "g")], "patch english"),
        ("看菜单的星", "这一关玩完回到编号页，你先看？",
         [("有没有多一颗星", "f"), ("下回还有哪个地形没看过", "w")], "menu english"),
    ]),
    ("回想三处场景", "具体洞穴、树根、城市的视觉回忆。", [
        ("紫地发光图案", "说起那张紫色地图，你最记得？",
         [("地上红色的光纹", "a"), ("岩壁和木梯分出的上下层", "w")], "purple purplevideo"),
        ("树根旁的窗形亮点", "发光树那张图，哪个地方印象最深？",
         [("树里面的黄色亮点", "a"), ("树根旁边伸出去的石路", "w")], "roots"),
        ("城里一片沙色", "沙城那段给你印象更深的是？",
         [("沙黄色上突然冒出绿晶", "a"), ("坡上能看见不止一层的城", "w")], "ruin"),
    ]),
    ("界面陪着玩", "用依据充分的数字与图标回看体验。", [
        ("顶上的金币符号", "回想顶上钱币图标，你平时看什么？",
         [("看手里负担得起什么虚构角色", "management_status_review"), ("看数值变化是不是容易认", "f")], "sand purplevideo"),
        ("左栏四格", "左侧那列图标给你什么感受？",
         [("不同颜色，熟了就能认出来", "f"), ("内容挺多，有空愿意慢慢试", "i")], "patch blue"),
        ("编号旁的小亮点", "关卡边的星让你记挂什么？",
         [("已经完成过哪一关", "c"), ("还有哪关值得再走一次", "k")], "menu"),
    ]),
    ("怪物与景象", "回看同一作实际图形和陌生题材。", [
        ("两种绿色", "绿蜥蜴和绿晶都亮着，你记得哪样？",
         [("蜥蜴的轮廓和颜色", "r"), ("晶体照亮沙地的效果", "a")], "sand ruin"),
        ("森林的环", "绿森林里突然亮起圆环，你在意？",
         [("颜色叠在植物上好看", "a"), ("游戏反馈一下变得醒目", "f")], "forest"),
        ("蓝晶和日文", "看过蓝晶画面，你最爱留意什么？",
         [("字幕出现的节奏", "s"), ("暗场里那层蓝色光", "a")], "blue"),
    ]),
    ("再次打开", "用原作实际关卡特色说重玩。", [
        ("一打开看星图", "回头想玩战地联盟，通常因为？",
         [("想把几个编号的进度补一下", "c"), ("想回去看别处做成什么样", "w")], "menu english"),
        ("基地动画", "这作的幻想基地哪里最有趣？",
         [("游戏里同一次出现尺寸很不同的角色", "r"), ("有限的图标和计数有看得懂的变化", "f")], "store purplevideo"),
        ("旧角色还能用", "想再开一关，你最期待？",
         [("试试还没看过的角色小面板", "i"), ("把喜欢的角色养得更熟一点", "g")], "patch english"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BFAS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BFA_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的选关、语言、奇幻场景与 UI 信息反馈偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="battlefieldallianceliutingsteam", title="Battlefield Alliance（战地联盟）", game_ids=["steam-681350"],
    scope="LIUTING 于 2017 年发布的 Steam Windows 单人《Battlefield Alliance（战地联盟）》原版。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简中商店用外星实验基地，英文商店写魔法学院；游戏题只使用两版共同可核的幻想角色、基地与画面，无剧情因果设问。",
        "题面不涉及现实军事做法、真实武器或关卡攻击路线。",
    ],
    modes=[dict(id='default', label="Battlefield Alliance（战地联盟） · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
