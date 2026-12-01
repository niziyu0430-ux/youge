from question_authoring import SIGNALS, pack


PREFIX = "TERRARUM496"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 本 App 简中正式页", "https://store.steampowered.com/app/3864100/_/?l=schinese", "official_store", "Windows、镇长、工匠与旅人、经营链、农舍、烹饪、技能卡和危险世界的叙事背景", "不从在线标签推定可登录"),
    reference("LAUNCH", "正式开服公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1830797770243990", "official_documentation", "正式 PC 发行、法兰家族、镇长和小镇循环", "限定该 Steam App"),
    reference("FARM", "官方 Steam 简中农舍画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3864100/256cb2216c4590e5b35f950738868799b1517c16/ss_256cb2216c4590e5b35f950738868799b1517c16.1920x1080.jpg?t=1779951957", "official_documentation", "我的庄园、农舍、作物网格、收取、家园", "不要求截图旧账号的级别"),
    reference("TOWN", "官方 Steam 小镇画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3864100/6426d5345512d7a8e4336ad54db0ed77ac721806/ss_6426d5345512d7a8e4336ad54db0ed77ac721806.1920x1080.jpg?t=1779951957", "official_documentation", "城镇大厅、加工厂、建筑等级、广场和装饰", "只用画面核到的部件"),
    reference("UNITS", "官方 Steam 角色与职业页", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3864100/dbd7dd885f6db6fd7fdb315ffcadc65a83e1d1d7/ss_dbd7dd885f6db6fd7fdb315ffcadc65a83e1d1d7.1920x1080.jpg?t=1779951957", "official_documentation", "名单网格、角色资料、职业页与属性筛选", "不要求概率、付费或竞技排名"),
    reference("KIT", "官方 Steam 装备打造菜单", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3864100/d78a3339eea99d2c83a14ec7198a889b27c759d9/ss_d78a3339eea99d2c83a14ec7198a889b27c759d9.1920x1080.jpg?t=1779951957", "official_documentation", "目录、执行角色、消耗材料、完成和已解锁配方", "不涉及实物打造"),
    reference("CARD", "官方 Steam 游戏卡片选择画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3864100/5014bc8f93b0f9df06482608f9df9344648ccb8a/ss_5014bc8f93b0f9df06482608f9df9344648ccb8a.1920x1080.jpg?t=1779951957", "official_documentation", "技能牌、费用、牌说明和不同颜色", "仅游戏内抽象属性"),
    reference("UPD", "Steam 8 月正式版更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1840944183773119", "official_documentation", "正式版天空花园及生产装饰、龙穴宝藏、技能卡等", "版本差异的精确数值不用"),
    reference("STATUS", "同 App 启动界面历史反馈", "https://steamcommunity.com/app/3864100/discussions/0/590687187988681819/", "firsthand_gameplay", "有玩家记录 Steam 客户端曾通知结束运营", "不是官方公开的全地区关闭声明"),
    reference("MG", "Miracle Games 运营渠道停运公告", "https://www.mguwp.com/LUMINES/news/4102", "official_documentation", "该运营渠道 2026-11-30 关服", "不以此判断另一地区、Steam 商店或移动端现状"),
    reference("BUILD", "Steam 默认 Windows 客户端分支", "https://steamdb.info/app/3864100/depots/", "community_reference", "Build 25848741 与默认推送日期", "分支存在不能证明服务器可用"),
]


SLOTS = [
    ("接下来的第一座建筑", "法兰领地从空地开始，生产和小城提振", [
        ("接手法兰家的领地，最初有地方做农庄，也有地方放加工。你先建设哪边？", "STORE LAUNCH FARM TOWN",
         [("先做能出作物的农庄", "g"), ("先给工匠安排加工的地方", "y")]),
        ("小镇的建筑还少，农舍也能种新一批。你先去哪？", "FARM TOWN STORE",
         [("到农舍把新一轮种上", "q"), ("回到镇里把城镇建设向前推", "b")]),
        ("站在城镇大厅边，想给镇里添一处东西。你选哪类？", "TOWN STORE",
         [("现在最缺的生产设施", "y"), ("让工匠日常更好安排的设施", "o")]),
    ]),
    ("庄园里能收了", "作物页、布局和箱子分配", [
        ("农舍提示能收取，镇上又有制作等材料。你先点什么？", "FARM KIT",
         [("先从农舍把作物收进来", "c"), ("先查制作缺的是哪样材料", "y")]),
        ("农舍仓库还留着一些果蔬，旁边可以再种一轮。你会先管什么？", "FARM STORE",
         [("先看看现有东西能不能交给工匠", "y"), ("先换种一批想收的新作物", "i")]),
        ("庄园有些作物已经能收，还有些在倒计时。你怎么做？", "FARM",
         [("先收完成的，安排下一轮", "q"), ("晚点一起回来，先忙小镇", "h")]),
    ]),
    ("工匠有自己的活", "接角色和分工", [
        ("刚来一位工匠，也有旅人能派出。你先在哪边花时间？", "STORE UNITS",
         [("打开名单，给新工匠找活", "o"), ("给准备出门的旅人安排一下", "w")]),
        ("你想多做一些食物，也想让材料加工不停。手上的工匠得先管一边，你怎么排？", "STORE TOWN KIT",
         [("先安排人到食物这条线", "q"), ("先把手里已有的加工任务补起来", "y")]),
        ("名单里有新角色了。你会先点开看什么？", "UNITS STORE",
         [("看他的技能，能接什么活", "y"), ("看头像、称呼和这个人的样子", "o")]),
    ]),
    ("镇里的生产页", "不同产业与有限时间", [
        ("木料这边有生意能做，种植线也能继续加。你今天先扩哪边？", "STORE TOWN FARM",
         [("让林业和加工接起来", "b"), ("先给庄园多开作物产量", "g")]),
        ("镇里一条加工线刚能用。你第一轮怎样排生产？", "STORE TOWN KIT",
         [("挑现在最着急的东西来做", "q"), ("先试一种以前没做过的东西", "i")]),
        ("几条产业都有收成，你开了镇里的界面。先看哪一项？", "STORE TOWN",
         [("看产出能不能对上眼下要的材料", "y"), ("确认广场旁边的几处建筑能不能再升", "b")]),
    ]),
    ("旅人出远门以前", "派遣、物品准备和探索地图", [
        ("工匠做出了食物，旅人可以出门。你会先做什么？", "STORE",
         [("先看看仓里能给他们带什么", "y"), ("点开可去的地方，决定走哪边", "w")]),
        ("一趟外出能带回镇上需要的材料，另一片还没去过。派遣暂时选一条，你选哪？", "STORE",
         [("选能补当前缺货的地点", "q"), ("派去没走过的地方看看", "w")]),
        ("旅人带东西回来时还有新地图。你通常先处理什么？", "STORE",
         [("把刚拿回的物资交给镇里", "y"), ("先安排下一趟探索", "w")]),
    ]),
    ("卡和打造怎么选", "虚构游戏配置和菜单阅读", [
        ("装备打造页开了两个能做的东西。你先按什么挑？", "KIT STORE",
         [("给目前最缺装备的人做一件", "o"), ("试试刚解锁的配方", "i")]),
        ("技能牌有不同的点数和说明。你会怎么挑一张先看？", "CARD STORE",
         [("先看点数少的，留余量好搭", "y"), ("先看没用过的牌能做什么", "i")]),
        ("准备一趟外出，能先改技能牌，也能去看装备打造。你先动哪边？", "CARD KIT STORE",
         [("先看看牌能不能换得顺手", "b"), ("先把工匠能做的装备安排上", "q")]),
    ]),
    ("建设还是好看", "城镇建筑、庄园视图、生产装饰", [
        ("城镇大厅周围已经盖了几座建筑。你还想动哪块？", "TOWN STORE",
         [("把常用的生产建筑补起来", "y"), ("把广场旁的样子布置得顺眼", "a")]),
        ("建筑出现可升级提示，另一块还空着。你先做什么？", "TOWN STORE",
         [("先升今天用得多的那座", "q"), ("先在空区添一种新功能", "b")]),
        ("已经能选一些会影响产出的城堡装饰。你先对照什么？", "UPD TOWN",
         [("先看说明，挑能帮到产业的", "y"), ("试试和城堡放在一起的样子", "a")]),
    ]),
    ("这趟事情怎么收个尾", "玩家在主镇和外出间切换", [
        ("田里有东西可收，旅人的外出画面也有新消息。你通常先打开哪边？", "STORE FARM",
         [("先回庄园把这一轮整理完", "q"), ("看看镇外带来了什么新消息", "w")]),
        ("镇里的配方页有一项快就绪，名单里也有新面孔。你这时先管哪边？", "KIT UNITS",
         [("看制作还差什么", "y"), ("看看谁能来帮镇里做事", "o")]),
        ("准备补镇里缺的材料时，发现龙穴宝藏页也能看了。你先看哪边？", "STORE UPD",
         [("材料是眼下要用的，先去探索", "q"), ("先看龙穴多了什么收获", "c")]),
    ]),
    ("回想开始当领主", "首城、人物和扮演的回顾", [
        ("刚当上镇长那阵，什么最让你有接手领地的感觉？", "STORE LAUNCH",
         [("先来了一位能干活的人", "o"), ("第一座自己安排的建筑落下去", "b")]),
        ("第一次让工匠和旅人都找到事做以后，你更愿意说哪件？", "STORE UNITS",
         [("有人在镇里真的忙起来了", "o"), ("镇外也有人在帮家里找需要的东西", "w")]),
        ("想起最初的庄园，哪块画面最清楚？", "FARM STORE",
         [("农舍旁边能收的一片地", "a"), ("我的仓库头一次装进一批东西", "c")]),
    ]),
    ("工匠和旅人怎么接", "体会经营循环、派遣回来与奖励", [
        ("你的工匠和旅人有了来回配合。哪种反馈更让你记得住？", "STORE",
         [("工匠的饭和道具能给外出帮忙", "b"), ("旅人把缺的东西带回小镇", "g")]),
        ("第一次见一个工匠开始真正做事，你更留意什么？", "STORE KIT",
         [("这人本身有什么擅长的", "o"), ("镇里现在多出了一步产出", "y")]),
        ("玩了一段后，生产做出过东西，旅人也带回过宝物。更想留住哪一种？", "STORE KIT",
         [("我一步步安排做出的那件", "b"), ("没想到会在外头找到的那件", "c")]),
    ]),
    ("看自己的小镇", "具体回看、基础派遣和画面变化", [
        ("回镇后看城镇大厅那一片，你更难忘什么？", "TOWN STORE",
         [("好多房子慢慢挤到一起", "a"), ("各块地方终于有自己的用处", "y")]),
        ("记住最早的一趟镇外探索，是因为什么？", "STORE",
         [("看到和小镇完全不同的地方", "w"), ("回来时东西正好帮镇里周转", "y")]),
        ("给没玩过的人看一眼角色页，你会怎么讲？", "UNITS STORE",
         [("先点开一个我最喜欢的人", "o"), ("先讲工匠和旅人能各做什么", "y")]),
    ]),
    ("最像旅人日记的一页", "游戏记忆中的庄园、人物与城镇", [
        ("回头看当时的《旅人日记》小镇，最愿意保存哪一张画面？", "TOWN FARM",
         [("最初的那间农舍和一片田", "h"), ("已经有不少设施的城镇广场", "a")]),
        ("这档里做成一件装备时，什么让你想把画面多留一秒？", "KIT STORE",
         [("材料攒了几次，终于能做出来", "g"), ("太适合队里我常用的那个人", "o")]),
        ("看完一轮卡片和派遣，你最记得一件什么？", "CARD STORE",
         [("一张卡图和其他几张都不一样", "a"), ("旅人走出去，再给镇里带东西回来", "r")]),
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
            'interpretation_boundary': "官方 Steam 在线服历史发行可证；同 App 玩家曾记录启动内的 9-21 终止通知，Miracle Games 另一渠道运营方公告 11-30 停服。Steam 分支与在线人数只能证实客户端仍存在，不能证明各地区服务器的游戏功能现可登录。只写实际发行期 Windows 小镇、农舍、卡片、工匠、旅人、生产和美术；国服手机更新、外服付费抽取、公会时限和非官方服务均非条件。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.tales-of-terrarum-steam-pc", "旅人日记", ["steam-3864100"],
    "《旅人日记》（Tales of Terrarum／Traveler’s Diary）为 Electronic Soul、CYSTUDIO 的 Steam App 3864100 原生 Windows 官方简中客户端，正式 PC 开服为 2026-04-28 02:01 UTC、商店当地 04-27。核 10-13 的默认客户端 Build 25848741；题包用于对这款已正式运营过的 PC 版回顾和重演脑中选择。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("官方简中商店同时写 Francz 家族，Steam 官方简中发行稿使用法兰家族，题面用后者。",
           "地名、人物和建筑优先来自同 App 公开简中画面。晚段天空花园或龙穴场景保留第一轮种田、工匠和基础角色面板作为替换。",),
)]
