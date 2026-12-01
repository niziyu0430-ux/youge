from question_authoring import SIGNALS, pack


PREFIX = "STARDUST492"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中商店与预告", "https://store.steampowered.com/app/3936730/STARDUST_Wish_of_Witch/?l=schinese", "official_store", "正式 PC 版、特拉妮娅城、星、悠、心愿之星、技能牌、像素过场、配音", "不使用另行安装免费 DLC"),
    reference("START", "Kniv Studio 正式发售公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1833968530889963", "official_documentation", "序章与星悠的正式冒险、拟定连携牌和配音", "只取本体正式内容"),
    reference("P5", "Kniv Studio 第五次正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1849827110431431", "official_documentation", "第1章设施顺序、卡和冷却变体、费用上限、关键词提示、档位、委托", "不使用更新前解锁时间或任何现实打法"),
    reference("P4", "Kniv Studio 第四次正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165576239", "official_documentation", "城内手动存档可记家具、委托、咖啡增益、神器、卡片、买卖和城图进度", "不复现修复缺陷"),
    reference("GUIDE", "简中正式版实录的前中后期章节索引", "https://www.3dmgame.com/gl/3981773_19.html", "firsthand_gameplay", "1-1 特拉妮娅治安行动开始、物资回收、罗丝的烦恼、后章、各类探索", "只用关卡和画面；早期设施时间按 P5"),
    reference("OBS", "简中实机天文台和技能组", "https://www.3dmgame.com/gl/3981773_29.html", "firsthand_gameplay", "天文台、牌组面板与卡片升级/调整", "早期测试页对应已更新解锁时机，题干不照搬"),
    reference("OPEN", "正式版实机序章、到城、第一次巡逻", "https://www.youtube.com/watch?v=tt6KS-AwEb4", "firsthand_gameplay", "开幕演出、星悠相处、序章与第一次到城、早期连携课程", "作者早期版，无当前设施/存档保证"),
    reference("STAT", "游戏成就资料与可收集家具", "https://steamdb.info/app/3936730/stats/", "community_reference", "游戏内雕像等家具收藏", "成就并非作答资格"),
    reference("BUILD", "Steam Windows 公开分支", "https://steamdb.info/app/3936730/depots/", "community_reference", "Build 26610013 和当前公开时刻", "不从 Build ID 推断额外内容"),
]


SLOTS = [
    ("进特拉妮娅城先去哪", "主线、可逛城镇和委托之间分配注意", [
        ("星和悠进了特拉妮娅城，终于能在里面走走。你先想做什么？", "STORE OPEN",
         [("转一转，看看城里有哪些地方", "w"), ("找能继续冒险的委托", "q")]),
        ("城里的物资回收已经能接，第一章还有新主线。你先开哪个？", "GUIDE P5",
         [("先做一项物资回收", "c"), ("先看星和悠后面的故事", "s")]),
        ("第一章起步还有点没看明白。你会先留意哪页？", "GUIDE OPEN P5",
         [("公会委托，看看城里出了什么事", "s"), ("直接开下一次主线任务", "g")]),
    ]),
    ("咖啡馆里的一站", "城内加成和行程", [
        ("咖啡馆已经开了，主线巡逻也有下一项。你这次先去哪儿？", "P5 GUIDE",
         [("去看看菜单和临时加成", "h"), ("直接开下一段任务", "q")]),
        ("咖啡馆两种加成都买得起，你平时会怎么点？", "P5 P4",
         [("沿用熟悉的那一项", "y"), ("换一份没选过的试试", "i")]),
        ("在城里给冒险休息一小会儿，你想先做什么？", "P5 P4 STORE",
         [("看看咖啡馆开门时的对话", "o"), ("看看公会还有什么能接", "q")]),
    ]),
    ("手头的第一件神器", "强化、制作与归谁的选择", [
        ("铁匠铺开门后，你的钱和材料只够先做一件事。你会怎么用？", "P5 P4",
         [("升级已经在用的神器", "g"), ("做一件有新效果的神器", "i")]),
        ("早期神器做出来了。先给一直用的角色，还是试试别的角色？", "P5",
         [("先给星或悠这类我熟悉的人", "o"), ("给我还没摸透的人试试", "i")]),
        ("铁匠铺里有已经戴上的东西，强化页也会标是谁在用。你先关注哪边？", "P5",
         [("找常用的那件看看要什么", "q"), ("看看还有哪些做得出的新神器", "c")]),
    ]),
    ("新卡片进哪一格", "卡组、费用和技能变化", [
        ("悠有一张新技能牌，当前组合也用熟了。你会怎么处理新牌？", "STORE P5",
         [("先留着熟卡，给新牌看一遍说明", "t"), ("卡组放得下就换进去试试", "i")]),
        ("天文台出了一张同技能的变体。你盯哪项来决定换不换？", "P5 OBS",
         [("看消耗，能不能塞进手里的组合", "y"), ("看它多了什么原版没有的变化", "i")]),
        ("你拿到两张可用卡，眼下只想留出一格。一张费用更低，一张效果更合你的想法。你先选哪张？", "P5 OBS",
         [("要占用更少的那张", "y"), ("要能试出新效果的那张", "i")]),
    ]),
    ("把城里的一段留在存档里", "家居、手动档和近期目标", [
        ("住处拿到了新家具，公会也有新委托。你先做哪件？", "P4 STAT P5",
         [("把新家具摆在顺眼的地方", "a"), ("继续去公会接下一项", "q")]),
        ("在特拉妮娅城里能手动存档。你更喜欢在哪个时机存？", "P4",
         [("刚交完任务，进度停得整齐", "y"), ("布置和备牌都弄好了，再留一份", "b")]),
        ("已经有摆在屋里的家具，也新拿到了不同样子的。你先管哪种？", "P4 STAT",
         [("先换外观，看屋子有什么变化", "a"), ("把用得惯的保留，接着做委托", "q")]),
    ]),
    ("委托清单展开", "副线、交付和想读的报告", [
        ("公会里有一条主线和一条正在开的支线。你先看哪条的说明？", "P5 GUIDE",
         [("看主线的下一步是什么", "g"), ("看那条支线的委托人为什么来", "o")]),
        ("一项早期物资回收结算完了。你现在想怎么接着玩？", "P5 GUIDE",
         [("看完任务报告再回城", "y"), ("翻到下一条还没接的任务", "g")]),
        ("看见支线写着罗丝的烦恼，主线也还有一段没走。你先去哪儿？", "GUIDE",
         [("去看看罗丝要帮什么", "o"), ("先接上当前章节的主线", "s")]),
    ]),
    ("卡牌和观看方式", "纯游戏 UI 的信息节奏", [
        ("技能说明有划线词，可以展开。第一次读到这类牌你会怎么做？", "P5 STORE",
         [("打开把词的意思看清楚", "p"), ("手里先留一张更熟悉的牌", "q")]),
        ("序章已经介绍过连携。组牌时你会先研究哪边？", "STORE START OPEN",
         [("能接在一起的几张牌", "b"), ("每张牌单独能做什么", "t")]),
        ("过场切回游戏准备界面，能看牌，也能直接继续。你一般先做哪件？", "START STORE P5",
         [("把星和悠的牌再看一眼", "y"), ("接着走，看剧情发生什么", "s")]),
    ]),
    ("探不同的地图", "可选探索方式和支线持续", [
        ("第一批能做的可选委托开了。你想把这一段时间花在哪？", "GUIDE OPEN",
         [("去做有明确交付的物资任务", "q"), ("把主线推进到没见过的场景", "w")]),
        ("草原有探索委托，城里还能调整牌组。你先做哪件？", "GUIDE OBS",
         [("到草原看一个新地方", "w"), ("先调卡，出城前弄得顺手", "y")]),
        ("公会任务和自由探索一起开着。你更愿在哪处多花一站？", "GUIDE STORE",
         [("做带故事的公会委托", "s"), ("去自由探索里转一趟", "w")]),
    ]),
    ("旅途头几幕", "回顾星与悠的关系和正式画面", [
        ("星和悠在序章一起上路，你最记得他们的哪一面？", "STORE OPEN",
         [("两人说话的节奏和性格差", "o"), ("像素演出里一前一后行动的样子", "a")]),
        ("第一次来到特拉妮娅城，哪点更让你记得住？", "STORE OPEN",
         [("城里小地方的颜色和细节", "a"), ("星和悠踏进城之后碰到的人", "s")]),
        ("序章第一次看见连携效果，你主要觉得哪边好玩？", "OPEN START STORE",
         [("两个人的动作连到一起好看", "a"), ("看懂了一张牌怎么接上另一张", "p")]),
    ]),
    ("冒险者这一日", "咖啡馆、公会和表现", [
        ("玩到第一章开始处理城里的事，哪样更像在当冒险者？", "GUIDE OPEN",
         [("公会每次委托都有个具体事由", "r"), ("星和悠的行程慢慢把城逛熟", "w")]),
        ("第一次从咖啡馆出来，你更想回忆什么？", "P5 P4",
         [("终于有个地方能歇一口气", "h"), ("下次出发能试一种新加成", "b")]),
        ("想一段城里的过场，最容易留在你脑中的是？", "STORE OPEN P5",
         [("配音把角色说话的劲儿带出来", "a"), ("两个人在一件事上的反应不一样", "o")]),
    ]),
    ("成长能看到哪边", "回顾卡片成长和个人投入", [
        ("准备下一次委托时，你在哪一步最有成就感？", "P5 P4 STORE",
         [("卡里多了一种自己能用的接法", "b"), ("队里终于用上我攒材料做的神器", "g")]),
        ("看见技能名下面的提示变多，你更享受哪一步？", "P5",
         [("逐个弄懂卡片的词是什么意思", "p"), ("发现一个以前没见过的卡片版本", "c")]),
        ("在城里把一间屋子弄起来后，你觉得什么最属于自己？", "P4 STAT",
         [("挑来的东西放在自己喜欢的位置", "a"), ("每件东西都是冒险一点点攒回来的", "c")]),
    ]),
    ("星星之外的记忆", "回顾愿望剧情与可分享的普通场景", [
        ("想把《星尘轨迹》介绍给朋友，你会先说哪点？", "STORE START OPEN",
         [("星和悠追寻许愿之星的故事", "s"), ("城镇、卡牌演出和像素过场的样子", "a")]),
        ("如果重看一段本体画面，你先想起什么？", "OPEN STORE",
         [("星和悠还没弄清眼前旅程的样子", "s"), ("第一次在特拉妮娅城里自己走", "w")]),
        ("玩过后段《星之愿望》，哪部分比较想和玩过的人聊？", "GUIDE STORE",
         [("愿望和星、悠之间的关系", "o"), ("故事收尾是怎么演出来的", "a")]),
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
            'interpretation_boundary': "内容覆盖序章、特拉妮娅城内日常、冒险者委托的选择、神器和技能牌 UI、各章真实剧情体验。乡镇功能依据当前正式版已提前开放的范围；不依赖试玩、原声 DLC 或通关后另装的《审判之剑》免费扩展。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.stardust-wish-of-witch", "星尘轨迹：魔女之愿", ["steam-3936730"],
    "Steam App 3936730，为 Kniv Studio 的《星尘轨迹：魔女之愿》（STARDUST: Wish of Witch）原生 Windows 简中单人正式本体，官方列 2026-05-28 PDT（2026-05-29 UTC）。已核公开 Build 26610013 及 261121 #P5。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("早期即可用的茶饮、家具、卡牌浏览、报告和故事作常规替换。后期章节及星尘过场只作可换经历。",
           "当前修订简中卡片关键词部分为暂用译文，题干仅用有官方或实机可追溯的词形，避免假定新的硬编码数值和特定战术。",),
)]
