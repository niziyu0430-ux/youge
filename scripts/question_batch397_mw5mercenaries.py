from question_authoring import SIGNALS, pack


PREFIX = "MW5M"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 本体商店", "https://store.steampowered.com/app/784080/MechWarrior_5_Mercenaries/?curator_clanid=40607768&l=schinese", "official_store", "Windows、单人、原版战役、各 DLC 独立及 Steam 语言。", "本体简体中文商店页不代表客户端有简体中文。"),
    reference("BUILD", "SteamDB depots", "https://steamdb.info/app/784080/depots/", "community_reference", "公开 Windows 构建和日期。", "SteamDB 转录 Steam 分发索引，只用于定位 build。"),
    reference("NAME", "3DM 简体中文首发报道", "https://www.3dmgame.com/news/202103/3809884.html", "community_reference", "中文惯用名《机甲战士5：雇佣兵》。", "只确定称谓，不作为机制证据。"),
    reference("GAME", "Piranha 本体玩法", "https://mw5mercs.com/game", "official_documentation", "原本剧情、机甲型号与内天体星区、公司声望、机师和即时行动。", "不同星球地貌及视角属于虚构游戏场景。"),
    reference("STORY", "Piranha 官方开场世界观", "https://mw5mercs.com/news/2019/11/12-mechwarrior-5-origins", "official_documentation", "尼古拉·梅森与骑兵团设定。", "短篇只支持人物背景，题面并未要求阅读。"),
    reference("OPEN", "Baradul 的 2019 Windows 本体开场实录", "https://www.youtube.com/watch?v=SGeJZjXe_RI", "firsthand_gameplay", "父亲与梅森、百夫长机甲、舰内人物和早期首次经营。", "历史无 DLC 的开场，仅用来互证剧情和初始机体。"),
    reference("MECH", "官方手册第 15–18 页：机库和工单", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=15", "official_documentation", "活动存储、冷藏仓、涂装、维修菜单与工单规则。", "冷藏仓升级保留起自 2026 年 10 月更新，题面不假定保留细项。"),
    reference("WORK", "官方手册第 18 页：工单", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=18", "official_documentation", "工单时间、项目、取消及全额退款。", "只谈游戏工单。"),
    reference("MAP", "官方手册第 20–21 页：星图", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=20", "official_documentation", "工业枢纽虚线、市场图标、跳跃和中立星系。", "仅使用游戏星图和游戏计费。"),
    reference("REL", "官方手册第 14 页：阵营", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=14", "official_documentation", "各家族、好感和市场差异。", "不把公司等级和单个阵营好感混同。"),
    reference("CREW", "官方手册第 22 页：机师名册", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=22", "official_documentation", "招募与现有名册、工资、能力值和成长上限。", "不依赖扩展学院或额外属性。"),
    reference("JOB", "官方手册第 24–25 页：委托与谈判", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=24", "official_documentation", "普通、战役和高报酬支线的标志、Ryana 来信、合同谈点和可选游戏条款。", "不涉及委托内的实战或过程。"),
    reference("PAINT", "Piranha 基础涂装历史更新", "https://mw5mercs.com/news/2020/01/25-mw5-mercs-patch", "official_documentation", "即时行动涂装窗口、阵营配色的三种色槽、可在冷藏仓出售。", "2020 官方发布记录，不推定每种后来的额外花纹免费。"),
    reference("CAM", "官方手册第 4 页：相机键位", "https://static.mw5mercs.com/docs/MW5Mercs_Game%20Manual.pdf#page=4", "official_documentation", "Windows 机舱与外部视角切换。", "题面没有按键或任何瞄准操作。"),
    reference("FALL", "Piranha 2026 年 10 月 6 日已发布更新", "https://mw5mercs.com/news/2026/10/203-ashes-and-ascension-available-now", "official_documentation", "机师悬浮信息、冷藏仓保留升级和本体机型变体。", "发布文同时含 DLC 条目。题面没有用新增付费战役和额外开局。"),
    reference("DB", "Piranha 2026 年 5 月 26 日已发布更新", "https://mw5mercs.com/news/2026/05/189-chaos-reign-available-now", "official_documentation", "顶部图鉴、已确认机体的星图数量、即时行动选年份。", "只用正式更新共有界面，不用 Chaos Reign 的任务和机体线索道具。"),
    reference("PATCH", "Piranha 2026 年 10 月维护", "https://mw5mercs.com/news/2026/10/204-ashes-and-ascension-patch-notes-preview", "official_documentation", "核对当前发行时点和补丁的本体与 DLC 分列。", "不凭预告单独确定已实装。Steam 公共构建另核。"),
]


SLOTS = [
    ("星图行程", "从新鲜感、故事目标与提前规划中选当前最想做的事。", [
        ("还没跳往下一颗星，旁边的工业区亮了英雄机甲标。你往哪去？", "MAP JOB",
         [("拐过去看那台机甲", "c"), ("顺着星图标记找剧情委托", "s")]),
        ("星图上有个陌生小星系，周围没接委托的图标。你要绕过去看看吗？", "MAP",
         [("绕去看看地图边上有什么", "w"), ("直接跳到已经选好的工业区", "y")]),
        ("在星图上一口气点了几跳，旅程拉长了。你想继续怎么走？", "MAP CREW",
         [("确认这一段，去原定目的地", "q"), ("先改成短程，留些时间和预算", "y")]),
    ]),
    ("接哪份工作", "区分追个人故事、处理当前安排与追求明确进度。", [
        ("芮安娜发来新传讯，脚下这个星系也有普通委托。你先接哪边？", "JOB",
         [("开芮安娜的传讯，接着看故事", "s"), ("先接眼下这份普通委托", "q")]),
        ("合同页同时有高报酬支线和立刻能接的常规单。你先做哪个？", "JOB",
         [("跑一趟高报酬的专名支线", "s"), ("就近把手头的常规单做了", "q")]),
        ("刚攒够公司声望，星图多了条主线。你想立刻启程吗？", "JOB MAP",
         [("去主线标出来的新星系", "s"), ("先在附近把几张工单排好", "y")]),
    ]),
    ("谈委托报酬", "区分眼下周转、藏品期待与经营风险偏好。", [
        ("季度账单快来了，谈判点还能加一项。你加在哪？", "JOB CREW",
         [("加现金报酬，留够发薪的钱", "y"), ("加回收份额，看看能不能带回新机甲", "c")]),
        ("账上还有余钱，委托谈判只差最后几点。你想换成哪项？", "JOB",
         [("加修理补偿，给这单留点余地", "y"), ("多加现金，早点存够下一台机甲", "g")]),
        ("芮安娜那条主线已经开了，附近阵营也给了好谈的单。你先挑哪份？", "JOB REL",
         [("先跟熟悉的雇主把声望做上去", "g"), ("去看梅森这条线下一步去哪", "s")]),
    ]),
    ("机库排期", "在游戏维护支出、熟悉机体和周转时间之间取舍。", [
        ("机库有台舍不得卖的旧机甲，放在活动库要付季度费用。你留在哪？", "MECH FALL",
         [("挪进冷藏仓收藏", "c"), ("照付维护费，让它随时能用", "g")]),
        ("维修报价上浮，星图旁边就是工业枢纽。你在哪里开工？", "MECH MAP",
         [("现在修，照原定行程往下走", "q"), ("跳去工业枢纽再修", "y")]),
        ("才排好的机库工单比预想中久。还在进行时，你会怎么处理？", "WORK",
         [("留着工单，等它按原安排做完", "g"), ("取消退款，把经费挪给眼下的需要", "y")]),
    ]),
    ("市场买卖", "根据游戏内物品偏好和公司用途决定怎么花钱。", [
        ("市场有台标着稀有的机体，也有台平常但便宜的。预算只能买一个。", "MAP GAME",
         [("买稀有那台，带回机库看看", "c"), ("买便宜那台，把钱留给公司周转", "y")]),
        ("冷藏仓摆了两台同型号机甲，最近还要付机师工资。你会怎么办？", "PAINT CREW",
         [("卖一台，腾出预算", "y"), ("都收着，日后再比较两台的版本", "c")]),
        ("星图上的英雄机甲比预期贵，你也快存够一直想买的常规款。怎么买？", "MAP GAME",
         [("改买偶遇的英雄机甲", "c"), ("继续存，等自己看中的机体", "g")]),
    ]),
    ("招募和成长", "判断喜欢培养熟人、观察反馈还是迅速获得现成人手。", [
        ("工业枢纽来了两名机师，一个现在评分高，一个上限高。你只招一位。", "MAP CREW",
         [("招现在评分高的，让他直接进班底", "q"), ("招上限高的，愿意多带他一阵", "g")]),
        ("公司预算够多请一位，也够继续养现有名册。你怎么分这笔钱？", "CREW",
         [("给名册添一位候补", "y"), ("留给老班底，继续看他们成长", "g")]),
        ("一份委托刚结束，你想在舰上先打开哪个页面？", "CREW JOB",
         [("看机师这次涨了哪些数值", "f"), ("接着看刚出现的传讯", "s")]),
    ]),
    ("涂装和看机体", "区分配色表达、保留熟悉外观和观察场景。", [
        ("新买的机甲进了涂装室，现成的阵营配色也挺好看。你怎么涂？", "PAINT MECH",
         [("用现成阵营色，让它保留来历", "r"), ("把三层颜色改成自己的搭配", "a")]),
        ("同型号两台机甲一起进机库。你希望它们看起来像一对吗？", "PAINT MECH",
         [("换成一套配色，远看就知道是一家", "a"), ("各涂各的，一眼分出两台", "i")]),
        ("刚做完涂装，回到机舱看不见整台机甲。你想先怎么试？", "CAM MECH",
         [("切外部视角看看配色", "a"), ("留在机舱，看熟悉的仪表和窗景", "r")]),
    ]),
    ("即时行动与档案", "观察愿意动手体验、追逐故事或钻进索引。", [
        ("只有半小时，停在主菜单。你会进即时行动，还是接着公司的进度？", "GAME",
         [("开一局单独的即时行动", "i"), ("读战役档，继续经营梅森的公司", "s")]),
        ("星图上多了几个已辨认机体的数字。等工单的空当，你先点哪？", "DB MAP WORK",
         [("去顶部图鉴翻刚认出的型号", "c"), ("继续看星图，找没去过的工业枢纽", "w")]),
        ("即时行动可以挑年份。准备新开一局时，你想试哪一边？", "DB GAME",
         [("换个年代，看看可选环境里的变化", "i"), ("留在眼熟的年代，再玩一次自己喜欢的设定", "r")]),
    ]),
    ("梅森的公司", "从叙事、对角色的认同和经营成就中找到记忆点。", [
        ("回想开场那台百夫长，你最记得它的哪一点？", "STORY OPEN",
         [("最先和父亲一起试机的那段", "s"), ("后来在自己机库认出它的样子", "c")]),
        ("刚接手骑兵团那段，你更记得舰内谁在做什么？", "OPEN JOB",
         [("芮安娜在讲下一份工作", "s"), ("法哈德在帮忙把旧机体修回来", "r")]),
        ("回想骑兵团慢慢站稳脚跟，你更舍不得哪类回忆？", "GAME JOB CREW",
         [("芮安娜传来新线索，能再往下追", "s"), ("机师名册和机库从空到满", "g")]),
    ]),
    ("外观和世界", "从实有的机甲、窗景与地图表现选择印象最深一景。", [
        ("第一次从机舱切到外面，是哪边更让你记得机甲有多大？", "CAM GAME",
         [("窗框和仪表里看出去的距离", "r"), ("外部镜头里机甲和地面的对照", "a")]),
        ("回忆走过的几颗星球，你脑子里先浮出什么？", "GAME MAP",
         [("某颗行星迥异的地貌", "w"), ("星图上工业枢纽连起的虚线", "y")]),
        ("想到在整备菜单停留的时候，你更愿意回去看哪一页？", "MECH DB",
         [("把自己调过色的机甲再转着看看", "a"), ("翻图鉴，比一比同系机体的外形", "c")]),
    ]),
    ("公司的进展", "看玩家是记人、看成长，还是把过程化为经营回忆。", [
        ("打过一段战役再看名册，哪种进展最让你有感觉？", "CREW",
         [("老机师慢慢把能力条练上来", "g"), ("新面孔变多，公司总算像支队伍了", "o")]),
        ("回想好感不错的一家，你更在意游戏给的哪种变化？", "REL JOB",
         [("下一单能把条件谈得更从容", "y"), ("到了他们的地盘，市场有不同型号可看", "c")]),
        ("想起账户终于宽裕的那段，你最记得花钱做了什么？", "MAP MECH CREW",
         [("头一次买下自己想要的机甲", "c"), ("终于能多养几名机师和几台备机", "g")]),
    ]),
    ("重玩的吸引力", "比较开放探索、角色与已有场景的重复游玩倾向。", [
        ("如果再回到内天体，你更愿意重走哪段经历？", "GAME MAP JOB",
         [("沿星图找以前没去过的星区", "w"), ("从头看梅森怎么把骑兵团撑起来", "s")]),
        ("玩到过某台特别喜欢的机甲。现在回想，最难忘的是哪一刻？", "GAME MAP MECH",
         [("在工业区市场发现它的那一刻", "c"), ("第一次换成自己的颜色带出机库", "a")]),
        ("通关过一阵子再想起这游戏，哪种东西更想打开重看？", "DB CAM JOB",
         [("在图鉴里补几个漏掉的老型号", "c"), ("回战役里看看当时留着的委托", "q")]),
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
            'interpretation_boundary': "这些选择用来了解玩家喜欢的机库、剧情和经营体验，不衡量现实判断或能力。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.mechwarrior-5-mercenaries", "机甲战士5：雇佣兵", ["steam-784080"],
    "Steam App 784080 的 Windows 正式本体。以梅森的原本战役、即时行动和已发布的免费本体界面为范围，不依赖付费战役、模组或《机甲战士5：部落》。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam Windows public build 26015824（2026-10-26）。较早客户端玩家遇到新图鉴的题可换成基础机库和市场场景。",
           "Steam 没有列官方简体中文界面。题面用中文意思便于识别，少量英文是原界面用词。",
           "正式本体无需 DLC 的操作搭配同题位替换。编辑仅涉及游戏内机库、外观、阵营好感、公司叙事和虚构经济。",),
)]
