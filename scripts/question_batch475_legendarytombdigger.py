"""《挖坟仙人》Tide Studio 简中 PC 本体的冰下世界、物品管理和多结局题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("LTD_STORE", "Tide Studio Steam 中文正式本体",
           "https://store.steampowered.com/app/3816080/?l=schinese",
           "official_store", "白烬的委托、雪夫人、冰川、遗失品与刻字，选择出售或保留，装备升级、监控提示及多结局。"),
    source("LTD_CABIN", "Steam PC 实机：雪地安全屋",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/81e56a23c832784adc4e8e2b456ed3409b1abaff/ss_81e56a23c832784adc4e8e2b456ed3409b1abaff.1920x1080.jpg?t=1766120163",
           "official_screenshot", "安全屋外白雪、木屋亮门、左上金额和 0 米深度。"),
    source("LTD_INTERIOR", "Steam PC 实机：安全屋室内",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/56a3e0ac3e0b6cb59d60a721f7d2648f404d8351/ss_56a3e0ac3e0b6cb59d60a721f7d2648f404d8351.1920x1080.jpg?t=1766120163",
           "official_screenshot", "木墙、暖红灯、窗户和可对话气泡；商店第四张还拍到灯边桌子。"),
    source("LTD_MENU", "Steam 简中 PC 实机：白烬店铺选项",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/ff348e2c2ff59601e45a70244f9dd7c6132dc196/ss_ff348e2c2ff59601e45a70244f9dd7c6132dc196.1920x1080.jpg?t=1766120163",
           "official_screenshot", "正式本体白烬的查看装备和出售物品两个购买、出售界面入口。"),
    source("LTD_BATTERY", "Steam 中文 PC 实机：电量告警",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/7435bf7641ee7d6a138ee74dd0939b14f6002c44/ss_7435bf7641ee7d6a138ee74dd0939b14f6002c44.1920x1080.jpg?t=1766120163",
           "official_screenshot", "低电量弹条、当前游戏内余额深度、光圈和冰道边缘。"),
    source("LTD_TUNNEL", "Steam PC 实机：弯冰窟与深度",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/e2b05b35cc26b3bcdf411d60bb77c6aba57ff45e/ss_e2b05b35cc26b3bcdf411d60bb77c6aba57ff45e.1920x1080.jpg?t=1766120163",
           "official_screenshot", "暖白光圈、弯曲冰壁和藏在洞壁的物件，左上深度和虚拟金额。"),
    source("LTD_ICEBLUE", "Steam PC 实机：蓝白冰壁",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/1d0870b1d98d7782092970fc04cb59e69b95a1f5/ss_1d0870b1d98d7782092970fc04cb59e69b95a1f5.1920x1080.jpg?t=1766120163",
           "official_screenshot", "极浅处可见蓝白冰层、圆形入口与冰壁可见物件。"),
    source("LTD_TOY", "Steam PC 实机：冰里玩偶",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3816080/855689e47de5735f0084b805c6aa3b53a569659d/ss_855689e47de5735f0084b805c6aa3b53a569659d.1920x1080.jpg?t=1766120163",
           "official_screenshot", "游戏截屏有洞壁露出的绿色小玩偶，藏品的保留或出售见官方介绍。"),
    source("LTD_STATS", "Windows 正式版 Steam 成就数据镜像",
           "https://truesteamachievements.com/game/Legendary-Tomb-digger/achievements",
           "official_achievement", "同一 App 游戏内的矿灯、挖到白烬耳机、不同结局；只用于非暴力、非成人情节。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("cabin", "雪地小屋作为起点", (
        ("第一次站到雪地木屋前，你会先做什么？",
         "进去看看白烬能提供什么|到近处的雪地看看屏幕上深度怎么变", "o w", "LTD_CABIN"),
        ("从冰道回到木屋，你会先看哪儿？",
         "停下来看看红灯照着的屋内|找有对话气泡的位置和白烬聊", "a o", "LTD_INTERIOR"),
        ("在暖光木屋和白亮雪地之间往返，你会怎么走？",
         "回到屋里先把手上的物品安排好|在雪地外再绕一下，看看几处冰口", "g w", "LTD_CABIN"),
    )),
    ("shop", "白烬面前实际出现的界面选项", (
        ("打开白烬的交易对话，你会先点哪个？",
         "先看看能买到的装备|先把这趟捡到的普通物品出售", "b g", "LTD_MENU"),
        ("刚够买一件进阶装备，身上还有收藏，你会？",
         "先拿手头的钱升级常用装备|把收藏留下，等多攒一点再换", "b c", "LTD_STORE"),
        ("已经回到白烬的界面，你最先核对什么？",
         "现有余额离升级还差多少|今天找到哪些东西值得继续留着", "g c", "LTD_MENU"),
    )),
    ("prompt", "冰道中的深度与电量提示", (
        ("冰道里弹出低电量提醒，你会怎么选？",
         "先回木屋整理，再开始下一趟|在已经看得清的这一段再逛会儿", "q w", "LTD_BATTERY"),
        ("左上角深度写着负十几米，你会先做什么？",
         "回看上方还能不能见到天光|看看这个深度附近还有没有东西", "a c", "LTD_TUNNEL"),
        ("这一趟已经比上次下得深了，钱也多了一点，你会？",
         "回木屋把这趟的东西处理了|再走走，看看深度还能变化多少", "g w", "LTD_TUNNEL"),
    )),
    ("light", "游戏冰洞的亮暗", (
        ("来到光圈只照出一小块的冰道，你会先做什么？",
         "在当前界面用一盏矿灯看清近处|先停在已有光的地方看洞口形状", "y a", "LTD_STATS"),
        ("同一段弯洞有亮面也有暗处，你更愿意？",
         "先看清亮面里的物件|慢下来多看看暗处有没有漏掉细节", "c w", "LTD_TUNNEL"),
        ("矿灯数量有限，冷白冰层刚变暗，你想怎么做？",
         "先留一盏给想仔细看的深处|现在亮起一处，看看冰洞的轮廓", "g a", "LTD_STATS"),
    )),
    ("finds", "辨认普通物件和剧情物件", (
        ("在冰里发现一件绿色玩偶，你会先怎么处理？",
         "留下，回屋再看它长什么样|先当普通物品拿回去结算", "c g", "LTD_TOY"),
        ("挖到白烬的耳机后，你先在意什么？",
         "留意她还有没有其他随身物件|先回想白烬对这些遗失品的解释", "c s", "LTD_STATS"),
        ("东西捡了好几件，回到交易页你先做什么？",
         "翻一遍物品再分哪些留哪些卖|先清掉一部分普通物件，攒下升级的钱", "c y", "LTD_MENU"),
    )),
    ("story", "白烬的解释与雪夫人的传说", (
        ("白烬说那些随身物件是雪崩时遗落的，你会？",
         "把她说的话和物件刻字对一对|先听她说朝哪个故事方向接着读", "p s", "LTD_STORE"),
        ("雪夫人的传说和白烬的委托都摆在眼前，你想？",
         "顺着白烬这条线继续看|先留意冰层底下跟雪夫人有关的事", "o w", "LTD_STORE"),
        ("安全屋给了新的提示，你更愿意先做哪件？",
         "循着当前提示推进这一段故事|盘一下手上的物件，看看还有哪里没对上", "q p", "LTD_STORE"),
    )),
    ("layers", "冰壁、木门与回程", (
        ("从蓝白冰层看见自己刚出来的洞口，你想？",
         "回头看上一段冰壁和外面的雪光|从已经打开的冰道继续看看", "a w", "LTD_ICEBLUE"),
        ("冰洞拐了几个弯，到了深处空旷的地方你会？",
         "停在拐角看它和浅层有什么区别|沿眼前通道再看一段，留意前面露出的物件", "a c", "LTD_TUNNEL"),
        ("推门回到小屋，看见灯边那张桌子，你会？",
         "先看屋里新的对话提示|停一下，看看桌边和窗外的明暗", "o a", "LTD_INTERIOR"),
    )),
    ("choice", "取舍会影响游戏结局", (
        ("手上多了件能卖的剧情物件，你怎么选？",
         "保留一段时间，看看还有没有后续|先换成游戏里的钱，把装备做起来", "s b", "LTD_STORE"),
        ("到了会决定结局的剧情选择，你会先做什么？",
         "回想自己一路留下了什么|按前面最相信的那个角色作决定", "c r", "LTD_STORE"),
        ("准备接着往深处走之前，你想先补哪段？",
         "回看白烬的解释，把矛盾想明白|再找几件有刻字的东西，补齐线索", "s p", "LTD_STORE"),
    )),
    ("wood-memory", "回顾小屋和风雪", (
        ("哪一个画面更容易让你想起这趟游戏？",
         "雪地里的小木屋和亮着的门口|几乎全黑的弯洞和中央那圈光", "h a", "LTD_CABIN"),
        ("回想木屋里歇脚时，你最记得的是？",
         "白烬把看装备和卖物品摆成两项|木墙边那盏把桌子照红的灯", "o a", "LTD_INTERIOR"),
        ("想起刚进洞和出来时的反差，你先想到？",
         "白雪在木屋门槛外面反光|深处只能看见前方一小块冰面", "a w", "LTD_TUNNEL"),
    )),
    ("object-memory", "回顾普通藏品和故事证据", (
        ("哪种发现更让你愿意回去再找一遍？",
         "跟白烬过去有关的物件|外形奇怪，一眼能认出来的收藏", "s c", "LTD_STORE"),
        ("已经离开冰洞，你会先想起什么？",
         "捡到白烬的耳机时终于认出了来历|发现玩偶露在洞壁外边的样子", "s a", "LTD_STATS"),
        ("只回看一个装满物品的时刻，你会选？",
         "手头物件终于够卖出一笔游戏币|发现几件物品能连到白烬的同一个故事", "g p", "LTD_STORE"),
    )),
    ("depth-memory", "回忆自己的探索节奏", (
        ("这一趟哪种推进更有意思？",
         "看深度数字一点一点往下走|走一段就回木屋清点带回的东西", "w y", "LTD_TUNNEL"),
        ("回想第一次在界面上看见低电量提示，你记得什么？",
         "手里快暗下来的光|前面已经亮起来的冰道轮廓", "f a", "LTD_BATTERY"),
        ("哪种时候更让你想再开一局？",
         "换过装备后重新走熟悉的冰道|看见先前遗漏的冰洞拐角", "b w", "LTD_TUNNEL"),
    )),
    ("ending-memory", "回忆雪夫人、白烬与结局", (
        ("知道游戏有另外的结局以后，你最想改哪件事？",
         "这回把过去卖掉的关键物件留下|重看最初的委托，再选一次相信哪边", "c s", "LTD_STORE"),
        ("说起结局，你最想多想一会儿的是？",
         "白烬为什么坚持之前的说法|冰下雪夫人的传说是怎么接到这段故事的", "r s", "LTD_STORE"),
        ("再从木屋开始一次，你更想留下哪种回忆？",
         "把散开的物件线索慢慢连起来|选另一种取舍看故事最后会到哪儿", "p i", "LTD_STORE"),
    )),
]


PACKS = [pack(
    "legendarytombdigger", "挖坟仙人", ["steam-3816080"],
    "Steam Windows 正式本体，简体中文",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("北极小屋、白烬、一手截图中的游戏 HUD、养成和虚构的雪夫人剧情。取舍只指游戏内物品和已写入本体的叙事。",),
)]
PACKS[0]['sources'] = SOURCES
