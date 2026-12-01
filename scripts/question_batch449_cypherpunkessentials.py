"""基本操作 PlayClass 2021 Steam 版交互视频游戏课程，取《黄金宝藏》岛地图、恩尼格玛展示、纸上符号、现代绿屏、3D讲解和各章节观看顺序。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("CPEP_STORE", "基本操作正式简中 Steam PC 版",
           "https://store.steampowered.com/app/1700250/Cypherpunk_Essentials/?l=schinese",
           "official_store", "Windows/macOS、本体交互视频、寻宝、古典与现代课程、角度和参数实时学习"),
    source("CPEP_ARCH", "基本操作原官网留存，交互活动与章节目录",
           "https://archive.is/LNIsT",
           "official_guide", "原项目 EP02 黄金宝藏与金甲虫、EP03 一个时代的终结、课程反馈与章节主题"),
    source("CPEP_MODEL", "基本操作桌面原版实机：黑白立体讲解示例",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1700250/ss_e05a99aaa108a7ed3dbfd5cdfbd52abb2a5d9174.1920x1080.jpg?t=1633784823",
           "official_guide", "课程可调整 3D 视角、轮数和前后层图板，以及查看讲解的入口"),
    source("CPEP_ENIGMA", "基本操作桌面原版实机：Enigma 木桌历史展品交互",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1700250/ss_162c15b0018c4638cd5395212713886a7a241d85.1920x1080.jpg?t=1633784823",
           "official_guide", "打字键、物件外观、纸上故事文字和课程动画"),
    source("CPEP_ISLAND", "基本操作桌面原版实机：《黄金宝藏》小岛与望远镜道具实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1700250/ss_94b9ea2b550561ee37e45f09d6e1756df38eadcc.1920x1080.jpg?t=1633784823",
           "official_guide", "游戏罗盘、岛、文本、道具栏及望远镜"),
    source("CPEP_TABLE", "基本操作桌面原版实机：《黄金宝藏》旧纸、符号和字母板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1700250/ss_83288f87d03658cba2a8a23a08a8af23949d57a3.1920x1080.jpg?t=1633784823",
           "official_guide", "游戏字条、水渍纹理、边栏和撤回/历史预览按钮"),
    source("CPEP_SCREEN", "基本操作桌面原版实机：现代章节绿色动画实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1700250/ss_69084c41742f82eea979c11b852f17a8dfd27f6a.1920x1080.jpg?t=1633784823",
           "official_guide", "绿色画框、符号面板、教学记录和状态界面"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("island", "《黄金宝藏》找道具与叙事", (
        ("在《黄金宝藏》的岛边，旁白还在说话，道具栏刚多了望远镜。你先看什么？",
         "把旁白听完，想知道是谁找到的|先点望远镜，看道具栏怎么变化|在画面里先认出小岛、海湾和罗盘", "s f w", "CPEP_ISLAND CPEP_ARCH"),
        ("海岛上方有罗盘，右边摊着几个物件。还没正式解谜，你想先熟悉哪样？",
         "来回看看道具栏有什么|转看小岛和水面，记住这张图|把威廉·基德留下的故事读完再选", "c w s", "CPEP_ISLAND CPEP_ARCH CPEP_STORE"),
        ("第一次拿到望远镜，原本的小岛画面还在后面。接着会做什么？",
         "先把望远镜提示读清楚|想试着看这个游戏物件有什么反馈|先把画面上的地图方位认回来", "s f y", "CPEP_ISLAND"),
    )),
    ("paper", "原作字条的字迹与纸面布局", (
        ("《黄金宝藏》给出一张旧纸条，上面全是符号。你第一步会做什么？",
         "先从纸上读一遍，认熟几种形状|先看右侧的互动区怎样排|先听接下来的故事，想知道那张纸哪来的", "p y s", "CPEP_TABLE CPEP_ARCH"),
        ("羊皮纸上的符号和字母表放在一屏，你没弄懂刚才看的哪里。准备怎么继续？",
         "把两张纸分开看，找自己还记得的那一段|用界面历史回看刚才的一屏|回到旁白，重听开头故事", "p y s", "CPEP_TABLE CPEP_ARCH"),
        ("做完一小块纸面互动，右边能撤回。你比较想做什么？",
         "保留现在的进度，再看看其他部分|撤回上一笔，想验证自己刚才看懂没|先多看看纸上的图样，再碰下一项", "q p a", "CPEP_TABLE"),
    )),
    ("hardware", "课程 Enigma 展品和不同观看方式", (
        ("「一个时代的终结」里出现木桌上的 Enigma。你先看哪种细节？",
         "看它像旧打字机的外表和纸条|看演示怎样把东西一步步摆出来|先听旁白为什么要介绍这台机器", "a f s", "CPEP_ARCH CPEP_ENIGMA"),
        ("旧机器的键盘和右侧的纸页同时出现。你在课里会先点什么？",
         "先看看纸上哪些字会随演示变|先看机器上的部件形状|先暂停看一眼画面，等想清楚再接着看", "f a p", "CPEP_ENIGMA CPEP_STORE"),
        ("看过一遍木桌机器，第二遍你会多留时间给哪里？",
         "回头看物件的一处细节|听清这台机器出场时讲的历史|看看切回讲课画面时会出现什么图", "a s w", "CPEP_ENIGMA CPEP_ARCH"),
    )),
    ("model", "立体模型、平面示意和讲解菜单", (
        ("黑白讲解板里能看一个立体模型，也有旁边的说明。你先看哪里？",
         "试着换个观看角度，看板子怎样叠着|先听旁白再看模型|点开另一种示意，想看平面图是否更容易懂", "w s p", "CPEP_MODEL CPEP_STORE"),
        ("你已经转过立体图，旁边还有说明入口。接下来想做什么？",
         "点进说明，验证自己刚才看明白没|继续换一种视角，想找一张最好懂的图|先接着看这个章节的叙事，之后再回来", "p a q", "CPEP_MODEL CPEP_STORE"),
        ("同一讲有黑白模型和绿色屏幕。想对照着看，你会先从哪边开始？",
         "先把结构图的部件认清|从绿屏里的互动开始，自己看变化|先把整段视频听完，再回看其中一张图", "y f s", "CPEP_MODEL CPEP_SCREEN CPEP_STORE"),
    )),
    ("experiment", "软件提供的改变显示、重播和空白练习", (
        ("讲解板上刚改一个演示选项，整个图跟着变。你愿意怎么用这一会儿？",
         "再改一处，看看变化还能怎么表现|回原设置，对照前后两张图|回到旁白，想把画面变化听明白", "i p s", "CPEP_MODEL CPEP_STORE"),
        ("第一次看完演示，想确定自己记住没有。接着会怎么安排？",
         "把演示重新走一遍，尽量自己跟上|先看另一个章节，带着现在的理解去试|停在模型这儿，再从不同角度过一遍", "t w y", "CPEP_MODEL CPEP_STORE"),
        ("你想向同伴解释一个画面。黑白模型和一屏文字都在，你会先用哪个？",
         "动一下模型，让他自己看是什么变了|带他听一小段旁白的解释|给他看这段最有意思的场景，再让他选", "f s o", "CPEP_MODEL CPEP_STORE"),
    )),
    ("terminal", "绿屏教学页、图形和动画", (
        ("绿色界面上，图形表占一大块，下面还有刚才的操作记录。你先看哪儿？",
         "看这张符号表的样子|看自己的记录，找刚才做到了哪|先听这段接下来还要展示什么", "a y s", "CPEP_SCREEN CPEP_STORE"),
        ("换到绿屏画面后，你没立刻认出每个小框。你会怎么做？",
         "从最大的一块开始，一项项过|先认右边的状态区，确认是什么阶段|留着这一屏继续看，等下次出现再比较", "y q f", "CPEP_SCREEN"),
        ("现代一章的绿屏和《黄金宝藏》的旧纸风格差很多。想重看一段，你选哪个？",
         "翻回纸条，习惯先从故事看符号|回绿屏，看新旧形式怎么表现同样的小游戏|先重看黑白讲解板，想把顺序接起来", "s p y", "CPEP_SCREEN CPEP_TABLE CPEP_MODEL CPEP_STORE"),
    )),
    ("chapters", "三种课程实际入口和游玩次序", (
        ("只剩一小段时间，想回《成为一名密码朋克》。你从哪段开始？",
         "回《黄金宝藏》，再逛一下岛|看机器的那讲，补没听清的历史|打开三维讲解，专心看一张图", "w s p", "CPEP_ARCH CPEP_ISLAND CPEP_ENIGMA CPEP_MODEL"),
        ("刚听完《黄金宝藏》的开场，想挑一个不同体验再接。会挑什么？",
         "看旧纸条的正式互动|接着看 Enigma 那一讲，想知道时代怎样变|进立体演示，看看跟刚才的讲故事区别在哪", "p s w", "CPEP_ARCH CPEP_TABLE CPEP_ENIGMA CPEP_MODEL CPEP_STORE"),
        ("同一讲还能回到互动页。快关游戏时，你想怎样收尾？",
         "把这一段玩完整，记住自己做到哪|先把这讲配的故事听完|重开之前那个小演示，看看自己能认出来吗", "q s t", "CPEP_STORE CPEP_ARCH CPEP_MODEL"),
    )),
    ("lesson_balance", "叙事和可操作关卡的真实取舍", (
        ("在一段讲解停住时，可以先动手也可以听完故事。你怎么选？",
         "先按画面试一下，看它会给什么反馈|先听完这段，再回到有互动的一幕|只看几个关键画面，待会儿再串起来", "f s q", "CPEP_STORE CPEP_ARCH CPEP_MODEL"),
        ("你已经听懂了《黄金宝藏》的出场故事，想留一点时间做一件事。做什么？",
         "翻一遍岛上的道具，认认有哪些|回到符号纸面，把刚才没玩的部分接上|听完旁白的后半段再去动手", "c p s", "CPEP_ISLAND CPEP_TABLE CPEP_ARCH"),
        ("同伴也玩过这课，正问海岛的画面和那张字条是什么关系。你会怎么给他看？",
         "把开头的岛和纸条两张都切出来|让他挑一段自己操作，看他注意到哪里|一起听旁白把纸条从哪来说明白", "p o s", "CPEP_ISLAND CPEP_TABLE CPEP_ARCH"),
    )),
    ("memory_story", "《黄金宝藏》的游玩印象", (
        ("回想《黄金宝藏》，你最容易记起的是什么？",
         "海岛上刚拿到望远镜的画面|听到基德和奇怪纸条的开头|旧纸符号一下占满桌面的感觉", "w s a", "CPEP_ISLAND CPEP_TABLE CPEP_ARCH"),
        ("你第一次愿意放慢看这套课，是哪一幕留住了你？",
         "有人在岛上拿到意外的小道具|故事从旁白接到真的能操作的一桌纸|历史机器的外观一下和前一讲不同", "w f a", "CPEP_ISLAND CPEP_TABLE CPEP_ENIGMA CPEP_ARCH"),
        ("想起宝藏篇最有成就感的一点，你想选哪样？",
         "我记住了好几处岛上物件|我能把故事前后串起来|我玩符号纸时没那么怕输错了", "c s t", "CPEP_ARCH CPEP_ISLAND CPEP_TABLE"),
    )),
    ("memory_senses", "古典展具与现代演示风格", (
        ("只留一屏给自己的游玩回忆，你会选哪张？",
         "木桌上像打字机一样的展具|黑白图板层层叠起来的三维示意|绿色操作页里大大小小的画框", "r p a", "CPEP_ENIGMA CPEP_MODEL CPEP_SCREEN"),
        ("回想几种能自己动手的画面，哪种你最愿意再摸索一次？",
         "转一下三维图，试一个更好懂的角度|看看木桌短篇的纸和机器|在绿屏里认清刚才做的几个小动作", "w a t", "CPEP_MODEL CPEP_ENIGMA CPEP_SCREEN"),
        ("你认得出这作的教学画面，最主要是因为哪点？",
         "图和故事总会换成能点进的界面|好几种画风，一眼看到就知道是哪讲|说明和实际操作接得上，愿意重复试", "r a f", "CPEP_STORE CPEP_TABLE CPEP_SCREEN CPEP_MODEL"),
    )),
    ("memory_experience", "真实课内学习反馈", (
        ("这套课里，哪种反馈最能让你感觉自己学进去了？",
         "换角度后，终于看懂三维板的层次|回放一次，能把旧机器出现的原因讲清楚|动过纸页上的互动后，能自己找回进度", "p s t", "CPEP_MODEL CPEP_ENIGMA CPEP_TABLE"),
        ("遇到不懂的地方，你后来多半用哪个办法接上？",
         "去看动起来的示意图，不急着记术语|先把故事听回上一段|回到小游戏，用界面给的反馈再试", "p s t", "CPEP_STORE CPEP_ARCH CPEP_MODEL CPEP_TABLE"),
        ("给自己留一段课内回忆，你会挑哪种？",
         "同一张立体示意从另一个角度忽然看懂了|看完《黄金宝藏》，还在想岛和纸条|从绿屏里的提示认出自己做过的那一步", "p s f", "CPEP_MODEL CPEP_ARCH CPEP_ISLAND CPEP_SCREEN"),
    )),
    ("memory_return", "重新打开桌面原版的具体玩家动机", (
        ("隔一阵再来一次，你最可能先打开哪块？",
         "《黄金宝藏》的岛和道具栏|「一个时代的终结」的机器和历史|一段三维讲解，看自己还认不认识那些图", "w s t", "CPEP_ARCH CPEP_ISLAND CPEP_ENIGMA CPEP_MODEL"),
        ("你要向第一次知道这套课的人介绍一处，愿意玩给他看什么？",
         "岛的望远镜，电脑里会像寻宝一样出现|桌上的历史机器和纸页|一张能自己转角度的现代示意图", "w r i", "CPEP_ISLAND CPEP_ENIGMA CPEP_MODEL CPEP_STORE"),
        ("如果回去只补一个没体验完的部分，你最想补什么？",
         "没看到后半段的故事|只看过正面的一个立体图|纸上符号或绿屏里留下的那段小游戏", "s p t", "CPEP_ARCH CPEP_MODEL CPEP_TABLE CPEP_SCREEN"),
    )),
]


PACKS = [pack(
    "cypherpunkessentials2021", "成为一名密码朋克", ["steam-1700250"],
    "Steam 1700250，2021-08-11 正式 Windows 和 macOS；仅按桌面本体核对。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("题面用于回顾原作里的故事、数学可视化、解谜体验和界面阅读。",),
)]
PACKS[0]['sources'] = SOURCES
