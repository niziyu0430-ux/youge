from question_authoring import SIGNALS, pack


PREFIX = "ETRAILS"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("CN", "Steam 简中正式商品", "https://store.steampowered.com/app/2659020/_/?l=schinese", "official_store", "正式名称、Windows 10/11、单人、支持语言、鼠标转向、自动骑行和场景。", "商店中文由发行商提供，客户端只列英语。"),
    reference("STORE", "Steam 英文正式商品与实机视频", "https://store.steampowered.com/app/2659020/Eternal_Trails/?l=english", "official_store", "第一人称、400×300 缩放全屏、自动骑行、每趟新地形、雪原、沙丘、峡谷及山地。", "早期商店文和后期更新有分辨率差异，题面以当前更新实装为准，不用相互矛盾的音效文案。"),
    reference("BUILD", "Steam Windows public depot", "https://steamdb.info/depot/2659021/apps/", "community_reference", "64 位 Windows 本体 16911934，公开更新时点。", "SteamDB 转录分发索引，非玩法指南。"),
    reference("HORSE", "Grow Now! 2024-03-27 更新", "https://steamcommunity.com/app/2659020/allnews/#:~:text=Eternal%20Trails%3A%20Ride%20into%20New%20Horizons", "official_documentation", "两匹外形不同的马可选，加入 Canyon Country 起点。", "不推定不同马有属性、马种名、装备或速度。"),
    reference("WALK", "Grow Now! 2024-12-02 正式更新", "https://steamcommunity.com/app/2659020/allnews/#:~:text=Dismount%20and%20Explore", "official_documentation", "下马步行、新教程、自由视角、高清贴图、动态阴影和重制马匹动画。", "不推定可以在天黑后快速切换白天或有独立拍照模式。"),
    reference("LOCK", "Grow Now! 1.1.0 更新", "https://steamcommunity.com/app/2659020/allnews/#:~:text=Patch%201.1.0", "official_documentation", "可以固定当前观察角度、解锁后自由转视野，教程有说明。", "锁定指视角，不把马匹移动或时间冻结。"),
    reference("DEV", "开发者介绍 2024-12 更新的实际操作", "https://www.reddit.com/r/GamesWithHorses/comments/1h5l82y/eternal_trails_massive_update_hd_graphics_better/", "official_documentation", "开发者实机说明步行、自动寻路、下马前后镜头和昼夜。", "只引用发帖开发者说明，不用其他用户请求。"),
    reference("PLAY", "Alice Ruppert 的 Windows 首发实玩记录", "https://www.themanequest.com/blog/2024/2/24/new-horse-game-eternal-trails-a-hands-off-horseback-exploration-game", "firsthand_gameplay", "初始小窗、副屏自动骑行、左右转向、火把、山地草地、飞鸟、沙漠和昼夜变化。", "早期版本第一手，火把只作可换的经历，不将旧图形当作现版选项。"),
]


SLOTS = [
    ("怎么摆骑行窗口", "比较把游戏当桌面风景和专注观看。各玩法都可在开场用到。", [
        ("《永恒的小径》开成了巴掌大的窗口。今天你怎么放这趟骑行？", "STORE PLAY",
         [("留在桌面角落，做事间隙看一眼", "h"), ("把窗口放大，看清草地和远山", "a")]),
        ("写东西时，旁边小窗正过雪原。你想怎么接着玩？", "STORE PLAY",
         [("让马自己走，等写完回来看新景色", "h"), ("停一会儿，把小窗拉大专门看这段", "a")]),
        ("刚读完新骑行的教程，还有几分钟可以玩。你怎么开始？", "LOCK WALK STORE",
         [("把它留在小窗，先看马怎么自己走", "h"), ("放大画面，把刚学的自由视角试一遍", "t")]),
    ]),
    ("选这趟的开头", "通过对坐骑外观、起点和新旅程的选择区分熟悉感与探索欲。", [
        ("选马页有两匹外形不同的马。再开一趟时，你先挑哪匹？", "HORSE",
         [("还是上次那匹，认得出它的样子", "r"), ("骑另一匹，看看跑起来像什么样", "i")]),
        ("开新一趟时看到 Canyon Country 峡谷起点。你会选它吗？", "HORSE STORE",
         [("从峡谷出发，开场就想看看岩壁", "w"), ("从平常的起点上马，保留熟悉的开头", "h")]),
        ("第一次看见游戏会自己带路，你想怎么度过开场那段？", "CN PLAY",
         [("手先放开，看看这匹马会往哪走", "h"), ("用鼠标试两次转向，熟悉它怎么响应", "t")]),
    ]),
    ("马自己走还是你来选", "观察什么景物会让玩家偏离马所挑的线路。", [
        ("马正往草地上跑，侧面看得见林子。你想往哪边走？", "STORE",
         [("用鼠标把马转向林边", "w"), ("跟着马继续穿过开阔草地", "h")]),
        ("小窗里出现一条山脊，马却还沿低处走。你会怎么做？", "STORE DEV",
         [("改个方向，看看能不能到更高处", "w"), ("看它自己挑怎么过这段起伏", "f")]),
        ("沙丘之间已经走了一阵，前面还看不出会通向哪儿。你怎么办？", "STORE PLAY",
         [("主动把马掉头，换一面沙坡看看", "i"), ("沿原来的方向等地貌自然变过去", "h")]),
    ]),
    ("镜头往哪边看", "比较锁住取景、观察变化和读懂骑行方向。", [
        ("骑到峡谷边，夕阳在侧面。视角已经转过去，你接下来怎么做？", "LOCK WALK STORE",
         [("锁住这个朝向，留着侧面的夕阳", "a"), ("保持自由视角，继续四处看", "w")]),
        ("镜头锁着看远山，马已经拐了个弯。你想先看哪里？", "LOCK WALK",
         [("解锁，转回马接下来的方向", "q"), ("暂时留着当前角度，继续看远山", "a")]),
        ("马穿过一块草地，侧边突然飞起几只鸟。你会看哪里？", "PLAY STORE",
         [("转过视角看鸟群飞去哪", "w"), ("留着面向前方的画面，看马接着走", "h")]),
    ]),
    ("贴地看还是继续骑", "用步行、骑乘及观察距离来体现游玩节奏。", [
        ("到了峡谷里，近处岩石的纹理刚好看得清。你会下马吗？", "WALK STORE",
         [("下马，把附近岩石看个仔细", "p"), ("继续骑，去看峡谷接下来怎么变", "w")]),
        ("刚上小坡，地平线一下子打开了。你打算怎么留在这一段？", "WALK DEV STORE",
         [("下马沿坡上走一小段", "t"), ("留在马背上，看远处地貌接着展开", "h")]),
        ("马从厚厚的雪地旁经过。你想靠近一点，还是隔着草地看？", "STORE CN",
         [("自己转向雪地那边，近看颜色怎么交界", "w"), ("继续让马走，远看两种地貌接在一起", "a")]),
    ]),
    ("昼夜带来的选择", "比较留在暮色、看照明效果和试自己喜欢的画面。", [
        ("天暗下来，游戏里的火把还没开。你会怎么过这一段夜路？", "PLAY",
         [("打开游戏里的火把，看身边的小路", "t"), ("留着原来的暗色，看远处轮廓", "a")]),
        ("骑着骑着天快黑了，你只有几分钟。你把目光放在哪儿？", "PLAY STORE",
         [("守着画面，看最后一线天光淡下去", "a"), ("让马在小窗自己走，等亮了再看", "h")]),
        ("夕阳落在远山一侧，你能自己转向，也能只动视角。你先做哪个？", "STORE WALK PLAY",
         [("让马往山脚拐，看沿途光线怎么变", "w"), ("照旧往前走，只把视线转向夕阳", "a")]),
    ]),
    ("更愿意盯着什么", "把同一段骑行拆成不同关注点：动态、画幅和阴影。", [
        ("高清更新后，马身和地面都投了影子。你想找个角度看哪样？", "WALK DEV",
         [("看马和骑手的影子怎么随它跑", "f"), ("看地面起伏怎样切开阴影", "a")]),
        ("这回想仔细看马的动作。你会怎么给画面留地方？", "WALK HORSE STORE",
         [("放大窗口，看马跑动时的细节", "a"), ("仍用小窗，看看整趟骑行的节奏", "h")]),
        ("小窗里远山刚露出来，你正好有空把游戏拉大。你会先做什么？", "STORE PLAY",
         [("现在放大窗口，让远山占满画面", "a"), ("保持小窗，等马带你走近了再看", "h")]),
    ]),
    ("让现在继续还是重新出发", "在不同手段间区分愿意等、愿意重新起步和主动尝试。", [
        ("马刚跑进一片陌生地貌，你却已经打算关游戏。现在关吗？", "STORE PLAY",
         [("再等一小会儿，看这片新地方", "w"), ("就停在这一眼，下次让游戏生成新路", "h")]),
        ("已经闲骑了一会儿，想看看新路线。你还要沿这趟往前吗？", "STORE PLAY",
         [("继续走，等未知景色自己出现", "h"), ("另开一趟，看看这次生成什么地形", "i")]),
        ("教程刚讲完怎么锁镜头。回到骑行后，你先做什么？", "LOCK WALK STORE",
         [("拿眼前那道地平线试锁一次镜头", "t"), ("先像以前那样放着，让马带着走", "h")]),
    ]),
    ("记住的地貌和动静", "按实玩可见的景象回忆，选更有吸引力的另一层。", [
        ("回想马从草地跑向远山那段，什么画面还留在你脑子里？", "STORE PLAY",
         [("草地越跑越近，山却一直在远处", "a"), ("绕过山脚前不知道会看见什么", "w")]),
        ("玩过沙漠段的人，有时只看几眼就转去做别的。你最记得哪一刻？", "PLAY STORE",
         [("沙丘一层层错开的线条", "a"), ("隔一会儿回头，风景已经换了", "f")]),
        ("你在草地遇见过鸟群飞起的话，最先想起的是什么？", "PLAY",
         [("鸟群就在马前面扬起来的动静", "f"), ("那之前小窗里的草地一直很安静", "h")]),
    ]),
    ("和马一起的感觉", "分辨喜欢相伴、动作观感和自己接手方向。", [
        ("小窗里的马会自己绕过一些起伏。回想起来，你喜欢的是哪一段感受？", "DEV PLAY",
         [("不用管它，它也能陪我走一路", "h"), ("看它接下来会往哪里拐", "f")]),
        ("回想选过两匹马之后，哪件事更容易让你记住一趟？", "HORSE WALK STORE",
         [("开场挑了哪匹，跑起来是什么样", "r"), ("它最后带我看到了哪片地貌", "w")]),
        ("以前用鼠标接过方向，后来又交还给马。哪一刻更对你的胃口？", "STORE PLAY",
         [("是我拐的弯，后边正好有新景色", "w"), ("松开鼠标，又能慢慢看它自己跑", "h")]),
    ]),
    ("一天里的位置", "回忆小窗、全屏以及昼夜起伏如何改变游玩方式。", [
        ("回想把《永恒的小径》放在任务旁边时，什么最让你想再开它？", "STORE PLAY",
         [("忙完抬眼，就看到和刚才不同的自然景色", "f"), ("整段都不必去管，它安静地陪着", "h")]),
        ("第一次把骑行从小窗拉大，哪种感觉更像你想留下的体验？", "STORE WALK",
         [("大画面里能看清颜色和地形细节", "a"), ("小窗陪我做事，想看时才看一会儿", "h")]),
        ("想起一段傍晚的自动骑行，你记得的是哪种变化？", "STORE PLAY",
         [("远山换了颜色，一直看到天黑", "a"), ("过阵子想起来时，马已经到了另一片景色", "w")]),
    ]),
    ("最想再试的一件事", "用具体游戏玩法结束，不把一次游玩归结为非此即彼。", [
        ("如果下次骑进峡谷，最想重来的是哪种看法？", "WALK LOCK STORE",
         [("下马近看岩壁或地上的影子", "p"), ("留在马上，转个角度看整个峡谷", "a")]),
        ("记得游戏每次会生成新地形。再玩一趟，你想保留哪种感觉？", "STORE PLAY",
         [("让马继续领路，看看它把我带到哪儿", "h"), ("自己挑方向，拐进之前没留意的地貌", "w")]),
        ("在这一趟没有终点的骑行里，你愿意再等什么？", "STORE PLAY",
         [("等远处天色一点点变了", "a"), ("等山后冒出一块没见过的地方", "w")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "这些题反映玩家喜欢怎样看风景和安排游玩时间，和现实骑乘能力无关。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.eternal-trails", "永恒的小径", ["steam-2659020"],
    "Grow Now! 发行的 Steam App 2659020，Windows 正式单人游戏。覆盖基础骑乘与 2025 年 1 月正式 1.1.0 的已发布更新。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2024-02-15 发售，当前 Windows public build 16911934（2025-01-05）。正式本体与 Demo App 2793780 分开。",
           "Steam 官方简中商品名为《永恒的小径》，游戏界面只列英语。该条目在原正式库，核证时 Steam 商店仅有 4 篇购入者评测。",
           "锁镜头、选马、下马仅用于有相应体验的题目；同题位有基础骑行或观看场景。题面不假定音效、速度编辑、任务、收藏或可跳过地貌。",),
)]
