from question_authoring import SIGNALS, pack


PREFIX = "YSXBASECLE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜伊苏X 北境历险 云豹原版", "https://store.steampowered.com/app/2570810/?l=schinese", "official_store", "Steam Windows、语言、原版产品、卡尔纳克、玛那与海图。", "App 2570810"),
    reference("REL", "云豹娱乐｜伊苏X：北境历险 PC 2.00", "https://www.cloudedleopardent.com/zh-hans/news/148/", "official_documentation", "确认 PC 原版 2.00 恢复发行与画面选项。", "原版 2570810"),
    reference("SAIL", "云豹娱乐｜伊苏X 原版航海", "https://www.cloudedleopardent.com/game/ysx/zh/system/sail.html", "official_documentation", "桑德拉斯号、海图上的地点、船员的商店和舰上设施。", "只用探图与游戏菜单"),
    reference("MANA", "云豹娱乐｜伊苏X 原版玛那", "https://www.cloudedleopardent.com/game/ysx/zh/system/mana.html", "official_documentation", "玛那绳索、玛那滑行和虚构环境路径。", "只用非战斗的幻想能力"),
    reference("FISH", "云豹娱乐｜原版船员、符文石与钓鱼", "https://www.cloudedleopardent.com/zh-hant/news/104/", "official_documentation", "卡嘉与亚特鲁读符文、地面钓鱼与乔尔海钓、莫米娜等船员。", "内容跨原版平台共通，核 PC 商店"),
    reference("EARLY", "攻略站｜伊苏X 原版序幕与第一部", "https://sniperex168.blogspot.com/2023/10/YS10-ch01.html", "firsthand_gameplay", "卡尔纳克、里拉贝壳、近郊获取玛那绳索和首段伙伴故事。", "原版剧情同 Steam"),
    reference("MID", "攻略站｜伊苏X 原版第四部实玩", "https://sniperex168.blogspot.com/2023/10/YS10-ch04.html", "firsthand_gameplay", "桑德拉斯交谊厅改造、雾霭岛、采集箱与皮卡多。", "原版基础，不用后来追加内容"),
    reference("PLAY", "PSNine｜伊苏X 北境历险原版实玩", "https://www.psnine.com/topic/37572/?page=2", "firsthand_gameplay", "早期地点、船开到海湾岛、海钓、向乔尔报告和船内收获食材。", "主机早期记录仅采用 PC 共有的内容"),
    reference("BUILD", "SteamDB｜2570810 Windows public", "https://steamdb.info/app/2570810/depots/", "community_reference", "Windows、公开分支 Build 16284351。", "只核发行版本"),
]


SLOTS = [
    ("卡尔纳克第一站", "游戏近郊、里拉的贝壳和城内问话都在第一部。", [
        ("刚能自己逛卡尔纳克，你会先去镇里，还是朝近郊走？", "STORE EARLY",
         [("留在镇里问问刚见到的人", "o"), ("去看新的地图和路", "w")]),
        ("拿到里拉的贝壳后，故事还等着往前。你会先看看日记吗？", "EARLY",
         [("先看已有的人物记载", "c"), ("接着走，想知道里拉接下来会说什么", "s")]),
        ("从城里去近郊前还有一点时间。你会看看商店吗？", "EARLY PLAY",
         [("看一圈能带走些什么，再上路", "y"), ("先沿路走，晚点再回来逛", "w")]),
    ]),
    ("学会第一项玛那能力", "第一部玛那绳索，另核滑板和玛那感应适用时期。", [
        ("刚学会玛那绳索，你会在哪儿先试？", "MANA EARLY",
         [("先在近郊那几处固定点练一下", "t"), ("去看看原先够不着的地方", "w")]),
        ("拿到格林布尔之板，前面有水面。你想怎么通过？", "MANA PLAY",
         [("找一块开阔水面，试着在水上滑", "i"), ("先走认得的岸路，过一会再试", "q")]),
        ("到雾霭岛刚会用玛那感应，你会用来找什么？", "MANA MID",
         [("看附近有没有埋着的物件", "c"), ("先找游戏里的下一处机关", "p")]),
    ]),
    ("北湾如何出发", "实际船上地图、港岛可待选择，保留首章城镇替换。", [
        ("海图上多了一个没调查的点。你要先改道看看吗？", "SAIL MID",
         [("去认认这回开的是什么地方", "w"), ("先照主线行程，回来再调查", "q")]),
        ("这次要离开卡尔纳克，你想先核一下什么？", "EARLY PLAY",
         [("看一下这段还没去的地方", "w"), ("看看镇里有没有还在等的对话", "o")]),
        ("从桑德拉斯号刚准备出航。你会先决定哪件事？", "SAIL PLAY",
         [("按海图定下要去的岛", "y"), ("先看看水上有什么新发现", "w")]),
    ]),
    ("在甲板上和谁说话", "原生船员、新商店与人物对话，替换可用开头卡嘉。", [
        ("有新船员住进桑德拉斯号。你回船先去哪边？", "SAIL FISH",
         [("去问新来的船员过得怎样", "o"), ("先看看多了什么服务", "y")]),
        ("莫米娜他们开始在船上做生意。你打算在哪儿补货？", "FISH",
         [("在船上一次买好，接着出海", "y"), ("等到了镇里，顺便看看街上", "w")]),
        ("卡嘉刚认识亚特鲁没多久。下一段对话你会怎么读？", "STORE EARLY",
         [("等等，听完她自己怎么说", "r"), ("读到下一件事，继续看近郊", "s")]),
    ]),
    ("水边做一次什么", "海钓开得较迟，普通水边和海上标记分别可替代。", [
        ("近郊水里看见鱼影。你有饵，但还要继续赶路。怎么选？", "FISH EARLY",
         [("现在停一下，试一条新鱼", "t"), ("先把这段路走完，回程碰上再钓", "q")]),
        ("乔尔上船后，突然在海图上看到海钓点。你会？", "FISH PLAY",
         [("开过去，试试水上能钓什么", "c"), ("记一下位置，先沿设定的路线走", "y")]),
        ("陆地钓鱼时能选亚特鲁或卡嘉。你更想怎么试？", "FISH",
         [("让平时控制得熟的人钓", "t"), ("换个人，看看她或他的表现", "r")]),
    ]),
    ("古老的石与人的记录", "用从本篇得来的符文石、早期日志和结算。", [
        ("看见一块符文石，但今天还要去下一个点。你会停吗？", "FISH",
         [("先读一遍，想知道这地方以前发生什么", "s"), ("记住地点，返程有空再读", "q")]),
        ("冒险日记出现新人物情报，你会马上翻吗？", "EARLY PLAY",
         [("现在翻，想把刚认识的人记清楚", "r"), ("下次停下来再一起看", "y")]),
        ("随船报告这趟钓鱼成果时，你会先看哪项？", "FISH PLAY",
         [("还有哪些鱼没登记", "c"), ("这趟报告能领到什么", "f")]),
    ]),
    ("把桑德拉斯安排好", "交谊厅船只改造和食材箱各有明证，含第一部补给选择。", [
        ("交谊厅能改造桑德拉斯号了，你打算花掉现有材料吗？", "MID PLAY",
         [("先改善眼下最常用的一项", "g"), ("先收着，等下次有更多改造选项", "y")]),
        ("船舱的食材箱能收成了。你怎么安排？", "MID PLAY",
         [("回船时顺手去取一趟", "y"), ("等凑巧要做料理，再去看有什么", "h")]),
        ("第一部市区出发前还能准备道具。你会怎样花这一点钱？", "EARLY",
         [("买已经确定要用的补给", "y"), ("先留着，玩过近郊再选", "w")]),
    ]),
    ("随剧情走还是去支线岛", "只写游戏世界里的真实岛转换和舰上回返。", [
        ("去海湾岛能看支线，主线也开了。你先选哪边？", "MID PLAY",
         [("先看看海湾岛还有谁等着", "o"), ("先往下一座主线岛走", "q")]),
        ("从近郊办完眼下的事，前面有一小段没逛过。你会返程吗？", "EARLY",
         [("多走一小段再回去", "w"), ("回到镇里，看看有哪些新对话", "o")]),
        ("桑德拉斯回到有熟人的海域，你想停多久？", "SAIL PLAY",
         [("去刚路过的地点补一项没做完的事", "q"), ("再航行一段，看看海图新开的边", "w")]),
    ]),
    ("认识卡嘉和亚特鲁", "首章和船上对话都可早期回顾。", [
        ("刚看卡嘉跟亚特鲁同行时，你更想了解哪边？", "STORE EARLY",
         [("他们为什么要一块走", "s"), ("两个人看同一件事会有什么不同", "r")]),
        ("回到卡尔纳克那段，你最愿意再看什么？", "EARLY",
         [("他们彼此认识的起头", "r"), ("城镇、海边到近郊的变化", "w")]),
        ("先听到里拉在贝壳中说话，你最想知道什么？", "EARLY",
         [("这个声音到底是什么来历", "p"), ("亚特鲁接下来会跟她说些什么", "r")]),
    ]),
    ("海图上的见闻", "虚构图、符文石与镇景为三个独立体验。", [
        ("桑德拉斯第一次能开出湾时，什么让你愿意继续找岛？", "SAIL PLAY",
         [("地图上看得见却还没调查的那些点", "w"), ("想让船上能做的事多一点", "g")]),
        ("读完一块符文石，你比较喜欢哪部分？", "FISH",
         [("知道海湾里以前的人有什么故事", "s"), ("把几块石头各说的一段合起来", "p")]),
        ("从镇里走到近郊，你头一次最留意哪种景色？", "EARLY",
         [("港湾外还有别处连着", "w"), ("卡尔纳克街上各人正在忙什么", "h")]),
    ]),
    ("旅程中哪件事变化明显", "玛那早期与舰内两种较后功能均有独立回顾。", [
        ("第一次用玛那绳索过去后，哪点最有意思？", "MANA EARLY",
         [("能到之前只是远远看见的地方", "w"), ("看到固定点时能一次次练顺", "t")]),
        ("船上开了临时商店，你主要喜欢哪点？", "FISH SAIL",
         [("原来在街边见的人也成了同伴", "r"), ("回船就能安排好一些杂事", "y")]),
        ("船舱里的皮卡多开始有各自的位置以后，你最愿意做什么？", "MID PLAY",
         [("回船看看这些小家伙", "h"), ("去别处找我还没遇到的皮卡多", "c")]),
    ]),
    ("再去一次会把时间留给谁", "首章、普通钓鱼及海图取材，不要求结局。", [
        ("要从卡尔纳克再走一遍，你想多花时间在哪儿？", "EARLY MANA",
         [("多和早些时候没聊够的人说几句", "o"), ("在近郊试试以前没走过的线", "w")]),
        ("钓到第一条鱼之后，什么最能让你想继续钓？", "FISH",
         [("另一个钓点可能有没见过的鱼", "c"), ("手感逐渐顺了，想再试几杆", "t")]),
        ("重开奥贝利亚湾的旅程，你更愿意补什么？", "SAIL FISH PLAY",
         [("从船上看过去、却没停过的地方", "w"), ("有不同故事的符文石", "s")]),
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
            'interpretation_boundary': "只用原版奥贝利亚湾、卡尔纳克、玛那和桑德拉斯号。后期开船内设施或海钓的题位留初期替换。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.ys-x-nordics-cle", "伊苏X -北境历险-", ["steam-2570810"],
    "Steam Windows App 2570810，Nihon Falcom／云豹娱乐《伊苏X -北境历险-》原版，正式 public Build 16284351。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam 标示 2024-03-13，官方区域日期 2024-03-14。云豹确认原版 2.00 于 2024-09-26 恢复销售；按已有正式 Windows 正篇经历作答，不假定当前所有地区可购。",
           "简中、繁中、韩文界面字幕、日配。同正篇另一地区 NIS America 为 App 2731870。",
           "《伊苏X -诺曼荣光-》云豹 Steam 3821790 是独立增强版；本稿不采用其追加区域、额外剧情或专属游戏功能。",),
)]
