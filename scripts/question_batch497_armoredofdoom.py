"""末日装甲 Steam 历史本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ARDOOM_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《末日装甲》Windows 历史本体简中页",
           "https://store.steampowered.com/app/2902000/Armored_of_Doom/?l=schinese",
           "Future Studio，正式旧本体，窗口里有轻、中、重等游戏类别、乘员、局内属性成长、单人报名与组队报名。",
           "产品说明为已停运时期的历史资料；单人报名不等同离线。"),
    source("END", "Future Studio 正式下架、停服公告",
           "https://steamcommunity.com/app/2902000/allnews/",
           "2026-03-01 00:00（UTC+8）下架和关闭服务器，所有线上停止且下载过也不能进入。",
           "状态凭据；不以早期错列 2 月 29 日的转述为准。"),
    source("PATCH", "Future Studio 历史实装更新公告",
           "https://steamcommunity.com/app/2902000/allnews/?l=italian",
           "2025 年 9 月更换大厅显示自有车辆、乘员养成语音、活动中心、赛前准备和红蓝视觉；更早更新有旗帜模式统计、MVP 演出及新人 CGI。",
           "只问当时已展示和看过的 UI、声音、统计与画面。"),
    source("FIELD", "官方历史截图：绿地与紫色特效",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2902000/576b4be99f53dadb7ee9f4c1e8d62294993facb4/ss_576b4be99f53dadb7ee9f4c1e8d62294993facb4.1920x1080.jpg?t=1765181904",
           "草地道路、草垛与树、圆形小地图、画面左上状态、下方图标和紫色虚构效果。",
           "历史 Windows 版官方实机，采用环境与界面，不涉及载具现实用法。"),
    source("BRIDGE", "官方历史截图：长草与钢架桥",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2902000/1ad4a890108888e7ed433e43ca57894b3e7a3c6d/ss_1ad4a890108888e7ed433e43ca57894b3e7a3c6d.1920x1080.jpg?t=1765181904",
           "远处钢架桥、斜停车辆、植物和旧城市构筑物。",
           "历史 Windows 版官方实机，采用环境与界面，不涉及载具现实用法。"),
    source("WATER", "官方历史截图：浅水与彩色提示",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2902000/c393d1fcb85086f06c3d233046208e6c0c8e838a/ss_c393d1fcb85086f06c3d233046208e6c0c8e838a.1920x1080.jpg?t=1765181904",
           "浅水映天、植被、圆形小地图、底下图标和环形光效。",
           "历史 Windows 版官方实机，采用环境与界面，不涉及载具现实用法。"),
    source("RUINS", "官方历史截图：近处草地与远处建筑",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2902000/ef22f28a54ff6a0194eb6cf048f59a0a7599c181/ss_ef22f28a54ff6a0194eb6cf048f59a0a7599c181.1920x1080.jpg?t=1765181904",
           "低绿地、残缺城市楼层、蓝天和灰色地面。",
           "历史 Windows 版官方实机，采用环境与界面，不涉及载具现实用法。"),
    source("VIS", "Steam 社区历史资料：末日装甲",
           "https://steamcommunity.com/app/2902000/screenshots/",
           "同一产品历史 Windows 社区存档，时间范围和原生 Steam client 交叉核对。",
           "题以官方截图和公告的明确内容为主。"),
]


GROUPS = [
    ("以前怎么进一局", "在过去窗口里选择单人报名、组队或看已拥有藏品", [
        ("谁一起玩", "当时进匹配页，你更愿意怎么开这局？",
         [("自己排，省去等人的时间", "pace_flexible"), ("先等朋友，想一起开一把", "o")], "PC"),
        ("大厅摆着自己的车", "那时大厅显示了自己的车，你先做什么？",
         [("看看模型的样子", "a"), ("打开赛前准备页", "q")], "PATCH"),
        ("最初过场", "当时头一次看到新人过场，你会？",
         [("看看这场景怎么交代世界", "s"), ("更想早点回到可选界面", "pace_flexible")], "PATCH PC"),
    ]),
    ("类别窗口", "用虚构类别资料或偏好挑选时的取舍", [
        ("轻和重", "当时轻坦、重坦的游戏图标都亮着，你先看？",
         [("翻一翻这两类在面板上的区别", "navigation_information_review"), ("先点开外形对眼的那辆", "a")], "PC"),
        ("熟悉的中型与新类", "那时你选类别，会挑已玩熟的还是换一种？",
         [("继续选熟悉的中型车", "t"), ("换一类想试了很久的", "i")], "PC"),
        ("回大厅换一下", "当年玩完一局回大厅，你会打开哪页？",
         [("看看自己还有哪些虚拟车可选", "c"), ("接着用当前的车，回准备页", "q")], "PC PATCH"),
    ]),
    ("赛前准备", "三种历史赛前决定接下来做什么", [
        ("大厅的车牌", "当年往比赛入口走，看到的是自己那辆车。",
         [("停一会儿看模型和标记", "a"), ("直接看下局准备还剩哪些", "q")], "PATCH"),
        ("乘员界面", "当时在乘员页里，你先翻什么？",
         [("去找那位最有记忆点的成员", "r"), ("看看谁和自己的游戏配置搭", "b")], "PC PATCH"),
        ("刚听见新配音", "旧版更新后听到某乘员的新语音，你会？",
         [("停一下听完他这一句", "r"), ("先把赛前页上的东西点齐", "q")], "PATCH"),
    ]),
    ("城景先认哪儿", "由旧景而非方法引出真实注意力", [
        ("钢架桥", "过去看见远处钢架桥和长草，你先看？",
         [("拿桥当能认得出的地标", "w"), ("留意钢架和光影怎么画", "a")], "BRIDGE"),
        ("绿地边", "老对局里走到绿地附近，你最注意什么？",
         [("草地到树影之间的颜色", "a"), ("右上地图记的方位", "navigation_information_review")], "FIELD"),
        ("水面倒影", "以前在浅水画面里，你更愿意看什么？",
         [("水里的倒影和对岸", "a"), ("看看画面里有哪些认路标识", "w")], "WATER"),
    ]),
    ("当时的赛况显示", "只写模式 UI、成绩栏和色块，不涉及战术", [
        ("旗帜页颜色", "若玩过旧版旗帜模式，你先留意哪边？",
         [("看红蓝两队的美术区别", "a"), ("看看统计里有哪几项", "game_recording")], "PATCH"),
        ("圆形小地图", "当时打开草地局地图，你会？",
         [("先把屏幕上下的图标认一遍", "navigation_information_review"), ("先看清场景里最明显的地方", "w")], "FIELD"),
        ("局内圆环", "那次水边画面出现一圈彩色光效，你会？",
         [("看看亮光和水面怎么叠在一起", "a"), ("留意下方有哪个提示跟着变", "feedback_engine")], "WATER"),
    ]),
    ("游戏内成长", "注意旧本体局内属性和局外养成界面可选分支", [
        ("局内资源够了", "在旧局里能加一项属性，你通常？",
         [("先加这几局一直在养的那项", "g"), ("这局换个属性试试", "i")], "PC"),
        ("配件列表", "曾经解锁一个虚拟配件，你会？",
         [("先打开它的配置说明", "b"), ("继续往下看还可收集什么", "c")], "PC PATCH"),
        ("界面带来的反馈", "当年配置或属性有新变化，你怎么确认？",
         [("对一眼下方图标有没变", "feedback_engine"), ("下一局再感受和原来哪里不同", "t")], "PC FIELD"),
    ]),
    ("活动中心和结算", "围绕赛制反馈、任务面板和自选休息", [
        ("活动中心一页", "旧版活动中心把活动放到一起，你先看？",
         [("看看哪项是自己计划做的", "q"), ("看看有哪些玩法没试过", "c")], "PATCH"),
        ("旗帜统计", "若开过旗帜结算页，你先注意？",
         [("翻一眼模式独有的统计项", "game_recording"), ("收起结算，再看下次模式入口", "pace_flexible")], "PATCH PC"),
        ("MVP一段动效", "过去看见结算放出 MVP 演出，你会？",
         [("看看这一场的表现记录", "game_recording"), ("多看两眼游戏做的庆祝动作", "a")], "PATCH"),
    ]),
    ("是否还想继续当时那局", "不同真实入口提供普通题和组队替换", [
        ("旧场准备", "那时刚走过楼房和草地相接的地方，你先想到？",
         [("看看远处楼房长什么样", "w"), ("先把这一局游戏提示看清", "q")], "RUINS PC"),
        ("熟人说再来", "当时组完一局，朋友想再排，你通常？",
         [("跟朋友一起再玩一把", "o"), ("先回大厅整理自有车辆", "y")], "PC PATCH"),
        ("换模式前", "旧版模式菜单能直接翻，你更想怎么选？",
         [("沿用自己熟悉的报名方式", "t"), ("先看看还有哪种入口没试", "i")], "PC"),
    ]),
    ("回想那座地图", "从钢桥、草地、浅水等真实场景理解印象", [
        ("钢桥坡下", "回想钢架桥那张画面，你先想起哪样？",
         [("桥架在树影里的轮廓", "a"), ("过去从那里认清自己在哪", "w")], "BRIDGE"),
        ("紫光的草地", "过去在草地上看过紫色光时，最鲜明的是？",
         [("颜色和深绿草地的反差", "a"), ("那轮底下很快亮起的图标", "feedback_engine")], "FIELD"),
        ("水里天光", "想起老对局的浅水地面，你更记得？",
         [("天光倒映在地上的感觉", "h"), ("圆形小图上认出的几个位置", "navigation_information_review")], "WATER"),
    ]),
    ("回想显示和声音", "从 UI 的旧记忆挑引人记住的部分", [
        ("曾经的大厅", "想起曾在大厅看到自己的车，你最喜欢？",
         [("车辆展示的灯和轮廓", "a"), ("名下多了一项能随时切看", "c")], "PATCH"),
        ("乘员声音", "若听过后来的乘员语音，你更记得？",
         [("某个人的说话方式", "r"), ("配音让大厅热闹了一点", "h")], "PATCH"),
        ("绿地圆图", "当年那张草地局右上的圆形地图，有意思的是？",
         [("图形一眼就知道是这作", "a"), ("我慢慢学会把它和场景对上", "p")], "FIELD"),
    ]),
    ("回想一轮结果", "按实际经历回望统计、好友和进度", [
        ("那次结算", "回忆以前一次结算，你对哪件事记得更牢？",
         [("数字上比前几局更顺一点", "k"), ("结算时有一段挺鲜明的动效", "a")], "PATCH"),
        ("当年一起排过", "如果以前和朋友组过队，更怀念哪样？",
         [("在准备界面等到同伴进来", "o"), ("在同一张图认出过去的地方", "w")], "PC"),
        ("一项养成终于够", "以前局外能看养成，你最有感觉的是？",
         [("看到某项进度真的往前了", "g"), ("打开了一个没体验的配置选项", "i")], "PC"),
    ]),
    ("回想回来玩的理由", "将个人偏好落到旧游戏的真实看点", [
        ("准备与旧场", "回看那时从大厅进场，你最愿意讲哪段？",
         [("自有车辆出现在大厅时", "c"), ("看见场景从地图切到大片草地", "a")], "PATCH FIELD"),
        ("试过哪些旧车类", "回想你点过的几个类别，最满意哪样？",
         [("找到一个适合长久玩的", "g"), ("不同类别都上手试过", "i")], "PC"),
        ("看得顺的旧模式", "想起当时常进的模式，你喜欢哪种感觉？",
         [("赛前准备变成了熟练的一套", "t"), ("旧地图总有不同角落想看", "w")], "PC PATCH"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ARDOOMS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ARDOOM_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题只描述这款已停运游戏的体验偏好，不问现实载具技术、战术和伤害。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="armoredofdoomsteam", title="末日装甲", game_ids=["steam-2902000"],
    scope="2024-09-20 到 2026-03-01 之间的 Steam Windows 正式运营本体，按过去的车库、乘员、组局界面、环境和成绩显示作答",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Future Studio 原生 Windows 正式发行 2024-09-20，Steam 简中《末日装甲》，英文 Armored of Doom。",
        "运营官方英文公告 1823191198599703 明确 2026-03-01 00:00（UTC+8）停售、停服，无法继续进入。所有情境作历史内容。",
        "不限是否和好友组局或玩过旗帜模式；特殊模式均有较早的截图或车库经历替换。只涉及美术、模式页、反馈及虚构配置界面，不建立现实装备效用对比。",
    ],
    modes=[dict(id='default', label="末日装甲 · Steam Windows 历史体验", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
