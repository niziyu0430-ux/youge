"""Aliens: Fireteam Elite 2 PC base campaign, hub, cosmetics, and fictional Intel.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AFE2P_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam 简中商店｜异形：火力精英2",
           "https://store.steampowered.com/app/3448650/?l=schinese",
           "精确 App 和简中名，官方英文版同 App 列 Windows、单人、可选协作。",
           "只取 2026 年 Windows 续作。"),
    source("release", "Daybreak｜Aliens: Fireteam Elite 2 is Now Available",
           "https://www.daybreakgames.com/press/afe2/article/dbg-afe2-now-live",
           "8 月 25 日发行、标准版与纪念版/追加包、角色职业和应答信号的虚构故事。",
           "无现实武器和实验内容，排除延期平台。"),
    source("official", "Cold Iron Studios｜Aliens: Fireteam Elite 2",
           "https://www.aliensfireteamelite2.com/home",
           "基础单人与可选合作、本体五职业及终局 Specialist，更新的 Horde 界面与公开协作。",
           "玩法仅限游戏里实际开放。"),
    source("first", "Daybreak｜Patch 1 官方说明",
           "https://www.daybreakgames.com/press/afe2/article/afe2-82526-patchnotes",
           "服装界面、头部、腿部和躯干、角色人声/眼睛和发色，发售期游戏船舱对白。",
           "只采用已存在的外观和界面。"),
    source("third", "Daybreak｜Patch 3 正式版说明",
           "https://www.daybreakgames.com/press/afe2/article/afe2-102226-patchnotes",
           "结算页、隐藏箱中的表情、角色新肤色、Piper、Wrench、Esther、中枢目标、开始时即开放的 Horde 与终生统计。",
           "只取 10 月公开更新实际行为。"),
    source("fourth", "Daybreak｜Patch 4 正式版说明",
           "https://www.daybreakgames.com/press/afe2/article/afe2-112426-patchnotes",
           "新增服装图案、装扮角色展示、设置重看片段、收藏和手册、背景音、快速游玩大厅、公私下拉、天赋板撤销与恢复。",
           "不取尚待发布的 2027 路线图。"),
    source("earned", "Steam 游戏成就｜Aliens: Fireteam Elite 2",
           "https://steamcommunity.com/achievements/3448650",
           "战役章节、人物造型、帽子样式、本体套装等级、天赋板、挑战关与 Horde 波数。",
           "不采武器数和现实可用的行为。"),
    source("campaign", "PC 实机与画面｜Whisper of the House Campaign Order",
           "https://www.whisperofthehouse.com/aliens-fireteam-elite-2/walkthrough",
           "原版中枢 Endeavor、Captain Ko、船舱对话、串联任务、Demetrius、采矿地外观及 Engineer 船。",
           "只取有截图或作者实际经历的场景，不采用其打法。", "firsthand"),
    source("intel", "Samhain13 本体实录｜All Intel Locations",
           "https://www.youtube.com/watch?v=fExHUi-S8ns",
           "序章 Banshee Down、Piping Hot、Sleep Study、Deadly Descendants、Reckoning 的游戏机内资料收集，6:02 内容展示。",
           "只用于游戏内收集和剧情时间，不采用定位路线或具体现实操作。", "firsthand"),
    source("director", "Cold Iron 游戏导演 Chris Cross 实机访谈",
           "https://www.techradar.com/gaming/aliens-fireteam-elite-2-director-says-the-team-worked-very-close-with-20th-century-studios-to-make-sure-that-we-were-hitting-the-lore-correctly",
           "独立的新故事、序章、殖民地/飞船/地下和《异形》风格；由已发行实录二次核对。",
           "访谈在正式发售前，题文只采用也有发布后佐证的场景。", "firsthand"),
]


GROUPS = [
    ("回到 Endeavor 要见谁", "测围绕任务坐标、人物和环境的选择", [
        ("Banshee Down 后的报到", "序章回来，Captain Ko 在 Endeavor 等你。去见他以前，还想做什么？",
         [("直接去听接下来要去哪", "q"), ("先在船上转一圈，熟悉这个地方", "w")], "campaign"),
        ("Piper 开口之后", "Piping Hot 里遇见 Piper 本人，眼前还没切到下一段。你会先注意什么？",
         [("把她说的情况听完", "s"), ("先顺着任务标记看接下来往哪儿走", "q")], "third"),
        ("Esther 进中枢", "Synth Headache 过后，Esther 出现在中枢。你还要去看下一项任务，会怎么安排？",
         [("先找 Esther，想听她之后说什么", "s"), ("先翻任务菜单，看看舰队准备去哪", "management_status_review")], "third"),
    ]),
    ("想过哪一站再回来", "在已解锁场景和资料中决定进度", [
        ("两个小组任务", "解锁了下一条行动记录，前一条还缺一份游戏资料。今晚只够跑一趟，你选哪个？",
         [("回上一条，把没找到的资料补上", "c"), ("先走新的一条，想知道故事到哪里了", "s")], "intel"),
        ("登上 Demetrius", "已经进入 Demetrius。游戏目标在前面，还有余裕看一眼舱室。你想怎么做？",
         [("先看一下这艘船和 Endeavor 的不同", "a"), ("继续按任务目标走，保持这段节奏", "q")], "campaign"),
        ("继续去采石场", "在 Endeavor 听到 Ancient Anomaly 要去采石场。你想先弄清哪件事？",
         [("多听一会儿说明，想知道这趟和前面有什么联系", "s"), ("打开行动卡，先确认任务和地点", "navigation_information_review")], "campaign"),
    ]),
    ("个人样子由你定", "用角色创建、外观配色与新样式比较取舍", [
        ("创建角色先看脸还是声音", "角色创建里可以选眼睛颜色，也可以改游戏角色音调。你会先调哪项？",
         [("先配眼睛颜色，让脸更合自己想象", "a"), ("先弄声音，觉得说话方式最像这个角色", "r")], "first"),
        ("一身能配三个部位", "头部、上衣、裤装都有刚拿到的选项，你会怎么搭？",
         [("挑看起来像一套的颜色", "a"), ("混几件不常放一起的看看", "i")], "earned"),
        ("第四补丁的服装图案", "外观列表多了新图案。你会马上换吗？",
         [("挑个新图案，下趟任务就穿上", "a"), ("还是穿原来的，先把新图案收着", "c")], "fourth"),
    ]),
    ("游戏资料放到什么时候看", "测现在了解剧情还是留待回顾", [
        ("序章拿到一份资料", "Banshee Down 里捡了一份剧情资料。回船之后，你想先做什么？",
         [("先看看资料说了什么", "s"), ("先去找已经标出来的船员，接着走主线", "q")], "intel"),
        ("Sleep Study 还差一份", "重玩 Sleep Study 时发现上次漏了一份资料。你接下来更想做什么？",
         [("在游戏允许的房间里多看一会儿", "c"), ("接着跑完熟悉的关卡，再决定要不要补", "pace_flexible")], "intel"),
        ("古遗迹故事两边对着看", "Deadly Descendants 的记录和更早拿到的资料像是有关。空下来你想怎么过？",
         [("把前后两份线索对着看", "p"), ("等完整看完剧情，再集中翻一遍", "s")], "intel"),
    ]),
    ("在板子上试自己的一套", "用天赋板、终局项目和结果测养成", [
        ("天赋板出现空位", "天赋板有个空位，出发前能改一次布置。你会怎么选？",
         [("补上一个已经玩顺的效果", "y"), ("放进没试过的效果，看看搭出来怎样", "b")], "earned"),
        ("天赋板能撤回", "已经打开天赋板，想改但还没定。你会怎么试？",
         [("反复用撤销和重做，比较两套放法", "creative_edit_trial"), ("保留熟悉的布置，想到了再改", "pace_flexible")], "fourth"),
        ("通关后看 Specialist", "通关后 Specialist 选项已经开了。下一局你选什么？",
         [("试 Specialist，想自己搭一套新组合", "b"), ("接着培养现在最常玩的职业", "g")], "official"),
    ]),
    ("结算页和休息的选择", "比较玩法模式、统计与已验证界面", [
        ("第一次完成挑战任务", "打过一次有额外条件的挑战后，结算页出来了。你会先看什么？",
         [("先看看挑战最后算没算完成", "f"), ("先确认这次带回了哪项新收藏", "c")], "earned"),
        ("Horde 波次进了记录", "已有一份 Horde 波次成绩。下次还有半小时，你想怎么玩？",
         [("再跑一次，看自己能不能多打一段", "k"), ("回原来的剧情，走完一条喜欢的任务", "s")], "third"),
        ("在结算页多留一下", "刚完成任务，结算页和新获得物品的提示都出来了。你更想怎么收尾？",
         [("先在结算页看看这一趟的结果", "game_recording"), ("回中枢，想看看下一步船员怎么说", "s")], "third"),
    ]),
    ("和角色的节奏多待一会", "比较手册、影片和显示", [
        ("设置里重看过场", "通关以后发现设置里可以重看部分过场。你打算先找哪段？",
         [("选自己还没想通发生了什么的那段", "s"), ("选舰船和镜头最有味道的一段", "a")], "fourth"),
        ("中枢的手册页", "在 Endeavor 的终端打开手册提示。你会先做什么？",
         [("挑正好想弄清的一条提示读", "management_status_review"), ("把终端关掉，想继续体验下一段", "q")], "fourth"),
        ("手柄镜头能放大角色", "用手柄玩过新版的话，配装页能放大角色了。你会先看什么？",
         [("拉近找头部和衣服的小细节", "a"), ("看完一眼就返回，想尽快开下一局", "pace_flexible")], "fourth"),
    ]),
    ("再挑一段过夜", "比较画面、难度偏好与可选多人菜单", [
        ("挑序章还是后面的任务", "想重玩一关，序章的殖民地与后面船舱都能选。今晚想去哪？",
         [("回序章，想看刚落地的环境", "a"), ("选后段那次，把没听明白的对白补上", "s")], "campaign"),
        ("看难度说明", "出发前打开游戏难度弹窗。你会按什么选？",
         [("选熟悉的一档，把时间留给这一章的故事", "pace_flexible"), ("试一次没过过的档，想看看自己熟练多少", "t")], "fourth"),
        ("快速游玩大厅", "过去用过快速游玩的人，看到公开和私人可选时怎么决定？",
         [("想和新同伴打个招呼，选公开", "o"), ("刚好约着熟人，只开私人房", "h")], "fourth"),
    ]),
    ("相同船路不同印象", "回顾游戏空间和声音", [
        ("从地表到地下", "想起 Rock Bottom 的矿区，最能记住什么？",
         [("从空旷地方转到矿道时的逼仄感觉", "a"), ("那次走下去，想看看深处是什么", "w")], "campaign"),
        ("古船的空间", "回想 Engineer 船，你更容易想到什么？",
         [("人类船上看不到的空间造型", "a"), ("它出现在这里跟整个故事有什么关系", "s")], "campaign"),
        ("走廊里的背景音", "想起那条船舱走廊，你更记得什么声音？",
         [("远处的声响让那段路有空间感", "a"), ("传来人声时想知道谁在说话", "r")], "fourth"),
    ]),
    ("哪个人和你记住的情节", "回顾实际剧情、结算后对话与团队", [
        ("Wrench 的那一段", "Power Problems 之后听 Wrench 说话，你更记得哪一部分？",
         [("从他嘴里听这一趟过后的感觉", "r"), ("这段话怎样把刚发生的事和下一关接起来", "s")], "third"),
        ("和 Piper 面对面", "回想在 Piping Hot 见到 Piper 说话，你先想到什么？",
         [("第一次不只在通讯里听见她", "r"), ("那一幕将失联的故事往前推了一步", "s")], "third"),
        ("上船后又见到 Esther", "后来在中枢见到 Esther 时，什么让你愿意多记一下？",
         [("她一路经历了什么", "s"), ("回到舰里后，周围慢慢能多认识几个人", "r")], "third"),
    ]),
    ("一路留下哪些东西", "回顾服装、收藏与任务结果", [
        ("攒了几顶帽子", "回想收过的帽子，你觉得哪件事更有意思？",
         [("试出喜欢的样子，经常戴着它", "a"), ("想把看到的不同造型都留一份", "c")], "earned"),
        ("设置里再看一遍", "你重看过过场的话，印象最深的用途是什么？",
         [("可以重听当时没完全听清的对话", "s"), ("能专心看看太空和舰船画面", "a")], "fourth"),
        ("那份收完的航程记录", "回想第一次把一章的几份资料补齐，哪一点更高兴？",
         [("散在不同任务里的事终于连起来了", "s"), ("知道这章游戏内的资料都已经留档", "c")], "intel"),
    ]),
    ("哪一个理由会带你回去", "比较复玩、职业和终章体验", [
        ("片尾后的 Endeavor", "打完 Reckoning 回到 Endeavor，最想记下什么？",
         [("队伍一路怎么从殖民地走到最后", "s"), ("终于把这条完整航程打通了", "q")], "campaign"),
        ("职业套装的成长", "回想第一次把喜欢的套装升了很多级，你更惦记哪点？",
         [("会觉得跟这一职业一起熟练起来了", "g"), ("想回去换个新职业，看看会不会有别的感觉", "t")], "earned"),
        ("和认识的人曾经开一局", "以前和朋友一起玩过本体，哪部分最让你想再约一回？",
         [("一起吐槽配色、人物和过场的感觉", "o"), ("拿同一趟熟任务试不同的职业配置", "b")], "official"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AFE2PS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AFE2P_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只取虚构战役记录、舱室、美术、游戏菜单、人物对话和角色外观。排除武器、现实行动、入侵、作战、实验操作和额外包。日后路线图、社区活动和在线匹配不作为默认。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="aliensfireteamelite2steam", title="异形：火力精英2", game_ids=["steam-3448650"],
    scope="Cold Iron Studios 与 Daybreak 的《异形：火力精英2》，Steam 原生 Windows 标准本体 2026 年 8 月 25 日发行，含 10 月 22 日第三补丁和 11 月 24 日第四补丁已经发布的普通功能。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文题名来自同 App 的 Steam 简中商品。任务和 NPC 使用已核实的英文名，配中文情境便于识别。",
        "全套主问题可按本体单人作答。第四补丁的快速游玩大厅选项及历史联机互动为换题，须实际体验。",
        "10 月补丁之后新角色可以直接进 Horde Mode；题中不把首发所需通关当成长期门槛。",
    ],
    modes=[dict(id='default', label="异形：火力精英2 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
