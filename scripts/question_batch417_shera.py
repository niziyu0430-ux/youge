from question_authoring import SIGNALS, pack


PREFIX = "SHERATRI"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜雪拉和三神器官方商店及实机图", "https://store.steampowered.com/app/1056750/Shera_and_the_Three_Treasures/?l=schinese", "official_store", "原生 Windows、官方简中、德萨斯村剧情、港口、甲板、房间和城里带居民的像素场景。", "1056750 基础单人本体"),
    reference("OFF", "Kagura Games｜Shera and the Three Treasures", "https://www.kaguragames.com/product/shera-and-the-three-treasures/", "official_documentation", "Asgar Knights、受诅咒的哥哥、继承任务、三样神器、奇幻世界。", "只采官方基础故事"),
    reference("PLAY", "Steam 玩家｜雪拉和三神器原版英语实玩评测", "https://steamcommunity.com/app/1056750/reviews/?browsefilter=toprated", "firsthand_gameplay", "装备、双饰品、四个卡槽、八技能位、技能从商人购买、游戏内数值和旅程。", "只采 Steam 共通、非成人主题的 RPG 操作"),
    reference("ZH", "Steam 玩家｜雪拉和三神器中文实玩评测", "https://steamcommunity.com/app/1056750/positivereviews/?browsefilter=toprated&l=schinese", "firsthand_gameplay", "德萨斯村与哥哥、独角兽房间的标记、盾物品、道具中查看效果。", "只采主线和基础探索"),
    reference("RELIC", "GameFAQs｜PC 玩家三神器与后段说明", "https://gamefaqs.gamespot.com/pc/263634-shera-and-the-three-treasures/answers/530919-how-do-i-fight-the-final-boss-frontam-but-in-demon-lord-form-", "firsthand_gameplay", "通关玩家确认三神器的类型、独角兽铠甲等。", "只核剧情道具，不引出任何战斗操作"),
    reference("MAP", "PTT｜雪拉和三神器 Steam 玩家探图回顾", "https://www.pttweb.cc/bbs/H-GAME/M.1644019390.A.D28", "firsthand_gameplay", "迷宫会传送，外观为瓶罐的物件也可拿到普通道具，装备可组合。", "只采用寻路、拾取和菜单项"),
    reference("BUILD", "SteamDB｜1056750 Windows public", "https://steamdb.info/app/1056750/depots/", "community_reference", "原生 Windows 公共分支 4860691。", "版本识别"),
]


SLOTS = [
    ("德萨斯村要出发", "根据实际开场村庄道路和事由做早段取舍。", [
        ("雪拉在德萨斯村听完哥哥的事。出村前，你先做什么？", "STORE OFF",
         [("再找村里的人问一遍近况", "o"), ("沿村道出发，先找三神器的下落", "q")]),
        ("站在德萨斯村路口，木屋和村道都能看。你先走哪边？", "STORE",
         [("看看屋子附近有没有漏掉的东西", "w"), ("沿村道去下一处剧情", "q")]),
        ("开头哥哥要出门，雪拉还在追问。你会怎么读这段？", "STORE OFF",
         [("把对话读慢点，想弄清她在担心什么", "r"), ("读清来龙去脉，马上看哥哥出门后的事", "s")]),
    ]),
    ("到了码头", "港口广场、木船和室内是三处像素场景，选项不假定出航时可自由下船。", [
        ("雪拉走到那片码头，船和广场都在前面。你先看哪里？", "STORE",
         [("沿水边走走，看看地图还能到哪儿", "w"), ("先找能接着推进剧情的人", "q")]),
        ("上船后，雪拉又提到要帮哥哥恢复。你怎么接着玩？", "STORE OFF",
         [("多停一会，看完甲板上这一段", "r"), ("读完就继续，想知道会在哪儿靠岸", "w")]),
        ("进到有桌椅的大屋，柜台和其他人都在。你先去哪边？", "STORE",
         [("先问柜台前正在等雪拉的人", "q"), ("先和屋里的其他人打招呼", "o")]),
    ]),
    ("装备页的花法", "游戏内的两件饰品、四卡槽和进店预算各有实际依据。", [
        ("雪拉有两个饰品位。拿到能多攒钱的饰品，你会怎么配？", "PLAY",
         [("先戴上，把钱留给后续买技能", "y"), ("继续用熟悉的属性饰品", "b")]),
        ("卡槽空着，新拿到一张提高属性的卡。你会怎么放？", "PLAY",
         [("马上装上，看看数值能涨多少", "f"), ("先想这一套还缺什么，再决定占不占卡位", "b")]),
        ("技能和饰品只能买一样。你这趟进店先看哪边？", "PLAY",
         [("看看有哪项技能能改变现在的搭法", "b"), ("先挑一件以后也愿意一直带的饰品", "y")]),
    ]),
    ("技能要放进栏", "技能已购买但未安装、八个位置和游戏外使用均为本体机制。", [
        ("雪拉买到可恢复的技能。现在八格快满了，你会怎么处理？", "PLAY",
         [("腾一格装上，想用时就在栏里", "b"), ("先保留现用的配置，等需要再换", "y")]),
        ("技能页能挑买过的能力。你在离开城镇前想怎么排？", "PLAY",
         [("多留几个常用法术，省得来回换", "y"), ("把新买的先装进去，亲手试一轮", "i")]),
        ("刚升级，技能页仍没有想要的那招。你会怎么打算？", "PLAY",
         [("回商人那儿看看有没有卖", "c"), ("先用已学的技能重新搭一套", "b")]),
    ]),
    ("路上的道具", "普通瓶罐、开图场景和传送迷宫的抉择不同。", [
        ("路边既有箱子，旁边几个瓶罐又能调查。你会怎么看？", "MAP",
         [("先翻箱子，有拿到东西就继续走", "q"), ("也挨个看看瓶罐，免得漏普通道具", "c")]),
        ("港口广场路过喷泉和店门。你暂时不急着走，会去哪儿？", "STORE",
         [("沿喷泉周围看看哪些人能聊", "o"), ("挑一间没进过的店", "w")]),
        ("进迷宫被传到刚才的位置，你准备怎么玩下一次？", "MAP",
         [("记一下这回碰了哪个入口", "p"), ("换旁边另一条路试试看", "i")]),
    ]),
    ("知道神器长什么样", "可选的道具详情、返回方向、开头追踪故事不同。", [
        ("独角兽房间有石头标方向，你会怎么看？", "ZH",
         [("先照着石头的提示走一段", "p"), ("把周围其余路线扫一圈再走", "w")]),
        ("黑狮子盾已经拿到。离开这段前你会做什么？", "ZH RELIC",
         [("翻道具页看看盾有什么特别", "b"), ("先看雪拉接下来还要找什么", "s")]),
        ("雪拉刚接下寻找三神器的事，你会先记住哪条线索？", "STORE OFF",
         [("哪样还没找到，后面好继续认", "c"), ("哥哥身上的诅咒怎么回事", "s")]),
    ]),
    ("地图和状态", "以道具管理、同类卡及路线为主，避开实际攻击手段。", [
        ("手里多出一张同属性卡，效果不会叠加。你会怎么整理？", "PLAY",
         [("换一张能补别的效果的卡", "b"), ("留着新卡，当前先用原配置", "y")]),
        ("离开港口前发现恢复技能可在地图上用。接下来怎么走？", "PLAY STORE",
         [("先看看已有技能，让状态稳一点", "y"), ("沿计划继续，等用得着再开菜单", "q")]),
        ("雪拉的 HP 和 MP 都在画面上。进新地图你习惯先看哪条？", "STORE PLAY",
         [("看 HP，知道现在能走多远", "y"), ("看 MP，看看想带的几个技能还能不能用", "b")]),
    ]),
    ("下一段故事前的空闲", "通向下一区域之前有城镇、船和可在菜单做的准备。", [
        ("已经在城里逛过一圈，出城前还有一点时间。你会？", "STORE",
         [("回广场找没说过话的人", "o"), ("直接从城门走，看看地图怎么接", "w")]),
        ("上船前路过码头边的小屋，你会再逛吗？", "STORE",
         [("进去看一眼，想知道这里住着谁", "w"), ("直接到船边，接着看雪拉的事", "q")]),
        ("找神器途中得到一件新饰品。你现在会试戴，还是留着？", "PLAY RELIC",
         [("先试戴，看看雪拉的读数怎么变", "f"), ("把它留到回城时，和其他装备一块儿比较", "y")]),
    ]),
    ("雪拉为什么接下路", "第一段可答的哥哥、童年村庄气氛、配角和旅途感。", [
        ("雪拉替哥哥上路时，你最想知道什么？", "STORE OFF",
         [("她什么时候能真的帮哥哥恢复", "r"), ("三个古老的东西散在了哪儿", "w")]),
        ("回想德萨斯村，什么最能让你想起游戏开头？", "STORE OFF",
         [("安静的草地、木屋和村路", "h"), ("雪拉和哥哥在村路上的话", "r")]),
        ("雪拉离开故乡后，你最想留住哪类片段？", "STORE OFF",
         [("她遇到的人和路上留下的话", "o"), ("从故乡走到一片新地方的感觉", "w")]),
    ]),
    ("哪座地方有印象", "三处实际独立地图，任一早段可答。", [
        ("港口那片图，你最喜欢哪部分？", "STORE",
         [("广场上有几个人在各忙各的", "h"), ("码头和木船把地图延伸到了水上", "w")]),
        ("迷宫突然把你传回别处，什么让你愿意试下去？", "MAP",
         [("不靠运气，终于能认出刚走过的路", "p"), ("想看看下次被送到哪幅地图里", "w")]),
        ("进过独角兽房间以后，你后来更记得什么？", "ZH RELIC",
         [("靠石头提示把方向认出来", "p"), ("这段故事跟神器接上时的感觉", "s")]),
    ]),
    ("成长在哪些地方看得见", "同一主角通过装备、技能、像素地图三种途径成长。", [
        ("给雪拉一格格配卡时，哪一刻最让你满意？", "PLAY",
         [("想要的几个效果终于在一套里", "b"), ("逐渐攒到各种用途的卡", "c")]),
        ("技能要买来，还得自己摆进栏里。你喜欢这部分的什么？", "PLAY",
         [("雪拉能按我玩得顺手的方式成长", "g"), ("买了新技能就能试一套没做过的搭配", "i")]),
        ("记得地图上小小的雪拉，也记得对话里的立绘。你更留意哪边？", "STORE",
         [("地图里她怎么一路走到港口", "w"), ("她在故事里说话时的表情", "r")]),
    ]),
    ("回头把哪一段补齐", "开头好答，后段搜集体验明确独立可替代。", [
        ("看着盾、铠甲和剑渐渐凑齐，你更在意哪一件事？", "RELIC OFF",
         [("那几段各自是怎么找到的", "c"), ("雪拉好不容易能回应哥哥的事", "s")]),
        ("如果从德萨斯村重来，你会想多留意什么？", "STORE OFF",
         [("第一遍匆忙时没读完的对话", "s"), ("沿村道附近可多看几眼的地方", "w")]),
        ("一路上找到能搜的瓶罐之后，你还会记得哪种感觉？", "MAP",
         [("普通小物也藏着一件道具", "c"), ("摸出地图上哪种摆设以后值得点", "p")]),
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
            'interpretation_boundary': "采用无外部补丁即可游玩的德萨斯村、港口、寻宝、装备卡和三神器主线，不采用额外剧情。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.shera-and-the-three-treasures", "雪拉和三神器", ["steam-1056750"],
    "Steam Windows App 1056750，Asgar Knights 开发、Kagura Games 发行的《雪拉和三神器》，正式 public Build 4860691。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2019-12-13 登陆 Steam Windows，官方简体中文与英文界面、字幕。厂商的补丁商品与 Steam 基础版本有独立入口。",
           "以德萨斯村的受诅咒勇者和雪拉寻找盾、铠甲、剑为角色主线；不涉及额外补丁、成人桥段或玩法。",
           "涉及后期神器的题位均有开头村庄、港口或常规装备页等替代。",),
)]
