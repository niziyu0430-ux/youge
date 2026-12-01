"""Dedicated scenes for Putao Game's Windows Steam release of 三国群英之兵临天下.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BINGLINTIANXIA_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 开发商简体中文产品说明",
           "https://store.steampowered.com/app/1998660/_/?l=schinese",
           "原生 Windows、免费公开正式本体、三国人物和五行势力羁绊、进阶封爵觉醒淬魄、纵横战场的过五关斩六将和方圆的沃土页",
           "取该 App 已推出内容，商业入口与玩法参数不参与计分"),
    source("HUB", "开发商发布的游戏维护消息",
           "https://steamcommunity.com/app/1998660",
           "发布纪录和同 App 2026-03-20 修复张鲁对董袭时异常的公告",
           "证明该 App 有公开发行后维护记录，不能用于推定目前任意服务区在线"),
    source("HOME", "正式版主界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_adea23f6f575d3b5ba937395a94194cd22c4d8d8.1920x1080.jpg?t=1661161600",
           "纵横战场、活动副本、方圆、大事件，底部阵容、背包、任务和邮件入口",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
    source("TEAM", "正式版阵容选择",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_38582e15dfd9d974e8727e4e81ec08beb525e64f.1920x1080.jpg?t=1661161600",
           "全部、刀兵、弓兵、骑兵、枪兵、武将筛选、导入队伍、培养过的卡牌与位置预览",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
    source("CAO", "曹彰的武将详情",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_f757268ae46d934ade9d615c54fc823b9f80bcb4.1920x1080.jpg?t=1661161600",
           "左侧立绘和星级，人物姓名、右侧骑马模型、属性、觉醒、装备槽、进阶预览与技能入口",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
    source("BATTLE", "正式游戏关卡画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_aef870810ab5c311e1ee9d08292e771c7be51c4b.1920x1080.jpg?t=1661161600",
           "虚构场景中顶部倒计时、小地图、两边进度，底部武将卡列和动画",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
    source("CHAPTER", "赤壁大战的章节地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_06a8cf21cd4e3a81c8e8603046ea157bba5e2de2.1920x1080.jpg?t=1661161600",
           "普通、精英、世界选项卡，赤壁大战章节节点和关卡星级，赤壁大战上、中、下",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
    source("LAND", "方圆沃土州郡页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_3f3c66db9116f268ac55d0787d23044042974f7e.1920x1080.jpg?t=1661161600",
           "州郡总览、州名列表、占领郡城数、累积收益和领取、规则",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
    source("WORLD", "已玩到的方圆大地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1998660/ss_f673acf6b96e31e8674b77471710de1d5bdc01db.1920x1080.jpg?t=1661161600",
           "西南与东南几处游戏城标、朝议、排名、战报、军职、天下和规则与倒计时",
           "该 Steam App 开发商提供的 Windows 正式本体游戏画面"),
]


GROUPS = [
    ("打开游戏先去哪", "在三个不同按钮对之间安排一次会话", [
        ("任务和纵横战场", "主界面的任务有提醒，纵横战场也能进。你先点哪边？",
         [("看任务里有什么要收尾", "q"), ("先去纵横战场挑一关", "t")], "HOME"),
        ("阵容和背包", "刚回主界面，阵容和背包都在底栏。先打开哪个？",
         [("打开阵容，看最近一直在用的人", "b"), ("打开背包，看看刚拿到的东西", "c")], "HOME"),
        ("活动和大事件", "回来时游戏里有个活动提示，大事件也能看。先去哪？",
         [("先点活动副本，看看有哪些关", "q"), ("先翻大事件，弄清本次提示说的什么", "navigation_information_review")], "HOME"),
    ]),
    ("找武将的办法", "用角色名、筛选和羁绊明确找法", [
        ("阵容筛选入口", "刚想找一位没带过的武将，名单挺长。你怎样找？",
         [("用武将筛选缩小名单", "navigation_information_review"), ("留在全部，翻翻之前没留意的人", "w")], "TEAM"),
        ("看到少用的武将", "阵容里有个眼熟的人一直没用过。你先查什么？",
         [("看这张卡属于哪个势力", "r"), ("看看和队里谁有羁绊", "b")], "BASE"),
        ("导入队伍前", "阵容页能导入队伍，也能自己逐张看。你这次怎么开？",
         [("导入以前顺手的队伍", "pace_flexible"), ("自己从卡片里重新挑人", "i")], "TEAM"),
    ]),
    ("武将详情", "在确切面板入口间取舍", [
        ("曹彰的详情页", "点开曹彰，右边有「进阶预览」和「技能」。你先看哪边？",
         [("看进阶后他会变成什么样", "g"), ("看看他的专属技能叫什么", "b")], "CAO"),
        ("属性与觉醒", "武将页里能看属性和觉醒。时间只够先弄懂一块。",
         [("先看当前属性和等级", "management_status_review"), ("先看看觉醒那一页还能提升什么", "g")], "CAO"),
        ("功劳留给谁", "这回游戏里的养成材料有限，你优先给谁？",
         [("给现在常用的武将", "g"), ("先培养喜欢但还很少出场的武将", "r")], "BASE"),
    ]),
    ("关系和人物", "在选人与收集中问真实偏好", [
        ("看见缘分组合", "两张武将卡能组成一项缘分，你另有个喜欢的人还没带上。怎么选？",
         [("先把这组缘分凑起来", "b"), ("先带喜欢的人，另一人以后再补", "r")], "BASE"),
        ("看五行还是看样子", "备选武将里有没用过的五行，也有你一眼就喜欢的立绘。你先点开谁？",
         [("点开五行和常用角色不同的", "b"), ("先看看立绘吸引我的这个人", "a")], "BASE"),
        ("阵容位置还空着", "阵容里还有一个位置，你的卡里有好几个人能放进去。你会？",
         [("从有现成羁绊的人里挑", "b"), ("从平常没带上的人里挑一个", "i")], "TEAM"),
    ]),
    ("章节怎么走", "从真实节点、星级和已有模式中做取舍", [
        ("赤壁中段能开了", "赤壁大战上篇已经亮起星标，中篇也能进。你会先做哪个？",
         [("进中篇，接着看赤壁的故事", "s"), ("回上篇，补自己漏掉的星", "c")], "CHAPTER"),
        ("普通与精英页", "章节上方可以看普通和精英。普通还没走完，你先去哪里？",
         [("继续走普通的下一关", "q"), ("翻精英页，看有没有自己想试的关", "t")], "CHAPTER"),
        ("关卡之间夹一段", "已见到赤壁前的「大战前夕」，有空再打一段。你想？",
         [("直接去按节点排列的下一关", "q"), ("先把前面的事再捋清楚", "s")], "CHAPTER"),
    ]),
    ("纵横战场", "在模式、奖励和想看的剧情之间选", [
        ("五关和六将", "纵横战场里同时看见过五关、斩六将。空档只打一边，你选？",
         [("走过五关，接着看沿途剧情", "s"), ("进斩六将，看看自己这次有没有进步", "t")], "BASE"),
        ("过完一关以后", "过五关刚结算完，五关商店也能开。你先做什么？",
         [("去里面看关卡奖励能换什么", "c"), ("继续进去玩下一关", "q")], "BASE"),
        ("继续主线前", "你在主界面，活动副本和剧情章节都还没玩完。你会？",
         [("体验一段不同的副本", "w"), ("回到正在读的三国故事", "s")], "HOME"),
    ]),
    ("屏幕上的反馈", "观察可见的不同反馈以便下一次选择", [
        ("关卡开头", "刚进一关，顶部倒计时和底部卡片都在。你先看哪边？",
         [("看这一关剩余时间", "management_status_review"), ("看常用角色这轮卡片的变化", "f")], "BATTLE"),
        ("第一次看专属演出", "章节里刚出现一个没见过的武将演出。你接下来会？",
         [("等看完这位的动作和特效", "a"), ("先盯队伍面板，看看关卡进展", "management_status_review")], "BATTLE"),
        ("普通关少了星", "章节页显示一关没拿满星。你会怎么走？",
         [("马上回那关再试一回", "t"), ("先开前面没玩过的节点", "w")], "CHAPTER"),
    ]),
    ("游戏地图的信息", "把注意力分给范围说明、个人数据或已有任务", [
        ("沃土的州郡页", "沃土右边能展开州郡，还显示累积收益。你先看哪块？",
         [("点开一个州，看有哪些郡城", "w"), ("先把显示的累积收益领了", "management_status_review")], "LAND"),
        ("方圆的下面一栏", "方圆大地图底下有「战报」也有「规则」。要想起上次发生什么，你点哪？",
         [("看战报，找到自己那次记录", "game_recording"), ("先看规则，想明白记录里的意思", "p")], "WORLD"),
        ("地图上的下一格", "普通章节有已通关和未走到的节点。你先看哪边？",
         [("浏览下一关在整条线上哪一段", "navigation_information_review"), ("先回看已打过的关留下的星级", "game_recording")], "CHAPTER"),
    ]),
    ("回忆最想养谁", "回顾造型、养成反馈、角色偏爱", [
        ("曹彰的两副样子", "第一次点开曹彰的页面，你更愿意停在哪个画面？",
         [("左边那张人物立绘", "a"), ("右边骑马的角色模型", "r")], "CAO"),
        ("留下来的武将", "回忆阵容里一直留下的那位武将，为什么会留他？",
         [("从一开始就喜欢这个人", "r"), ("看得见我一步步把他练起来", "g")], "BASE"),
        ("凑起来的缘分", "想起你真正做成的一组武将缘分，哪点更有意思？",
         [("游戏里认出了这些人物的关系", "s"), ("自己从卡里把这一组凑齐了", "c")], "BASE"),
    ]),
    ("记住故事哪一段", "以章节地图、玩法故事为回顾", [
        ("赤壁地图的一串节点", "看到赤壁上、中、下整个排成一条线。你更想保存什么印象？",
         [("几段故事从前夕接到后来", "s"), ("关卡地图像一卷摊开的画", "a")], "CHAPTER"),
        ("过五关的印象", "回想第一次玩过五关，什么让你还想往后试？",
         [("想接着看后面的历史改编段落", "s"), ("想把自己能通过的关再推远一点", "t")], "BASE"),
        ("游戏里的三国", "回忆主界面和章节里看过的人和景，你先记住什么？",
         [("原来熟悉的人在游戏里是什么样", "r"), ("那些大场景和界面画法", "a")], "HOME"),
    ]),
    ("在哪看到进展", "回顾追求的可见结果", [
        ("普通章第一次走通", "打完一个普通章节，看见原来空白的几处都亮起来。你最满意什么？",
         [("终于接起完整的一段故事", "s"), ("亲手把一个个节点推到了底", "q")], "CHAPTER"),
        ("一次很想留下的战报", "玩过方圆后，你为什么会回到战报里多看一眼？",
         [("想知道上次那条记录是怎么来的", "p"), ("想看看和自己前一次差了多少", "game_recording")], "WORLD"),
        ("阵容页里看到变化", "隔一段时间重看阵容，你最愿意比什么？",
         [("谁从没上场变成了常用人选", "r"), ("哪张卡被我一步步养上来了", "g")], "TEAM"),
    ]),
    ("有什么想再打开", "以具体菜单或初始场景回忆回访动机", [
        ("还想继续排一队", "回想阵容中已经搭好的一队，还有什么会让你再进阵容页？",
         [("留着原来的人，再试一组新关系", "b"), ("想再找齐某几个自己熟悉的人", "c")], "TEAM"),
        ("还有空白州的地图", "回想沃土州郡表，你最想再看什么？",
         [("各个州长什么样，地图还能翻到哪", "w"), ("哪些地方已经留有我的进度", "game_recording")], "LAND"),
        ("最想再点哪个入口", "想起每次进游戏那排按钮，什么最能让你再开？",
         [("去看看还没看完的章节", "s"), ("打开队里最常用的角色继续养", "g")], "HOME"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BINGLINTIANXIAS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BINGLINTIANXIA_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="以用户实际玩过的 PC 在线本体为准，主线及一般角色/菜单为替换。题只问历史题材游戏里的角色、地图和界面。当前每个服务区和模式的可用性未逐一实测。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="binglintianxiasteam", title="三国群英之兵临天下", game_ids=["steam-1998660"],
    scope="Putao Game (Beijing) Limited 发行的原生 Steam Windows 本体，2022-07-15 已公开，简中界面、字幕与语音。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "用官方全名及确切 App 区别《三国群英志》、宇峻奥汀编号系列和其他同名作品。",
        "题内没有账号、付款、抽取、实物武器、现实军事做法。线上地图仅供已见过相应菜单的玩家。",
    ],
    modes=[dict(id='default', label="三国群英之兵临天下 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
