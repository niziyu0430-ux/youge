"""《轩辕剑贰》Steam 官方 PC 再发行题包，按二代安定村开篇和手册同名章节核对."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'XUANYUANSWORD2_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "《轩辕剑贰》官方 Steam 商店",
           "https://store.steampowered.com/app/1508740/?l=schinese#about_this_game",
           "二代名称和原版日期，Windows，官方支持简体和繁体，水墨、队伍、奇术、炼妖壶，附赠初代。",
           "题库限二代，官方说明在同页附录列出的初代攻略不采用。"),
    source("OTHER", "《轩辕剑外传 枫之舞》独立 Steam 条目",
           "https://store.steampowered.com/app/1508750/?l=schinese",
           "外传独立 App、战国故事和辅子彻。",
           "用来确认版本边界。"),
    source("BEGIN", "官方黄金版手册：二代标题、命名与头像",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1508740/manuals/SWD_GOLD_Manual.pdf?t=1731351157#page=12",
           "二代开新游戏与续玩、默认或自选姓名及绘字、生命体力仙术色条。",
           "手册 PDF 第 12–13 页，轩辕剑贰专章。"),
    source("BOOK", "官方黄金版手册：二代天书",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1508740/manuals/SWD_GOLD_Manual.pdf?t=1731351157#page=14",
           "天书的音乐、音效、五个读档位、存档限地点、独立讯息和游戏速度设置。",
           "手册 PDF 第 14–15 页，二代天书。"),
    source("MENU", "官方黄金版手册：二代奇术、状态与物品",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1508740/manuals/SWD_GOLD_Manual.pdf?t=1731351157#page=15",
           "奇术选角色、说明与炼符，红字当前无法用，状态含升级经验，物品说明与装备，炼妖壶。",
           "手册 PDF 第 15–17 页，不套用外传章节。"),
    source("CAST", "官方黄金版手册：二代队伍",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1508740/manuals/SWD_GOLD_Manual.pdf?t=1731351157#page=19",
           "何然、杨坤硕、江如红、古月圣四人动机和个人关系。",
           "手册 PDF 第 19 页的二代人物。"),
    source("WORLD", "官方黄金版手册：二代道具与地理",
           "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1508740/manuals/SWD_GOLD_Manual.pdf?t=1731351157#page=22",
           "二代地图与安定村、野熊寨、临河镇等地点背景，建木、北山、佛山与其他地点。",
           "手册 PDF 第 22–23 页作为世界地图和地名交叉验证。"),
    source("ROUTE", "玩家 Steam 二代全流程手记",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2813815479&l=schinese",
           "开篇落点与村屋、北山符文、道观、周庄隐者、临河渡口、大禹水道、西南塔宝物、壶中、长春镇、DOMO。",
           "只用二代实际可达地点，逐段与实录交叉；不采用角色战斗教程。", "firsthand"),
    source("VIDEO", "Steam 简体 PC 版完整实录",
           "https://www.bilibili.com/video/BV1wg1xYwEZP/",
           "P1 安定村和野熊寨、P2 临河镇与炼妖壶、P3 水道、P4 建木、P5 周家庄、P6 佛山、P8 壶中、P9 长春镇、P11 DOMO、P12–13 四塔。",
           "具体Steam版实录，按分 P 和流程对照。", "firsthand"),
    source("EDITION", "发行数据与 Steam 版原生 PC 分发佐证",
           "https://steamdb.info/app/1508740/depots/",
           "1508740 Steam 上架时间，Windows 分发与附带 DOSBox 信息。",
           "发行器元数据用于辨识 PC 再发行；剧情与玩法由官方与同版实录核对。", "firsthand"),
]


GROUPS = [
    ("初到一地", "看来到新村镇时从什么问题开始", [
        ("安定村找人", "刚到安定村，客栈老板让你找村长。出门后你怎么走？",
         [("按老板说的先找村长家", "q"), ("在村里绕一圈，多听几个人说说这地方", "w")], "ROUTE"),
        ("临河借船", "临河镇长已经肯借船了。接下来去哪儿？",
         [("直接去渡口看那条船", "q"), ("先逛逛临河镇的房子，再到渡口", "w")], "ROUTE"),
        ("周家庄进门", "到了周家庄，你先找谁打听怪事？",
         [("找庄主，听听他知道什么", "q"), ("看看附近人家，再弄清是哪儿不对", "w")], "VIDEO"),
    ]),
    ("线索出现后", "看玩家怎么处理场景内的文字和可调查物", [
        ("寨中雕印", "救人的事告一段落，你回到野熊寨看见墙上有雕印。接下来呢？",
         [("凑过去查雕印，看看这面墙藏了什么", "p"), ("先把屋里别处也看一眼，再回来碰它", "w")], "ROUTE"),
        ("矿坑石碑", "沁水镇矿坑深处有块石碑。你会怎样读？",
         [("记住提示，再去找北山洞里的对应记号", "p"), ("先把坑里没走过的岔路看了，出去再理线索", "w")], "ROUTE"),
        ("迷雾林消息", "隐者提到迷雾林和指南车。你出门往哪儿？",
         [("去周家庄问指南车", "q"), ("先绕周边原野，认清林子在哪", "w")], "ROUTE"),
    ]),
    ("物品栏", "看玩家在有限的游戏道具里怎么做选择", [
        ("开壶后的第一手", "炼妖壶已经到手，物品栏里有两只活物。你怎么安排？",
         [("先合一组，看看壶里会冒出什么", "b"), ("先留着，看看两只活物各有什么用", "c")], "STORE"),
        ("路上捡到小东西", "从安定村出门不久，物品栏多了件陌生东西。你先做什么？",
         [("打开「说明」，看看写了什么来历", "p"), ("先带着，等遇到有用的地方再看", "c")], "MENU"),
        ("迷雾前的准备", "隐者小屋附近能翻到东西。往周家庄之前，你怎么安排？",
         [("先把屋旁几处都看看，再往前走", "c"), ("先去找庄主问正事，有空再回来", "q")], "ROUTE"),
    ]),
    ("奇术选单", "看玩家面对能查能试的奇术时怎么安排", [
        ("新符咒", "江如红多了一项符咒。你现在想做什么？",
         [("读说明，看看这道符什么时候用得上", "p"), ("先炼成一个放进物品栏，留给同伴试", "b")], "MENU"),
        ("奇术红字", "翻「奇术」时发现想用的招数是红字。你怎么处理？",
         [("留一下，看看是哪些条件没满足", "p"), ("选现在能用的，先把眼下这段走完", "q")], "MENU"),
        ("两个人的清单", "第一次认真打开「奇术」，何然和杨坤硕都在队里。你从哪儿看？",
         [("两个人的列表都比一遍，看看各擅长什么", "y"), ("挑一个顺手的人，先弄懂他最常用的一招", "t")], "MENU"),
    ]),
    ("天书进度", "看如何选存档和调整流程速度", [
        ("安定村外记一档", "走出安定村，到了能存档的原野。你通常怎么留档？",
         [("单独占一格，给村里这段留个起点", "game_recording"), ("沿用上一格，主要用来接着玩", "pace_flexible")], "BOOK"),
        ("五个位置", "天书的五个存档位快满了。你打算留哪种旧档？",
         [("留特别想再看的一段剧情", "s"), ("留还能试不同走法的一段", "i")], "BOOK"),
        ("边走边读", "天书能分开调讯息和游戏速度。你先动哪个？",
         [("让对话显示更合自己读字的节奏", "s"), ("先把走路速度调顺，讯息保持原样", "pace_flexible")], "BOOK"),
    ]),
    ("路上见到的人", "看愿不愿为了途中人物改动当前行程", [
        ("小三子家门", "安定村有个小孩挡在屋前。你会先做什么？",
         [("马上上去问问他怎么了", "r"), ("把村里几个能说话的人都找一遍", "w")], "ROUTE"),
        ("书生在洞口", "从野熊寨深处回来，洞口有个书生。你怎么走？",
         [("停下来听完书生的话", "s"), ("先返回安定村，找小三子家看看", "r")], "ROUTE"),
        ("长春镇找刘平", "长春镇的婆婆在找刘平。你接下来去哪儿？",
         [("折回野外客栈帮她找人", "r"), ("先把镇里的其他人家逛完", "w")], "ROUTE"),
    ]),
    ("进图与绕路", "看会直接跟主线还是留一点给探索", [
        ("出洞见河", "穿出野熊寨密道，已经看得见河边的临河镇。你现在往哪儿？",
         [("径直进镇，看这段故事怎么接", "q"), ("先沿外面的河边走一小段", "w")], "ROUTE"),
        ("道观与建木", "从大禹水道出来，前面是道观和建木。你到道观后怎么安排？",
         [("听完道士的话就去建木看看", "q"), ("在道观附近转一圈，再往树那边走", "w")], "ROUTE"),
        ("武岭城四塔", "武岭城四塔可以换顺序去。你会怎么挑第一座？",
         [("沿城外走一圈，遇到哪座先去哪座", "w"), ("先挑一座想要它的法宝的塔", "c")], "ROUTE"),
    ]),
    ("改玩法", "看玩家愿意在过程里试设定还是维持原样", [
        ("何然改名", "开新档时可以改主要角色的名字。你会怎么选？",
         [("保留何然他们的名字，直接进故事", "s"), ("改个自己顺眼的名字，试试绘字", "i")], "BEGIN"),
        ("宛河边听声", "到临河镇河边，你想用天书听一听声音。怎么选？",
         [("留音乐，再听一会儿这段旋律", "a"), ("暂时关音乐，单听游戏音效", "navigation_information_review")], "BOOK"),
        ("法宝换一件", "刚捡到一件法宝，装备格里已经有一件。你打算怎么弄？",
         [("换上试一段，看有什么变化", "b"), ("先留原来的，把新法宝的说明看清再换", "p")], "MENU"),
    ]),
    ("哪个人留在心里", "回想让玩家在意的同行者及关系", [
        ("开头的小队", "想起安定村那支三人小队，你最记得谁？",
         [("何然遇到新鲜事，总想亲自看看", "w"), ("杨坤硕想继承轩辕剑侠的志向", "r")], "CAST"),
        ("水道遇古月圣", "记得大禹水道那场古月圣入队吗？你当时先被什么抓住？",
         [("旅途里的医生怎会在这里出现", "s"), ("小队终于又多了个人，想看看他的奇术", "y")], "VIDEO"),
        ("江如红离开凤凰塔", "有人提起江如红以前住在凤凰塔。你更想知道哪件事？",
         [("她从前在塔里过的是什么日子", "s"), ("她随队走这一趟，后来怎样看待同伴", "r")], "CAST"),
    ]),
    ("老地图的画面", "回想觉得值得多停片刻的画面或气氛", [
        ("村庄的开头", "刚进安定村，哪一眼再看还是熟悉？",
         [("小孩守在门口，有种真到了村里的感觉", "h"), ("那排水墨房舍，一眼就知道是这作", "a")], "ROUTE"),
        ("水底的石狮", "提起陵羊大泽的山神庙，你记得什么？",
         [("水底竟有一座庙，进门以前那点好奇", "w"), ("有人能跟石狮说上话，故事一下转了弯", "s")], "VIDEO"),
        ("走上建木", "说到这作的建木，你最想重新看哪部分？",
         [("远远认出这棵树，立刻想走过去", "a"), ("进去发现有屋子和楼梯，想看还能通哪儿", "w")], "ROUTE"),
    ]),
    ("有意思的一次发现", "回想玩家记住的是物件、巧合或游戏反馈", [
        ("第一次见炼妖壶", "你第一次知道壶中还有个世界，是哪件事最让你惦记？",
         [("壶里怎么会住着壶中仙", "s"), ("往壶里放不同活物，还会冒出什么", "b")], "STORE"),
        ("新东西的说明", "在二代物品栏找到一件从没见过的东西，什么会让你多停一会？",
         [("说明写了来历，让我想看看它的出处", "s"), ("连图样都画得独特，想留下一件看着", "c")], "MENU"),
        ("找到奇术新用法", "发现符咒不只可直接用，还能炼成物件时，你更在意什么？",
         [("有办法把同一道符留给队友", "y"), ("能试出来自己更喜欢直接用还是先炼", "i")], "MENU"),
    ]),
    ("为什么记得这一路", "回想让这趟游戏与别的同类分开的体验", [
        ("小三子之后", "回想安定村这一段，什么让你记得最久？",
         [("想起小三子家里那个等人回来的小孩", "r"), ("想起野熊寨的事还牵连村里别的麻烦", "s")], "WORLD"),
        ("走进壶里", "回想何然单独走进壶中世界，你会提到哪件事？",
         [("明明跟几个人同行，这段却得自己探路", "w"), ("以前拿来收妖的壶，里面竟然有自己的故事", "s")], "VIDEO"),
        ("游戏里见制作组", "你绕到二代的 DOMO 工作室时，什么最让你乐？",
         [("居然能在像素世界里见到制作组", "w"), ("他们教给主角的奇术，名字一本正经地胡闹", "i")], "ROUTE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'XUANYUANSWORD2S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'XUANYUANSWORD2_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="范围限何然小队从安定村展开的二代本篇，含基本原作设置、主线及可换的支线情境。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="xuanyuansword2steam", title="轩辕剑贰", game_ids=["steam-1508740"],
    scope="Steam 上的《轩辕剑贰》，即 1994 年 DOS PC 原作的 2021 年官方 Windows 再发行。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2021 年官方 Steam 版随包提供 DOSBox 运行原作。另附繁体中文初代，题目按二代独立开篇。",
        "《轩辕剑外传 枫之舞》是不同 Steam App（1508750）；几部经典作可同捆购买。题内版本限二代再发行。",
        "流程参考 Steam 简体版实录、同版一手流程和 Steam 随附手册的二代章节。",
    ],
    modes=[dict(id='default', label="轩辕剑贰 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
