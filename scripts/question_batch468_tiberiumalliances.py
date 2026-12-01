"""命令与征服：泰晶联盟的 2025 Steam Windows 客户端专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("TIBALL_STORE", "EA Steam 简中 Windows 游戏",
           "https://store.steampowered.com/app/3106530/?l=schinese",
           "official_store", "原生 Windows 下载、GDI 与 NOD、基地建筑、线上世界、成就、联盟及独立 App"),
    source("TIBALL_LAUNCH", "EA 对该 App 的正式发行公告",
           "https://steamcommunity.com/app/3106530/announcements/",
           "official_release", "开放时间、泰晶、蓝水晶、电力、信用资金、基地和联盟"),
    source("TIBALL_FAQ", "EA 社区的资源和基地界面问答",
           "https://forums.ea.com/category/command-and-conquer-en/discussions/tiberium-alliances-tips-and-guides-en",
           "firsthand_gameplay", "全局与各基地本地资源、取得和使用补给包、库存页与当前选中的基地"),
    source("TIBALL_CLIENT", "玩家核对的独立 Windows 应用",
           "https://www.pcgamingwiki.com/wiki/Command_%26_Conquer%3A_Tiberium_Alliances",
           "firsthand_gameplay", "同一 Steam App 在 Windows 使用独立的 WebView2 程序访问该服务"),
    source("TIBALL_ACH", "Steam 同 App 的成就展示",
           "https://steamcommunity.com/stats/3106530/achievements/?l=schinese",
           "official_documentation", "Steam 有按同一 App 保存的成就、阵营起步成就等"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("faction", "Steam 客户端的两个原始阵营", (
        ("GDI 和 NOD 都能选。第一次开世界时，你更想先看哪边？",
         "GDI，想看看熟悉阵营的基地面板|NOD，想见另一种建筑和标识", "s w", "TIBALL_STORE"),
        ("要在另一世界新开一个基地，你会怎么选阵营？",
         "继续用认得的建筑和颜色|换一个阵营，从零认一遍界面", "t w", "TIBALL_STORE TIBALL_LAUNCH"),
        ("阵营选完刚能看基地，你先留意什么？",
         "看看一开始能建哪几种建筑|比较阵营在城市画面里有什么不同", "y a", "TIBALL_STORE"),
    )),
    ("power", "泰晶、电力和资金是游戏面板", (
        ("基地的绿泰晶、蓝水晶都在涨，但电力没那么宽裕。你先看什么？",
         "开建筑页查一下电力|看看哪种库存最值得先留着", "y g", "TIBALL_LAUNCH TIBALL_FAQ"),
        ("打开基地面板，既能花泰晶建东西，也能留钱研究。你先做哪件？",
         "先把眼前的建筑安排好|保留资金给下次研究", "y g", "TIBALL_LAUNCH TIBALL_FAQ"),
        ("下线前还够处理一次资源。你优先做什么？",
         "看建筑页哪项还没收尾|整理绿泰晶和水晶的库存", "q y", "TIBALL_STORE TIBALL_LAUNCH TIBALL_FAQ"),
    )),
    ("bases", "不同基地的独立库存及全局资源", (
        ("两个基地的蓝色水晶数量差很多。你下一步做什么？",
         "分别打开两座基地看缺哪项|先看全局资金，再决定今天怎么处理", "p y", "TIBALL_FAQ"),
        ("名单里一座新基地刚起步，老基地也有进度要照看。你先处理哪边？",
         "先让新的一座跑起来|把熟悉基地的日常安排完再切", "g y", "TIBALL_STORE TIBALL_FAQ"),
        ("切到另一个基地后，发现部分资源数字变了。先查看什么？",
         "核对这里自己的库存|看两座基地共用的部分", "p y", "TIBALL_FAQ TIBALL_LAUNCH"),
    )),
    ("parcel", "物资库存里的正常包和补给点", (
        ("仓库里有补给包，今天只想开一个。你怎么挑？",
         "按当前基地哪项资源不够来选|保留补给，等基地有更明确的缺口", "y g", "TIBALL_FAQ"),
        ("打开单个基地时发现还有没用的通用包。你怎么处理？",
         "看清它供应什么，再决定要不要用|今天按现有库存继续安排", "p y", "TIBALL_FAQ"),
        ("拿到补给后马上要切基地，你先确认哪项？",
         "现在选中的是想接收的基地|今天打算留多少补给以后用", "y g", "TIBALL_FAQ"),
    )),
    ("research", "科技页面和收入选择", (
        ("科技页能继续看，建筑也有下一步。你先点哪里？",
         "先看研究要求和缺的资源|先把当前基地在做的事完成", "p q", "TIBALL_LAUNCH TIBALL_FAQ"),
        ("研究点累积了一些，你怎么准备下一段成长？",
         "先记下自己想开的科技|看看资金能否和基地的日常支出一起安排", "g y", "TIBALL_LAUNCH TIBALL_FAQ"),
        ("一个新研究条目出现，附近还有熟悉的建筑项。你先想清什么？",
         "那条研究会打开什么|眼下这座基地还缺哪个布局", "p b", "TIBALL_LAUNCH TIBALL_FAQ"),
    )),
    ("map", "虚构世界的大地图、排行榜", (
        ("基地建了一段，想看在世界里的位置。你先翻哪边？",
         "打开大地图看周围是什么样|看统计页自己的基地进度", "w g", "TIBALL_STORE TIBALL_LAUNCH"),
        ("大地图上已经有几座熟悉基地，你接着想看什么？",
         "认一认新的区域|回最早的基地看看成长到哪", "w g", "TIBALL_STORE"),
        ("进入一个不同的世界页后，你最先比较什么？",
         "地图上各方的颜色和样式|自己正在玩的世界与这里有什么进度差", "a p", "TIBALL_STORE"),
    )),
    ("alliance", "联盟交流和普通个人选择", (
        ("联盟的其他成员在游戏里忙着发展。你更愿意从哪做起？",
         "去问候熟悉的盟友，听大家在做什么|先理完自己的几项建造，再回来看消息", "o y", "TIBALL_STORE TIBALL_LAUNCH"),
        ("如果准备找一个联盟，你会先看什么？",
         "有没有一起玩过的人|这个世界里哪些联盟的进度和你接近", "o p", "TIBALL_STORE"),
        ("又到自己单独回游戏的一天，你想先确认什么？",
         "看看旧盟友还在忙什么|回基地看看自己的建设进度", "o g", "TIBALL_STORE"),
    )),
    ("time", "长期流程中的正常时间分配", (
        ("今天只有十分钟进客户端。你第一站去哪？",
         "开基地确认建筑和库存|翻进度页，选一件现在能办的事", "y q", "TIBALL_STORE TIBALL_LAUNCH"),
        ("一项基地进度要多等一会，你会做什么？",
         "切地图，看看以前没留意的区域|把接下来想做的建筑和研究排一下", "w y", "TIBALL_STORE TIBALL_FAQ"),
        ("地图上另一个世界也看过了。你今晚先分时间给哪边？",
         "把原世界的基地再整理一下|在新世界重看两边阵营的起步", "q i", "TIBALL_STORE TIBALL_LAUNCH"),
    )),
    ("memoryfaction", "回顾 GDI 或 NOD 的真实选择", (
        ("哪点最能让你记住当时选的阵营？",
         "不同的基地外观和标识|熟悉了自己那边的建筑成长顺序", "a g", "TIBALL_STORE"),
        ("换过阵营后，什么体验值得再来一次？",
         "对照两边的建筑布局|看熟的颜色换掉后世界怎么认", "b a", "TIBALL_STORE"),
        ("如果只保留一个开场印象，你留下什么？",
         "GDI 那一套标识在地图上出现|NOD 的基地页打开后的感觉", "a w", "TIBALL_STORE"),
    )),
    ("memorylocal", "回顾各基地资源增长", (
        ("玩过几个基地后，你最满意什么？",
         "想要的研究终于凑齐资源|每座基地逐渐有了独立结构", "g b", "TIBALL_STORE TIBALL_FAQ"),
        ("回想泰晶、蓝水晶和电力这几项，你觉得哪件事最有意思？",
         "看出哪项资源常欠一截|积累一段后能一眼看到增长", "p g", "TIBALL_LAUNCH TIBALL_FAQ"),
        ("继续玩一段时间以后，你最愿意回顾哪项？",
         "从第一座基地开始的建设记录|自己找出一种更顺手的资源安排", "g y", "TIBALL_STORE TIBALL_LAUNCH"),
    )),
    ("memoryworld", "回顾网络世界和朋友", (
        ("再想起这个世界，你先想到什么？",
         "有人一起发展了好长一段时间|自己从一座基地扩展到更多", "o g", "TIBALL_STORE"),
        ("和玩过泰晶联盟的人聊，你更想先说什么？",
         "游戏里认识的人后来怎么相处|两种阵营的建筑和界面各是什么样", "o a", "TIBALL_STORE"),
        ("如果只选一项历程留档，你会选什么？",
         "世界里和联盟并肩的一段时光|自己在基地建设里熬过的一个进度", "o g", "TIBALL_STORE TIBALL_LAUNCH"),
    )),
    ("last", "回顾成就和历史体验", (
        ("重新打开已玩过的这一版，你第一件想做什么？",
         "先翻 Steam 成就回忆进度|从基地页找一处当时想照看的地方", "c w", "TIBALL_STORE TIBALL_ACH"),
        ("看到成就里有自己熟悉的称号，你最想回想什么？",
         "从新兵时期慢慢积累的过程|玩这个世界时和哪些人一起", "g o", "TIBALL_ACH TIBALL_STORE"),
        ("要讲这款为什么留在记忆里，你最愿意提哪边？",
         "基地和资源能按自己的节奏发展|一个世界的玩家长期在同一处成长", "y o", "TIBALL_STORE TIBALL_LAUNCH"),
    )),
]


PACKS = [pack(
    "tiberiumalliancessteam", "命令与征服：泰晶联盟", ["steam-3106530"],
    "EA Phenomic，2025 年 2 月已发行的独立可安装 Steam Windows 客户端。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("旧网页服务有正式 Windows 应用供已玩玩家使用，题目以其实际历史体验为准。以建筑、虚构资金、研究、成就和联盟交流为主题。",),
)]
PACKS[0]['sources'] = SOURCES
