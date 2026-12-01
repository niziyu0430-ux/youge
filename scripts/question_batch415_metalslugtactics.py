"""《合金弹头：战略版》Steam Windows 正式本体独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MSLUGT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 简体条目 · 合金弹头战略版",
           "https://store.steampowered.com/app/1590760/?l=schinese",
           "对应 1590760 原生 Windows 单人正作，2024-11-05 正式发行，支持简中和繁中界面，另售独立原声。",
           "不会混入街机、移动或原声项目。"),
    source("OFF", "Metal Slug Tactics 正式发行官网",
           "https://metalslugtactics.com/",
           "本体为回合制角色成长项目，游戏有游隼小队、经典角色自由编队和手绘区域。",
           "题面只用游戏选择与视觉。"),
    source("PIXELS", "Dotemu 产品资料 · 版图与配乐",
           "https://www.dotemu.com/PressKit/project/Games/MetalSlugTactics",
           "像素画和手绘网格，任务拼装变化，音乐 Tee Lopes，游隼小队和摩登，九个可玩角色、不同载入预设。",
           "复古素材皆是本体实际呈现。"),
    source("NAMES", "SNK 简中公告 · 队员名字",
           "https://www.snk-corp.co.jp/cn/press/2021/081202/",
           "SNK 简中官方译马可、塔马、英里、菲奥。四人出现在战略版，先发与解锁由正式实录复核。",
           "不采公告的预估发布日期。"),
    source("DEBUT", "Dotemu 正式发行日期和追加角色",
           "https://www.dotemu.com/mission-start-soon-metal-slug-tactics-launches-on-5th-november/",
           "官方确认 Windows 发售与可选克拉克、拉尔夫、莉安娜等角色。",
           "只在题中已解锁时问选人。"),
    source("BASE", "Steam 正式 Windows 实录 · 新档到区域",
           "https://www.youtube.com/watch?v=iGFgM1oDMoo",
           "26:26开始菜单选难度，地图先开沙漠，队伍由三名已开放角色组成，区域节点预览任务和奖励。",
           "以正式成品实际开局，不用体验版独有进度。", "firsthand"),
    source("SCREEN", "正式 Windows 版本界面实录截图",
           "https://www.mobygames.com/game/232862/metal-slug-tactics/screenshots/windows/",
           "Windows 用户实拍：初期马可、英里、菲奥，大地图四区，任务节点与简报，游戏内联动与路径效果预览。",
           "用界面不写任何现实处置方法。", "firsthand"),
    source("REGIONS", "Steam 正式实录 · 多区与选点",
           "https://www.youtube.com/watch?v=iGFgM1oDMoo",
           "1:24:54有任务选区，3:38:02切到古墓区域，4:08:53再选任务；同区域可出现不同类型节点。",
           "不硬写精确的区域解锁顺序。", "firsthand"),
    source("SPEND", "Steam PC 实录 · 商店和训练",
           "https://www.youtube.com/watch?v=iGFgM1oDMoo",
           "3:32:42有留美商店和训练区，前段可选角色预设与局内奖励。",
           "只论游戏内升级和虚拟货币。", "firsthand"),
    source("FEATURE", "Leikir 官方 Steam 说明 · 升级预览与奖励",
           "https://steamcommunity.com/app/1590760/allnews/",
           "1.0.3可在营房和升级面板预览特殊行动更高等级；可谢绝战略资产拿虚拟金币，修订区域抽取、路径与联动反馈。",
           "不讨论现实等价行动。"),
    source("SETTINGS", "Leikir 官方 Steam 说明 · 设置和中断",
           "https://steamcommunity.com/app/1590760/allnews/",
           "1.0.2增加主动结束当前一轮并回选人、镜头移动改键、重叠格光标循环改键、明确的三个档位和回合重置相关反馈。",
           "只用已发布 UI。"),
    source("DIALOG", "Steam 玩家实录 · 营地对话与收尾",
           "https://steamcommunity.com/app/1590760/discussions/0/4633736089165673738/",
           "有接入营地/两区间看角色对话和部分结尾的实际经历。",
           "不承诺有确定解锁步骤，也不要求达成特定结局。", "firsthand"),
    source("ACH", "Steam 本体成就 · 多区与九位队员",
           "https://steamcommunity.com/stats/1590760/achievements",
           "确认有各区域、不同区域数的整轮结果、可解锁队员、各自的主场特性。",
           "不指定游戏内成就作为完成问卷所需。"),
]


GROUPS = [
    ("从第一个游隼小队开始", "看玩家怎么准备第一轮和尝试新的小队成员", [
        ("开局三位队员", "刚选好马可、英里和菲奥，你先看谁？",
         [("先看习惯用的马可有什么能力", "r"), ("先翻菲奥和英里的资料，对比她们的特点", "b")], "NAMES BASE SCREEN"),
        ("准备选难度", "点了出发，跳出难度列表。第一轮你怎么选？",
         [("用新兵，先熟悉方格和菜单", "t"), ("如果已经能选，试高一档", "k")], "BASE SETTINGS"),
        ("塔马亮起来了", "塔马刚出现在可选名单里，下轮怎么排？",
         [("带他去一次，看新角色顺不顺手", "i"), ("先留原班三个人，再熟悉一下", "g")], "NAMES BASE ACH"),
    ]),
    ("在地图上挑节点", "看玩家怎样在任务类型、奖励和熟路之间选择", [
        ("沙漠有两个旗子", "沙漠地图上亮着两个任务点，你先看什么？",
         [("点开任务条件，挑一个想玩的", "q"), ("先看哪个给目前更缺的奖励", "y")], "BASE SCREEN"),
        ("经验还是金币", "两处可选任务分别给经验和金币。先去哪？",
         [("选经验，让常用队员先成长", "g"), ("选金币，想在下次商店多一个选择", "y")], "REGIONS SPEND"),
        ("新的区域已经开了", "古墓已经能去，沙漠也还能选。新一轮打算从哪开始？",
         [("去没玩过的古墓看看", "w"), ("先用熟悉的沙漠练刚换的队", "t")], "REGIONS ACH"),
    ]),
    ("确认任务之前", "看玩家如何看任务信息、界面和附加目标", [
        ("地图还没确认", "沙漠任务的布置不熟，还没按开始。你会怎么做？",
         [("在预览里多看看这次的任务条件", "navigation_information_review"), ("回区域图，看看另外的任务节点", "w")], "BASE SCREEN"),
        ("目标有两项", "已经进了任务，界面同时列出主目标和附加目标。先看哪个？",
         [("先弄懂这一关的主目标", "q"), ("先看看附加条件，再决定要不要顺手做", "c")], "SCREEN REGIONS"),
        ("矿工任务的图标", "古墓地图刷出矿工任务，还能选别的。你会去哪？",
         [("先试有矿工的这项", "w"), ("先做已经熟悉规则的那类", "t")], "REGIONS SETTINGS"),
    ]),
    ("成长时先点什么", "问玩家先练一套、尝试新预设还是把资源分出去", [
        ("菲奥升一级", "菲奥升了一级，有一个常用能力能升级。你怎么选？",
         [("继续升级经常用的能力", "g"), ("看看这一级还有没有新能力可选", "i")], "FEATURE OFF"),
        ("营房里的预览", "营房里能预览特殊行动的后续等级。你先看哪种？",
         [("看手头常用的后面会怎么变", "management_status_review"), ("看其他角色的能力，准备下一轮换人", "b")], "FEATURE"),
        ("新的一套预设", "常用的角色多开了一套预设，你准备怎么试？",
         [("下一轮先换上新预设", "i"), ("先把常用预设玩顺，再换", "t")], "PIXELS BASE SPEND"),
    ]),
    ("在小队集合时读什么", "看玩家优先读对话、角色说明还是进入下一段", [
        ("第一次听玛格丽特", "第一次展开玛格丽特的任务简报，你会怎么读？",
         [("先看看她为什么让小队来这里", "s"), ("看过任务要求就去选点", "q")], "OFF SCREEN"),
        ("中途可看新对话", "营地有一段新对话，区域也能接着选。你先去哪？",
         [("先看看这两个队员会聊什么", "o"), ("先选好接下来去的区域", "w")], "DIALOG REGIONS"),
        ("新面孔的角色介绍", "在选人页看到刚解锁的新队员，你先看什么？",
         [("先看他的像素造型和立绘", "a"), ("先翻他的特殊行动说明", "b")], "DEBUT FEATURE SCREEN"),
    ]),
    ("读得顺不顺", "问玩家获取界面反馈和安排操作的方式", [
        ("地图上有重叠方格", "地图上两层方格叠在一起，光标选错了。你会怎么做？",
         [("切换光标所在的那一层", "f"), ("从另一边移动镜头，先把场地看清", "navigation_information_review")], "SETTINGS SCREEN"),
        ("镜头想换按键", "移动镜头的默认键不顺手，你准备怎么做？",
         [("现在就打开设置重新绑一下", "management_status_review"), ("先留默认键，在沙漠这一轮练熟", "t")], "SETTINGS BASE"),
        ("回合还能重置", "游戏提示还有回合重置次数，你会怎么用？",
         [("这回合重来，看看另一种结果", "i"), ("先留着，按眼前结果继续", "pace_flexible")], "SETTINGS SCREEN"),
    ]),
    ("区域结束先做什么", "看玩家想先收奖励、选下一段或调养常用角色", [
        ("留下金币还是拿资产", "区域奖励给你一项用不上的战略资产。你怎么选？",
         [("先留着，下段也许会想用", "b"), ("换成游戏金币，留作下次升级", "y")], "FEATURE SPEND"),
        ("任务后到升级页", "任务做完了，升级提示已经亮起。你先做什么？",
         [("先看看谁能学到新能力", "g"), ("先看下一张图的任务要求", "q")], "OFF FEATURE BASE"),
        ("队伍到留美商店", "已经能进留美的商店，你准备怎么花游戏金币？",
         [("先补这轮眼前需要的东西", "y"), ("先攒着，等看到更想要的升级", "pace_flexible")], "SPEND FEATURE"),
    ]),
    ("一轮结束与再来", "问玩家在已明确的进度里看复盘、手感或新的目标", [
        ("第一轮没走远", "第一次从沙漠回到选人页，你想怎么开下一轮？",
         [("先挑熟悉类型的任务再练一轮", "t"), ("从沙漠的新节点里挑另一类任务", "i")], "BASE PIXELS"),
        ("暂停中仍能继续", "这轮有点不顺，菜单可继续或结束这轮。怎么选？",
         [("继续走，想知道这轮还能到哪", "g"), ("结束回到选人页，从头来过", "i")], "SETTINGS"),
        ("已打通多区", "几个区域都已经解锁，新一轮路线你更想怎么定？",
         [("设个目标，绕几处再往最后一区", "k"), ("挑一条短些的路线，专心玩喜欢的区域", "pace_flexible")], "REGIONS ACH"),
    ]),
    ("画面让你想起哪段", "回看像素画、地图构图和音乐特色", [
        ("新沙漠的样子", "想起第一次进沙漠，哪一处更容易让你认出这游戏？",
         [("像素人物在格子里还带着街机味", "a"), ("第一张区域地图上满是能选的旗子", "w")], "PIXELS SCREEN"),
        ("走进古墓时", "玩过古墓的话，你更想回看什么？",
         [("阴暗古墓的像素景和色彩", "a"), ("换了一种地图后发现的新任务", "w")], "PIXELS REGIONS"),
        ("小队第一次合流", "第一次看见游戏的连动提示，你更喜欢什么？",
         [("角色同屏时夸张的像素演出", "a"), ("终于能看懂界面在预告什么", "f")], "SCREEN FEATURE"),
    ]),
    ("喜欢哪个队员的变化", "区分角色陪伴、阵容尝鲜与养成记忆", [
        ("马可英里菲奥成团", "回想最早三位队员，你玩下去更因为哪件事？",
         [("想和自己最喜欢的一位多玩几关", "r"), ("想看三个角色的游戏能力能怎么搭", "b")], "BASE NAMES PIXELS"),
        ("遇到老熟人", "解锁塔马或怒队角色时，你最看重什么？",
         [("在不同玩法里重新遇到熟面孔", "r"), ("一换人，这轮就有新花样", "i")], "DEBUT NAMES ACH"),
        ("两个人在营地说话", "听过营地队员对话之后，什么会让你继续收？",
         [("想听某一对角色聊到更多事情", "o"), ("想把大家没看过的对话逐个找齐", "c")], "DIALOG"),
    ]),
    ("哪种进步最想记住", "回看完成挑战、开角色与游戏反馈各自的意义", [
        ("第一次做完节点", "沙漠第一次做完一项任务，什么更有完成感？",
         [("发现等级或奖励面板有了变化", "f"), ("打开区域图，发现多了能走的路", "w")], "BASE REGIONS OFF"),
        ("出现更高的难度", "如果玩过更高难度，哪种进展会让你想再开？",
         [("终于能在这档多过一个区域", "k"), ("同一个角色，从用不顺到用得熟", "g")], "BASE ACH PIXELS"),
        ("选路线的过程", "从一轮的区域图回想，什么最容易让你记得那次？",
         [("正好走过几处以前没去的区域", "w"), ("打出了自己计划的多区结果", "k")], "REGIONS ACH"),
    ]),
    ("本作带走什么感觉", "回看看、听和重玩的不同理由", [
        ("音乐一起进场", "回想正式任务展开时，你还记得什么？",
         [("Tee Lopes 的伴奏响起来那一下", "a"), ("角色上场和画面转成格子那会儿", "r")], "PIXELS BASE"),
        ("还愿意再开一轮", "回到选人页时，什么最能让你愿意再开一轮？",
         [("想试这次没有选上的能力", "i"), ("想把常用组合再磨顺一点", "t")], "OFF PIXELS BASE"),
        ("摩登又出现了", "看到摩登回归的主线开场，你更喜欢哪一点？",
         [("老对手重新走进故事", "s"), ("老系列的样子变成了立体格子图", "a")], "TITLE PIXELS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MSLUGTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MSLUGT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家喜欢什么样的游戏选择。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="metalslugtacticssteam", title="合金弹头：战略版", game_ids=["steam-1590760"],
    scope="Leikir Studio 开发、Dotemu 和 Gamirror Games 发行的 Metal Slug Tactics 2024 Windows 本体。单人菜单、区域、角色、成长与像素呈现。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 原生 Windows 于 2024-11-05 发行，官方简体中文名《合金弹头：战略版》，另可搜 Metal Slug Tactics、合金彈頭：戰略版。",
        "以首发本体及已发布更新为范围。其它合金弹头作品和独立原声音轨不参与。中后期解锁类情境配有初期全员、任务地图或菜单替换。",
    ],
    modes=[dict(id='default', label="合金弹头：战略版 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
