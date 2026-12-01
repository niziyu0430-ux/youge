"""Tiberian Sun and Firestorm, original PC release on Steam.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TIBERIANSUNFIRESTORM_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "EA 在 Steam 的简中商品页",
           "https://store.steampowered.com/app/2229880/_/?l=schinese",
           "同 App 含《泰伯利亚之阳》和《火线风暴》；等角画面及具有环境光的地图。",
           "只引用当前正传及资料片内容"),
    source("PLAY", "Westwood 正传原版手册 第 33–35 页",
           "https://cnc-comm.com/files/TS-Manual.pdf#page=33",
           "新战役选 GDI 或 Nod，单人练习 Skirmish，战役难度，载入窗口记录保存时间。",
           "原版单机菜单"),
    source("SIDE", "Westwood 正传原版手册 第 37–39、43 页",
           "https://cnc-comm.com/files/TS-Manual.pdf#page=37",
           "侧栏左右两列区分建筑和单位，悬停显示游戏信用点花费，侧栏显示电力以及雷达。",
           "题目只取游戏 UI"),
    source("OPTIONS", "Westwood 正传原版手册 第 45–46 页",
           "https://cnc-comm.com/files/TS-Manual.pdf#page=45",
           "游戏中有保存、重开、任务简报、游戏速度、滚屏速度、音乐与音效分别调节。",
           "单机菜单取舍"),
    source("CAST", "Westwood 正传原版手册 第 7–10 页",
           "https://cnc-comm.com/files/TS-Manual.pdf#page=7",
           "GDI 的 McNeil、Solomon，Nod 的 Kane、Slavik、Oxanna，被遗忘者的 Tratos 和 Tacitus 故事。",
           "角色档案和阵营剧情回顾"),
    source("FIRE", "Westwood 原版《Firestorm》手册",
           "https://manuals.plus/m/61e679bc2f65fb6677bc2b121bfe9eecf6d6372c55165116e7a5ff8ab4f8e76a.pdf#page=4",
           "资料片承接原版故事，包括 GDI、Nod 和虚构电脑 CABAL。",
           "仅历史发行的资料片"),
    source("CUT", "原版资料片 PC 双线过场实录",
           "https://www.youtube.com/watch?v=ryY5Vmfqnqo",
           "GDI 线 Kodiak 坠毁与 CABAL 剧情，Nod 线 From the Ashes 开场。",
           "原版第一个章节与过场回顾", "firsthand"),
    source("EDITOR", "EA 的经典合集公告及原作者编辑器",
           "https://store.steampowered.com/news/posts/?appids=1213210&feed=steam_community_announcements",
           "2024 年 3 月 7 日公告证实可以从本 App 启动 FinalSun，Matthias Wagner 重打包。",
           "可选 Steam 实装内容"),
    source("EDITVIEW", "FinalSun 实际窗口与原版地图制作参考",
           "https://cc-resource-docs.readthedocs.io/builds.pdf#page=18",
           "可见编辑器的地形图块、悬崖、缩略地图及菜单。",
           "证实编辑界面只问摆地貌与观察", "firsthand"),
    source("VISION0", "EA 截图一·岩台和 Nod 侧栏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229880/ss_7ca502dd05b09a0ba5b980068cdc1e126285a4a2.1920x1080.jpg?t=1779987211",
           "暗色地面、红黑建筑和红底侧栏。",
           "对应 App 的官方原版截图，核可见环境与界面"),
    source("VISION2", "EA 截图三·街区和绿晶",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229880/ss_59a72a39e9ad3455abca316a358346079fef3355.1920x1080.jpg?t=1779987211",
           "白灰色像素建筑与绿色泰伯利亚晶体。",
           "对应 App 的官方原版截图，核可见环境与界面"),
    source("VISION3", "EA 截图四·冰壁",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229880/ss_e1cabccda7a98e52d190250dfcd42117d8d126b9.1920x1080.jpg?t=1779987211",
           "淡粉色雪地、冰壁和亮色界面。",
           "对应 App 的官方原版截图，核可见环境与界面"),
    source("VISION4", "EA 截图五·双足机甲",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229880/ss_4d6483ebc020e5ad872f6a3ba00f5cc7fcd88c66.1920x1080.jpg?t=1779987211",
           "棕色地面上的双足机甲模型。",
           "对应 App 的官方原版截图，核可见环境与界面"),
]


GROUPS = [
    ("先开什么", "开新档时如何取舍", [
        ("新战役选边", "重开《泰伯利亚之阳》，你想先跟哪边？",
         [("从 GDI 打起，跟麦克尼尔走", "r"), ("开 Nod 线，看看斯拉维克那边", "w")], "PLAY"),
        ("火风暴入口", "正传刚打到结尾，你想接着玩哪段？",
         [("开《火风暴》，接着看后来的事", "s"), ("回正传，把另一阵营的故事补上", "c")], "FIRE"),
        ("练习机器人", "只空出一小会儿，这次打开游戏玩什么？",
         [("在 Skirmish 里挑一张没试过的图", "w"), ("从单人存档接着看下一段剧情", "s")], "PLAY"),
    ]),
    ("在地图上看哪里", "安排第一眼留意的地图信息", [
        ("岩地暗色", "Nod 的红黑建筑从暗地里露出来，你先看哪？",
         [("沿着画面看看建筑群长什么样", "a"), ("看右上雷达，弄清自己在哪", "navigation_information_review")], "VISION0"),
        ("雪坡与界面", "画面滚到一片浅粉色冰壁，你会先做什么？",
         [("把镜头留在冰壁，多看看这块地形", "a"), ("回到眼前的游戏区域，把任务做下去", "q")], "VISION3"),
        ("街区绿晶", "街区旁有一大片绿晶，你会先把画面移向哪边？",
         [("移进街区，看看那些圆角楼房", "w"), ("留在绿晶边上，看看亮色铺开的样子", "a")], "VISION2"),
    ]),
    ("安排进度", "处理暂停与存档", [
        ("下一段前留档", "一关玩到一半得走，你会怎么留档？",
         [("另存一个，保留之前那一步", "game_recording"), ("覆盖这个档，下回从现在接着玩", "pace_flexible")], "OPTIONS"),
        ("老档有两个", "载入列表里同一关存了两次，你挑哪条？",
         [("挑时间较早的，有些地方想重来", "t"), ("进最新的，接着往下玩", "q")], "PLAY"),
        ("地图进度不满意", "这关玩得不顺，暂停菜单已经开了。你怎么选？",
         [("从头开始，把开场那段再理一遍", "t"), ("关掉菜单，我想把这次的局面接着玩", "p")], "OPTIONS"),
    ]),
    ("回看故事线索", "选择对话与故事信息的时机", [
        ("简报重看", "进游戏后忘了这一关在忙什么，你先怎么办？",
         [("打开任务简报，找回刚才那句话", "navigation_information_review"), ("先看眼前的画面，能想起来再接着玩", "w")], "OPTIONS"),
        ("坠船开场", "《火风暴》里 Kodiak 坠毁那段放完，你想先做什么？",
         [("回想船上发生了什么，再接下一段", "s"), ("先把任务开起来，边玩边串这段", "q")], "CUT"),
        ("初次选 GDI", "刚进 GDI 线还有点分不清人，你怎么跟下去？",
         [("先记住麦克尼尔，跟着他的戏走", "r"), ("先理清索罗门和麦克尼尔谁在指挥", "navigation_information_review")], "CAST"),
    ]),
    ("侧栏的预算", "看懂一项游戏界面后再决定", [
        ("双栏分开", "左列和右列都亮了，你会先翻哪一列？",
         [("先翻左列的建筑，看这关新开了什么", "c"), ("先翻右列，看看这一作的单位造型", "a")], "SIDE"),
        ("物件价格", "看到侧栏里两个想试的图标，你怎么挑？",
         [("悬停看花费，给信用点留一点余量", "management_status_review"), ("先试没用过的那个，看看它在游戏里是什么样", "i")], "SIDE"),
        ("电力和图标", "左边的电力条有变化，你先留意什么？",
         [("先看电力条，认清现在的供需", "management_status_review"), ("扫一遍侧栏，看哪些选择还亮着", "navigation_information_review")], "SIDE"),
    ]),
    ("留住舒服的节奏", "调节声音和画面速度", [
        ("背景音乐和广播", "音乐盖住了游戏音效，你会先调哪个？",
         [("把音乐往下调，想听清游戏播报", "navigation_information_review"), ("把音效再压低点，让配乐留在前面", "a")], "OPTIONS"),
        ("画面滚得快", "鼠标一碰边缘就滚过头，你会怎么处理？",
         [("把滚屏速度调低，方便慢慢看", "pace_flexible"), ("留着这个速度，试到能稳稳停在想看的地方", "t")], "OPTIONS"),
        ("游戏速度", "忙起来顾不上看地图和侧栏，你会怎么做？",
         [("先放慢游戏速度，给自己留点读图时间", "pace_flexible"), ("保持这档速度，下次试试跟上", "t")], "OPTIONS"),
    ]),
    ("摆出一张地貌", "处理虚拟地图的样子", [
        ("FinalSun 新地图", "用 FinalSun 起一张空图，你先做什么？",
         [("先铺一片底色，定下地图色调", "a"), ("先摆高低地，试它在等角画面里的轮廓", "creative_edit_trial")], "EDITVIEW"),
        ("成图前检查", "FinalSun 里摆了几段悬崖，你先看哪？",
         [("先看缩略图，看看边线顺不顺", "navigation_information_review"), ("留在大画面边摆边看，满意了再说", "creative_edit_trial")], "EDITVIEW"),
        ("新手看地图", "不做地图，只在单人 Skirmish 里挑图，你会怎么挑？",
         [("挑现实里没见过的那种科幻地貌", "w"), ("选看着舒服的一张，回来还能继续玩", "h")], "PLAY"),
    ]),
    ("下一步去哪个界面", "接开局与下一章时的偏好", [
        ("初选难度", "头一次开这一边的战役，难度你怎么选？",
         [("挑容易一些的，先把过场顺下来", "s"), ("选高一档，看看这作能不能跟上", "k")], "PLAY"),
        ("Nod 新章开场", "《火风暴》Nod 那段片头放完，你还想接着看什么？",
         [("继续这一条线，等老角色回到画面上", "r"), ("下次开 GDI 线，看看他们在忙什么", "w")], "CUT"),
        ("第一次试随机图", "单人练习打完，还想在地图列表里试点什么？",
         [("挑一张印象里没开过的地图", "c"), ("回到刚玩熟的地图，再把游戏节奏走一遍", "t")], "PLAY"),
    ]),
    ("谁让我记得这段故事", "回顾印象最深的人和世界", [
        ("塔西佗故事", "回想特拉托斯，你最容易记住他哪一面？",
         [("他给被遗忘者找到了落脚处", "r"), ("他那条追查塔西佗来历的线", "s")], "CAST"),
        ("Nod 几个角色", "回想 Nod 那段过场，你记得哪一幕多一点？",
         [("斯拉维克和奥克莎娜几次一起出场", "r"), ("凯恩回到银幕上的那股压迫感", "a")], "CAST"),
        ("电脑登场", "回想《火风暴》里 CABAL 的戏，哪点更抓你？",
         [("电脑变成有自己目的的角色", "r"), ("两边的人遇上它以后，故事转了向", "s")], "FIRE"),
    ]),
    ("画风留下什么", "回想倾向的视觉元素", [
        ("科幻双足机甲", "如果给朋友看一张原版截图，你想选哪张？",
         [("选双足机甲站在荒地上的那张", "a"), ("选能看出等角地图和侧栏怎么配合的一张", "navigation_information_review")], "VISION4"),
        ("冰壁的颜色", "还记得粉白色的冰壁吗？你更喜欢看什么？",
         [("冰面和阴影之间那一层颜色", "a"), ("地图越滚越开时，突然露出的地形", "w")], "VISION3"),
        ("街区的两个角落", "回想绿晶旁那片城区，你最先想起哪块？",
         [("亮绿晶簇贴着路边长", "a"), ("那些普通房子和绿晶挤在同一屏里", "s")], "VISION2"),
    ]),
    ("哪类成就感", "复盘玩进一局的理由", [
        ("侧栏有新东西", "一局打到侧栏出现新建筑，你满足在哪？",
         [("终于能把总想试的建筑放到地图上", "b"), ("看到原先空着的格子一个个亮出来", "g")], "SIDE"),
        ("调完游戏速度", "找到合适的游戏速度以后，什么变化更让你高兴？",
         [("不用赶，可以多看一眼画面", "h"), ("现在忙起来也能跟上手里的节奏", "t")], "OPTIONS"),
        ("自己画的图", "回想做完一张 FinalSun 地图，哪一点会让你留下它？",
         [("它有一眼能认出的地形轮廓", "a"), ("第一次摆得像张地图，想留作练习记录", "game_recording")], "EDITVIEW"),
    ]),
    ("再来一次的理由", "回看哪一段值得再打开", [
        ("只选一边重看", "如果只再看一段正传过场，你选什么？",
         [("选 GDI 一边，回去看看麦克尼尔", "r"), ("选 Nod 一边，回去把故事另一面补上", "s")], "CAST"),
        ("重访火风暴", "如果再开一次《火风暴》，你最想重温什么？",
         [("从 Kodiak 开场，把故事接回正传", "s"), ("回到 Nod 开头，看看斯拉维克怎样再出场", "r")], "CUT"),
        ("菜单回来时", "如果隔了几年再开这款，你最想先找回哪种感觉？",
         [("当年听过的音乐和画面", "h"), ("选一关从头开始，看看还能不能顺手玩下去", "t")], "OPTIONS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TIBERIANSUNFIRESTORMS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TIBERIANSUNFIRESTORM_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="采用 1999 正传与 2000 官方资料片的原版内容；FinalSun 限 EA 明确随 Steam 重发行提供的可选地图编辑器。不混入《泰伯利亚战争》、非官方启动器或模组，也不要求当前联机。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="tiberiansunfirestormsteam", title="命令与征服：泰伯利亚之阳和火风暴", game_ids=["steam-2229880"],
    scope="Steam 2229880 合装的《泰伯利亚之阳》与《火风暴》原版 Windows 单人游戏。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "《火线风暴》为 Steam 简中介绍采用的扩展名，商品名为《火风暴》。只玩过正传的玩家每道都有适用替换。",
        "采用地图美术、原版菜单、虚构剧情与资源读数，选项不涉及现实战术。",
    ],
    modes=[dict(id='default', label="命令与征服：泰伯利亚之阳和火风暴 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
