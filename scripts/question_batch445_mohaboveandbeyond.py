"""Respawn/EA 2020 原版 Windows PCVR，虚构战役、OSS 办公室与资料室、纪实展馆《科莱特》、章节尾声、动作舒适设置。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("MOHB_CN", "EA Steam 简中标题与原版 PCVR 本体",
           "https://store.steampowered.com/app/1402320/Medal_of_Honor_Above_and_Beyond/?l=schinese",
           "official_store", "简中官方游戏名、Windows SteamVR 与 Oculus PC、单人、纪录短片"),
    source("MOHB_EA", "EA 原版 PCVR 发售新闻稿",
           "https://news.ea.com/press-releases/press-releases-details/2020/Experience-World-War-II-Like-Never-Before-in-Immersive-VR-Today-in-Medal-of-Honor-Above-and-Beyond/default.aspx",
           "official_release", "突尼斯到法国、战争口述史、全景与游戏章节，《科莱特》短片"),
    source("MOHB_GALLERY", "Meta 原版 PCVR 展馆预告",
           "https://www.youtube.com/watch?v=MOm5_xlVOOk",
           "official_guide", "专为游戏呈现的展馆、360° 全景、参与者与幸存者口述"),
    source("MOHB_COLETTE", "EA 随本体发布的《科莱特》制作说明",
           "https://news.ea.com/press-releases/press-releases-details/2021/Respawn-Entertainment-a-Studio-of-Electronic-Arts-and-Oculus-Studios-Win-an-Oscar-for-Best-Documentary-Short-Colette-at-the-93rd-Academy-Awards/",
           "official_guide", "科莱特与年轻历史学生露西、重返德国、短片位于游戏展馆"),
    source("MOHB_P19", "Respawn 公开 Steam PC 更新 1.19",
           "https://steamcommunity.com/games/1402320/announcements/detail/2935748388713921217?l=english",
           "official_release", "平滑和分段转身、六个任务、所有展馆内容自开局已可看"),
    source("MOHB_P26", "Respawn 公开 Steam PC 更新 1.26",
           "https://steamcommunity.com/games/1402320/announcements/detail/3050595886634494441?l=english",
           "official_release", "单人坐姿、办公桌的章节入口、档案随章节开放、叙事可略、互动必留与 Coda"),
    source("MOHB_HUB", "Respawn 官方 PC 公告记录",
           "https://steamcommunity.com/app/1402320/announcements/?l=english",
           "official_guide", "OSS 办公室有可操作打字机、惯用手腕显示和辅助镜头设置"),
    source("MOHB_RUN", "原版 Windows PCVR 实玩看动画",
           "https://www.oqplay.com/video/medal-of-honor-above-and-beyond-gameplay-on-oculus-quest-2-via-oculus-link/",
           "firsthand_gameplay", "明确为连接 Windows 的原版 PCVR 不是 Quest 独立版，原版空间和角色画面"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("orientation", "突尼斯序幕、医院与法国故事的开端", (
        ("突尼斯的序幕过去，你在医院见到给你介绍情况的人。你先想弄明白什么？",
         "认真听他怎么解释你在哪|看身边的物件和房间，先适应 VR 空间|跟着开头提示把动作练顺再听后面的", "s w t", "MOHB_EA MOHB_RUN MOHB_CN"),
        ("从医院出来，故事要接去法国，OSS 办公室也能逛。你会先看哪里？",
         "进下一章，想知道法国那边是谁在等|留在房间看看桌上的旧物|打开章节菜单，确认自己已经走到哪", "s a q", "MOHB_EA MOHB_P26 MOHB_HUB MOHB_RUN"),
        ("序幕告诉你为什么会加入 OSS。打算继续时，你最想先做哪样？",
         "接着看法国组的剧情|把自己常看的 VR 画面设置调顺|进展馆，先听一位真人说的历史", "s y o", "MOHB_EA MOHB_CN MOHB_GALLERY MOHB_P19"),
    )),
    ("comfortable", "PCVR 实装分段、平滑、坐姿和惯用手", (
        ("刚回 OSS 办公室，你觉得转身一下走得太多。你想怎么调？",
         "试试平滑转身，看看自己舒服不舒服|留在分段转身，再找适合的节奏|先在办公室多适应一会儿，不急着进关", "i y t", "MOHB_P19 MOHB_P26"),
        ("准备坐着玩下一章，设置里有坐姿选项。你先做什么？",
         "开坐姿后留在屋里试试高度|先用自己已经适应的设置把章头看完|读一遍辅助选项，看看还有哪些能配合坐姿", "f h y", "MOHB_P26 MOHB_RUN"),
        ("腕上提示刚换到惯用手一侧。你想先在哪儿试它？",
         "在办公室读一次任务提示再出门|直接进故事，边走边看一遍|切回自己更熟的手侧，先保留原来手感", "t f h", "MOHB_HUB MOHB_P26"),
    )),
    ("office", "OSS 办公室的桌面、打字机、章节选单", (
        ("OSS 办公室的桌上有打字机，任务菜单也在旁边。你会先碰哪个？",
         "试试打字机，想看看它有没有回应|打开任务菜单，把这一章接上", "i q", "MOHB_HUB MOHB_P26"),
        ("从一章回到 OSS 办公室，档案室的标识就在附近。你愿意花时间去吗？",
         "先进资料室看刚开放的地方|在办公室看看桌面，休息一下再说|直接把下一章打开，趁故事还记得", "c h q", "MOHB_P26 MOHB_HUB"),
        ("在办公室用手操作完一次物件，下一段故事还没开。你想怎么用空当？",
         "试试和刚才不同的物件反应|找下次要看的档案入口|从章节菜单挑回上次想重看的部分", "i c s", "MOHB_HUB MOHB_P26 MOHB_RUN"),
    )),
    ("archive", "每个任务解锁资料室与全开纪实展馆", (
        ("刚结束一个主任务，OSS 档案室有了新区域。接着玩之前你会去看吗？",
         "进去看新增内容，再决定下一章|把故事顺着走，回头一起翻档案|去展馆，想先听对应年代的真人讲述", "c q o", "MOHB_P26 MOHB_P19 MOHB_GALLERY"),
        ("你手上只剩十分钟，档案室刚开新部分，展馆已经全开。你想留给哪边？",
         "看这章对应的档案新房间|挑一段纪录片，完整地听完|把几处档案入口先认一下，下次回来", "c o y", "MOHB_P26 MOHB_P19 MOHB_EA"),
        ("在 OSS 档案室看完一处，你还记得刚打过的剧情。接着做哪件事？",
         "再看一下游戏档案和刚才章节能不能对上|回到任务选单继续剧情|去挑一段真人访谈，听听他们怎么记这些事", "p q s", "MOHB_P26 MOHB_GALLERY MOHB_EA"),
    )),
    ("documentary", "原版内真人口述、地点与 360°", (
        ("第一次打开纪实展馆，你想先看一段口述，还是走进一处全景？",
         "先看访谈，听本人说他记得什么|先开 360 度全景，自己转头看看", "o w", "MOHB_GALLERY MOHB_P19 MOHB_EA"),
        ("展馆能按任意顺序看，几个地点你都认得。你会怎样选第一段？",
         "挑刚在游戏章节里看过的地方|挑一位自己不了解的讲述者|按展馆目录慢慢走，看一段记一段", "p o y", "MOHB_P19 MOHB_GALLERY MOHB_EA"),
        ("在展馆听完一位亲历者，旁边还有相同场地的全景可看。接下来怎么选？",
         "打开全景，将讲述和地方对应起来|继续选另一人的访谈，想听不同记忆|关掉展馆，把这段留一会儿再去开下一章", "p o r", "MOHB_GALLERY MOHB_EA MOHB_P19"),
    )),
    ("colette", "Respawn 开场即可观看的《科莱特》", (
        ("展馆有《科莱特》，也有比较短的访谈。你只想看一样，先点哪个？",
         "留够时间看完科莱特和露西的旅程|先看一段短访谈，想听另一个亲历者|先选一处全景，看看游戏关卡以外的地方", "s o w", "MOHB_COLETTE MOHB_GALLERY MOHB_P19"),
        ("看完露西陪科莱特重返德国之后，你还想把几分钟用在哪？",
         "再想一想片里两人说过的事|找另一个有亲历者的访谈，再听一个人的记忆|先回到单人故事，想比较游戏场面和纪录片", "s o p", "MOHB_COLETTE MOHB_GALLERY MOHB_EA"),
        ("你准备带朋友看看这部游戏的展馆，有《科莱特》和若干全景。第一站怎么挑？",
         "先跟他看一段《科莱特》|让他挑个地点体验 360 度|找一段访谈，让他先知道展馆是谁在说话", "s w o", "MOHB_COLETTE MOHB_GALLERY MOHB_P19"),
    )),
    ("campaign_flow", "六任务、叙事与章节完成的时机", (
        ("第二次玩一个主任务，开始会先播一段简报。你会怎么处理？",
         "完整听完，想重新理解角色的处境|略过已看过的那一小段，接回正式游玩|停一下换好舒适设置，再听这一章", "s q y", "MOHB_P26 MOHB_P19"),
        ("刚看到一个大任务的完成屏，你想接着怎么用这一轮时间？",
         "接着去下一章，想知道故事走到哪|回办公室看这回新开的档案|打开纪实展馆，听一段真实讲述", "q c o", "MOHB_P19 MOHB_P26 MOHB_GALLERY"),
        ("你玩的是 PC 版单人，过场里人物要递给你物件。你更倾向怎么接？",
         "等他说完，再伸手接|照着现在的动作先接下，看看反应|先认清这个角色是谁，再留意递来的东西", "o i r", "MOHB_P26 MOHB_RUN MOHB_EA"),
    )),
    ("chapter_tone", "突尼斯、法国、尾声的实际选段", (
        ("从突尼斯的亮色切到法国的村镇，头显里气氛一下变了。你最愿意先留意什么？",
         "建筑轮廓和光线|我们从序幕之后为什么会到这里|法国角色开口时的语气和表情", "a s o", "MOHB_EA MOHB_RUN"),
        ("最后一个任务结束后，Coda 的尾声已经开始。你愿意先留在哪？",
         "把尾声完整看完，给这段故事收个尾|之后回 OSS，想看看最后新开的档案|之后回展馆，听历史人物自己的结尾", "s c o", "MOHB_P26 MOHB_GALLERY"),
        ("今晚有空重看一个单人片段，你要从哪里开始？",
         "重看突尼斯到医院的开头|回法国章节，看看人物第一次见面|先打开早期任务简报，跟一小段就收", "r o q", "MOHB_EA MOHB_P26 MOHB_RUN"),
    )),
    ("memory_archive", "回顾虚构跑章与纪实之间的切换", (
        ("游戏里最让你想走进展馆是因为哪样？",
         "刚玩到一个地方，想看看真实地点|开始好奇是谁亲历过那段历史|想把打完一章后的时间留给安静的片段", "p o h", "MOHB_EA MOHB_GALLERY MOHB_P19"),
        ("回想你读过的 OSS 档案，哪件小事会让你想接着翻？",
         "新房间跟上一章正好能连上|以前看不懂的人和事这回记清了|想把能开的档案空间慢慢看全", "s p c", "MOHB_P26"),
        ("如果只想保留展馆里的一个时刻，你会留什么？",
         "一位亲历者亲口讲过去的声音|自己转头看 360 度的那一次|《科莱特》里露西陪着她的那一段", "o w s", "MOHB_GALLERY MOHB_COLETTE MOHB_EA"),
    )),
    ("memory_character", "看过的单人角色与真人故事记忆", (
        ("想起《超越巅峰》，你最记得谁的声音？",
         "序幕结束后来介绍局势的人|法国章节里跟你说话的角色|展馆里讲自己那段历史的亲历者", "r s o", "MOHB_EA MOHB_RUN MOHB_GALLERY"),
        ("纪录片里，你觉得哪层关系最值得跟别人讲？",
         "科莱特和陪伴她的历史学生露西|科莱特重返过去的地方时对家人的牵挂|回到这些人的真实经历后重新想起游戏章节", "o s p", "MOHB_COLETTE MOHB_GALLERY"),
        ("只留单人剧情的一段，这几个时刻哪个更记得住？",
         "出发前站在办公室等下个任务|初到法国看到场景和角色|某个大任务结尾后终于能停一下", "h r f", "MOHB_EA MOHB_P19 MOHB_P26 MOHB_RUN"),
    )),
    ("memory_vr", "VR 独有的看和操作的实际回顾", (
        ("哪一种小动作最像你想起这副头显里的体验？",
         "侧头看纪实全景的另一面|在办公室真的用手碰一下旧桌上的物件|试出坐姿视角，终于能舒服听完一段对白", "w i h", "MOHB_GALLERY MOHB_HUB MOHB_P26"),
        ("第一次觉得转身选项终于合适，你更喜欢哪点？",
         "房间里查看东西顺了|注意力能留在角色说话上|坐着开一章也能自在看全周围", "f o h", "MOHB_P19 MOHB_P26 MOHB_RUN"),
        ("朋友在显示器上只能看到你面前一小块。哪件事是自己戴头显才更有感觉？",
         "站在纪实全景里看原地点往两头展开|在 OSS 办公室用用手碰游戏里的桌上物件|一转头就是法国场景的另一面", "w i a", "MOHB_GALLERY MOHB_HUB MOHB_EA MOHB_RUN"),
    )),
    ("memory_return", "回访正篇可用的多个入口", (
        ("下次只开这游戏二十分钟，你最有可能做哪件事？",
         "继续自己卡住的单人章节|给没看完的纪录片留出时间|回档案室把之前新开的一处看懂", "q s c", "MOHB_CN MOHB_P26 MOHB_GALLERY"),
        ("如果你想重玩突尼斯到法国的开场，这一次会多留时间给什么？",
         "慢慢适应头显，看清几次场景切换|听角色把开场的对白念完|在 OSS 办公室试试漏掉的交互", "a o i", "MOHB_EA MOHB_RUN MOHB_HUB"),
        ("你想给只看过主线的朋友留下一条游玩回忆。你会提起什么？",
         "《科莱特》让人看到剧情以外的人的经历|新档案在一章章试玩后逐渐打开|最后的大任务之后还有一段自己的尾声", "o c s", "MOHB_COLETTE MOHB_P26"),
    )),
]


PACKS = [pack(
    "mohaboveandbeyondpcvr", "荣誉勋章：超越巅峰", ["steam-1402320"],
    "PC SteamVR 或 Oculus PC 版 App 1402320，2020 正式版及已实装的 1.19、1.26 更新。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("以本体 PC 单人和纪实展馆为体验范围，排除依赖旧服务器的功能；仅取虚拟界面、人物、画面和口述史。",),
)]
PACKS[0]['sources'] = SOURCES
