"""东方 New World Steam Windows 正式本体逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TOUHOUNEWWORLD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "XSEED Games Steam 简中正式本体",
           "https://store.steampowered.com/app/2150660/?l=schinese",
           "2023 年 7 月发布的简中 Windows 单人版；堇子来到幻想乡、灵梦和魔理沙调查；完美防御慢动作、常用技能成长及随机属性装备。",
           "Steam App 2150660"),
    source("XSEED", "XSEED 官方玩法",
           "https://www.touhou-newworld.com/gameplay.html",
           "Steam 平台在列；三维关卡的冲刺与跳跃、技能升级、强化石、重锻、找人和人偶模拟战委托。",
           "与 Steam 本体共通，不引用按键"),
    source("START", "Marvelous 官方中文手册：开始游戏",
           "https://www.marv.jp/onlinemnl/toho/tc/ps5/04/",
           "开新游戏时在灵梦和魔理沙中选一位，剧情随人物不同；各有游戏进度和继续入口。",
           "只用本体共同的选角方式，与 Steam 官方角色说明交叉核对"),
    source("MAP", "Marvelous 官方中文手册：任务",
           "https://www.marv.jp/onlinemnl/toho/tc/ps5/06/",
           "世界地图区分主线和支线，支线可重打；已经完成的主线关卡不能重新进入；关内有岔路、机关及宝箱。",
           "Steam 本体共同任务流程"),
    source("UI", "Marvelous 官方中文手册：画面",
           "https://www.marv.jp/onlinemnl/toho/tc/ps5/05/",
           "任务目标、地图、灰色冷却中的技能和精力、连击数，主菜单有装备、技能、教学和音效。",
           "只用 Steam 本体共同面板，不引用主机按键"),
    source("LEVEL", "Marvelous 官方中文手册：成长",
           "https://www.marv.jp/onlinemnl/toho/tc/ps5/08/",
           "技能靠实际使用获得经验，符卡靠指定支线升级；技能页显示冷却时间与范围，装备页显示角色经验；冷却缩短和完美防御持续均为装备属性。",
           "Steam 本体共同成长系统"),
    source("SHOP", "Marvelous 官方中文手册：杂货店",
           "https://www.marv.jp/onlinemnl/toho/tc/ps5/10/",
           "荷取收购和出售，离店前可回购；强化机通过强化石增强数值和恢复次数，小伞铁匠铺可预览词条范围并重锻。",
           "Steam 本体共同商店流程"),
    source("PATCH", "XSEED Steam 2024 年 7 月 10 日更新",
           "https://steamcommunity.com/games/2150660/announcements/detail/4253168598907697177",
           "Windows PC BuildID 14822855：难度选项在新开剧情和暂停菜单，原启动图形界面位置移除，DLC 另列。",
           "Steam 官方公告"),
]


GROUPS = [
    ("lead", "在两位主角与各自故事之间选择", [
        ("startchoice", "从头开一份存档，想先跟谁查结界？",
         [("选灵梦，跟着神社这一边查", "r"), ("选魔理沙，跟着她去看外界", "w")], "START"),
        ("restartstory", "灵梦那份已经玩了一阵。今晚接着查，还是开魔理沙的故事？",
         [("接着看灵梦已经追到的线索", "s"), ("另开魔理沙，看同一场异变有什么不同", "r")], "START"),
        ("newcomer", "堇子跟着来到幻想乡了。你最想先弄清什么？",
         [("她为什么一直向往幻想乡", "r"), ("她过来后，结界到底出了什么事", "s")], "STEAM"),
    ]),
    ("questfork", "在主线、居民委托和老关卡之间选下一站", [
        ("askdoll", "地图上有主线，也有人偶模拟战的委托。先去哪？",
         [("先办委托，试试模拟战", "t"), ("推主线，接着查结界", "s")], "XSEED"),
        ("redoerrand", "做过的支线还能再玩。今晚只打一关，你怎么挑？",
         [("重打旧支线，看看少了什么东西", "c"), ("走向地图上还没接过的任务", "w")], "MAP"),
        ("searchperson", "地图开了找人的委托。你会怎么排？",
         [("先答应居民，帮忙找人", "r"), ("先接能开新地点的主线", "q")], "XSEED"),
    ]),
    ("stagego", "在一次关卡里照自己喜欢的方式走", [
        ("mainchest", "主线关打完就回不来了。已看见出口，你还会做什么？",
         [("绕去没走过的角落找宝箱", "c"), ("现在就走出口，接着看剧情", "s")], "MAP"),
        ("minimapcorner", "进了城镇关卡，两条路一时间分不清。你先做什么？",
         [("对照小地图和当前目的", "navigation_information_review"), ("挑一条没踩过的路往里走", "w")], "UI"),
        ("ledge", "普通关里有一段窄路，弹幕在地面扫过来。你想用哪种动作试过去？",
         [("试一小步跳开，看看落点", "t"), ("冲到旁边开阔点的地方", "i")], "XSEED"),
    ]),
    ("skillchoice", "决定怎样搭配和培养技能", [
        ("widefast", "技能栏两招都能用，一招范围宽、一招冷却短。空位留给谁？",
         [("范围宽的，想多试试覆盖", "b"), ("冷却短的，用起来更连贯", "t")], "LEVEL"),
        ("skilllearn", "升级刚开了一个技能。下一关怎么选？",
         [("给新招一个位置，进关试手感", "i"), ("继续用练过的技能，把等级升上去", "g")], "XSEED"),
        ("spellcondition", "两条支线都能接，其中一条能提升符卡。你先走哪条？",
         [("优先做能升符卡的", "g"), ("先选居民请求听起来有意思的", "r")], "LEVEL"),
    ]),
    ("equipchoice", "在装备栏和强化机之间分配投入", [
        ("healthstone", "强化石只够选一项。这次先加什么？",
         [("加生命，失误了也能接着玩", "g"), ("加攻击，缩短每间房的时间", "t")], "XSEED"),
        ("equipcooldown", "两件饰品，一个缩冷却、一个延长完美防御后的慢动作。先戴哪个？",
         [("戴缩短冷却的，多用几轮技能", "b"), ("戴延长慢动作的，想多练防御", "t")], "LEVEL"),
        ("greyheal", "生命掉了，恢复精力还灰着。你先做什么？",
         [("留意精力标记，转好就补", "management_status_review"), ("先把注意力放回场地，换个位置", "pace_flexible")], "UI"),
    ]),
    ("shophour", "对店里的资源做一个具体决定", [
        ("kogasa", "到了小伞的铁匠铺，手里这件装备还能用。你会怎么处理？",
         [("先看词条能变到什么范围", "p"), ("照用旧装备，留钱给下一次", "pace_flexible")], "SHOP"),
        ("nitoriback", "刚在荷取那里卖掉一件饰品，还没离店。你怎么决定？",
         [("先把它买回来，想试另一套搭配", "b"), ("就留在店里，背包腾出位置", "y")], "SHOP"),
        ("bagfresh", "刚打完早期一关，包里多了一件防具。接下来做什么？",
         [("开装备页把两件防具对一下", "b"), ("先往下玩，回地图再花时间挑", "q")], "UI"),
    ]),
    ("gamepace", "给目前难度或连击目标定自己的节奏", [
        ("pausedifficulty", "一关试了几次，暂停里能改难度。你怎么接着玩？",
         [("降一点，先把这段故事看下去", "s"), ("用现在的难度多练一轮", "t")], "PATCH"),
        ("tutorialagain", "系统页还能看教学。第一次想练防御时怎么办？",
         [("翻教学，确认什么时候会出慢动作", "p"), ("关掉菜单，找熟悉的普通关多试几次", "t")], "UI"),
        ("combo", "连击数正在跳，你已经接近自己刚才的纪录。接下来呢？",
         [("试着接起来，留一个更长的连击", "k"), ("照常走任务，先不管数字", "q")], "UI"),
    ]),
    ("motivation", "用下一次游玩去体验喜欢的玩法", [
        ("healsstone", "荷取旁的强化机够升一次。你怎么用？",
         [("给恢复次数留预算", "g"), ("点上自己最常用玩法需要的能力", "b")], "SHOP"),
        ("recast", "符卡变灰了，这间还没打完。你更想做什么？",
         [("用普通技能继续走完这一段", "t"), ("先走一走，等它亮起来再看看", "pace_flexible")], "UI"),
        ("dollplace", "人偶模拟战出现在委托里，你第一次接时更想先弄懂什么？",
         [("对面人偶动起来是什么样", "f"), ("这件事是谁来找我帮忙", "r")], "XSEED"),
    ]),
    ("rememberoutside", "回想情节中让自己挂念的部分", [
        ("outsidememory", "游戏开头来到外界。你更记得什么？",
         [("幻想乡和陌生外界的反差", "w"), ("两位主角头一回遇见堇子", "r")], "STEAM"),
        ("memorysecret", "听到堇子可能牵连两个世界后，你最惦记什么？",
         [("想知道两边怎么恢复平衡", "s"), ("惦记堇子之后能不能留下", "r")], "STEAM"),
        ("rememberstart", "想起第一次选主角，你更记得什么？",
         [("自己本来就喜欢的那位角色", "r"), ("选人会影响看到哪段故事", "s")], "START"),
    ]),
    ("remembergear", "回想养成中的进步最有感的时刻", [
        ("skillupmemory", "用惯的技能升一级时，你最开心的是什么？",
         [("用得久了，已经熟到顺手", "t"), ("这条成长终于看见了变化", "g")], "LEVEL"),
        ("reinforcememory", "回想第一次用强化石，你记住的是什么？",
         [("做支线拿到它的过程", "q"), ("换成了自己特别想加的能力", "b")], "XSEED"),
        ("forgememory", "回想一次铁匠铺重锻，哪幕更清楚？",
         [("终于出现了能配原装备的词条", "b"), ("小伞站在铺子里忙活的样子", "r")], "SHOP"),
    ]),
    ("rememberstages", "回顾关卡哪里最容易回想起来", [
        ("hiddenchest", "记得哪类主线宝箱？",
         [("离开前多拐一条路才找到的", "w"), ("开了以后刚好掉出想要的装备", "c")], "MAP"),
        ("mapplaces", "打开幻想乡的世界地图，你最喜欢看到什么？",
         [("又多了一个没去过的地点", "w"), ("做完的居民委托留在地图上", "q")], "UI"),
        ("mockdolls", "想起一件完成的居民委托，你更想再玩哪一类？",
         [("去没走过的地方找人", "w"), ("回去试一局人偶模拟战", "i")], "XSEED"),
    ]),
    ("rememberfeedback", "回想本体的界面和动作给过的反馈", [
        ("guardfreeze", "第一次触发完美防御后的慢动作，什么让你更有感觉？",
         [("画面突然慢下来的样子", "a"), ("自己终于对上时机", "f")], "STEAM"),
        ("slotmemory", "想起第一次给符卡腾好位置，你最记得什么？",
         [("把这个位置留给最喜欢的效果", "b"), ("在关卡里头一回按出来的画面", "a")], "UI"),
        ("lastroom", "走出一段弹幕多的普通关，你记住了什么？",
         [("自己把几次跳跃接顺了", "t"), ("画面被弹幕和符卡铺满的一刻", "a")], "XSEED"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TOUHOUNEWWORLDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TOUHOUNEWWORLD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅 Steam App 2150660，不把《梦幻轮回的变奏曲》的可玩角色写进本体。跨平台手册只用 PC 本体共同系统，不使用主机按键。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="touhounewworldsteam", title="东方 New World", game_ids=["steam-2150660"],
    scope="Ankake Spa 的弹幕动作 RPG。Steam 正式简中本体、两位可选主角、主支线与已发布本体更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "保留开场、第一次打开地图、普通关菜单与关卡替换，覆盖只玩过一位主角的人。",
        "本体堇子是剧情人物；困难设置采用 2024 年 7 月起的剧情开始与暂停位置。",
    ],
    modes=[dict(id='default', label="东方 New World · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
