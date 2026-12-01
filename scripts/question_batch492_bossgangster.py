"""黑帮霸主：地下帝国 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BOSSGANG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《黑帮霸主：地下帝国》简中正式本体",
           "https://store.steampowered.com/app/2774040/?l=schinese",
           "BEF Games，Tripwire Presents，Windows 单人，2025 EA、2026-10-27 1.0；11 个有区分的城区与可进入的场所，夜店可经营。",
           "不收独立 Demo，不将标签视作已实现功能。"),
    source("LAUNCH", "Tripwire Presents 1.0 正式发售新闻稿",
           "https://www.gamespress.com/en-US/Rule-the-Streets-in-The-Boss-Gangster-Criminal-Empire-Leaving-Early-Ac",
           "1.0 动态天气和四季开关、场景过场、带车辆陈列室的宅邸及游戏手柄。",
           "发行商原稿；只采用已发售的设置和美术，不采用未来计划。"),
    source("TAXI", "BEF Games Steam 更新：出租车日常工作",
           "https://steamcommunity.com/app/2774040",
           "2026-11-10 出租车工作给予功能库点数，开发者确认是本体已实现玩法。",
           "仅游戏界面中的工作或奖励，不问驾驶方式或真实收益。"),
    source("SHOP", "BEF Games 官方功能更新视频",
           "https://www.youtube.com/watch?v=n2yzHgb5mvE",
           "俱乐部和超市可交由游戏内经理管理。",
           "只引用标题相符的虚构门店管理；不引用其他玩法。"),
    source("NEWS", "官方画面：Daily News 报页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/d99f0b7dacf3e7d978abbc338a05133c42347f47/ss_d99f0b7dacf3e7d978abbc338a05133c42347f47.1920x1080.jpg?t=1794063431",
           "报页有头图和大标题，右侧出租车司机、热狗摊贩招聘，下方洗车广告。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("CAR", "官方画面：车辆外观分页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/cec7db3a481600b32a3f9e6bd9326a9405f0def4/ss_cec7db3a481600b32a3f9e6bd9326a9405f0def4.1920x1080.jpg?t=1794063431",
           "红色车车身图、改装分页可切车体和若干部位外观，左右选择箭头。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("STREET", "官方画面：Malibu 外墙",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/2c843447c75de5f7045bc4bdfda379f33e1a1ce8/ss_2c843447c75de5f7045bc4bdfda379f33e1a1ce8.1920x1080.jpg?t=1794063431",
           "蓝色 MALIBU 招牌、粉色入口、俯视街道和人行区域。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("COAST", "官方画面：棕榈灯柱夜景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/c31bd1ca14dcaada0199d1f1e3d81402d78bce5e/ss_c31bd1ca14dcaada0199d1f1e3d81402d78bce5e.1920x1080.jpg?t=1794063431",
           "海边街段有棕榈、白灯柱、蓝黑夜色和行人。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("CLUB", "官方画面：Malibu 室内",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/d5617f1ee8a202a500c7a445071234bb6285d297/ss_d5617f1ee8a202a500c7a445071234bb6285d297.1920x1080.jpg?t=1794063431",
           "亮红中区、圆座、紫色灯、人群、横切式俯视。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("BUILD", "官方画面：建筑模式",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/1f3577be7c0c0d812a790d901ad5440587be923e/ss_1f3577be7c0c0d812a790d901ad5440587be923e.1920x1080.jpg?t=1794063431",
           "可换家具及装饰图标、室内白吧台，左侧空间与右侧预览。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("VAULT", "官方画面：功能库",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/5d81150f28c17429102437eb0ca3642cfdeb0002/ss_5d81150f28c17429102437eb0ca3642cfdeb0002.1920x1080.jpg?t=1794063431",
           "紫色分类图标和多栏枝状节点、未亮节点。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
    source("DOG", "官方画面：热狗摊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2774040/0a13addd2c9d6bf4173781346246e9ef163e7c8f/ss_0a13addd2c9d6bf4173781346246e9ef163e7c8f.1920x1080.jpg?t=1794063431",
           "游戏内 ORDER 订单牌，柜台与来摊人物、聚焦类进度图。",
           "Steam 正式 Windows 本体媒体；只采用画面可见的中性场景与界面。"),
]


GROUPS = [
    ("报纸先读哪栏", "用同一张虚构日报的不同信息做真实阅读选择", [
        ("日报第一眼", "Daily News 一摊开，你先读哪儿？",
         [("看头版讲了什么", "s"), ("看看边上今天有什么工作", "q")], "NEWS"),
        ("两个工作广告", "报上有出租车和热狗摊两个广告。",
         [("想去看看出租车工作", "w"), ("去看看小摊的订单", "y")], "NEWS TAXI DOG"),
        ("夹页角落", "报页底边还留着一则小广告。",
         [("把小栏也读完再关", "c"), ("先记住头版最醒目的消息", "s")], "NEWS"),
    ]),
    ("夜城里怎么逛", "在场景氛围、路线、室内与户外之间选眼前行动", [
        ("Malibu门口", "走过亮蓝字的 Malibu 门口，你会？",
         [("进去看看灯和座位怎么摆", "a"), ("沿街再认两个地方", "w")], "STREET CLUB"),
        ("棕榈路", "到了有一排棕榈和白灯柱的路边。",
         [("留在海边看一会夜景", "h"), ("顺路看看下条街的样子", "w")], "COAST PC"),
        ("天气设置", "发现夜城会换季，设置里也能关。",
         [("留着变化，看看街景怎么变", "a"), ("关掉，走街时想看得更稳定", "pace_flexible")], "LAUNCH"),
    ]),
    ("会所陈设", "给不同经营和外观动机可区分的短选择", [
        ("空一块地方", "建筑模式打开，吧台旁还有块空地。",
         [("先试一组和吧台合拍的家具", "a"), ("先保留空位，等布局想清楚", "creative_edit_trial")], "BUILD"),
        ("圆座显眼", "看着 Malibu 的圆座，你想先做什么？",
         [("看清每组座位在平面上的位置", "y"), ("从紫色灯光认出镇场的那组", "a")], "CLUB"),
        ("看店的人", "店一直要打开菜单看，你会？",
         [("看看可否交给游戏里的经理", "y"), ("自己继续管，想熟悉店里各处", "t")], "SHOP PC"),
    ]),
    ("虚拟车造型", "只问可见视觉效果和游戏预览", [
        ("红色车停好", "车辆外观页打开是红车，你先选哪儿？",
         [("先看车体整体换了什么样", "a"), ("挑一个部位来回预览", "creative_edit_trial")], "CAR"),
        ("外观选不下", "两套游戏车外观都好看，你怎么定？",
         [("挑更适合自己角色的那套", "r"), ("换几次预览再挑", "creative_edit_trial")], "CAR"),
        ("陈列室", "进本作宅邸的车辆陈列室，你先看？",
         [("最喜欢那台车的造型", "c"), ("看看车和室内风格搭不搭", "a")], "LAUNCH"),
    ]),
    ("小游戏的心思", "街头工作只比较虚构任务显示和经营感", [
        ("摊前下一单", "摊前的人来了，你先看订单还是看人？",
         [("先把订单牌上的图标看清", "p"), ("先看新客人这次长什么样", "r")], "DOG"),
        ("出租车给点数", "做过出租车工作，拿到功能库点数后？",
         [("打开功能库看看能点什么", "b"), ("接着认一认没去过的街区", "w")], "TAXI VAULT PC"),
        ("小摊歇一下", "热狗摊这单做完，你还想留在这吗？",
         [("再接一份，熟悉订单图标", "t"), ("先收手，去看夜城街景", "w")], "DOG COAST"),
    ]),
    ("功能库的选择", "在可见树形页中选关注点而不提供流程", [
        ("紫色分类", "功能库摊开一片紫色图标，你先翻？",
         [("看看各栏的图标各管什么", "management_status_review"), ("挑一栏自己最想做的先看", "q")], "VAULT"),
        ("节点亮起", "功能库里有个新节点亮起来了。",
         [("顺着这一栏看看后续", "g"), ("去别栏看看还有哪些用途", "i")], "VAULT"),
        ("留着点", "功能库给了点数，但你还没定想开哪项。",
         [("留到有想法再点", "pace_flexible"), ("就找一个新功能体验下", "i")], "TAXI VAULT"),
    ]),
    ("室内外和视角", "用已实现的场景呈现方式选择观察目标", [
        ("门口和店里", "看 Malibu 的时候，你先看外面还是里面？",
         [("先看街上招牌一亮是什么效果", "a"), ("进去看人群和座位", "r")], "STREET CLUB"),
        ("吧台上方", "俯视吧台那一角，画面上有两件事。",
         [("辨一下室内座位和空位", "y"), ("看看灯带照出什么颜色", "a")], "BUILD CLUB"),
        ("手柄菜单", "用手柄打开这作的菜单，你先做什么？",
         [("多翻几栏找要看的功能", "navigation_information_review"), ("确认后回街头继续逛", "w")], "LAUNCH PC"),
    ]),
    ("经营一天的尾巴", "在容易见到的店面、天气、陈设之间选收尾活动", [
        ("超市管理", "超市能交给经理了，你会？",
         [("先自己看看游戏菜单怎么分栏", "t"), ("交给经理，想去做别的日常", "pace_flexible")], "SHOP"),
        ("海边有空", "还没准备收游戏，走到海边灯柱这段。",
         [("再看看这片夜色", "h"), ("摊开地图找一个下次想逛的区", "navigation_information_review")], "COAST PC"),
        ("夜店打烊般空闲", "吧台旁还有时间收拾，你想？",
         [("把装饰样子再调一调", "creative_edit_trial"), ("换出建筑页再看看整个屋子", "feedback_engine")], "BUILD"),
    ]),
    ("回忆夜城", "分别回顾熟图记忆、美术和新地方", [
        ("蓝字的店", "想起 Malibu 那块蓝招牌，你记得什么？",
         [("街外蓝字和店里紫灯的反差", "a"), ("终于认清入口在哪儿", "w")], "STREET CLUB"),
        ("一夜两样天", "回想开着动态天气玩，你更记得？",
         [("街景一变就是另一种颜色", "a"), ("在几种天气里都走过同一条路", "w")], "LAUNCH"),
        ("海边一段", "想起那排海边的白灯柱，你先想起？",
         [("同一色调里的棕榈和车灯", "a"), ("还有哪条街从那边没逛过", "w")], "COAST"),
    ]),
    ("回忆报纸与工作", "从过去读到的事物、角色、 order 中回想", [
        ("报纸翻着玩", "回想你点开日报的那次，什么有意思？",
         [("新闻让城里像在发生别的事", "s"), ("边栏夹着能试的工作", "q")], "NEWS"),
        ("第一单热狗", "想起刚看懂的第一份摊位订单，你记得？",
         [("订单上的那几个小图", "p"), ("站在小摊前的人", "r")], "DOG"),
        ("出租车做完", "想起你做完那次出租车任务，哪段舒服？",
         [("它让我认了新街区", "w"), ("功能库上的点数添了些", "g")], "TAXI PC"),
    ]),
    ("回忆外观", "区分视觉定调、亲手调整和空间构成", [
        ("红车侧面", "想起车辆页里的红车，你最愿意说起？",
         [("它经过预览后选定的样子", "a"), ("挑部位时试来试去的过程", "i")], "CAR"),
        ("家具摆好后", "回想自己用建筑模式时，哪刻最满意？",
         [("家具和吧台看着成了一体", "a"), ("腾出空位以后整个布局顺了", "y")], "BUILD"),
        ("俱乐部看下去", "想起俯视夜店那一屏，你印象深的是？",
         [("蓝紫灯和圆座", "a"), ("好几处都想走近看看", "w")], "CLUB"),
    ]),
    ("回忆城市长大", "选一条实际体验中有成果或偏好的线", [
        ("功能库开过", "回想功能库你点亮的一处，你喜欢什么？",
         [("自己从图里找到想开的那项", "p"), ("一直想开的那项终于有了", "g")], "VAULT"),
        ("店里看了一圈", "回顾经营过的游戏店面，你更在意？",
         [("它慢慢有了自己想要的风格", "a"), ("它最后按想法顺畅地运行", "y")], "SHOP BUILD"),
        ("带朋友介绍游戏", "想起玩到的夜城，你会先讲什么？",
         [("哪个城区最好认、最好逛", "w"), ("日报像在串起小城故事", "s")], "PC NEWS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BOSSGANGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BOSSGANG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只记录玩家在虚构夜城的体验偏好。分数和功能点均为游戏内数据，不推断现实品格。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="bossgangstercriminalempiresteam", title="黑帮霸主：地下帝国", game_ids=["steam-2774040"],
    scope="Windows 原生单人 1.0 版及已公开更新里的虚构城市、报刊、会所陈设、街头工作与视觉界面",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "BEF GAMES／Tripwire Presents，Steam 2025-10-31 抢先体验，2026-10-27 公开 1.0 正式；局部题以对应更新之后实际经历为条件。",
        "中文沿用 Steam 简中正式名；英文正式名 The Boss Gangster: Criminal Empire；早期页面路径保留 The Boss Gangsters : Nightlife。",
        "题目仅写截图和官方公告可核的室内陈设、汽车外观、夜城、报刊和合法的小摊/出租车小游戏；避开犯罪、实物武器和现实危险驾驶。",
    ],
    modes=[dict(id='default', label="黑帮霸主：地下帝国 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
