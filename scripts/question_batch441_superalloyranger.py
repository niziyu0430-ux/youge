"""超合金游侠 Steam Windows 正式本体逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SUPERALLOYRANGER_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Neverland Entertainment Steam 简中本体",
           "https://store.steampowered.com/app/1944060/?l=schinese",
           "2022 年 9 月的简中 Windows 本体，双主角移动与芯片区别；坦瓦达、合金游侠号、机器人姐妹、零件风格、冰冻之海、沉没的城市及深渊矿洞。",
           "Steam App 1944060 本体，不含画集和续作"),
    source("NEWS", "合金蘑菇官方更新档案",
           "https://steamcommunity.com/app/1944060/allnews/",
           "9 月 15–20 日更新明确显示选项、窗口尺寸/自定义按键、序章配乐、零维都市、冲刺训练能量碎片、等离子风暴、传送带、隐藏路径提示和计时评价。",
           "Steam App 1944060 原版公开更新"),
    source("API", "Neverland 正式发售公告及更新原文",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1944060&count=30&maxlength=0&feeds=steam_community_announcements",
           "发售公告确认普通难度、三档难度、七个特别挑战，首周目完成才开放首领连战；配置补丁和 50 项额外成就分立。",
           "gid 4705721386246513998、5000716037491847443 等"),
    source("RUN", "原版 Steam 完整收集实玩",
           "https://www.youtube.com/watch?v=6G8dTvfaEwo",
           "同 App 的 100% 实况，关卡中的生命升级与遗失钥匙，钥匙可在据点打开小挑战；由 Steam 商店与原版玩家社区交叉确认。",
           "独立实玩，本体收集与挑战", "firsthand"),
    source("HUB", "Steam 同 App 玩家实玩社区",
           "https://steamcommunity.com/app/1944060/",
           "沉没城市可查碎片累计 99/100 与隐藏区域；在已有经验的首领连战中能够退出任务回到船上。",
           "Steam App 1944060 的 The Sunken City - 100% 等实玩讨论", "firsthand"),
]


GROUPS = [
    ("early", "为第一次玩决定设置或角色", [
        ("newprofile", "能选凯里和贰号了。你想先玩谁？",
         [("挑凯里，试试芯片换了效果怎么变", "b"), ("挑贰号，看看机器人动作好不好上手", "t")], "STORE"),
        ("firstdifficult", "第一次开，普通档少一些一碰即败的机关。你会选哪边？",
         [("用普通档，边推进边找东西", "c"), ("挑更难一档，想多练一练机关", "t")], "API"),
        ("window", "序章刚开，像素画面在小窗里看不清。你怎么做？",
         [("到显示选项切到全屏", "management_status_review"), ("留窗口，改成大一点的尺寸", "pace_flexible")], "NEWS"),
    ]),
    ("jump", "同样是横版机关，为下一次移动选个办法", [
        ("highroute", "要去上面一层，旁边有墙。你先试什么？",
         [("沿墙爬上去看看", "w"), ("试二段跳，找准够不够高", "t")], "STORE"),
        ("rushgap", "冲刺训练里看见能量碎片，这趟想先顾什么？",
         [("先试跳和冲刺接起来", "t"), ("放慢一点，把看见的碎片拾齐", "c")], "NEWS"),
        ("belt", "游戏里有段传送带。你怎么过？",
         [("先站一下，感受它往哪边推", "p"), ("跳过去试试，想少停一会儿", "i")], "NEWS"),
    ]),
    ("chip", "基于芯片和虚拟角色的差异做取舍", [
        ("changechip", "凯里刚拿到新属性芯片。下一关带哪枚？",
         [("带新芯片，看看画面效果", "i"), ("留用惯的芯片，先把关过了", "q")], "STORE"),
        ("no2choice", "贰号已有两枚能用的芯片，你怎么挑？",
         [("用动作已经练熟的那枚", "t"), ("换另一枚，看看贰号动作有什么变化", "f")], "STORE"),
        ("secondhero", "第一个角色玩顺了，下一次开游戏想用谁？",
         [("继续原来的角色，多试一个芯片组合", "b"), ("换另一个主角，从头看动作有何不同", "i")], "STORE"),
    ]),
    ("secrets", "在收集、找路和直接通关之间选择", [
        ("lastpiece", "沉没的城市打到 99/100，还缺一枚碎片。今晚还玩一回，你选什么？",
         [("再搜一遍这座城的死角", "c"), ("去没看完的关卡", "w")], "HUB"),
        ("suspiciouswall", "普通关里看到一块墙边和周围不太一样。你会？",
         [("走过去试试是否通向别的路", "w"), ("继续走目前这条通关线路", "q")], "STORE"),
        ("lostkey", "第一次捡到能开小挑战的钥匙。接下来怎么安排？",
         [("找机会回船上试那关", "i"), ("把正在走的主线收尾", "s")], "RUN"),
    ]),
    ("runs", "给一趟关卡设下特定的通关目标", [
        ("endresult", "过关后有用时评价，你下一局想试什么？",
         [("照刚走过的路线，把用时缩短", "k"), ("不急着冲时间，找没走过的岔路", "w")], "NEWS"),
        ("citynormal", "普通难度刚打过零维都市。接下来更想做什么？",
         [("再走一次，把卡过的地方练顺", "t"), ("继续看下一张地图是什么样", "w")], "NEWS"),
        ("bossrush", "首次通关后开了首领连战，你下一趟怎么花？",
         [("先进去跑一次，看能连过多少", "k"), ("先回普通关，找没捡到的收集品", "c")], "API"),
    ]),
    ("seelevel", "在坦瓦达不同的像素场地内安排注意力", [
        ("sea", "到冰冻之海，前面已经有路。你先怎么走？",
         [("沿通关路线试试这关走起来什么感觉", "t"), ("先拐到还没走过的一侧看看", "w")], "STORE"),
        ("sunken", "进沉没的城市，你先盯哪样？",
         [("沿路还没探过的角落", "w"), ("这一关碎片收了多少", "c")], "HUB"),
        ("mineshaft", "第一次进深渊矿洞，画面有不同高度的落脚点。你会？",
         [("直奔下一个能看清的平台", "q"), ("换个高度，看看是不是藏着小路", "w")], "STORE"),
    ]),
    ("options", "在正式 PC 设置中选最先熟悉的操作", [
        ("controllerchoice", "设置页里看到手柄确认和返回提示。接下来怎么做？",
         [("在菜单先熟悉两键的区别", "t"), ("直接开序章，在实际游玩里适应", "f")], "NEWS"),
        ("keyboardcustom", "键盘上冲刺键按着别扭。你想怎么处理？",
         [("换到手指够得着的位置", "management_status_review"), ("按原键位再练一关，适应后再决定", "t")], "NEWS"),
        ("hardness", "早期好几次都卡在同一处机关。下次开档你会怎么选？",
         [("开普通档，先把路线走明白", "p"), ("还选这档，把这段练到顺", "t")], "API"),
    ]),
    ("narrative", "给故事中的人物和小线索留时间", [
        ("planetfield", "合金游侠号被困在坦瓦达。看到这段后，你会先做什么？",
         [("读完凯里和蓝布斯接下来的对话", "s"), ("先进关看看被困的星球是什么样", "w")], "STORE"),
        ("sisterjoin", "贰号和叁号说想加入。你接下来更想看什么？",
         [("看看两姐妹跟队里的人怎么相处", "r"), ("等进入能操作的关卡，试试贰号", "i")], "STORE"),
        ("openingvibe", "序章配乐响起来了。你会怎么接着玩？",
         [("让这段音乐多响一会儿再走", "a"), ("跟着开场提示进第一段", "q")], "NEWS"),
    ]),
    ("rememberpeople", "回想人物选择和序章里记住的细节", [
        ("firstteam", "回想开头，哪一幕更先想起来？",
         [("贰号和叁号突然说要同行", "r"), ("游侠号被坦瓦达的防护困住", "s")], "STORE"),
        ("playerrhythm", "第一次在凯里和贰号之间选人，你更记得什么？",
         [("两人的像素动作一看就不一样", "a"), ("同一段平台用两个角色的手感不同", "f")], "STORE"),
        ("chipmemory", "头一回换属性芯片时，什么让你觉得值？",
         [("画面上出现了不一样的效果", "a"), ("发现还能用另一套搭配过关", "b")], "STORE"),
    ]),
    ("rememberplaces", "回顾给自己留下印象的地图", [
        ("minesmemory", "回想深渊矿洞，先想到什么？",
         [("矿洞往下延伸的画面", "a"), ("自己踩过的平台路线", "navigation_information_review")], "STORE"),
        ("seaimage", "冰冻之海给你留下什么印象？",
         [("冷色像素景物，和别处差得很远", "a"), ("跳过几段以后身体记住的节奏", "t")], "STORE"),
        ("fortressmemory", "看见机器要塞往星球深处钻，什么最能让你想起来？",
         [("那东西跟旁边人物一比特别大", "a"), ("想知道坦瓦达里面出了什么事", "s")], "STORE"),
    ]),
    ("remembergain", "回想每关收尾或者收集里的满足点", [
        ("recoverlife", "第一次发现藏着的生命升级，哪点更让你开心？",
         [("留意边角真的找到了东西", "c"), ("多一点生命，后边玩起来更从容", "g")], "RUN"),
        ("scorecompare", "回想一次通关评价明显变好，你最看重什么？",
         [("这次用时比上回短", "k"), ("自己知道哪些地方终于顺了", "f")], "NEWS"),
        ("keymemory", "钥匙在船上开出小挑战后，你更记住什么？",
         [("找钥匙时拐进了哪条小路", "w"), ("原来拿着它能开一关新东西", "q")], "RUN"),
    ]),
    ("rememberprogress", "回顾自己愿意再打一局的起因", [
        ("clearmemory", "第一次看到首领连战开了，你更期待什么？",
         [("看看自己能连续打几个", "k"), ("再看一眼平时某个首领的像素演出", "a")], "API"),
        ("learnjump", "最早练空中动作时，什么瞬间让你记住？",
         [("二段跳终于够到想去的位置", "t"), ("拐到之前没注意的另一条路", "w")], "STORE"),
        ("trainpellets", "回想冲刺训练，什么最容易让你想再来一趟？",
         [("这回把能量碎片收齐", "c"), ("把落点和冲刺接顺", "t")], "NEWS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SUPERALLOYRANGERS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SUPERALLOYRANGER_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅 Steam App 1944060 本体。付费画集和续作《超合金冲击》均不纳入；首领连战只面向原版已有通关体验的玩家，普通替换不要求解锁。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="superalloyrangersteam", title="超合金游侠", game_ids=["steam-1944060"],
    scope="合金蘑菇的 Windows 原生单人 2D 横版闯关本体，包括序章、关卡移动、属性芯片、收集和正式挑战。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "使用官方中文人物名称凯里、蓝布斯、拉莫斯、贰号和叁号；贰号是可选角色，叁号以剧情出现。",
        "场景取材于游戏内像素路线、菜单和角色表现。关卡评价以实际显示为准，不假设固定时间、结算门槛或收集品位置。",
    ],
    modes=[dict(id='default', label="超合金游侠 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
