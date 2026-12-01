"""末日方舟:生存 Steam Windows 主篇专属问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DFTP_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "官方 Steam 简中主篇",
           "https://store.steampowered.com/app/685340/Delivery_from_the_Pain/?l=schinese",
           "城市探索、幸存者的独立时间线与对话选项、警察局母女、史密斯医院医生与双胞胎、磁带报纸书刊信件、庇护所的学习和制造。",
           "2019 Windows 独立发行版，不混手机版与主机版。"),
    source("ach", "Steam 简中成就 · 人物和结局",
           "https://steamcommunity.com/achievements/685340?l=schinese",
           "米勒搬家前找泰迪小熊；洛克首次来庇护所可留宿；警察局的凯瑟琳剧情；好结局、特殊结局和坏结局。",
           "只采用确切非暴力对话信息，不记录任何现实伤害。"),
    source("challenge", "正式更新 V1.0.8916 · 挑战开放",
           "https://steamcommunity.com/games/685340/announcements/detail/2592316573878719380",
           "正式补丁说明主游戏第一章完成后解锁挑战模式。",
           "对应已正式修改的 Steam 版，挑战是选答变体。"),
    source("dialogue", "官方截图 · 俯视室内的角色对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_9c294c2a3a197a3074819bb3c4fa1c4af9c9cfeb.1920x1080.jpg?t=1726285335",
           "画面里有人物左右立绘和简中对话框，左上第 16 天。",
           "只确认对白结构和人物呈现。"),
    source("status", "官方截图 · 街道与状态 HUD",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_b753258aeabd2dd9c3c3c62470e1f47474c0c529.1920x1080.jpg?t=1726285335",
           "左上头像、日数和状态符号，右下小地图。",
           "不用于路线规避或危险动作。"),
    source("workspace", "官方截图 · 制造台分类页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_6b23844e643f181818eb47a75e64e1792d69e47f.1920x1080.jpg?t=1726285335",
           "制造台、虚拟分类、材料列表、成品预览和制造按钮。",
           "仅比较界面、材料格和非武器的庇护所目标。"),
    source("journal", "官方截图 · 信息页及分页笔记",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_986af5beed345c7b865abaf3a2edbbe7ae3f1c09.1920x1080.jpg?t=1726285335",
           "人物、地图、文件、笔记四栏；第 1 天、第 2 天、第 7 天、标红文字包含杜克与街心公园，旁有翻页箭头。",
           "不转述配料、武器或医学描述。"),
    source("map", "官方截图 · 城市地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_4617b783c592cb8a84b7db8401bea2d618d962a8.1920x1080.jpg?t=1726285335",
           "庇护所绿点、史密斯医院、街心公园、小公寓、街角超市、问号、人物路标和时钟。",
           "地点都是本作虚构；不当作现实地图。"),
    source("shelter", "官方截图 · 俯视庇护所",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_5044c4abacf2f582c63124f2e642f0e5a42232e9.1920x1080.jpg?t=1726285335",
           "两间深色屋、床、工具互动图标、木箱和左上日数。",
           "只问生活设施和游戏内安排。"),
    source("park", "官方截图 · 有雕像的户外场景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/685340/ss_56813c9050db1c14f87a343a92c9e3fe9f165aaf.1920x1080.jpg?t=1726285335",
           "石阶、树丛、方形石台雕像与人物状态。",
           "不假定截图场景是具体命名公园。"),
]


GROUPS = [
    ("地图上先去哪", "使用有实际名称的地点，比较探索和日程。", [
        ("医院或庇护所", "城市图上医院和庇护所都亮着，你先去哪？",
         [("先去史密斯医院找那位医生", "r"), ("回庇护所做眼下的升级", "y")], "store map"),
        ("公园与公寓", "街心公园和小公寓都能去，你先想？",
         [("去街心公园跟日记线索", "q"), ("去小公寓看这片地图还藏什么", "w")], "map journal"),
        ("还挂着问号", "城里有个地方还是问号，你会？",
         [("点一下看看能不能去", "w"), ("先按认识的几个地点做任务", "q")], "map store"),
    ]),
    ("出门的判断", "用时间、地图和页签管理当时选择。", [
        ("上面时钟在走", "地图右上时钟在走，你先顾什么？",
         [("看看这一趟还有多少游戏时间", "management_status_review"), ("点想去的地点直接出发", "pace_flexible")], "map"),
        ("认路标人物", "地图上出现主角的位置标记，你会？",
         [("先对一下离庇护所有多远", "navigation_information_review"), ("先看看哪个路标我没去过", "w")], "map"),
        ("一天开始的状态栏", "刚出门左上有日数和几种状态，你先做？",
         [("看他现在是个什么状态", "management_status_review"), ("先从信息页打开地图", "q")], "status journal map"),
    ]),
    ("见到人之后", "以游戏真实人物和普通开局处理对话。", [
        ("医院里的医生", "第一次和史密斯医院的医生打交道，你会？",
         [("先听完他的说法", "s"), ("先记他提到的游戏目标", "q")], "store map journal"),
        ("米勒的泰迪", "米勒搬家前托你找泰迪熊，你会？",
         [("先答应，把小熊挂在手边目标", "q"), ("先推进目前的事，之后再回来", "pace_flexible")], "ach"),
        ("洛克想留下", "洛克第一次到庇护所想留宿，你倾向？",
         [("答应，想看看接下来会怎样", "r"), ("先看看自己的庇护所情况再定", "management_status_review")], "ach shelter"),
    ]),
    ("游戏信息页", "笔记、地图、文件各有真实作用。", [
        ("红字特别显眼", "笔记里杜克的话被标红，你先做什么？",
         [("翻回前几天，看他当时怎么说", "s"), ("打开地图找提到的街心公园", "q")], "journal map"),
        ("文件条目多了", "新纪录进了文件栏，你会？",
         [("现在读一遍，看能不能接上旧线索", "p"), ("先记住它的位置，晚点集中看", "pace_flexible")], "store journal"),
        ("想起一个人物", "突然忘了刚才谁说过一句话，你先翻？",
         [("先看人物页确认名字", "navigation_information_review"), ("从笔记翻回今天那段", "s")], "journal dialogue"),
    ]),
    ("这班回到庇护所", "在真实游戏场景中选不同成长动作。", [
        ("有床也有制造台", "回到庇护所只想做一件事，你选？",
         [("把休息的地方先弄好", "h"), ("打开制造台看有哪些项目", "y")], "store shelter workspace"),
        ("学一项还是出门", "下一步可以去学习，也可以再出门，你会？",
         [("先学一项改善庇护所的内容", "g"), ("再去发现一块新地图", "w")], "store map shelter"),
        ("制作材料格", "制造台上差一格材料时，你准备？",
         [("先去找这项缺的东西", "q"), ("找另一项现在就能做的生活设施", "y")], "store workspace"),
    ]),
    ("故事要推进多少", "具体还未体验后期者保留开局替换。", [
        ("遇见警察局母女", "看到警察局的母女时，你先想？",
         [("多听两人各自在担心什么", "r"), ("问清这段对话交代了什么事", "q")], "store ach"),
        ("性格不同的双胞胎", "遇见性格不同的双胞胎，你会？",
         [("想分别听听他们各自的想法", "r"), ("回去对照笔记看时间是不是合得上", "p")], "store journal"),
        ("一次只能去一处", "只剩一点游戏时间，你愿意？",
         [("回到已见过的人物那儿接着聊", "s"), ("先把地图上快到的地点打开", "w")], "store map"),
    ]),
    ("看不同的信息", "由双视角、美术、对话框做玩家实操选择。", [
        ("室内弹出姓名", "人像和字框同时亮起来，你先看哪？",
         [("先看两侧出场人物是谁", "r"), ("先把对话内容读完", "s")], "dialogue"),
        ("右下小地图", "街道画面一换，你会？",
         [("先在小地图上认房间轮廓", "navigation_information_review"), ("先看实际场景长什么样", "w")], "status"),
        ("石台雕像在路旁", "看到户外那个石台雕像，你更想？",
         [("挪过去看看造型和周边树", "a"), ("按这次想去的地点继续", "q")], "park map"),
    ]),
    ("继续故事还是再来", "让结局、挑战和普通请托都有替代。", [
        ("过第一章", "第一章完成后亮出挑战入口，你会？",
         [("先看看挑战模式如何玩", "k"), ("留在主篇继续看人物故事", "s")], "challenge store"),
        ("事后想起一句话", "发现之前选过的一句对话影响后续，你会？",
         [("再玩时试另一种说法", "i"), ("留在这次选择，看它怎么发展", "s")], "store ach"),
        ("庇护所还有一项", "还有一项庇护所升级没做，你会？",
         [("先在制造台整理能做的项目", "y"), ("先去地图上的剧情点一趟", "q")], "workspace map store"),
    ]),
    ("人物与约定", "回想确实发生过的事件，不猜其它结局。", [
        ("泰迪熊请托", "回忆米勒搬家前找小熊，最在意？",
         [("这么乱的时候他还在意小时候的东西", "s"), ("它给这次出门一个很明确的目标", "q")], "ach"),
        ("洛克到庇护所", "洛克那次到庇护所，哪点有印象？",
         [("一个人的去留竟然由自己的选择改变", "r"), ("本来熟悉的小屋忽然成了对话场景", "a")], "ach shelter"),
        ("两张立绘", "和人说话时最让你停住的是什么？",
         [("画面一下看到两个人的表情", "a"), ("想多听对方的说法", "s")], "dialogue store"),
    ]),
    ("城里和家里的样子", "以不同界面与环境回忆要点。", [
        ("一大张暗色城图", "提起那张城市图，你最记得？",
         [("绿点表示自己的庇护所", "f"), ("很多地点明明挨着，进去各有样子", "w")], "map shelter"),
        ("庇护所两间屋", "想起庇护所时，你记得什么？",
         [("床和柜子摆在暗色房间里", "a"), ("一天在外面忙完终于回来了", "h")], "shelter"),
        ("室外雕像", "户外石台的雕像让你记住了什么？",
         [("阴暗路边还有装饰和树", "a"), ("城里不同的地方很容易分出来", "w")], "park map"),
    ]),
    ("线索细节回顾", "按物件、日记、结局回忆动力。", [
        ("信件和磁带", "城市里留有信件、磁带等，你更喜欢？",
         [("想收集齐不同形式的资料", "c"), ("想把不同资料讲的事对到一起", "p")], "store journal"),
        ("笔记上有日期", "笔记按天写内容，你更常用来？",
         [("看这几件事先后怎样", "p"), ("记着下回出去先去干什么", "q")], "journal"),
        ("不同故事结局", "听到本作有不同结局，你回想哪点？",
         [("一路的对白能让终点变样", "s"), ("还有几个结局想自己见一次", "c")], "store ach"),
    ]),
    ("再开这轮的理由", "在具体早期、设施和章节间回顾。", [
        ("开始先出家门", "重开一轮，你最期待？",
         [("再去看第一次没来得及聊的人", "r"), ("换一条地图路线，多认识几个地方", "w")], "store map"),
        ("住处还想整理", "回来接着玩，想做的第一件事？",
         [("把庇护所里自己惦记的设施补好", "y"), ("读一下上次留下的笔记再动身", "s")], "store shelter journal"),
        ("看到有好结局", "如果走出过一个结局，想再玩因为？",
         [("想看当时没选的那几句有什么下文", "s"), ("想把缺的故事结局成就补全", "c")], "store ach"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DFTPS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DFTP_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读对本作对话、人物关系、线索拼接、地图、庇护所或时间界面的偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="deliveryfromthepainsteam", title="末日方舟:生存", game_ids=["steam-685340"],
    scope="HuaYiTianXin 与 DigiPotato 于 2019 年正式发行的 Steam Windows《Delivery from the Pain:Survival / 末日方舟:生存》主篇。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "挑战模式是主篇第一章之后的已实装替换情境，不要求有手机、主机或额外剧情。",
        "仅问虚构角色与界面，不讨论疾病成因、病原、实物制作、现实闯入或伤害。",
    ],
    modes=[dict(id='default', label="末日方舟:生存 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
