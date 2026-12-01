"""Warhammer 40,000: Dawn of War Anniversary Edition Classic, Steam original and expanded entitlement."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DOWANN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Relic · Steam 4570 简中身份和四项权益",
           "https://store.steampowered.com/app/4570/Warhammer_40000_Dawn_of_War__Anniversary_Edition/?l=schinese",
           "App 4570 原作，产品名周年纪念版。国区文案确认原版、冬季攻势、黑暗十字军、灵魂风暴；原生 Windows，繁中列在语言栏。",
           "标题早期默认 Steam 日期与 2004 原发售不同；不把售页中文当成简中语言支持。"),
    source("UP", "Relic · 2024-09-19 周年升级聚合公告",
           "https://steamcommunity.com/app/4570/allnews/",
           "原拥有者免费升级，总共九势力、四战役。原版塔塔鲁斯、Winter Assault 洛恩五号、Dark Crusade 克罗努斯、Soulstorm 卡奥拉瓦星系。",
           "第一代与同公告的第二代周年版各自独立。", "official_support"),
    source("DE", "Relic · 终极版公告和原拥有者权益",
           "https://steamcommunity.com/app/4570/allnews/",
           "2025-08-14 Definitive 邀请原周年拥有者另购，宣布独立推出及增强功能。",
           "该新发行日期和增设菜单不适用于周年版。", "official_support"),
    source("BASE", "Relic / THQ 原版手册 · 初代单人路径",
           "https://cdn.akamai.steamstatic.com/steam/apps/4570/manuals/DOW1_ESD_MANUAL_UK.pdf#page=4",
           "塔塔鲁斯和血鸦战团；Skirmish 是在地图上对电脑的单人入口；本体有 Army Painter。",
           "原手册提及的旧联网服务不用于题面。", "official_support"),
    source("SHOW", "Relic / THQ 原版手册 · 画师、相机和界面",
           "https://cdn.akamai.steamstatic.com/steam/apps/4570/manuals/DOW1_ESD_MANUAL_UK.pdf#page=5",
           "涂装器使用旗帜、徽章、色标；本体可旋转和拉近镜头，小地图、提示文字、事件提示、三类选项面板。",
           "不保证涂装能改战役主角，题面只用独立画师及画面。", "official_support"),
    source("BUILD", "Relic / THQ 原版手册 · 建造界面",
           "https://cdn.akamai.steamstatic.com/steam/apps/4570/manuals/DOW1_ESD_MANUAL_UK.pdf#page=6",
           "游戏内征用和能量的两类数字、等离子发电机，兽人特色游戏资源，灵族 Webway Gate 和建造命令区。",
           "只作虚拟建筑与 HUD 观察，不讲真实建造、配置或军用行动。", "official_support"),
    source("WA", "Relic / THQ · Winter Assault 原版故事双选择",
           "https://cdn.akamai.steamstatic.com/steam/apps/4570/manuals/DOW1_ESD_MANUAL_UK.pdf#page=4",
           "Order 是帝国卫队和灵族，Disorder 是兽人与混沌。洛恩五号、争夺泰坦的剧情设定可参照周年升级公告。",
           "作为同一周年权益下可选的资料篇，两入口题不影响原版主问题。", "official_support"),
    source("DC", "Relic / THQ · Dark Crusade 旧版手册",
           "https://cdn.akamai.steamstatic.com/steam/apps/4580/manuals/DOW1DC_ESD_MANUAL_UK.pdf#page=6",
           "克罗努斯地图省份、指挥官汇总及装备 Wargear 改外观；太空死灵和钛族为新增可选势力。",
           "角色装备只能在有获得选项时问，避开实战方式。", "official_support"),
    source("SS", "Relic / THQ · Soulstorm 旧版手册",
           "https://cdn.akamai.steamstatic.com/steam/apps/9450/manuals/DOW1SS_ESD_MANUAL_UK.pdf#page=3",
           "资料篇介绍卡奥拉瓦星系；可玩暗黑灵族与战斗修女，周年公告核对为九势力。",
           "仅情节、风格和入口，排除 Definitive 功能或额外改造。", "official_support"),
    source("PLOT", "Warhammer Community · Relic 设计师回顾原版叙事",
           "https://www.warhammer-community.com/en-gb/articles/ju2lidts/interview-with-design-director-of-dawn-of-war-definitive-edition/",
           "原初塔塔鲁斯剧情以加百列·安杰洛斯和智库伊萨多的关系为轴；重制时原团队回顾。",
           "只引用对 2004 原作的回顾，无新版内容。", "official_support"),
    source("EDIT", "Relic 原 RDN · Classic 地图编辑器文档镜像",
           "https://dow.finaldeath.co.uk/rdnwiki/www.relic.com/rdn/wiki/ModTools/ToolsReadme%26v%3D19o.html",
           "旧游戏有独立官方工具含 Mission Editor、地形编辑，仅适用于自行使用过旧工具的人。",
           "不假设周年版当前安装会自动附带，外部资源无要求。", "official_support"),
]


GROUPS = [
    ("想进哪段故事", "原版和已随周年发放的故事入口。", [
        ("塔塔鲁斯第一次", "打开初代，你先看血鸦战团到塔塔鲁斯的故事，还是先开电脑遭遇战认界面？",
         [("进故事，想知道加百列为什么带人来到这里", "s"), ("开遭遇战，想自己先认认几个面板", "navigation_information_review")], "BASE PLOT"),
        ("洛恩五号的两边", "已经开过《冬季攻势》。你回去走秩序侧的故事，还是去看看混乱侧的开场？",
         [("秩序侧，想接着看卫队和灵族怎样相处", "s"), ("混乱侧，想看看同一颗星球换人讲会怎样", "i")], "WA UP"),
        ("两张完全不同的地图", "周年版资料篇都在。你先打开《黑暗十字军》的克罗努斯，还是去《灵魂风暴》看看卡奥拉瓦长什么样？",
         [("克罗努斯，想看单颗星球的区域怎么摆在一起", "navigation_information_review"), ("卡奥拉瓦，想先看看不同星球的样子", "w")], "UP DC SS"),
    ]),
    ("军团涂装先改什么", "原版 Army Painter 颜色、旗帜与徽章。", [
        ("颜色和徽章", "第一次打开 Army Painter。你先把主色换成自己喜欢的色调，还是先挑看得顺眼的徽章？",
         [("先换主色，小模型隔远也能看出是我的配色", "a"), ("先挑徽章，想从一个小图案想出这支队伍的样子", "b")], "SHOW BASE"),
        ("图案和旗面", "涂装器里的颜色已经调过。现在你选个新旗帜，还是试着换一色看看同一图案的样子？",
         [("换旗帜，想把队伍做成一眼认得出来的样子", "a"), ("试颜色，想看看同一徽章变暗会是什么效果", "creative_edit_trial")], "SHOW PC"),
        ("保留一个军团配色", "配色已经有一个喜欢的版本。你先留张图，还是接着试另外一个势力的颜色？",
         [("留图，过阵子还能知道当时喜欢哪一套", "game_recording"), ("换势力，好奇同一个颜色放在另一种模型上怎样", "i")], "SHOW PC"),
    ]),
    ("地图和模型看哪个", "可旋转 3D 镜头、事件提示和真实小地图。", [
        ("建筑镜头拉近吗", "遭遇战开局，第一栋建筑立了起来。你拉近看模型，还是先看左下整张小地图？",
         [("拉近，想认一下这家势力的建筑有什么细节", "a"), ("看小地图，先知道我进的是哪种布局", "navigation_information_review")], "SHOW BASE BUILD"),
        ("转一下模型再继续", "原版画面里有个没看熟的建筑。你转镜头看背面，还是保持远一点看看它周围的景？",
         [("转镜头，想看看正面挡住了些什么", "w"), ("留远景，想把整片基地一起看见", "a")], "SHOW BUILD"),
        ("新事件闪了一下", "界面跳出一条事件提示。你点去看看刚发生的位置，还是先读这一章的任务文字？",
         [("去看看，好奇是哪些地方让它亮了", "w"), ("读任务，想知道这一段现在处于哪一步", "s")], "SHOW BASE"),
    ]),
    ("要试哪一套建筑画面", "独立遭遇战、不同科幻资源和模型。", [
        ("等离子发电机", "刚看到游戏内等离子发电机竖起来。你先看能量读数，还是拉近看看发电机的模型？",
         [("看读数，想确认刚建好的东西反映在哪", "management_status_review"), ("拉近，这个体积在地图上看着挺特别", "a")], "BUILD SHOW"),
        ("不一样的兽人资源", "你换到兽人后，界面比刚才多了一种资源。你先看看提示文字，还是去建造栏看看兽人建筑？",
         [("看文字，想认出这条新读数是什么", "navigation_information_review"), ("看建筑，我想第一眼看看旗子和房子长什么样", "w")], "BUILD SHOW"),
        ("灵族的网道门", "第一次进灵族遭遇战。你先在界面看看网道门长什么样，还是先把本作的任务面板对上？",
         [("看门，想看看这个势力的建筑画风", "a"), ("看面板，换了势力也想先确认原来的栏目", "navigation_information_review")], "BUILD SHOW"),
    ]),
    ("从哪边进入旧故事", "具体时代、角色与资料篇舞台。", [
        ("加百列和伊萨多", "塔塔鲁斯开场后，最想跟着加百列继续剧情，还是先留意他身边伊萨多的几次对白？",
         [("跟着加百列，我想先知道血鸦来到这里为的是什么", "s"), ("留意伊萨多，我对两个人的关系更好奇", "r")], "PLOT UP"),
        ("卡奥拉瓦的两张面孔", "《灵魂风暴》选择画面里，战斗修女和暗黑灵族都能开。你先看谁的故事？",
         [("战斗修女，那个仪式感很强的造型让我停了一下", "a"), ("暗黑灵族，想看看卡奥拉瓦从他们这边讲会怎样", "s")], "SS UP"),
        ("从洛恩五号出来以后", "《冬季攻势》已经走完了一侧。今晚再开另一侧，还是回原版看一段塔塔鲁斯？",
         [("去另一侧，想看同一个泰坦为什么大家都到这里", "s"), ("回塔塔鲁斯，还是想听血鸦队里这几个人说话", "r")], "WA BASE PLOT"),
    ]),
    ("开一局是为了什么", "原版单人、面板检查以及相同设置的比较。", [
        ("原版遭遇战选人", "原版遭遇战还没开。你再用熟悉的星际战士，还是换兽人看看之前少见的建筑？",
         [("星际战士，想用原来的面板看自己认得多快", "t"), ("兽人，另一个种族的建筑我还没仔细玩过", "w")], "BASE UP BUILD"),
        ("声音的两处调法", "原版选项里语音和音乐能分开调。开下一段前你更想保留清楚的对白，还是让背景音乐更明显？",
         [("留清楚的对白，想听谁说了什么", "s"), ("音乐明显点，想记住每个场景的气氛", "a")], "SHOW PLOT"),
        ("建筑按钮先读哪里", "建造菜单里出现了几个新按钮。你先读悬停提示，还是把注意力放在摆出来的模型上？",
         [("读提示，想知道新图标分别做什么", "navigation_information_review"), ("多看模型，看到新建筑最容易记住它", "a")], "SHOW BUILD"),
    ]),
    ("过场之后怎么玩", "留下故事背景和已实际开放的页面。", [
        ("听完塔塔鲁斯的一段", "血鸦过场放完。你接着看下一章，还是退回遭遇战试一下镜头和界面？",
         [("接下一章，刚听到的事还没收尾", "s"), ("试遭遇战，想不赶着剧情把画面看清", "i")], "BASE SHOW PLOT"),
        ("克罗努斯的指挥官页", "《黑暗十字军》刚拿到一次选装备机会。你先把外观可能的变化看一遍，还是先读指挥官的汇总？",
         [("看装备外观，想挑个自己一眼就能认出的变化", "a"), ("看汇总，想知道之前打过的内容记在哪里", "management_status_review")], "DC"),
        ("用旧工具做过一张图", "如果用过原版独立编辑器，开始做场景时，你先摆地形的大轮廓，还是慢慢试地面的颜色？",
         [("先摆轮廓，想一开始就看出地图的形状", "b"), ("先试颜色，想让地面的几处看起来各有区别", "creative_edit_trial")], "EDIT"),
    ]),
    ("回主菜单之后还做什么", "邂逅新面孔、已有战队或准备下一段。", [
        ("快结束的一局和配色", "今晚还剩一会儿。你开一局原版遭遇战看熟悉的场景，还是在 Army Painter 给新军团挑一套颜色？",
         [("去遭遇战，想再看看里面的模型和地图", "w"), ("去涂装，今天想把自己那套颜色配出来", "b")], "BASE SHOW"),
        ("钛族与太空死灵", "如果开《黑暗十字军》的新档，你更想看钛族的机械造型，还是太空死灵在克罗努斯的故事？",
         [("钛族，很想看看它的线条和别的势力有多不同", "a"), ("太空死灵，喜欢从这群古老角色开头", "s")], "UP DC"),
        ("右下控制和左下小图", "进原版一张新图，先扫右下角的命令区，还是看看左下角小地图是什么形状？",
         [("右下，想确认这个势力多了哪些看得懂的按钮", "navigation_information_review"), ("左下，想知道这一块地会是什么样", "w")], "SHOW BASE BUILD"),
    ]),
    ("第一眼认出什么", "原版外观、菜单和画面记忆。", [
        ("红色血鸦和塔塔鲁斯", "一想到初代，你先看见脑子里的是什么？红色血鸦盔甲，还是塔塔鲁斯的整片场景？",
         [("红盔甲，第一眼就知道这是我跟着的人", "a"), ("塔塔鲁斯，走过几章后还记得那个地方", "w")], "BASE PLOT UP"),
        ("古老死灵与科幻机械", "《黑暗十字军》两种造型中，你记得太空死灵的外观，还是钛族的机械感？",
         [("太空死灵，暗色里那种异族的样子容易认", "r"), ("钛族，第一次看到就注意到几处轮廓", "a")], "DC UP"),
        ("同一块布和小图案", "在 Army Painter 里，印象更深的是旗帜一改就有了样子，还是第一次把徽章和主色配在一起？",
         [("旗帜，放在一起终于像一套", "a"), ("徽章配色，试几回才有自己想要的感觉", "b")], "SHOW"),
    ]),
    ("什么让故事接得上", "主线人物、被收录的两个舞台以及声音。", [
        ("加百列或伊萨多", "原版故事玩下来，更记得扛着战团往前的加百列，还是和他一起谈话的伊萨多？",
         [("加百列，想知道他为什么要一路坚持", "r"), ("伊萨多，越到后来越想听他怎么说", "s")], "PLOT"),
        ("洛恩五号和卡奥拉瓦", "两套资料篇都玩过的话，你先想起洛恩五号上那台泰坦，还是卡奥拉瓦的多颗星球？",
         [("洛恩五号，各方来找同一件东西这点更好记", "s"), ("卡奥拉瓦，换星球时想看看背景会怎么变", "w")], "UP WA SS"),
        ("角色话声和一段背景曲", "关掉原版后，更想得起血鸦故事的一段对白，还是地图刚打开时听的音乐？",
         [("对白，脑海里还能听见加百列讲话", "s"), ("音乐，想想就能记起那段地图的气氛", "a")], "SHOW BASE PLOT"),
    ]),
    ("你从哪看出内容变多", "收获、提示、菜单与可见度。", [
        ("新建筑亮出来", "哪一刻对原版印象深？新建筑在建造栏亮出来，还是第一次在 3D 镜头里看清它？",
         [("建造栏，玩了一会儿才发现多了几个选项", "g"), ("镜头里，整个模型看见后才真的认住", "a")], "BUILD SHOW"),
        ("道具和区域图", "《黑暗十字军》里，印象更深的是指挥官装备改了外形，还是第一次看清克罗努斯不同区域？",
         [("装备，前后站在图上一眼就能看出变了", "a"), ("区域图，原来各小图都连在同一颗星球上", "w")], "DC UP"),
        ("能量值或小地图", "回想最能认出初代界面的东西，你先想起上面那条能量数字，还是左下的小地图？",
         [("能量值，平时几次变数字就会看一眼", "management_status_review"), ("小地图，想知道自己在哪时总会先看那里", "navigation_information_review")], "SHOW BUILD"),
    ]),
    ("留下一幕讲给同好", "游戏识别与个人体验。", [
        ("介绍自己涂过的军团", "想给没玩过的人看点什么，你先展示自己改过的旗帜和徽章，还是放塔塔鲁斯的一幕对白？",
         [("展示自己配的旗和徽，想让人一眼看出有多少样子", "b"), ("放对白，想让人认识初代的血鸦战团", "s")], "SHOW BASE PLOT"),
        ("新势力还是两边视角", "说起周年收入的资料篇，你更常先提《灵魂风暴》多出的两个势力，还是《冬季攻势》的两边故事？",
         [("多出的势力，两套人物造型看着就有变化", "a"), ("两边故事，同一颗星球能从别处开始讲", "s")], "UP SS WA"),
        ("用哪张原版画面记它", "只留一张原版画面，你挑基地新楼刚落下的时刻，还是摄像机从远处能看到塔塔鲁斯的场地？",
         [("基地变化，一张图能看见我刚建好的一块", "y"), ("远处场地，好些背景我到现在还爱看", "a")], "SHOW BUILD BASE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DOWANNS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DOWANN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="本题包限定玩过的原版或其周年纪念权益，包括注明的资料篇。未玩资料篇或外部编辑器时可换题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dawnofwaranniversarysteam", title="《Warhammer 40,000: Dawn of War》——周年纪念版", game_ids=["steam-4570"],
    scope="Relic 原版 Dawn of War 在 Steam 的同一 App 周年纪念权益，主问题可按 2004 原版剧情、军团涂装、菜单和基地画面作答。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam App 4570 继承原版，Relic 确认 2024-09-19 原拥有者免费升级到四项组合权益。三资料篇各有自己的旧入口。网页改称 Anniversary Edition (Classic)；2025 Definitive 为独立新版，非此题包。",
        "官方简中商店名含周年纪念版，语言栏有繁中界面与字幕；常见译称《战锤40K：战争黎明》。题面使用直观译名并保留可能有用的英文入口。",
        "主问均基于原版；Winter Assault、Dark Crusade、Soulstorm 的个性化事实只出现在替换题。独立任务编辑器同样只在题干注明本人若用过时才适用。",
        "只采用虚构角色、美术、资源面板、控件和背景，没有真实军事方法或联机可用性承诺。",
    ],
    modes=[dict(id='default', label="《Warhammer 40,000: Dawn of War》——周年纪念版 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
