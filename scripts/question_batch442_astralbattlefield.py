"""星界战场 Steam Windows 正式版逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ASTRALBATTLEFIELD_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "Bitca Steam 正式版商店与简中资料",
           "https://store.steampowered.com/app/1098500/",
           "正式 Windows 与简中、单人及本地同屏对战；8×4 科幻棋盘、随机盖格、翻地板得到一点能量、技能消耗能量、七类棋子；以星光投射保护资料基地。",
           "Steam App 1098500 正式桌游"),
    source("BITCA", "Bitca 作者正式发行条目",
           "https://store.steampowered.com/developer/Bitca?l=schinese",
           "2025 年 3 月正式发行，官方用名 Astral Battlefield / 星界战场，规则来自象棋暗棋。",
           "开发者在 Steam 的同 App 列表"),
    source("BOARD", "Bitca 正式商店像素棋盘实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1098500/ss_c6bf1e2660c3a947c8b6fbaae09a39115e51ff38.1920x1080.jpg?t=1741696036",
           "红蓝 1P/2P、中心上方能量数字、覆盖地板、浅色空地板与角标数值，红蓝护目镜和盾牌造型。",
           "正式 Steam 发行实机画面"),
    source("TRACE", "Bitca 正式商店选格连线实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1098500/ss_9bda82c9d924a5446fa9285758bb4c33de63ac16.1920x1080.jpg?t=1741696036",
           "棋盘荧光连线、起末不同颜色框、右下当前行动方、左上菜单，当局能量栏和多样像素外观。",
           "正式 Steam 本体动作截图"),
    source("FX", "Bitca 正式商店棋子反馈实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1098500/ss_547c9e89435e0eb926fb619979417171188f66a7.1920x1080.jpg?t=1741696036",
           "悬浮棋子的长旗、不同棋子同时出现的电光与黄色数值跳字、部分空地和盖格。",
           "正式 Steam 本体像素反馈截图"),
    source("DEV", "Bitca 作者开发日志第一篇",
           "https://www.zcool.com.cn/article/ZOTcwOTY4.html",
           "中国象棋暗棋改编背景；活动地板下降后像素角色出现，护目镜、旗子及古今混搭。仅用与发行画面交叉核对的特征。",
           "开发期原始记录，只作正式版截图的补充"),
]


GROUPS = [
    ("start", "从本地模式或开局呈现选择", [
        ("localfirst", "和朋友坐一块时，你想怎么开第一盘？",
         [("同屏下，边下边说刚翻到了什么", "o"), ("单人先下熟两轮，熟了再一起玩", "t")], "STEAM"),
        ("freshboard", "8×4 棋盘全盖着。第一次翻，你会挑哪块？",
         [("先揭一块中间的", "p"), ("点边上一块，看看能翻出谁", "w")], "STEAM"),
        ("recognize", "红蓝棋子刚翻出来。你下前最先确认哪个？",
         [("看棋子颜色，认清是哪边的", "navigation_information_review"), ("看棋子样子，认认是哪一种", "a")], "BOARD"),
    ]),
    ("chooseflip", "在不同方向的盖格之间做决定", [
        ("corners", "左边角落还没翻，右边挨着两枚棋子也有盖格。你翻哪边？",
         [("翻角落，看看那片空白是什么", "w"), ("翻棋子旁，顺着已经看清的格子翻", "p")], "STEAM"),
        ("splitboard", "开局左半边已经翻了好几格。轮到你再翻，会翻哪儿？",
         [("先翻左边剩的，看看这里能不能看全", "c"), ("换右边，认识一下另一侧", "w")], "STEAM"),
        ("unexpectedred", "你用蓝方，刚才却翻出一枚红棋。再轮到你时怎么办？",
         [("挑另一张盖格，看看这次还有谁", "w"), ("先看红棋是什么类型，再选棋面动作", "p")], "STEAM"),
    ]),
    ("energypick", "分配翻格积累的虚构技能能量", [
        ("charged", "能量已经够放技能，前方仍有很多盖格。轮到你选什么？",
         [("放一次技能，试试会发生什么", "i"), ("先翻格，再攒一点能量", "g")], "STEAM"),
        ("fewer", "你的能量比对面少，手里也有个能放的技能。你这步怎么选？",
         [("翻一格，把能量差缩小一点", "management_status_review"), ("用掉这一手，试眼前能用的技能", "t")], "STEAM"),
        ("latepool", "棋盘快揭完了，能量还够放一次喜欢的技能。你这回合做什么？",
         [("留到之后才用，先选最后几块之一", "b"), ("先用技能，看看当前棋面会怎么变", "f")], "STEAM"),
    ]),
    ("displayread", "在回合信息、选格反馈和棋子之间切换", [
        ("distinctmarkers", "选中棋子后，起点框和目标框颜色不同。你先看哪边？",
         [("先认清自己到底选中了哪枚", "navigation_information_review"), ("沿着亮线找目标落在哪格", "p")], "TRACE"),
        ("whosup", "人机走完一手后，你先看哪处？",
         [("右下角，看轮到哪一方", "navigation_information_review"), ("棋盘，看最后有哪些棋子的位置变了", "f")], "TRACE"),
        ("energybar", "刚翻开一格，你先注意到什么？",
         [("看顶端能量有没有变化", "management_status_review"), ("看这一格到底出现了谁", "w")], "BOARD"),
    ]),
    ("pieces", "在七类像素棋子里选择怎么熟悉", [
        ("different", "同一边有两种刚认出的棋子，而且都能操作。先试哪枚？",
         [("试没认熟的那枚，看看能力", "i"), ("选知道怎么用的那枚，先走顺这回合", "t")], "STEAM"),
        ("hovership", "翻出坐悬浮座、插着旗的那枚棋子。你会先做什么？",
         [("停一下，认这枚棋子的造型", "a"), ("继续看它能和哪几个格子互动", "p")], "FX"),
        ("helmets", "两边都翻出了一个戴护目镜的棋子。你先比什么？",
         [("比红蓝配色怎么区分", "a"), ("比它们旁边各处有哪些格子露出来", "p")], "BOARD"),
    ]),
    ("order", "选择在翻地板和已知棋面中先看什么", [
        ("mixedtiles", "棋边一块是空的，挨着它还有盖格。轮到你先看哪块？",
         [("看明格，核一下自己能走的范围", "p"), ("去揭盖格，看看空地旁边藏着谁", "w")], "BOARD"),
        ("thirdempty", "连着翻到几块空地。再到你时，你怎么走下一步？",
         [("沿刚才的方向再翻一块", "c"), ("停下来用一次已经能选的棋子", "t")], "STEAM"),
        ("shiftdown", "剩下的盖格只在边缘。还要再翻吗？",
         [("把边缘剩的情况也看一眼", "w"), ("用已经翻开的棋子走一手", "q")], "BOARD"),
    ]),
    ("effects", "用正式版界面读棋而不是依赖未核功能", [
        ("numbersnear", "棋子一抬手，好几格跳出了黄色数字。你先看什么？",
         [("对着格子看，每枚棋子变了多少", "f"), ("看亮线，认清刚才是哪枚棋子在动", "p")], "FX"),
        ("menuorplay", "第一次下到棋面颜色有点乱，左上有菜单。你怎么做？",
         [("点开看看，缓一缓再判断", "pace_flexible"), ("留在棋盘上，先认红蓝两边的标记", "navigation_information_review")], "TRACE"),
        ("litwide", "一条亮线跨了好几格。亮光过去后，你最想确认什么？",
         [("看连线两端是哪两枚棋子", "p"), ("看受影响的格子最后亮成了什么样", "f")], "TRACE"),
    ]),
    ("reopen", "给下一盘挑一个与上一盘不同的体验", [
        ("againai", "刚结束单人局，还有一盘的时间。你怎么开？",
         [("再下单人，练刚才没用熟的棋子", "t"), ("身边有人就同屏来一局", "o")], "STEAM"),
        ("moretypes", "已经在一盘见过好几种棋子。下一盘有机会，你最想玩哪枚？",
         [("先认刚才没看过的一个像素角色", "c"), ("先试玩过的角色换了位置有什么变化", "i")], "STEAM"),
        ("sameenergy", "开局双方能量看起来差不多。你先决定什么？",
         [("先翻一张，接着看能量怎么变", "management_status_review"), ("先盯自己的第一枚棋，看之后能怎么玩", "p")], "STEAM"),
    ]),
    ("memoryart", "回想像素桌游给自己留下的画面", [
        ("redshield", "想起一盘中的红蓝棋子，你最有印象是哪一点？",
         [("两边同一种棋也有不同配色", "a"), ("哪枚棋一眼就容易认出来", "p")], "BOARD"),
        ("pixelmarkers", "回想棋子带旗的造型，你先想起什么？",
         [("旗子和悬浮座撞在一起的样子", "a"), ("它在某一盘从盖格里现身的位置", "w")], "FX"),
        ("unfoldmemory", "回想第一块地板翻开，哪个细节最有意思？",
         [("像素棋子升上来的那一下", "a"), ("原来那格的棋子跟自己猜的不一样", "f")], "DEV"),
    ]),
    ("memoryenergy", "回想能量和技能带来的变化", [
        ("countermemory", "顶端能量加了一点的时候，什么让你更想接着下？",
         [("喜欢看点数慢慢攒起来", "g"), ("期待再翻出另一种棋子", "c")], "STEAM"),
        ("spendmemory", "第一次成功用了消耗能量的技能，你更记得什么？",
         [("知道翻几回合攒下来的点用在哪", "b"), ("棋盘一下出现了新动静", "f")], "STEAM"),
        ("lowbank", "想起一次能量不太够的棋局，你最记得哪类回合？",
         [("多翻一格终于攒到手", "g"), ("已经能用的棋子一样能继续玩", "i")], "STEAM"),
    ]),
    ("memorylore", "回想棋盘的现实之外和同屏场景", [
        ("projection", "回想星光投射的设定，你对哪一点更有印象？",
         [("地球上的人被投到同一块棋盘上", "s"), ("两边最后都变成了颜色鲜明的像素棋子", "a")], "STEAM"),
        ("archive", "故事说太空基地存着人类文明的资料。你想到什么？",
         [("想知道这些资料为什么要放在那里", "s"), ("想知道基地周围还有什么棋面可能", "w")], "STEAM"),
        ("deskstory", "回想跟人同屏或自己跟电脑下的一盘，什么更值得再体验？",
         [("看另一方这次会从哪格开局", "p"), ("看对面下一步时自己会不会猜中", "f")], "STEAM"),
    ]),
    ("memorymatch", "回想随机棋面变化为什么有意思", [
        ("blankafter", "把一格翻开却什么都没有。回想这个瞬间，什么更有意思？",
         [("地板真开了还是块空格", "a"), ("下一次又会翻出什么", "w")], "STEAM"),
        ("seventypes", "七种棋下过几种后，什么最有成就感？",
         [("从外形就能认出手里的几个", "c"), ("不用多想就知道常用棋可以怎么操作", "t")], "STEAM"),
        ("lastopen", "回想有一盘盖格基本翻光，你最满意哪点？",
         [("能看清局面从陌生变成熟悉", "p"), ("开头翻的位置，每次都能换成别的", "i")], "BITCA"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ASTRALBATTLEFIELDS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ASTRALBATTLEFIELD_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只按 Steam App 1098500 正式版。开发者浏览器原型只用以印证与发行版共有的规则，不引用独有按钮或测试功能。题包支持只玩过单人的玩家。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="astralbattlefieldsteam", title="Astral Battlefield / 星界战场", game_ids=["steam-1098500"],
    scope="Bitca 原生 Windows 正式版中的 8×4 桌游盘面、翻地板、能量、像素棋子和单人或本地双人体验。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "棋面含未翻、空地板和已出现棋子。行动题围绕各个已经允许的棋面选项，不把一种表面效果当作所有棋子的通用效果。",
        "红蓝颜色、能量数字、格角数字及菜单位置采用发行截图，不假定有回放、排行榜或技能预览按钮。",
    ],
    modes=[dict(id='default', label="Astral Battlefield / 星界战场 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
