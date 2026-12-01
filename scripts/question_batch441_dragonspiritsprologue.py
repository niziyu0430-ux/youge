"""FHNBHJ 2020 免费独立 Windows 序章，题面围绕前三周、登古迹飞行塔、开学报到、银铃龙、物品页与看群星岛地图。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("DRSP_STORE", "FHNBHJ / indienova 序章官方 Steam Windows 条目",
           "https://store.steampowered.com/app/1363490/Dragon_Spirits__Prologue/?l=schinese",
           "official_store", "校园日程、前三周、支线、清醒梦、龙魂地图和正式免费独立下载"),
    source("DRSP_EA", "《龙魂：序章》公开上线公告",
           "https://steamcommunity.com/games/1363490/announcements/detail/2880569780608395718?l=schinese",
           "official_release", "本公开序章60多只可用龙魂，早期剧情和支线、存档与正篇分别管理"),
    source("DRSP_PATCH", "《龙魂：学院奇闻 序章》宝箱更新",
           "https://steamcommunity.com/games/1363490/announcements/detail/3675537557872435207?l=schinese",
           "official_release", "2023 年在序章可探索地图添加宝箱"),
    source("DRSP_REAL", "序章公开版本 PC 实录",
           "https://www.youtube.com/watch?v=Bfqe08tQl-Q",
           "firsthand_gameplay", "2020 年实际序章游戏，开场双线、课堂体验和学院报到"),
    source("DRSP_TALK", "序章官方实机：谭雅欣与像素校园对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_4bbc53f67b5d1c60443ae70ec4c5ed304568fc37.1920x1080.jpg?t=1755519628",
           "official_guide", "官方简中角色名、广场喷泉、校园与现实对话"),
    source("DRSP_DUEL", "序章官方实机：银铃龙与技能槽道具画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_cdbb603b0e9b607078add1d8c0eeb510d9d074e1.1920x1080.jpg?t=1755519628",
           "official_guide", "游玩界面银铃龙、SP 消耗和角色动作"),
    source("DRSP_FLYART", "序章官方实机：随银铃龙飞过天空的剧情插画",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_ceda0aee4561b828a2294132df1b7a2efcba58d7.1920x1080.jpg?t=1755519628",
           "official_guide", "谭雅欣与张君玮的飞行、天空和插画"),
    source("DRSP_CAMPUS", "序章官方实机：学院雕像和喷泉实装截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_c4b164143b66968d3e2f2c37b44f943b0dcf0d1f.1920x1080.jpg?t=1755519628",
           "official_guide", "校园正门、楼梯与庭院喷水池"),
    source("DRSP_REPORT", "序章官方实机：登古迹飞行塔和报到任务画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_7bb09a19126c855fb7de5686730ebab403603688.1920x1080.jpg?t=1755519628",
           "official_guide", "物品页、主角角色栏、登塔报到文字"),
    source("DRSP_TOWER", "序章官方实机：古迹飞行塔的高台场面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_f19e7a4bd76f459da5b5d8e83078e04ed31471eb.1920x1080.jpg?t=1755519628",
           "official_guide", "飞行塔上屋顶、蓝天、两人和龙群"),
    source("DRSP_BAG", "序章官方实机：银色铃铛与序章物品栏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_ffe5d3e92718bdb1bda3c6016c3ffa51b508812b.1920x1080.jpg?t=1755519628",
           "official_guide", "普通、食品、加护、材料、贵重、书籍分类，银色铃铛"),
    source("DRSP_MAP", "序章官方实机：序章群星岛实际地图界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1363490/ss_73dac4437cadead936c67a11fcb351f986873cbe.1920x1080.jpg?t=1755519628",
           "official_guide", "地图可见的村镇、树林、山、古迹塔和千年堡；显示不等于在序章可实际到达"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("before_school", "实装古迹飞行塔与学院报到", (
        ("任务栏写着先登古迹飞行塔、赶去报到。你离学院还远，会怎么用这段路？",
         "先登塔，把报到这一步走完|沿途看看路边的像素布景，再去塔上|先看一次地图，认好塔和学院各在哪边", "q w y", "DRSP_REPORT DRSP_MAP DRSP_STORE"),
        ("你和谭雅欣登上古迹飞行塔，看见天上的龙。要在这里留一小会儿吗？",
         "停一下，看看高处的天空和龙群|接着去学校，想看报到之后的事|跟谭雅欣走，想等到两人接下来的对话", "a q o", "DRSP_TOWER DRSP_FLYART DRSP_REPORT"),
        ("看到登塔报到的任务提示时，你刚打开物品页。下一步怎么做？",
         "退出物品页去塔上，先把开学这段做完|确认一下自己带的东西，再出发|先翻下面的道具说明，找件有意思的东西", "q y c", "DRSP_REPORT DRSP_BAG"),
    )),
    ("three_weeks", "前三周的课堂和校内短支线", (
        ("序章的第一周刚过去一段，你想用接下来的一会儿做什么？",
         "接着把学院这周的流程走完|在校园多逛两处，看看有没有可聊的人|先整理龙魂，想试试进阶一点的动作", "s w t", "DRSP_STORE DRSP_REAL"),
        ("你在前三周里发现了一项校内小事，但还想看下一次课堂。先选哪边？",
         "先处理支线，看看它会不会扯出龙魂的旧事|先回课堂，想看这周发生什么|先在附近多问两个人，再定去哪边", "p q o", "DRSP_STORE DRSP_EA DRSP_TALK"),
        ("回到第二周还有时间时，你希望先完成哪件事？",
         "把漏掉的校园支线补一项|继续经历主线的下一次课程|把这周新见的龙魂再带出去一次", "c s g", "DRSP_STORE DRSP_EA"),
    )),
    ("yard", "学院庭院和校园动线", (
        ("第一次站在学院有大雕像的庭院，你先走哪个方向？",
         "上楼梯，想看看雕像附近有什么|绕到喷泉边，先把庭院认清楚|往路过的人那边走，看看能不能聊上", "w a o", "DRSP_CAMPUS DRSP_TALK"),
        ("谭雅欣在建筑旁和你聊完，你还可以沿苗圃和喷泉走走。你怎么选？",
         "去附近认路，想知道这片校园通哪里|继续当前故事，想接着看她说的事|先去看对话刚才没带到的广场角落", "w s a", "DRSP_TALK DRSP_CAMPUS DRSP_STORE"),
        ("图上已经能认出学院正门和喷泉。再走这一段你会怎么用时间？",
         "照认得的路回报到线，把日程推进|挑还没绕过的侧面看看|在雕像前多站一会儿，看校园的布置", "q w a", "DRSP_CAMPUS DRSP_REPORT"),
    )),
    ("items", "独立序章物品栏和银色铃铛", (
        ("打开物品栏，你刚拿到贵重品里的银色铃铛，食品也在另一栏。先看什么？",
         "看铃铛的说明，想知道它和银铃龙的关系|先看路上收来的食品有没有漏掉|顺着所有分栏翻一下，把东西认全", "s y c", "DRSP_BAG DRSP_DUEL"),
        ("物品页里有材料和加护两个分栏，你想先理一边。怎么选？",
         "先查加护，看看哪个愿意留给常用龙魂|先翻材料，把这段找到的东西对上|先翻贵重品，想看和故事相关的物件", "b y s", "DRSP_BAG"),
        ("序章还有一点时间，物品里已经有书籍和几件常用东西。你打算做什么？",
         "先读书籍那栏，看看能不能接上龙魂故事|翻一下常用道具再出发|关掉物品页，到地图上找想去的地方", "s y w", "DRSP_BAG DRSP_MAP DRSP_STORE"),
    )),
    ("souls", "银铃龙、可用技能和即时节奏", (
        ("龙魂对战里能看到两个技能的 SP 各不一样。第一场练习你最想看清什么？",
         "看看每个技能用了多少 SP|试着认清自己按下去时画面怎么回我|先看对面的银铃龙长什么样子", "y f a", "DRSP_DUEL DRSP_STORE DRSP_REAL"),
        ("用熟一只龙魂以后，又遇见一只没试过的。序章剩下的时间怎么分？",
         "先用新龙魂练一场，想看它的动作|继续带熟的那只，先走完这周|多看一会儿两只的技能栏，再决定带谁", "i g p", "DRSP_DUEL DRSP_STORE DRSP_EA"),
        ("技能栏还留着空位，你刚在序章见到一种新招式。会怎么做？",
         "先把目前有的几招节奏弄明白|下一次留一会儿专门试试新招|今天先接着跑学院日程，之后再研究", "t f q", "DRSP_DUEL DRSP_STORE"),
    )),
    ("dream", "清醒梦与张君玮、谭雅欣的剧情", (
        ("张君玮发现自己到了和儿时游戏一样的梦里。看完这段，你希望先留心什么？",
         "谭雅欣认不认识这些地方|学院和自己开发的游戏哪里一样|这个梦最后怎么把两人送进学院", "o p s", "DRSP_STORE DRSP_TALK DRSP_FLYART"),
        ("张君玮和谭雅欣飞过天空的插画像换了一种画风。你会怎么接着玩？",
         "看一眼画面的龙和云，再往下点|马上读对白，想知道两人怎么说|记住是从哪个像素场景切出来，再接下一段", "a o p", "DRSP_FLYART DRSP_TOWER"),
        ("序章又从外面的生活切回清醒梦。不急着点完时你会注意什么？",
         "看两个人在两个地方相处有没有变|留意像素学院里出现的东西能不能跟游戏设定对上|接着读学院这周的来龙去脉", "o p s", "DRSP_STORE DRSP_REAL DRSP_TALK"),
    )),
    ("map", "地图、早期探索和更新后宝箱", (
        ("群星岛地图上出现了树林、城镇和高地。你只想找个当周能去的方向，先看哪里？",
         "优先找地图上标得最眼熟的学院周边|看刚开放的岔路，挑没见过的地貌|回当前任务看看它要我去哪一站", "h w q", "DRSP_MAP DRSP_STORE DRSP_REPORT"),
        ("在序章的新版地图岔路上，你看到一只新增的宝箱。今天急着回学院吗？",
         "先绕过去开箱，想知道这一趟能捡到什么|先回学院走日程，这条岔路记下来|把地图这条岔路看清，回来时再决定开不开", "c q y", "DRSP_PATCH DRSP_STORE DRSP_MAP"),
        ("从地图上看到显眼的塔和更远的城镇，你会怎么计划前几周？",
         "先沿着目前能走的路，把近处认熟|先走任务标出的古迹飞行塔|看一眼远处的地名，挑个最想以后去的", "y q w", "DRSP_MAP DRSP_REPORT DRSP_STORE"),
    )),
    ("side", "序章支线、龙魂收集和第三周前的取舍", (
        ("快到序章第三周，你还有一条没看完的支线，也想认识新的龙魂。你先选哪件？",
         "先把支线看完，想知道那段旧事|先去遇见新的龙魂，看看还有什么造型|先按日程走到第三周，再安排剩下的", "s c q", "DRSP_STORE DRSP_EA"),
        ("一趟校外短路回来，你既见了新龙魂又碰到支线开头。下面想先补哪块？",
         "下次带新龙魂多打一场，看看手感|回去问清支线人物，听他把事讲完|先回报当前的学院流程，下一趟再去", "g o q", "DRSP_STORE DRSP_EA DRSP_DUEL"),
        ("前三周里，你已经能认出几处地方。准备退出前会把最后几分钟花在哪？",
         "再翻几眼自己收过的龙魂|把记得的校内支线继续一点|去附近找一条刚能走的路", "c s w", "DRSP_EA DRSP_STORE DRSP_MAP"),
    )),
    ("memory_school", "首次开学和短篇日程印象", (
        ("回想序章里的第一次报到，哪段最让你像真的到了另一所学校？",
         "从塔上下来走进学院的反差|路过喷泉和大雕像，慢慢认路|谭雅欣在像素街景里突然有了立绘", "r w a", "DRSP_TOWER DRSP_CAMPUS DRSP_TALK"),
        ("三周体验里，你最容易想起来的是哪件小事？",
         "上下课之间自己决定该去哪里|和同学说话才知道附近还有段故事|抽一点空用自己选的龙魂练手", "q o t", "DRSP_STORE DRSP_EA DRSP_REAL"),
        ("如果只留下第一周的一张画面，你会挑哪张？",
         "古迹飞行塔上能看见龙和天空|主教学区里有雕像和喷泉的庭院|谭雅欣跟张君玮在梦里说话的场面", "a w o", "DRSP_TOWER DRSP_CAMPUS DRSP_TALK"),
    )),
    ("memory_roster", "序章原版的龙魂和物品体验回顾", (
        ("你想起自己在序章最常带的龙魂，什么最让你舍不得换？",
         "动作的时机已经练顺了|喜欢它在原画里的造型|从第一次跟它一起走过学院就记住了", "t a g", "DRSP_DUEL DRSP_STORE DRSP_REAL"),
        ("记起银色铃铛时，你先想起它的哪一面？",
         "第一次在物品栏翻到它的提示|看到银铃龙和飞行画面的那段故事|以后整理贵重道具时还能认得它的图标", "p s c", "DRSP_BAG DRSP_FLYART DRSP_DUEL"),
        ("第一次看懂对战里的 SP 数字后，什么让你想再操纵一次龙魂？",
         "我想看看不同技能的花费和反馈|这个节奏越来越能跟得上|想把我喜欢的龙魂带去别处试一试", "p t g", "DRSP_DUEL DRSP_STORE"),
    )),
    ("memory_places", "群星岛、宝箱与早期走出去的趣味", (
        ("你在群星岛地图认出熟悉地名时，哪种心情更像你？",
         "想起自己绕了好几次才认路|记得这附近有没继续读完的故事|有些地方只在图上看见，就已经想以后去", "y s w", "DRSP_MAP DRSP_STORE"),
        ("回想第一次为支线多走一段，你最记得什么？",
         "地图边角有东西可以捡|校内人物聊起一件没在主线听过的事|从熟悉的校园走到另一种像素地貌", "c o a", "DRSP_STORE DRSP_EA DRSP_PATCH"),
        ("只玩序章时，你为什么会多看一眼已经去过的区域？",
         "有了新的宝箱或还没看的岔路|想把校园和地图上名字对起来|舍不得喷泉、屋顶和路边的小景", "c p a", "DRSP_MAP DRSP_CAMPUS DRSP_PATCH"),
    )),
    ("memory_replay", "回到独立序章的理由", (
        ("如果从序章的报到那天重开，你更想换哪件事？",
         "先把不同的校内支线找出来|把早期的龙魂换一个带着试|慢慢看张君玮和谭雅欣第一次进梦的过程", "c i s", "DRSP_EA DRSP_STORE DRSP_TALK"),
        ("说起这版序章，你会给朋友看哪个画面？",
         "骑着银铃龙飞过天空的那张插画|打到一半仍能看清 SP 和技能的那一屏|打开群星岛地图时，一下多出来的地点", "a t w", "DRSP_FLYART DRSP_DUEL DRSP_MAP"),
        ("前三周的故事走完，你还会想到哪一件事？",
         "想再理理这几次梦和两人原本在做的游戏|想看看自己错过了几只序章能遇见的龙魂|想回校园，把一条搁置的小事补完", "s c q", "DRSP_STORE DRSP_EA DRSP_REAL"),
    )),
]


PACKS = [pack(
    "dragonspiritsstandaloneprologue", "龙魂：学院奇闻 序章", ["steam-1363490"],
    "Steam 1363490 公开免费序章，2020-08-26 初次上线，兼顾 2023-02-26 的地图宝箱更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("与 2023 正篇 1074190 共属一作，分别编题；未引入正式版独占章节、期中期末和期限活动。场景采用序章独立商店的实机画面。",),
)]
PACKS[0]['sources'] = SOURCES
