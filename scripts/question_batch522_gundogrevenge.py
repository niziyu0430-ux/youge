"""枪X狗X复仇的 Steam Windows 正式本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'GDRV_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · 正式本体",
           "https://store.steampowered.com/app/4271690/GUNDOGREVENGE/?l=schinese",
           "维森与爱犬的故事、横版平台、关卡自动生成、反复练习、狗狗保护原则和线上榜。",
           "正式 Windows 本体，排除独立试玩。没有实时在线承诺。"),
    source("accessible", "Steam 英文店铺 · 本体可及性",
           "https://store.steampowered.com/app/4271690/GUNDOGREVENGE/?l=english",
           "首发后标注自定义音量、键盘、Xbox 手柄、显示舒适选项及可调难度。",
           "不推断具体菜单结构，未认证的设备不讨论。"),
    source("patch", "开发者正式补丁 1.0b",
           "https://steamcommunity.com/games/4271690/announcements/detail/1828441623105896",
           "正式修正分数结算面板和窗口模式居中，宣布默认启用垂直同步。",
           "仅问已上市版本和确定的界面。"),
    source("ach", "官方成就 · 第 1–5 章和故事模式",
           "https://steamcommunity.com/achievements/4271690",
           "第 1–5 章、故事第二章未伤害狗、故事连段数字、章节的 200% 难度、分章全球榜成就。",
           "不讨论高难操作和任何现实技巧。"),
    source("video", "Steam 正式发售视频 Gameplay OUT NOW",
           "https://store.steampowered.com/app/4271690/GUNDOGREVENGE/",
           "约 6 秒打字式独白；12–18 秒两章的 TIME、SCORE、BPM 和右侧长条；约 30–42 秒紫色四章的桥、竖梯和 COMBO；48 秒第五章石色关卡。",
           "BPM 名义和数值可见，未认证与音乐的具体因果关系。"),
    source("ch1", "官方截图 · 第一章蓝色梯与石砖",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4271690/58e96bbe0d61f1a41725f130fae872f5fe88c386/ss_58e96bbe0d61f1a41725f130fae872f5fe88c386.1920x1080.jpg?t=1781142676",
           "竖梯、砖墙、细红竖线、DO ENJOY 底条及开头的 CH.1、SCORE、TIME。",
           "关卡随机生成，屏幕中局部地形并非每局同一坐标。"),
    source("ch2", "官方截图 · 第二章平台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4271690/b2597c1699f16939463c65ddf8b117aae6d1cce9/ss_b2597c1699f16939463c65ddf8b117aae6d1cce9.1920x1080.jpg?t=1781142676",
           "青色柱子、灰平台、计分与上方出口方向进度。",
           "只问像素平台节目和 UI。"),
    source("leader", "官方截图 · 第二章排行榜",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4271690/f185eacb35207260a85e5585565da8e70c5955eb/ss_f185eacb35207260a85e5585565da8e70c5955eb.1920x1080.jpg?t=1781142676",
           "CH2 GLOBAL SCORE LEADERBOARD 左侧 TOP 10，右侧 YOUR POSITION。",
           "以前打开过才答，不保证实时榜。"),
    source("brick", "官方截图 · 第一章上下两层",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4271690/c5a46bb513ed7604f840285d6895083ccc9b0e82/ss_c5a46bb513ed7604f840285d6895083ccc9b0e82.1920x1080.jpg?t=1781142676",
           "角色与狗的像素剪影，蓝梯、上下层、黑砖和底边键位提示。",
           "不含打斗和武器操作。"),
    source("doors", "官方截图 · 第二章低处门框与栏杆",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4271690/4ab026acad37b45e0fa8d5abbfcd0b31f633618c/ss_4ab026acad37b45e0fa8d5abbfcd0b31f633618c.1920x1080.jpg?t=1781142676",
           "第二章青色砖砌背景、门框、横向栏杆和上下平台。",
           "仅采用已见地形。"),
]


GROUPS = [
    ("第一次玩怎么读界面", "用三个具体本体界面决定先了解什么。", [
        ("红边底栏", "第一章刚开，底下有按键提示，你会？",
         [("先把常用按键认一下", "navigation_information_review"), ("先试试横版跳平台的手感", "t")], "ch1 brick"),
        ("两组数字", "顶部 SCORE 和 TIME 都在动，你先看？",
         [("看看分数这一段涨了多少", "f"), ("看本章时间还剩多少", "q")], "ch1 video"),
        ("右端的出口", "顶上的细条右端有出口图标，你会？",
         [("顺着进度往出口走", "q"), ("先去看看脚下有几层平台", "w")], "ch2 video"),
    ]),
    ("地形上的两条路", "问虚构横版像素关卡的选择。", [
        ("蓝梯脚下", "第一章到蓝梯脚下，你先去哪？",
         [("爬上去看看上层", "w"), ("先把这一层走顺", "t")], "ch1 brick store"),
        ("第二章上下层", "第二章看到上层灰平台，你会？",
         [("跳上去试试这段的节奏", "i"), ("按熟悉的节奏继续走底层", "t")], "ch2 doors"),
        ("紫色平台", "第四章那组紫色平台，你更愿意？",
         [("试一下陌生的上下路线", "w"), ("沿自己能认出来的那段走", "q")], "video ach"),
    ]),
    ("画面和音量", "以实装设置比较画面舒适与不中断。", [
        ("窗口大小顺不顺", "小窗口玩得不顺眼，你会？",
         [("停一下调整显示方式", "creative_edit_trial"), ("先把正在玩的章节走完", "q")], "patch"),
        ("听音量", "感觉声响太盖过别的，你会？",
         [("用游戏的音量选项调一下", "creative_edit_trial"), ("先试着把这段玩过去", "pace_flexible")], "accessible"),
        ("换输入", "下一轮想换个输入方式，你打算？",
         [("试试手柄按键的手感", "i"), ("继续用认熟了的键盘提示", "t")], "accessible ch1"),
    ]),
    ("故事开头的注意点", "从剧情与照顾虚构同伴切换到实际单机流程。", [
        ("字幕打出来", "字幕一字字冒出来，你会读到哪儿？",
         [("读完维森这句再动", "s"), ("扫到要点就继续走", "pace_flexible")], "store video"),
        ("第二章有狗", "第二章遇见一只狗，你会？",
         [("先避开它继续找出口", "q"), ("留意这局有没有做到不伤狗", "r")], "store ach brick"),
        ("维森想过的日子", "开头说维森原想过平静日子，你会？",
         [("多留意他和狗这段前情", "s"), ("先进去找平台关卡的手感", "t")], "store"),
    ]),
    ("成绩怎么对", "比较已有结算、个人目标和历史体验的榜单。", [
        ("一分钟后的结算", "结束看到结算面板，你先找什么？",
         [("看这次总分出了多少", "f"), ("记下哪一章过了就接着来", "q")], "patch ach"),
        ("前十和你的那行", "如果打开过第二章榜单，你先看哪栏？",
         [("先看自己的那行在什么位置", "k"), ("看看别人打到过什么成绩", "o")], "leader store"),
        ("不看全球榜", "只在本地看这关分数，你会？",
         [("先跟自己上一轮比", "f"), ("过了这一章就开下一章", "q")], "patch ach"),
    ]),
    ("挑一章复玩", "用已有章节和程序生成决定下一局。", [
        ("第一章第一次通", "第一章刚通，你接下来？",
         [("直接开第二章看看", "w"), ("重来第一章把走法练顺", "t")], "ach ch1 ch2"),
        ("第二章平台换样", "重进第二章，眼前的平台排法变了，你会？",
         [("试没走过的上层", "i"), ("先顺着熟悉的那层走", "t")], "store doors"),
        ("第一次见到第三章成就", "第三章打完弹了成就，你接着想？",
         [("继续开后面章节", "q"), ("看看前几章还有哪些成就", "c")], "ach"),
    ]),
    ("这轮想追什么", "两种游戏内挑战选择和一个普通可替情境。", [
        ("难度要不要调", "看到一个更高的难度，你会？",
         [("先调高试一轮，看看变化", "k"), ("留在原来的难度把章节做完", "q")], "accessible ach"),
        ("上方出现 COMBO", "COMBO 数字开始跳，你会？",
         [("看看这轮最后能到多少", "f"), ("按本章出口目标玩下去", "q")], "video ach"),
        ("第二章的额外目标", "重回第二章，该给自己定什么目标？",
         [("再过一次，尽量让狗完好", "r"), ("把这关的时间和分数看看", "f")], "ach ch2 store"),
    ]),
    ("节奏和看景", "玩过后再安排一次直接短局。", [
        ("底部的红线", "红边和砖墙一出来，你会？",
         [("先认一认这段的背景", "a"), ("直接开始走，等后面自然看", "pace_flexible")], "ch1"),
        ("BPM 提示亮了", "发现顶栏还有 BPM，你会？",
         [("看几个数字是不是在变", "f"), ("先照自己的节奏玩下去", "t")], "video"),
        ("第五章的灰货箱", "到第五章那段灰暗平台，你想先？",
         [("看看这关有什么新的门和箱子", "w"), ("先向本关的通关目标走", "q")], "video ach"),
    ]),
    ("街机印象", "从实际屏幕上的三类视觉和计量元素回想重点。", [
        ("蓝梯黑砖", "提起第一章，你印象更深的是？",
         [("蓝梯在黑砖背景里特别显眼", "a"), ("一开始就能清楚认出平台的高低", "f")], "ch1 brick"),
        ("紫平台和红底栏", "想起紫色的第四章，你先看到什么？",
         [("紫墙和红边框配在一起", "a"), ("每条平台的高度落差", "p")], "video"),
        ("顶上的三样东西", "分数、时间和出口长条，你通常记什么？",
         [("记分数总共跳了几次", "f"), ("记这一段走到关尾有多快", "k")], "ch1 ch2 video"),
    ]),
    ("代入的片段", "回顾维森、角色小狗和叙事载体。", [
        ("想安静过日子", "开场时，哪一点让你记住维森？",
         [("他开始只想陪爱犬过平静日子", "s"), ("红衣的像素造型让他一眼好认", "a")], "store video ch1"),
        ("第二章不伤狗", "打完第二章，你对没伤到狗这件事怎么看？",
         [("喜欢游戏认得我怎么对待狗", "r"), ("喜欢结算外多一个清楚目标", "q")], "ach store"),
        ("字和动作接在一起", "回想首章独白和开场那段，你更喜欢？",
         [("短短几句就交代为什么上路", "s"), ("字一退开就回到街机节奏", "t")], "video store"),
    ]),
    ("反复练的理由", "普通难度可答，也有高难和成绩替换。", [
        ("再玩熟一章", "反复回到同一章，你觉得什么最值？",
         [("把一个跳台玩顺了", "t"), ("这次又看见一套不同平台", "w")], "store ch2"),
        ("打过高难标签", "试过 200% 游戏难度，你觉得哪点值得？",
         [("难度牌一亮，知道完成了难目标", "k"), ("能体会自己比入门时熟练多少", "t")], "accessible ach"),
        ("结算给的感受", "结算分数出来时，什么时候最满意？",
         [("比我自己上回打得更好", "f"), ("这章通了，能接着看后面", "q")], "patch ach"),
    ]),
    ("想回到游戏", "用三个已实装动机比较重玩。", [
        ("还剩两章", "发现还有章节成就没亮，你会想起？",
         [("想把最后几章合起来做完", "c"), ("想看看后面的像素场景会换成什么", "w")], "ach video"),
        ("下一局再调声音", "再开时会想调音量的人，主要为了？",
         [("留住自己喜欢的街机气氛", "a"), ("听清之后更好跟上游戏节奏", "f")], "accessible store"),
        ("换手上这局", "下一次打开游戏，你期待什么？",
         [("想把某一章的路线练熟", "t"), ("想回去找维森故事的下一段", "s")], "store ach"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'GDRVS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'GDRV_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的关卡节奏、像素美术、路线、故事和计分反馈偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="gundogrevengesteam", title="枪X狗X复仇", game_ids=["steam-4271690"],
    scope="MEWSTURBO 与 TurboCatSoftware 于 2026 年 3 月发行的《枪X狗X复仇 / GUN.DOG.REVENGE》Steam Windows 单人本体。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "排除 4281900 的 CH.1~2 独立试玩及试玩分支专属变更。",
        "榜单只问曾打开的已体验界面，同槽留本地分数或故事关替换。",
    ],
    modes=[dict(id='default', label="枪X狗X复仇 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
