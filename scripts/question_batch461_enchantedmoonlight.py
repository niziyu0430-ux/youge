"""《今夜，妖异之吻 ～绮龙・千影・雪之丞篇～》Steam Windows 本体。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("MOONKCY_STORE", "Steam 日英 Windows 本体",
           "https://store.steampowered.com/app/2229250/Enchanted_in_the_Moonlight_Kiryu_Chikage_Yukinojo/?l=english",
           "official_store", "图书馆、神社、具有古老法力的女主、绮龙千影雪之丞、三季列表和专属绮龙后续，PC 片头"),
    source("MOONKCY_PUB", "Voltage 对 Windows 两组产品的发行说明",
           "https://prtimes.jp/main/html/rd/p/000001231.000002633.html",
           "official_release", "2023-03-22 Windows 发行、日英；绮龙继承压力、千影目标及过去、雪之丞经历"),
    source("MOONKCY_CHOOSE", "发行商 Windows 人物页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229250/ss_89f329d6f5580edad58e72156ebdb1d4eb2c5424.1920x1080.jpg",
           "official_product", "三位人物可切换，右上阅读进度，Relation 与 Detail"),
    source("MOONKCY_CHAPTER", "发行商 Windows 章节页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229250/ss_d7128fb8ca75a3d8c64c5148610f1378c46d0773.1920x1080.jpg",
           "official_product", "正篇、His PoV、后日谈、续集、第二季序章、自然顺序与选择"),
    source("MOONKCY_ROOM", "发行商 Windows 普通和室对话",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229250/ss_84c23ed542f6294693debb941270b0f2757c8094.1920x1080.jpg",
           "official_product", "千影谈契约，普通和室，Backlog 与 Menu 按钮"),
    source("MOONKCY_REVIEW", "玩家实读 Windows 绮龙组的起始选择与正常结局",
           "https://steamcommunity.com/app/2229250/reviews/?browsefilter=toprated&l=english",
           "firsthand_gameplay", "序章后真实路线选择、章节菜单接续、选项关联正常结局"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("prologue", "图书馆和家中神社的序章", (
        ("序章里，女主白天在图书馆，家里还有神社。你先想弄清什么？",
         "神社怎么牵上她遇到的妖异|她原来的生活是怎么被打断的", "p s", "MOONKCY_STORE"),
        ("听见几个妖异说能保护女主，契约还没选。你更想先弄清什么？",
         "各自为什么肯出面|她自己的力量会带来什么变化", "o p", "MOONKCY_STORE MOONKCY_PUB"),
        ("女主听见家族的力量来历时，你会留意哪边？",
         "先把神社和她的身世对上|先听看似最难接近的那个人怎么说", "p o", "MOONKCY_STORE MOONKCY_PUB"),
    )),
    ("choose", "Windows 人物页的三个真实方向", (
        ("人物页看到绮龙、千影、雪之丞。你先开谁的故事？",
         "绮龙，想看继承人的难处|千影，想知道他为什么那么看重力量|雪之丞，想弄明白他的往事", "r s p", "MOONKCY_STORE MOONKCY_CHOOSE MOONKCY_PUB"),
        ("读完一位妖异的一段主线，另两位的进度还空着。你接下来怎么选？",
         "继续熟悉的人，把他的看完|开另一位，比较同一序章后怎么发展", "q i", "MOONKCY_CHOOSE MOONKCY_CHAPTER MOONKCY_STORE"),
        ("绮龙的人物图已经熟了，导航还能转到另外两人。你先做什么？",
         "先查看绮龙还没读的内容|先转到没读过的妖异，看看介绍", "c w", "MOONKCY_CHOOSE"),
    )),
    ("detail", "角色页实际有关系、详情与阅读进度", (
        ("第一次把绮龙翻到人物页正中，你点什么？",
         "点 Relation，先看和其他人的关系|点 Detail，先认识他自己", "o r", "MOONKCY_CHOOSE"),
        ("人物页的进度只读了一部分。你当晚怎么安排？",
         "顺着进度把旧章读完|边看关系页边换一位了解", "q o", "MOONKCY_CHOOSE MOONKCY_CHAPTER"),
        ("把雪之丞从左边切到正中后，你会怎样进入这条线？",
         "先查角色详情|直接进章节，从故事认识他", "p s", "MOONKCY_CHOOSE MOONKCY_CHAPTER"),
    )),
    ("kiryu", "绮龙的继承人身份及可读剧目", (
        ("读到绮龙拿契约当作继承人的职责，你更想跟哪一点？",
         "看他怎么面对族里一直压着的事|看他单独跟女主说话时的态度", "r o", "MOONKCY_PUB MOONKCY_CHAPTER"),
        ("绮龙正篇刚读完，看到 His PoV 和后日谈。你先点什么？",
         "His PoV，回头看他为什么那样想|后日谈，先看之后发生什么", "r s", "MOONKCY_CHAPTER MOONKCY_STORE"),
        ("绮龙目录最后还有专门的婚礼篇。你会怎样读？",
         "等把他的普通章节补齐再开|想知道这一线怎么收，就先去看它", "c s", "MOONKCY_STORE MOONKCY_CHAPTER"),
    )),
    ("chikage", "天狗千影的角色线", (
        ("千影又把力量挂在嘴边，你会先留意什么？",
         "留意他说起成为族长时的样子|留意他的过去怎么让他在乎这些", "r s", "MOONKCY_PUB"),
        ("千影在和室里说契约对双方都有用。你接下来怎么读？",
         "读下一句，看看女主自己怎么想|先开 Backlog，回看他前面说了什么", "s p", "MOONKCY_ROOM"),
        ("千影目录下能读同一段事的另一个视角。你会先补什么？",
         "读他的视角，看他眼里什么最重要|先读续篇，看选择以后关系怎样变化", "r q", "MOONKCY_STORE MOONKCY_CHAPTER MOONKCY_PUB"),
    )),
    ("snow", "雪之丞的过去和他当下的态度", (
        ("发现雪之丞过去有一段没放下的故事，你先往哪读？",
         "追过去发生了什么|先听现在的雪之丞怎么解释自己", "p r", "MOONKCY_PUB"),
        ("雪之丞对女主的态度突然变冷，你会怎么处理？",
         "停一下，回看他之前的说法|接着读，等篇章把往事说开", "p s", "MOONKCY_PUB MOONKCY_ROOM"),
        ("雪之丞的正篇读完，目录还能点其他部。你接哪篇？",
         "先看他的角度，弄明白先前的态度|先看第二季现在的关系怎样过下去", "r s", "MOONKCY_STORE MOONKCY_CHAPTER"),
    )),
    ("archive", "三季及章后内容的明确选择", (
        ("目录里同时有 Season 2 序章和 Season 1 后日谈。你先开哪边？",
         "把第一季的后日谈补好|先看第二季从哪里接上", "c s", "MOONKCY_CHAPTER MOONKCY_STORE"),
        ("一条线从主故事一直排到续篇后日谈。你倾向怎么读？",
         "照目录从上到下一项项读|先挑还没读过又最关心的一项", "y i", "MOONKCY_CHAPTER MOONKCY_STORE"),
        ("重开时已经记得那位妖异的第一季。你从目录怎么接？",
         "跳到自己最想回看的具体一幕|按目录接还没读完的连续一段", "h q", "MOONKCY_CHAPTER MOONKCY_STORE"),
    )),
    ("backlog", "Windows 正篇界面", (
        ("和室一段说话有一句没看清，左下能开 Backlog。你怎么选？",
         "回看，把那句和前文对上|继续往下读，看看后面怎么接", "p s", "MOONKCY_ROOM"),
        ("PC 版开头加了片头演出。第二次开时你先做什么？",
         "再看片头比较角色印象|直接回人物页选没看完的线", "a q", "MOONKCY_STORE MOONKCY_PUB MOONKCY_CHOOSE"),
        ("读到一个没预料的结果，目录能回到那一章。你会怎么做？",
         "回那章试试另一种对话选择|留下这一轮的结果，先读下一章", "i s", "MOONKCY_CHAPTER MOONKCY_REVIEW"),
    )),
    ("stylememo", "回顾粉色主菜单、妖异外观及室内", (
        ("想到人物页，你最容易记住哪个造型？",
         "站在中间时绮龙额前的角|千影站到侧边时能看到的黑翼|雪之丞那层浅色薄纱", "a w s", "MOONKCY_CHOOSE"),
        ("要和朋友形容 PC 版的片头，你最想谈哪部分？",
         "几个人还没开口就有各自样子的演出|从图书馆和神社走进妖异世界的感觉", "a s", "MOONKCY_STORE MOONKCY_PUB"),
        ("和室那一幕留下什么印象？",
         "两个立绘前后站着的布局|千影说话时那种一本正经", "a r", "MOONKCY_ROOM"),
    )),
    ("povmemo", "回想人物角度", (
        ("读过正篇和他视角后，你更容易记住什么？",
         "人物自己怎样理解同一件事|知道这些后，再看前面哪里不一样", "r p", "MOONKCY_STORE MOONKCY_CHAPTER"),
        ("讲起绮龙为什么答应契约，你会先说什么？",
         "他背着继承人的位置|只有熟了以后才看到的另一面", "r o", "MOONKCY_PUB MOONKCY_CHAPTER"),
        ("回想千影和雪之丞，你会拿哪一个特点跟人聊？",
         "千影怎么一步步把力量当成目标|雪之丞的过去怎样留在现在的关系里", "r s", "MOONKCY_PUB"),
    )),
    ("chapterlook", "回想选章与普通来龙去脉", (
        ("三季读下来，你最想保留哪种阅读节奏？",
         "顺着一位妖异读完相关小段|每次回来轮换一位读一点", "y i", "MOONKCY_STORE MOONKCY_CHAPTER"),
        ("回顾完成了一位妖异多少章，你更看重什么？",
         "目录里能看到已经读过的内容|还有哪些视角没读过", "c p", "MOONKCY_CHOOSE MOONKCY_CHAPTER"),
        ("想起 PC 的关系页和章节页，你最常回哪一页？",
         "回关系页把人物认清|从章节页接着看下去", "o q", "MOONKCY_CHOOSE MOONKCY_CHAPTER"),
    )),
    ("ending", "路线收束与二刷", (
        ("看过一个结果后，你最想再做什么？",
         "在同一路线试试当时没选的一项|带着这个结果去读另一个人", "i w", "MOONKCY_STORE MOONKCY_CHAPTER MOONKCY_REVIEW"),
        ("回看三个妖异里最投入的一条，你先想到什么？",
         "哪个角色做决定的理由像自己|哪段经历的前后反差最留得住", "r s", "MOONKCY_STORE MOONKCY_PUB"),
        ("想到下次再打开，你更愿意先做什么？",
         "把角色章节的进度补齐|从喜欢的片头或对白再感受一次", "c a", "MOONKCY_CHOOSE MOONKCY_STORE MOONKCY_ROOM"),
    )),
]


PACKS = [pack(
    "enchantedmoonlightkiryu2023steam", "今夜，妖异之吻 ～绮龙・千影・雪之丞篇～", ["steam-2229250"],
    "Voltage 2023 年 3 月发行的原生 Windows 三人篇。中文称呼供搜索，游戏原版语言为日语和英语。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("十二题位分别覆盖公共序章、人物页、三人独立剧情、章节菜单、Backlog、已核的普通结局与片头。仅用本篇角色和无成人细节的故事。",),
)]
PACKS[0]['sources'] = SOURCES
