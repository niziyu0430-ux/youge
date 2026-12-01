"""《魔法门之英雄无敌III》Steam Windows 原版完整版含两部资料片的独立题。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("HMC_STORE", "育碧 Steam 完整原版合集",
           "https://store.steampowered.com/app/4921760/?l=schinese",
           "official_store", "同 App 现有 Windows 正式发行版含原版《埃拉西亚的光复》《末日之刃》《死亡阴影》，可用战役与自定义地图。"),
    source("HMC_TUTORIAL", "3DO 原始 PC 教学说明书存档",
           "https://draketungsten.org/arcade/pcmanuals/HoMM3_-_tutorial.pdf",
           "official_manual", "原本第 4 页宝箱金币与经验，第 5–9 页英雄、城内、方尖碑和藏宝拼图。"),
    source("HMC_MAP", "3DO 1999 年 PC 原版说明书 · 冒险地图",
           "https://steamcdn-a.akamaihd.net/steam/apps/297000/manuals/BONUS_Heroes_of_Might_and_Magic_III_HDEdition_OldManual1999_EN.pdf?t=1571925597#page=17",
           "official_manual", "冒险地图 13–22 页地上地下、移动力、矿产、方尖碑、资源、城中学习法术和休息恢复。所载为 1999 原版说明书。"),
    source("HMC_HERO", "3DO 1999 年 PC 原版说明书 · 英雄与法术书",
           "https://steamcdn-a.akamaihd.net/steam/apps/297000/manuals/BONUS_Heroes_of_Might_and_Magic_III_HDEdition_OldManual1999_EN.pdf?t=1571925597#page=23",
           "official_manual", "23–40 页，英雄界面、背包和宝物交换、升等级时副技能选项，52、55 页法术书。"),
    source("HMC_TOWNS", "3DO 1999 年 PC 原版说明书 · 城镇",
           "https://steamcdn-a.akamaihd.net/steam/apps/297000/manuals/BONUS_Heroes_of_Might_and_Magic_III_HDEdition_OldManual1999_EN.pdf?t=1571925597#page=48",
           "official_manual", "48–54 页按天建设、城镇收入、市场交换资源、魔法行会；原版还列塔楼画面。"),
    source("HMC_RAMPART", "3DO 1999 年 PC 原版说明书 · 壁垒城",
           "https://steamcdn-a.akamaihd.net/steam/apps/297000/manuals/BONUS_Heroes_of_Might_and_Magic_III_HDEdition_OldManual1999_EN.pdf?t=1571925597#page=104",
           "official_manual", "壁垒城森林风格、特有宝库，周初根据现存金币增加虚拟收入。"),
    source("HMC_BLADE", "3DO《末日之刃》官方手册存档",
           "https://manuals.plus/m/af04d71f6ec3eab86d1166e989b3bf54bd064882ebb4d015813753fcb926e680",
           "official_manual", "第 4–9 页列元素城和新增官方战役、随机地图生成及地图和战役编辑器。"),
    source("HMC_SHADOW", "3DO《死亡阴影》官方手册存档",
           "https://heroes.thelazy.net/index.php/Shadow_of_Death_Manual",
           "official_manual", "第 9 页概述追加战役地图，26–27 页组合类虚拟宝物、收齐组件后的实际提示和查看。"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("chest", "宝箱里金币与经验", (
        ("第一周捡到宝箱，城里还差点钱开下一栋楼，你会？",
         "拿金币，回城先把那栋楼建起来|换经验，先把开图的英雄练起来", "y g", "HMC_TUTORIAL"),
        ("路边这个宝箱正好能让英雄升级，你怎么选？",
         "选经验，看看这次能学什么副技能|把金币收下，给城镇留点余钱", "g y", "HMC_TUTORIAL"),
        ("拿宝箱前，英雄离可学的新技能和城的升级都很近，你先查？",
         "先查主英雄还差多少经验|先看城里下一栋楼要花多少资源", "g p", "HMC_TUTORIAL"),
    )),
    ("town", "每座城一天能做的事", (
        ("今天壁垒只能建一栋，你会先建哪项？",
         "升级议事厅，添每天的金币收入|把木石先用到自己常进的魔法行会", "y b", "HMC_TOWNS"),
        ("塔楼的建设页亮了两项，但是资源只够一次，你怎么选？",
         "挑现在有用的市场，补资源缺口|把矿石留下，等明天能建想要的设施", "y g", "HMC_TOWNS"),
        ("英雄准备回城，今天还能开一个设施，你要？",
         "先建魔法行会，回来能多看几种法术|先留给市政建筑，慢慢把收入升上来", "b y", "HMC_TOWNS"),
    )),
    ("map", "移动力不够时的地图绕路", (
        ("还剩一点移动力，路边锯木场和散落资源都能去，你先？",
         "走到锯木场，让木材开始每天进账|先捡路上的资源，马上拿到手", "y q", "HMC_MAP"),
        ("大地图上能进地下通道，也有一条没走过的地面路，你去？",
         "钻进地下看看另一层地图|把眼前的地面路探索完再下去", "w c", "HMC_MAP"),
        ("踩过一块新地形，英雄今天还能走几步，你会？",
         "先去近处没访问过的地标|留在自己认得的路上，明天接着走", "w g", "HMC_MAP"),
    )),
    ("hero", "升级选技能以及换装", (
        ("英雄升级跳出两个副技能，你会怎么取？",
         "升级已经一路用过的那项|先学从来没用过的一项试试", "t i", "HMC_HERO"),
        ("英雄背包里有个新宝物，穿戴页也能比较，你会？",
         "先看属性和会占哪个装备位|直接换上看看面板，再决定留不留", "p f", "HMC_HERO"),
        ("两位英雄碰面，其中一位手上有闲置宝物，你会？",
         "移给更常出城的英雄用|把它留给以后还想培养的另一位", "b g", "HMC_HERO"),
    )),
    ("puzzle", "方尖碑和拼图", (
        ("方尖碑点亮一块藏宝拼图，你会先做什么？",
         "打开拼图，和地图上见过的地形对照|先去找下一座方尖碑，等再露一点", "p c", "HMC_TUTORIAL"),
        ("拼图出来一半，路上还有矿和方尖碑，你先看哪边？",
         "顺路再打开一块藏宝拼图|先去矿那儿，把每天资源稳住", "p y", "HMC_MAP"),
        ("已经在地图上认出拼图的大概位置，你会？",
         "先把拼图和附近几块地形再对一对|先把常用英雄的当天行程走完", "p q", "HMC_TUTORIAL"),
    )),
    ("spell", "法术书与回访城镇", (
        ("常用英雄法术点快没了，又能在城里学法术，你会？",
         "先回城住一天，再接着走|先在附近把已能做的访问做完", "g w", "HMC_MAP"),
        ("法术书里新添了几页，你先看什么？",
         "先看和原来不同的那种魔法|先看平时常用那一类有没有补进来", "i b", "HMC_HERO"),
        ("英雄升了智慧，有机会读更高阶魔法，你会？",
         "这趟就折返魔法行会看看|先继续地图探索，等下一次路过再学", "g w", "HMC_MAP"),
    )),
    ("market", "虚拟交易与壁垒宝库", (
        ("壁垒快过周，城里已有宝库，你会怎么安排金币？",
         "先留一些，看看下周多出来的数目|先把当前看好的建设做了", "g y", "HMC_RAMPART"),
        ("市场能把富余资源换成缺的那类，这一轮你会？",
         "先换到刚够建设的量|先等自己的矿产进来，暂时少花", "y g", "HMC_TOWNS"),
        ("准备过到下一周，你会先核对什么？",
         "看城的收入和手头金币能剩多少|看地图上的矿是不是已经被自己访问", "y w", "HMC_MAP"),
    )),
    ("editions", "完整版内的额外内容和入口", (
        ("开新局时，你更想先点哪个？",
         "开一段《埃拉西亚的光复》，看凯瑟琳的故事|从《末日之刃》里挑一段没玩过的战役", "s w", "HMC_STORE"),
        ("当年没玩过元素城，这次有什么想先做？",
         "开带元素城的地图，看看新城界面|先打一局熟悉的壁垒地图，找回手感", "w t", "HMC_BLADE"),
        ("《死亡阴影》提示组合宝物可以合成，你会？",
         "先合起来看组合后的宝物说明|保留现有佩戴，先对一遍各部件的属性", "c b", "HMC_SHADOW"),
    )),
    ("sites-memory", "回看幻想冒险地图", (
        ("回想一场图开得最开心的局，你先想到？",
         "从入口走到地下发现还有整层地图|顺着路找到更多矿，把资源空缺填起来", "w y", "HMC_MAP"),
        ("哪种地标会让你想把英雄叫回去？",
         "一座没看过的方尖碑，拼图还缺一片|熟悉的魔法行会，法术书还有空", "c b", "HMC_TUTORIAL"),
        ("提起英雄无敌三的早晨，你最想哪一幕？",
         "大地图又能走了，黑雾边上冒出新路|回城选好下一座建筑，看到收入涨起来", "w y", "HMC_MAP"),
    )),
    ("city-memory", "回看各类城的成长", (
        ("壁垒城最让你想再经营一遍的是哪边？",
         "看森林里设施一座座搭起来|看宝库让手头的钱每周多一点", "a g", "HMC_RAMPART"),
        ("在塔楼多逛几个回合以后，你更喜欢回看什么？",
         "带蓝白色调的城镇画面|英雄从魔法行会学进法术书的那几页", "a b", "HMC_TOWNS"),
        ("重回完整版，你最想用哪种城重新开局？",
         "选没玩熟的元素城，看看有什么不同|用最熟悉的一种城，重走自己喜欢的节奏", "w h", "HMC_BLADE"),
    )),
    ("artifact-memory", "宝物与英雄成长留下的记忆", (
        ("只留一份英雄旧档，你会挑哪种？",
         "存有一套自己凑齐的组合宝物|从一级走起、学过好多次副技能的主英雄", "c g", "HMC_SHADOW"),
        ("哪个发现让你愿意多停留一个回合？",
         "拼图已经能和一段地形对上|一直留着的几件宝物终于能用在一起", "p c", "HMC_TUTORIAL"),
        ("回忆一次特别顺的养成，你最先想到？",
         "一路上选的技能刚好是自己想要的|两个英雄交换后把各自的宝物配好了", "g b", "HMC_HERO"),
    )),
    ("campaign-memory", "回想三个战役页与自定义", (
        ("三条战役线只挑一条回去看看，你会？",
         "凯瑟琳在《埃拉西亚的光复》里回来后的故事|《末日之刃》引入元素城的那条历史|《死亡阴影》里逐渐连起来的剧情", "s w r", "HMC_STORE"),
        ("这次不急着开官方战役，你想试什么？",
         "用随机地图看看这回配到什么城和地形|进编辑器摆出自己想看的开局场景", "w i", "HMC_BLADE"),
        ("再玩这款你最愿意留哪种收尾？",
         "把一份旧战役接到下张地图|在单张地图上把想去的地点走一圈", "s w", "HMC_STORE"),
    )),
]


PACKS = [pack(
    "homm3complete", "魔法门之英雄无敌III", ["steam-4921760"],
    "Ubisoft、New World Computing 1999 原版及两部官方资料片，其后同 App Windows 发行",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("使用可验证的旧版 PC 手册，主游戏与两部官方资料片；没有将高清版的专属界面、非官方模组或未发售重制写入题目。",),
)]
PACKS[0]['sources'] = SOURCES
