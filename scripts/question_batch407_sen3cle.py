from question_authoring import SIGNALS, pack


PREFIX = "CS3CLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("SHOP", "Steam 云豹繁中 PC 版商品", "https://store.steampowered.com/app/1450080/?l=schinese", "official_store", "App 1450080 的 Windows、发售日期、繁中韩文和日语语音。", "简体页面是商品说明翻译，游戏未列简体。"),
    reference("BUILD", "SteamDB 公共 Windows build", "https://steamdb.info/app/1450080/depots/", "community_reference", "16258289 出现在公开分支。", "仅版本分发。"),
    reference("CLE", "云豹繁中角色、故事和 PC 规格", "https://www.cloudedleopardent.com/game/sen3sen4/nspc/zh/", "official_documentation", "黎恩赴利弗斯任教、新 VII 班五位角色、繁中称呼与发售版。", "该页也包含四代，仅用三代分区。"),
    reference("NIS", "Steam 上 NIS America 的另一个分发", "https://store.steampowered.com/app/991270/The_Legend_of_Heroes_Trails_of_Cold_Steel_III/", "official_store", "同游戏的另一个 PC 商店 App 与发行商。", "仅用于建立版本区别。"),
    reference("FAL", "Falcom 三代官方校区与故事", "https://www.falcom.co.jp/sen3/", "official_documentation", "第二分校、新 VII 班、故事和角色。", "本体原始系统用于互证，不把其他端独占加进来。"),
    reference("MINI", "Falcom 三代官方小游戏", "https://www.falcom.co.jp/sen3/system/page9.html", "official_documentation", "VM 卡牌入门、书店买卡，对手补卡，钓鱼点和鱼种登记。", "只用虚构卡牌、游戏里的湖岸场景。"),
    reference("SCENE", "轨迹 Cafe 三代逐章实玩", "https://trails-game.com/walkthrough/coldsteel3-walkthrough/", "firsthand_gameplay", "4 月 16 日羁绊、轻音部、利弗斯、藏书室、学校钓鱼及德弗林格号。", "资料同时涉及多周目，默认只采用基础本体。"),
    reference("NOTE", "轨迹 Cafe 三代笔记页面", "https://trails-game.com/walkthrough/coldsteel3-notes/", "firsthand_gameplay", "人物、读书、料理、钓鱼和委托笔记。", "不要求全收集。"),
    reference("COOK", "Gamer Guides 三代实机食谱表", "https://www.gamerguides.com/the-legend-of-heroes-trails-of-cold-steel-iii/guide/notebook/recipe-book/", "firsthand_gameplay", "学校食堂 Gina 的早期食谱、队里不同成员料理结果。", "地区英文本只互证机制，呈现名称按繁中。"),
    reference("TRAIN", "GameFAQs 三代第三章实玩", "https://gamefaqs.gamespot.com/ps4/204985-the-legend-of-heroes-trails-of-cold-steel-iii/faqs/79697/chapter-3-pulse-of-steel-part-2", "firsthand_gameplay", "德弗林格号的车厢人物、日程空档、亚尔缇娜 VM。", "对照 PC 本体已有相同场景，不采用手柄和平台差异。"),
]


SLOTS = [
    ("黎恩的休息日", "根据有限的羁绊次数选择想多了解的人。", [
        ("第二分校第一次自由行动，妙婕和库尔特都能约。只剩一次机会，你找谁？", "CLE SCENE",
         [("找妙婕，想多听听她在话里留了什么", "s"), ("找库尔特，看他怎么融进新班级", "o")]),
        ("宿舍傍晚还有悠娜和托娃的羁绊，剩一次。你想见谁？", "SCENE CLE",
         [("见悠娜，想知道她在分校过得怎样", "o"), ("见托娃，想听熟人说起黎恩近况", "r")]),
        ("回黎恩的房间就能结束自由日，校园里还有人可聊。你打算怎么收尾？", "SCENE",
         [("再去听一次同学的闲话", "o"), ("回房间，想早点接到下一天", "q")]),
    ]),
    ("分校的琐事", "用早期和中期可选委托选择校内生活、上路或开笔记。", [
        ("社团教室能接成立轻音部的委托，主线也能继续。你先看哪边？", "SCENE NOTE",
         [("先帮同学把轻音部张罗起来", "o"), ("先接上黎恩这天要办的正事", "q")]),
        ("游泳池有维因的分校委托，宿舍也还有对话。你最想先去哪？", "SCENE",
         [("去游泳池，看看分校为什么请人来帮忙", "q"), ("回宿舍，听听同学们傍晚聊什么", "s")]),
        ("完成一件分校差事，笔记里还有未处理的校园委托。你下一步做什么？", "NOTE SCENE",
         [("翻笔记，把当日还能做的补上", "q"), ("出校门，到利弗斯看看别的事", "w")]),
    ]),
    ("利弗斯找什么", "以分校旁的小镇地点和支线记录区分玩法。", [
        ("刚到利弗斯，书店和镇上的钓点都没逛。你第一个去哪？", "SCENE MINI CLE",
         [("进书店翻翻有没有新卡", "c"), ("先去岸边看看这儿能钓到什么", "w")]),
        ("小镇民宅的书架可以读书，分校藏书室有人。自由时间先花哪一头？", "SCENE NOTE",
         [("翻民宅书架，把见到的书记下来", "c"), ("回藏书室找亚修，听听文艺社的事", "o")]),
        ("操场上看得见悠娜，校舍里也有人能谈。你想先怎么走？", "SCENE CLE",
         [("先去操场听她从克洛斯贝尔来的感受", "s"), ("从校舍逛起，多认识几位同学", "w")]),
    ]),
    ("开始打 VM", "看是否更关注收集、组合或掌握卡牌的真实规则。", [
        ("利弗斯书店刚给了 VM 入门牌组。你第一次拿到会先做什么？", "MINI SCENE",
         [("先约一局，边打边熟悉规则", "t"), ("先看书店能补哪些卡，再试着配牌", "b")]),
        ("席德尼现在可以打 VM，旁边也有同学能聊。只留一会儿，你做什么？", "SCENE MINI",
         [("打一局，想看看赢了能拿到哪张卡", "c"), ("和社团教室的同学再聊几句", "o")]),
        ("手里已经有赢来的新 VM 卡，准备再约一局。你先换吗？", "MINI SCENE",
         [("换进去，试自己没打过的组合", "b"), ("先留着旧牌组，把本来的打法练顺", "t")]),
    ]),
    ("鱼、鱼具和沿途记录", "以不同实装地点与鱼种登记选择休闲、探索或推进。", [
        ("利弗斯的钓鱼手册刚记下第三种鱼，还能在岸边钓。你接下来去哪？", "SCENE MINI",
         [("去如水庵找勒德看看新钓具", "g"), ("留在钓点，想再多添一种鱼", "c")]),
        ("演习走到新钓点，队里也还有主线要接。你想停一下吗？", "MINI SCENE",
         [("停一会儿，试试这边会有什么鱼", "h"), ("这次先过去，把演习中的事办完", "q")]),
        ("旧地方钓过的鱼不少，刚开一片陌生水边。你会怎么用这次钓鱼机会？", "MINI NOTE",
         [("去新的地方碰碰运气，看看能登记谁", "w"), ("在眼熟的点再练几次收线", "t")]),
    ]),
    ("食谱和笔记", "围绕有明确回报的记录、配料和同学专长选择。", [
        ("在学生食堂拿到第一张食谱，材料也可以备齐。你马上做吗？", "COOK SCENE",
         [("先做一份试试，看不同角色会做成什么", "i"), ("食谱记下来，先去把当天安排做完", "q")]),
        ("料理笔记里还有同一道菜的不同结果。你准备找谁来做？", "COOK NOTE",
         [("让另一位同学试试，看看能不能做出别样", "c"), ("留给熟悉的同学，先照喜欢的做一份", "h")]),
        ("晚上回宿舍前，你想顺路买本书，也能回去翻刚开的食谱。先做哪个？", "SCENE NOTE COOK",
         [("去书店找那卷没见过的读物", "c"), ("打开料理页，看看今天新学的做法", "b")]),
    ]),
    ("德弗林格号上怎么逛", "用列车实际情节、人物和护理行动体现取舍。", [
        ("德弗林格号上还能走几节车厢，亚尔缇娜也能打一局 VM。你先做什么？", "TRAIN SCENE MINI",
         [("找她打一局，看看能不能收进新卡", "c"), ("先看看其他车厢的人都在做什么", "w")]),
        ("演习地塔琪安娜能看书籍笔记，露伊洁能看人物笔记。你先让谁看？", "SCENE NOTE",
         [("先翻书籍笔记，看这趟带回哪些读物", "c"), ("先把人物报告给露伊洁", "o")]),
        ("还没登上演习列车时，分校宿舍里也有小剧情。你打算先留在哪边？", "CLE SCENE",
         [("先在宿舍再逛一层，看看谁能聊", "o"), ("顺着当前安排，接上演习的故事", "s")]),
    ]),
    ("老师手上的安排", "以校内任务、养成与角色对话决定何时前进。", [
        ("托尔兹第Ⅱ分校的同学在校舍里等你，料理和卡牌也还开着。你先去哪？", "CLE SCENE MINI",
         [("去校舍，想先看看这帮学生的日常", "o"), ("去书店把拿到的 VM 牌再搭一套", "b")]),
        ("演习结束后回到德弗林格号，手上有幼苗和没翻的人物记录。你先处理什么？", "SCENE NOTE TRAIN",
         [("把幼苗交给桑蒂，做完这份托付", "q"), ("把刚开的人物笔记仔细看一遍", "s")]),
        ("今天的地图还有一个羁绊标记，也有分校委托。你选哪个当最后一件事？", "SCENE NOTE",
         [("去听那个同学的私人故事", "s"), ("去把分校委托收掉", "q")]),
    ]),
    ("成为新班的教官", "回顾黎恩和学生，而不是系列前座的知识。", [
        ("回想黎恩刚到利弗斯，你更记得什么？", "CLE FAL",
         [("他站在教官的位置上，和以往不一样", "r"), ("他在第二分校遇见那些来路不同的学生", "o")]),
        ("第一次看到亚尔缇娜以学生身份出现，什么让你更愿意看下去？", "CLE SCENE",
         [("她自己在分校慢慢变得有同学可说话", "o"), ("她和黎恩之间的相处已经和早先不同", "s")]),
        ("回想操场上听到悠娜提起克洛斯贝尔，你最先想到什么？", "CLE SCENE",
         [("她以新班同学身份面对这里的人", "o"), ("她把自己的家乡带进这些对话里", "s")]),
    ]),
    ("小镇和课外时间", "回顾真实的校园画面、小游戏、书籍与休息。", [
        ("回想在利弗斯绕来绕去，最想再待的是哪里？", "CLE SCENE MINI",
         [("岸边钓鱼，一本新的手册慢慢有记录", "h"), ("书店买牌，出来又能找认识的人玩", "c")]),
        ("在休息日不赶着出去，你最愿意记下哪类事？", "SCENE NOTE",
         [("听到有同学真的想组一个社团", "o"), ("在小镇里发现藏在架上的那本书", "w")]),
        ("跟着新 VII 班出发，回头最想留住哪段画面？", "CLE TRAIN SCENE",
         [("车厢里走过去，熟人一个个在说话", "o"), ("从利弗斯看到的分校和沿途风景", "a")]),
    ]),
    ("笔记一页页满起来", "回想两类不同游戏回报和乐趣。", [
        ("想起第一次拿 VM 新卡，哪种满足比较强？", "MINI SCENE",
         [("愿意再去赢不同的人，把卡收齐些", "c"), ("一下想到可以替换自己牌组的某张", "b")]),
        ("越往后，笔记里留的故事越多。你最想翻回哪一块？", "NOTE SCENE",
         [("人物页里同学逐次多出来的内容", "s"), ("遇见过的食谱、鱼种和读物", "c")]),
        ("分校充实度涨起来时，那段更让你有感觉的是哪回事？", "SCENE NOTE",
         [("自己这些零碎委托终于有可见的结果", "f"), ("听到同学聊出他们想在分校做的事", "o")]),
    ]),
    ("以后想回哪一幕", "用同版故事、编排和小玩法回顾重玩动机。", [
        ("再开《闪之轨迹Ⅲ》，你更想整理哪一种错过的片段？", "SCENE NOTE MINI",
         [("把没看过的同学羁绊多留几次", "o"), ("把错过的 VM 对手和鱼点补一些", "c")]),
        ("回到故事刚到利弗斯的时候，你更愿意花时间做好哪件小事？", "CLE SCENE",
         [("帮一件分校差事，把校内的人认熟", "q"), ("四处问问，先把小镇的几条路走一遍", "w")]),
        ("想再走一段德弗林格号的日子，你会为了什么回来？", "TRAIN SCENE CLE",
         [("想听新 VII 班还没聊完的几段对白", "s"), ("想在车上整理牌和记录，再去看看下一站", "c")]),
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
            'interpretation_boundary': "选择用来了解玩家喜欢的剧情、同学、地图、收集和游戏内安排。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.sen-no-kiseki-iii-cle", "英雄传说：闪之轨迹III", ["steam-1450080"],
    "Steam 1450080，云豹娱乐 Windows 繁中／韩文版《英雄传说 闪之轨迹Ⅲ》。托尔兹第二分校、新 VII 班、自由行动、分校委托、料理、钓鱼、VM 和本体故事。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 2021-03-25 发售，公有 Windows build 16258289（2024-10-31 UTC）。官方繁中与韩文界面、字幕，语音日文，未列简中。",
           "同作 NIS America Steam App 991270 是英语等语言的不同分发；本包核的是云豹娱乐版本。跟前后作、DLC 消费品分开。",
           "后期展现分校充实度及委托、羁绊取舍可在同题位换成早期利弗斯或第Ⅱ分校情境。",),
)]
