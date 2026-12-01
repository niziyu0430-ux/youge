from question_authoring import SIGNALS, pack


PREFIX = "DEEP475"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "官方 Steam 简中游戏说明", "https://store.steampowered.com/app/2871520/Deep_Dish_Dungeon/?l=schinese", "official_store", "简中名称、Windows 公开版、营地、食谱加成、单人、两位好友。", "正式版而非独立试玩。"),
    reference("release", "Raw Fury 正式发售公告", "https://rawfury.com/deep-dish-dungeon-now-available/", "official_documentation", "走廊、房间、营地建造、大餐、谜题、Windows。", "上市与基础玩法。"),
    reference("version", "Steam 正式版公共分支", "https://steamdb.info/app/2871520/depots/", "community_reference", "公版 26732908 和 PC 发行身份。", "不使用预览分支。"),
    reference("p66", "开发者 1.0.66.0 公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849827110428088", "official_documentation", "发光蘑菇、水闸把手、电梯、背包滚动方向、复活点设置、木薯和薄饼、玉米、拆水罐得到黏土。", "不需要记补丁新增数值。"),
    reference("p60", "开发者 1.0.60.0 公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847920302238512", "official_documentation", "地牢中镐的升级、蘑菇池、箱子、水位与水壶。", "只取公开已有的对象和场景。"),
    reference("p51", "开发者增加工作台配方公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114035541", "official_documentation", "工作台可制作镐、出生点旁的营地、神庙。", "不写锤子升级或实际工艺。"),
    reference("p50", "开发者背包改动公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114028126", "official_documentation", "背包、宝藏目录、摇头幅度设置、钩类制作、初始下水道火把托、玉米和果品。", "按后续公版沿用的机制写，不引用旧数值。"),
    reference("cook", "Steam 作者 aV 正式版烹饪实机指南", "https://steamcommunity.com/sharedfiles/filedetails/?id=3820905761", "firsthand_gameplay", "烤架、食物篮、锅、烹饪台和后续炉具，可选第三格发光蘑菇。", "精确属性及旧版配方绕开。"),
    reference("begin", "Steam 玩家 Calico-Jack 实玩笔记", "https://steamcommunity.com/sharedfiles/filedetails/?id=3829935081", "firsthand_gameplay", "钥匙门与工具门、苹果和普通蘑菇、烹饪台的已学食谱、后期烤炉能做面包或派。", "仅作官方基础环节的补充。"),
    reference("tips", "Steam 玩家 Zaakvaska 实玩笔记", "https://steamcommunity.com/sharedfiles/filedetails/?id=3819420945", "firsthand_gameplay", "蓝色发光蘑菇、初始营地躺具、皮革和工作台，以及拆虚构家具回收。", "不写战斗、现实操作和具体工艺。"),
    reference("treasure", "Steam 作者 Leclercq 成就实机图文", "https://steamcommunity.com/sharedfiles/filedetails/?id=3833184961", "firsthand_gameplay", "中央大厅屋梁金币和金像、初期房顶金护符、三钥门、地穴营地。", "属于可选收集，主问不要求通关。"),
    reference("gems", "Steam 玩家 Kondr 的宝物实机图文", "https://steamcommunity.com/sharedfiles/filedetails/?id=3822394196", "firsthand_gameplay", "大水闸金块、用火把架触发的隐藏墙、金像或金币的高处位置。", "只把它们当成虚构的观察场景。"),
    reference("statue", "Steam 玩家分享的六尊陶土石像实机图", "https://steamcommunity.com/sharedfiles/filedetails/?id=3821449589", "firsthand_gameplay", "石像、模具、六个底座，以及场内可直接发现的雕像。", "不照搬移动答案和工艺数量。"),
    reference("open", "前期营地与首门的实玩记录", "https://deepdishdungeonhub.wiki/zh-cn/guide/beginner-guide/", "community_reference", "早期营地、篝火、主要厅堂、上方的门和第一把小钥匙。", "留意不同版本配方变化。"),
]


SLOTS = [
    ("头一次回来停火边", "比较初期物资管理与立即推进。", [
        ("第一次回篝火，包里有苹果和蘑菇。下一段还没逛，你先做什么？", "store cook begin",
         [("用烤架做点吃的再出发", "h"), ("先看看前面的门，等会儿再烤", "w")]),
        ("烤架做好了，手上只够先烤一样。你先烤什么？", "cook begin",
         [("先烤苹果，试试基础料理", "i"), ("先烤蘑菇，看加成怎么变", "p")]),
        ("回枢纽发现背包塞满了。你先处理哪部分？", "p50 cook",
         [("把食材归到营地篮子里", "y"), ("把捡来的道具分出来，看还有啥能用", "c")]),
    ]),
    ("营地添哪一件", "用不同建造路线衡量应急、储备和长期进展。", [
        ("营地有篝火，也攒到几样建材。你先造什么？", "store cook",
         [("先弄个篮子，回来有地方放吃的", "y"), ("先架起烤架，下次走之前烤一点", "g")]),
        ("拾到第一块皮革，你想用在什么地方？", "tips cook",
         [("先留给做工具的工作台", "b"), ("先留作换背包的材料", "y")]),
        ("带回一口铁锅后，你准备先做什么？", "cook",
         [("先用锅试一道汤", "i"), ("先把锅留下，整理营地再试", "y")]),
    ]),
    ("一锅新东西", "食谱中的确切食材和可选槽营造清楚的取舍。", [
        ("锅里已有两份料，手边还有发光蘑菇。你会把它加进第三格吗？", "cook p66",
         [("加进去，试试料理发光的效果", "i"), ("留着蘑菇，先做平常的汤", "y")]),
        ("烹饪台刚解锁。你想先看它哪一块？", "cook begin",
         [("先翻学过的菜谱，看看还能做什么", "p"), ("先用手上的几样材料试一个", "i")]),
        ("烤炉有了，你会先烤哪样？", "begin",
         [("先烤面包，熟悉新炉子", "t"), ("先看看能不能做一道派", "c")]),
    ]),
    ("营地外的第一条路", "区分跟着明确入口走和返回准备。", [
        ("开局见到第一道锁着的门，背包里还没钥匙。你先往哪找？", "open",
         [("到高处看看有没有落着小钥匙", "p"), ("回营地一趟，顺路看看有没有其他路", "w")]),
        ("初始下水道边有火把托。你走过去会做什么？", "p50",
         [("留意墙上火把的位置再往前", "a"), ("先顺着眼前的路看看通到哪", "g")]),
        ("出了刚开过的第一道门，看到高处似乎有箱子。你怎么安排？", "treasure",
         [("记住箱子，下趟带好钩再来", "c"), ("先把这次开的路往下走", "w")]),
    ]),
    ("关口的下一步", "用可见机关、路线和模具测先看还是先试。", [
        ("到了水闸边，手里拿着游戏里的水闸把手。你接着做什么？", "p66 p60",
         [("留在水闸边试一试机关", "p"), ("先看看水闸附近还有哪些路", "w")]),
        ("没凑齐三把钥匙就见到那扇大门。你接下来想去哪？", "treasure",
         [("先找钥匙模具，记得回来", "q"), ("这趟先逛没去过的通道", "w")]),
        ("刚到中央大厅，往上能看到木架。你先做什么？", "treasure",
         [("往上看，看木架有什么", "c"), ("先找能继续前进的门", "g")]),
    ]),
    ("留在地图还是把东西带走", "在营地、展品和回收之间比较探索与整理。", [
        ("走到大厅木架上，刚找到一箱金币。你接下来会做什么？", "treasure p50",
         [("带回营地，再看宝藏目录", "c"), ("留在上面，看看别的木架", "w")]),
        ("你见到一处远离主营地的旧箱子。拿完东西以后，你会怎么处理？", "tips p50",
         [("留着，回来时好认路", "w"), ("用游戏建造菜单拆掉，回收点建材", "b")]),
        ("见到六个小雕像的底座时，还差几尊。你想先干什么？", "statue",
         [("先看看现场还摆了哪些雕像", "w"), ("先回去看模具和手头材料", "y")]),
    ]),
    ("奇怪的道具与房间", "处理同一次探索里的小发现或下一个目标。", [
        ("捡到蓝色发光蘑菇，你拿着它走到早期营地。你想先看看什么？", "tips p66",
         [("让蘑菇亮一会，看看临近床铺", "i"), ("先收起来，回去做手头的事", "q")]),
        ("在水闸房抬头看见一个小洞。你会怎么处理？", "gems p66",
         [("先看看上面是不是藏着东西", "c"), ("先解决面前水闸，再考虑高处", "p")]),
        ("准备出营地时发现背包格子不够。你会先带上什么？", "p50 cook",
         [("带能吃的，其他东西下趟拿", "h"), ("先带做工具的材料，探到地方再说", "b")]),
    ]),
    ("出发前怎么安排", "用真实界面和协作分工，对照单人体验。", [
        ("滚背包老是转反时，你会先做什么？", "p66",
         [("到设置把背包滚动方向改了", "y"), ("先照原来的设定把这一趟走完", "t")]),
        ("你和朋友同到营地，一个人刚收来食材。你准备怎么分工？", "store release cook",
         [("我留下试菜，他先去看前面", "o"), ("一起做完料理，待会儿一起走", "h")]),
        ("开到前期营地了，你打算先试点什么？", "store p50",
         [("看一眼设置，把镜头晃动关小", "y"), ("先往下水道走一段再说", "f")]),
    ]),
    ("最有营地感的一刻", "用可见营地物件与食谱回忆建立偏好。", [
        ("记得第一次在篝火旁做吃的，哪一幕最清楚？", "store cook",
         [("把苹果或蘑菇摆上烤架", "h"), ("站在锅边试出第一道汤", "i")]),
        ("你回想营地时，先记起什么？", "p50 cook release",
         [("有个篮子能放刚带回的吃的", "y"), ("几个人绕着同一堆篝火准备出门", "o")]),
        ("第一次翻烹饪台的菜谱，你觉得哪部分最有意思？", "cook begin",
         [("找到以前试过的做法", "c"), ("看到以前没做过的搭配", "i")]),
    ]),
    ("还记得哪处机关", "在早期路径、水闸和可选谜题中各自回顾。", [
        ("首道锁门卡住你时，后来哪部分印象最深？", "open",
         [("发现钥匙原来要往高处找", "p"), ("终于把回营地的路认熟", "w")]),
        ("回想水闸房，你还记得什么？", "p66 gems",
         [("第一次找到水闸的把手", "p"), ("抬头才看到有藏东西的小洞", "c")]),
        ("拼小雕像那间屋子，有什么让你记得更牢？", "statue",
         [("找现成雕像和模具的过程", "w"), ("把做好的像摆到一个个底座上", "b")]),
    ]),
    ("哪次收集最值", "回忆一件明确宝物、一种道具或目录体验。", [
        ("大厅高处有金币，也有金像。你更记得找到哪件？", "treasure gems",
         [("木架上那箱金币", "c"), ("高处的金色雕像", "a")]),
        ("想起第一道门上头的金护符，你更在意哪部分？", "treasure",
         [("刚开始路过时居然没看到", "w"), ("过后带上钩再回来拿到它", "g")]),
        ("第一次拿到蓝色蘑菇，留下的印象是什么？", "tips cook p66",
         [("拿在手里，营地都亮了一点", "a"), ("加进汤里还能换出新效果", "i")]),
    ]),
    ("回想自己走的地牢", "用有可替代的进展记忆区分互助、补给、摸索。", [
        ("别人问这游戏什么地方最像探险，你会说哪段？", "store open treasure",
         [("在大厅到处看看有没有新门", "w"), ("终于找着钥匙，能推开第一道锁门", "g")]),
        ("一趟回来包里装满东西，你最怀念什么？", "store p50 cook",
         [("把新发现的物件归到各自位置", "y"), ("先去点着的火边做点吃的", "h")]),
        ("重想一次出发前的准备，你更怀念哪种玩法？", "store cook release",
         [("自己决定带什么和逛哪条路", "r"), ("和朋友在同一个营地换吃的", "o")]),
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
            'interpretation_boundary': "问题只使用虚构地牢地图、摆放和建造菜单、道具属性、收集、食谱及游玩设置。联机场景都可换成各自的单人题。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.deep-dish-dungeon", "深馅地牢", ["steam-2871520"],
    "Behold Studios 与 Raw Fury 的 Steam Windows《深馅地牢》（App 2871520），正式版于 2026-10-13 发售，采用正式默认 Build 26732908 / 1.0.66.0。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("优先使用开局营地、烤架、枢纽和探图作为无需通关的替换题。",
           "指南里的试玩、过时数值、真实烹饪或角色伤害操作均不用于题面。",),
)]
