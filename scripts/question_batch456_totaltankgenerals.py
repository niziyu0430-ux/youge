"""《全面坦克战略官》2023 Windows 正式本体题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("TTGEN_STORE", "本体简中 Steam 商店",
           "https://store.steampowered.com/app/1770050/Total_Tank_Generals/?l=schinese",
           "official_store", "完整简中名、原版战役人物、纪录片叙事、地图编辑器、Steam 创意工坊和图形自定义"),
    source("TTGEN_LAUNCH", "505 Games 本体正式发行",
           "https://steamcommunity.com/games/1770050/announcements/detail/3709317272431952546?l=english",
           "official_release", "2023-03-30 正式本体、六角格地图、历史背景"),
    source("TTGEN_WINTER", "正式 1.1 单场景与冬季更新",
           "https://steamcommunity.com/games/1770050/announcements/detail/3730710456356623880?l=english",
           "official_documentation", "库尔兰、阿尔卑斯、比利时与冬季风暴四个已发行独立场景"),
    source("TTGEN_RNG", "正式 1.2 设置与载入画面",
           "https://steamcommunity.com/games/1770050/announcements/detail/3699187161331844248?l=english",
           "official_documentation", "Easy / Alternate 随机设置在开场前选定，改动载入图、奖章顺序和地图显示"),
    source("TTGEN_ROM", "正式 1.3 的扩展隆美尔战役",
           "https://steamcommunity.com/games/1770050/announcements/detail/3648526737370671365?l=english",
           "official_documentation", "独立于旧隆美尔战役的10个场景与新奖章，马特鲁港、阿拉曼、卡昂等场景标名"),
    source("TTGEN_WORK", "同一产品 Steam 创意工坊",
           "https://steamcommunity.com/app/1770050/workshop/",
           "official_product", "创意工坊中的独立关卡和作者上传条目"),
    source("TTGEN_FILM", "已玩玩家对历史短片和编辑器的记录",
           "https://steamcommunity.com/profiles/76561198829691702/recommended/1770050/?l=schinese",
           "firsthand_gameplay", "三位将领战役前的历史短片与关卡概况；编辑器与创意工坊"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("three", "三个真实战役入口和选择动机", (
        ("巴顿、朱可夫和隆美尔的战役都能选，你先开哪条？",
         "巴顿，先看没了解过的章节|朱可夫，按时间补一段旧历史|隆美尔，看看一条线换过多少地方", "w s c", "TTGEN_STORE TTGEN_LAUNCH"),
        ("准备开新战役时，你会因为什么多停一会？",
         "先看将领故事，再选想跟的人|先浏览各线覆盖的年代和地图", "s y", "TTGEN_STORE TTGEN_FILM"),
        ("刚玩完一位将领的几个章节，空出一晚。你拿来做什么？",
         "把这位将领剩下的章节接完|换一位，看看开头怎样介绍他", "q w", "TTGEN_STORE"),
    )),
    ("films", "纪录片和关卡页实际顺序", (
        ("进入关卡前有一段历史短片，你还有半小时。你怎么用？",
         "先看完短片，把前因后果理顺|先体验关卡画面，回头再补介绍", "s t", "TTGEN_STORE TTGEN_FILM"),
        ("短片里出了陌生地名，接下来就能看到游戏地图。你先看什么？",
         "留意短片用地图解释哪里|看看六角格画面画出了哪些地标", "p a", "TTGEN_STORE TTGEN_LAUNCH TTGEN_FILM"),
        ("重开熟悉的战役章节，你要不要再看历史介绍？",
         "看，这次补上第一次漏听的内容|直接读关卡页上写的目标", "s q", "TTGEN_STORE TTGEN_FILM"),
    )),
    ("variant", "1.3 完整扩展与旧版的实际区分", (
        ("已经玩过旧隆美尔战役，1.3 扩展多出一条路线。你先选哪章？",
         "先开扩展里以前也见过的章节|直接看新增的卡昂", "t w", "TTGEN_STORE TTGEN_ROM"),
        ("扩展战役里有马特鲁港和第一次阿拉曼。你怎么排？",
         "按菜单顺序，一章一章接着看|先开一直想了解的阿拉曼", "y s", "TTGEN_STORE TTGEN_ROM"),
        ("打开两条隆美尔战役列表，看到有同名章节。你最想比什么？",
         "旧版和扩展章前说明变了什么|两边的奖章和进度怎么列", "p c", "TTGEN_ROM TTGEN_RNG"),
    )),
    ("single", "1.1 已发行的单场景", (
        ("今晚只想玩一关，《冬季风暴》和《阿尔卑斯之战》都能开。你想看哪种？",
         "先看看冬季风暴那张图的氛围|去阿尔卑斯看看不同的山地布景", "a w", "TTGEN_WINTER"),
        ("单场景页面有几张没碰过的图。你怎么挑？",
         "先看短片或简介里最陌生的地名|按公布顺序，把 1.1 新场景都试一遍", "w c", "TTGEN_WINTER TTGEN_STORE"),
        ("已经有想接的战役存档，也看到比利时单场景。你先开哪个？",
         "先接起旧战役的章节|单开比利时，看看场景有何不同", "q w", "TTGEN_WINTER TTGEN_STORE"),
    )),
    ("settings", "开局前固定的游戏随机选项", (
        ("开关卡前可以换随机设置，中途就不能换。你怎么选？",
         "留着顺手的设定，专心体验这一章|试一次另一种设置，之后再比较", "f i", "TTGEN_RNG"),
        ("进单场景前第一次看到 Easy 和 Alternate。你要先做什么？",
         "读清两项说明再决定|先用默认值走完一个旧场景", "p t", "TTGEN_RNG"),
        ("换完随机设置后准备重开，你把这次体验放到哪？",
         "同一关，比较两个设置的整体反馈|没玩过的一关，把这次当新体验", "f w", "TTGEN_RNG TTGEN_WINTER"),
    )),
    ("medals", "战役奖章页和章节目标", (
        ("一章结束拿到奖章，下一章已经能开。你先做什么？",
         "翻一下这章的奖章目标|直接接着看下一段历史", "c s", "TTGEN_RNG TTGEN_ROM"),
        ("1.3 扩展有独立的奖章。你重玩时想优先做什么？",
         "补上一枚自己还没拿到的章|去未看的章节了解新场景", "c w", "TTGEN_ROM"),
        ("巴顿战役还有几章没看，也有一章想把成绩做完整。你今天挑哪边？",
         "继续玩新章|重开旧章，把当前目标做完", "w k", "TTGEN_STORE TTGEN_RNG"),
    )),
    ("editor", "只写地图编辑器的可分享布景", (
        ("要用编辑器做一张六角格图，你会先做哪件事？",
         "用地形画出想讲故事的地点|先定是一张独立图还是连续章节", "a y", "TTGEN_STORE TTGEN_LAUNCH"),
        ("场景地图已经有大致地图，创意工坊也有别人的成品。你先做什么？",
         "挑一张别人的图看作者怎么布景|多花时间把自己的地图做出风格", "w a", "TTGEN_STORE TTGEN_WORK"),
        ("编辑器做完一张图，你会怎么处理？",
         "留着再加几个自己喜欢的景物|放到工坊和玩家交流", "a o", "TTGEN_STORE TTGEN_WORK"),
    )),
    ("screen", "不同地貌进场图和界面反馈", (
        ("1.2 后不同地貌会换载入图。开新章节时你先留意什么？",
         "看画面有没有想记住的地貌|等进图后对照章节面板", "a q", "TTGEN_RNG"),
        ("同一张图刚载入，你习惯先看哪一边？",
         "先扫一眼整幅六角格布景|先看菜单怎样列着这一章的目标", "a y", "TTGEN_STORE TTGEN_LAUNCH"),
        ("在关卡列表看到两张以前玩过的图。你愿意先重开哪张？",
         "布景细节更多的那张|对照以前完成情况最方便的那张", "a g", "TTGEN_STORE TTGEN_RNG"),
    )),
    ("historymemo", "三线历史与制作记忆", (
        ("回想三条原战役，你想把什么讲给没玩过的人？",
         "哪位将领的经历最有意思|不同年代的场景转得有多快", "s w", "TTGEN_STORE TTGEN_FILM"),
        ("聊到纪录片式的战役过场，你更容易记住什么？",
         "一段短片怎样交代前因|进关后能认出短片里提过的地名", "s p", "TTGEN_STORE TTGEN_FILM"),
        ("回忆某张战役地图时，你最先想到什么？",
         "六角格画出来的地貌|历史简介给这处地方带来的印象", "a s", "TTGEN_STORE TTGEN_LAUNCH"),
    )),
    ("newmemo", "正式单场景和扩展包的体验差异", (
        ("扩展隆美尔给你留下的哪类印象最深？",
         "旧章节有新面貌|看到原来没有的地名", "f w", "TTGEN_ROM"),
        ("回想独立场景和连续战役，你更喜欢哪种安排？",
         "抽一晚进去看完一张单图|连续几晚跟着同一条历史线", "h s", "TTGEN_STORE TTGEN_WINTER"),
        ("跟别人推荐一处 1.3 新场景时，你最想怎么讲？",
         "讲那一段历史开场|讲新地图为什么好看", "s a", "TTGEN_STORE TTGEN_ROM"),
    )),
    ("creationmemo", "收藏、编辑器和工作坊的回顾", (
        ("在创意工坊看过图后，哪种东西更想记下来？",
         "有意思的地形和场景装饰|值得留着自行重走的一组关卡", "a c", "TTGEN_STORE TTGEN_WORK"),
        ("对这款地图编辑器，你最想留下哪一项？",
         "自己的第一张完整地图|几个别人做得很有意思的地图", "b w", "TTGEN_STORE TTGEN_WORK"),
        ("见到有趣的自制图，你更乐意怎么记住它？",
         "记下作者，找他的下一张|想想哪些画面能给自己启发", "o b", "TTGEN_STORE TTGEN_WORK"),
    )),
    ("lastlook", "回顾成就和后续探索", (
        ("隔段时间再打开游戏，你先翻什么？",
         "上次留下的奖章页|还有哪些历史场景没看", "c w", "TTGEN_STORE TTGEN_ROM TTGEN_RNG"),
        ("如果只挑一条线重回，你最在意它还有什么可玩？",
         "继续看看纪录片和人物经历|换一处地貌，拿不同的画面感", "s a", "TTGEN_STORE TTGEN_RNG TTGEN_FILM"),
        ("玩完几条线，你最想接着填哪块空白？",
         "把没见过的场景开一遍|把几枚漏掉的章节奖章补上", "w c", "TTGEN_STORE TTGEN_ROM TTGEN_WINTER"),
    )),
]


PACKS = [pack(
    "totaltankgeneralssteam", "全面坦克战略官", ["steam-1770050"],
    "Noobz From Poland / 505 Games Steam Windows 本体，确认 1.3 正式更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("依据本体历史纪录片、战役和单场景页面、地图编辑器和已发布更新。题设只使用游戏菜单、历史背景、收藏、地图布景、非行动性的界面和设置。",),
)]
PACKS[0]['sources'] = SOURCES
