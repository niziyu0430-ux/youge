"""Axon TD: Uprising, the released PC tower-defense and level editor.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AXONTD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "Element Studios 的 Steam 简中正式商店",
           "https://store.steampowered.com/app/2296550/_/?l=schinese",
           "简中正式名、塔台升级、搭平台和连接路线、关卡编辑器及地图设计。",
           "原生 Windows 1.0 初版以后"),
    source("BOARD", "Element Studios 的游戏介绍及地图机制",
           "https://store.steampowered.com/app/2296550/",
           "扩展地块、连接岛、部分地图移动终点，生存随机池和塔台不同升级效果；战役中飞船坠落和机器 Axons。",
           "依赖特殊图块的题写明条件"),
    source("ONE", "Element Studios 的正式发行公告",
           "https://store.steampowered.com/news/posts/?enddate=1727452841&feed=steam_community_announcements",
           "正式发布包含五章战役、Quickplay、生存、地图编辑器。",
           "PC 本体 1.0 实装范围"),
    source("LATEST", "Element Studios 的正式补丁汇总",
           "https://steamcommunity.com/app/2296550/allnews/",
           "1.2 新增 Quickplay 入门 End Lines 和中级 Outer Rim；1.2.4 说明顶部信用点悬浮可看来源；官方确认 Blank Canvas 和 Islands 生存图。",
           "已释出地图和 UI"),
    source("PROG", "游戏内 Steam 正式成就与界面",
           "https://steamcommunity.com/stats/2296550/achievements/",
           "教程、战役额外目标、预置塔激活、全局升级、生存得分、Blank Canvas 及快速游戏满命成就。",
           "用游戏里的考察项，不要求排行榜"),
    source("EDITOR", "Element Studios 的编辑器界面演示",
           "https://www.youtube.com/watch?v=C0ZCmuJstAE",
           "网格、铺格、生成器、路径、波次、奖励、试跑及本地保存的真实操作项。",
           "预告内容仅采用 1.0 正式发行仍有的工具"),
    source("GRID", "Element Studios 的地图编辑器功能公告",
           "https://store.steampowered.com/news/posts/?enddate=1716595433&feed=steam_community_announcements",
           "版本 0.5.3 正式公告给出 Configure Grid、地图缩览、地图测试和设定。",
           "只写正式版可继续使用的本地功能"),
    source("STYLES", "Steam 英文产品页和本体功能",
           "https://store.steampowered.com/app/2296550/Axon_TD_Uprising_Tower_Defense?l=english",
           "塔台外观自定义、快玩生存和分数记录均是本体。",
           "外观题以已解锁皮肤为条件"),
]


GROUPS = [
    ("开这一局", "开始模式和地图偏好", [
        ("学铺平台", "刚进主菜单，还不熟怎么铺地块，你想先开哪项？",
         [("先进教程，看看新地块怎么接上去", "t"), ("开第一章，边跟剧情边摸索", "s")], "PROG"),
        ("入门和中级", "快速游戏里看到 End Lines 和 Outer Rim，你选哪张？",
         [("先走入门的 End Lines，把地块摆顺", "t"), ("直接试中级的 Outer Rim，看看图长什么样", "w")], "LATEST"),
        ("剧情后换玩法", "打完这一章，今晚还能再玩一局。你选什么？",
         [("接下一章，看看飞船坠落后的事", "s"), ("开一轮生存，试试这次随机到的配置", "i")], "BOARD"),
    ]),
    ("自己改这张图", "选择画面地块用在哪里", [
        ("铺地块或预留", "有一块平台能放，你想先拿它做什么？",
         [("接在路边，留一块摆新塔的位置", "b"), ("接到现有路上，看看路线能新添几格", "p")], "BOARD"),
        ("桥接新岛", "刚够铺到旁边浮岛。你会把地块放哪？",
         [("连上那座岛，把新区域打开", "w"), ("加宽眼前这块平台，留地方把图摆整齐", "a")], "BOARD"),
        ("终点方块", "这张图能放新终点，你想怎样试？",
         [("挪到地图另一侧，看看线路变成什么样", "i"), ("先保留原来的终点，把原图里的路线弄懂", "p")], "BOARD"),
    ]),
    ("在塔台菜单里挑", "分配科技和免费游戏资源", [
        ("想试新塔", "现有塔升级和放一座新塔，你这轮先做哪件？",
         [("升级老塔，看看下一级的新效果", "g"), ("放没见过的塔，试它放在格子里是什么样", "i")], "CN"),
        ("预置还是亲手摆", "地图上有座可激活的预置塔，你先做什么？",
         [("先激活它，看看它原先摆在那里管什么", "p"), ("先摆一座自己的塔，试我想到的地图样子", "b")], "PROG"),
        ("两个升级图标", "一座塔的两个升级都能点，你怎么挑？",
         [("选保留原效果的，继续现在的搭法", "y"), ("选会改变效果的，试一次新搭法", "i")], "BOARD"),
    ]),
    ("看清游戏的读数", "在开下一波前最想了解什么", [
        ("顶部信用点", "信用点比刚才多了一截。你先看哪里？",
         [("把鼠标放在总数上，看看这笔从哪来", "management_status_review"), ("打开塔台列表，先看这轮能添哪个", "b")], "LATEST"),
        ("战役蓝图树", "回到战役科技树，你先看哪一块？",
         [("看上次解锁的，准备在下一关试用", "t"), ("往后翻，想好下一次想解锁什么", "g")], "BOARD"),
        ("生存随机配置", "生存开局拿到几样不熟的塔或科技，你先做什么？",
         [("逐个读说明，先看它们能带来什么变化", "navigation_information_review"), ("起一轮小布局，先看看这些图标实际长啥样", "i")], "BOARD"),
    ]),
    ("一关留不留时间", "在主线目标与自己的挑战之间选", [
        ("额外目标", "战役还剩一个额外目标，你愿意留一会儿吗？",
         [("留下把额外目标补完，再进下一章", "c"), ("按眼前的结果过关，接着看剧情", "q")], "PROG"),
        ("快速游戏掉命", "快玩放过去一只 Axon，这局你会怎么选？",
         [("重来，这次想刷到一命都不掉", "k"), ("把这局打完，先认全后面的波次", "t")], "PROG"),
        ("生存前半段", "生存往后还有新波次，你现在想怎么做？",
         [("把这轮接着玩，看看后面的局面", "w"), ("重开同一图，看看能不能把开局摆得更顺", "t")], "BOARD"),
    ]),
    ("当地形设计师", "在地图编辑或单人图里取舍", [
        ("空网格成图", "打开放着空网格的编辑器，你先做哪一步？",
         [("先铺地图边缘，定下整张图的形状", "a"), ("先摆入口到终点之间的路，试试怎么连", "creative_edit_trial")], "EDITOR"),
        ("打样还是试跑", "自制图大致成形，你先测试还是继续细改？",
         [("先试跑，看第一波在图上走成什么样", "f"), ("继续挪几块地，让整体看起来更顺眼", "a")], "EDITOR"),
        ("快速图边界", "快速游戏开局只看得见几块平台，你先考虑什么？",
         [("这张图往哪一边扩出来会最有意思", "w"), ("先用眼前的位置，等有需求再加格子", "management_status_review")], "BOARD"),
    ]),
    ("换一套节奏", "是否尝试另一种单人玩法或外观", [
        ("Blank Canvas", "进 Blank Canvas 又抽到没用过的科技，你怎么选？",
         [("先试新科技，看看和这局的格子合不合", "i"), ("留熟悉搭法，这次想再往后多玩几波", "t")], "BOARD"),
        ("外观挑新旧", "塔台刚解锁新外观，马上要开一局。你怎么选？",
         [("换上新外观，想看它放进地图后的颜色", "a"), ("先用熟悉那款，进地图能马上认出来", "navigation_information_review")], "STYLES"),
        ("看同张图两种玩法", "一张快玩图已经通了，你怎么花下一局？",
         [("同一张图换一套升级，试试会变成什么样", "b"), ("挑另一张快玩图，从新的地形开始", "w")], "ONE"),
    ]),
    ("短时间给什么", "选择有限游戏时间里的安排", [
        ("先试一波就停", "地图编辑里有个转弯没试跑过，你打算怎么收尾？",
         [("跑一波看它怎么走，再决定留不留", "f"), ("先保存当前版，下次还想接着改", "game_recording")], "EDITOR"),
        ("首章再开", "第一章打过去了，回菜单你会先补哪部分？",
         [("再进开场，看看上次漏了哪些小目标", "c"), ("继续下一章，想知道飞船的事往哪走", "s")], "PROG"),
        ("普通生存后", "刚在普通生存里打完一轮，下一次你会定什么目标？",
         [("想打到更高波次，继续磨这张图", "k"), ("试另外一张生存图，想多看看可用地块", "w")], "LATEST"),
    ]),
    ("哪些画面留得住", "回顾对地图、机器或造型的感受", [
        ("第一眼的图块", "回想第一次把几个格子摆成一条路，哪点更过瘾？",
         [("原先断开的地方，真的能连到一起", "b"), ("看一格一格摆下来，最后整图都有了轮廓", "a")], "BOARD"),
        ("塔台效果", "哪种变化让你最记得那座塔？",
         [("升级后外形和动作突然变了", "a"), ("同一座塔加一个效果，整个搭法都不一样", "b")], "CN"),
        ("机器人第一眼", "回想那些 Axon，你记得哪个特点更多？",
         [("有些机器在画面上突然换了位置", "w"), ("看到几种机器的造型就能认出是谁", "c")], "BOARD"),
    ]),
    ("什么是自己的成绩", "回顾达成目标或得分的动力", [
        ("额外目标过关", "回想拿到第一个额外目标的感觉，你满意在哪？",
         [("那一关终于算是被我玩全了", "c"), ("找到了个自己原来没想到的办法", "p")], "PROG"),
        ("无损通关", "快玩第一次不掉命通关，你会提哪件事？",
         [("我终于把这张图做到了无损", "k"), ("玩熟以后，每一波的节奏都能跟上", "t")], "PROG"),
        ("生存高分", "生存拿到更高分，回头看你会记得什么？",
         [("自己比上次多撑了好几波", "f"), ("这次的随机塔正好搭出了新东西", "i")], "PROG"),
    ]),
    ("故事和世界", "回顾推动自己继续玩的理由", [
        ("飞船坠落", "还记得战役刚开始那段吗？什么让你想玩下去？",
         [("飞船落下之后，人怎么离开这个星球", "s"), ("想看看这个星球上还能遇到什么地方", "w")], "BOARD"),
        ("以为是普通差事", "回想主角接这趟差事，你喜欢哪种开头？",
         [("原本很平常，后来局势突然变了", "s"), ("一开始跟着一个人，不用先了解整个世界", "r")], "BOARD"),
        ("自己做的关卡", "如果保存一张自制图作纪念，你会留什么样的？",
         [("一眼就能认出来是我画的地貌", "a"), ("每次试跑还能改出点新走法的图", "i")], "GRID"),
    ]),
    ("下一次想玩什么", "回顾再次打开的兴趣", [
        ("随机塔的一局", "回想生存随机给塔，你喜欢的是什么？",
         [("抽到没见过的搭配，想马上试一下", "i"), ("同一张图也能越玩越熟，看到自己有进步", "t")], "BOARD"),
        ("选择一张快玩图", "玩过几张快玩图以后，什么会让你再回来？",
         [("地图已经熟了，想把自己的结果再推一点", "k"), ("地图做得不一样，还想见到新的路线样子", "w")], "ONE"),
        ("编辑器能留住什么", "回想测试自制图时，你最爱哪一刻？",
         [("看第一波顺利走完我画的地图", "b"), ("试跑里发现不顺眼的地方，又能动手改", "creative_edit_trial")], "EDITOR"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AXONTDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AXONTD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="2024 年 9 月 27 日 1.0 独立正式发行，少量地图题引用已发行的 1.2 内容。对战为虚构机器与格子地图。核心选项都可以从单人本体体验回答，地图制作题可换普通模式。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="axontduprisingsteam", title="铁壁矩阵：轴突塔防", game_ids=["steam-2296550"],
    scope="Steam 原生 Windows 正式版的战役、单人快速游戏、生存及本地地图编辑。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "英文搜索名 Axon TD: Uprising。编辑题只涉及本地布置、测试与保存。",
    ],
    modes=[dict(id='default', label="铁壁矩阵：轴突塔防 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
