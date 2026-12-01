"""聖龍寶藏與999天生存 Steam PC 本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AZURE999_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Moyu Studio 正式 Steam 产品和本体机制",
           "https://store.steampowered.com/app/2533940/",
           "原生 Windows/macOS、2025年12月1日发售、单人，随机阵营的主城、三个地点选择、陆海地下、魔法与资源、第二阵营与999天目标。",
           "以实际产品的英文玩法栏和官方实机共同证实机制。"),
    source("CN", "Moyu Studio 官方 Steam 中文发行页",
           "https://store.steampowered.com/app/2533940/__999/?l=schinese",
           "Steam 中文标题写作聖龍寶藏與999天生存，支持简体界面。Windows 与 macOS 要求。",
           "名称和语言支持从这页取，机制以本 App 实机和英文核心描述为准。"),
    source("COAST", "官方实机：4月第30天·海上探索",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/78d382426c793f0748e0a1c3ee977046631992e6/ss_78d382426c793f0748e0a1c3ee977046631992e6.1920x1080.jpg?t=1795777094",
           "地图展示幸存者、宝箱、初级魔法圣殿三个实际节点。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("MAGIC", "官方实机：蓝色场景下的奇幻阵容",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/bb47136765d0895034384ac14832bfb3667d6b0e/ss_bb47136765d0895034384ac14832bfb3667d6b0e.1920x1080.jpg?t=1795777094",
           "画面有凤凰、龙、巨像等像素生物及游戏回合编号。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("REWARD", "官方实机：幸存者奖励",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/d93a77225f8da949e4fce6078bf927a290f8afeb/ss_d93a77225f8da949e4fce6078bf927a290f8afeb.1920x1080.jpg?t=1795777094",
           "幸存者选择界面三样宝物，各有获得按钮和较具体的属性词条，也有退出。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("ROSTER", "官方实机：我的兵种",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/217f267766ace1f1b7c91a14cb9fde32f17e8e8a/ss_217f267766ace1f1b7c91a14cb9fde32f17e8e8a.1920x1080.jpg?t=1795777094",
           "格状图鉴里同排天使、大天使、绿龙、金龙等，下方一键升级。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("SHOP", "官方实机：地下宝物商店",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/7dc1a5e8b6fa89a26769545437aa1093f0ae270e/ss_7dc1a5e8b6fa89a26769545437aa1093f0ae270e.1920x1080.jpg?t=1795777094",
           "选择对话窗口标出费用和退出选择，背景露出宝箱与风车。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("ANGEL", "官方实机：陆上探索的兵种面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/81df8e868154fc69ca369fe35d32b6502db9acb9/ss_81df8e868154fc69ca369fe35d32b6502db9acb9.1920x1080.jpg?t=1795777094",
           "首月第1天陆上探索可查看大天使，面板下有前往升级，可关闭；背景展示风车、宝箱。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("CAVE", "官方实机：4月第30天·地下探索",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/ddc601a7e9249007a2ca4e5f00309f133fcb8a0d/ss_ddc601a7e9249007a2ca4e5f00309f133fcb8a0d.1920x1080.jpg?t=1795777094",
           "地下三节点为水洼、魔井、营火，各配独立插画。",
           "该 Steam App 的官方 PC 游戏实机图。"),
    source("SHIELD", "官方实机：海上探索的矮人王盾",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2533940/0a13600315d63a90d0be955bd41d6d948415153c/ss_0a13600315d63a90d0be955bd41d6d948415153c.1920x1080.jpg?t=1795777094",
           "1月第1天，宝物弹窗展示矮人王盾、星级和不同抗性数字。画面仍有海上宝箱等节点。",
           "该 Steam App 的官方 PC 游戏实机图。"),
]


GROUPS = [
    ("今天去哪里", "区分先见事件人物、捡道具或学魔法。", [
        ("海滩三个点", "海上同时刷到幸存者和宝箱，你先去哪？",
         [("过去看看幸存者遇到了什么", "r"), ("去开宝箱，看看里头有什么", "c")], "COAST"),
        ("地下三岔", "地下地图这天给了水洼、魔井和营火，你选哪个？",
         [("去看会遇上什么的水洼", "w"), ("去看看魔井有什么用", "p")], "CAVE"),
        ("陆地第一天", "陆上第一天，风车和宝箱同时出现在地图上怎么选？",
         [("先去拜访风车", "w"), ("先把宝箱拿到手", "c")], "ANGEL STORE"),
    ]),
    ("事件带回什么", "区分看物品说明、做收藏和试用。", [
        ("幸存者礼物", "幸存者弹出三样宝物，只拿一件，你先比什么？",
         [("先比词条，看哪个能接上当前搭配", "b"), ("先看是没拿过的哪一件", "c")], "COAST REWARD"),
        ("矮人王盾展示", "第一次弹出矮人王盾，你会多看哪部分？",
         [("看面板上的防御和抗性", "management_status_review"), ("看看金色徽记和盾本身的造型", "a")], "SHIELD"),
        ("宝物商店询问", "地下宝物店问你要不要花金币进去，你怎么选？",
         [("花这笔钱，看看店里藏了什么", "w"), ("点取消，留金币给后面的节点", "y")], "SHOP STORE"),
    ]),
    ("看地图的习惯", "比较有目地搜资源、探索与了解日期。", [
        ("码头可走", "地图遇到码头，这轮你想去哪边？",
         [("从码头进海图看看", "w"), ("先留陆上，继续逛领地周围的事件", "y")], "STORE COAST"),
        ("海上遗迹", "出海后有机会前往方尖碑或魔法圣殿，你偏哪边？",
         [("去自己没见过的方尖碑", "w"), ("挑会用得上的魔法圣殿", "b")], "STORE COAST"),
        ("先扫日期", "又刷出三个节点，你会怎么做出选择？",
         [("先看日历和资源，大致盘一下", "management_status_review"), ("看三个节点名字，挑最好奇的", "w")], "COAST CAVE ANGEL"),
    ]),
    ("主城要什么", "区分积累、眼下发展与养成取向。", [
        ("头两个月", "主城刚起步，有一点材料，你先怎么打算？",
         [("先攒着，等想建的设施出现", "y"), ("用掉一部分，尽早把城里的事做起来", "g")], "STORE"),
        ("建造分叉", "这局主城既可以生产资源，也可以学魔法，你先顾哪个？",
         [("先建能多产资源的那一项", "y"), ("先试这座城能学到的法术", "b")], "STORE"),
        ("新阵营主城", "第七个月已有第二主城，你会怎样投入？",
         [("先熟悉新主城的可建项目", "w"), ("继续把原来那座主城做完整", "g")], "STORE"),
    ]),
    ("翻开兵种列表", "区分专注熟悉的角色、看图鉴和尝试。", [
        ("天使图鉴", "「我的兵种」里两种天使挨着，你先做什么？",
         [("分别点开对比它们的说明", "management_status_review"), ("先看看下一排别的生物长什么样", "a")], "ROSTER ANGEL"),
        ("看完大天使", "大天使资料底下有升级键，你现在怎么选？",
         [("点去升级，继续养这一种", "g"), ("关掉资料，去看地图接下来的事", "q")], "ANGEL"),
        ("一键升级", "招来新的幻想生物，列表有一键升级，你怎么做？",
         [("按下去处理全队升级", "y"), ("先打开几位新来的资料再决定", "r")], "STORE ROSTER"),
    ]),
    ("地图眼前的意外", "观察对未知节点、记录与有把握安排的喜好。", [
        ("海上宝箱", "海上刚看完奖励，又见一个宝箱能去，你怎么选？",
         [("去看看这次给什么", "c"), ("换个节点，看看是否有新的事情", "w")], "COAST REWARD"),
        ("单向门", "走到单向传送门前，你会怎么选？",
         [("进门看看会落到哪", "w"), ("留在这张地图继续攒资源", "y")], "STORE"),
        ("地下矿点", "地下遇到可采矿的地点，你会怎么用这一天？",
         [("让这一日用来补手上的资源", "y"), ("先走一处名字还没见过的地点", "w")], "STORE CAVE"),
    ]),
    ("看面板还是看地图", "比较先“收个账”与“走一步”的个人节奏。", [
        ("首日物资", "第1天上路，左上角有几项资源，你先顾哪里？",
         [("先扫一遍材料和金币", "management_status_review"), ("直接选第一个想去的地标", "w")], "ANGEL SHIELD"),
        ("关藏宝窗", "宝物页上还有各属性，后面地图也能去，你怎么做？",
         [("看完整张词条再关", "management_status_review"), ("收起页面，接着去看下一处图标", "q")], "SHIELD COAST"),
        ("地下商店关窗", "退出地下宝物商店后，你先看哪个节点？",
         [("去发亮的宝箱那边", "c"), ("先看这张图上特别的风车", "w")], "SHOP"),
    ]),
    ("想继续一阵吗", "比较当局推进、角色养成和临时发现。", [
        ("海岸月底", "四月月底只想再走一天，你怎么过？",
         [("拜访初级魔法圣殿，看看能补哪样", "b"), ("去幸存者那边，先看一段随机事件", "s")], "COAST REWARD"),
        ("地下空闲", "这回合给了魔井和营火，你更想去哪个？",
         [("先去魔井看选项", "p"), ("点营火，看看一路紧张之后会来什么", "s")], "CAVE"),
        ("新一局的阵营", "刚抽到没熟悉的阵营开局，你第一步会做什么？",
         [("翻主城能造什么，理一下开局", "y"), ("先选附近的地图节点摸索一下", "w")], "STORE"),
    ]),
    ("什么让一局变样", "区分随机探索、角色故事和自己的安排。", [
        ("新地图未见过", "海陆地下轮着走过后，哪一点更让你喜欢？",
         [("每天三个新地标会把行程带偏", "w"), ("可以在变化里保住自己的经营节奏", "y")], "STORE COAST CAVE"),
        ("幸存者记忆", "想起海边遇见幸存者那次，最容易记住什么？",
         [("海滩上那艘船和那个人", "r"), ("弹出的三件礼物长得不一样", "c")], "COAST REWARD"),
        ("成长的样子", "有了第二个阵营，回想起第一座城，你最在意什么？",
         [("原来的阵营终于能有自己的规模", "g"), ("能对照着看两座城有何区别", "p")], "STORE"),
    ]),
    ("哪个画面留下", "观察美术、生物、人留下来的东西和游戏声音。", [
        ("最早的地标", "回想第一次上地图，先记起哪一段？",
         [("骑马小人沿虚线选地点的画面", "a"), ("一天只能去一处时自己怎么选", "p")], "ANGEL COAST"),
        ("蓝色背景凤凰", "想起幻想生物一起出现的画面，最先想起什么？",
         [("像素凤凰展开翅膀那一下", "a"), ("自己怎么把不同阵营培养到一起", "g")], "MAGIC ROSTER STORE"),
        ("地下来回走", "玩过地下，回想那一段最难忘什么？",
         [("水洼、井、营火在同一张蓝色地图上", "a"), ("终于知道那几个地标分别会引出什么", "w")], "CAVE STORE"),
    ]),
    ("留住哪段进度", "观察从阶段、收集和工具中获得的体验。", [
        ("走向999天", "头几十天玩过后，最让你想继续到后面的是？",
         [("日历慢慢靠近新的月份", "k"), ("还能遇上完全陌生的海上或地下事件", "w")], "STORE COAST"),
        ("第一次领宝物", "记得第一件很喜欢的宝物，你当时为什么留着？",
         [("看过它的词条，正好能接上想法", "b"), ("它的样子一眼就记住了", "a")], "SHIELD REWARD"),
        ("从天使到大天使", "回想看过两种天使的面板，哪点更有意思？",
         [("能记住图鉴里这一组不同外形", "c"), ("有理由专门选其中一个继续培养", "g")], "ROSTER ANGEL"),
    ]),
    ("下一回还想做什么", "区分追到更久、探索地点和让新的基地成形。", [
        ("停在初月", "一局早早结束，你更愿意拿下一局来干嘛？",
         [("试着把原来的主城经营得更顺", "t"), ("看换个阵营会刷哪些地标", "w")], "STORE"),
        ("过月的奖励", "想起自己撑到新的月份，哪个理由值得重开？",
         [("再多坚持一阵，超过这局的天数", "k"), ("想拿另一件宝物，玩另一种搭配", "b")], "STORE REWARD"),
        ("回看地标", "下次出现陆上、海上与地下入口时，你最想多看哪个？",
         [("地下地图上的宝物店和地标", "w"), ("想留陆上，把主城多发展几步", "g")], "STORE CAVE SHOP"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AZURE999S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AZURE999_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录你在这趟999天冒险里对路线、宝物、养成与节奏的偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="azuredragon999steam", title="聖龍寶藏與999天生存", game_ids=["steam-2533940"],
    scope="Moyu Studio 2025年12月1日发行的 Steam Windows／macOS 本体。仅采用 Steam 本体可查的三选一地图、界面、日历和幻想故事。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文主名保留 Steam 商店写法聖龍寶藏與999天生存；简体检索建议圣龙宝藏与999天生存，英语 Azure Dragon's Treasure And 999 Days of Survival。",
        "以 Steam App 2533940 的实机和英文玩法栏校对，手机 TapTap 和 iOS 版另有渠道与系统；不用移动端专属扫荡或付费设计。",
        "个别语言的 Steam 简介与实机有出入，题目避开只出现在那段文字的职业剧情；场景为虚构游戏菜单和幻想地图，不给概率和真实作业指导。",
    ],
    modes=[dict(id='default', label="聖龍寶藏與999天生存 · Steam PC", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
