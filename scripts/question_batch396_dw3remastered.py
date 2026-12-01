"""Windows 正式版《真・三国无双２ with 猛将传 Remastered》专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DW3R_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "光荣特库摩 Steam 简中正式页",
           "https://store.steampowered.com/app/3841510/?l=schinese",
           "中文商品、英文许可同一产品、正式合辑内容、Windows 按键与 HDR/超宽。",
           "以本体为准；PC 上市亚洲日期为 2026-10-01，店面依时区显示 09-30。"),
    source("PLAY", "光荣特库摩简中本体玩法说明",
           "https://www.gamecity.com.tw/smusou2-re/sch/",
           "无双、自由、挑战、VS、营帐、经典与普通设置、分屏、紫鸾。",
           "准确使用中文名称。"),
    source("LAUNCH", "光荣特库摩正式发售公告",
           "https://www.koeitecmoamerica.com/news/witness-a-warrior-reignited-in-dynasty-warriors-3-complete-edition-remastered-out-now/",
           "Windows 正式发行、本地双人、原作和猛将传整合、紫鸾及新增剧情、设置可单项切换。",
           "欧/美标题中的数字 3 与本作亚洲编号 2 对应。"),
    source("PATCH", "光荣特库摩简中 1.1.0 公告",
           "https://www.gamecity.com.tw/smusou2-re/sch/update/",
           "新增 2P 操作设置，明确称重制额外章节为秘闻剧情；可关闭选定事件。",
           "改动为 2026-11-16 实装。"),
    source("EDIT", "光荣特库摩台湾官方本体玩法视频",
           "https://www.youtube.com/watch?v=dCqyQb9_IgU",
           "开场自选武将编辑及分屏呈现。",
           "配合正式版玩家实见核对。"),
    source("ACTUAL", "Windows 正式公开版玩家实录讨论",
           "https://steamcommunity.com/app/3841510/discussions/0/582809735588343440/",
           "实际看片头编辑与护卫名称；玩家提及五丈原。",
           "一手正式版记录。", "firsthand"),
    source("COSTUME", "XthemastaX Windows 本体全其他线结束记录",
           "https://www.youtube.com/watch?v=C5BnpSkdQ_U",
           "实际游戏结尾、特殊关与吕布服装、护卫色。",
           "玩家已在正式配发的 PC 版取得；题不提供具体解锁路径。", "firsthand"),
    source("CHIBI", "XthemastaX Windows 秘闻赤壁实录",
           "https://www.youtube.com/watch?v=mc3ZD9aAJWI",
           "魏传赤壁秘闻新版，保有部分可对照的台词。",
           "依据正式 PC 实录画面。", "firsthand"),
    source("LOOK", "TechRadar Windows Steam 实际体验",
           "https://www.techradar.com/gaming/dynasty-warriors-3-complete-edition-remastered-review",
           "无双个别结尾、四阵营、系统内独立选项、音乐与对话、南蛮形象。",
           "原生 Steam 玩家记录；不采用系列机制推断。", "firsthand"),
]


GROUPS = [
    ("今天看谁的故事", "在无双模式里先挑一个真实人物视角", [
        ("吕布的故事", "无双模式能选吕布的故事了，你想先做什么？",
         [("进去看看猛将传怎么写吕布", "r"), ("把上一次选的武将故事先走完", "q")], "STORE"),
        ("孟获和袁绍", "孟获和袁绍的无双路线都能选，你先开谁？",
         [("孟获，想看看南蛮在这作里的样子", "w"), ("袁绍，想看他这条线讲到哪里", "s")], "STORE"),
        ("紫鸾已出现", "紫鸾也出现在选人页了。你会现在试吗？",
         [("选他，想看起源主角放到这套新画面里", "i"), ("先用熟悉的无双2武将续故事", "r")], "PLAY"),
    ]),
    ("自由模式选什么", "以自己喜欢的地图和阵营组合玩一局", [
        ("自由异阵营", "进自由模式，同一关能换到原来敌对的一边。你怎么选？",
         [("选另一边，看看它会怎么演", "i"), ("站原来的阵营，补上次漏下的道具", "c")], "PLAY"),
        ("成长物带回来", "在自由模式拿到的成长道具能带去无双。你会先做哪件事？",
         [("回无双，看刚养的武将下一幕", "s"), ("再留一局自由，给另一位武将也攒点东西", "g")], "PLAY"),
        ("五丈原再走", "五丈原已在你的可选列表，你会什么时候重走？",
         [("现在换个人重走，想留意不同视角", "r"), ("先换一张没打开过的图", "w")], "ACTUAL"),
    ]),
    ("短时间想练什么", "用准确的挑战规则做个人选择", [
        ("二选一挑战", "挑战模式里只有时间玩一轮，你先点哪项？",
         [("神速，想刷一次自己的计时", "t"), ("连击，想试三分钟能把分抬多高", "k")], "PLAY"),
        ("猛攻重来", "猛攻结算刚超过你的上次纪录，你会接着干嘛？",
         [("再开一把，想看看还能进步多少", "t"), ("收下这次成绩，换一种挑战玩", "w")], "PLAY"),
        ("连击计时到头", "连击那局的三分钟到头了。你会怎么收尾？",
         [("看一眼最后的分数就去开剧情", "management_status_review"), ("用同一人再试一次，看看分怎样变", "f")], "PLAY"),
    ]),
    ("想用哪种感觉", "切换重制游戏系统和读档前的视觉设置", [
        ("更像原作", "第一次开重制版，系统里有普通和经典。你选哪套？",
         [("先用经典，找找以前玩二代的手感", "h"), ("先用普通，试一下重制的新选项", "i")], "PLAY"),
        ("单开一项", "你想试一个重制选项，也想保留经典的手感。你会怎么设？",
         [("维持经典大部分设置，只把想试的那一项打开", "y"), ("切成普通，先完整玩完一局感受变化", "i")], "LAUNCH"),
        ("PC超宽画面", "电脑支持超宽时，你会怎么调这作的画面？",
         [("用超宽，想看看一整幅关卡风景", "a"), ("留在自己玩得熟的画幅", "pace_flexible")], "STORE"),
    ]),
    ("营帐编辑", "不同美术和命名自由度", [
        ("护卫重新命名", "营帐里能给护卫改名。你准备怎么取？",
         [("一组名字用同一个自己熟悉的题材", "i"), ("每个人单独取，好记得谁是谁", "r")], "ACTUAL"),
        ("护卫颜色", "你已经在本体解锁护卫的新颜色。会现在换吗？",
         [("先换上看看和武将装束搭不搭", "a"), ("保持旧颜色，下回再试新搭配", "h")], "COSTUME"),
        ("吕布的新衣服", "本体已经拿到吕布那身额外服装。你想在哪试？",
         [("先去自由模式，挑张熟图看效果", "a"), ("带着它接着看吕布自己的剧情", "r")], "COSTUME"),
    ]),
    ("片头自选武将", "在可用的片头编辑内玩安排", [
        ("片头主角", "已经能编辑片头时，你最先想换谁？",
         [("让喜欢却没怎么出场的武将当主角", "r"), ("先把片头还原成熟悉的阵容看一遍", "h")], "EDIT"),
        ("跨势力片头", "编辑片头选出场武将时，你更想怎么配？",
         [("把原来不在一边的人放进同一段", "i"), ("选同一阵营的人，像给他们剪一版", "a")], "EDIT"),
        ("先补人再拍", "编辑片头时，你想放的武将还没解锁。你会怎么办？",
         [("先回无双，把那人解锁再来", "q"), ("先用现有角色做一版看看", "i")], "EDIT"),
    ]),
    ("同一屏怎么一块儿玩", "两人坐在电脑前选共同玩法", [
        ("分屏入门", "旁边的人第一次玩这份重制合集，分屏时你们先点哪边？",
         [("开自由模式，找一张两人想看的图", "o"), ("选无双模式，跟同一条剧情走", "s")], "PLAY"),
        ("本地VS选关", "本地两个人想玩一轮 VS。你更想选哪一局？",
         [("三骑讨虎牢，想试试看三名武将的规则", "b"), ("赤壁船上速讨，想来一局一对一的", "pace_flexible")], "PLAY"),
        ("第二个人的按键", "1.1.0 后能单独设 2P 操作。你们先做什么？",
         [("先让对方配顺手的键再进关", "o"), ("用现成的配置打一局，不顺再改", "t")], "PATCH"),
    ]),
    ("解锁后先看什么", "给最后的半小时挑一个重点", [
        ("魏传赤壁秘闻", "已经解锁魏传赤壁的秘闻了。你会现在进去吗？",
         [("这就进，想看重制版怎么讲赤壁", "s"), ("把手头旧故事讲完，再回来开它", "q")], "CHIBI"),
        ("无双新面孔", "无双打完一条路，列表多了新武将。你怎么收尾？",
         [("下一局就试新开的人", "w"), ("先把当前武将已经取得的东西理一遍", "management_status_review")], "PLAY"),
        ("特殊事件开关", "重走熟关前，系统能决定是否播放特定事件。你会怎么设？",
         [("开着，想再看看这关特有的演出", "s"), ("关掉，把注意力留给这关的游戏节奏", "t")], "PATCH"),
    ]),
    ("人物留下的印象", "回想正式版不同故事和装扮", [
        ("三国和其他", "通完一条无双路线后，你更想回头补哪一类？",
         [("另一个魏蜀吴人物的不同讲法", "s"), ("孟获那一侧，换一套人物与地图", "w")], "LOOK"),
        ("老台词", "在重制版听到老台词，什么最先让你留意？",
         [("角色有点直白的说话口气", "r"), ("一段话又把我带回某个熟悉场面", "h")], "LOOK"),
        ("紫鸾的感觉", "玩过这版的紫鸾后，哪边你会回想更多？",
         [("他作为外来人物站进二代的样子", "a"), ("这作多了另一种选人的机会", "w")], "LAUNCH"),
    ]),
    ("在地图留下的画面", "比较三国重制呈现、不同故事和过场", [
        ("南蛮那一幕", "玩过孟获线，你对哪样印象更深？",
         [("独有的象和南蛮场景", "a"), ("看到孟获那一边的无双故事收尾", "s")], "LOOK"),
        ("赤壁两种讲法", "本来那关赤壁、新的魏传秘闻都见过后，你更想重看什么？",
         [("新版本里换到另一边说出的台词", "s"), ("同一个地方用不同布置时的感觉", "a")], "CHIBI"),
        ("自由模式的假设", "玩过自由模式的另一方后，你觉得什么最有趣？",
         [("本会相遇的武将关系被翻了个面", "r"), ("重走熟地图，也还能看到没留意的地方", "w")], "PLAY"),
    ]),
    ("还会想刷什么", "回看挑战、进度和菜单收藏", [
        ("挑战留哪种记忆", "挑战模式里，哪种成绩最想留下来？",
         [("好几次才压下来的神速时间", "t"), ("连击局突然打出来的一次高分", "k")], "PLAY"),
        ("新武将列表", "无双路线结束回选人页，哪个瞬间更有意思？",
         [("某位角色突然从没开变成了能选", "c"), ("知道又能看一条他的个人故事", "r")], "PLAY"),
        ("护卫和装束", "试过改造型后，下回最想回看哪部分？",
         [("护卫换颜色后整个队伍的样子", "a"), ("自己取过的几个名字串成一组", "i")], "ACTUAL"),
    ]),
    ("重制之后最耐看", "回顾声音、分屏以及片头", [
        ("老音乐", "重制版里熟悉的旧配乐又响起来，你是什么感觉？",
         [("能接上当年刚进关的记忆", "h"), ("想挑另一关，看看哪首曲子更合画面", "a")], "LOOK"),
        ("片头完成后", "已经编辑过片头，哪种做法更想再试？",
         [("保持同一批人物，换几个出场位置", "i"), ("让刚解锁的武将当其中一个亮相的", "c")], "EDIT"),
        ("同屏玩完", "分屏玩过两种模式后，你更记得哪一局？",
         [("一起把一段无双故事玩完", "o"), ("在 VS 里终于有一个自己的分数", "k")], "PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DW3RS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DW3R_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只写武将视角、自由关卡的架空组合、片头编辑、营帐界面、挑战分数和本地分屏。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dw3remasteredsteam", title="真・三国无双２ with 猛将传 Remastered", game_ids=["steam-3841510"],
    scope="光荣特库摩 2026 年原生 Windows 正式集合版，英文 DYNASTY WARRIORS 3: Complete Edition Remastered。整合日文编号 2 本篇和 2 猛将传。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "重制追加紫鸾及秘闻剧情，题面在已能选择时才出现。分屏题以同一设备的两名玩家为前提。",
        "使用正式版已证实的离线体验，不引用独立体验版的关卡限制或后续联网预告。",
    ],
    modes=[dict(id='default', label="真・三国无双２ with 猛将传 Remastered · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
