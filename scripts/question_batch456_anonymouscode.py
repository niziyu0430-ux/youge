from question_authoring import SIGNALS, pack


PREFIX = "ANONCODE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中 Windows 本体", "https://store.steampowered.com/app/2291020/?l=schinese", "official_store", "2037 年中野、哀伤之晨、步论和十字、桃、存档与读档故事。", "原生 PC 正式本体"),
    reference("SPIKE", "出品方完整角色和游戏系统", "https://spike-chunsoft.com/anonymouscode/", "official_documentation", "Hacking Trigger、Manga Trigger、Save & Load、不同语言、2037 中野的角色和起点。", "Steam 原生 Windows，英文与日文语音、简繁中界面"),
    reference("SYS", "Spike Chunsoft 剧情系统示范", "https://www.spike-chunsoft.com/news/spike-chunsoft-inc-releases-new-system-trailer-for-its-latest-installment-in-the-science-adventure-series-anonymouscode/", "official_documentation", "玩家提出读档、步论自己的存档、事件分支与漫画表现。", "PC 同作游戏内可用功能"),
    reference("ZH", "Steam 中文 Windows 实玩与分章路线", "https://steamcommunity.com/sharedfiles/filedetails?id=3034223010&l=schinese", "firsthand_gameplay", "工地火堆、商店街买衣服、中华餐馆、机车行电话与自动存档、倒计时、小津办公室、乃乃赠品、圣诞、结局和生命游戏。", "简中正版同一 App"),
    reference("EN", "Steam Windows 英文实玩与回看菜单", "https://steamcommunity.com/sharedfiles/filedetails/?id=3031935702", "firsthand_gameplay", "普通读档、各分支的触发时间、图库、结局成就、结局后的读档。", "同一 Windows 正式本体"),
    reference("VN", "Kiri Kiri Basara 分章实玩与分支说明", "https://www.kirikiribasara.com/2023/09/03/anonymouscode-100-guide/", "firsthand_gameplay", "章节节点、角色的读档、额外对白/插画及主线/分支延续。", "发行前实玩与正式 PC 同情节"),
    reference("ACH", "Steam 官方 Windows 结局和图库成就", "https://steamcommunity.com/achievements/2291020?l=schinese", "official_documentation", "剧情节点、插画统计与分支体验。", "Steam 正式本体"),
    reference("BUILD", "Steam 独立 Windows 应用实际分发", "https://steamdb.info/app/2291020/depots/", "community_reference", "公版 12151712。", "原生 PC"),
]


SLOTS = [
    ("第一次遇到桃", "能直接从已打开的少量剧情接着读、做书签或暂时回看，不声称不同分支。", [
        ("步论在约好的地方真的遇到了桃，你想先怎么看？", "STORE SPIKE",
         [("接着读，想知道她怎么会出现", "s"), ("先留个档，等下回头看这一段", "c")]),
        ("开篇交代哀伤之晨，你会怎么读？", "STORE SPIKE",
         [("放慢一点，理清时间顺序", "p"), ("先接着看中野的日常", "s")]),
        ("开头十字和步论一起出场，你先跟哪条线？", "STORE SPIKE",
         [("先看两个人平常是怎么搭档的", "o"), ("记一下他们当时在做什么", "p")]),
    ]),
    ("角色第一次求你读档", "二章早期就可体验；问题区分主线与回到火堆后的额外互动。", [
        ("工地火堆旁，步论第一次要你帮他读档。你会？", "ZH SYS",
         [("按游戏指示试一次，亲眼看看变化", "f"), ("先弄清这是他的档还是我的档", "p")]),
        ("步论读档回到火堆，再向你打招呼。你要回应吗？", "ZH VN",
         [("触发一次，想听他还会说什么", "o"), ("继续读，先看剧情接下来往哪走", "s")]),
        ("读档画面上出现步论留的旧时刻，你关注哪边？", "SPIKE SYS ZH",
         [("看返回的是哪一幕", "p"), ("想看步论会怎么用上这个机会", "r")]),
    ]),
    ("不紧急时要按吗", "三个确有额外对白的日常节点。", [
        ("第二章在商店街给桃买衣服，你要触发多一段吗？", "ZH EN",
         [("想看，听听两人没说完的话", "o"), ("先往下读，别打断眼下这段", "s")]),
        ("餐馆里步论后悔没点另一道菜，你会让他回去吗？", "ZH EN",
         [("会，想看看换菜后怎么聊", "i"), ("不按，一顿饭就顺着读下去", "s")]),
        ("乃乃聊到便利店随机赠品时，你想补看吗？", "ZH EN",
         [("触发一下，看看她怎么接话", "c"), ("先去读这一章剩下的主线", "q")]),
    ]),
    ("自己的档和剧情档", "真实普通手动存档、自动记录、后段有配套条件。", [
        ("修车费电话一来，你想先留档吗？", "ZH EN",
         [("手动存一个，方便回来比对白", "y"), ("先继续看，想知道步论怎么答", "s")]),
        ("机车行这段有自动存档，你会回去重看吗？", "ZH EN",
         [("会，想比较按与不按的走向", "p"), ("先留着，等这条线走完再回", "q")]),
        ("第十章步论开始请你帮他存档，你怎么做？", "ZH SPIKE",
         [("马上开自己菜单留一个", "f"), ("先看他怎么开口，再处理存档", "s")]),
    ]),
    ("画面上开始倒数", "剧情倒计时与旁白的可触发都是游戏 UI。", [
        ("第三章倒计时刚亮，你先读哪里？", "ZH VN",
         [("看清步论现在要解决的事", "s"), ("先注意倒计时和对白怎样同步", "p")]),
        ("步论给小津打完电话，旁白还在犹豫。你会怎么读？", "ZH EN",
         [("试触发，想看还有没有新对白", "i"), ("先不按，看那通电话之后发生什么", "s")]),
        ("跑到一个提前结束的分支，你现在读旧档吗？", "ZH EN ACH",
         [("回刚才的自动档，找能继续的节点", "p"), ("先把这条短结局读完整", "c")]),
    ]),
    ("坐下来聊一聊", "不同角色场景与具体真实的额外选项。", [
        ("步论在交响曲咖啡馆和十字聊，你先注意谁？", "ZH STORE",
         [("听十字怎么接步论的话", "o"), ("先顺着步论，弄懂这一段的来龙去脉", "s")]),
        ("台场公园有两段对白可看，你现在按扳机吗？", "ZH EN",
         [("按，想看看另一段背景和插画", "c"), ("直接读，把这次的对白当作原来的路", "r")]),
        ("在小津办公室，步论答错莉迪的题。要重看吗？", "ZH EN",
         [("触发一下，看看答法一换会怎样", "p"), ("顺着错答案继续，先听她的反应", "s")]),
    ]),
    ("漫画和结局", "较早漫画、有中段插图和已开的结局支线。", [
        ("第一次演出切成会动的漫画，你会怎么跟？", "SPIKE SYS",
         [("先看画格之间是怎么接起来的", "a"), ("继续跟人物动作，看故事往哪拐", "s")]),
        ("圣诞礼物那段能多看一幕，你打算怎么读？", "ZH EN",
         [("回去试，想看风都怎么接话", "o"), ("先往主线走，回来再补片段", "q")]),
        ("图库已有新插画，你会回去找遗漏吗？", "EN ACH",
         [("挑已经看过的那一章补图", "c"), ("先把主线读到下一段新插画", "q")]),
    ]),
    ("从哪继续去", "各为已实装的层面，普通读档可从初章答。", [
        ("刚回到游戏主界面，你想从自己哪张档继续？", "ZH EN",
         [("最近的一张，接着看新剧情", "q"), ("靠前一点，先补漏掉的对白", "p")]),
        ("结局后出现不同的步论存档，你先看哪张？", "ZH EN VN",
         [("选我对原来版本记得最清楚的", "p"), ("选最想知道后来怎样的那段", "s")]),
        ("末段出现「生命游戏」菜单，你要看帮助吗？", "ZH EN",
         [("先想想前面几段话，再动手", "p"), ("打开帮助，确认我有没有漏看", "f")]),
    ]),
    ("回想日常", "三处具体二章前后的本体体验。", [
        ("开场说起要私奔，最后却遇到桃。你记住哪点？", "STORE SPIKE",
         [("玩笑忽然变成了真约见", "s"), ("桃一出现，步论的反应全变了", "o")]),
        ("回想买衣服那小段，你更留意什么？", "ZH VN",
         [("步论和桃说话慢慢熟络起来", "o"), ("读档也能多看到一点平常生活", "h")]),
        ("想起「交响曲」咖啡馆，你更喜欢什么？", "ZH VN",
         [("几个人坐下说话的日常感", "h"), ("小事突然接到更大事件的走向", "s")]),
    ]),
    ("屏幕的感觉", "漫画、计时与配音各自真实。", [
        ("第一次看到漫画式演出，你印象最深的是？", "SPIKE SYS",
         [("画格和立绘真的动了起来", "a"), ("剧情刚转折，演出就跟着换了", "f")]),
        ("第三章的倒数，你后来最容易想起哪一点？", "ZH VN",
         [("数字和对白一起催着往前", "f"), ("我当时一直在想该不该提醒步论", "r")]),
        ("听着步论和桃的配音，哪部分最能留住你？", "SPIKE STORE",
         [("安静的对话，能听出两人不熟", "o"), ("说话节奏一快，画面也变紧张", "a")]),
    ]),
    ("我与步论", "第一次参与与后续现实分支都用本体熟悉情境。", [
        ("第一次发现你能让步论回去，哪个感觉更强？", "SPIKE SYS ZH",
         [("终于能亲手改动刚才看到的事", "i"), ("有点像在替步论多想一步", "o")]),
        ("看到一个短结局后回去，你更记得什么？", "ZH VN EN",
         [("终于琢磨出分岔从哪里开始", "p"), ("同样的角色后来走上另一条路", "s")]),
        ("看到角色把你的存档也算进故事时，你想到什么？", "ZH EN SPIKE",
         [("原来读到这里，我也算在场", "r"), ("一下明白了前面留档的意义", "p")]),
    ]),
    ("读完还想找什么", "早期再读和已解锁的末章可替换。", [
        ("只重读开头十分钟，你更想补看什么？", "STORE ZH",
         [("步论、十字、小桃第一次说的那些话", "s"), ("留意当时没认出的线索", "p")]),
        ("看过两个台场公园版本，什么更让你回味？", "ZH EN",
         [("背景讲开之后，两个人更好懂了", "o"), ("同一个公园多了一张插画", "a")]),
        ("最后才发现菜单多出一栏，你更记得哪种感受？", "ZH EN",
         [("原来这一栏也属于剧情", "s"), ("回想前面，线索终于拼了起来", "p")]),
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
            'interpretation_boundary': "所有选择仅作用于视觉小说剧情、玩家存档、步论在剧中的读档和额外对白、漫画及回顾。黑客扳机是游戏内选项名。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.anonymous-code", "匿名代码", ["steam-2291020"],
    "MAGES. 与 Spike Chunsoft 发布的《匿名代码》ANONYMOUS;CODE，Steam 独立 Windows 正式本体，2023-09-08 上线，公开构建 12151712。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 官方简中标题匿名代码，原名 ANONYMOUS;CODE。高冈步论、弓川十字和桃来自商店，玩家中文攻略里通常称后者小桃。",
           "开始章节每槽可换；更后面的圣诞、研究所、生命游戏和多个分支仅在玩家实际经历时作答。",
           "按剧情区别玩家手动存档、系统自动存档和角色自己的虚构存档；不把早期辅助对白当作结局条件。",),
)]
