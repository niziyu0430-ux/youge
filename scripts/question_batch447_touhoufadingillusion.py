from question_authoring import SIGNALS, pack


PREFIX = "TFADING"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Indie Game Order 简中本体", "https://store.steampowered.com/app/2132480/?l=schinese", "official_store", "灵梦春日神社、八云紫隙间、命莲寺庆典和堇子、博丽结界、本体随时可查的词典和非线性读法。", "Windows 原生免费序章，公开 EA"),
    reference("SCOPE", "开发者说明免费序章和付费章区分", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5159491482915757678", "official_documentation", "免费 Windows 本体限序章，后面章节用 DLC 方式发行。", "不是另外的 Demo 程序"),
    reference("UI", "开发者公开音乐室和选项图的更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5759622039973534858", "official_documentation", "音乐室、选项图、序章设定与显示已加在游戏中。", "当前公开本体"),
    reference("CHOICE", "开发者序章选择说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5035620840542287862", "official_documentation", "序章对森近霖之助的行动有玩家选择；这里只使用序章已经存在的选择，不使用未发行的后续章。", "Windows 公开序章"),
    reference("PLAY", "Windows 序章实读评论", "https://steamcommunity.com/app/2132480/reviews/?browsefilter=toprated", "firsthand_gameplay", "首次上线即有历史、点击词义、词典，以及无缘冢八云紫的插画、早苗/堇子、标题音乐。", "只引用本体序章亲历的内容"),
    reference("VIDEO", "2022 首发 Windows 序章实录", "https://www.youtube.com/watch?v=pTpD2TaOu9I", "firsthand_gameplay", "公开后实际视觉小说演示与首段画面及界面。", "仅序章，非其后付费章"),
    reference("DESTIT", "贫乏之章正式 Windows 章节", "https://store.steampowered.com/app/2865880/Touhou_Fading_Illusion__Destitute_Chapter/?l=schinese", "official_store", "灵梦筹备祭典、竞争神社、堇子和二岩猯藏，当前前三天为已发布范围。", "有此付费 DLC 才使用对应替代题"),
    reference("UNDER", "地底之章正式章节与角色", "https://store.steampowered.com/app/3095760/Touhou_Fading_Illusion__Underworld_Chapter/?l=schinese", "official_store", "地底第一天火焰猫燐、古明地觉与鬼人正邪等，地灵殿的文书和新关系。", "有此付费 DLC 才使用对应替代题"),
    reference("BUILD", "Windows 原生本体构建", "https://steamdb.info/app/2132480/depots/", "community_reference", "public 21236226；本体分发与章节付费仓分开。", "Windows Steam 公开分支"),
]


SLOTS = [
    ("博丽神社收到消息", "真实开篇，不发明能拒绝整个主线。选项是读者先关注什么。", [
        ("八云紫从隙间出现，你先注意哪件事？", "STORE VIDEO",
         [("她为什么非要打断灵梦休息", "p"), ("神社这个春日画面一下变了", "a")]),
        ("听到要去命莲寺，你更想先弄清什么？", "STORE",
         [("庆典上堇子打算做什么", "r"), ("这件事为何会牵扯博丽结界", "p")]),
        ("灵梦还得等紫来解释，你会回看刚才那几句吗？", "STORE PLAY",
         [("回看，先把她留下的线索记住", "p"), ("不用，先看看庆典是什么样", "w")]),
    ]),
    ("命莲寺庆典", "灵梦受托观察堇子，选项是观看动机，不是现实监视办法。", [
        ("读到命莲寺庆典，你先留意哪边？", "STORE VIDEO",
         [("庆典里有哪些熟悉的面孔", "r"), ("场景怎么和春日神社区分开", "a")]),
        ("庆典上开始说堇子的事，你先抓什么？", "STORE",
         [("她自己说的和紫此前交代的差别", "p"), ("灵梦对她的态度有没有变化", "r")]),
        ("已读贫乏之章开头，博丽祭典快筹备好。你先想看什么？", "DESTIT",
         [("灵梦准备拿祭典做成什么", "s"), ("堇子又为什么会扯进来", "r")]),
    ]),
    ("设定词典里的取舍", "本体内置解释，有链接和独立查看的证据。", [
        ("出现博丽结界的说明，你会停下来点开吗？", "STORE PLAY",
         [("点开，想知道这件事为什么急", "p"), ("先接着读，遇到不懂再看", "q")]),
        ("词典新出了人物条目，你先补谁？", "STORE PLAY",
         [("查还不认识却一直出现的人", "p"), ("翻熟面孔，看看书里怎么说她", "r")]),
        ("看不懂新的地名，你会先查哪一种？", "STORE PLAY",
         [("查本次要去的命莲寺", "q"), ("查眼前经过却没听过的地方", "w")]),
    ]),
    ("文字历史与阅读节奏", "只写已核本体历史，可使用文本，不假设重放整个动画。", [
        ("刚读过紫在神社说的话，想再确认一句。怎么做？", "STORE PLAY",
         [("开历史找那句，对一下前后", "p"), ("先继续读，说不定后面会解释", "w")]),
        ("命莲寺一段对话人物很多，你会怎么读？", "STORE PLAY",
         [("一句句留意谁在说话", "r"), ("先读完场景，然后用历史回看", "y")]),
        ("阅读时点词能开解释，你会边读边查吗？", "STORE PLAY",
         [("遇到生词就查一下", "p"), ("等这个场景说完再翻词典", "s")]),
    ]),
    ("霖之助相关选择和选项图", "存在确切选择。玩家操作为记录或重试，不杜撰菜单选项。", [
        ("序章出现霖之助的行动选择，你会先做什么？", "CHOICE PLAY",
         [("先存一下，之后想看另一边", "y"), ("跟此刻想法走，不预先回头", "i")]),
        ("选项图里刚走通一段，你会先看什么？", "UI CHOICE",
         [("看这一步从之前哪句话接来", "p"), ("找一条还没有点过的分岔", "w")]),
        ("第一次读完序章，你会用选项图马上回看吗？", "UI STORE",
         [("会，先找还没看过的一小段", "c"), ("先停一会，留住刚读完的感觉", "s")]),
    ]),
    ("画面、音乐和离开方式", "正式本体音乐室，无需购买 OST。", [
        ("遇到喜欢的一段配乐，你会继续读下去吗？", "PLAY UI",
         [("停一会儿，听它在当前画面里怎么响", "a"), ("先接着读，之后去音乐室再找", "y")]),
        ("进音乐室以后，你会先挑哪首？", "UI PLAY",
         [("找刚刚神社那段认得的曲子", "s"), ("随便听一首没认出来的", "w")]),
        ("无缘冢那段画面换了气氛，你先留心什么？", "PLAY STORE",
         [("多看八云紫在场景中的画法", "a"), ("听她接下去怎样说这件事", "r")]),
    ]),
    ("人物之间谁先读", "早苗和堇子以亲读确认为同在序章，地底章仅条件题。", [
        ("堇子在庆典出现时，你的注意力先去哪？", "STORE PLAY",
         [("看她眼下怎么回应别人", "r"), ("看看有哪些事跟结界对得上", "p")]),
        ("序章里早苗出现，你会先点她的词条吗？", "PLAY STORE",
         [("会，想把她和事件的位置弄清", "p"), ("先让她把眼前那段话说完", "r")]),
        ("读过地底第一天，你更想跟哪条叙事看下去？", "UNDER",
         [("看阿燐怎么被文书工作绊住", "r"), ("看鬼人正邪为什么会卷进来", "p")]),
    ]),
    ("回到早期要看的另一面", "重读首段可从相关角色、分岔或画面。", [
        ("只有一小会儿重开序章，你想先回哪段？", "STORE PLAY",
         [("紫在博丽神社里说起结界", "s"), ("灵梦第一次看到命莲寺庆典", "a")]),
        ("同一张立绘换了表情，下一句你会怎么读？", "PLAY VIDEO",
         [("放慢一点，把情绪变化看清", "a"), ("保持原来的节奏，想快知道她说了什么", "r")]),
        ("已经读过霖之助这段，你会改一次选择吗？", "CHOICE UI",
         [("会，看看序章别处有没有变", "i"), ("先保留选过的，读清还没看懂的", "s")]),
    ]),
    ("回想最初的悬念", "明确本体任务、人物和画面。", [
        ("哪件事最让你把《凋梦录》往下读？", "STORE",
         [("八云紫交代的事还有没说清的地方", "p"), ("想看灵梦去了竞争对手的庆典会怎样", "r")]),
        ("回想博丽神社的开场，你更记得什么？", "STORE VIDEO",
         [("灵梦本来在好好享受春日", "h"), ("紫突然冒出来，把整个节奏打乱", "s")]),
        ("想到堇子和结界，你最留心哪条线？", "STORE",
         [("她到底和这件事有没有关系", "p"), ("灵梦为何偏偏被卷进去", "r")]),
    ]),
    ("回想读游戏字外的东西", "词典、图画和声音分别可答。", [
        ("本体词典最让你喜欢它做什么？", "STORE PLAY",
         [("把人物、地点和旧设定串起来", "y"), ("让我能顺着一个陌生词摸到新知识", "w")]),
        ("想起无缘冢，你更难忘什么？", "PLAY",
         [("八云紫在那里的画面有记忆点", "a"), ("读到这里，之前的悬念让人接着想", "s")]),
        ("这一段结束后你去音乐室，最想保留哪种体验？", "UI PLAY",
         [("再听一次那段场景的整首配乐", "a"), ("找到一首正文时没注意到的曲子", "c")]),
    ]),
    ("回想有选择的读法", "早期有历史/链接，选项图属于本体更新。", [
        ("开历史回看完紫的话，你最满意哪件事？", "STORE PLAY",
         [("发现之前读漏了一个提示", "p"), ("几个人的话终于连得起来", "s")]),
        ("看见序章在图里有分岔，你更乐意做什么？", "CHOICE UI",
         [("往另一边走，看看自己漏了什么", "w"), ("先把刚读过的那条理清", "y")]),
        ("看到霖之助选择时，你更记得哪种感觉？", "CHOICE PLAY",
         [("我想知道另一种反应会怎样", "i"), ("我选时已经对这人有自己的理解", "r")]),
    ]),
    ("回想愿意留在幻想乡的理由", "序章独立体验以及一条可选已发布章。", [
        ("如果给没玩东方的朋友看序章，你会挑什么？", "STORE PLAY",
         [("春日的神社和突然出现的八云紫", "a"), ("点开词典能看懂世界的那一幕", "p")]),
        ("读过贫乏之章前三天，最让你想回看哪一点？", "DESTIT",
         [("灵梦本来只想筹备祭典的开头", "s"), ("堇子和猯藏让走向发生变化", "r")]),
        ("结束免费序章时，你更想留下哪件事？", "STORE PLAY",
         [("有个地方的画面和音乐刚好对上", "a"), ("还没答完的几件事让我想继续追", "p")]),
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
            'interpretation_boundary': "当前免费本体只含序章，默认和绝大多数替代都能由序章体验。两款已发布章节只用于带前提的个别替换，与计划内容、史旧免费内容和付费原声集分开。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-fading-illusion", "东方凋梦录 ~ Fading illusion", ["steam-2132480"],
    "Indie Game Order 的 Steam 原生 Windows 正式公开抢先体验本体，2022-12-05 可玩，简体中文；当前公开构建 21236226。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("早期用灵梦、八云紫、命莲寺、堇子与博丽结界及本体词典和读者选择。",
           "选项图和音乐室经官方发布，不强制装模组。",
           "付费贫乏第一到第三天和地底第一天，玩家没玩可直接换序章题。",),
)]
