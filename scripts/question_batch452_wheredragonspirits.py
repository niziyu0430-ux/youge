"""《龙魂在哪里》独立寻物小游戏的 Steam Windows 专属题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("WHERE_STORE", "开发者的简中商店介绍",
           "https://store.steampowered.com/app/2904170/Where_Dragon_Spirits/?l=schinese",
           "official_store", "无惩罚、可更换染色、自动读存、同屏共同寻找、本地计时排名"),
    source("WHERE_NEWS", "冷笑黑妖正式发行消息",
           "https://steamcommunity.com/app/1363490/allnews/?l=schinese",
           "official_release", "2024-04-20 独立联动免费发行"),
    source("WHERE_CITY", "发行方的蓝染城市实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2904170/ss_4f6f1be7a6dd3bab03ec6398ff3d7b6c847bf5cf.1920x1080.jpg",
           "official_product", "城市全景、塔群、飞船、水岸建筑、局部已发现龙形呈蓝、下方数字标记"),
    source("WHERE_ROOF", "发行方的飞檐和云团实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2904170/ss_3d8f6ca272795b2408cae1fb607c4807270a238f.1920x1080.jpg",
           "official_product", "层叠屋脊、密集树丛、云团、红染龙形"),
    source("WHERE_WATER", "发行方的石桥与圆顶实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2904170/ss_c9e2c08a8c651ce3348cb04aa7bdefe99d2311e4.1920x1080.jpg",
           "official_product", "石桥拱、盆形屋顶、弯道、草丛里的灰黑龙形"),
    source("WHERE_TOWER", "发行方的橙染高楼实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2904170/ss_06bfd20c248ee08ae371518d687cf88f78b1b39f.1920x1080.jpg",
           "official_product", "窄楼缝、窗沿、圆塔和右侧桥面、橙染龙形"),
    source("WHERE_SKY", "发行方的黄色天际线实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2904170/ss_83e2c27f43e1436f86db857f31060635f4d4128f.1920x1080.jpg",
           "official_product", "楼顶、吊着的球形饰物、天际飞艇、多种黄色龙形"),
    source("WHERE_PLAY", "玩家的全图与分区实玩截图",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3230405379",
           "firsthand_gameplay", "单张城市大图、四角与不同局部的实际龙魂，放大后的城市细节"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("firstlook", "初看同一张手绘大图会怎样落点", (
        ("打开手绘城市，楼顶、飞檐和水岸都能找。你先看哪块？",
         "先沿高楼天际线扫一遍|放大传统屋檐，先找一道熟悉轮廓|从水岸边缘开始，按顺序扫过去", "w p y", "WHERE_CITY WHERE_ROOF WHERE_WATER"),
        ("黑白全景最先吸引你的是飞艇和塔。你会怎么找第一只？",
         "顺手点最像龙的轮廓|先选一块图面，逐个排除", "i y", "WHERE_CITY WHERE_SKY"),
        ("图中央有细长的塔，左边屋顶密密一片。你会先查哪里？",
         "去塔附近换换视线|在左边一排排找过去", "w p", "WHERE_CITY WHERE_TOWER WHERE_ROOF"),
    )),
    ("roof", "飞檐与云纹是实际重叠背景", (
        ("云纹和飞檐的线混在一起。你会怎么确认那是龙？",
         "放大看有没有头和尾|退远一点，先看完整剪影", "p w", "WHERE_ROOF WHERE_PLAY"),
        ("一个云团附近已经点亮一只龙。你接下来去哪？",
         "继续看这个云团周围的屋檐|移到另一排屋顶换个角度找", "p w", "WHERE_ROOF"),
        ("找完明处的飞檐，你还会留意什么？",
         "屋檐下没扫过的窄处|旁边颜色刚亮起来的轮廓", "y a", "WHERE_ROOF"),
    )),
    ("zoom", "缩放与整幅图的分区", (
        ("放大后只看得到圆塔和几面窗，你怕忘了刚找过哪儿。怎么办？",
         "先缩小，看这段在全图的位置|留着这个倍率，按相邻窗沿一路扫", "y p", "WHERE_TOWER WHERE_CITY WHERE_PLAY"),
        ("有个黑轮廓只有细看才看得清。你愿意怎么找下一只？",
         "留在近处继续搜密集细节|缩回全图找还没扫的大片区域", "p w", "WHERE_PLAY WHERE_CITY"),
        ("朋友觉得桥边漏了一格，画面正停在楼顶。你怎样回去？",
         "先缩远，找回桥的位置|从当前楼顶沿熟悉地标滑过去", "y w", "WHERE_CITY WHERE_TOWER WHERE_WATER WHERE_PLAY"),
    )),
    ("colors", "染色是可选反馈和可读性设置", (
        ("已经点亮几只龙，你打算换个染色。你最看重什么？",
         "跟黑白线稿一眼分得开|同屋顶和云团摆在一起顺眼", "f a", "WHERE_STORE WHERE_ROOF WHERE_CITY"),
        ("图里已有红色龙形，想换一种更舒服的颜色。你先比哪里？",
         "看最密的屋檐下还认不认得出|看高远的建筑放到全图好不好看", "f a", "WHERE_STORE WHERE_ROOF WHERE_SKY"),
        ("找到桥边一只，亮色把附近角落衬得很清楚。你会做什么？",
         "保持这色，立刻查邻近角落|换个颜色，比较哪种线条更好认", "p f", "WHERE_STORE WHERE_TOWER WHERE_WATER"),
    )),
    ("water", "水岸、拱桥、圆顶周围的搜索", (
        ("拱桥、圆顶和弯道同时在眼前，别处还没去过。你先找哪边？",
         "沿桥拱和圆顶查一圈|先去没看过的城市边缘", "p w", "WHERE_WATER WHERE_CITY"),
        ("弯路旁的草丛已经亮了一只。你下一眼看哪里？",
         "附近还没翻到的灰黑轮廓|圆顶上方和大楼接起来的地方", "p w", "WHERE_WATER WHERE_TOWER"),
        ("搜到两段相像的桥栏，你怕把它们当成同一处。你怎么安排？",
         "按每个桥拱的位置扫过去|拿旁边的圆顶做地标，先检查远的一段", "y i", "WHERE_WATER WHERE_CITY"),
    )),
    ("count", "以局内进度决定继续或换区域", (
        ("下方数字刚动了一下。再搜一会，你想怎么找？",
         "先把这片有线索的区域扫完|换到一个角落，试试新的视线", "q w", "WHERE_CITY WHERE_PLAY"),
        ("离找齐不远，连续看着窗户没收获。你现在怎么做？",
         "照四个角挨个查漏|专找前面略过的尖顶和边缘", "y p", "WHERE_CITY WHERE_PLAY WHERE_SKY"),
        ("抬头一看，只剩最后几只。你要怎么收尾？",
         "沿自己原来的顺序扫第二遍|先找一眼就能排除的图块|请同屏的人挑一块你没想到的地方", "t y o", "WHERE_STORE WHERE_PLAY WHERE_CITY"),
    )),
    ("time", "实际存在本地计时且没有失败惩罚", (
        ("第一次找齐后，本地计时给了结果。你还想开下一轮吗？",
         "再跑一轮，试着缩短上次用时|慢慢重找，看看有没有绘画细节漏过", "k a", "WHERE_STORE WHERE_CITY"),
        ("正在计时，后半段的龙藏得越来越久。你会怎么找？",
         "把速度放下，耐心扫完这片|先去有把握的地方，维持手感", "h t", "WHERE_STORE WHERE_PLAY"),
        ("给这次寻物留十分钟，还有几处没扫。你会怎么安排？",
         "专注搜完一个角，下次读档接着来|快速扫几处天际线，看能再认出几个", "y k", "WHERE_STORE WHERE_SKY WHERE_PLAY"),
    )),
    ("together", "本地同屏与一个人独自找的可替换场景", (
        ("和朋友在一台电脑前，还有桥和飞檐没找。你们怎么分？",
         "各盯一个地方，轮流点自己看见的|一起看一处，互相报可疑轮廓", "y o", "WHERE_STORE WHERE_ROOF WHERE_WATER"),
        ("同屏的人说楼顶像藏了一只，你刚找到云里一只。你会怎么接？",
         "让他指位置，这次一起确认|各记下自己的发现，轮流碰下一块", "o y", "WHERE_STORE WHERE_ROOF WHERE_SKY"),
        ("独自找的时候盯得有点眼花，进度会自动留住。你怎么做？",
         "休息一会，再回来接着找|移到画风不同的桥边继续", "h w", "WHERE_STORE WHERE_WATER"),
    )),
    ("shape", "回顾实际的视觉发现", (
        ("回想最有意思的一次发现，你更记得什么？",
         "云纹里突然能看出一条尾巴|楼上几根线拼成了一只龙|颜色落下后才注意到小图案", "p w a", "WHERE_ROOF WHERE_SKY WHERE_TOWER"),
        ("认出楼间那些小龙时，你最喜欢哪个瞬间？",
         "终于把它和窗框的线分开|看到一只龙顺着墙边伸过去", "p a", "WHERE_TOWER WHERE_SKY"),
        ("跟别人聊这幅画，你最想指给他看哪里？",
         "桥和草丛交界细线藏着的东西|高楼和旧式屋顶挤在一起的全景", "p a", "WHERE_WATER WHERE_CITY WHERE_ROOF"),
    )),
    ("feedback", "回顾连续点亮、颜色和进度", (
        ("哪种反馈最让你愿意继续找？",
         "刚认出的一只立刻亮色|底下数字稳稳往前走|翻到一直没看过的城市死角", "f g w", "WHERE_CITY WHERE_TOWER WHERE_PLAY"),
        ("把图中的龙点出来以后，你更爱回看什么？",
         "染色后各只龙不同的姿势|自己剩下的寻找进度", "a g", "WHERE_CITY WHERE_ROOF WHERE_STORE"),
        ("想到第一次点亮难找的那只，你会先说什么？",
         "找它的地方竟然藏在那么密的线里|数字终于变化，进度又往前一步", "p g", "WHERE_CITY WHERE_TOWER"),
    )),
    ("mood", "回顾短流程与自动存档", (
        ("玩过这张大图后，哪种感觉更容易留下来？",
         "等人的十来分钟也能接上一次探索|快找齐时，一心想把整幅图补完", "h c", "WHERE_STORE WHERE_PLAY"),
        ("重新进游戏接着上次的进度，你最想做什么？",
         "接着扫上次卡住的那一片|先去陌生的一角换个心情", "t w", "WHERE_STORE WHERE_PLAY"),
        ("隔天回想这一局，你更满足于什么？",
         "随时能停，回来时画还等在那里|找齐时整张城市图都被自己扫遍", "h c", "WHERE_STORE WHERE_CITY"),
    )),
    ("end", "回忆正式寻物和本地成绩", (
        ("找完最后一只龙后，你想留下什么？",
         "自己的本地完成时间|点亮后的整幅图|和同屏伙伴一起认出来的那几处", "k a o", "WHERE_STORE WHERE_CITY"),
        ("过阵子又想开这款小游戏，你期待什么？",
         "试着刷新上次的本地成绩|重新欣赏飞檐和楼群里那些小轮廓", "k a", "WHERE_STORE WHERE_ROOF WHERE_SKY"),
        ("用一句话说这局最满足的事，你会讲哪件？",
         "成就页里能看见已经找齐|本来不起眼的黑线终于看成了一只龙", "c p", "WHERE_STORE WHERE_PLAY"),
    )),
]


PACKS = [pack(
    "wheredragonspiritssteam", "龙魂在哪里", ["steam-2904170"],
    "2024 年 4 月发行的《龙魂在哪里》独立免费 PC 正篇",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("依据开发方简中介绍、五张本体实机图和公开玩家截图。取材于手绘城市全图、缩放染色、本地计时、自动存档与同屏轮流找。题目只使用这张寻物世界及它的反馈。",),
)]
PACKS[0]['sources'] = SOURCES
