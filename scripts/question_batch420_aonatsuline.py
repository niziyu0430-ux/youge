from question_authoring import SIGNALS, pack


PREFIX = "AONATSU"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜青夏轨迹 国际 FHD 中文版", "https://store.steampowered.com/app/2185770/?l=schinese", "official_store", "正式 PC 商品、简繁中、FHD、配音及片头片尾。", "2185770"),
    reference("INTRO", "HIKARI FIELD｜青夏轨迹故事介绍", "https://hikarifield.co.jp/aonatsu/introduction.html", "official_documentation", "沿海城市、五人暑假故事和五月开场。", "国际中文版本篇"),
    reference("MIKI", "HIKARI FIELD｜向坂海希", "https://hikarifield.co.jp/aonatsu/character_1.html", "official_documentation", "青梅竹马、达观和海希的相处及学生时代设定。", "角色背景"),
    reference("YUI", "HIKARI FIELD｜仲手川结", "https://hikarifield.co.jp/aonatsu/character_2.html", "official_documentation", "结离开原学校转入，想体验普通校园生活和毕业安排。", "角色背景"),
    reference("KOTO", "HIKARI FIELD｜椎野琴音", "https://hikarifield.co.jp/aonatsu/character_3.html", "official_documentation", "琴音加入初期的态度、原校和逐渐信任团体。", "角色背景"),
    reference("CHI", "HIKARI FIELD｜榊千寻", "https://hikarifield.co.jp/aonatsu/character_4.html", "official_documentation", "与海希和达观的既有三人组、照顾朋友和篮球。", "角色背景"),
    reference("ROUTE", "Steam 社区｜国际中文版路线实玩记录", "https://steamcommunity.com/sharedfiles/filedetails/?id=2898547117", "firsthand_gameplay", "五月两选，其余五处有三人，个人线及用存档回到选择。", "只用文章简明路线段，避开其他内容"),
    reference("PLAY", "3DM｜青夏轨迹国际中文版实玩评测", "https://www.3dmgame.com/score/3742893.html", "firsthand_gameplay", "五月计划、群聊演出、海希的双时间线、结的海之屋、琴音的音乐梦想。", "取普通友情、校园与成长情节"),
    reference("ACH", "Steam｜青夏轨迹公开游戏成就", "https://steamcommunity.com/achievements/2185770", "official_documentation", "游戏内主篇章节完成与各人物线记录。", "只引用本体章节"),
    reference("BUILD", "SteamDB｜2185770 Windows public", "https://steamdb.info/app/2185770/depots/", "community_reference", "正式 public Build 11783789。", "仅核版本"),
]


SLOTS = [
    ("五月初见谁", "第一个故事分岔只有海希和仲手川结。", [
        ("五月第一次能选故事，你会先看海希还是结？", "ROUTE MIKI YUI",
         [("向坂海希，想看发小现在怎么相处", "h"), ("仲手川结，想看转来的人怎么看他们", "w")]),
        ("达观他们才提到暑假计划。读完这段，你接着怎么读？", "INTRO PLAY",
         [("继续看，想知道他们最后想做哪件事", "q"), ("回顾几句，看看三个人各自怎么想", "r")]),
        ("结第一次说起「青夏」。这一段你会怎么过？", "INTRO PLAY",
         [("停一停，想想她为什么这样叫", "p"), ("先记住这个叫法，接着往暑假读", "s")]),
    ]),
    ("留个存档还是读到底", "视觉小说读者取舍，不发明额外路线按钮。", [
        ("读到五月两条路的分岔，你会先留一个单独档吗？", "ROUTE",
         [("留一份，之后回来试另一条", "i"), ("先照直觉读完这条，有兴趣再重开", "s")]),
        ("琴音后来也出现在选项里。你会临时换人吗？", "ROUTE KOTO",
         [("会，之前没看过她的故事", "w"), ("继续选已经看上心的那位", "r")]),
        ("你已连续选了结，到后一次分岔时想试琴音。你会？", "ROUTE YUI KOTO",
         [("先把结的这条读到结尾", "q"), ("趁可以选，点开琴音在想什么", "w")]),
    ]),
    ("第一次出现三个人选", "变更方向时角色和事由分明，选项与中文本篇对齐。", [
        ("海希、结、琴音都能选时，你先点谁？", "ROUTE MIKI YUI KOTO",
         [("海希，跟着原来那几个朋友", "h"), ("结，看看她会把暑假安排成什么样", "g")]),
        ("五月选过海希。下一次见到结的选项，你会试吗？", "ROUTE MIKI YUI",
         [("继续海希，想把第一段的关系接上", "s"), ("试结，想看同一阵子从她那边是什么样", "r")]),
        ("琴音刚进到几个人中间，不太合群。下次能选人，你会？", "ROUTE KOTO",
         [("先点琴音，想听她自己怎么说", "r"), ("留在已读的那条，顺着原来的关系看", "s")]),
    ]),
    ("看谁的暑假事", "结线和琴音线以实际阅读动作出题，并设第一章替换。", [
        ("结的海之屋计划刚说出来，你是先读细节还是往后看？", "YUI PLAY",
         [("读慢点，看看她准备怎么把大家叫到一起", "y"), ("往后看，想知道其他人答不答应", "o")]),
        ("琴音谈到想做音乐。你会怎样看这一段？", "KOTO PLAY",
         [("跟着她的节奏，读到她讲完想做什么", "r"), ("把这次对话记下，接着看大家能帮什么忙", "q")]),
        ("五月只读了海希一边，结的那段没看。你想怎么补？", "ROUTE",
         [("这次先读一条，不改顺序", "s"), ("回到五月分岔，把结的开头也看一遍", "r")]),
    ]),
    ("群聊和当下", "只问真实群聊展示、读法或可选路线，未播放分支走共通。", [
        ("五个人准备暑假时，群聊一条接一条弹出。你会怎么读？", "PLAY",
         [("留意谁回了谁，慢慢看完", "o"), ("看清约定做什么就接着往后读", "q")]),
        ("海希线插回三年前，你会先读这一段还是先回看当下？", "MIKI PLAY",
         [("先看旧事，想知道关系从哪儿变的", "p"), ("先回顾当下那几句，带着疑问继续", "s")]),
        ("千寻跟达观、海希在一起时说话很直接。读完你会多留意哪边？", "CHI PLAY",
         [("看看话里有没有替两人着想的地方", "r"), ("继续读，想看另外两个人怎么接话", "o")]),
    ]),
    ("音乐与阅读速度", "本篇开片头、配音和不同背景可实践的读法。", [
        ("KOTOKO 的片头一响，你会听完再进故事吗？", "STORE PLAY",
         [("听完，把这个夏天的感觉接上", "a"), ("第二次就略过，想直接回到分岔", "q")]),
        ("结转学后第一次在那群人面前说话，你通常怎么读？", "YUI PLAY",
         [("听她把这一段配音说完", "a"), ("看完文字就接着读后面几个人的反应", "o")]),
        ("读到海边画面切出来，正好没有新选项。你会停一下吗？", "INTRO PLAY",
         [("会，看看海和天的颜色", "a"), ("顺着下一句，想早点知道暑假打算", "s")]),
    ]),
    ("一条故事结束之后", "结局后重读选择或继续看字幕，另有早期回档替换。", [
        ("海希线读到结尾，你下一步想做什么？", "ROUTE MIKI PLAY",
         [("回看三年前那段，补之前没弄清的话", "p"), ("回五月开另一条，看看别人这段夏天", "w")]),
        ("结线的海之屋故事读完了，要不要换一个人的开头？", "YUI ROUTE PLAY",
         [("先重读结刚转学时的表现", "r"), ("回分岔，开始琴音或海希的故事", "c")]),
        ("第一次分岔前已有存档。想知道另一人那段，你会什么时候读？", "ROUTE",
         [("这个选项读完就读档，把开头都看了", "c"), ("等整条个人线完了再回五月", "q")]),
    ]),
    ("把下一次选择留给谁", "每个选择都对应持有存档、真实三人选或普通片尾。", [
        ("再见到琴音的选项时，你会为了音乐这条线换人吗？", "ROUTE KOTO PLAY",
         [("换，想看看她的计划后来怎么成形", "w"), ("沿现在的人物选项，把原线读清楚", "r")]),
        ("读过一次五月，再进同一档时，你会用什么读法？", "ROUTE PLAY",
         [("快一点走共通章，留时间给新故事", "q"), ("仍按第一次速度读，看看当时没注意的关系", "p")]),
        ("第一次到个人线片尾，结束音乐开始。你会怎么做？", "STORE PLAY",
         [("听完片尾再回标题", "a"), ("回选择附近的档，想看看另一位", "w")]),
    ]),
    ("从三个人到五个人", "共通线中的可答关系、名字与夏日计划。", [
        ("原来三人早就约好过暑假。你最想知道什么？", "INTRO PLAY",
         [("达观、海希、千寻怎么一直凑在一起", "r"), ("新人加入后，原来计划会怎么变", "s")]),
        ("第一次看到结和琴音也进了群聊，你最记得什么？", "PLAY YUI KOTO",
         [("谁跟谁接话以后熟起来", "o"), ("大家从随口一说开始做同一件事", "g")]),
        ("千寻说话粗，可部分小事他一直记得。哪一点留在你脑子里？", "CHI PLAY",
         [("他对达观和海希一直放心不下", "r"), ("几个人已经习惯互相打岔的语气", "h")]),
    ]),
    ("哪条暑假有余味", "海希线和结线各有一题，另有琴音加入时的共通章替换。", [
        ("看过海希线，你更记得三年前还是这个暑假？", "MIKI PLAY",
         [("三年前，终于知道有些误会怎么来的", "p"), ("这年夏天，三人原来还能继续谈下去", "s")]),
        ("海之屋那段你还记得什么？", "YUI PLAY",
         [("结真的把想法变成一件要做的事", "g"), ("大家一起围着开店计划忙起来", "o")]),
        ("琴音刚进小团体，有些话说得不太客气。你对谁更好奇？", "KOTO PLAY",
         [("想知道她为什么起初不愿相信大家", "r"), ("想知道原来那几位会怎么带她一起玩", "o")]),
    ]),
    ("声音和画面", "早期背景与人物演出分别能回顾。", [
        ("提到《青夏轨迹》，你脑子里先出现什么？", "STORE INTRO PLAY",
         [("海边小城一路都是蓝色", "a"), ("那群人坐下来商量暑假", "o")]),
        ("回头想五月那段，你更愿意重听谁？", "STORE MIKI YUI PLAY",
         [("海希跟达观熟得不用客气的时候", "h"), ("结刚进来，还在打听大家日常的时候", "w")]),
        ("读完一段群聊后，你还会记住哪部分？", "PLAY",
         [("几个头像和回话挨着出现的感觉", "a"), ("群里讨论的小事后来真的做了", "g")]),
    ]),
    ("怎么读完这一个夏天", "每个替换均可基于共通线或任何已获基础结尾。", [
        ("只读一个人的线，你会把哪部分当作这一回的收获？", "ROUTE PLAY",
         [("终于知道某个人真正担心什么", "r"), ("读完一个完整暑假、看见它走到哪里", "s")]),
        ("从结局回到标题时，是什么让你还想再开？", "ROUTE PLAY",
         [("想换人看看她所见的这个夏天", "w"), ("记住得最深的一段，想再读仔细些", "s")]),
        ("如果只重看共通线的一幕，你会选哪儿？", "INTRO PLAY",
         [("五人都在，群里讨论暑假做什么", "o"), ("主要人物第一次一起出现在海边小城", "h")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "只用三条人物线的基础故事和 PC 选章阅读，具体写五月、群聊、海边、音乐节与个人视角，不用额外剧情。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.aonatsu-line-fhd", "青夏轨迹", ["steam-2185770"],
    "Steam Windows App 2185770，GIGA／Entergram 制作、HIKARI FIELD 发行的《青夏轨迹》国际中文版 FHD 本篇，public Build 11783789。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2022-12-02 发行，Steam FHD 1920 × 1080，简繁中文界面和字幕，以及日配。",
           "只有五月分岔可选海希或结，余五次可选海希、结和琴音；阅读题只要求 PC 本体。",
           "锁路线、海之屋或个人结局题位均可换到共通章。所有回顾仅限普通校园、友情和成长情节。",),
)]
