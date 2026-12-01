from question_authoring import SIGNALS, pack


PREFIX = "WOLFS"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中正式本体", "https://store.steampowered.com/app/1331210/?l=schinese", "official_store", "雨城、牛仔、杜克、尖刀·花豹、多米尼克·暗影、六处地点、机库和零工。", "只用 Windows 本体，商店内的不同合集不计为同作品。"),
    reference("BUILD", "SteamDB PC 公开构建", "https://steamdb.info/app/1331210/depots/", "community_reference", "9200946、正式公有分支日期。", "Steam 数据镜像，不用于玩法。"),
    reference("LAUNCH", "Raw Fury 正式发售公告", "https://rawfury.com/wolfstride-out-now/", "official_documentation", "Cowboy、三人关系、终极金神杯、原作的叙事。", "不用另售剧本内容。"),
    reference("DEMO", "OTA IMON 官方演示城市实机", "https://www.youtube.com/watch?v=Z42TC37so1E", "official_documentation", "城市市场、零工小游戏、角色交谈的游戏流程。", "发布前演示只用该片段与正式版实玩一致的内容。"),
    reference("ACH", "Steam 官方本体成就", "https://steamcommunity.com/achievements/1331210", "official_documentation", "找齐猫、章次和虚拟模式有独立进度。", "不要求刷成就或第三方榜单。"),
    reference("GUIDE", "Yannn 中文 2023 Windows 实玩", "https://steamcommunity.com/sharedfiles/filedetails/?id=2995671614", "firsthand_gameplay", "滋滋和找猫、LTL 医院、午夜骑手、机库，送货成绩、小内和杜特解锁。", "只引用实际场景、提供者和界面，避开其他挑战技巧。"),
    reference("PCG", "PC Gamer Windows 实玩", "https://www.pcgamer.com/wolfstride-review/", "firsthand_gameplay", "63 个游戏日、城内移动到机库、Peepoo、人物对白、黑白美术及爵士气质。", "仅用人物体验与当日选择。"),
    reference("TBL", "Turn Based Lovers 的 2021 PC 实玩", "https://turnbasedlovers.com/review/wolfstride-review/", "firsthand_gameplay", "滋滋在废品场、自行车送货、Peepoo 与花豹在机库。", "Crapyard 以废品场的中文意思呈现，游戏内名字可能译作粪品场。"),
    reference("RPG", "RPGFan 的实玩画面与评测", "https://www.rpgfan.com/review/wolfstride/", "firsthand_gameplay", "自行车送货、夸张收件箱、动画和角色语音。", "不推定有游戏外收藏本或相册。"),
]


SLOTS = [
    ("雨城先去哪", "从每日开放的地点选择人物、零工或回机库。", [
        ("多米尼克出机库了，地图上废品场和其他街区都能去。你先去哪里？", "STORE PCG TBL",
         [("先去废品场见人，听听那边的新情况", "o"), ("先绕到没怎么走过的街区", "w")]),
        ("这天待办不多，忙完还离机库很远。你想怎么结束一天？", "PCG STORE",
         [("回机库，好推进到下一天", "q"), ("在城里再走一段，听听遇见的人怎么说", "o")]),
        ("雨城刚开了另一处地点，去机库也还有对白。你想先看哪边？", "STORE PCG DEMO",
         [("先看没探过的地方", "w"), ("先去机库，把熟悉的几个人再见一见", "r")]),
    ]),
    ("骑车送货打零工", "通过见过的游戏内送货画面和成绩使用闲暇。", [
        ("废品场的自行车送货能做了，手头也够过一天。你打算现在接吗？", "TBL GUIDE",
         [("接一轮，试试送货的节奏", "t"), ("今天先沿主线走，等缺钱再做", "q")]),
        ("刚玩完送货，成绩不太好，街上还有别的地方能去。你做什么？", "GUIDE RPG STORE",
         [("再骑一趟，看看自己能不能提高", "k"), ("先离开，走一下雨城的新街区", "w")]),
        ("这趟零工刚结钱。你会马上接另一单，还是先去机库？", "STORE GUIDE PCG",
         [("再做一单，把计划的预算先攒足", "y"), ("去见杜克，看看现在能怎么修牛仔", "g")]),
    ]),
    ("机库里的牛仔", "以游戏内数值支出辨别配置、成长和周转偏好。", [
        ("杜克的机库有维修也有升级，预算只够先做一项。你选哪个？", "STORE LAUNCH",
         [("先修熟悉的旧部件，把牛仔状态补好", "g"), ("先换上新部件，看看这架机甲怎么变", "b")]),
        ("某件新部件能买了，但下次还要整备牛仔。你怎么花这笔钱？", "STORE PCG DEMO",
         [("先留着钱，给下一次整备留余地", "y"), ("装上新件，看看菜单发生什么变化", "i")]),
        ("牛仔的整备页刚打开，花豹在旁边。你更想先做什么？", "STORE LAUNCH TBL",
         [("把当前的部件都看一遍，再决定要动哪项", "b"), ("去找花豹聊聊，想看他对现在那架牛仔的想法", "o")]),
    ]),
    ("滋滋的猫", "在游戏具体收藏支线、回城选择和第一阶段任务之间作取舍。", [
        ("滋滋在废品场提到找猫。你今天还有件正事，你怎么排？", "GUIDE TBL ACH",
         [("先逛一圈，把路上遇到的猫找出来", "c"), ("先按今天的安排走，有空再帮滋滋", "q")]),
        ("找猫时正好路过午夜骑手，机库那边也有猫。你先去哪头？", "GUIDE ACH",
         [("先留在这边，把没找过的地方看完", "c"), ("先回机库，顺路看看熟悉的角落", "r")]),
        ("还没接到猫的支线，雨城又开了一条路。你这回怎么过？", "STORE PCG",
         [("慢慢走一趟，看会不会碰到新面孔", "w"), ("先去机库，接着把当前故事过完", "s")]),
    ]),
    ("解锁和钱一起花", "通过真实对话、蓝图与零工把资源投入和关系对照。", [
        ("跟杜特来往能开蓝图。现在另有一处打工点，你想先忙哪件？", "GUIDE STORE",
         [("去找杜特，接着看还能开哪些蓝图", "b"), ("先做零工，攒点再决定做哪项", "y")]),
        ("小内的好感打开了新的维修选项。你会现在用，还是等等？", "GUIDE STORE",
         [("现在用，想知道牛仔的变化", "f"), ("保留钱，先把已经可用的状态用下去", "y")]),
        ("牛仔刚接到手，下次花钱还没有安排好。你先去看哪一头？", "STORE LAUNCH PCG",
         [("在机库看看手头这架旧机甲缺什么", "g"), ("去雨城问问开了哪些零工", "q")]),
    ]),
    ("想先听谁说话", "用已证实的三人对话、教练机器人和地图相处选择。", [
        ("回到机库，Peepoo 和花豹都在。你想先听哪边？", "TBL PCG",
         [("问问 Peepoo 还知道什么新消息", "p"), ("先听花豹怎么跟这台机器说话", "o")]),
        ("雨城还有个新面孔能见，杜克还在机库。你先走哪个方向？", "STORE PCG LAUNCH",
         [("回机库，先听杜克对牛仔说了什么", "s"), ("去见新认识的人，想知道这地方还有谁", "o")]),
        ("同一段过场在眼前，已经知道能略过。你还会接着看吗？", "GUIDE PCG LAUNCH",
         [("看完，留意三个人的对话和表情", "s"), ("略过去，先回城市看当天能去哪", "q")]),
    ]),
    ("别的活动还是主线", "区分在虚构赛事界面留时间还是回到不同的日常。", [
        ("虚拟对战的通行证还有下一档，主线今天也有安排。你先开什么？", "ACH GUIDE PCG",
         [("去虚拟模式试试进度能不能涨", "k"), ("继续当日故事，先看三人下一步", "s")]),
        ("街上有个还没试玩的零工。你现在已经能回机库结束一天，要绕过去吗？", "STORE PCG DEMO",
         [("先试零工，看看这次小游戏是什么", "i"), ("回机库照原来的日程往下走", "q")]),
        ("还有一只猫没找到，下一场赛事也要准备。你今天先做完哪件？", "GUIDE ACH STORE",
         [("继续找猫，想把这块支线补完", "c"), ("回去办好牛仔当前这项整备", "y")]),
    ]),
    ("留在街区的几分钟", "在 PC 城市画面、地图探索和倒计时游戏之间取舍。", [
        ("从街上经过一块黑白招牌，旁边又是下一个开放地点。你会先怎么逛？", "STORE PCG RPG",
         [("停下来把这条街的画面看一遍", "a"), ("去新开地点，想看看下一条街", "w")]),
        ("第一次送货那段有会动的信箱。你愿意为哪件事再玩这项零工？", "RPG TBL GUIDE",
         [("练一遍，在倒计时里多送几件", "t"), ("再看看路上这些古怪小动画", "a")]),
        ("在雨城到处走了一会儿，今天还有对白和零工可接。你给时间留哪件？", "STORE PCG",
         [("找个人把上次的话接着听下去", "s"), ("挑一项零工动动手，换换节奏", "i")]),
    ]),
    ("三个人和旧机甲", "从叙事伙伴、机体形象和角色之间的温度复盘。", [
        ("想到三人刚接手牛仔，你先想起的是哪件事？", "STORE LAUNCH",
         [("杜克和花豹又能在机库碰面", "o"), ("废品场出来的那架机甲，外形特别好认", "a")]),
        ("回想杜克的几次出场，最记得他哪一面？", "STORE LAUNCH PCG",
         [("蹲在牛仔旁边，机库就像他的家", "r"), ("和另两个人互相说话的语气", "o")]),
        ("多米尼克和花豹再度一起做事时，什么让你想再看下去？", "LAUNCH PCG",
         [("想知道两人过去到底经历了什么", "s"), ("想看看这伙人靠什么把机库的日子过下去", "y")]),
    ]),
    ("雨城记忆", "回味城市音乐、人物和黑白画面。", [
        ("回想你在雨城闲逛的几天，哪件事印象更深？", "STORE PCG",
         [("黑白街区配上爵士，路边记得很久", "a"), ("越往后越认得这里的人和他们的日子", "o")]),
        ("收到滋滋的找猫委托之后，你更记得哪一步？", "GUIDE ACH",
         [("发现机库也有猫，想揪出漏掉的角落", "c"), ("因为猫跑去很少进去的雨城地点", "w")]),
        ("回想机库的机器人 Peepoo，你第一反应想到什么？", "TBL RPG PCG",
         [("它那种让人忘不掉的声音", "a"), ("花豹在机库跟它说话的关系", "o")]),
    ]),
    ("一天天过下来的结果", "用本体日程和虚构预算回顾满足。", [
        ("想起下班回机库的那些游戏日，你印象比较深的是哪刻？", "PCG STORE",
         [("手头终于够装上想要的新零件", "g"), ("忙完一天回去，又能看到三人相处", "o")]),
        ("回想有好几项零工可以挑之后，最满意的是哪种变化？", "GUIDE PCG TBL",
         [("送货成绩慢慢变好，手感总算顺了", "t"), ("攒到整备牛仔需要的钱，心里有底", "y")]),
        ("牛仔准备参加终极金神杯时，最想留下哪段记忆？", "STORE LAUNCH PCG",
         [("它从接手时到准备完毕的样子", "g"), ("三个人计划一点点变到这一步", "s")]),
    ]),
    ("什么让你重开", "用不同的真实重玩理由回顾，不要求任何隐藏结局。", [
        ("以后再回到雨城，你最想为哪件事打开游戏？", "STORE GUIDE PCG",
         [("去旧地点找漏掉的猫或支线", "c"), ("重听多米尼克几段没留意的对白", "s")]),
        ("如果再看一次终极金神杯的前几天，你会留心哪部分？", "STORE LAUNCH",
         [("牛仔每个阶段成长的样子", "g"), ("花豹、杜克和多米尼克怎么重新变熟", "o")]),
        ("关掉《迅狼疾步》之后，最容易让你想回来的是哪幕？", "STORE PCG RPG",
         [("雨城街灯和人物一起出现的黑白画面", "a"), ("杜克几个人在机库发生的怪事", "s")]),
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
            'interpretation_boundary': "回答反映游戏内对人物、日程、探索和美术的兴趣。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.wolfstride", "迅狼疾步", ["steam-1331210"],
    "OTA IMON Studios、Raw Fury 的 Steam 1331210 Windows 正式《迅狼疾步》。限雨城、多米尼克、杜克、花豹、牛仔机库、日程、零工和可选找猫。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2021-12-07 正式发售，Windows Steam 公开 build 9200946（2022-08-29 更新到 public）。官方简体中文界面、字幕。",
           "不混单独原声、美术剧本、移动移植版、试玩版或同团队《Zet Zillions》。后段收藏和好感题都有早期雨城、打工或机库替换。",
           "题包回避违法、伤害和赌博操作，仅用故事关系、虚构游戏内数据及表现。",),
)]
