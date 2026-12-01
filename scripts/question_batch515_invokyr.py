"""勇敢者之试炼 Invokyr Steam Windows 已发行 EA 题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'INVOKYR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam 官方简中抢先体验本体",
           "https://store.steampowered.com/app/3883570/Invokyr/?l=schinese",
           "2026-10-08 Windows 正式公开 EA，简中界面、单人及最多六人联机，老宅桌游、寻找一次性骰子、特殊骰、老宅不同空间。",
           "单人可答并且未要求在线可用；不使用试玩。"),
    source("START", "Ludogram 官方抢先体验发行说明",
           "https://store.steampowered.com/news/posts/?appgroupname=Helldorado&enddate=1791446680&feed=steam_community_announcements",
           "10 月 8 日发行四类棋盘（老宅、丛林、冰山、沙漠），诅咒像、商店用品与家具、房规及游戏主宰棋盘。",
           "只用原生本体真实玩法，不包含预告。"),
    source("PATCH", "Ludogram 的正式 EA 更新记录",
           "https://steamcommunity.com/app/3883570/allnews/",
           "0.44.9 有字幕选项，0.44.11 有头像状态和房规滚动，0.44.14 有桌面掷数字骰、棋室与熔岩等变体，0.44.15 有墙纸菜单和房间变体，0.44.17 有提示与结束确认。",
           "暂未公开的 12 月 Abyss 排除，不推断每人都解锁。"),
    source("CUSTOM", "官方 0.44.12 公开自定规则",
           "https://steamcommunity.com/app/3883570/allnews/",
           "打过游戏主宰棋盘后，收藏室拉杆开启自定义，可用已解锁棋盘、房规和怪物像。自定义没有局终奖惩，返回之前一轮。",
           "用于过关后的非必答题，不猜奖励或解锁进度。"),
    source("SAVE", "Ludogram 在 Steam 讨论的正式存档说明",
           "https://steamcommunity.com/app/3883570/discussions/0/582810370004198144/",
           "开发者确认完成棋盘后自动保存，可从主菜单加载已有存档，即使合作局也由房主从自己的进度继续。",
           "只问切换或停留偏好，不承诺任意局中间状态会保存。"),
    source("LOOP", "Steam 本体玩家亲历游戏与商店规则记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3816039008",
           "正式 EA 玩家的亲历说明。人物像带回棋局，桌面显示所需数量；移动骰推动棋子，独立一次性特殊骰；商店可看墙纸、升级和背包类道具。",
           "避免统计随机收益、购入价格、怪物行为细节；只取可见的基础 UI。", "firsthand"),
    source("TABLE", "官方实机的旧棋盘盒与合作者",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3883570/e2688f084a311268222ce435f9d6e8ce2aadb95f/ss_e2688f084a311268222ce435f9d6e8ce2aadb95f.1920x1080.jpg?t=1796052312",
           "客厅圆桌上有盒式棋盘、白色路径和要掷的骰子，后有柜子、木墙和伙伴名。",
           "仅作布局和观察，不要求联机。"),
    source("LIGHT", "官方实机手电光与旧瓷砖房间",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3883570/343c53ef3c2d2fc26dbb22ec8ddd893d26f3ffe0/ss_343c53ef3c2d2fc26dbb22ec8ddd893d26f3ffe0.1920x1080.jpg?t=1796052312",
           "第一人称手电、墙上的裂缝、盆栽和架子上的小像。",
           "只用静态可见物件，无配件切换和现实技巧。"),
    source("LIB", "官方实机商店区域的图像",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3883570/3c4b51d5f97f46fc7560ed000a176321c9723635/ss_3c4b51d5f97f46fc7560ed000a176321c9723635.1920x1080.jpg?t=1796052312",
           "第一人称手电照到老宅木色区域、圆门、挂柜和 Shop 牌。",
           "不假定所有玩家有全部物品和价格。"),
    source("CHESS", "官方巨型棋室截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3883570/b28d710fbb4c40688570539f1f087f2c8dd02af3/ss_b28d710fbb4c40688570539f1f087f2c8dd02af3.1920x1080.jpg?t=1796052312",
           "第一人称看巨大棋子和黑白棋盘格。",
           "只作房间画面和游戏取舍，不提供规避技巧。"),
    source("JUNGLE", "官方茂绿老宅走廊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3883570/592ac7c838f7fa4d9034dca951ae88966cc9dd7f/ss_592ac7c838f7fa4d9034dca951ae88966cc9dd7f.1920x1080.jpg?t=1796052312",
           "屋里出现大片枝叶、地上弯道和仍亮的灯。",
           "以丛林风格和可见走廊为准。"),
]


GROUPS = [
    ("开局前先认识棋盘", "在老宅棋桌查看棋路、规则或进流程", [
        ("老盒刚打开", "第一次站在旧棋盘盒前，白线和一颗骰都看见了。你先做什么？",
         [("先把棋子和白色路线认清", "navigation_information_review"), ("直接走这一轮，想看看老宅怎么回应", "q")], "TABLE START LOOP"),
        ("桌边出现新房规", "棋桌上的房规加了一条。你打算怎么接？",
         [("先把那条读完再继续", "navigation_information_review"), ("先玩一轮，等它影响到画面时再留意", "f")], "PATCH START"),
        ("同一桌图重新进来", "上次在老宅棋桌玩过一局。这次开局你先看什么？",
         [("先按习惯看棋子到了哪里", "q"), ("先读这盘和前一盘哪里不一样", "p")], "TABLE LOOP START"),
    ]),
    ("去找这次缺的东西", "在老宅的当前探索和盒边进度中取舍", [
        ("走廊旁有侧门", "回合需要找道具时，刚见到旁边有个房间。你怎么找？",
         [("进侧房，用手电看看里面", "w"), ("先回桌边，确认目前还缺几件", "q")], "LIGHT LOOP PC"),
        ("小像已经拿到", "刚找到能带回棋桌的小像。你先干什么？",
         [("把小像带回棋盘，先接上这步", "q"), ("看清这个房间还有没有另一件东西可收", "c")], "LOOP LIGHT"),
        ("走到灯亮处", "丛林风格的走廊前面还有灯，手上已经找到一件。你怎么走？",
         [("回棋盘先放好手里的这一件", "management_status_review"), ("沿着灯亮处再看看老宅会变成什么样", "w")], "JUNGLE LOOP START"),
    ]),
    ("那颗骰子怎么处理", "一次性虚拟物件的取舍，不计算概率", [
        ("桌面上的数字骰", "数字骰已经能在桌面上用，旁边还有路没看。你会怎么做？",
         [("在桌边掷掉，接上棋盘当前一轮", "q"), ("先放着，去看眼边上的房间", "w")], "PATCH TABLE LOOP"),
        ("拿到一颗特殊骰", "刚找到一颗还没见过的特殊骰。你怎么对待它？",
         [("先留着，记一下它对游戏状态有什么影响", "management_status_review"), ("试用一次，想看看特效会是什么样", "i")], "PC START"),
        ("新骰亮起", "棋桌上有一颗高阶骰带微光，普通骰也在一旁。你怎么选？",
         [("先看清楚发光骰的标记和说明", "navigation_information_review"), ("用眼熟的普通骰，接着玩下去", "q")], "PATCH LOOP TABLE"),
    ]),
    ("结在一次棋盘之后", "用存档与退出提示管理游玩时段", [
        ("一盘刚存下来", "过了一张盘，进度已经存了。你还有一点时间，怎么收尾？",
         [("先退出，留下一张给下次", "pace_flexible"), ("现在就开下一盘，看看变成什么主题", "w")], "SAVE START"),
        ("刚过一段回商店", "完整过了一张盘，商店可以逛了。你先做什么？",
         [("进去看看这一轮还有什么家居能选", "a"), ("不花分数，继续看下一张棋盘内容", "q")], "START SAVE LIB"),
        ("游戏结束弹确认", "结束页按退出后又出现确认。你当时会怎么选？",
         [("确认离开，换个时候再进老宅", "pace_flexible"), ("关掉提示，先把这局的结果看完", "f")], "PATCH"),
    ]),
    ("怎么用手电和对白", "字幕提示、环境与光线之间的虚拟注意选择", [
        ("瓷砖房的灯太暗", "手电刚照到瓷砖墙，旁边有盆栽和小像。你先照哪儿？",
         [("照架子，认清上面是哪一件", "c"), ("照完四周，想先看看房间长什么样", "w")], "LIGHT LOOP"),
        ("游戏主宰突然开口", "棋桌旁游戏主宰刚开始说话，你先做什么？",
         [("先看字幕，弄清这局他在说什么", "s"), ("先看看棋盘上刚出现的变化", "f")], "PC PATCH START"),
        ("想多听一遍语音口气", "主宰声响过一段，自己还没习惯。你怎么设字幕？",
         [("用字幕把角色的话看清楚", "navigation_information_review"), ("维持之前的显示，多留意声调和背景", "a")], "PATCH PC"),
    ]),
    ("游戏分数怎么花", "老宅商店选择实际的虚拟装修、升级和节省分数", [
        ("橱柜旁是商店", "第一次进 Shop 区域，升级和家具都能看看。你去哪边？",
         [("先翻家具和墙纸，想换一下老宅样子", "a"), ("先看升级，留给后面棋局用", "g")], "START LIB LOOP PATCH"),
        ("分数不想花多", "商店分数够拿一样，你怎么选？",
         [("挑件能留着用的虚拟小道具", "b"), ("先不花，继续下一盘看还有哪些东西", "y")], "START LOOP"),
        ("墙纸菜单打开", "如果打开过墙纸选择，候选里有两种你喜欢的。你会怎么定？",
         [("挑和眼下屋里光线最搭的", "a"), ("换个跟上次完全不一样的试试", "i")], "PATCH LOOP LIB"),
    ]),
    ("下一盘走熟悉还是陌生的", "不同关卡主题及自定义偏好", [
        ("老宅里出现新的空间", "见过第一张老宅棋盘，又进到和木屋不一样的新地方。你先做什么？",
         [("绕一眼新场景，认出与之前不同的东西", "w"), ("先看现在这张盘的房规和棋局进度", "q")], "START JUNGLE PATCH"),
        ("自定义里的收藏架", "如果解锁自定义，第一次自己拼盘准备怎么选？",
         [("用熟悉棋盘，单换一条房规", "b"), ("把没配过的场景和小像放在一起", "i")], "CUSTOM"),
        ("终于见到大棋子", "进巨型棋室时，哪处先留心？",
         [("先看看房间的格子和棋子都长什么样", "a"), ("先留意来时游戏给的当前提示", "q")], "CHESS PATCH"),
    ]),
    ("一个人或和朋友玩", "讨论已体验模式与陪伴节奏", [
        ("回来继续一盘", "主菜单有棋盘存档，今天只有你自己。你准备怎么开？",
         [("自己加载存档，接上已经玩到的进度", "q"), ("等有空能约一局，再一起玩新棋盘", "o")], "PC SAVE"),
        ("合作掷前人没到齐", "若这次和朋友玩，棋桌旁还有人没回来。你会怎么做？",
         [("先等人到齐，大家都看到这次变化", "o"), ("去屋里再看一处，等他们回来再走", "w")], "TABLE PC LOOP"),
        ("队友的名字和画像", "又回到棋桌，头像和棋盘都看得见。你先看哪边？",
         [("先对一下头像，看伙伴这会儿的状态", "o"), ("看棋盘现在指向哪一格", "q")], "TABLE PATCH"),
    ]),
    ("第一个房间留什么", "回顾普通老宅、道具与听见的细节", [
        ("第一次开旧棋盘", "回想第一次打开旧棋盘盒，主要记得什么？",
         [("木盒、旧桌子和棋子就摆在面前", "a"), ("想知道游戏主宰为什么叫我们开局", "s")], "PC TABLE"),
        ("暗房里被手电照亮", "想起手电照到那间旧屋，你先记起哪一点？",
         [("墙上裂纹和手电光扫过去的样子", "a"), ("架上发现一件能带回棋盘的东西", "c")], "LIGHT LOOP"),
        ("点点声从哪里来", "回想最早几轮，你喜欢哪种游戏气氛？",
         [("掷骰前听到老宅的怪声", "a"), ("游戏主宰开口以后，像在讲一桩旧事", "s")], "PC START"),
    ]),
    ("掷完一轮的体验", "回看虚构棋盘、进度与新提示", [
        ("掷完回头看", "做过几次掷骰后，哪个变化印象深？",
         [("棋子又向里走了一段，顺利接上", "q"), ("房间和事件突然跟刚才不同了", "w")], "START LOOP TABLE"),
        ("换了规则才发现", "遇到过新房规，你怎么想这件事？",
         [("喜欢弄明白哪条规则让这局变了", "p"), ("喜欢每次进盘都有点没预料到的事", "i")], "START PATCH"),
        ("终于清掉一张盘", "完成一张盘后，哪一点更有满足感？",
         [("第一次知道进度存下来，可以下回接着来", "pace_flexible"), ("想用这轮分数把商店没看完的翻完", "c")], "SAVE START"),
    ]),
    ("房间美术的第一眼", "回顾易识别的棋室、丛林和玩具区", [
        ("木屋颜色突然变了", "记起丛林风格的老宅，你比较喜欢什么？",
         [("木墙之间长出很多叶子和藤", "a"), ("绕过一个角落就发现另一间能看看", "w")], "JUNGLE START"),
        ("巨大棋盘格", "玩过巨型棋室后，更容易记住什么？",
         [("棋子高得像一座小塔，棋盘还在脚下", "a"), ("一眼就知道自己被送到独立的挑战房间", "f")], "CHESS PATCH LOOP"),
        ("老宅棋桌旁的木墙", "只回想最早那间棋桌房，什么最让你记得住？",
         [("柜子、木墙和灯光都有老宅的样子", "a"), ("每次从外面回来，都是这张桌子把棋局接起来", "q")], "TABLE LOOP"),
    ]),
    ("以后还愿意开一盘", "回顾已实装的进度、收集与多人氛围", [
        ("再开一盘的念头", "上次准备关游戏时，哪点让你下次还想开？",
         [("老宅还有没逛到的小房间", "w"), ("想看看自己能不能多清完一张棋盘", "q")], "PC START SAVE"),
        ("架上看见小像", "想起找过那几件小像后，哪一点想继续？",
         [("看看还有哪些以前没见过的造型", "c"), ("把这回找到的带回去，接上往后的棋局", "q")], "LIGHT LOOP"),
        ("一起听骰子落桌", "如果一起玩过，回想围在桌边的那一刻，你更记得什么？",
         [("我们刚好一起听到了这局的新动静", "o"), ("旧木盒、骰声和灯本身就挺有气氛", "a")], "TABLE PC START"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'INVOKYRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'INVOKYR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只问虚构老宅、桌上棋局、道具、氛围和当局选择。没有真实危险处理、投注、概率优化、当前区服或外挂操作。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="invokyrsteam", title="勇敢者之试炼 : Invokyr", game_ids=["steam-3883570"],
    scope="Ludogram 与 Shochiku 发行的 Steam App 3883570，2026-10-08 公开、截至 2026-12-01 的 Windows 简中抢先体验本体。只采用单人已有内容及玩家已经体验的合作情境。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "以首发四个棋盘主题与 0.44.17 前已公开实装为范围。独立试玩和 12 月 3 日才计划发布的 Abyss 深海新盘不入题。",
        "自定义须过游戏主宰板。该功能、多人或后段特殊主题有不同的单人普通首棋盘、道具、字幕、商店或场景替换。",
    ],
    modes=[dict(id='default', label="勇敢者之试炼 : Invokyr · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
