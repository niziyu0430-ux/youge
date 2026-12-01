from question_authoring import SIGNALS, pack


PREFIX = "PAOPAO"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中《泡泡镇餐厅物语》", "https://store.steampowered.com/app/3024130/Pao_Pao/?l=schinese", "official_store", "公开 Windows EA、餐厅菜单与升级、农场钓鱼、四季、穿搭、家具、街机和单人/合作。", "独立付费 Windows 本体"),
    reference("EA", "官方本体开放公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114043918", "official_documentation", "2026 年 10 月正式开放付费原生游戏。", "公开产品"),
    reference("PATCH", "ArtDock 公版 1.0.2 更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1848664643341069", "official_documentation", "单人污渍减量、共耕、熊猫皮肤、托比、市场甜瓜种、鱼饵、水池洗盘、抓娃娃机和营业时间。", "真实已实装的公版"),
    reference("SHIFT", "首发后中文玩家第一天实玩", "https://www.maingamers.com/zh/games/pao-pao/posts/first-restaurant-shift", "firsthand_gameplay", "黑板菜单、单菜与双菜、三文鱼面、春日沙拉、开门接单、汤锅、冰箱与食材箱、洗盘和结束。", "2026-10-30 公开的 Windows 已发售本体"),
    reference("GUIDE", "中文 PC 新手实玩与实际界面", "https://www.gamersky.com/handbook/202602/2088221.shtml", "firsthand_gameplay", "图鉴、NPC 偏好、餐厅星级和工具。", "仅采用公开 EA 仍可见的基础设置"),
    reference("GUEST", "中文 PC 试玩近正式顾客记录", "https://www.gamersky.com/handbook/202610/2233276.shtml", "firsthand_gameplay", "大胃王顺次两次点单、普通顾客、评论家、洁癖和换点单。", "条件题仅用于玩家已遇到时"),
    reference("FARM", "阿岚与米洛委托实玩", "https://www.gamersky.com/handbook/202602/2087659.shtml", "firsthand_gameplay", "米洛的香煎鲶鱼菜谱、阿岚希望的种子、菜园。", "同一 PC 产品的流程，现版农场由官方确认"),
    reference("NOTES", "中文 PC 玩家图书馆纸条实录", "https://www.gamersky.com/handbook/202610/2233439.shtml", "firsthand_gameplay", "图书馆的居民喜好纸条和秘密菜谱纸条。", "公开 EA 时适用的可选收藏"),
    reference("TOWN", "公开版本中文实玩菜谱、居民与大锅", "https://asiagamemaster.com/guide-pao-pao", "firsthand_gameplay", "1.0.2 菜谱、市场、图书馆、日历、魔法大锅、居民礼物和给家/商店选装修。", "同一 EA 1.0.2 已有功能"),
    reference("ACH", "Steam 35 项正式简中成就", "https://steamcommunity.com/achievements/3024130?l=schinese", "official_documentation", "金币、摆家具、地板墙壁、更换餐厅建筑、种作物、钓鱼、关系、投篮。", "正式公开 EA"),
    reference("BUILD", "Steam 公开分支与 Windows 分发", "https://steamdb.info/app/3024130/depots/", "community_reference", "公版 26561087。", "同一独立游戏"),
]


SLOTS = [
    ("黑板上的两道菜", "第一天可用黑板，实际有一菜、两菜和几道开局菜。", [
        ("黑板能挂两道菜，你第一天挂几道？", "SHIFT",
         [("只挂一道，先把出菜手顺起来", "t"), ("挂两道，想拿多菜的加成", "b")]),
        ("三文鱼面和春日沙拉都能上黑板，你先挂哪道？", "SHIFT",
         [("三文鱼面，想练好一套熟悉的流程", "t"), ("春日沙拉，从这道轻快的先试", "i")]),
        ("想换菜了，黑板提示没食材。你会怎么办？", "SHIFT STORE",
         [("换成冰箱里现成食材能做的菜", "y"), ("去找缺的食材，再把这道摆上", "q")]),
    ]),
    ("厨房该先备什么", "冰箱、食材箱和灶具三个真实环节。", [
        ("三文鱼还在背包，你开门前先干什么？", "SHIFT",
         [("先放冰箱，省得营业时才发现没有", "y"), ("先把黑板菜谱对一遍，再安排食材", "p")]),
        ("今天要用的料冰箱里都有，食材箱先放什么？", "SHIFT",
         [("先摆最常点那道的食材", "y"), ("把两道会用到的都看一遍再放", "p")]),
        ("灶能换汤锅和平底锅，你开门前先做什么？", "SHIFT PATCH",
         [("先换成今天菜谱用的那口锅", "q"), ("先看一遍菜谱，确认两道菜要什么", "p")]),
    ]),
    ("客人已经坐下", "普通客首单、并单和已解锁大胃王。", [
        ("两个普通客都坐下了，你先做什么？", "SHIFT GUEST",
         [("一桌点单做完，再去问下一桌", "t"), ("都问一遍，再决定从哪道开始", "y")]),
        ("两份都做好了，一份快超时。你先端哪份？", "SHIFT",
         [("先端快超时的，让那桌吃上", "o"), ("先端离手边近的，马上送到桌上", "f")]),
        ("大胃王吃完第一盘，你马上准备第二轮吗？", "GUEST SHIFT",
         [("先去收盘子，等他再点", "o"), ("先把其他桌已经点好的菜端了", "q")]),
    ]),
    ("收桌和关店", "每道对应厨房真实限制及营业状态。", [
        ("刚有一桌留了脏盘，下一桌也在等。你先做啥？", "SHIFT PATCH",
         [("清掉盘子，腾出座位和干净盘", "y"), ("先接已经坐下的客人单，再回来收", "o")]),
        ("地上有污渍，手头正好没单。你现在拖吗？", "SHIFT PATCH",
         [("趁空拖掉，等会儿走起来顺", "h"), ("先准备下一轮的食材，再一起清", "y")]),
        ("当天准备打烊，你先做什么？", "SHIFT",
         [("把手边脏盘洗完再回家", "y"), ("那就先关门回家睡觉", "h")]),
    ]),
    ("去镇上办点事", "设备商、市场和钓鱼都能单独做。", [
        ("要买第一件设备，你先挑什么？", "SHIFT STORE",
         [("挑现在这份菜单缺的那台", "q"), ("看看哪台一买能开出几道新菜", "b")]),
        ("赶到市场，甜瓜和种子都看见了。你怎样选？", "PATCH TOWN STORE",
         [("买甜瓜，想先用现成的食材", "q"), ("买种子，慢慢把自己的那块地种起来", "g")]),
        ("打烊后还想找食材，你会去哪儿？", "STORE PATCH",
         [("到水边钓几条，看今晚能拿到什么", "w"), ("去市场，按明天的菜单补现成的", "y")]),
    ]),
    ("菜单怎么越开越多", "从首日菜谱到明确的米洛及图书馆内容。", [
        ("开门前菜谱可翻，你先翻什么？", "SHIFT GUIDE",
         [("看正在卖的一道，记清用什么设备", "t"), ("看还没卖过的一道，想找机会试", "i")]),
        ("米洛聊到香煎鲶鱼菜谱，你接下来会做什么？", "FARM TOWN",
         [("先跟他的委托，想把新菜学到", "q"), ("先营业，之后再准备这道的料", "y")]),
        ("图书馆新出了纸条，你最想拿到哪类？", "NOTES TOWN",
         [("秘密菜谱，想添一道没见过的菜", "c"), ("居民喜欢什么，下次见面用得上", "o")]),
    ]),
    ("赚了钱用在哪", "经营与布置和家之间的真正选择。", [
        ("第一笔金币够买东西，你先添哪边？", "STORE ACH",
         [("添个实用设备，明天多做一种", "g"), ("留给房里喜欢的家具", "h")]),
        ("餐厅地板和墙都能换，你先改哪处？", "STORE ACH",
         [("换墙壁，进门一眼就能看出变化", "a"), ("先换地板，把整个用餐区配顺", "y")]),
        ("店外已经能买装饰，家里也还是空的。先添哪？", "STORE ACH",
         [("装店外，给餐厅入口留个特点", "a"), ("回家摆家具，先有个歇脚的地方", "h")]),
    ]),
    ("这天还没过完", "开门可直接体验，另有农场和合作。", [
        ("开店前还剩一会儿，你想怎么安排？", "SHIFT STORE",
         [("把食材和干净盘都提前摆好", "y"), ("先去镇口转转，看看早上有什么", "w")]),
        ("阿岚的菜园能种东西以后，你先做什么？", "FARM STORE PATCH",
         [("先种一种餐厅最常缺的", "y"), ("少量种几样，想看看谁先长好", "i")]),
        ("和朋友都在厨房时，你先揽哪件事？", "STORE PATCH SHIFT",
         [("我管后厨，让搭档在前面接单", "o"), ("我先接单，想把客人的要求弄清", "q")]),
    ]),
    ("记得第一轮营业", "普通客人、菜谱与洗盘都有不同的反馈。", [
        ("头次端菜给普通顾客，你更开心什么？", "SHIFT ACH",
         [("原来这桌真的会结账给我", "g"), ("从接单到端过去终于走顺", "f")]),
        ("第一次用黑板调好菜单，你记住哪个感觉？", "SHIFT STORE",
         [("每个客人都点唯一一道，顺手多了", "t"), ("两道都准备好后，店里像真的能点菜", "y")]),
        ("第一次洗完攒着的盘子，你最在意什么？", "SHIFT PATCH",
         [("餐厅一下子能接下一桌了", "f"), ("盘子都归位，自己也能歇一下", "h")]),
    ]),
    ("镇上的颜色和声音", "小镇、官方的新熊猫与角色共处。", [
        ("打烊后第一次走在镇上，你想起哪种画面？", "STORE",
         [("店里的忙劲儿停了，街上很安静", "h"), ("转个街口就有没逛过的地方", "w")]),
        ("看到新开的熊猫外观，你更容易记住什么？", "PATCH STORE",
         [("这身一眼能认出是我的角色", "a"), ("在镇上跑起来的样子挺好玩", "i")]),
        ("换过餐厅墙壁以后，你回头最爱看哪儿？", "STORE ACH",
         [("换完后各处颜色搭起来了", "a"), ("进门看见自己一点点摆出来的地方", "h")]),
    ]),
    ("开店之外的满足", "首日逛镇、小游戏与钓鱼。", [
        ("第一次在镇上逛开店以外的地方，你记住什么？", "STORE",
         [("去了想也没想过的小角落", "w"), ("有几个居民让镇子像自己住的地方", "o")]),
        ("水边钓上鱼时，你最回味什么？", "STORE PATCH ACH",
         [("浮标和收上来那一下的反馈", "f"), ("拿回镇上又多了一种能安排的食材", "y")]),
        ("到过街机厅以后，你更想回来玩哪种感觉？", "STORE PATCH",
         [("看看抓娃娃机还能抓出什么", "c"), ("不赶单，玩两下纯粹放松", "h")]),
    ]),
    ("下一天怎么过", "收店、菜园与新委托分别有真实进程。", [
        ("第一天回家睡前，什么最让你想开下一天？", "SHIFT STORE",
         [("想让明天端菜更快一点", "t"), ("想换份没卖过的菜单", "i")]),
        ("菜园第一次收成时，哪个感受更有劲？", "STORE FARM ACH",
         [("可以拿自己种的菜进厨房", "y"), ("种下去后终于看见长成", "g")]),
        ("看过一张居民喜好纸条后，你记得什么？", "NOTES TOWN",
         [("终于知道带哪种礼物会投缘", "o"), ("图书馆里能补到之前缺的资料", "c")]),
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
            'interpretation_boundary': "按商店现已实装的餐厅、客人、农作钓鱼、布置和 1.0.2 更新写题。每槽都有单人餐厅或小镇的普通体验可换。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.pao-pao", "泡泡镇餐厅物语", ["steam-3024130"],
    "ArtDock 开发、Dreland Enterprises 发行的《泡泡镇餐厅物语》PAO PAO，2026-10-26 公开 Steam Windows 抢先体验，同一独立付费本体，公版 26561087。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("商店仍标抢先体验。开发者公告中的“正式版”指从试玩转入可购买本体，1.0.2 是公版号，不等于离开抢先体验。",
           "首次菜单两栏、冰箱和食材箱的区别、当天开业和顾客结算来自首发后 PC 实玩；2026 年 2 月资料只核对当前仍见的基础菜单。",
           "晚到的顾客类型、图书馆、农场、魔法大锅和合作均放条件项。无须加入联机服务即可完成全部题位。",),
)]
