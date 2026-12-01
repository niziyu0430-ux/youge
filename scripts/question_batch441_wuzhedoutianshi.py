from question_authoring import SIGNALS, pack


PREFIX = "WZDTS"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "AGAGamer Windows 正式游戏详情和实机图", "https://store.steampowered.com/app/1689750/?l=schinese", "official_store", "开发者截图 0–4：单人入口、灵珑幻境、场景树与门、天师印法、流星火雨画面、斗士、层数、两职业当前栏。", "商店尚留早期说明，只采用画面与已知实装交集"),
    reference("V1", "AGAGamer 游戏正式版已推出公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4480532686361867357", "official_documentation", "2022 年 6 月中旬已发布 1.0 正式版。", "独立 Windows 正式商品"),
    reference("UPDATE", "开发者已实装系统日记", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6154735015624780834", "official_documentation", "关卡角色切换、一三人称、天师的单次/保持/切换技能、多种提示、练习场小鹿、绿精灵 PVE、流式过图。", "2022 年实装开发者说明与当前画面交叉"),
    reference("PATCH", "正式后 Windows 公开更新", "https://steamdb.info/patchnotes/12746538/", "official_documentation", "2023-11-20 修正滑步与闪避移动的游戏表现，证实仍为本体。", "Windows public 12746538"),
    reference("REF", "简中玩家 Steam 上手记录", "https://steamcommunity.com/app/1689750/reviews/?browsefilter=toprated&filterLanguage=schinese", "firsthand_gameplay", "玩家记录印法面板、渲染、熟悉键位和视角、练习场及后续本体使用。", "仅验证已实装、与正式版一致的特征"),
    reference("BUILD", "Steam Windows 公开仓库", "https://steamdb.info/app/1689750/depots/", "community_reference", "独立 app 类型游戏、Windows 公开 depot 1689751 及 12746538。", "原生单人本体"),
]


SLOTS = [
    ("先从哪里进单人", "只包括当前可进入的两个单人环节，不提灰色联机作为选项。", [
        ("进单人模式后，你会先去练习还是玩 PVE？", "STORE UPDATE",
         [("先在练习里读懂印法栏", "p"), ("先去有绿精灵的场景看看", "w")]),
        ("刚看到标题页的天师印法图，你会先看什么？", "STORE",
         [("看看进单人以后实际长什么样", "w"), ("想先弄懂图上的符号", "p")]),
        ("第一次从练习场回单人菜单，还会再进去吗？", "STORE UPDATE",
         [("再练几下，看状态栏变得顺不顺", "t"), ("换去 PVE，看看两种模式的差别", "i")]),
    ]),
    ("斗士和天师", "两职业真实可选，保留短小可读的体验。", [
        ("能在关卡内换职业，你先用斗士还是天师？", "STORE UPDATE",
         [("斗士，先熟悉滑步的画面反馈", "t"), ("天师，想看看印法栏怎么工作", "p")]),
        ("用过天师的印法以后，下一段还选天师吗？", "STORE UPDATE",
         [("再选天师，把刚试的练顺", "t"), ("切斗士，比较两个界面差在哪儿", "i")]),
        ("在灵珑幻境门前，你会先看哪一处？", "STORE",
         [("门里的景色和那片光", "a"), ("当前职业栏是不是想用的人", "y")]),
    ]),
    ("第一人称和第三人称", "依据公开更新和当前 UI 只写看与切换。", [
        ("第一次能看见天师自己的手，你想先看多久？", "STORE UPDATE",
         [("多留一会儿，能看清印法画面", "p"), ("快切第三人称，看人物和场景一起动", "a")]),
        ("过灵珑幻境的门时，两种镜头你用哪种？", "STORE UPDATE",
         [("第三人称，看人物走进门", "a"), ("第一人称，像自己走进去一样", "r")]),
        ("斗士滑步时画面和提示都会变，你先看哪边？", "STORE UPDATE PATCH",
         [("看人物和镜头是怎么一起动的", "f"), ("先记住滑步时哪条提示亮了", "p")]),
    ]),
    ("印法、状态栏和技能名", "可辨识的屏幕元素，不复述操作序列。", [
        ("天师印法在画面上同时出字和图，你先看谁？", "STORE UPDATE",
         [("看文字，想知道游戏判出了什么", "p"), ("看图，先认出动作的样子", "a")]),
        ("第一次换成斗士后，你会先查哪个提示？", "STORE UPDATE",
         [("角色和剩余状态数值", "y"), ("刚刚画面下方显示的技能名", "p")]),
        ("印法提示退掉太快，你会怎么熟悉它？", "STORE UPDATE REF",
         [("让同类提示再出现，多看一回", "t"), ("打开技能说明，先对上名字", "p")]),
    ]),
    ("把练习用来做不同的事", "移动、切职业、环境演出可练或浏览的取舍。", [
        ("练习场里看到小鹿，你会在那儿停一下吗？", "UPDATE STORE",
         [("先看它在地图上怎么走", "w"), ("不多留，把两个角色切熟", "t")]),
        ("练习斗士时滑步总不顺，这轮你会换吗？", "STORE PATCH",
         [("留在斗士，多看几次反馈", "t"), ("先玩天师，感受另一个系统", "i")]),
        ("只剩几分钟练天师，你最想确认哪种变化？", "STORE UPDATE",
         [("换镜头后印法画面还认不认得", "f"), ("不同技能在显示上有哪些不同", "p")]),
    ]),
    ("幻境和绿精灵关", "以已发行 PVE 体验、画面层数和门为主。", [
        ("第一次看见绿精灵场景和层数提示，你先注意哪个？", "STORE UPDATE",
         [("先看层数，留意已经走到哪儿", "q"), ("看绿精灵长什么样、从哪儿出现", "a")]),
        ("第一次到有石台和牌楼的那段，你会先做什么？", "STORE",
         [("多看看石台、牌楼和远处布局", "a"), ("先按现在的职业往前体验", "q")]),
        ("在 PVE 试过斗士后，下一次你打算怎么进？", "STORE UPDATE",
         [("沿用它，看看这次手感能否顺一点", "t"), ("换天师，比较同一场景的玩法", "i")]),
    ]),
    ("游戏内技能动画", "流星火雨是明确画面名，按玩法选择观察或练习。", [
        ("第一次见到流星火雨，你想先看什么？", "STORE",
         [("从背后视角看人物和满屏特效", "a"), ("看下方的技能名和旁边的提示", "p")]),
        ("天师界面能显示不同印法，你会留意哪边？", "STORE UPDATE",
         [("先读清哪一项变了", "p"), ("先看特效在场景里的出现", "a")]),
        ("试过一次持续的天师技能，你还想怎么试？", "UPDATE",
         [("继续看它在屏幕上保持的感觉", "f"), ("改试一次就结束的，感受差异", "i")]),
    ]),
    ("偏好当前有限范围", "使用公告已证实的单人与主界面，不添加未开放模式。", [
        ("要第二次打开单人，你会把哪件事放在前面？", "STORE UPDATE",
         [("把一套印法提示看明白", "g"), ("去看看上次没留意的幻境场景", "w")]),
        ("印法面板和山林画面都在眼前，你先顾哪边？", "STORE UPDATE",
         [("先集中看面板，弄清在哪一项", "p"), ("先转镜头，看这片山林怎么画", "a")]),
        ("第一次 PVE 没玩顺，想重来前先做什么？", "STORE UPDATE",
         [("回练习场，先把角色用顺", "t"), ("直接回 PVE，看换职业有没有变化", "i")]),
    ]),
    ("回想两种界面", "两种都可答，分别问印、视角、角色动作。", [
        ("玩完天师后，你最记得哪部分？", "STORE UPDATE",
         [("印法的名字一项项出现", "p"), ("人物和大范围的虚构特效", "a")]),
        ("回想斗士，哪一下让你觉得人物有自己的味道？", "STORE PATCH",
         [("用了滑步后，镜头反馈很不一样", "f"), ("同一个地方换了人物，节奏也变了", "i")]),
        ("两种镜头都试过后，你喜欢它怎样帮你？", "STORE UPDATE",
         [("看清这个人物刚做出的动作", "f"), ("能突然换个方式看山林", "w")]),
    ]),
    ("回想画面里的地方", "场景记忆、纯色 UI 和角色视觉区别。", [
        ("提到灵珑幻境，你先想起哪幅画面？", "STORE",
         [("树影下面那块有名字的门牌", "a"), ("进门以后那一片新空间", "w")]),
        ("一见到绿精灵，你记住的更像哪一种？", "STORE UPDATE",
         [("角色出现在大石台时的样子", "a"), ("这个场景终于跟练习场不一样", "w")]),
        ("记得标题界面的天师蓝手图吗？哪点更有印象？", "STORE",
         [("和后面山林色彩一冷一暖", "a"), ("真正进场时印法又会亮起来", "f")]),
    ]),
    ("回想练会一个动作的体验", "聚焦虚构 HUD 与操控，不提供技巧。", [
        ("练习时最让你觉得有进步的是哪一下？", "STORE UPDATE REF",
         [("终于能认出画面上是哪个印法", "g"), ("想切谁就能直接换过去", "t")]),
        ("天师两种技能的效果出来后，你更容易记住什么？", "STORE UPDATE",
         [("保持型跟单次型在画面上差别很大", "p"), ("其中一项特效很值得停一下看", "a")]),
        ("切了斗士以后第一次看到状态栏，你留意什么？", "STORE",
         [("原来下面写的是这个角色当前的状态", "y"), ("换了角色，整个反馈都新鲜", "i")]),
    ]),
    ("回想为什么又开一局", "核心早期交互和同一场景重玩，避免夸量。", [
        ("如果再打开十分钟，你想回哪儿？", "STORE UPDATE",
         [("练习，专门把没认清的提示看一下", "t"), ("幻境，换位角色再走看看", "i")]),
        ("只给朋友看一幕，你会挑什么？", "STORE",
         [("灵珑幻境门口的山林和牌楼", "a"), ("天师界面里的印法跟着角色变", "f")]),
        ("初次打开单人模式，你最想保留哪种感觉？", "STORE UPDATE",
         [("跑进场景才看到门后还藏着一段", "w"), ("第一次把人物切换和面板对上", "g")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "只写可玩的单人练习和 PVE、斗士与天师、灵珑幻境、游戏内印法提示与视角。Steam 商店仍有早期 Demo 文案和 EA 分类，未开放联机/武者职业或更多关卡不作为题目。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.wuzhe-dou-tianshi", "武者斗天师", ["steam-1689750"],
    "AGAGamer 原生 Windows 简体中文的独立公开本体。2021-08-19 开始发布，开发者确认 1.0 于 2022 年 6 月中旬推出；后续公开构建 12746538。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("开放职业按正式公开实机的当前职业栏，斗士与天师。",
           "技能仅可见的游戏效果、界面和个人节奏，不给任何现实招式或具体印序。",
           "完整发布后构建与 1.0 公告独立存证。",),
)]
