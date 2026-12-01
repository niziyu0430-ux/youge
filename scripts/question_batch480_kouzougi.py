from question_authoring import SIGNALS, pack


PREFIX = "KOU480"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "开发者简中 Steam 店页", "https://store.steampowered.com/app/3829880/Touhou_Kouzougi__Flickerframe_Shutter_Festival/?l=schinese", "official_store", "题名、Windows、鸦天狗射命丸文、照片得分、委托能力、画廊与声音。", "明确为已公开同人新作，不混文花帖或旧作。"),
    reference("version", "正式 Windows 公版记录", "https://steamdb.info/app/3829880/depots/", "community_reference", "默认公开 26818549 及 2025-09-05 发售。", "区分过往 1.51a。"),
    reference("new", "开发者十三幕和辅助模式公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1819386365091087", "official_documentation", "十三幕 12 场、Ichika、新音乐和技能、选择场景时开启辅助。", "不写精确按键或已过时分数。"),
    reference("a", "开发者补丁 1.51a", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1819386365109405", "official_documentation", "增加 32 个回放槽、十三幕成就、修正音效。", "现版保留回放与成就。"),
    reference("b", "开发者补丁 1.51b", "https://steamdb.info/patchnotes/26818549/", "official_documentation", "现行 Windows 版本，移除 Intense Shot 加分。", "旧照片计分不复述。"),
    reference("patch", "开发者回放与委托技能更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1809869180142898", "official_documentation", "可保存回放、按原来配置的委托技能复演，不同阶段技能效果不同。", "仅基于正式界面。"),
    reference("bg", "开发者浅色背景补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1809869180164066", "official_documentation", "浅背景、回放保存按钮。", "不问选项旧标签。"),
    reference("lang", "开发者设置及角色本地化补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1811138915358869", "official_documentation", "游戏语言可选、简中人名译法。", "以现版语言操作为准。"),
    reference("change", "开发者按键映射补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1809869180069134", "official_documentation", "有输入改键菜单。", "具体弹幕角色招式不涉及。"),
    reference("act1", "THBWiki：官方汉化合作者的第一幕名称与截图", "https://thwiki.cc/%E6%9D%B1%E6%96%B9%E5%85%89%E5%83%8F%E5%84%80_%EF%BD%9E_Flickerframe_Shutter_Festival./%E7%AC%A6%E5%8D%A1/Act_1", "community_reference", "斯兹美、雪村布返、斯卡特尔、铃木茁和第一幕符卡、照片需求及评价。", "翻译和场景与实录交叉验证。"),
    reference("record", "PC 教学与第一至十二幕实机", "https://www.youtube.com/watch?v=iEs_bqFbbQg", "firsthand_gameplay", "教学在第一幕前，逐幕拍摄、菜单与头几场操作。", "不以旧录像核当前平衡数值。"),
    reference("frame", "官方游戏截图：相框和照片计分", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3829880/5192ee93dd5e800e8176a13c46fce6621a4bf3bf/ss_5192ee93dd5e800e8176a13c46fce6621a4bf3bf.1920x1080.jpg", "official_documentation", "相机电量、取景框、已拍照片堆、照片计分。", "只取界面，现版分数按补丁。"),
    reference("menu", "官方简中画面：章节选择", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3829880/c38736ad5cd7e7f9d9e43b5d60d0e8b02356743f/ss_c38736ad5cd7e7f9d9e43b5d60d0e8b02356743f.1920x1080.jpg", "official_documentation", "章节选择、铃木茁委托人与射命丸文评价、图片缩略。", "不猜自动解锁条件以外的限制。"),
    reference("colors", "官方游戏截图：彩色图案", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3829880/1ac0851979a5eae23ae2b5fc8c11f8235031b2c2/ss_1ac0851979a5eae23ae2b5fc8c11f8235031b2c2.1920x1080.jpg", "official_documentation", "不同颜色的符卡图形、取景与堆叠照片。", "不假定具体分数能重复。"),
    reference("talk", "官方简中画面：户外交谈", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3829880/bd59988a4dcd340b1769cdc09cd287429dd080c9/ss_bd59988a4dcd340b1769cdc09cd287429dd080c9.1920x1080.jpg", "official_documentation", "三位角色在绿色区域的对白、背景、取景框。", "未证实对话选项不用。"),
]


SLOTS = [
    ("相机在教学里怎么试", "用摄影基准和画面注意力形成直接选择。", [
        ("教学里相机充好了，符卡角色已经入框。你会什么时候拍？", "record frame",
         [("先拍一张，确认照片能不能算", "f"), ("等图案铺开一点，再按快门", "a")]),
        ("刚开始练照片，你觉得要先熟悉什么？", "record frame",
         [("先盯着相机何时充满", "t"), ("先试人物站在相框的哪个位置好看", "i")]),
        ("开始第一幕前，章节页有铃木茁的说明。你先怎么做？", "menu act1",
         [("读一下委托人说的话", "o"), ("先开第一场试着拍一张", "g")]),
    ]),
    ("在第一幕给谁拍", "用确切符卡和照片数设置真实小目标。", [
        ("早期拍到斯兹美的“西番莲发芽”后，你想做哪件事？", "act1 record",
         [("再来一次，把花形拍得更全", "a"), ("先推进，看看下一场换谁", "g")]),
        ("雪村布返的“艺术冬眠”刚过，你还想待在这一场吗？", "act1 record",
         [("再拍一轮，看拍出的图案会不会变", "i"), ("继续往下拍别的角色", "w")]),
        ("斯卡特尔第一场要交三张。第二张已经拍好。你会怎么拍最后一张？", "act1 frame record",
         [("有清楚的取景就先交齐", "q"), ("等更有意思的一整圈图案", "a")]),
    ]),
    ("照片分数和新场", "把实装照片堆、结算区别于新的一场。", [
        ("左边已经叠起好几张照片，有一张分不高。你怎么处理这场？", "frame colors store",
         [("再试一遍，换角度补分", "k"), ("张数够就先开下一场", "g")]),
        ("看到“艺术细雨”需要四张。你第一次会怎么定目标？", "act1",
         [("先交齐这四张", "q"), ("给自己留一张专门试构图", "i")]),
        ("拍完“自然宇宙倒退”，你接下来想看什么？", "act1 store menu",
         [("看看这一场拍得最高的照片", "k"), ("回章节页看有没有新内容", "w")]),
    ]),
    ("委托人和摄影能力", "比较打开委托能力和延续手里的习惯。", [
        ("第一幕出现铃木茁这位委托人。你碰到他的说明时先看什么？", "menu act1 patch",
         [("先读他的评价", "o"), ("先看这幕的委托技能怎么选", "b")]),
        ("开出一个没用过的委托能力。你准备到哪试试看？", "store patch record",
         [("回已过的熟场练一遍", "t"), ("进新场，用一次就知道效果", "i")]),
        ("可选技能已经多了一项。选场开拍前，你怎么做？", "patch store",
         [("保留顺手的配置，把这场先过了", "q"), ("换刚解锁的一项玩一遍", "i")]),
    ]),
    ("花时间存一份回放吗", "直接问结果文件与当前体验的可选动作。", [
        ("第一幕刚过一场，照片前后差得挺多。你会怎么留这趟？", "a patch frame",
         [("存回放，之后看看两张差在哪", "p"), ("不用停在这儿，继续下一场", "g")]),
        ("你有两趟回放，只想先重看一份。怎么挑？", "a patch",
         [("看自己最满意的那次构图", "a"), ("看最后才拍齐张数的那次", "t")]),
        ("结算时能保存回放。这个场景过得出乎意料，你会做什么？", "a bg",
         [("留一份，以后翻翻那次怎么拍的", "c"), ("直接开下一场，趁手感还在", "f")]),
    ]),
    ("辅助和界面怎么用", "问题来自已经发行的设置和独立场景 UI。", [
        ("选场时看见辅助可用，前一幕卡了挺久。你怎么开这一场？", "new",
         [("开辅助，把接下来的画面看过", "s"), ("保持现在的模式，多练几趟", "t")]),
        ("画面有时看不清游戏里的取景框。你想先试什么？", "bg frame",
         [("换成浅背景，看框是否好找", "y"), ("保持画面，把这一段拍完再说", "a")]),
        ("刚到教学，发现拍照键不合手。你现在怎么办？", "change record",
         [("改成自己顺手的键，再进教学", "y"), ("按默认键试完第一轮", "t")]),
    ]),
    ("章节之外多看一眼", "比较章场推进、画廊和稀有但可换的后段剧情。", [
        ("过完一两个场景，画廊已经有角色立绘。你怎么安排？", "store act1",
         [("先看看刚遇上的角色资料", "o"), ("先回章节选择，继续拍下一场", "g")]),
        ("章节页能看到不同图片。你想先了解哪边？", "menu store",
         [("读委托人给这一幕的介绍", "s"), ("打开画廊，找见过的角色", "c")]),
        ("十三幕的新委托已经出现。你想先做什么？", "new store",
         [("接新单，看看以前的委托人站进镜头", "w"), ("先回早期补几场没拍好的照片", "k")]),
    ]),
    ("停一下还是连着拍", "在可见场次、色彩和摄影成果间选择。", [
        ("在“夏季风铃木收获”拍完第一张。你打算接下来怎么拍？", "act1 frame",
         [("等下次相机满了就把张数补完", "q"), ("留点时间，等风铃木图案更好看", "a")]),
        ("到了第一幕结束时，你今天只想再玩一场。选哪边？", "record act1 menu",
         [("重拍第一幕最不满意的一张符卡", "k"), ("选新开的那幕先看一眼", "w")]),
        ("打一场后看到另一种颜色的图样有点新鲜。你更想怎么办？", "colors frame store",
         [("回到同场，为它另留一张照片", "c"), ("往下一场看看还有什么样式", "w")]),
    ]),
    ("第一眼记得什么", "用官方截图及前幕具体记忆找视觉和成长偏好。", [
        ("回想开场，你最容易记住哪种反应？", "record frame",
         [("屏幕一侧开始叠起自己拍的照片", "f"), ("头一次把几圈彩色图样塞进取景框", "a")]),
        ("第一幕里你还记得哪张符卡最清楚？", "act1",
         [("斯兹美的“西番莲发芽”", "a"), ("雪村布返的“艺术冬眠”", "s")]),
        ("想起铃木茁的那幕，你最在意什么？", "menu act1",
         [("委托人和射命丸文在章页说的话", "o"), ("继续过场时自己拍得一张比一张稳", "t")]),
    ]),
    ("自己最享受哪种拍法", "通过实装充能和记分回顾动作感受。", [
        ("第一次拍齐场景规定的张数，哪部分最爽？", "frame record act1",
         [("最后一张落进左边的照片堆", "f"), ("结算发现还有一张比自己预想的好", "k")]),
        ("回想刚会看相机电量时，你更有印象的是哪一步？", "frame record",
         [("快门能按的时机总算摸熟了", "t"), ("抓到自己想拍的一整圈图案", "a")]),
        ("再想起第一幕五张那一场，什么更让你想重来？", "act1 record",
         [("能不能把五张都拍得更好", "k"), ("有没有没试过的取景办法", "i")]),
    ]),
    ("最愿意再打开哪个菜单", "用分别可在早期或完成后体验的功能作回顾。", [
        ("回想第一幕过后，你更乐意停在哪个界面？", "store act1 menu",
         [("画廊里刚见过的角色立绘", "a"), ("选场时的委托评价和比赛进度", "g")]),
        ("存过回放以后，你什么时候最愿意翻它？", "a patch",
         [("想重看最满意的画面时", "c"), ("想知道哪个点拍慢了时", "p")]),
        ("更熟悉这作之后，你记得哪种调整更有用？", "change bg new",
         [("换合手的按键", "t"), ("换看得清楚的背景", "y")]),
    ]),
    ("印象留在祭典哪边", "以同人演出、图鉴和补章作不同层面的回忆。", [
        ("聊起这场祭典，你会先提哪种特别的地方？", "store talk",
         [("普通对白里能认出不同的同人角色", "o"), ("祭典、图案和音乐凑在一起的感觉", "a")]),
        ("从画廊看早期的角色，你更爱留意哪里？", "store menu act1",
         [("角色立绘跟场内的小图有多不同", "a"), ("读几个委托人以前是什么样", "s")]),
        ("玩到十三幕以后，你最想再看哪一部分？", "new a",
         [("以前的委托人换到镜头里当模特", "o"), ("新一幕的音乐和符卡画面", "a")]),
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
            'interpretation_boundary': "只围绕射命丸文的符卡照片、虚构委托、图鉴、设置和回看做题。比赛和相机操作只适用于本游戏。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-flickerframe-festival", "东方光像仪　～ Flickerframe Shutter Festival", ["steam-3829880"],
    "东方同人作品《东方光像仪　～ Flickerframe Shutter Festival》Steam Windows 版（App 3829880，2025-09-05，正式 Build 26818549 / 1.51b）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("使用官方简中和参与角色汉化的 THBWiki 对照。前 1 至 3 场及设置保留为后段替换。",
           "13 幕与辅助模式已随免费补丁进入本体。1.51b 删除的 Intense Shot 计分项不用于问题。",),
)]
