from question_authoring import SIGNALS, pack


PREFIX = "DSWEEP"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Paper Dog 的 Steam 简中 Windows 正式版", "https://store.steampowered.com/app/2162680/?l=schinese", "official_store", "大和、罗夏、二手车、二十分钟一局、空投、商店金币与解锁。", "Windows 正式本体"),
    reference("ACH", "Steam 正式成就和角色分支", "https://steamcommunity.com/achievements/2162680?l=schinese", "official_documentation", "局内天赋、商店特定升级、幸存者、等级、多个地图和无尽目标。", "当前正式本体"),
    reference("ZHACH", "简中成就名的镜像核对", "https://www.exophase.com/game/doom-sweeper-steam/achievements/zh-CN/", "community_reference", "家用型行星发动机、塑料的方舟反应炉、神秘的瓶盖、盗版末世说明书、超小型黑洞、拯救幸存者、角色天赋。", "转录由开发者提供的 Steam 成就文字"),
    reference("SHOP", "官方实机商店截屏", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2162680/ss_39733a344986f8b5aa7c66361533d65ab55984f3.1920x1080.jpg", "official_documentation", "金币、不同标价、格子升级进度、塑料的方舟反应炉与虚构负载和人物生命。", "正式商店页截图 8"),
    reference("STAGE", "正式首发前后官方多地图画面", "https://store.steampowered.com/app/2162680/Doom_Sweeper/?l=schinese", "official_documentation", "官方画面中的紫红像素街、蓝灯场景、霓虹招牌与车辆。", "独立本体现有图像"),
    reference("U10", "开发者 1.0 游戏难度与重随更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5395938616803656037", "official_documentation", "难度层级可选和升级重随。", "正式本体保留机制"),
    reference("U11", "开发者 1.1 初步补给和震动设置更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5397065151386117859", "official_documentation", "幸运硬币、幸存者奖励、红箱有模块进展、设置可以关震动。", "正式本体保留机制"),
    reference("U12", "开发者 1.12 礼物和候选池设置", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5749481331440336034", "official_documentation", "大魔法使罗夏、偶像大和、可选择礼物、可禁用部分项目。", "已进入正式版的内容"),
    reference("U15", "开发者 1.5 无尽与角色更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5742731639325424254", "official_documentation", "机械先驱罗夏、偶像之外的暗黑形态、局内抽奖和无尽地图。", "已进入正式版的内容"),
    reference("U17", "开发者 1.7 显示效果更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5746109972552338121", "official_documentation", "无尽模式、可调显示效果。", "正式本体保留机制"),
    reference("U30", "开发者发布 3.0 的 New D.C 和角色", "https://steamdb.info/patchnotes/16402899/", "official_documentation", "3.0 正式加入地图 New D.C、新角色 Alice·Yamata 和多种本体游戏画面。", "正式本体公告镜像"),
    reference("PLAY", "实玩者独立记录标准局、无尽与两色补给箱", "https://store.steampowered.com/app/2162680/Doom_Sweeper/?curator_clanid=43562394&l=schinese", "firsthand_gameplay", "标准局二十分钟、普通关评级开下一关、蓝箱技能红箱模块、职业天赋和无尽对比。", "同一 Windows 本体"),
    reference("BOOK", "Windows 玩家图鉴与角色页实录", "https://www.bilibili.com/opus/938749241216466949", "firsthand_gameplay", "角色立绘、小头像强化说明和模块组合表。", "只用于正式本体保留的图鉴界面"),
    reference("BUILD", "公开 Windows 分支记录", "https://steamdb.info/app/2162680/depots/", "community_reference", "默认 public 22711157 与另列 healthy 构建 22708850。", "Steam 独立产品的公开构建"),
]


SLOTS = [
    ("大和与罗夏", "第一次进本体可做角色风格选择，第三条只在确有新角色时答。", [
        ("开新局前看罗夏的职业，你先留意什么？", "STORE BOOK",
         [("看看哪张立绘合眼缘", "a"), ("先翻一下不同职业的强化说明", "p")]),
        ("罗夏开了大魔法使和机械先驱，你试哪个？", "U12 U15 ZHACH",
         [("大魔法使，想看看像素魔法的样子", "a"), ("机械先驱，想弄懂新天赋", "b")]),
        ("看到 Alice·Yamata 可以选了，你这次换吗？", "U30 STORE",
         [("换上她，想试试新角色", "i"), ("先用已经摸熟的角色，好比较进展", "t")]),
    ]),
    ("先选哪一趟", "关卡、普通难度与无尽是不同的真实菜单动作。", [
        ("关卡一刚打顺，再开你会调高难度吗？", "U10 ZHACH",
         [("调高一档，想试试能不能过", "k"), ("留原难度，把这套玩熟", "t")]),
        ("地图页有一张新图，你现在去吗？", "PLAY STORE",
         [("去，想看新地图长什么样", "w"), ("先回熟图，找回手感", "t")]),
        ("二十分钟的普通关和无尽都开了，你点哪个？", "STORE U15",
         [("普通关，能算准什么时候收尾", "q"), ("无尽，想知道自己能坚持多久", "k")]),
    ]),
    ("局外商店", "见到不同价格、升级点或反应炉说明都是正式窗口。", [
        ("第一笔商店金币，你怎么花？", "STORE SHOP",
         [("先升买得起的一格", "g"), ("先攒着，等看中的一格够钱", "y")]),
        ("方舟反应炉能加车辆负载和角色生命。你先点吗？", "SHOP ZHACH",
         [("先点，想多留点配置余地", "y"), ("看看其他商品的属性再决定", "p")]),
        ("「神秘的瓶盖」还差一级升满。要现在买吗？", "ZHACH SHOP",
         [("买，先把这条升完", "c"), ("留点金币，去点另一件没买过的", "i")]),
    ]),
    ("局内升级卡", "在虚构菜单比较重随、天赋与搭配。", [
        ("这次升级没刷到想要的，你会重随吗？", "U10 STORE",
         [("重随，找这局一直想要的那项", "b"), ("先从当前几张里挑一张", "f")]),
        ("同一局刷出第三个英雄天赋，你接吗？", "ACH ZHACH",
         [("接，想凑齐三个看看", "c"), ("先选眼下更缺的普通升级", "y")]),
        ("出现能补齐组合的模块，你怎么选？", "PLAY ACH",
         [("拿它，把刚凑齐的组合理顺", "b"), ("拿另一项，试试以前没有的搭法", "i")]),
    ]),
    ("补给与奖励", "箱子颜色、金币与抽取保留在游戏 UI，不写获取和攻击方法。", [
        ("蓝箱开出新天赋，你先看哪点？", "PLAY ACH",
         [("看跟当前角色的天赋合不合", "b"), ("看没见过的那项写了什么", "p")]),
        ("红箱带来了新模块，你想先怎么用？", "U11 PLAY",
         [("给正在养的一条接着升", "g"), ("留意能否开出另一种组合", "b")]),
        ("打一趟回来翻图鉴，你先看哪页？", "BOOK",
         [("看角色页，弄清新强化从哪来", "p"), ("看组合表，记一下这次搭出的模块", "c")]),
    ]),
    ("开局和显示", "可切换的是实际 1.1/1.7 设置和 1.12 前置。", [
        ("屏幕特效越来越多，你会调低吗？", "U17 STAGE",
         [("调低，想看清车边的界面", "f"), ("保留，喜欢画面热闹些", "a")]),
        ("设置能关画面震动。你更愿意怎么选？", "U11",
         [("关掉，盯着画面舒服一些", "h"), ("留着，想感受到画面的反馈", "f")]),
        ("开局能先挑礼物，你会怎么选？", "U12",
         [("挑已用顺手的那项", "t"), ("挑还不知道效果的那份", "i")]),
    ]),
    ("任务进展", "幸存者、二十分钟、先锋地图都是游戏规则，选项不要求真实危险行动。", [
        ("普通局遇到幸存者提示，你还看哪一处？", "U11 ZHACH",
         [("看看幸存者有没有到安全区", "o"), ("先看看这趟关卡还剩多少时间", "q")]),
        ("这趟二十分钟快走完了，你最想先看什么？", "STORE PLAY",
         [("等结算看自己拿到的评级", "k"), ("看这一局攒出了哪些新配置", "b")]),
        ("新开的地图是 New D.C，你这次去吗？", "U30 PLAY",
         [("去，看看新城的像素街", "w"), ("回原地图，把之前那趟成绩提一提", "k")]),
    ]),
    ("开第二局的方向", "正常局后可选择成果、图鉴及多职业目标；替换彼此有不同触发。", [
        ("结算看到金币和成就提醒，你先看哪边？", "STORE SHOP ACH",
         [("先去商店看看预算够不够", "y"), ("点开看看刚完成的是哪一项", "c")]),
        ("攒出级别更高的配置，你会再跑一次熟图吗？", "STORE PLAY",
         [("会，想对比升级前后的区别", "f"), ("换张图，看看新配置还能怎么用", "i")]),
        ("无尽里用过一种罗夏，下次你会换吗？", "U15 ZHACH",
         [("换，想把几种职业都玩一趟", "c"), ("不换，先把这位的成绩提上去", "k")]),
    ]),
    ("两人与二手车", "题面为公开剧情开端和普通局亲历。", [
        ("大和和罗夏买下二手车这段，什么让你记住了？", "STORE",
         [("两人背着贷款还敢做搭档", "s"), ("车开进像素末日城的反差", "a")]),
        ("想起游戏里的城，你第一眼会看什么？", "STAGE",
         [("画面上层亮着的招牌和窗户", "a"), ("两人那辆一眼就能认出的车", "r")]),
        ("第一次用罗夏完成一趟，你更记得什么？", "STORE ACH",
         [("配合他的英雄天赋时的手感", "f"), ("他原来是服务员、后来当上清理者", "s")]),
    ]),
    ("面板反馈", "分别问商店、像素计时和英雄天赋。", [
        ("看到商店金币攒起来，哪个时刻更有意思？", "SHOP ZHACH",
         [("买下等了好几局的那一格", "g"), ("发现还有一排小图标可以点开", "c")]),
        ("普通关的二十分钟里，你更喜欢哪一段？", "STORE PLAY",
         [("开头，能一点点把想法摆出来", "b"), ("快结算，进度终于要走满", "q")]),
        ("同局拿齐三个英雄天赋后，你更在乎什么？", "ACH ZHACH",
         [("终于做完这条成就", "c"), ("感觉这个角色才有了自己的样子", "r")]),
    ]),
    ("收集中的小惊喜", "同槽普通游戏内可见纸面与后续主题。", [
        ("拿到第一枚幸运硬币时，哪点最有意思？", "U11 ZHACH",
         [("原来这个小东西也有专门成就", "c"), ("刚才出乎意料地多了一份奖励", "f")]),
        ("商城写着「盗版末世说明书」，你为什么会看它？", "ZHACH SHOP",
         [("名字挺好笑，想看图标长啥样", "a"), ("想知道升满会给什么", "p")]),
        ("拿到名字古怪的特殊模块，你更记住什么？", "ZHACH ACH",
         [("模块名和小图标居然挺搭", "a"), ("它刚好补上了我那局缺的一项", "b")]),
    ]),
    ("哪段想再来", "保留第一次结算可答，不要求无尽地图、成就或 CG。", [
        ("关卡一结束后，什么最可能让你再来一局？", "STORE ACH",
         [("想拿更高一级的评级", "k"), ("想换一种升级路线试试看", "i")]),
        ("在 New D.C 玩过后，你想起的是哪一面？", "U30 STAGE",
         [("那段新城的像素街景", "a"), ("新城和之前那张熟图的差别", "w")]),
        ("无尽跑过一趟，哪个念头更像你？", "U15 ZHACH",
         [("记得自己比预想多跑了几分钟", "k"), ("还想换另外一个罗夏，看看节奏怎样", "i")]),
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
            'interpretation_boundary': "仅问游戏里的二手车、角色与天赋、局内虚构升级、金币商店、像素地图和结算。无尽与 New D.C 仅作已体验时的选项。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.doom-sweeper", "末日清理专家", ["steam-2162680"],
    "Paper Dog 的 Steam 独立版本《末日清理专家 (Doom Sweeper)》，Windows 2024-06-08 正式版，含 3.0/3.1 本体更新，公开构建 22711157。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 官方标题简体为末日清理专家，繁体为末日清理專家；英文有 Doom Sweeper 与开发更新中的 DoomSweeper 写法。",
           "基础二十分钟与正式更新已开放的无尽、New D.C 分开写。本体研究不把 Kuma Land 的预告、healthy 分支或演出内容当作所有人能玩的前置条件。",
           "局内和局外金币、商店说明、红蓝箱工作方式以所引版本为证。题目不写箱子刷新时间、实际武装或其他可迁移现实行为。",),
)]
