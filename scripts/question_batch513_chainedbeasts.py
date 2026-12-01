"""链兽角斗 Steam Windows 正式本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CHAINBEAST_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Featherweight Games Steam 正式本体",
           "https://store.steampowered.com/app/3569420/Chained_Beasts/?l=schinese",
           "Chained Beasts 的 Steam Windows 正式版及简中支持，单人和 1–4 人合作，能够选择动物化角斗士。",
           "只问已玩的章节；不向玩家承诺服务器、跨平台或在线匹配。"),
    source("ACTS", "开发者发行公告和迦太基试玩边界",
           "https://www.featherweightgames.com/press-releases/2026/9/15/chained-beasts-release-date-press-release",
           "首发三幕依次为迦太基、冻雪的日耳曼尼亚、罗马。原有迦太基试玩发售后移除。",
           "只用正常三章外观与状态。"),
    source("TRAIN", "Steam 官方已发布 v1.0.2",
           "https://steamcommunity.com/app/3569420/allnews/",
           "初级训练现有完整系统；迦太基和日耳曼尼亚的界面体验可不同，练习有等级进度。",
           "只问菜单、不提供真实身体锻炼。"),
    source("LIVE", "Steam 官方 Blood & Ink 已公开更新",
           "https://steamcommunity.com/app/3569420/allnews/",
           "公开更新可解锁各纹身，局前最多选三项；图鉴新增纹身、技能、着装项的难度标志及兽人和荣耀等级；还加了 No Blood Mode 和 Damage Numbers、难度选择界面。",
           "本内容只取正式上线、可看到的菜单，排除被预告的备用罗马篇和付费内容。"),
    source("BEAST", "Steam 官方上线公告与版本记录",
           "https://steamcommunity.com/app/3569420/allnews/",
           "上线公开 8 位兽人、变体属性和配色。Blood & Ink 提及 Panther、Rhino、Wolf 等所指游戏人物。",
           "不把战斗数值、角色解锁、皮肤当作人人都有。"),
    source("ARENA", "本体官方浅黄色场地与柱子截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/27c1b81a3c373420573c6de9a32218689de6b3ff/ss_27c1b81a3c373420573c6de9a32218689de6b3ff.1920x1080.jpg?t=1795673752",
           "浅土色地面、石柱、底部人群剪影、玩家颜色与锁链可见。",
           "场地仅做美术和合作感回顾。"),
    source("ICE", "本体官方 Goliath 雪地截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/11b9af2ff2fa963edb66065a8861cf7d5e1a8d69/ss_11b9af2ff2fa963edb66065a8861cf7d5e1a8d69.1920x1080.jpg?t=1795673752",
           "俯视白色场景、顶置 Goliath 名牌、橙色效果，底部观众反馈。",
           "看见才答，不要求通过或操控。"),
    source("WAIT", "本体官方第一日等候室截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/b62f68bc18334ffbeb031f12fb820950ae69224a/ss_b62f68bc18334ffbeb031f12fb820950ae69224a.1920x1080.jpg?t=1795673752",
           "Day I，暖光、栅门和队伍色彩。",
           "不假定固定等候机制、暂停或上线。"),
    source("TRAINUI", "本体官方训练员界面截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/2804ef2bb797821cedf5d2bc2391336ec6180b0d/ss_2804ef2bb797821cedf5d2bc2391336ec6180b0d.1920x1080.jpg?t=1795673752",
           "第一夜训练员、等级条、状态卡与玩家颜色编号。",
           "不用图片中旧数值，也不谈伤情。"),
    source("MKT", "本体官方游戏金币商店截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/ec1757b25a0f09418208c41a026e0132df9d214a/ss_ec1757b25a0f09418208c41a026e0132df9d214a.1920x1080.jpg?t=1795673752",
           "商人展示多类物件，包括便鞋、被动卡及即时效果，右下有金币前后和购买。",
           "只指本体游戏金币与道具预览。"),
    source("SKILL", "本体官方技能详细卡截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/6841950f44c7977b4edd73d8bfcf15673e14565a/ss_6841950f44c7977b4edd73d8bfcf15673e14565a.1920x1080.jpg?t=1795673752",
           "第一夜训练员能选技能，选项卡 On a Roll，打开有说明与兽人立绘。",
           "无需准确通关或某个技能抽到，仅按亲见作答。"),
    source("SCORE", "本体官方多名玩家结算截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3569420/efd976dda1b2db1f00fc18a63c7fa75d1b5ede2e/ss_efd976dda1b2db1f00fc18a63c7fa75d1b5ede2e.1920x1080.jpg?t=1795673752",
           "四名角色各自有编号、颜色和数值板。Variety、Tempo 与总分可见。金边标出观众最喜欢的角色，底部有奖励。",
           "不要求名次，不推断固定评分阈值。"),
]


GROUPS = [
    ("开局选一只兽人", "在角色熟悉感、外观与多年积累间作选择", [
        ("已有一位熟悉的兽人", "人物页上的兽人不少，你只想开一局。怎么选？",
         [("用上次玩顺手的那位", "t"), ("挑一个还没亮过相的角色", "w")], "PC BEAST"),
        ("犀牛和狼都可用", "犀牛和狼都解锁了，你想试一次新的。怎么挑？",
         [("挑自己看着最喜欢的造型", "a"), ("翻变体说明，选与上次最不一样的", "b")], "BEAST"),
        ("多人选人时认颜色", "如果跟朋友开一局，队伍色还可调。你会怎么挑？",
         [("换跟大家最不一样的颜色，好认人", "o"), ("保留自己喜欢的配色，我能认得出来", "a")], "LIVE WAIT"),
    ]),
    ("要从哪个进度开始", "用自己能玩的本体路线选择难度或启动时间", [
        ("迦太基再开一次", "迦太基已经玩过，你再开一轮更想做什么？",
         [("沿用上回的兽人，试着超过那次的分数", "k"), ("换一种兽人外貌，看看这轮的感觉", "r")], "ACTS BEAST SCORE"),
        ("选择厅有一排难度", "大厅的难度页开着，你要开一轮。怎么挑？",
         [("选熟悉那档，想先把这趟走顺", "pace_flexible"), ("试之前没开过的一档，想看看自己到哪儿", "k")], "LIVE TRAIN"),
        ("朋友今天没到齐", "已经进了准备画面，约的朋友还没来。你怎么开？",
         [("先自己开一局，玩一段第一幕", "q"), ("等到一起进的时候再开始", "o")], "PC ACTS WAIT"),
    ]),
    ("夜里看教练这一页", "在虚构训练结算中先读进度或当局风格", [
        ("第一夜先留意哪里", "第一夜训练员页弹开，上面是等级条，下面有卡。你先看哪块？",
         [("看等级条还差多少", "g"), ("先翻卡片效果，看看有没有没见过的", "b")], "TRAINUI SKILL"),
        ("这轮有新技能可选", "训练完出现几种游戏技能，有熟悉的也有新的。你会挑哪个？",
         [("用已经喜欢的，续上这轮的习惯", "f"), ("试没拿过的，换一种走法", "i")], "TRAIN SKILL"),
        ("有一张图标看不懂", "训练页上跳出一个不熟的状态图标。你会怎么处理？",
         [("先留在这一页把图标说明看完", "navigation_information_review"), ("先接下一段，看看这局还有什么", "q")], "TRAINUI"),
    ]),
    ("游戏金币怎么留", "在普通商人页用虚拟金币、认图标或留待以后", [
        ("夜间商人的便鞋", "商人页里有便鞋和别的装备，金币只想花一点。你怎么选？",
         [("选自己正想试的一件便鞋", "b"), ("先不买，留给后面夜晚的货", "y")], "MKT"),
        ("摊位上方的颜色", "商人牌有不同颜色的分类。你先看什么？",
         [("看这轮会持续生效的那类", "y"), ("先看没见过、插画有意思的那张", "c")], "MKT"),
        ("一件也没选", "夜里的店面开着，金币刚够一件。你打算先做什么？",
         [("算一下这件买完会剩多少", "management_status_review"), ("看完自己的选择，先把钱留到下一夜", "y")], "MKT"),
    ]),
    ("屏幕上留下什么提示", "选择已公开的显示与回合注意方式", [
        ("浮动数字要留吗", "如果画面里冒的数字太多，你会换哪种显示？",
         [("关掉浮字，想多看人物和背景", "a"), ("留着数字，看变化更清楚", "f")], "LIVE ARENA"),
        ("无血迹选项", "第一次见到无血迹模式，你想怎么设？",
         [("打开，让自己更容易看清角色配色", "a"), ("留着原本的画面，看看我玩起来习不习惯", "pace_flexible")], "LIVE"),
        ("暖屋里的名字条", "第一天准备室里人和地上的东西都挺多。你先看什么？",
         [("认自己角色的颜色和编号", "navigation_information_review"), ("看看暖灯和门后这一幕的样子", "a")], "WAIT"),
    ]),
    ("结果页还没过去", "从独玩成绩、多人分项或当局反馈中找偏好", [
        ("结算先看一列", "一局刚结束，评分卡有总分和节奏分项。你先看哪个？",
         [("先看总分，记住这一轮跑了多少", "k"), ("先看节奏那一排，知道分哪儿变化", "f")], "SCORE LIVE"),
        ("新的观众宠儿", "如果合作结算有一张金框，你会怎么收尾？",
         [("先恭喜这轮拿到金框的朋友", "o"), ("看我们几份的分项，再说印象", "f")], "SCORE"),
        ("观众颜色给了反馈", "屏幕底下的观众颜色刚变。你会看哪儿？",
         [("扫一眼他们颜色和声音的变化", "f"), ("跟住自己那只兽人，把画面看完", "r")], "ARENA SCORE PC"),
    ]),
    ("更新后的图鉴和纹身", "在可选虚构图鉴深挖或返回开局", [
        ("纹身栏新增一枚", "如果有新纹身解锁了，你怎么放进下一轮？",
         [("先塞进一个空位，看看效果", "b"), ("先留着常用三枚，下轮再换", "f")], "LIVE"),
        ("基座上有一行等级", "图鉴首页的基座有兽人和荣耀等级。你会先看什么？",
         [("看自己累积到第几级", "g"), ("翻进去看看刚多出的纹身页", "c")], "LIVE"),
        ("普通局的信息", "在已经开过一轮后回到大厅，还有点空。下一步做什么？",
         [("开同一只兽人再试一次", "t"), ("去图鉴看这次遇着了什么新图标", "c")], "PC LIVE"),
    ]),
    ("不同的竞技场", "按游戏环境与分数安排亲历的下一段", [
        ("前方有雪地", "新开出一段日耳曼尼亚雪地进度，你先做什么？",
         [("进雪地，想看看换了画面是什么样", "w"), ("回迦太基练熟这一轮，再接下一幕", "t")], "ACTS TRAIN ICE"),
        ("回到第一天", "第一天暖屋刚收在眼前，今天就剩一小段时间。你想怎么过？",
         [("带着手上这只开始看看当前一幕", "q"), ("回选人页，先把角色颜色调好再开始", "a")], "WAIT LIVE"),
        ("老场景还有没看过的", "迦太基那一幕已经见过好几次，你再进去会留意哪里？",
         [("多看一眼柱子和场边，认认以前没看清的地方", "a"), ("只跟当前这一轮进度，尽快把它走完", "q")], "ARENA ACTS"),
    ]),
    ("角色的第一印象", "回想化身、声音和外观", [
        ("看过狼与犀牛之后", "看过几只兽人的造型，你更容易记住什么？",
         [("一眼认出犀牛角、狼耳和各自配色", "a"), ("记住哪只自己已经用了好几轮", "r")], "BEAST SCORE"),
        ("暖色屋的开场", "回想第一天等候间，你最先想起哪一处？",
         [("一束灯照着栅门和石墙", "a"), ("几位颜色不同的角色挤在屋子里", "r")], "WAIT"),
        ("新变体玩过一次", "换过一个兽人变体后，你还记得什么？",
         [("同一只兽人还能有不同装扮", "a"), ("原来一只熟悉的角色还有另一种体验", "b")], "BEAST LIVE"),
    ]),
    ("观众与成绩给人的感觉", "回顾公开结算的重点", [
        ("金边那张卡", "看过观众最喜欢的金边卡，什么更有印象？",
         [("金边和那个角色的姿势", "a"), ("因为它记下了这一局观众的分数", "k")], "SCORE"),
        ("分项不一样", "结算看到总分和一排图标时，你更想回味哪样？",
         [("回想是哪个分项前后变了", "f"), ("只记得总分终于超过上次", "k")], "SCORE"),
        ("观众在画面边上", "想起场边的观众，你最记得什么？",
         [("激动时突然变大声", "a"), ("能从起哄知道这一段游戏进到什么状态", "f")], "ARENA SCORE PC"),
    ]),
    ("店与教练的记忆", "回顾本体过渡环节视觉与实际留存", [
        ("夜里跟教练过一遍", "想起训练员第一次摆出一排卡，你更记得什么？",
         [("几张卡的颜色、插画和大头像", "a"), ("能在夜里给这局的角色换一种成长方向", "g")], "TRAINUI SKILL"),
        ("摊位第一眼", "第一次看商人的道具牌，哪点更顺手？",
         [("分类不同，能知道东西买下怎么被算进这局", "y"), ("喜欢看每张牌画的小物件，再选一个", "a")], "MKT"),
        ("新图鉴进度回忆", "如果正式更新后去过图鉴，你更在意哪一件？",
         [("每种徽记留着我过过的难度", "k"), ("有没见过的纹身图可以慢慢收", "c")], "LIVE"),
    ]),
    ("留住一轮的动机", "回顾单人、合作和新章节的动机", [
        ("一人玩到换天", "自己开过一轮后，更想再开是因为什么？",
         [("想多看看日夜变化后还有什么地方", "w"), ("想把那只兽人再玩熟一点", "t")], "PC WAIT ACTS"),
        ("玩出一起的配合", "合作玩过的话，回来想起哪点最有意思？",
         [("有人一犹豫，其他人的游戏角色也跟着被拽了一下", "o"), ("总会有一幕几个不同颜色的人在一个画面里", "a")], "PC ARENA WAIT"),
        ("白雪之后还想看哪里", "打过雪地之后，哪一件事会让你再开？",
         [("想看看后面的章节设计成什么样", "w"), ("想回雪地，再走顺一遍这一段", "t")], "ACTS ICE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CHAINBEASTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CHAINBEAST_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只看玩家对虚构兽人、美术、同伴沟通、训练卡与结果栏的选择。没有现实格斗、伤害操作，也不要求高等级、流血画面或在线匹配。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="chainedbeastssteam", title="链兽角斗", game_ids=["steam-3569420"],
    scope="Featherweight Games 的 Steam App 3569420 Windows 简中正式本体，含目前已发布的 Blood & Ink。适用单人及已体验的本地/多人，不假定联机等待或跨区兼容。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2026-10-15 太平洋时段发行，北京时间 10-16。同 App 首发竞赛三幕为迦太基、日耳曼尼亚、罗马。11 月已发布 Blood & Ink；预告中的另一个罗马篇章不入题。",
        "第 1.0.2 版的初级训练、常规选择、得分和单人回顾贯穿，纹身、合作及后段场景可以按亲历换题。",
    ],
    modes=[dict(id='default', label="链兽角斗 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
