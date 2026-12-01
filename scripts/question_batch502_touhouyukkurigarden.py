from question_authoring import SIGNALS, pack


PREFIX = "YUKKURI502"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 正式简中商品、玩法和发行", "https://store.steampowered.com/app/5159730/Touhou_Garden_of_the_Yukkuri/?l=schinese", "official_store", "Windows、免费、三个花园、日夜、玩具、食品、技能卡、外观和联机", "不把限时活动或收费包变成前置"),
    reference("PATCH", "开发者 1.1 正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849458702686316", "official_documentation", "正式加入守矢神社钓鱼、红魔馆种植、永远亭采集、收纳与入口换园", "不引用异常或区域互越"),
    reference("EARLY", "开发者 1.0.2 正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1846018067938054", "official_documentation", "面团和园子是本体开局资源、单人速度开关", "不复现已解决的损档情况"),
    reference("GARDEN", "Steam PC 首发园子实机图", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5159730/479139cf862fd365ac04011b6813d3b837608da8/ss_479139cf862fd365ac04011b6813d3b837608da8.1920x1080.jpg?t=1791545460", "official_documentation", "森林、园水边、花园的馒馒来和玩家", "不猜图中未命名角色"),
    reference("DUSK", "Steam PC 夕阳和游戏玩具画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5159730/82b9625d7e996962d95b5d7fc9220b5f69107d6b/ss_82b9625d7e996962d95b5d7fc9220b5f69107d6b.1920x1080.jpg?t=1791545460", "official_documentation", "活动场景、球、夕阳与馒馒来", "只用正常画面"),
    reference("LOOK", "Steam PC 正式打扮列表画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5159730/2b1ab0eae00315321c103b93c57740d8590c5722/ss_2b1ab0eae00315321c103b93c57740d8590c5722.1920x1080.jpg?t=1791545460", "official_documentation", "草帽、饰品预览、转动、颜色形状", "不用猜简中弹窗措辞"),
    reference("SHOP", "Steam PC 游戏商店实机", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5159730/88b0754d7671c54686f4bdaf18356abf55c65943/ss_88b0754d7671c54686f4bdaf18356abf55c65943.1920x1080.jpg?t=1791545460", "official_documentation", "采购、出售、管理和转移馒馒来", "不把游戏店当付费商城"),
    reference("BUILD", "Steam Windows 默认分支", "https://steamdb.info/app/5159730/depots/", "community_reference", "正式 Build 26681758", "只认默认发行范围"),
]


SLOTS = [
    ("园子里先做啥", "自己的第一只馒馒来和熟悉地图", [
        ("第一次来花园，刚见到自己的馒馒来。你先做什么？", "STORE GARDEN",
         [("在它附近看一会儿", "o"), ("先沿着园子的路转转", "w")]),
        ("有一只已经养着了，手边还能拿游戏面团。你会先玩哪边？", "EARLY STORE",
         [("先照看现有的小家伙", "o"), ("再看看新馒馒来会是什么样", "i")]),
        ("从入口进到花园，你这会儿没定要做什么。先往哪边？", "STORE GARDEN",
         [("直奔待在园中的馒馒来", "o"), ("先看看这个园子能走到什么地方", "w")]),
    ]),
    ("平时想放食物还是玩具", "日常互动和食品类别", [
        ("手里能给馒馒来拿吃的，也能拿玩具。你这一会儿先拿什么？", "STORE GARDEN DUSK",
         [("先给它拿一份食物", "o"), ("带个玩具去逗逗它", "h")]),
        ("想在园里试一样新东西，你会怎么从已有的物件里挑？", "STORE DUSK",
         [("先换个它还没碰过的玩具", "i"), ("看看另一种食物有什么反应", "p")]),
        ("花园里没人催你。你想陪馒馒来做哪件小事？", "STORE DUSK",
         [("拿球，看看它会怎么玩", "h"), ("去换份吃的带回来", "o")]),
    ]),
    ("换个样子再出门", "外观生成和小游戏下的预览", [
        ("想给馒馒来换个样子。你先改头发，还是试一件饰品？", "STORE LOOK",
         [("换个发型，整个脸都看看", "a"), ("先试一件喜欢的饰品", "b")]),
        ("打扮页看中一顶草帽。你接下来会做什么？", "LOOK STORE",
         [("转转预览，看看侧面合不合", "a"), ("看看还有哪些帽子可以对比", "c")]),
        ("脸部也能改。你比较想先动哪儿？", "STORE LOOK",
         [("先从眼睛和嘴开始", "a"), ("先从颜色和发型开始", "i")]),
    ]),
    ("在商店看清要什么", "采购、管理和开放的仓库", [
        ("店里能买物品，也能看你手上的馒馒来。你进去先开哪边？", "STORE SHOP",
         [("找一件今天想拿来玩的东西", "c"), ("看看现有馒馒来的状态", "y")]),
        ("买完后手上东西多出来。新版本有仓库，你先理哪边？", "PATCH SHOP",
         [("先去找仓库里收进的东西", "y"), ("先用现在背包里用得上的", "q")]),
        ("店里同时有食品和配饰。你的游戏点数先给哪一样？", "SHOP LOOK STORE",
         [("买吃的，等会儿就带回去", "o"), ("添一样外观，试试新搭配", "a")]),
    ]),
    ("从一个园子到另一个", "入口切园的可见取舍", [
        ("站在园子出口，能直接换一座园。你当下想怎么走？", "PATCH STORE",
         [("留着，把这片园逛一遍", "q"), ("换一个园子看看", "w")]),
        ("守矢神社水边可以钓鱼，你平常也喜欢逛园。到了那里先做什么？", "PATCH GARDEN",
         [("走到岸边，开始钓一会儿", "h"), ("先找还没走过的路", "w")]),
        ("一趟只能先去一个地方。红魔馆能种东西，永远亭能派去竹林。你想先去哪边？", "PATCH STORE",
         [("红魔馆，看看能种哪些东西", "b"), ("永远亭，安排一次竹林采集", "w")]),
    ]),
    ("回来以后有些东西到手", "实装领回、采集与不依赖联网的情境", [
        ("自己的园里玩过一会儿，身上还有没用的玩具和饰品。你先拿哪类出来？", "STORE LOOK DUSK",
         [("给馒馒来换一样身上的", "a"), ("先拿一样能在园子里玩的", "h")]),
        ("在红魔馆种的一批果子熟了，园子仍能继续逛。你先做什么？", "PATCH STORE",
         [("看看这批果子是什么效果", "p"), ("先去看馒馒来在园里做什么", "o")]),
        ("从永远亭竹林回来了一个馒馒来。你想先打开哪一页？", "PATCH SHOP",
         [("查看带回的东西", "c"), ("先看它的状态和变化", "g")]),
    ]),
    ("同一个地方换了时间", "真实日夜和现场风景", [
        ("太阳快落了，你还在自己的花园。你会先做什么？", "STORE DUSK",
         [("等等看馒馒来入夜会做什么", "o"), ("先留在自己熟悉的地方陪它玩", "h")]),
        ("园里白天走得熟，到了晚上看起来换了样子。你接下来想去哪块？", "STORE GARDEN DUSK",
         [("回白天去过的那处对照一下", "p"), ("去白天没来得及看的那一边", "w")]),
        ("快离开这座园子时，天色在变。你喜欢怎么接？", "STORE PATCH DUSK",
         [("站一会儿，把这里的变化看完", "a"), ("现在就从入口换座花园", "w")]),
    ]),
    ("自己走还是让朋友看", "有单人体验的社交取舍", [
        ("布置好一只馒馒来，自己的花园还能随便逛。你会先做什么？", "STORE LOOK",
         [("先在自己的园子里看看它", "h"), ("继续琢磨另一套什么样好看", "b")]),
        ("你能访问朋友的花园，也能请对方过来。用哪种方式看看谁的馒馒来？", "STORE",
         [("去看看朋友养的和园子", "o"), ("让朋友来看看我自己的", "r")]),
        ("和朋友联机时能交换东西。手里有一件还有点舍不得，你怎么选？", "STORE SHOP",
         [("保留给自己的馒馒来", "y"), ("问朋友愿不愿用别的换", "o")]),
    ]),
    ("记住第一只", "回顾陪伴的视觉和小反馈", [
        ("想起自己第一只馒馒来，你最早会说到什么？", "STORE GARDEN LOOK",
         [("它眼睛和嘴的样子", "a"), ("陪着它绕花园的时候", "h")]),
        ("在自己的园子做过玩具互动之后，什么最容易记住？", "STORE DUSK",
         [("小东西真跟着我动起来", "o"), ("玩具和园子摆在一起的样子", "a")]),
        ("第一次切掉原来的发型，什么最让你想再试？", "LOOK STORE",
         [("原来能把它变得这么像自己想的", "r"), ("还有一串看上去完全不一样的饰品", "i")]),
    ]),
    ("哪座园子更有印象", "日夜、颜色和场景点的回顾", [
        ("你在一座花园多待了一会儿。最愿意留住什么？", "STORE GARDEN DUSK",
         [("这片园水边或角落的颜色", "a"), ("馒馒来会跟着游戏时刻换一种状态", "o")]),
        ("园子天色转成夕阳时，你更愿把镜头留给哪儿？", "STORE DUSK",
         [("园子的天色和地面", "a"), ("自己那只馒馒来当时的样子", "o")]),
        ("用 1.1 新增的钓鱼、种植或采集中任一项后，你先想起什么？", "PATCH",
         [("花园不只是走来走去，还能做点事", "b"), ("每座花园有不同事情可以逛", "w")]),
    ]),
    ("商店和背包留下什么", "回顾已买物品、好奇或者实用", [
        ("攒下几件能在园里用的东西时，你对哪种更有感情？", "STORE LOOK SHOP",
         [("特意挑给一只馒馒来的装扮", "r"), ("终于给日常补齐的一组物件", "y")]),
        ("在商店看中一件东西后，最让你想赶快回园的是什么？", "SHOP STORE",
         [("可以看看馒馒来碰到它怎么反应", "o"), ("这类东西居然还能凑出别的效果", "i")]),
        ("整理过一次仓库和背包，你觉得什么最对胃口？", "PATCH STORE",
         [("想用的东西不怕丢在外面", "y"), ("攒下两眼就能认出来的一批东西", "c")]),
    ]),
    ("提到这款东方同人", "玩家怎样记住和分享一个园子", [
        ("朋友问你《东方馒馒来花园》是什么，你会先讲哪点？", "STORE GARDEN LOOK",
         [("能自己捏一只头圆圆的小家伙", "r"), ("能在幻想乡的花园慢慢走", "h")]),
        ("单人在花园里闲下来以后，哪件事最让你还想来一次？", "STORE GARDEN",
         [("看看今天馒馒来会怎样待着", "o"), ("还有别的地方没绕到过", "w")]),
        ("已经互访过一次花园的话，什么比较有印象？", "STORE",
         [("看见别人家的小家伙长什么样", "o"), ("两边园子的景色能自己对照", "w")]),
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
            'interpretation_boundary': "题包以本体三个 3D 花园、馒馒来外观、玩具、日夜、商店、1.1 收纳、守矢神社钓鱼、红魔馆种植、永远亭采集为主。选填的访客场景有单人替题，不要求资料包、当期活动或联机。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-garden-of-the-yukkuri", "东方馒馒来花园", ["steam-5159730"],
    "Steam 5159730《东方馒馒来花园》（Touhou Garden of the Yukkuri／東方ゆっくりガーデン），Bar Holographic Otaku、东游鉴的原生 Windows 免费简中正式版，2026-10-09 发行，公开 1.1／Build 26681758（2026-11-15）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("馒馒来是游戏内虚构的圆脑袋角色，互动依据游戏画面。",
           "颜色、饰品、食物、角色行为和游戏库存均用对应 PC 实机或正式更新核实。",),
)]
