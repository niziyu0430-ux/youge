"""雾隐战记 C.A.R.D.S. RPG Steam Windows 正式本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CARDSRPG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "ACQUIRE 官方 Steam 简中发行、Windows 本体与玩法",
           "https://store.steampowered.com/app/2539880/CARDS_RPG/?l=schinese",
           "官方简中标题和故事译名；通用迷雾地图、关卡各自出现牌、牌组共享或单独、手动存档和关卡选择、双语音轨。",
           "Steam Windows 本体功能；不含官方商店另卖的艺术、音轨和新单位。"),
    source("SITE", "ACQUIRE 本体官方英文站",
           "https://www.acquire.co.jp/cardsrpg/en.html",
           "薇尔·迪娜、赛斯·亚顿、克劳塞维茨佣兵团和法夫塔尼亚；正式本体 Steam 与地区发行日。",
           "剧情题只写奇幻生物和两人所知信息，不描述苦难或实用战术。"),
    source("UPDATE", "ACQUIRE 官方 Steam 本体版本 2.0",
           "https://steamcommunity.com/app/2539880/allnews/",
           "2.0 新增单角色小游戏、标题画面可选，可自由走格，每位初始牌组不同，回合有限，失利可留一张牌和一件装备。",
           "2025年5月公布的正式更新；英语语音修复亦见同页1月公告。"),
    source("FOG", "正式实机：飞翔之翼",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_082a742ed3a8c77dea60c97297d47b977ddab356.1920x1080.jpg?t=1758257381",
           "首关明确名为飞翔之翼，方格、人物像与两段短对话可见。底图局部雾霭。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("LIST", "正式实机：卡牌一览",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_da064ce039b503c5998e04629bf85163a4a55331.1920x1080.jpg?t=1758257381",
           "左侧人物栏，网格卡牌标费用并支持筛选，上限与当前张数有数字。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("TALK", "正式实机：两个人的对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_206e77b37abedeef8c3d9b1471757bd0d401f91a.1920x1080.jpg?t=1758257381",
           "薇尔和同伴立绘，顶栏有继续、快进、跳过对话。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("RUNE", "正式实机：紫色符文",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_ac6cdf7fafb801e9f0b608eeeb11e2d606b74227.1920x1080.jpg?t=1758257381",
           "这一局的游戏手牌、回合号及紫色魔法符文与人物演出。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("DRAGON", "正式实机：夕色下的龙",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_6caf1a024dfde25d005a5b9b966891fc062e89ba.1920x1080.jpg?t=1758257381",
           "夕色龙形、骑马角色，手牌有绿色恢复药与电子卡面说明。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("ICE", "正式实机：雪林里的卡牌场景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_925a927cd0fd5ee7340ec111361911be40d083c3.1920x1080.jpg?t=1758257381",
           "雪地、白桦、绿色头巾人物和牌面；回合数与手牌费用可查。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("REWARD", "正式实机：三张里至多选一张",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_339372aa65111d2e939b124841e68ab29675f7ce.1920x1080.jpg?t=1758257381",
           "奖励页三样卡、费用、词条与确定键，另有跳过。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("LEVEL", "正式实机：卡牌强化预览",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_b0003c90c18f16cb58106d4d0159e3cd3a363507.1920x1080.jpg?t=1758257381",
           "双列对照升前升后，功能有取消和确定。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
    source("CUT", "正式实机：丢弃卡牌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2539880/ss_fc307b74359179b643c8c0d3e252d8aeb0233924.1920x1080.jpg?t=1758257381",
           "丢弃前有牌面预览、取消和确定。",
           "ACQUIRE 发布在对应 Steam 产品的游戏画面。"),
]


GROUPS = [
    ("飞翔之翼开局", "比较先熟悉章节、跟上人物和查看界面的倾向。", [
        ("雾里开场", "《飞翔之翼》刚开场，你先把注意放在哪？",
         [("看看图上亮起来的格子和地形", "w"), ("先读屏幕左下角两人的几句话", "s")], "FOG STORE"),
        ("先看说明", "到首关的格子地图，你先想搞清楚哪件事？",
         [("先翻一下卡牌一览，看现有的牌", "navigation_information_review"), ("先动一格，看地图会露出什么", "w")], "FOG LIST STORE"),
        ("上限29张", "卡牌一览显示29/50，你现在想怎么整理？",
         [("看一遍有没有哪类牌堆得太多", "management_status_review"), ("先翻没用过的卡面，看有什么有趣", "b")], "LIST"),
    ]),
    ("先挑牌还是留空", "比较把奖励和牌组数量变为真实取舍。", [
        ("三选一也可空", "奖励是三张挑一张，也能跳过，你先考虑什么？",
         [("挑一张能和原来几张连起来的", "b"), ("跳过，这关先用现在这套", "y")], "REWARD STORE"),
        ("卡牌费用", "翻奖励时，一张效果熟悉，一张没用过，你更倾向哪张？",
         [("拿熟悉的，费用也好算", "t"), ("试用没见过的一张，看看怎么玩", "b")], "REWARD LIST"),
        ("调整弃牌", "「丢弃卡牌」已经弹出确认，你会做什么？",
         [("把一直没用上的那张删掉", "y"), ("先取消，再玩一轮看看那张有没用", "t")], "CUT"),
    ]),
    ("牌面变强", "对比明确养成、自发试验和面板信息。", [
        ("升级预览", "强化窗口把原牌和新牌并排，你先看什么？",
         [("看费用和说明变了哪里", "management_status_review"), ("留意进阶的牌框和画面", "a")], "LEVEL"),
        ("卡牌升级确认", "强化能按下确定了，你这次会怎么做？",
         [("确认为常用牌先升这一级", "g"), ("先取消，回列表看另一个候选", "b")], "LEVEL LIST"),
        ("对照人物牌组", "分别点开两位角色的牌组，你先比哪一块？",
         [("从同费用的牌里找区别", "p"), ("看看每人的卡面有没有自己的风格", "a")], "LIST STORE"),
    ]),
    ("牌组分不分", "观察简单统一、喜欢自定和留出减负的选择。", [
        ("正式版选法", "开正式版选牌组形式，你会怎么设？",
         [("给佣兵团用一套共享牌", "y"), ("每个角色各用一套牌", "b")], "STORE"),
        ("角色单独套牌", "手上有人物独立牌组，你先做什么？",
         [("给最熟的那位先配好", "g"), ("轮流看两人的初始牌，再想怎么搭", "p")], "LIST STORE"),
        ("某关的卡", "刚到一张会出现不同卡的新关，你怎么用新牌？",
         [("沿用熟手的思路挑一张", "t"), ("从新出现的卡里挑一张试法", "b")], "STORE REWARD"),
    ]),
    ("今晚还有几分钟", "比较不同形式的续玩、重试和保存。", [
        ("存不存进度", "卡牌关打到一半，今天时间又不多，你怎么处理？",
         [("手动留个存档，下次从这里续", "game_recording"), ("这次停在这，下次直接重试整关", "t")], "STORE"),
        ("开始重试", "要回头重打已经进去的一关，你会先做什么？",
         [("沿用上次的选牌思路再练一遍", "t"), ("换几张以前没留过的牌", "b")], "STORE REWARD"),
        ("主菜单小游戏", "只想玩一小段时，2.0主菜单你点哪里？",
         [("走一回「小游戏」，选一个角色", "i"), ("选择关卡，回到一段熟悉的主线", "s")], "STORE UPDATE"),
    ]),
    ("跟着人物走", "比较愿意停下来理解人物还是赶到下一体验。", [
        ("迷雾里的小对白", "《飞翔之翼》有一段地图对白，你会怎样读？",
         [("停一下读全两个人的话", "s"), ("读到下一步去哪，就继续操作", "q")], "FOG TALK"),
        ("团长开口", "薇尔在对话框里开口了，你怎么继续？",
         [("等读完两个人的反应才点继续", "r"), ("用快进走到下一段", "pace_flexible")], "TALK SITE"),
        ("语音设置", "第一次进语音设置，你这盘怎么选？",
         [("换日语，听听团长的语气", "r"), ("换英语，看看城市和人名听起来怎样", "a")], "STORE UPDATE"),
    ]),
    ("关从哪回去", "比较目标、收藏、重看故事和再试机制。", [
        ("看见可重玩", "第一次能重选关卡，你更想回哪里？",
         [("回《飞翔之翼》，仔细看开场几个人", "r"), ("重玩续到的关，试手头另一种构筑", "b")], "FOG STORE"),
        ("小游戏重开保留", "小游戏失利后保留一张牌，你会留哪种？",
         [("留带着自己过了最多轮的", "t"), ("留效果特殊、没试够的那张", "b")], "UPDATE"),
        ("首关看图", "一场结束后回到迷雾地图，先注意哪里？",
         [("看新揭开的格子里有什么", "w"), ("先瞄一眼资源或装备栏", "management_status_review")], "STORE FOG"),
    ]),
    ("愿不愿停下来", "比较当时体验更关心哪个游戏反馈。", [
        ("回合数字", "卡牌界面顶端是回合数，底下是费用，你先看哪里？",
         [("先看剩几回合，再安排这段时间", "management_status_review"), ("先点一张牌看说明，再想怎么用", "b")], "FOG RUNE DRAGON"),
        ("绿色药牌", "抽到绿色恢复药牌，你会先做什么？",
         [("把说明看完，决定要不要用", "management_status_review"), ("先看看手上其余牌的费用再决定", "y")], "DRAGON"),
        ("不起眼的牌", "奖励里有张插图喜欢但效果没见过的，你怎么处理？",
         [("选下来，下一次见到就试一试", "i"), ("跳过，继续用一路练顺的卡", "t")], "REWARD LIST"),
    ]),
    ("迷雾印象", "区分关卡景色和故事吸引的注意。", [
        ("初识薇尔", "想起薇尔第一次亮相，你脑中更清楚的是什么？",
         [("她跟队员交谈时的语气", "r"), ("人物站在迷雾地图上的画面", "a")], "FOG TALK SITE"),
        ("白桦雪林", "回想雪林里的卡牌场面，先想到哪一处？",
         [("白桦和深色人物凑在一起", "a"), ("盖在画面下方那排卡牌的玩法", "b")], "ICE"),
        ("龙和黄昏", "夕色里出现龙时，你回想得最清楚的是什么？",
         [("龙的剪影和天色", "a"), ("已经打了几回合，牌费还够不够", "management_status_review")], "DRAGON"),
    ]),
    ("懂得那天", "比较一段玩法真正掌握时的感受。", [
        ("第一次牌有变化", "加强第一张卡后，最让你觉得玩明白了的是什么？",
         [("升过以后效果看得出来", "g"), ("知道下一张该不该继续升", "p")], "LEVEL STORE"),
        ("共享牌之后", "用过共享牌组，说得出哪一点让你想继续用吗？",
         [("切角色时不用重新认一套牌", "y"), ("可以一直打磨同一批熟悉的牌", "g")], "STORE LIST"),
        ("第一次小游戏带回来", "玩过2.0小游戏后，哪一点你更愿意再体验？",
         [("下轮还能带回一张自己挑的牌", "g"), ("回合有限，还是能试一条不同的格子路", "w")], "UPDATE"),
    ]),
    ("人物和图案", "观察角色动机、虚构剧情和手绘细节的回忆。", [
        ("赛斯的消息", "想起赛斯查到嵌合体那段，最早想到的是什么？",
         [("团长听完是什么反应", "r"), ("这条线把队伍带去法夫塔尼亚", "s")], "SITE STORE"),
        ("一段章节对白", "想起读完两位同伴的对白，你重温时最想找什么？",
         [("那一段里他们各自相信什么", "r"), ("人物立绘、背景和颜色拼到一起的画面", "a")], "TALK SITE"),
        ("卡画熟面孔", "回想最常见的几张牌，哪个细节更容易记住？",
         [("几张卡画在一起时的配色", "a"), ("什么费用的牌刚好接上了下一张", "b")], "LIST REWARD"),
    ]),
    ("想再开一局", "比较把新路线、作品剧情和整体验证带回下一次。", [
        ("重返首章", "重开《飞翔之翼》吸引你的是什么？",
         [("再试一套与之前全不一样的选牌", "b"), ("再看一次角色从雾里露面的感觉", "a")], "FOG LIST STORE"),
        ("迷雾再往前", "几关玩完后，为什么想接着开下一关？",
         [("想弄清薇尔和同伴接下来遇到了什么", "s"), ("新关里可能有从没用过的牌", "c")], "STORE SITE"),
        ("一路收集", "回看打过的几关，最想再做一次的是？",
         [("去翻以前没拿到的卡片", "c"), ("挑几张已认识的牌重新组合", "b")], "STORE LIST REWARD"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CARDSRPGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CARDSRPG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录你在雾隐战记中更在意的牌组、人物和关卡体验。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="cardsrpgmistybattlefieldsteam", title="雾隐战记 C.A.R.D.S. RPG", game_ids=["steam-2539880"],
    scope="ACQUIRE Steam Windows 正式本体，覆盖早期关卡、牌组、配音、重玩和已发布的2.0小游戏。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文主名雾隐战记 C.A.R.D.S. RPG；英语 C.A.R.D.S. RPG: The Misty Battlefield，Steam 发行日期页面为 2024-05-22，ACQUIRE 官网以当地时间写 2024-05-23。",
        "正式版本拥有共享/个人牌组选项、手动保存、重试及自由回访已可玩的关，不继承 Demo 存档；不需要主机版、额外角色、配套设备或DLC。",
        "2.0 主菜单的小游戏只用于对应版本已玩过的可替换题；日英文语音均由开发者列出。",
    ],
    modes=[dict(id='default', label="雾隐战记 C.A.R.D.S. RPG · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
