from question_authoring import SIGNALS, pack


PREFIX = "KAICLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜界之轨迹 云豹 PC 版", "https://store.steampowered.com/app/3319980/?l=schinese", "official_store", "Windows、云豹地区、语言、正式日期、人物与黑色庭园。", "3319980"),
    reference("REL", "Falcom｜云豹 Steam 发行公告", "https://www.falcom.co.jp/page/wp-content/uploads/2025/01/2a01488068cefb4912db6c7eb55845f8.pdf", "official_documentation", "2025-01-23 东亚发售及简中繁中韩文。", "Steam 正式版"),
    reference("STORY", "云豹｜界之轨迹故事", "https://www.cloudedleopardent.com/game/kai/zh/story/", "official_documentation", "塞姆利亚、卡尔瓦德、太空计划与本篇人物。", "本体"),
    reference("GARTEN", "云豹｜黑色庭园、追忆宝珠", "https://www.cloudedleopardent.com/game/kai/zh/system/grimgarten.html", "official_documentation", "自由编队、不同势力对话、解读魔导书和宝珠重现剧情。", "与官方 Steam 同机制"),
    reference("SHOP", "云豹｜爱普斯泰恩工房说明", "https://www.cloudedleopardent.com/game/kai/zh/manual/page/09/02.html", "official_documentation", "商店、恢复、工房点数、兑换、折扣。", "只用显示为游戏内菜单的项目"),
    reference("SCAN", "云豹｜晶片探测说明", "https://www.cloudedleopardent.com/game/kai/zh/manual/page/02/02.html", "official_documentation", "探测游戏内隐藏黑色代币和传送门。", "不涉及网络、秘密规避或现实操作"),
    reference("PLAY", "轨迹系列 Cafe｜界之轨迹分章实玩", "https://trails-game.com/walkthrough/kai-walkthrough/", "firsthand_gameplay", "瓦尔哈拉、喝咖啡、礼拜堂附近传送门、影院、中央市场钓鱼、工房与范恩／黎恩／凯文线。", "只采云豹单人本篇相关场景"),
    reference("NOTE", "轨迹系列 Cafe｜界之轨迹笔记", "https://trails-game.com/walkthrough/kai-notes/", "firsthand_gameplay", "新闻店、礼物、电影选伴、册子、钓鱼记录。", "用于名称及可达章节复查"),
    reference("BUILD", "SteamDB｜3319980 Windows public", "https://steamdb.info/app/3319980/depots/", "community_reference", "Windows public Build 17453267。", "只识别版本"),
]


SLOTS = [
    ("瓦尔哈拉之后", "游戏序幕有自由对话与菜单推进，含开图选择。", [
        ("瓦尔哈拉结束后，传送菜单能选喝咖啡。你会现在选吗？", "PLAY",
         [("先找同伴把想说的话聊完", "o"), ("直接选喝咖啡，看看之后怎么接", "q")]),
        ("序章跟范恩走瓦尔哈拉，看到一条岔路。你会怎么走？", "PLAY",
         [("看看岔路有没有没开的箱子", "c"), ("先往标出来的区域接着走", "q")]),
        ("回到旧市街，不急着跑主线时，你打算先去哪儿？", "STORY PLAY",
         [("去问附近店家最近的事", "o"), ("回万事屋看看现在能做什么", "r")]),
    ]),
    ("传送门怎么找", "晶片探测、街区散落代币与另一早期城镇为不同情况。", [
        ("旧市街升级了晶片探测。你会先试着找什么？", "SCAN PLAY",
         [("看看周围有没有黑色传送门", "p"), ("沿街找零散的黑色代币", "c")]),
        ("在河畔区见到新传送门，就想看看里面。你会现在进吗？", "GARTEN SCAN PLAY",
         [("进去看庭园能开什么新东西", "w"), ("先照自己的河畔行程走", "q")]),
        ("在伊帝斯站前大道，前面有百货店和正在等的人。你先做什么？", "PLAY",
         [("去店里看看本章更新了什么", "c"), ("先赴约，把眼下的事往前办", "q")]),
    ]),
    ("黑色庭园和工房", "两套货币与一条地区规划均为实际菜单。", [
        ("工房点数够换道具，也能提折扣。你这笔怎么花？", "SHOP PLAY",
         [("换眼下正想要的那件", "g"), ("先提折扣，后面的采购都能用", "y")]),
        ("黑色代币能拿去读魔导书。刚攒一点，你会马上用吗？", "GARTEN SHOP",
         [("用一些，看看能得到什么", "i"), ("先攒着，等下一个领域再换", "y")]),
        ("旧市街的史坦利工房能做回路。手头材料不多，你会怎么处理？", "PLAY",
         [("先做自己已经想好的那一枚", "b"), ("先留下，逛完其他店再决定", "y")]),
    ]),
    ("台座与过去", "庭园剧情与第一部早期可读新闻皆涉及实际记录。", [
        ("拿到追忆宝珠，回到庭园台座。你会立刻看吗？", "STORE GARTEN",
         [("现在放上去，想弄清记的是谁", "s"), ("先走完这一段，回来慢慢看", "q")]),
        ("在庭园，有不同组织的人能聊。你会先找哪边？", "GARTEN PLAY",
         [("看看平时见不到的两组人怎么说话", "o"), ("找熟悉的人，接着听前面没讲完的", "r")]),
        ("梅露萝丝店里有新一期《泰雷尔通讯》，你会怎么处理？", "PLAY NOTE",
         [("买到手就读，看看这城又有什么事", "s"), ("先收起来，回到万事屋再一块看", "c")]),
    ]),
    ("中央市场空档", "巨蟹座自动发钓具，水池是确切钓点，另有直接通往目标的取舍。", [
        ("在中央市场拿到第一把钓竿，你想先去哪儿试？", "PLAY NOTE",
         [("就在市场水池试试手感", "t"), ("等到了新水域，再看看能钓到什么", "w")]),
        ("中央市场转过一圈，买鱼饵还是留钱？", "PLAY NOTE",
         [("先补一份饵，等会儿在水池用", "t"), ("先留着，看看这趟还要买什么", "y")]),
        ("第一次在水池试过以后，下一站你怎么选？", "PLAY NOTE",
         [("再钓一阵，看看还有哪几种鱼", "c"), ("先去看调查标记，之后再补鱼类图鉴", "q")]),
    ]),
    ("星尘影城", "范恩一组才能选人，另用开头来访窗口作替换。", [
        ("在特里昂塔看《巡礼之旅》，你会选谁一起去？", "PLAY NOTE",
         [("找已经想好、最想跟他聊这部片的人", "r"), ("挑平时没怎么一起活动的伙伴", "o")]),
        ("你刚看完一部电影，柜台有电影小册子。现在买吗？", "PLAY NOTE",
         [("把这本也收下，之后还能翻", "c"), ("留着米拉，准备下一站的采购", "y")]),
        ("片还没开，影院有《巡礼之旅》和《名侦探史库瓦罗》。你怎么选？", "NOTE PLAY",
         [("先看现在更对我胃口的题材", "a"), ("先选能约到自己想见的同伴的那部", "r")]),
    ]),
    ("在旧市街办小事", "旧市街公告、合租公寓和常规日程。", [
        ("看到澡堂传闻的告示，附近也有人可问。你从哪边开始？", "PLAY",
         [("沿着告示把今天的委托接下", "q"), ("先听街坊怎么说这件事", "o")]),
        ("路过旧市街合租公寓，能进去看一段小事。你会现在去吗？", "PLAY",
         [("去看看熟人最近住得怎样", "h"), ("先去眼下正在调查的地方", "q")]),
        ("伊帝斯街上能够继续巡视，眼前是旧市街和站前大道。你先做哪类事？", "STORY PLAY",
         [("把已经知道要谈话的人找齐", "q"), ("在常去的街上再看一圈新动静", "w")]),
    ]),
    ("怎样再进庭园", "能选不同成员、区域及兑换，也有只需旧市街的替换。", [
        ("这层庭园还可再探索。你回去主要为了什么？", "GARTEN PLAY",
         [("想把没走过的区块补上", "w"), ("把还没结算的道具奖励拿齐", "c")]),
        ("进庭园前能改队伍。你会跟着主线常用配置，还是换一组？", "GARTEN",
         [("用自己已经配好的几个人", "b"), ("换几个平时不共同行动的人", "i")]),
        ("第一次找到旧市街的黑色传送门，你接着怎么安排？", "SCAN PLAY",
         [("沿街再扫一扫，看看漏没漏代币", "c"), ("认好位置就进去，把之后的事接起来", "q")]),
    ]),
    ("开场和不同路线", "未到第二部可用序幕，后两条路线各自独有。", [
        ("瓦尔哈拉中从范恩切到黎恩，你最想弄清哪一边的事？", "STORE PLAY",
         [("同一个区域，另一边的人看到了什么", "p"), ("黎恩跟这次同行的人怎么相处", "r")]),
        ("黎恩篇来到巴泽尔后，你更常留意什么？", "PLAY NOTE",
         [("技术城的商店、通讯和街景", "w"), ("熟人这回用什么身份出现在这里", "r")]),
        ("第一次转到凯文的萨尔巴德段，你更想知道什么？", "STORE STORY PLAY",
         [("为什么这一章要换成凯文来讲", "s"), ("这组人之间的关系怎么变", "r")]),
    ]),
    ("为什么记住黑色庭园", "入口、不同配队和追忆有前后独立条件。", [
        ("第一次在伊帝斯找出黑色传送门，你最记得什么？", "SCAN PLAY",
         [("以前走过的小巷突然能进去", "w"), ("到处都可能还有没发现的入口", "c")]),
        ("自由组队以后，你更喜欢黑色庭园哪部分？", "GARTEN",
         [("能试平常不会放一起的角色", "i"), ("熟面孔见到不同势力的人会聊天", "o")]),
        ("看过追忆宝珠后，你最想找下一颗的理由是什么？", "GARTEN STORY",
         [("补上某位角色以前发生的事", "r"), ("把不同篇出现过的生疏线索连起来", "p")]),
    ]),
    ("在伊帝斯休息时", "场景回顾以初期公司街区、电影院及咖啡收尾。", [
        ("范恩回旧市街后，你最想多停一会的地方是哪里？", "STORY PLAY",
         [("万事屋里，看看熟人都在不在", "h"), ("第一次去的店或往站前的大路", "w")]),
        ("在星尘影城约过同伴，你更愿意记住什么？", "PLAY NOTE",
         [("影院里一开始没听说过的电影", "a"), ("每部片能一起看的对象不同", "r")]),
        ("序幕后喝咖啡那段，你最愿意重看什么？", "PLAY",
         [("结束了长路之后坐下来说话的感觉", "h"), ("几组刚出现的人之后会怎么走下去", "s")]),
    ]),
    ("再开一局先做什么", "外围、工房小事与本篇叙事都可单独取舍。", [
        ("若从瓦尔哈拉那段重来，你会想先补什么？", "PLAY",
         [("把两边经过的地方再认一遍", "w"), ("多看几段队伍碰面后的对话", "r")]),
        ("工房解锁折扣以后，最值得你回头看的是什么？", "SHOP PLAY",
         [("这趟买同样的东西还能省多少米拉", "y"), ("有哪些以前没买的道具现在够得上", "c")]),
        ("再沿伊帝斯跑一次，你最想补哪份记录？", "PLAY NOTE",
         [("街边几处没钓过的鱼", "c"), ("看完却没买册子的片", "a")]),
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
            'interpretation_boundary': "采用本作瓦尔哈拉、黑色庭园、工房、城镇与多视角路线。后期开启的追忆有早期替代，不用前作继承或付费 DLC。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.kai-no-kiseki-cle", "英雄传说 界之轨迹 -告别塞姆利亚-", ["steam-3319980"],
    "Steam Windows App 3319980，云豹娱乐发行《英雄传说 界之轨迹 -告别塞姆利亚-》，正式 public 17453267。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("本作支持简中、繁中和韩文界面及字幕，日配；Steam 页面显示 2025-01-22，Falcom 东亚发布公告为 2025-01-23。",
           "本体与 NIS America 的 Trails beyond the Horizon 3316940 是同作另一地区分发；本题包按 3319980 正式 Windows 客户端术语出题。",
           "黑色庭园、解读魔导书、爱普斯泰恩工房与追忆宝珠均为《界》；以范恩、黎恩、凯文各自路线区分首都与外地。",),
)]
