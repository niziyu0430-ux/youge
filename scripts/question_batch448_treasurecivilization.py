"""大猫科技 2021 Windows SteamVR《文明的宝藏：黑石号传说》，五段正式流程和大唐夜市中的灯、密室、虚拟烟火及瓷片。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("TTRC_STORE", "大猫科技 Windows SteamVR 正式简中说明",
           "https://store.steampowered.com/app/1594570/The_treasure_of_civilization/?l=schinese",
           "official_store", "研究所机器人、黑石号、唐夜市、语音和字条解谜、孔明灯、虚拟烟花、修瓷、漫游、总结及多人选项"),
    source("TTRC_NAME", "活动报名方原文作品记录",
           "https://www.vrtuoluo.cn/521365.html",
           "official_guide", "大猫科技与《文明的宝藏—黑石号传说》作品全称"),
    source("TTRC_JIANG", "大猫科技正式游戏：江南实机，小舟与叠山",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1594570/ss_969f34f0a1463da0ab0b5461867c8668c74c8878.1920x1080.jpg?t=1620458092",
           "official_guide", "船头人影、近处水面和远山"),
    source("TTRC_DESERT", "大猫科技正式游戏：大漠实机，沙丘与驼队",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1594570/ss_a324ca966827496a88ff7344731175c6fbbc07f0.1920x1080.jpg?t=1620458092",
           "official_guide", "风沙画面与沙丘中成列的骆驼"),
    source("TTRC_SHIP", "大猫科技正式游戏：夜间黑石号船队实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1594570/ss_886424570db1b40ce1c7d2de6b9f454b87e45afa.1920x1080.jpg?t=1620458092",
           "official_guide", "船只木甲板、帆布、灯火与相邻船体"),
    source("TTRC_MARKET", "大猫科技正式游戏：大唐夜市摊位实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1594570/ss_3a92b36d09e84945c3d74e6840836b259a1c2ba9.1920x1080.jpg?t=1620458092",
           "official_guide", "街灯、摊棚、屋瓦与头顶星空"),
    source("TTRC_ROOM", "大猫科技正式游戏：大唐夜市的灯笼石板场景实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1594570/ss_48fda3e9e939d1816c0a32b44e9774c3eada4307.1920x1080.jpg?t=1620458092",
           "official_guide", "圆门、两旁灯笼、地上带字牌和闯关空间"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("lab", "进大猫研究所听机器人介绍", (
        ("进大猫研究所后，机器人先来介绍。你想怎么用出发前的一会儿？",
         "站定听完，弄清这趟去大唐是为了什么|看一圈研究所，先习惯戴头显看房间|听到黑石号那一段再集中，前面边走边听", "s w q", "TTRC_STORE"),
        ("第一次进研究所时，你对这趟旅程先想搞清哪项？",
         "返回这里时要做什么|机器人说的文化碎片是怎么一回事|戴好头显，先看看研究所的样子", "q s w", "TTRC_STORE"),
        ("机器人说完，下一段要去黑石号。你还想在这屋里留一会儿吗？",
         "留一点时间，把研究所认清楚再走|趁介绍还记得，接着去看船|把刚才听到的和同伴对一下，再开始", "w q o", "TTRC_STORE TTRC_SHIP"),
    )),
    ("ship", "黑石号夜间船帆和登船转场", (
        ("黑石号的夜景刚亮起来。第一眼是看帆，还是看边上的船灯？",
         "沿木甲板往上看帆布的颜色|转头看旁边灯亮着的船|等转场去大唐，想看夜市是什么样", "a w q", "TTRC_SHIP TTRC_STORE"),
        ("从木甲板看到另一条船挨在旁边，你会怎么用几秒空当？",
         "看两边的帆和木头在灯下差多少|留在现在的方向，听船上的动静|跟着眼前的剧情走，去看大唐哪里先出现", "a h s", "TTRC_SHIP TTRC_STORE"),
        ("出发去唐夜市之前，身边一半是灯下的甲板，一半是黑的海。你会先把哪段画面看清？",
         "看帆和绳影，我想留住开船前这幕|转头看船旁那一片夜色|抬头看看下一段的方向，早点到夜市", "a w q", "TTRC_SHIP TTRC_MARKET TTRC_STORE"),
    )),
    ("market", "大唐夜市的布景与实际小玩法", (
        ("大唐夜市的棚子下亮着红灯，活动就在这条街。你会先去哪？",
         "先在棚边转一圈，看看摊街和屋檐|找能抓孔明灯的地方，想试手感|先去有字条和提示的密室", "w f p", "TTRC_MARKET TTRC_STORE TTRC_ROOM"),
        ("已经看过夜市一处摊位，你只想再选个玩法。接下来呢？",
         "去解谜，想看文字提示接哪一段|去看一回游戏夜空里的烟火|先去摆瓷片，想用手拼出样子", "p a c", "TTRC_STORE TTRC_MARKET"),
        ("第一次进夜市时你已经听过几段说明。走到有灯的街面后，你会先做什么？",
         "认出街上哪种活动没看过就去|看一下红灯和屋瓦想搭成什么样|听清同伴决定去哪里，和他一起", "w a o", "TTRC_MARKET TTRC_STORE"),
    )),
    ("room", "石板圆门和密室中的声字提示", (
        ("圆门后亮着两排灯笼，地上还有字牌。你进密室会先看哪边？",
         "看看地上的字牌是不是能对上|听语音现在要你留意什么|先顺着灯看场地的形状再决定", "p q w", "TTRC_ROOM TTRC_STORE"),
        ("密室里语音和文字都给了提示，你不确定是不是漏掉一块。下一步怎么做？",
         "把文字读完整，再去找场景里的东西|先把刚听到的线索和眼前的东西对上|让同伴看看他先注意到了哪一项", "s p o", "TTRC_STORE TTRC_ROOM"),
        ("你已经走到灯笼中间，前面依次排着几块字牌。你会怎么继续？",
         "先把牌上的字和当前提示看明白|先试游戏里的一个互动，看看有何反馈|退到圆门附近，先把这块空间看全", "p f w", "TTRC_ROOM TTRC_STORE"),
    )),
    ("lights", "游戏孔明灯与夜市烟花", (
        ("夜市的孔明灯刚开始升。你想在这块地方做什么？",
         "留意游戏手柄什么时候能摸到灯|把几盏灯看完，想看升起来的轨迹|先去看烟火，等一下再回来试孔明灯", "t a w", "TTRC_STORE TTRC_MARKET"),
        ("虚拟烟火已经在夜市上空绽开。你最愿意在哪看一会儿？",
         "抬头盯住天上的颜色|把灯笼和街边一起收入视野|转头找同伴，想和他一起等下一轮", "a w o", "TTRC_STORE TTRC_MARKET"),
        ("刚玩过摘孔明灯，下一处也能看唐街的夜空。你下面想做什么？",
         "回到原处多试一次摘灯|去看一次烟火，换个不着急动手的活动|先往其他摊边走，看看还有什么能互动", "t h w", "TTRC_STORE TTRC_MARKET"),
    )),
    ("ceramic", "实际碎瓦片拼瓷互动", (
        ("修瓷器时手边有几片碎瓦，你会从哪块上手？",
         "选边缘形状最清楚的一片|挑花纹能认出来的那片先对|随手拿一片，用游戏反馈找位置", "p a f", "TTRC_STORE"),
        ("瓷器已经拼回一半，还有几片颜色很像。你更愿意怎么做？",
         "先把碎片的轮廓放在一起看|先试一片，看看放下去的效果|先停下来看看已拼出的整件样子", "p f a", "TTRC_STORE"),
        ("第一次用 VR 手柄拿起瓷片，你更想花时间在哪件事？",
         "试一试怎样拿得顺手|先看碎片有哪些不同的颜色和边缘|直接拼几片，想看到器形一点点出来", "t a g", "TTRC_STORE"),
    )),
    ("travel", "大漠驼队、江南小舟和 VR 漫游", (
        ("漫游走到大漠，看得见整排骆驼和风沙。你先想看哪样？",
         "跟着驼队的背影看他们行进|把目光放远，看看沙丘和天空怎么接起来|找同伴一起看，想听他先认出什么", "w a o", "TTRC_DESERT TTRC_STORE"),
        ("刚从大漠切到江南小舟，同样能转头。你会先看哪里？",
         "看船头的人影和动作|看两侧水面和远山|回顾刚才的沙丘，再看看现在颜色哪里变了", "r w a", "TTRC_DESERT TTRC_JIANG TTRC_STORE"),
        ("江南水面上小舟已经入画，你要怎样看这段漫游？",
         "留意船过水面的样子|把目光挪开，先把远山看清楚|看一会儿近处和远处的光，再跟船走", "r w a", "TTRC_JIANG TTRC_STORE"),
    )),
    ("finish", "从夜市回研究所总结的真实体验", (
        ("这趟看过了黑石号、夜市和大漠江南。回研究所前你想先把哪段记住？",
         "找得到正面画面的那段船帆|夜市里自己动手完成的一项|从大漠沙色换到江南水色", "a f w", "TTRC_STORE TTRC_SHIP TTRC_MARKET TTRC_DESERT TTRC_JIANG"),
        ("回到大猫研究所要听总结，你会想把注意力放在哪？",
         "听完整趟为什么来找文明碎片|想一下哪项活动最想回头重玩|和身边的人聊聊各自记住哪处景物", "s t o", "TTRC_STORE"),
        ("游戏总结走完了，还想把体验告诉别人。你会先提什么？",
         "黑石号开头到大唐夜市的过程|在 VR 里怎样看到自己的瓷片拼起来|大漠和江南明明是一个旅程，画面很不同", "s i a", "TTRC_STORE TTRC_SHIP TTRC_DESERT TTRC_JIANG"),
    )),
    ("memory_night", "回顾唐街和灯笼、烟火", (
        ("你只想留下一张大唐夜市的画面，会挑哪张？",
         "瓦檐下的一排红灯|星空里能看见虚拟烟花|从圆门内看出去的两列灯笼", "a f w", "TTRC_MARKET TTRC_ROOM TTRC_STORE"),
        ("回想头一次伸手去拿孔明灯，哪点让你一直记得？",
         "灯本身晃晃地往高处去|眼睛在看灯，手上也要跟上|转头发现同行的人在看另一盏", "a t o", "TTRC_STORE TTRC_MARKET"),
        ("第一次看见圆门后新一片场景时，你现在最记得什么？",
         "红灯和黑石板的反差|地上有字牌，好像能接上提示|自己是在屋里转头才把这张图看全的", "a p i", "TTRC_ROOM TTRC_STORE"),
    )),
    ("memory_land", "回顾航船和旅途风景", (
        ("在大漠与江南之间，你更舍不得哪一段看得太快？",
         "沙丘上能看到骆驼排成一列|小舟旁边水色一直在变|两段接在一起，想重新从头看一次", "w a s", "TTRC_DESERT TTRC_JIANG TTRC_STORE"),
        ("回想到黑石号那一段，你记得哪种感觉最清楚？",
         "站在甲板边所见的木材和灯光|几条船的距离比屏幕上想的更近|帆布一转开就要开始新的旅程", "a i s", "TTRC_SHIP TTRC_STORE"),
        ("同伴问你的远景记忆最深在哪，你会回哪处？",
         "在黑石号上能看到帆遮住的天空|沙里骆驼越走越远|江南一离开船头就能看见很远的山", "a w r", "TTRC_SHIP TTRC_DESERT TTRC_JIANG"),
    )),
    ("memory_hands", "解谜与虚拟双手在实际活动的回顾", (
        ("你玩过密室和拼瓷，哪个时刻让你觉得自己参与了这趟游历？",
         "看懂地面和提示是一回事|用手柄放对最后一片时，瓷器终于完整|把语音漏听的内容自己从场景里找回来", "p f t", "TTRC_ROOM TTRC_STORE"),
        ("你用手柄拿过灯也拿过碎片，最喜欢哪种反馈？",
         "伸手刚好碰到升起的灯|瓷片终于跟另一片对上的那一下|能用自己的动作试一次真正的道具位置", "f p i", "TTRC_STORE"),
        ("回想和别人同玩的那次，哪个小事让你觉得搭上话了？",
         "让他一起认石板和提示|看两个人同时朝灯抬头|一起讨论瓷片放哪才看着对", "o w p", "TTRC_STORE TTRC_ROOM"),
    )),
    ("memory_reopen", "回到这一作时想做的具体尝试", (
        ("重开《黑石号传说》，你更愿意提前给哪段留时间？",
         "跟大猫机器人把出发说明听全|在唐街两头逛逛，再选个小游戏|在大漠和江南多转头看看", "s w a", "TTRC_STORE TTRC_MARKET TTRC_DESERT TTRC_JIANG"),
        ("朋友只够看一个活动，你最想带他去干嘛？",
         "在夜市找一段密室文字线索|戴头显试一次抬手拿孔明灯|在研究所听这次要去大唐的故事", "p i s", "TTRC_STORE TTRC_ROOM TTRC_MARKET"),
        ("过段时间想回这个游戏，你最想再体会什么？",
         "从夜间木船走到唐街的转场|用手把分开的瓷片凑齐|小舟和驼队像在自己旁边走过", "s g a", "TTRC_STORE TTRC_SHIP TTRC_DESERT TTRC_JIANG"),
    )),
]


PACKS = [pack(
    "blackstoneshipvr2021", "文明的宝藏：黑石号传说", ["steam-1594570"],
    "独立免费原版 Windows SteamVR App 1594570，2021-05-08。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("单人或实际局域网模式均可。题包按大猫研究所、黑石号、夜市、漫游和回所总结展开，采用本体实机图。",),
)]
PACKS[0]['sources'] = SOURCES
