"""破壳行动 CRACK 的 Steam Windows 本体题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CRCK_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Rafoli 的 Steam 简中正式店铺",
           "https://store.steampowered.com/app/4312190/CRACK/?l=schinese",
           "单人或最多四人合作、巨蛋、壳和声音、实验室房间、工具升级和剧情悬念。",
           "2026 年正式 Windows 本体，排除捆绑作品。"),
    source("ach", "Steam 官方成就 · 固定本体行为",
           "https://steamcommunity.com/achievements/4312190",
           "First Crack 外壳首次破裂、Automation 启动工人机器人、十次排班、收集外套颜色与其余已实装目标。",
           "仅用报告里明确的安全题材，不采用玩笑事故成就或赌博。"),
    source("two", "CRACK 2.0 正式加入增量模式",
           "https://steamcommunity.com/games/4312190/announcements/detail/1849827110443109",
           "新实验室、升级、逐渐长大的蛋、工人机器人与自动化、完成工作报告。",
           "与故事模式分开；只问已实际体验的可见虚构数据。"),
    source("report", "增量测试结束 · 正式版变化",
           "https://steamcommunity.com/games/4312190/announcements/detail/1849827110429567",
           "工作报告有多项统计，可在暂停界面重新打开，蛋分进度节点。",
           "引用正式增量模式的公告，只看自己的报告或进度。"),
    source("pocket", "首发回顾 · 已交付的模式",
           "https://steamcommunity.com/games/4312190/announcements/detail/1847920302249743",
           "官方确认 Chill Mode、Offline Mode、公开房间及 Pocket 首周加入。",
           "不承诺玩家匹配、不把测试或首发旧版当默认。"),
    source("shelves", "v1.1.29 物件和场景说明",
           "https://steamcommunity.com/games/4312190/announcements/detail/1847920302250216",
           "确认工位电脑、推车、物品栏与街机在故事版的存在。",
           "不问真实设备和操作流程。"),
    source("lobby", "官方图 · 初见大厅中的巨蛋",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/3bcfacdd8585e15df887b0f4d9afdd1c29ec8496/ss_3bcfacdd8585e15df887b0f4d9afdd1c29ec8496.1920x1080.jpg?t=1795457164",
           "站在入口能看到白色巨蛋、墙上时间显示、身穿外套的同事与门框。",
           "只问能看到的项目和站位带来的画面。"),
    source("work", "官方图 · 贴着蛋壳的工单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/e6cc655bac4741c0a8630752c7ffafc589416296/ss_e6cc655bac4741c0a8630752c7ffafc589416296.1920x1080.jpg?t=1795457164",
           "右下工具状态、左上 Work Order 和任务进度格，蛋壳局部有明显浅深纹理。",
           "不使用工具方法、操作键或识别自然蛋。"),
    source("ring", "官方图 · 巨蛋周围的环线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/2a8fd0be2b9b2a7fb5484f8bf671f79cf001dd7b/ss_2a8fd0be2b9b2a7fb5484f8bf671f79cf001dd7b.1920x1080.jpg?t=1795457164",
           "蛋底座、几名同伴、绿色地线与绕蛋走廊。",
           "合作题可换单人核心题。"),
    source("rooms", "官方图 · Hatch 员工走廊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/649afe61ce71575145f107604eea88f7a0ec5585/ss_649afe61ce71575145f107604eea88f7a0ec5585.1920x1080.jpg?t=1795457164",
           "绿框、黄白墙、门牌、圆形 Hatch 标记和置物箱。",
           "只按画面确认房间公共空间。"),
    source("green", "官方图 · 泛绿的员工走廊",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/54db64f0575351164c534611312584705f6690c1/ss_54db64f0575351164c534611312584705f6690c1.1920x1080.jpg?t=1795457164",
           "绿色光雾、前方员工区门牌及戴护镜的角色。",
           "只问画面与指示，不解释光雾的来源。"),
    source("height", "官方图 · 从高处框架看巨蛋",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/8898ef91b5c30b94b83aa81a13b6604e576456c5/ss_8898ef91b5c30b94b83aa81a13b6604e576456c5.1920x1080.jpg?t=1795457164",
           "蛋壳、竖向框架、左上另一份碎片工单和地面环形线。",
           "只看游戏物体及大小，无真实结构操作。"),
    source("quarters", "官方图 · 员工宿舍",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4312190/8e1a66848e28d85f007a608829c21c63f128c14f/ss_8e1a66848e28d85f007a608829c21c63f128c14f.1920x1080.jpg?t=1795457164",
           "Hatch Corp 标志、蓝色床铺、工位键盘和储物架。",
           "只问房间陈设和氛围。"),
]


GROUPS = [
    ("刚进实验室", "单人进入也能回答的真实第一眼和起步。", [
        ("进门看见蛋", "门一开，一眼就看到巨蛋。你先去哪？",
         [("走近些看看蛋壳长什么样", "w"), ("先找这班要做的工单", "q")], "lobby work"),
        ("在脚边绕一圈", "沿巨蛋脚边那条绿线，你会？",
         [("绕过去，看看蛋后面还有什么", "w"), ("先回到自己刚才的工位", "pace_flexible")], "ring store"),
        ("知道任务以后", "游戏一开始只叫你打开它，你会？",
         [("按要求做，先把壳上第一道口打开", "q"), ("先看看实验室有什么线索", "s")], "store ach work"),
    ]),
    ("轮次和进展", "常规工单明确，能选推进或读反馈。", [
        ("左上工单格变化", "工单多亮了一格，你第一件事是？",
         [("确认离这条工单还差多少", "management_status_review"), ("接着做，等攒完再看整张", "q")], "work"),
        ("壳上有了第一道口", "壳刚破出第一道口，你想？",
         [("贴近看看露出了什么", "w"), ("先看第一道口亮没亮成就", "c")], "work ach"),
        ("工单换成碎片", "工单转到碎片这段，你会？",
         [("先看清它这次具体要什么", "navigation_information_review"), ("先去看场上已经有多少碎片", "c")], "height work"),
    ]),
    ("实验室空余时间", "用实际房间、小宇宙和光线选择路线。", [
        ("绿白走廊", "员工走廊排了几道门，你先去哪儿？",
         [("找还没进去过的那扇", "w"), ("先回自己已经认熟的房间", "h")], "rooms store"),
        ("靠床的桌面", "员工宿舍里床和桌都在，你先去哪里？",
         [("去桌边看看屏上写着什么", "navigation_information_review"), ("看看自己的床铺和架子", "h")], "quarters shelves"),
        ("大厅一片绿", "走廊变成一片泛绿时，你会先看？",
         [("看绿光在房间里铺开是什么样", "a"), ("看看前方的房门和指示", "navigation_information_review")], "green"),
    ]),
    ("工作间的资源", "眼前 UI 或工具状态的确认和使用节奏。", [
        ("工具状态下降", "右下工具状态已经短了，你会？",
         [("先弄清剩多少再忙", "management_status_review"), ("先做完手上的一小段", "pace_flexible")], "work"),
        ("打算升级一项", "手里只打算升一件工具，你会？",
         [("先升平常最常用的", "g"), ("试试此前没用过的工具", "i")], "store two"),
        ("插卡的桌面", "宿舍屏幕上有提示，你会？",
         [("先去看屏幕想我做什么", "navigation_information_review"), ("看完房间就回到巨蛋边", "q")], "quarters shelves"),
    ]),
    ("自己做还是交机器", "保持虚构物体、反馈和自身玩法。", [
        ("启动工人机器人", "第一次让工人机器人动起来，你接下来？",
         [("看它会跑去做哪件事", "y"), ("先继续手上的工单", "q")], "ach store"),
        ("2.0 新大厅", "进了增量模式的新实验室，你会？",
         [("先看看自动化能承担哪一块", "y"), ("先把这颗蛋敲到看得出变化", "f")], "two"),
        ("壳那面有了新的纹路", "看到壳上有块颜色不同，你会？",
         [("停一下认它和外壳的纹理区别", "a"), ("照当前工单接着做", "q")], "work height"),
    ]),
    ("这班怎么分", "合作与同槽普通单人选择。", [
        ("上岗有人在身边", "和朋友刚进巨蛋大厅，你们怎么开工？",
         [("约好一人盯工单一人做手上的事", "o"), ("各挑件事直接做，碰头再说", "pace_flexible")], "store lobby"),
        ("下了班再看", "单人做完一段工单，你接下来？",
         [("回员工区看看有什么遗漏", "w"), ("等着接下一段工单", "q")], "work rooms store"),
        ("绕蛋遇见朋友", "在蛋背面碰见队友，你会？",
         [("叫他一起来看刚发现的角落", "o"), ("继续各自负责的那一段", "y")], "store ring"),
    ]),
    ("外观和生活角落", "从固定游戏形象、进入已实装模式做选择。", [
        ("外套颜色", "能换外套了，你想怎么选？",
         [("挑最像自己会穿的颜色", "a"), ("先把还没见过的颜色翻出来", "c")], "ach"),
        ("员工区小桌", "从巨蛋回到宿舍，你会先干什么？",
         [("转去看一下房间里的电脑", "navigation_information_review"), ("先瞧瞧这间屋和大厅差多少", "w")], "quarters shelves"),
        ("慢慢做一班", "看到轻松模式选项，你会？",
         [("进去试一次比较松的节奏", "h"), ("留在熟悉的故事班次", "q")], "pocket store"),
    ]),
    ("回报与结算", "用工作报告或故事模式原生工单做收尾。", [
        ("增量工作报告", "增量一轮结束弹工作报告，你先看？",
         [("先看自己做了多少项", "f"), ("看看有哪些数字下次还能往上推", "k")], "two report"),
        ("暂停里回看报告", "已经看过一次工作报告，你会？",
         [("从暂停里再打开确认刚才数字", "navigation_information_review"), ("继续忙下一段升级", "g")], "report two"),
        ("普通模式的下一班", "故事里这轮工单做完了，接着想什么？",
         [("先看看下一班内容", "q"), ("想起来有扇门还没看过", "w")], "work store"),
    ]),
    ("房间和蛋的记忆", "回忆画面和可见游戏反馈。", [
        ("门一开的大白蛋", "第一次看见巨蛋，哪点最意外？",
         [("一整个大厅竟然只摆这颗蛋", "i"), ("人站旁边就显得特别小", "a")], "lobby ring"),
        ("外壳掉色的层", "壳开始剥开，哪里最想看第二眼？",
         [("两层颜色和质地差得挺多", "a"), ("能一眼知道这次打下了多少", "f")], "work"),
        ("墙上的 Hatch 图案", "说起员工区，你先想起什么？",
         [("到处能见到公司的标志", "a"), ("自己进出过的门和那张床", "h")], "rooms quarters"),
    ]),
    ("听见和看见", "用官方剧情、反馈和故事动机回想。", [
        ("蛋里传来声音", "蛋给出反应时，什么让你继续？",
         [("想听明白声音从哪边冒出来", "f"), ("更想知道它里面究竟是谁", "s")], "store"),
        ("实验室有隐藏房", "发现实验室能开隐藏房，你为什么想找？",
         [("想看看新房间与大厅差多远", "w"), ("想弄清谁把这地方造出来", "s")], "store rooms"),
        ("普通的一句工单", "回头想这份工作，哪里最合你胃口？",
         [("每班都知道眼下要做哪件事", "q"), ("任务讲得像普通工作，现场完全不是", "i")], "work store"),
    ]),
    ("人和机器人", "回忆确有可玩内容时的不同动机。", [
        ("同事的护目镜", "和朋友在大厅做过一班，你最记得？",
         [("朋友一靠近同样戴着蓝护目镜", "a"), ("分着做的时候一直在聊下一步", "o")], "lobby ring store"),
        ("工人机器人做了一段", "看过它动起来后，你喜欢哪点？",
         [("自己有空去看别的角落", "w"), ("安排的事情真的自己跑起来", "y")], "ach two"),
        ("没有队友的一班", "自己玩故事模式时，什么让你觉得自在？",
         [("没人催，可以自己决定先开哪扇门", "h"), ("能专心按顺序完成每项工单", "q")], "store pocket work"),
    ]),
    ("想再上岗", "以实际成就、增量成长或故事下一段回顾。", [
        ("已经做了十班", "如果做了不少班次，你最容易注意？",
         [("十班这个成就可以慢慢凑", "k"), ("想看看巨蛋再少一层以后怎样", "s")], "ach work"),
        ("蛋越来越大", "增量模式换出更大的蛋，哪里有意思？",
         [("又能试一套新的升级顺序", "y"), ("想亲眼看看里面的东西怎么长大", "w")], "two"),
        ("回到开场那颗蛋", "想回去再开一回，通常是为了？",
         [("还想解开它里面的事", "s"), ("一段时间后能看见工单有进展", "f")], "store work"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CRCKS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CRCK_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读围绕虚构巨蛋的探索、工单、合作、自动化、造型和游戏反馈偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="crackrafolisteam", title="破壳行动 (CRACK)", game_ids=["steam-4312190"],
    scope="Rafoli 的 2026 年 Steam Windows《破壳行动 (CRACK)》；默认故事模式，并设有无需联机的可替换情境，部分题兼顾正式 2.0 增量模式。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2.0 增量模式已公开并随本体提供，有独立实验室，故事玩家可用同槽替换。合作题只问已体验过的场景。",
        "只问工单和虚构物品的取舍，不写生物实验、现实设备操作、爆炸物、赌博机制或入侵。",
    ],
    modes=[dict(id='default', label="破壳行动 (CRACK) · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
