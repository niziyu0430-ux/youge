"""村民集结：村庄保卫战的 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'RVD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "HotPlay Studio 原生简中店铺",
           "https://store.steampowered.com/app/5318000/Rally_Village_Defense/?l=schinese",
           "村长带着村民面对拆迁的喜剧背景、十二普通村民、紫进橙、财神/豪车村富/玉米射手/卡皮武者配方、村庄升级和五十章。",
           "使用单人本体、游戏菜单和背景，省略真实冲突。"),
    source("patch", "正式更新 · 房屋叠加与可旋转格板",
           "https://steamcommunity.com/games/5318000/announcements/detail/1847920302243956",
           "正式更新确认房屋属性叠加、旧屋的新游戏能力，以及点格可转。",
           "操作仅是虚构 UI 的格板概念，不推定角色卡也能转。"),
    source("gold", "官方截图 · 金瓦楼与黄色村地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/b29ea1ec820569fe6cf304fdda749d0dcc2fa6c8/ss_b29ea1ec820569fe6cf304fdda749d0dcc2fa6c8.1920x1080.jpg?t=1795702567",
           "黄色村地、金瓦叠楼、小格盘、屋檐和鼓图标，左上波数。",
           "不使用画面武器或操作。"),
    source("snow", "官方截图 · 雪地红房子",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/075186f656d953726d130c637190cf0c0aed3652/ss_075186f656d953726d130c637190cf0c0aed3652.1920x1080.jpg?t=1795702567",
           "带红窗的村屋、屋檐积雪、多色楼与波次。",
           "代表一种关卡外观，无动态天气保证。"),
    source("field", "官方截图 · 关卡后段的草地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/4fb072bc5439e9dc7e075ba5fd9ad3bd9562a7ef/ss_4fb072bc5439e9dc7e075ba5fd9ad3bd9562a7ef.1920x1080.jpg?t=1795702567",
           "草地小路、左侧金瓦房、底栏图标与 13/15。",
           "只用于关卡进度和色彩。"),
    source("town", "官方截图 · 雪地村关和左侧楼房",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/3c85a4e2738ceff0ab442056c721c5738e94f37b/ss_3c85a4e2738ceff0ab442056c721c5738e94f37b.1920x1080.jpg?t=1795702567",
           "十波进度、绿瓦房、横向画面与彩格。",
           "不假定固定章节名。"),
    source("ability", "官方截图 · 选择能力页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/d063557c03bc996fa85d099d1a3c48abbd94902f/ss_d063557c03bc996fa85d099d1a3c48abbd94902f.1920x1080.jpg?t=1795702567",
           "选择能力从左侧空地弹出，两绿一紫、打铁匠图标、全体游戏数值与颜色说明；右侧有 x2。",
           "只问词条读法、属性适用及播放节奏。"),
    source("prepare", "官方截图 · 村民准备阶段",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/373f6dd373d220164e08ab95c03d5902b3511855/ss_373f6dd373d220164e08ab95c03d5902b3511855.1920x1080.jpg?t=1795702567",
           "层叠房屋、界面底部开战和刷新、准备中的格板与空格。",
           "只采用游戏 UI 与虚拟币。"),
    source("recipes", "官方截图 · 合成图鉴",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/54cb3cff9f841dc6df2286216bebb63b72fcd4b3/ss_54cb3cff9f841dc6df2286216bebb63b72fcd4b3.1920x1080.jpg?t=1795702567",
           "两张 4 级紫卡和 5 级橙卡用加号及等号连接，显示橙卡造型。",
           "非现实材料和配方。"),
    source("details", "官方截图 · 角色详情与页签",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5318000/785726d9b5d309781191f86278a670baea5d0e04/ss_785726d9b5d309781191f86278a670baea5d0e04.1920x1080.jpg?t=1795702567",
           "详情页角色头像、碎片与数值栏；可见猪猪女孩、老中医、沙包小孩和房屋/关卡/角色入口。",
           "只用界面和卡片成长。"),
]


GROUPS = [
    ("回村先看哪", "场景、菜单加一个开头行动。", [
        ("开头村口", "村长刚喊大家集合，你先做什么？",
         [("看看村民里都有谁", "r"), ("从关卡页开始，先玩一轮", "q")], "store details"),
        ("三标签选一个", "房屋、关卡、角色排在下面，你先去？",
         [("进房屋看看哪项能升级", "y"), ("进角色认清这些村民", "r")], "details store"),
        ("村楼和 HUD", "刚进关，左边叠着好几层屋，你先看？",
         [("看看高低屋檐怎么拼一起", "a"), ("先确认左上波数", "f")], "gold prepare"),
    ]),
    ("格板上的位置", "以格板实际功能决定放法，区别合成项目。", [
        ("拐角不合适", "新方格的角朝错了，你会？",
         [("转到能拼进空位的方向", "p"), ("暂时留原格，看看之后还能加什么", "y")], "patch prepare"),
        ("能放一个大角", "只能在空处留下一张大卡或两张小卡，你选？",
         [("试一张占格多的人物卡", "p"), ("把小空位填上，先留住两个人", "b")], "store prepare"),
        ("准备完还有空", "村民摆好了，还有空格，你会？",
         [("现在就开，看这盘能不能用", "t"), ("先整理出下轮想用的位置", "y")], "prepare store"),
    ]),
    ("普通村民的选择", "围绕实际名字和卡面。", [
        ("猪猪女孩", "第一次看到猪猪女孩，你会？",
         [("试试看她的存钱罐反馈", "f"), ("先看看别的村民是什么样", "r")], "store details"),
        ("唢呐小姐", "队伍有空，你对唢呐小姐感兴趣，你接下来？",
         [("把她放进一局试试", "i"), ("先打开角色页看她的详情", "navigation_information_review")], "store details"),
        ("拖拉机大伯", "拖拉机大伯来了，你想？",
         [("先看这位大伯占几格", "p"), ("试试看上场的样子", "i")], "store prepare details"),
    ]),
    ("两张紫卡成橙卡", "明确普通游戏合成规则与独有组合。", [
        ("猪猪女孩两条路", "猪猪女孩的紫卡能合财神，也能合豪车村富，你选？",
         [("试财神，想看看橙卡长什么样", "a"), ("试豪车村富，想解锁没见过的组合", "c")], "store recipes"),
        ("沙包小孩配谁", "沙包小孩和老中医都到紫色了，你会？",
         [("合成卡皮武者试一次", "i"), ("先留两个原来的村民", "r")], "store recipes"),
        ("还没凑够紫卡", "合成图鉴已经能看，手里还没两张紫卡，你？",
         [("先认一组以后想凑的组合", "c"), ("先带现在的普通村民过关", "q")], "recipes store"),
    ]),
    ("能力卡落下时", "用截图明确出现的选择和颜色提示。", [
        ("紫卡和打铁匠", "一紫两绿弹出来，有打铁匠词条，你偏向？",
         [("跟手上的铁匠配套", "b"), ("试紫卡给全体加成", "i")], "ability"),
        ("第一波就出现能力", "第一波出了加成选项，你先看？",
         [("看它是给全队还是单人", "navigation_information_review"), ("优先找手上已经有的村民", "b")], "ability"),
        ("词条颜色写着", "能力框底下列了颜色顺序，你会？",
         [("先按颜色认出几档", "f"), ("把描述逐条读完再选", "navigation_information_review")], "ability"),
    ]),
    ("房子和人先养谁", "真实长期进度相争。", [
        ("一笔资源", "刚够升一项，你先升级什么？",
         [("房屋，想把村子的进度推上去", "y"), ("村民，想接着养常用的人", "g")], "store details"),
        ("旧屋加成叠起来", "看到房屋加成能叠，你会？",
         [("先把房屋的升级安排好", "y"), ("先让角色页里的村民进阶", "g")], "patch details"),
        ("目前的碎片栏", "角色详情里碎片还差一些，你接着？",
         [("攒齐这一位再升级", "c"), ("看别的村民现在有没有能升", "g")], "details store"),
    ]),
    ("看关卡的速度", "屏幕右边倍速和画面可见反馈。", [
        ("到熟悉的雪村", "雪地那关你已经玩过，怎么跑下一遍？",
         [("开二倍，快些看下个阶段", "pace_flexible"), ("留常速，再看看村景", "a")], "snow town ability"),
        ("第一次过十波", "本局顶上快到十波，你先注意？",
         [("看最后一轮到没到", "q"), ("看下面哪几块村民图标在变", "f")], "town"),
        ("鼓在画面底下", "第一次注意到画面下的大鼓，你会？",
         [("多看一眼这个图标的样子", "a"), ("先弄清上面这轮还剩几波", "q")], "gold snow"),
    ]),
    ("下一章或回屋", "早期可答的重选与熟悉进度。", [
        ("刷新或开战", "要开这轮，下面还有刷新按钮，你会？",
         [("试一次刷新，看看出谁", "i"), ("先用当前牌开始", "t")], "prepare"),
        ("这章没过去", "这章没过去，还有一些资源，你想？",
         [("回房屋界面补一次升级", "y"), ("用原来的阵容再跑一次", "t")], "store details"),
        ("闲下来两分钟", "打完一轮还能做一件事，你会？",
         [("先翻一眼合成图鉴", "c"), ("把现在角色的详情看齐", "management_status_review")], "recipes details"),
    ]),
    ("房屋的画面回想", "保留不同实际场景。", [
        ("金色屋檐一层层", "回想左边那座金瓦楼，你喜欢？",
         [("颜色一层一层叠起来的样子", "a"), ("它让我一眼看清自己在保护什么", "r")], "gold"),
        ("红窗带雪", "雪地的房子给你什么印象？",
         [("红窗和白色屋檐搭得到一起", "a"), ("和原先的黄地关卡差很多", "w")], "snow gold"),
        ("画面下鼓和红瓦", "红瓦下面放了面小鼓，你记得？",
         [("这一排图案很有过节的感觉", "a"), ("能很快从别的图标里认出它", "f")], "gold field"),
    ]),
    ("合成的乐趣", "辨识对收集、造型或筹划的动机。", [
        ("等式两边", "看合成图鉴上两个紫变一个橙，最喜欢？",
         [("把本来猜不到的两个人凑一起", "i"), ("记下要哪些人，一步一步收齐", "c")], "recipes store"),
        ("财神刚出现", "合出财神那时你先记得？",
         [("橙卡的新衣服和脸", "a"), ("本来一直等的那条配方亮了", "f")], "recipes store"),
        ("普通卡比合成卡", "才开始时哪一种卡更吸引你？",
         [("猪猪女孩这种村里的普通人", "r"), ("橙卡画得夸张，想一张张看看", "c")], "store details recipes"),
    ]),
    ("村口的故事", "根据村民、房屋和美术所触发的兴趣。", [
        ("为什么帮村长", "知道村长叫全村集合时，你最记得？",
         [("平常这些人从没凑过一队", "o"), ("想看看平常的村子会怎么办", "s")], "store"),
        ("卡通村民上场", "唢呐小姐和打铁匠都在一个名单，哪里好玩？",
         [("两种村民的造型差别挺大", "a"), ("生活里的两种身份放到一局很有意思", "i")], "store details"),
        ("给村里的房子升级", "房屋升上去以后，什么让你满意？",
         [("村子和角色一起长进", "y"), ("每次做一件小事都有进展", "g")], "patch store"),
    ]),
    ("再开一次的原因", "用尚未体验或完成的目标区别动机。", [
        ("手边留有配方", "下一次回来，你更想干什么？",
         [("合出上次没凑到的橙卡", "c"), ("去看下一章还长什么样", "w")], "recipes store"),
        ("关卡数字往前去", "看到还剩几个章节，你继续是为了？",
         [("想把手边那一章做完", "q"), ("想试另一批村民在同一关", "i")], "store prepare"),
        ("又有新地块", "再玩一轮时你在意的是？",
         [("想把格子排成没试过的形状", "p"), ("想再看看这个村子的房屋和人物", "a")], "patch store gold"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RVDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'RVD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读虚构乡间人物、美术、合成图鉴、背包方格、房屋和关卡反馈偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="rallyvillagedefensesteam", title="村民集结：村庄保卫战", game_ids=["steam-5318000"],
    scope="HotPlay Studio 的 2026 年 Steam Windows 原生单人本体《村民集结：村庄保卫战 / Rally: Village Defense》。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "格板旋转和房屋属性叠加取自正式更新。用普通村民和首轮场景给尚未体验橙色合成的玩家替换。",
        "游戏里的角色卡、职业和房屋是虚构系统；不提供现实拆迁、伤害、武器或冲突做法。",
    ],
    modes=[dict(id='default', label="村民集结：村庄保卫战 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
