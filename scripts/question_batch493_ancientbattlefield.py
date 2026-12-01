"""真实模拟站 Windows 版三国古战略的历史题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("TKAB_store", "真实模拟站 Steam 历史商店资料",
           "https://store.steampowered.com/app/985020/?l=schinese",
           "official_store", "原生 Windows、独立房间、地图随机连接和多人演绎选项。"),
    source("TKAB_patch", "真实模拟站官方更新新闻",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=985020&count=40&maxlength=3000",
           "official_update", "8.3 公告 2434668385565205758 全新 UI 与 BGM；6.8 公告 2425653583398461437 的帝王之路和房间；7.0 公告的竞技场名称。"),
    source("TKAB_menu", "Steam 历史客户端主菜单官方图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/985020/ss_0f1e19957572e4346edca2f803cd990ce4c2150d.1920x1080.jpg?t=1575551365",
           "official_store", "雾中峭壁、并排场景卡、开战大厅与帝王之路的图示。"),
    source("TKAB_map", "Steam 历史客户端地图官方图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/985020/ss_765e4e77b20ac48f8911a84d35f44a91855161a0.1920x1080.jpg?t=1575551365",
           "official_store", "地图缩略图、紫色旗、城名及右侧势力列。"),
    source("TKAB_mapalt", "Steam 历史客户端另一地图官方图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/985020/ss_08e16af22296e3b7a07b56671832c3f6f9136631.1920x1080.jpg?t=1575551365",
           "official_store", "地名、随机网络和下方长进度条。"),
    source("TKAB_room", "Steam 历史房间界面官方图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/985020/ss_772b9d19a6b523a8cc9ede638eeac575290215f6.1920x1080.jpg?t=1575551365",
           "official_store", "夺城房间列表、参与人数、加入房间、刷新及创建房间菜单。"),
    source("TKAB_login", "同 App Windows 历史登录画面",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=1695762433",
           "firsthand_gameplay", "夜色屋顶、金色中文标题与游戏面板；不涉及账号、密码和登录方法。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("lobby", "房间列表和组队", (
        ("房间列表满了好几行，你会先看人数还是右侧说明？",
         "看现在还空几个人|先看房间这一局是哪种", "o p", "TKAB_room"),
        ("大厅只够逛一会儿，你先刷新还是自己开房？",
         "刷新房间列表等合适的|创建一个自己想玩的房间", "o i", "TKAB_room"),
        ("想和熟人玩一局，你更喜欢怎么开始？",
         "从已有房间里找同一行|自己建房让人进来", "o y", "TKAB_room"),
    )),
    ("solo", "熟悉模式与合玩", (
        ("熟人没来齐，你会先开帝王之路还是等房？",
         "去接帝王之路进度|先在大厅等熟人", "q o", "TKAB_menu TKAB_patch TKAB_room"),
        ("一晚只够做一件，你留下给哪种玩法？",
         "自己接着试帝王之路的一关|跟朋友开个房间玩一局", "t o", "TKAB_menu TKAB_patch TKAB_room"),
        ("房间还要等人，你更愿意怎么打发这会儿？",
         "再读一下房间说明|回去看帝王之路停在哪里", "p q", "TKAB_room TKAB_menu TKAB_patch"),
    )),
    ("shuffle", "随机城名与地图", (
        ("熟悉城名在随机地图换了相邻路线，你怎么重新认图？",
         "先用城名当参照|照缩略图的颜色重新认", "w p", "TKAB_store TKAB_map"),
        ("新地图一出来，你会先放大看城名还是看整图？",
         "顺旧认识的几个城名读|从左上缩略图先扫个全貌", "w y", "TKAB_store TKAB_map TKAB_mapalt"),
        ("这回随机图看着陌生，你更想先确认什么？",
         "看前几次见过的城名还在不在|找一处这次才见过的图形", "p w", "TKAB_store TKAB_map"),
    )),
    ("mode", "多人房间和单局时间", (
        ("今晚时间有限，看到混战和组队房，你会怎么挑？",
         "和朋友约一场适合人数的|留足整段时间再挑混战", "o y", "TKAB_store TKAB_room"),
        ("碰到以前很少参加的多人局，你更想做什么？",
         "先进一次看实际要花多久|先玩一局熟悉的电脑组队局", "w h", "TKAB_store TKAB_room"),
        ("这局结束得比预计早，你还想做什么？",
         "查看另一种房间的空位|把刚才的游戏结果留个印象", "o f", "TKAB_store TKAB_room"),
    )),
    ("color", "小地图和势力栏", (
        ("同屏多了几面旗，你先核对哪块？",
         "右侧势力列和名称|左上小图的颜色分布", "p w", "TKAB_map"),
        ("第一次进八国争霸那张图，你从哪认？",
         "先对照图的紫旗位置|先按势力颜色读右栏", "w p", "TKAB_map"),
        ("缩略图太小没看清，你通常换哪种信息？",
         "放眼找主地图的城名|看右侧势力列的颜色对应", "w p", "TKAB_map TKAB_mapalt"),
    )),
    ("growth", "帝王之路体验", (
        ("从旧客户端进帝王之路，你想接着试新关还是练熟的？",
         "顺着进度接下一关|回熟悉的关把节奏练明白", "q t", "TKAB_menu TKAB_patch"),
        ("帝王之路有近期成长进度，你回来会查什么？",
         "先回到当时没过的关|先看看成长跟进度怎么连上", "q g", "TKAB_patch"),
        ("合玩结束只剩一点时间，你会再开帝王之路还是休息？",
         "自己做完手边那一段|去首页听一会儿音乐再收工", "q h", "TKAB_menu TKAB_patch"),
    )),
    ("patchday", "历史界面的视听变化", (
        ("8.3 换了界面也换了配乐，你最先会注意哪处？",
         "打开原先熟悉的菜单对照|停一下听新 BGM", "f a", "TKAB_patch"),
        ("回到换肤后的大厅，你是先听音乐还是试按钮？",
         "先听完一段再点|先找到常点的房间按钮", "a t", "TKAB_patch TKAB_room"),
        ("朋友问 8.3 改了什么，你会先带他看哪里？",
         "带他打开改过的菜单|一起听新配乐的开头", "o a", "TKAB_patch TKAB_menu"),
    )),
    ("session", "选择重温的内容", (
        ("准备回顾一晚的老客户端体验，你会从哪种画面开始？",
         "找房间列表看当时会怎么挑|从随机地图看那次认过的地名", "o w", "TKAB_room TKAB_store TKAB_map"),
        ("如果放一段历史截图给玩过的朋友看，你会截哪里？",
         "有雾和四张卡的菜单|颜色很多的地图边栏", "a w", "TKAB_menu TKAB_map"),
        ("当时习惯快速进房还是自己选单人进度？",
         "先扫房间列表找熟人|接上帝王之路的关卡", "o q", "TKAB_room TKAB_menu TKAB_patch"),
    )),
    ("mood", "旧客户端美术回顾", (
        ("老版三国古战略，哪种画面你会先认出来？",
         "金色标题下的夜色屋顶|雾气里并排的场景卡", "a w", "TKAB_login TKAB_menu"),
        ("最像当年玩过这一作的声音或画面是什么？",
         "那次换掉的 BGM|大地图的紫旗和缩略图", "a w", "TKAB_patch TKAB_map"),
        ("想起老游戏最有辨识度的地方，你更记得哪张图？",
         "远山衬着四张菜单卡|一整屏旗色和浅色小路", "a w", "TKAB_menu TKAB_mapalt"),
    )),
    ("company", "开房习惯回顾", (
        ("几个人玩三国古战略时，哪种开场比较合你口味？",
         "自己开房把朋友叫齐|先在列表里找已有一局", "y o", "TKAB_room"),
        ("回想以前挑房间的那几次，最常看哪一列？",
         "离满员还有多少人|是什么模式和等级", "o p", "TKAB_room"),
        ("有个熟人不在线时，你以前更常选哪种玩法？",
         "找齐剩下的人然后组队对电脑|自己先回帝王之路", "o q", "TKAB_store TKAB_room TKAB_patch"),
    )),
    ("maps", "随机地图阅读回顾", (
        ("玩了几张随机图后，你最记得什么变化？",
         "城名没变但旁边接的路变了|小地图颜色和整图对应上了", "w p", "TKAB_store TKAB_map"),
        ("你最常把哪一处当地图上的记号？",
         "熟悉的城名字|右边势力颜色一栏", "s p", "TKAB_map TKAB_mapalt"),
        ("老版地图里让你愿意多看两眼的是什么？",
         "路和城的排列每次会变|一块块山林就像纸上小景", "w a", "TKAB_store TKAB_map"),
    )),
    ("recall", "版本体验回顾", (
        ("单独提起帝王之路，你最记得哪种进度？",
         "从容易一段段做到后面|熟悉一关后更快看懂其他关", "g t", "TKAB_patch TKAB_menu"),
        ("想起 8.3 那次更新，改变你习惯的是哪块？",
         "配乐和界面的样子|混战房能多容纳不同势力", "a o", "TKAB_patch"),
        ("很多局过去后，最让你想再体验的是什么？",
         "朋友在同一张地图上各自发展|下一张随机图长什么样", "o w", "TKAB_store TKAB_room TKAB_map"),
    )),
]


PACKS = [pack(
    "ancientbattlefield", "三国古战略", ["steam-985020"],
    "Steam Windows 985020，历史 PC 客户端；包含官方 8.3 对应旧版场景",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("仅面向玩过此 Steam Windows 版的玩家。官方新闻与用户实机核实雾中主菜单、随机地图、房间、纯虚构界面、更新后的视听。",),
)]
PACKS[0]['sources'] = SOURCES
