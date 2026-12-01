"""Kingdom and Hero dedicated questionnaire for Yu Ye's native Windows RPG."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'KINGDOMHERO_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "雨叶｜Steam 简中正式版说明",
           "https://store.steampowered.com/app/1553360/_Kingdom_and_Hero/?l=schinese",
           "Steam 1553360、雨叶、简中 Windows 单人版、王国篇、四种结局、属性书和技能书、自由将领、藏宝图、锻造、三种判回合顺序。",
           "不把截图角色挪到其他作品，以 Windows 正篇已经历的内容为准。"),
    source("POST", "雨叶｜Steam 正式版英雄志篇",
           "https://store.steampowered.com/app/1553360/_Kingdom_and_Hero/?l=schinese#about_this_game",
           "主线通关开放英雄志，圣女、姬武神两短篇；三剧本仍可继续游玩。",
           "不要求通关所有路线或使用网页、移动版。"),
    source("SNOW", "雨叶 Steam 实机图｜湖边雪线与城堡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_c65fce94be6d098665086a3715088a86873fae37.1920x1080.jpg?t=1626778877",
           "大地图上有雪、森林、水域和可见城堡旗帜。",
           "仅据截图里的地形和游戏内容，不猜地图名称。"),
    source("RAIN", "雨叶 Steam 实机图｜雨林和林间队伍",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_43b2f2b60712feee62cb555caf5812d70b8ec315.1920x1080.jpg?t=1626778877",
           "雨中林道有分路、树林和人物小队。",
           "只问画面与探索节奏，不指具体地图名。"),
    source("VILLAGE", "雨叶 Steam 实机图｜老板与子爵",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_5d60484a5eb26e6ac0bec974fa0dc56039716e22.1920x1080.jpg?t=1626778877",
           "村里老板以子爵称呼主角，有田地、民房、木栅和村民。",
           "不从画面揣测对话选项，只写阅读和逛地图的节奏。"),
    source("TOWN", "雨叶 Steam 实机图｜石雕广场与店铺",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_bca27eff147f362ea8a5c690bad18ea06af4ed2c.1920x1080.jpg?t=1626778877",
           "城内有雕像、铺石路和带招牌的房子。",
           "不推断特定店铺商品。"),
    source("CAVE", "雨叶 Steam 实机图｜点光的山洞",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_52af45889fa29783c1db18f61f545186bb8319f5.1920x1080.jpg?t=1626778877",
           "暗色洞窟、队伍和蓝光。",
           "不假定蓝光是什么物品，提及走路和停留。"),
    source("CAST", "雨叶 Steam 实机图｜克拉斯·杰斯",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_1b7143aa1c6b4424ed02b2b68497ef5ae1513d3d.1920x1080.jpg?t=1626778877",
           "主角克拉斯·杰斯在营地对话，背景为帐篷、方整栅栏和不同人物。",
           "只写剧情视角和像素画面。"),
    source("COURT", "雨叶 Steam 实机图｜爱德华说起越郡主",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_9299209cc81a372e894f0642ca8b73f27566342a.1920x1080.jpg?t=1626778877",
           "爱德华在有高窗与棋盘格地面的大厅里谈欧果亲王小女儿越郡主。",
           "只写画面与叙事关注点，不推断玩家可改演出。"),
    source("BRIDGE", "雨叶 Steam 实机图｜过桥的角色",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_9840203f5b7f12d58cfbfd89345837fde1d6bfa6.1920x1080.jpg?t=1626778877",
           "一队人物站在窄桥一侧，其中有人先过桥，两侧有步道和水面。",
           "只按截图的地图与队伍反思，不要求强制回溯剧情。"),
    source("STATUS", "雨叶 Steam 实机图｜角色状态栏和冰刺演出",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1553360/ss_bb4e5d9faab9b3f6d66bb3f65746df0b4618fa92.1920x1080.jpg?t=1626778877",
           "游戏内状态栏显示角色、数值，画面有冰刺魔法和蓝色效果。",
           "不描写真实伤害或某一玩法数值。"),
]


GROUPS = [
    ("先跟戏还是看看地图", "比较推进王国篇、与居民多聊和看地形", [
        ("村里老板称他子爵", "村里的老板叫你“子爵大人”。这段话结束后，你想先做什么？",
         [("在田边和屋旁走走，看看村子什么样", "w"), ("顺着老板这段话，接着看王国篇", "s")], "VILLAGE PC"),
        ("路过城中石雕", "进城看见一座石雕，两边都有房门。你先做什么？",
         [("先到雕像边看看整座广场", "a"), ("走进一家带招牌的屋子看看", "w")], "TOWN PC"),
        ("雪线旁边有一座城", "在王国篇大地图上，雪线旁能看到一座城。路径也够往湖边走。你去哪里？",
         [("走城那边，想看看进去是什么样", "q"), ("绕到湖边，先把不熟的地带逛一段", "w")], "SNOW PC"),
    ]),
    ("现在就追线索吗", "比较藏宝图、任务材料和角落叙事", [
        ("第一张藏宝图到手", "刚拿到藏宝图，王国篇也指了下一处。接下来这一会儿你想做什么？",
         [("看藏宝图上说的地形，先去找宝物", "c"), ("把图收起来，先跟着克拉斯的事走", "s")], "PC CAST"),
        ("碰上有材料的支线", "有条任务会给少见的材料，主线也能接着走。你会选哪个？",
         [("先做这一件，材料到手再回主线", "q"), ("先续原来的故事，有空再找材料", "pace_flexible")], "PC"),
        ("暗洞里的蓝光", "刚进洞里看见一处蓝光，还有一段路没走过。你先做什么？",
         [("过去看清那是什么", "w"), ("先把这边路线走熟，再回去看亮光", "navigation_information_review")], "CAVE PC"),
    ]),
    ("书页用给谁", "比较角色成长、养成资源和试新伙伴", [
        ("第一本属性书", "刚拿到一本属性书，克拉斯和队友都能用。你想怎么分？",
         [("用给自己现在最喜欢的同伴", "r"), ("留给克拉斯，让常用角色接着成长", "g")], "PC CAST"),
        ("技能书的用法", "一本技能书能给角色多一种用法。你先做什么？",
         [("给一直在用的人，试试换个搭法", "b"), ("留给还没养过的人，看看他能做什么", "i")], "PC"),
        ("新将领已经加入", "自由将领刚加入，属性书只剩一本。你怎么分配？",
         [("先给新人用，想亲手试他的路", "i"), ("让旧队友接着成长，先把书给他", "g")], "PC"),
    ]),
    ("要和哪位同行", "比较邀请、熟人故事和意外相遇", [
        ("与自由将领说话", "路上有位自由将领能邀进队，现有队伍也很顺手。你怎么想？",
         [("先去邀请他，看看新来的人怎么玩", "i"), ("沿用这一队，想先多看熟人之间的事", "r")], "PC"),
        ("克拉斯在营地谈完", "克拉斯在帐篷边说完话。能继续走时，你更愿意去哪？",
         [("在营地转一圈，慢慢认队友", "r"), ("往地图上能推进故事的地方去", "s")], "CAST PC"),
        ("过桥先看一边", "过桥前几个人聚到同一处，想多看一眼，你会先留意什么？",
         [("桥上桥下各通到哪儿", "navigation_information_review"), ("现在能跟谁说话，他们又在聊什么", "r")], "BRIDGE PC"),
    ]),
    ("三种回合怎么调", "比较传统、顺位和动态三种实际节奏", [
        ("第一次看回合类型", "想先玩懂王国篇的菜单，你会选哪种节奏起步？",
         [("传统回合制，轮到自己再慢慢选", "pace_flexible"), ("时间读条制，先试动态的节奏", "t")], "PC"),
        ("顺位与旧设置", "已经习惯传统回合，看到还能选敏捷顺位制。你现在会试吗？",
         [("试一轮敏捷顺位，看界面次序怎么变", "f"), ("保留旧设定，先接着走这段剧情", "pace_flexible")], "PC"),
        ("读条的找人视线", "读条制开着，你觉得看几个角色有点忙。想怎么处理？",
         [("先改成传统回合，腾时间看状态栏", "management_status_review"), ("继续用读条，想再熟悉几次节奏", "t")], "PC STATUS"),
    ]),
    ("既有配装和新材料", "比较用顺手的东西、开发不同组合和留意界面", [
        ("材料到手之后", "稀有材料刚拿到，眼下已经有能锻造的装备。你会怎么用？",
         [("给主队做一件，现在就换上", "b"), ("先留着，等以后能做更想要的那件", "g")], "PC"),
        ("两件东西都能穿", "开角色页面，发现同一个人有两套能用的装备。你怎么着手？",
         [("换一套，想试试同一人物能不能玩出别的样子", "i"), ("穿原来那套，先把人物自己的长处养起来", "g")], "PC"),
        ("数值还是画面", "换好装备去了下一段，状态栏和角色动作都能看。你想先看哪边？",
         [("看面板上预想的变化有没有出现", "f"), ("看换装后用起来的整体感觉", "t")], "PC STATUS"),
    ]),
    ("故事落点怎么读", "比较选当下的话还是关注长期结果", [
        ("王国篇有一次抉择", "克拉斯面前出现了两条剧情方向。你比较习惯怎么选？",
         [("想着他一路跟谁走到这儿，再决定", "r"), ("看其中哪条会把故事带到我没想过的地方", "i")], "PC CAST"),
        ("大厅里谈到越郡主", "爱德华说起越郡主离开了。看完对话后，你最想做什么？",
         [("先记住这句话，想知道她为什么走", "s"), ("跟着当前的情节往下看，等线索自己接上", "pace_flexible")], "COURT PC"),
        ("通关还能开两篇", "主线看完，圣女和姬武神的故事都能开。你先点哪篇？",
         [("圣女那篇，想看她如何顾及别人", "o"), ("姬武神那篇，想看看她是怎样长大的", "r")], "POST"),
    ]),
    ("王国以外去哪里", "比较已知来处、图外空间和回到故事", [
        ("旧地点还有对话", "从一个城镇要出发，路上还有人没聊。你怎么花这点时间？",
         [("多停一阵，看看对话里有没有新的线索", "p"), ("先走下一张地图，留着下次回来看", "w")], "PC TOWN"),
        ("雨里往前还有岔路", "雨打到树上，队伍从林间快走到路口。你想往哪类地方走？",
         [("先往小路绕一步，想看树林里有什么", "w"), ("顺着看得清的主路走，把眼下这段推进", "q")], "RAIN PC"),
        ("落幕之后还有三篇", "已经看完三个剧本，现在还想待在这个王国。你会先做什么？",
         [("回一段熟悉的剧本，补先前没探的事", "c"), ("继续养自己的队伍，试想了好久的搭配", "b")], "POST PC"),
    ]),
    ("从小贵族出发", "回顾角色、社区和发展路程", [
        ("老板口中的子爵", "回想村里老板开口叫克拉斯“子爵”，那段最让你记得什么？",
         [("乡下人和主角说着寻常的话", "h"), ("那时还是小贵族，后来的路还很长", "g")], "VILLAGE PC"),
        ("大厅里换了个视角", "看见爱德华在大厅说话，你会记住什么？",
         [("高窗照在地面的样子", "a"), ("以别人的口气讲越郡主的消息", "s")], "COURT"),
        ("克拉斯第一次站在人群里", "克拉斯在营地和一群人说话，你更爱看哪种细节？",
         [("有人当场接他的话，逐渐熟起来", "o"), ("同一幅像素画里人物和小道具很多", "a")], "CAST PC"),
    ]),
    ("地方和道具留下什么", "回顾发现、新风景和地图痕迹", [
        ("城里石雕的方向", "想起石雕广场，你最容易因为什么停一下？",
         [("方砖、绿树和雕像的搭配", "a"), ("拐进一条巷子，发现有没见过的门", "w")], "TOWN PC"),
        ("地图翻到宝物", "按藏宝图找到东西时，你最满意哪一下？",
         [("认出实际地图和图上的位置吻合了", "p"), ("背包里多了一件自己找出来的东西", "c")], "PC"),
        ("雪线变到树边", "想起大地图雪地连到森林那一段，你最喜欢什么？",
         [("几步过去，地上的颜色全变了", "a"), ("图上空着的边角还有地方能自己走", "w")], "SNOW PC"),
    ]),
    ("玩到有人陪了", "回顾队伍成长、面板熟悉和短篇人物", [
        ("自由将领真的同行", "第一次邀来的自由将领出现在队伍里，你最看重哪种感觉？",
         [("这个原先只在路上见过的人也能跟着走", "o"), ("能把原来的队伍搭法重新试一遍", "i")], "PC"),
        ("熟用一套回合设置", "这款玩久了，你最喜欢哪种手感？",
         [("传统回合能静下来读每个选项", "pace_flexible"), ("切到读条，角色出手看起来更连贯", "t")], "PC"),
        ("进英雄志以后", "玩过英雄志的一篇，你更珍惜哪点？",
         [("原来传说里的那个人也有自己的起点", "r"), ("同一个王国换一双眼睛，事情看起来不一样", "s")], "POST"),
    ]),
    ("自己的走法记得多久", "回顾剧情后果、成长路线、画面和复盘", [
        ("王国篇的一次抉择", "早期选完一个剧情方向后，什么更让你愿意接着玩？",
         [("平常几句话后来居然还有影响", "s"), ("这次是我自己选的，想看能走到哪里", "r")], "PC"),
        ("同一个人养出新样子", "给同个角色换技能书和装备后，你最有感觉的是哪一下？",
         [("新组合能用顺了，可以少来回翻菜单", "b"), ("角色终于跟以前玩的时候不一样了", "i")], "PC"),
        ("把四种收尾留在心里", "王国篇有四种结局。看过其中一种之后，你当时最想做什么？",
         [("记住这一次遇见的人和他们的去处", "s"), ("另开一局，从前面换个决定试试", "i")], "POST PC"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'KINGDOMHEROS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'KINGDOMHERO_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读玩家在王国故事、道具、探索、角色养成与界面的偏好。通关后故事可换；剧情选择不分正确与否。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="kingdomandherosteam", title="王国英雄志 Kingdom and Hero", game_ids=["steam-1553360"],
    scope="雨叶开发和发行的 2021 年 Steam Windows 本体，简体中文单人 RPG。题面以王国篇、已开放的英雄志篇、游戏画面与系统为准。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "主标题采用目录及 Steam 简中“王国英雄志 Kingdom and Hero”。可检索“王国英雄志”“王國英雄志”“Kingdom and Hero”。按作者“雨叶”和王国篇识别，避免与 2026 年同名移动塔防混淆。",
        "所有题目以 App 1553360 为版本。商店截图用于核对角色和画面，发行说明用于核实系统；网页和手机测试不作为 PC 玩法依据。",
        "每槽用王国篇的初期地图、人物对话或基础面板覆盖未玩完主线者。英雄志的圣女和姬武神从同作后续篇章里选答。",
    ],
    modes=[dict(id='default', label="王国英雄志 Kingdom and Hero · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
