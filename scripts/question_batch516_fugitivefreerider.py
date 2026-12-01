"""逃亡搭便车者的 Steam 本体专属问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'FREE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · 本体介绍",
           "https://store.steampowered.com/app/4147690/Fugitive_Free_Rider/?l=schinese",
           "截止前一天、已读不回、五名可选人物、未选人物成为关卡头目、主角的动机及最后一页幻灯片。",
           "Moka Sphere / SCON 的 2026 年 Windows 单人本体，服装 DLC 单独列出。"),
    source("ach", "Steam 官方成就 · 教学和五人结局",
           "https://steamcommunity.com/achievements/4147690",
           "成就列出教学以及五人作为起始角色、不同头目与各自结局。",
           "只采用正式成就条目，无须关注成就达成率。"),
    source("shop", "开发者公告 · 1.0.10",
           "https://steamcommunity.com/games/4147690/announcements/detail/1827626365761537",
           "更新正文确认可和商店角色使用商店交互。",
           "没有给商品分类、折扣或独立商店地图。"),
    source("day", "官方截图 · 白天路口",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/e2926d9f81f8b0dc7bb8a1d533981d72ed415b2e/ss_e2926d9f81f8b0dc7bb8a1d533981d72ed415b2e.1920x1080.jpg?t=1785807097",
           "斑马线、广告招牌、105 圆楼、左下 Rage Art 与右下的关卡数字。",
           "数字是游戏界面反馈，不据此推断成就门槛。"),
    source("green", "官方截图 · 街边对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/a4647a7dcdf32abc6afa5ff86c0fa6876d04af30/ss_a4647a7dcdf32abc6afa5ff86c0fa6876d04af30.1920x1080.jpg?t=1785807097",
           "游戏头像与带继续提示的简中对白，绿色夹克和售货机出现在同一画面。",
           "仅据截图可见对白和背景。"),
    source("night", "官方截图 · 入夜后的商业街",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/9ca355cd02a4272bcb84d86d48b7ece60f4a29b7/ss_9ca355cd02a4272bcb84d86d48b7ece60f4a29b7.1920x1080.jpg?t=1785807097",
           "夜间招牌、斑马线与绿色外套的人物；镜头呈现角色背部。",
           "不假设昼夜是可调参数。"),
    source("gate", "官方截图 · 银座风格街牌下的对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/6e761d22575fc29417b102043387e27b494b5a83/ss_6e761d22575fc29417b102043387e27b494b5a83.1920x1080.jpg?t=1785807097",
           "红色街区拱门、蓝紫色外套人物、简中对白和下一句提示。",
           "不将画面街牌解释为真实地点，角色中文用字不从模糊画面猜。"),
    source("pastel", "官方截图 · 金发人物在街灯下",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/a752053923d72f50050f61d1de71b303bc16eb14/ss_a752053923d72f50050f61d1de71b303bc16eb14.1920x1080.jpg?t=1785807097",
           "金发粉蓝造型与周围夹克形成不同的色块，人物有出演动作。",
           "只描述画面中造型。"),
    source("rage", "官方截图 · 粉色 Rage Art 特效",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/a67340e01399b330f12ad514a9fc6769f1367670/ss_a67340e01399b330f12ad514a9fc6769f1367670.1920x1080.jpg?t=1785807097",
           "左下 Rage Art 提示与场景内大幅粉色光效。",
           "只讨论虚构画面识别与界面反馈。"),
    source("white", "官方截图 · 白外套角色特写",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/e5d09e9b6ef54e3dff2e57907fc312efbaca9463/ss_e5d09e9b6ef54e3dff2e57907fc312efbaca9463.1920x1080.jpg?t=1785807097",
           "白外套角色、商业街招牌、倾斜特写镜头。",
           "不把商标借景当真实设定。"),
    source("blue", "官方截图 · 蓝发角色的特写",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4147690/53754c639b2991385925564b70a469d37867f9a8/ss_53754c639b2991385925564b70a469d37867f9a8.1920x1080.jpg?t=1785807097",
           "蓝发选手在白天街景里切入近景。",
           "不据单幅图声称有相机模式。"),
]


GROUPS = [
    ("开局选人", "开局先看角色身份还是自己愿意用什么气质过关。", [
        ("主唱和玩家公主", "五个人选主角，你先选谁？",
         [("选乐队主唱", "r"), ("选玩家系公主", "a")], "store"),
        ("骑士和宅姐", "重开一轮，谁最像你想看的主角？",
         [("让骑士认真演到底", "r"), ("换宅家姐姐看她怎么应付", "s")], "store ach"),
        ("起始人物", "五个人都能用，你挑第一位看什么？",
         [("挑设定最对胃口的", "r"), ("挑一眼最认得出的造型", "a")], "store ach"),
    ]),
    ("推进对话", "对话可当作人物线索，亦可作为游戏节拍。", [
        ("绿色夹克的一伙", "绿夹克一行出来说话，你会？",
         [("把他们的话读完", "s"), ("认清来的人就按下一句", "pace_flexible")], "green"),
        ("街牌下的对白", "红拱门下那段对白，你怎么读？",
         [("扫一眼是谁在说话就继续", "pace_flexible"), ("听完再走，想知道她找谁", "s")], "gate"),
        ("开场的坏借口", "看到千金说太忙了，你多半会？",
         [("慢一点看小组长怎么说", "s"), ("看完借口就赶紧进正题", "pace_flexible")], "store"),
    ]),
    ("过完教学", "同一个教学目标之后可练反馈或回到喜剧主线。", [
        ("第一次清教程", "教程成就刚到手，你会？",
         [("接着去看第一段正篇", "q"), ("再试一遍刚学的操作", "t")], "ach"),
        ("角落的亮条", "第一次看到左下亮条，你怎么做？",
         [("先认熟它什么时候会亮", "f"), ("继续走剧情，碰上再看", "pace_flexible")], "day"),
        ("粉色画面闪过", "第一次见到粉色演出，你会？",
         [("这轮继续玩，想看看街后面", "w"), ("找机会再试，想看清变化", "t")], "rage"),
    ]),
    ("街区细节", "在普通关卡中选择停留观看或继续过关。", [
        ("105 圆楼", "刚到有 105 圆楼的路口，你先看？",
         [("看看四周都是什么店面", "w"), ("先读界面给的关卡要求", "q")], "day"),
        ("路口变暗", "走到夜里的斑马线，你更想看？",
         [("抬眼看看整条街的灯牌", "w"), ("盯着前方角色继续往下走", "pace_flexible")], "night"),
        ("售货机和店面", "对话完看到一排售货机，你会？",
         [("多看一眼旁边的招牌", "w"), ("直接往下推进任务", "q")], "green"),
    ]),
    ("故事中的取舍", "在具体情节后选择多留意故事或继续探索流程。", [
        ("房租明天到期", "同伴说拿钱是为了房租，你会？",
         [("多看两句他为什么答应", "s"), ("记住是谁，先接着过关", "q")], "store"),
        ("想当真贵族", "同伴开口说想当贵族，你会？",
         [("先留意他有多认真", "r"), ("把这句当笑点，往后玩", "pace_flexible")], "store"),
        ("最后一页没做", "发现她连最后一页都没交，你想？",
         [("看看同组的人怎么接这句话", "s"), ("赶着把当下这一段走完", "q")], "store"),
    ]),
    ("界面反馈", "决定看进度反馈还是继续关注人物与节奏。", [
        ("右下角剩余数字", "右下数字变少时，你会？",
         [("盯两眼，看这段还剩多少", "f"), ("顺着画面玩到下一幕", "pace_flexible")], "day"),
        ("路上遇到店员", "碰见能进商店的角色，你会？",
         [("打开商店看一眼", "navigation_information_review"), ("先把眼前剧情往下走", "q")], "shop store"),
        ("第一个教学成就", "教学打勾的时候，你会？",
         [("看看还有哪些成就没做", "c"), ("关掉提示去找尤娜", "q")], "ach"),
    ]),
    ("留意演出", "从三种本体默认演出中选择观看角度。", [
        ("金发人物的出场", "金发角色走到镜头前，你先看什么？",
         [("看她那身粉蓝搭配", "a"), ("看她见到旁人是什么表情", "r")], "pastel"),
        ("白外套的近景", "白外套角色突然入特写，你会？",
         [("先看他在画面里的姿态", "a"), ("继续玩，等他下一句对白", "s")], "white store"),
        ("蓝发的近镜头", "街口给蓝发角色一个近景，你盯哪儿？",
         [("看人物脸和衣服的配色", "a"), ("看镜头怎么从街景切过来", "i")], "blue"),
    ]),
    ("一轮之后", "决定再跑一个视角或补齐已经露出的成就。", [
        ("换人看同伴", "第一轮告一段落，再开你想？",
         [("换成刚才遇见的头目", "s"), ("继续用第一轮的熟面孔", "r")], "store ach"),
        ("选角成就", "有一个起始角色成就亮了，你会？",
         [("试试还没用过的人", "c"), ("先把当前这位的故事走完", "s")], "ach"),
        ("开头换视角", "再看赶作业的开头，你会？",
         [("换骑士，看事情像不像冒险剧", "i"), ("仍用原来的人，接着熟悉节奏", "t")], "store ach"),
    ]),
    ("角色反差回想", "从三种实际角色表现中回忆吸引点。", [
        ("未选的同伴成头目", "同伴变成关卡头目，哪点你记得牢？",
         [("选人时那张熟脸又出现", "r"), ("发现他另有打算那一下", "s")], "store ach"),
        ("房租和封爵", "房租与封爵这两种理由，哪个有意思？",
         [("房租这理由太像真的", "h"), ("封爵这事离谱得好笑", "i")], "store"),
        ("公主其实是玩家", "说起玩家系公主，你先想到？",
         [("公主和宅玩家放到同一个人身上", "i"), ("她在五个人里一下就认得出来", "a")], "store"),
    ]),
    ("小组作业喜剧", "回顾剧情如何把普通学生作业夸张演出来。", [
        ("已读不回", "千金已读不回，哪段最像你见过的小组作业？",
         [("人不回消息却在发照片", "o"), ("一到要交作业就说太忙", "s")], "store"),
        ("最后一页", "讲到最后一页幻灯片，哪点最逗你？",
         [("整个大场面只为了交作业", "i"), ("到最后还认认真真在分工", "r")], "store ach"),
        ("小组去商业街", "赶着交作业却跑大街，你印象深的是？",
         [("五个人被这点破事凑到一起", "o"), ("平常的街区忽然像大型舞台", "a")], "store night"),
    ]),
    ("城市视听回顾", "比较实际同一作品在街景和演出中的记忆点。", [
        ("白天招牌", "想起白天的路口，你先记得什么？",
         [("远处那座 105 圆楼", "w"), ("角色站在一堆招牌中间", "a")], "day"),
        ("夜里街牌", "红拱门那条夜街，什么留在脑子里？",
         [("一排灯照着路口的样子", "a"), ("在门下碰见的那次对白", "s")], "gate"),
        ("街上粉色特效", "那下粉色特效给你什么感觉？",
         [("光一下铺满街面，很夸张", "a"), ("界面一亮就知道有大演出", "f")], "rage"),
    ]),
    ("回头想再玩的理由", "分别以角色、剧情、城市表现回忆打开下一次的意愿。", [
        ("五人结局记录", "知道五人各有结局，什么让你想再开？",
         [("想把缺的几个结局补齐", "c"), ("最想看某一个人的下文", "s")], "ach"),
        ("敢接活的主角", "第一次决定由谁去找千金，为什么选他？",
         [("我想看这种人遇事会怎么说", "r"), ("这个人上场的姿态我最喜欢", "a")], "store white"),
        ("正篇从小组出发", "玩过开头后，什么让你接着玩？",
         [("想知道离谱的小组最后怎么交作业", "s"), ("想看看下一段街景做成什么样", "w")], "store day night"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'FREES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'FREE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读对本作角色选择、幽默剧情、界面反馈和呈现方式的偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="fugitivefreeridersteam", title="逃亡搭便车者", game_ids=["steam-4147690"],
    scope="Moka Sphere 与 SCON 的 Steam Windows 2026 年《逃亡搭便车者》单人本体。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "早期角色选择、教学、街区识别与对白供首周目玩家答题。",
        "仅用基础服装和本体剧情。成就原文用于核对人名、教程与独立结局。",
    ],
    modes=[dict(id='default', label="逃亡搭便车者 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
