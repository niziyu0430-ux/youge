"""Territory: Farming and Warfare for native Windows, with one dedicated village-management questionnaire."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TERRITFARM_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Wit Studio Steam 简中商店",
           "https://store.steampowered.com/app/1455910/?l=schinese",
           "简中正式名称、Windows、独立单人村庄经营、建造、池塘采集和贸易；精确 App 1455910。",
           "正式发售与抢先体验时间分别列出；玩法题用正式版，不依赖联机。"),
    source("GUIDE", "Wit Studio 官方游戏公告",
           "https://steamcommunity.com/app/1455910/allnews/",
           "开发者公开介绍其简中玩家手册网站。",
           "主题详情引用手册相应页面；不混模组。"),
    source("HOME", "玩家手册｜第一间房屋",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/mission-1101.html",
           "早期任务检查已建木墙和小床，通常奖励原木；任务标有可跳过。",
           "只出建村情境，不让玩家记木墙数量。"),
    source("ANNOUNCE", "玩家手册｜宣告存在",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/mission-3101.html",
           "村庄达到人口条件后可给领地起名，并开放贸易及旅行商队。",
           "只在已经达到条件的假设中提起命名和贸易。"),
    source("FARM", "玩家手册｜农田播种和中途换作物",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/faq-F01.html",
           "不同游戏作物有各自播种时间；播种后更改通常留待下一年。",
           "只问面板里的播种选择，不写现实种植方法。"),
    source("CROPS", "玩家手册｜农业与饲养",
           "https://miblooming.github.io/territory-mannul/zh-CN/chapters/farming.html",
           "农作物分类列小麦、玉米、南瓜等；另外列果树和动物。",
           "按游戏图鉴展示，不推断所有品种开局都有。"),
    source("FISH", "玩家手册｜渔人码头资源",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/faq-F05.html",
           "码头面板有渔业总量与剩余资源；水格重叠共享鱼，干旱影响水域。",
           "不解释现实养殖或捕鱼。"),
    source("STORAGE", "玩家手册｜存储和计划库存",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/storage.html",
           "料堆、大箱是基础储存，货架可给多个品类设计划数量，周转箱适合批量收集或分发一种货。",
           "具体补货以游戏面板为准，不依赖数值或模组。"),
    source("LOGISTICS", "玩家手册｜搬运接收与在途清单",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/logistics.html",
           "搬运工负责计划补给；设施有搬入搬出权限；可查询运输在途。",
           "只讨论游戏仓储面板。"),
    source("PRODUCTION", "玩家手册｜生产状态与配方",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/production.html",
           "产物受燃料设置、工人数、取料、加工上限影响；粗糙食物有分开的粮食与蔬菜配方。",
           "题目不列现实制作方法或配方用量。"),
    source("PEOPLE", "玩家手册｜居民、工作和房屋",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/people.html",
           "选居民可见职业、住处、任务；设施岗位与全村招工顺序可调；床可关联职业，数个种族使用洞穴。",
           "不考详细种族规则；住房分配只问已有相应设施的存档。"),
    source("FOOD", "玩家手册｜餐桌、火盆和生活状态",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/food.html",
           "餐桌可设食物和服务范围、显示服务人数；游戏取暖取决于火盆启用与建筑布局。",
           "只写食物服务和冬季气氛，避免游戏治疗以外的内容。"),
    source("WAGON", "玩家手册｜马车运输选项",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/wagons.html",
           "自由运输和固定线路，定位马车可看状态。",
           "条件是假定玩家已建好车站并配置了车辆；不涉及现实运输操作。"),
    source("TRADE", "玩家手册｜贸易界面",
           "https://miblooming.github.io/territory-mannul/zh-CN/topics/trade.html",
           "货物入交易设施后可买卖，商队到离站有不同游戏自动交易触发时点。",
           "只讨论虚构游戏原料，不使用现实货币建议。"),
    source("QUEST", "玩家手册｜任务提交与国库",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/faq-Q01.html",
           "特定任务物品按国库实际库存；设施条件还可能要求指派人员。",
           "只在写明检查国库的任务中使用，避开其他任务类型。"),
    source("SKIP", "玩家手册｜跳过任务",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/faq-Q02.html",
           "可跳过的任务会缺少通过正常提交发放的物品等效果。",
           "按具体任务显示的按钮和奖励设问。"),
    source("RESEARCH", "玩家手册｜知识的力量",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/mission-2501.html",
           "需要建成研究台并指派员工，进入研究阶段前有前置任务。",
           "不假定研究一开局就可用。"),
    source("THRONE", "玩家手册｜迎接领主",
           "https://miblooming.github.io/territory-mannul/zh-CN/entries/mission-3401.html",
           "王座完工后迎接领主，后续解锁两种精致床。",
           "家具偏好题允许改答初期可见的安家情境。"),
    source("ACHIEVE", "Steam 该 App 的游戏成就",
           "https://steamcommunity.com/achievements/1455910",
           "认领领地、迎接领主等长期里程碑；Steam 社区沿用英文替代写法。",
           "完成率为动态数据，题目不使用完成率或达成排名。"),
]


GROUPS = [
    ("第一片建筑", "观察起步阶段想先完善什么", [
        ("第一间房的位置", "第一间房就要开建。你更想把它放在哪？",
         [("挨着已有的堆料点", "y"), ("挑块顺眼的地，留个院子", "a")], "HOME STORAGE"),
        ("渔人码头", "村里第一个渔人码头有两个位置可选。你会挑哪边？",
         [("离住处近的这一侧", "y"), ("拐过去找片开阔水面", "w")], "FISH FOOD"),
        ("餐桌占地", "新餐桌能摆在住处中间，也能单独布置一间屋。你选哪种？",
         [("放在大家都走得近的地方", "y"), ("给村民弄一间像样的食堂", "a")], "FOOD HOME"),
    ]),
    ("种养与食物来源", "观察稳定已有作物与尝试新来源的取舍", [
        ("改农田作物", "这块田已经播过了，你捡到了另一种种子。怎么安排？",
         [("记进明年的作物计划", "y"), ("另找一块田试种", "i")], "FARM"),
        ("熟悉田和果树", "村里多出一片空地。你想再开块熟悉的菜地，还是试着添个果园？",
         [("扩大已经在种的菜地", "y"), ("拿来试种新果树", "i")], "CROPS"),
        ("河边渔产与收菜", "码头鱼少了，地里的菜也快能收。今晚先顾哪头？",
         [("看看河湾还有几处适合建码头的水面", "w"), ("先把这批菜收进村", "h")], "FISH CROPS"),
    ]),
    ("库存和取用", "区分布置储存、管理配货和观察工人去向", [
        ("货架计划库存", "新货架空着。厨房要从这儿取食材，旁边又缺地方放杂物，你怎么用？",
         [("给几样食材定好补货量", "y"), ("货架先收杂物，厨房另留个大箱", "i")], "STORAGE PRODUCTION"),
        ("周转箱模式", "工坊门口只放得下一个周转箱。你更想让它忙哪头？",
         [("先收成品，攒一批再送走", "y"), ("留给原料，省得每次回仓库取", "b")], "STORAGE LOGISTICS"),
        ("在途的食物", "餐桌缺食物，仓库那边却有货。你先翻哪个面板？",
         [("看餐桌设了哪些菜、管哪片房子", "y"), ("看搬运清单里货是不是已在途", "management_status_review")], "FOOD LOGISTICS"),
    ]),
    ("有限的人手", "在分配岗位、照应居民和调整布局中选择", [
        ("岗位优先次序", "农田和工坊都缺人，只腾得出一个岗位。你更愿意补哪边？",
         [("补到田里，先让村里的饭有着落", "h"), ("补到工坊，把想做的东西做出来", "b")], "PEOPLE PRODUCTION"),
        ("房子选职业", "工坊旁边空出一张床。你怎么分？",
         [("设成给这个工坊的工人住", "y"), ("不锁职业，让其他居民也能住", "h")], "PEOPLE"),
        ("某居民半天没开工", "村民看着闲，工作窗口又写着缺人。你先点哪儿？",
         [("点这个人，看看他现在在做什么", "management_status_review"), ("去人力设置，重新排招工次序", "y")], "PEOPLE"),
    ]),
    ("工坊和厨房", "观察制作配置、试用新配方和调整当期投入", [
        ("粗糙食物两种配方", "烹饪台的粮食快用完了，蔬菜还有不少。你怎么办？",
         [("先换蔬菜配方，让烹饪台接着做", "b"), ("保留老配方，先安排人补粮", "y")], "PRODUCTION"),
        ("工坊产量上限", "工坊到了设定的产量上限，仓库还有空。你想怎么改？",
         [("上调数量，先给后面的建设囤货", "g"), ("保留上限，腾人去别的工坊", "y")], "PRODUCTION PEOPLE"),
        ("烹饪台燃料", "烹饪台能用木柴也能用煤，两种都到了。你怎样设？",
         [("给它指定一种，另一种留给别处", "y"), ("设为不限，手边有啥先烧啥", "pace_flexible")], "PRODUCTION"),
    ]),
    ("远近运送", "比较游戏内省事与可控或先修哪段", [
        ("车站配置", "第一次开车站，村里既有一条常用干线，也有临时的运货任务。你先开哪个模式？",
         [("先给常用干线设固定线路", "y"), ("先开自由运输，让它帮各处跑", "i")], "WAGON"),
        ("马车还停在车站", "马车迟迟没出发，城里另一处正等货。你先怎么办？",
         [("用“定位马车”看它卡在哪", "management_status_review"), ("先让搬运工送最急的一批", "y")], "WAGON LOGISTICS"),
        ("工坊取料跑太远", "小工坊的工人老去远处取料。眼下只能改一个地方，你先动哪儿？",
         [("在工坊边放货架，设常用材料的库存", "y"), ("给工坊重设取料范围", "b")], "STORAGE PRODUCTION"),
    ]),
    ("村外带回的东西", "在短缺与预想扩建之间选择", [
        ("商队初来", "村里刚能做贸易，商人带来种子和现成材料。你想先换哪种？",
         [("换几种还没种过的种子", "c"), ("换工坊最近就要用的东西", "b")], "ANNOUNCE TRADE"),
        ("商队离开前", "商队快走了，仓库有一批余货。你想卖了换物资，还是先留着？",
         [("出掉一批，换本地缺的东西", "b"), ("先留着，下次建东西少等一轮", "g")], "TRADE"),
        ("村里第一批余粮", "商队还没来，第一批余粮先放哪？",
         [("用货架专门留一批不让日常消耗", "y"), ("先补在用的餐桌，多开一处取餐点", "h")], "STORAGE FOOD"),
    ]),
    ("主线进度与自定安排", "比较跟任务、自己接着经营及处理核实细节", [
        ("第一间房可跳过", "“第一间房屋”还差一些木墙，也能直接跳过。你怎么选？",
         [("把墙补完，拿那批原木", "q"), ("先跳过去，按自己的布局建", "i")], "HOME SKIP"),
        ("国库里的交件", "任务缺一批物资，库存总数却已经够了。你接下来愿意做什么？",
         [("看看差额是不是还没搬进国库", "management_status_review"), ("先做已经能完成的另一个任务", "q")], "QUEST"),
        ("研究台没人", "研究台摆好了，工坊也正等人。你先把空出来的工人安排去哪儿？",
         [("先开研究，看看之后能做什么", "g"), ("先补工坊，解决眼下这一项", "b")], "RESEARCH PEOPLE"),
    ]),
    ("村庄初具形状", "回忆作为玩家认同的建设里程碑", [
        ("给领地取名", "给村子取名字的时候，哪种感觉更强？",
         [("从无名营地变成了自己故事里的地方", "r"), ("终于够大了，东西也能往外换了", "g")], "ANNOUNCE"),
        ("屋子完工", "第一间木屋完工，你最愿意多看一会儿的是什么？",
         [("那张小床摆进去，终于有人能住了", "h"), ("从地基到木墙，真把脑子里的样子搭出来了", "a")], "HOME"),
        ("领主来的那一刻", "村里有了王座，你更记得什么？",
         [("领主到了，村子像进入了新的一章", "s"), ("新家具解锁，终于能把旧屋重新布置", "a")], "THRONE"),
    ]),
    ("村民过日子", "回顾喜欢观察的居民和村庄生活", [
        ("村民去餐桌", "看到住宅那边有人来吃饭，你一般愿意多看一眼什么？",
         [("几个人各走各的路，最后都到同一张桌", "h"), ("餐桌服务人数和库存变化", "management_status_review")], "FOOD"),
        ("点开一个闲下来的角色", "偶尔点开一位普通居民，你更常看他什么？",
         [("他住哪儿，平时在哪干活", "r"), ("他手上忙什么，还有没有岗位能调", "y")], "PEOPLE"),
        ("第一回到冬天", "玩到降温，你觉得这作的冬天最有意思的是什么？",
         [("看大家从各处往火盆边来", "h"), ("第一次看出自己把火盆和床摆得妥不妥", "f")], "FOOD"),
    ]),
    ("从规模中找到乐趣", "回顾愿意记住的产出变化与空间变化", [
        ("第二次播种", "第二年回到播种时，你更留意哪种变化？",
         [("去年试的作物这次能不能接着种好", "f"), ("地里多了新品种，像又添了一小块收藏", "c")], "FARM CROPS"),
        ("车站运转起来", "终于看到马车从车站走起来，你觉得哪件事更有成就感？",
         [("手画的路线终于能按计划送货", "y"), ("跟着车到村子另一头，看看两边怎么连上", "w")], "WAGON"),
        ("村子忙起来", "从第一间房一路玩到街上很热闹，你回过头更想看什么？",
         [("原来那几间小屋还在不在、怎么变了", "s"), ("现在盖得起哪些之前建不了的工坊", "g")], "PC HOME"),
    ]),
    ("回到上一次存档", "回顾愿意反复探索的活动", [
        ("晚一点关掉研究菜单", "研究台开起来后，你最想多留一会儿做什么？",
         [("看接下来解锁哪些新东西", "g"), ("试试能不能用刚学到的东西换一种生产安排", "b")], "RESEARCH PRODUCTION"),
        ("商队给的第一批货", "回想最早几次交易，你更开心的是哪件事？",
         [("第一次换到地图上没见过的种子", "w"), ("终于把仓库多出来的东西派上了用场", "y")], "ANNOUNCE TRADE"),
        ("在一间屋旁停下来", "关存档前在村里多看一圈，你更会停在哪？",
         [("当初那间没花哨摆设的小木屋前", "h"), ("正在往新地方延伸的一排工地旁", "g")], "PC HOME"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TERRITFARMS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TERRITFARM_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读当前游戏内的经营偏好。设施和触发随进度开放；选择无优劣，不推断现实经营能力。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="territoryfarmingsteam", title="领地：种田与征战 (Territory: Farming and Warfare)", game_ids=["steam-1455910"],
    scope="Wit Studio 的 Steam Windows 正式本体（2026 年 2 月 4 日发售），以普通单人村庄经营、游戏内家具、居民、任务、物资和面板为准。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "题干和名称按简体中文正式版。检索可使用“领地：种田与征战”“Territory: Farming and Warfare”及 Steam 社区成就沿用的英文名“Territory: Farming and Fighting”。",
        "主问和替代独立成景，每槽均可改答常规建村、物品或面板选项。马车、精致床、研究台和商队按已体验条件设问。",
        "官方商品页与发行资讯交叉核对产品身份。玩法按发行方发布的 2026-10-12 简中玩家手册与 Steam 精确 App 成就核对。",
    ],
    modes=[dict(id='default', label="领地：种田与征战 (Territory: Farming and Warfare) · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
