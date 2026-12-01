"""Dedicated scenes for Gridpop's Windows release of Isle of Arrows.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ISLEOFARROWS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 版官方产品页",
           "https://store.steampowered.com/app/1946970/Isle_of_Arrows/?l=schinese",
           "Windows 本体 2022-09-08、简中、随机板块、游戏金币跳过、道路旗帜花园与酒馆、模式和奖励",
           "使用已发行 Steam 正式版"),
    source("GRID", "Gridpop 游戏官网",
           "https://gridpop.co/isle/",
           "旗帜拓地、道路、塔和花园、相邻的箭楼受酒馆加成、本体单人战役挑战和每日模式",
           "开发者本体说明"),
    source("RULE", "Gridpop 官方开局功能介绍",
           "https://steamcommunity.com/app/1946970/allnews/#:~:text=5%20things%20to%20know%20before%20starting%20Isle%20of%20Arrows",
           "下一块预览、花游戏金币跳过、板块可旋转、须邻接、奖励升级建筑、波次数字可点击查详情和快进",
           "按 2022-09-07 正式发行前一日的本体说明"),
    source("TRAIN", "Gridpop 训练场和预览更新",
           "https://steamcommunity.com/app/1946970/allnews/#:~:text=Patch%20notes%20for%20October%205%2C%202022",
           "训练场和 Archer's Oath 起始可用，摆放范围/高亮，战役解锁挑战、训练场解锁日常防御，公会旗信息和关闭云层",
           "2022-10-05 已上线补丁"),
    source("GUILD", "Gridpop 寻路者公会更新",
           "https://steamcommunity.com/app/1946970/allnews/#:~:text=Patch%20notes%20for%20November%201%2C%202022",
           "寻路者可在指南石背后接路，黄色断路提醒，塔与高地、卡牌库存菜单",
           "2022-11-01 已上线补丁，公会情境仅问玩家玩到时"),
    source("LOCAL", "Gridpop 简中与统计更新",
           "https://steamcommunity.com/app/1946970/allnews/#:~:text=Patch%20notes%20for%20November%2030%2C%202022",
           "官方简中、每日模式有统计弹窗、新游戏会覆盖现有存档",
           "2022-11-30 已上线补丁"),
    source("NEXT", "小岛旗帜与下张牌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1946970/ss_0b2fadd7fad9b3507bb18cf4a502452fa9d066d0.1920x1080.jpg?t=1688661839",
           "底部当前旗帜、下一块箭楼和花金币前进按钮，顶上显示开启下一波与粉红数字",
           "正式 Windows 本体 Steam 官方游戏画面"),
    source("PREVIEW", "板块落点预览",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1946970/ss_d5d316d15a011309ce6879be0b33dc87c50a31d6.1920x1080.jpg?t=1688661839",
           "边缘空白网格、旗帜扩大范围的绿色预览及放置确认",
           "正式 Windows 本体 Steam 官方游戏画面"),
    source("STOCK", "Stockpile 库存事件",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1946970/ss_fcb01dfcdc824f8db8ab8985705ac862a24b3a76.1920x1080.jpg?t=1688661839",
           "图上是扩地卷轴、旗帜、金币和跳过按钮",
           "正式 Windows 本体 Steam 官方游戏画面"),
    source("BRIDGE", "桃色远景接路",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1946970/ss_00ac5c508fe608bb2fdabfd8074f808b68d7d080.1920x1080.jpg?t=1688661839",
           "板块放置预览悬空绿色长条延伸，有桥形图标与所需数量",
           "正式 Windows 本体 Steam 官方游戏画面"),
    source("INDEX", "已见板块与奖励图鉴",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1946970/ss_2525ba3ae84c25490c7f87f05241692b4b5a2827.1920x1080.jpg?t=1688661839",
           "道路、箭楼、冰霜陷阱和蓝图等卡的类型、外观与文字",
           "正式 Windows 本体 Steam 官方游戏画面"),
    source("BLUE", "青绿满岛正式实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1946970/ss_58882f0ec4203afed5e0062e5c6d4d16ba6d1456.1920x1080.jpg?t=1688661839",
           "青绿色天空、两块浮空岛、回折路径、绿地、不同屋顶、右上快进",
           "正式 Windows 本体 Steam 官方游戏画面"),
]


GROUPS = [
    ("先用当前牌还是跳", "当两种可选做法都有用时作取舍", [
        ("旗帜和下一张箭楼", "手里是旗帜，下张箭楼已经看得见。你要把旗放下吗？",
         [("先摆旗，给箭楼留点地方", "y"), ("用金币跳过旗，早点摆箭楼", "q")], "NEXT"),
        ("当前一块不顺手", "这块还用得上，只是没落到最理想的点。你会？",
         [("找个能用的位置摆了", "i"), ("花金币，换成已经看见的下一块", "b")], "RULE"),
        ("需要留块地", "下一张是条路径，但这张正好能填路边的空格。你会？",
         [("先留下空格，留给后面的路", "y"), ("先用眼前这块，路再找地方接", "i")], "RULE"),
    ]),
    ("旗帜扩岛", "在延长有用的边和开辟新空间之间选择", [
        ("靠水边的旗", "旗帜放下前，绿色框告诉你哪块地会拓出来。你挑哪边？",
         [("扩现有道路旁边的那片", "y"), ("朝另一角扩，给以后留余地", "w")], "PREVIEW"),
        ("小岛刚开局", "小岛刚起步，你想给现在的路腾位置，也想往新方向接。旗往哪放？",
         [("放在现在用得上的边上", "y"), ("开一片现阶段还没用到的地", "i")], "GRID"),
        ("旗帜和高地", "旗子在高地上能扩得更远。你会优先看哪边？",
         [("先找高地可扩到多少格", "p"), ("先看哪一侧正好缺地方", "y")], "GUILD"),
    ]),
    ("路块怎么摆", "利用可见摆放预览和道路规则", [
        ("当前这块是弯道", "一段弯道两头都摆得下。你想把路接到哪里？",
         [("先向岛内弯，利用现在的空格", "y"), ("朝岛边弯，准备把岛接得更远", "w")], "RULE"),
        ("桃色岛的缺口", "路到空中断开了，预览说这个位置要用桥。你会？",
         [("用桥接过去", "y"), ("换到已有岛面找下一种摆法", "p")], "BRIDGE"),
        ("指南石的黄色提示", "用寻路者时，落点亮黄提示会切断接好的路。你怎么定？",
         [("确认这条路是不是有意要改", "p"), ("换个落点，保留现有路径", "y")], "GUILD"),
    ]),
    ("花园和酒馆", "在随机摆件中考虑以后与当下", [
        ("第一块花园", "第一块花园来了，正好有一个靠路的空格。你会？",
         [("先放到边上，给路旁留位置", "y"), ("先用最顺手的空格，开始拿金币", "g")], "GRID"),
        ("酒馆挨哪几座", "一块酒馆能挨着现成的箭楼，也能摆到你想继续建的区域。你选？",
         [("挨已建好的箭楼，马上见到变化", "f"), ("在打算继续建的区域先占个位", "y")], "GRID"),
        ("刚好够跳板的钱", "花园让金币够跳过当前板块。眼前这块也能凑合，你会？",
         [("就这块找个位置，留着钱", "management_status_review"), ("花金币，换下张更想摆的", "i")], "BASE"),
    ]),
    ("放置预览", "验证屏幕信息再确定游戏动作", [
        ("塔的范围亮起来", "拖着塔时，路上有几格高亮。你怎么决定放哪里？",
         [("换几处预览，看看能覆盖哪里", "p"), ("直接放在你本来想留给它的位置", "y")], "TRAIN"),
        ("弯道转向的试放", "一块弯道转过来可以往另一侧摆。你先怎么做？",
         [("多转一个方向，看看岛面还能怎么用", "i"), ("用已经看顺的方向落下", "pace_flexible")], "RULE"),
        ("空格不相邻", "看着挺合适的空格不能放，因为没连现有板块。你会？",
         [("沿已连起来的边缘换个点", "p"), ("换一套扩岛思路，下次再补这个角", "y")], "RULE"),
    ]),
    ("奖励与事件", "选择保留、立即使用或改建", [
        ("仓库存货弹出来", "仓库给了旗帜、金币和扩地卷轴。你先考虑选哪种？",
         [("拿旗，马上多出落脚处", "y"), ("拿金币，多留一次跳板块的余地", "management_status_review")], "STOCK"),
        ("新事件没把握", "随机事件出现了，按钮也允许跳过。这回你会？",
         [("试着选一个还没见过效果的", "i"), ("直接跳过，按原计划走", "q")], "BASE"),
        ("图鉴上看到蓝图", "翻到蓝图，发现它会改变接下来的板块。你会先看什么？",
         [("看看这会给铺路带来什么新机会", "b"), ("把图鉴关上，回棋盘看还有什么位置", "y")], "INDEX"),
    ]),
    ("下一波怎么开", "在信息、节奏和结果反馈间权衡", [
        ("粉红波次数字", "要开下一波了，入口旁的粉红数字能展开。你会先点吗？",
         [("点开看下一波的构成", "management_status_review"), ("直接开始，自己看棋盘怎么跑", "f")], "RULE"),
        ("第一次开波", "这回第一座箭楼和道路都摆下来了。你还想再看什么？",
         [("确认刚才定的路线，再点开始", "navigation_information_review"), ("直接开波，盯着自己的摆法有没有用", "f")], "NEXT"),
        ("解锁加速后", "有了快进，开波后你想怎么观察棋盘？",
         [("原速看新布置的效果", "f"), ("熟悉的回合加速过去", "pace_flexible")], "RULE"),
    ]),
    ("开始与回到哪一局", "在训练、战役和解锁后选择", [
        ("第一次开菜单", "训练场和 Archer's Oath 都能开。你从哪个开始？",
         [("先在训练场弄懂最常用的板块", "t"), ("直接进战役，边玩边学", "i")], "TRAIN"),
        ("训练场之后", "训练场过了，日常防御也开了。下一局你怎么选？",
         [("继续把当前战役往下打", "q"), ("去看日常防御这次的规则", "w")], "TRAIN"),
        ("中断的局", "菜单还有上次未完成的小岛，新开会覆盖。你怎么选？",
         [("接上次那局，把没做完的做完", "q"), ("开一局新的，重新从小岛摆起", "i")], "LOCAL"),
    ]),
    ("浮岛留下的样子", "在造型和自己搭出的空间间回忆", [
        ("最初的几个格子", "早期岛上只有几座塔和小片水面。哪一点最像你的岛？",
         [("我亲手摆出的路拐了几次", "y"), ("白墙、水格贴在一起的样子", "a")], "NEXT"),
        ("旗帜第一次拓地", "第一次把旗摆到岛边，看着岛往外长。哪一刻你最记得？",
         [("高亮格预告了哪里会变", "f"), ("新岛边让我有了接路的想法", "i")], "PREVIEW"),
        ("两片浮岛", "玩过有青绿天色的岛后，哪样让你记得它？",
         [("浮岛阴影和小房顶的颜色", "a"), ("弯了好多次才接起来的路", "y")], "BLUE"),
    ]),
    ("学会了什么", "分别关注训练、反馈与预先规划", [
        ("训练场能说清的东西", "打完训练场回看，你最想保留哪项本领？",
         [("看着落点把一块摆稳", "t"), ("从各种块里看出岛可以长成什么样", "i")], "TRAIN"),
        ("波开始的一刻", "开始第一波以后，哪种感觉让你想继续摆？",
         [("看见板块在游戏里起作用", "f"), ("已经想到下一回合的新空间", "y")], "BASE"),
        ("第一次会看下张", "从只看当前板块到留意下一张，你还记得什么？",
         [("两块连着放，岛的形状终于顺了", "y"), ("手里这块可以先不着急决定", "pace_flexible")], "RULE"),
    ]),
    ("遇见新板块", "回想新随机内容的吸引点", [
        ("第一次碰到酒馆", "最初读酒馆的说明，你为什么还记得它？",
         [("原来邻着箭楼还能产生效果", "p"), ("小小一间房摆进岛里挺好看", "a")], "GRID"),
        ("图鉴开了一页", "再翻板块图鉴时，你最想看看哪类东西？",
         [("找以前很少在岛上见过的块", "c"), ("弄懂和下局摆放最有关的说明", "b")], "INDEX"),
        ("关卡随机给奖励", "平常会抽到不同奖励卡。你最期待的是哪一点？",
         [("碰上之前没见过的东西", "c"), ("临时改一处已经安排好的布局", "i")], "BASE"),
    ]),
    ("愿意再开哪一类局", "回想重复游玩的具体理由", [
        ("下一局还是从旗开始", "准备从小岛重开时，你最想看到什么？",
         [("哪怕开场相似，后来会长成什么形状", "i"), ("用上回学到的放法，把路接顺一些", "t")], "GRID"),
        ("日常统计弹窗", "玩过日常防御后，看到这一局的统计，你会更在意什么？",
         [("自己这局具体走到了哪", "game_recording"), ("给定规则怎样改变了摆岛的感觉", "p")], "LOCAL"),
        ("挑战玩法", "试玩了挑战模式后，什么更能把你带回菜单？",
         [("换个规则，重新找板块的摆法", "i"), ("继续练刚才没上手的那一关", "t")], "TRAIN"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ISLEOFARROWSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ISLEOFARROWS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="所有放置、资源和目标均为虚构浮空棋盘。单人战役的基础场景贯穿全卷，未解锁公会、挑战或每日模式均可换题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="isleofarrowssteam", title="箭之岛", game_ids=["steam-1946970"],
    scope="Gridpop 2022-09-08 正式发行的 Windows 单人本体，含 2022 年 10 月新增训练场、11 月简中，以及已推出的本体更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方简中商店名《箭之岛》，商品描述另写《箭之岛屿》，英文 Isle of Arrows。",
        "不以手机移植、排行榜连接或某一项时期限定活动可用为前提。",
    ],
    modes=[dict(id='default', label="箭之岛 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
