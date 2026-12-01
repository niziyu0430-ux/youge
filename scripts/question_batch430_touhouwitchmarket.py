from question_authoring import SIGNALS, pack


PREFIX = "THNIGHTMKT"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Meboxen Studio 中文 Windows 本体", "https://store.steampowered.com/app/3950050/?l=schinese", "official_store", "魔理沙与灵梦、十日、白天三次事件、道具与技能、Extra、贴纸背景；原游戏截图。", "1.3.2 正式本体"),
    reference("BUILD", "Windows 公开分支和 DLC 边界", "https://steamdb.info/app/3950050/depots/", "community_reference", "1.3.2 公开构建 23966006；琪露诺的冰雪冒险、赞助包是另列 DLC。", "Windows Steam"),
    reference("NEWS", "开发者沙袋模式补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1833968530899888", "official_documentation", "1.2.5 已加沙袋模式，从历史读取自身构筑，对自定义目标；限存八套对手配置。", "免费本体更新，包含于 1.3.2"),
    reference("VER", "开发者 1.3.2 更新", "https://steamdb.info/patchnotes/23966006/", "official_documentation", "1.3.2 对所有玩家开放创意工坊，基础玩法可不使用模组。", "公开版本"),
    reference("PLAY", "peter0318 的 PC 全成就实机和截图", "https://www.ptt.cc/bbs/Steam/M.1768908185.A.5E2.html", "firsthand_gameplay", "公馆的充能和暴击说明、道具图鉴、指针、配套、算术教室、加速显示、历史种子及 Extra。", "Windows 本体 1.1.1 已存在的功能"),
    reference("ACH", "本体 Steam 成就页", "https://steamcommunity.com/stats/3950050/achievements/?l=schinese", "official_documentation", "算术教室、连胜、不同难度和各种局内成就目标。", "原生 Windows 本体"),
    reference("METER", "中文玩家实测指针充能", "https://wiki.biligame.com/witchnightmarket/%E5%85%85%E8%83%BD", "firsthand_gameplay", "物品充能、指针跳进展柜和触发顺序。", "Windows 本体"),
    reference("ITEM", "中文道具效果图鉴", "https://wiki.biligame.com/witchnightmarket/%E7%99%BD%E8%89%B2%E9%81%93%E5%85%B7", "firsthand_gameplay", "姆Q魔法书加其他物品的数值、灯笼可充能、白色小物品与展柜格。", "本体常规物品"),
]


SLOTS = [
    ("白天稀缺的三个事件", "购入道具、获得技能、经验、稀有改造均为白天事件。", [
        ("今天剩一个事件，你想拿物品还是学技能？", "STORE",
         [("买件能立刻摆进去的道具", "b"), ("去碰碰技能，给后几天做准备", "g")]),
        ("白天选项里出现稀有改造，你敢试吗？", "STORE",
         [("想看看它能把旧道具改成什么样", "i"), ("先去拿经验，按原来的方向走", "g")]),
        ("遇到算术教室，你会把今天一次机会花在这儿吗？", "PLAY ACH",
         [("进去做题，看看这次出什么", "p"), ("留给更需要的购物事件", "y")]),
    ]),
    ("摆柜和局内预算", "摆放、上下架和品质是本体普通局。", [
        ("展柜挤满了，商店又有喜欢的东西。买不买？", "STORE PLAY",
         [("买了，把柜里一件先换下来", "b"), ("把钱留给下一次，先用原来的", "y")]),
        ("有了姆Q魔法书，柜里格子不多。先留谁？", "ITEM",
         [("留下能跟魔法书互相配合的", "b"), ("保留单用也满意的东西", "i")]),
        ("小物品商店有几样都买得起，你怎么选？", "STORE PLAY ITEM",
         [("挑一件能带动柜里旧东西的", "b"), ("买一件没拿过的，看看能不能用", "c")]),
    ]),
    ("指针与词条", "充能会改变指针，可以读公馆或图鉴验证。", [
        ("刚发现指针突然往右跳，你先做什么？", "PLAY METER",
         [("看公馆的充能说明", "p"), ("再看一晚，盯住它从哪儿开始跳", "f")]),
        ("灯笼摆进了展柜，你想验证什么？", "ITEM METER",
         [("看它是怎么给自己充能的", "y"), ("看跟旁边道具同柜有啥变化", "b")]),
        ("公馆里有充能和暴击说明，你先查哪条？", "PLAY",
         [("我更想懂指针怎么决定触发", "p"), ("我更想懂突然跳出的高数值", "f")]),
    ]),
    ("局中定方向", "同一局里早换晚换、复现旧局和临时搭配各有不同。", [
        ("连着两天都没来等的道具，你会换想法吗？", "STORE",
         [("拿眼前能配的，换个方向", "i"), ("再多等一天，继续做原来的组合", "g")]),
        ("新出的技能不错，可它只配柜里一件。要吗？", "STORE",
         [("拿下，之后围着那件重摆", "b"), ("先用现在装上就能配合的技能", "y")]),
        ("想重现旧局，你会复用历史里的种子吗？", "PLAY",
         [("会，换掉自己纠结的那一步", "f"), ("不开同一种子，看新一局给什么", "w")]),
    ]),
    ("把失败变成下一步", "历史不是必需；普通夜晚选择也可答。", [
        ("一晚输了，第二天你会优先动哪里？", "STORE PLAY",
         [("回头看看哪些道具没接起来", "f"), ("当天先去找一件更好用的道具", "b")]),
        ("翻到一份打得不错的记录，你想拿它做什么？", "STORE NEWS",
         [("放进沙袋模式，认真试一遍", "t"), ("去玩 Extra，体验当它是对手", "i")]),
        ("夜里能加速了，你习惯开不开？", "PLAY",
         [("先按正常速度看完触发顺序", "p"), ("加快，早点看到这套的结果", "f")]),
    ]),
    ("图鉴、记录和新局", "图鉴可看对手组合，Extra 可导入朋友或旧局。", [
        ("图鉴里有对手的搭法，你会照着配吗？", "PLAY",
         [("先照着摆，看看为什么能连上", "t"), ("只借一两件，其他按自己想法来", "i")]),
        ("Extra 里能见到别人的旧构筑，你想先选谁？", "STORE PLAY",
         [("挑自己的，看看现在比以前强多少", "g"), ("挑朋友的，看看他摆得多怪", "o")]),
        ("拿到一个没用过的白色小道具，你会留着吗？", "ITEM STORE",
         [("先带着它过一晚再决定", "i"), ("暂时不用，保住现在的摆法", "y")]),
    ]),
    ("魔理沙的桌面和故事", "贴纸可自选，剧情有灵梦与魔理沙；没有虚构对话分支。", [
        ("魔理沙第一晚前，你先看她手上的什么？", "STORE",
         [("先算她能买什么小道具", "y"), ("想知道灵梦又说了什么", "r")]),
        ("背景上能放贴纸，你喜欢怎么摆？", "STORE",
         [("配成一套颜色和风格", "a"), ("有新贴纸就先换上看看", "c")]),
        ("开局就看到魔理沙欠了灵梦的钱，你先定什么目标？", "STORE",
         [("就想知道她最后怎么把这事收场", "s"), ("先把这局的道具配得像个样子", "b")]),
    ]),
    ("挑战是在何时切换", "普通对局与成就、难度、沙袋中的自定义可选。", [
        ("第一次走到第十晚，你还想多试什么？", "STORE",
         [("拿熟悉的道具，试一局更稳的", "t"), ("整套换掉，看看还能不能走到这儿", "i")]),
        ("沙袋模式能另存对手，你打算留哪种配置？", "NEWS",
         [("留一套以后一直拿来对比", "y"), ("留几套风格不同的，换着试", "i")]),
        ("打过一局后想提高难度，你怎么选？", "ACH STORE",
         [("先在原难度换些不熟悉的道具", "g"), ("熟悉的摆法直接拿去试更难的", "k")]),
    ]),
    ("回想一天选哪件", "普通事件、同类搭配和稀有改造都有独立侧重点。", [
        ("十天里，你最容易为哪种白天事件停一下？", "STORE",
         [("看到一个正缺的道具", "b"), ("看到一个没见过的怪事件", "w")]),
        ("一件白色道具放到最后，你更满意哪一点？", "ITEM PLAY",
         [("它虽不起眼却帮很多件转起来", "y"), ("这是我自己乱试才发现的", "i")]),
        ("改完一件旧物品，你最想看到什么？", "STORE",
         [("效果意外带出一套全新的摆法", "b"), ("一下就显示出来的独特效果", "f")]),
    ]),
    ("回想舞台与风格", "夜晚可看像素效果，贴纸背景只一题，故事人物是替换。", [
        ("回想夜晚结算，什么最容易把你逗乐？", "STORE PLAY",
         [("几根指针突然一起往前飞", "f"), ("明明普通的道具出了夸张的效果", "i")]),
        ("你最愿意留哪个夜市画面？", "STORE PLAY",
         [("贴纸刚好衬得像素背景很好看", "a"), ("魔理沙被人说得没法接话的场面", "r")]),
        ("看到不同颜色的词条，你最喜欢它帮你做什么？", "PLAY",
         [("一眼认出这件跟哪几件能搭", "b"), ("分清哪些效果以前没认真看", "p")]),
    ]),
    ("回想有投入感的时刻", "早局改摆、支线算术和高难连胜独立。", [
        ("哪一刻最像你终于懂展柜了？", "STORE METER",
         [("物品开始按我猜的顺序亮起来", "y"), ("上回总输的局面现在能过了", "g")]),
        ("进算术教室时，你最享受哪一段？", "PLAY ACH",
         [("自己很快想出来答案", "p"), ("紧张的十日里突然玩起另一件事", "i")]),
        ("打高难度时，最让你愿意再开一局的是什么？", "ACH STORE",
         [("离下一次连胜近了一点", "k"), ("还想把没成的组合做出来", "b")]),
    ]),
    ("回想何时想再来", "Extra、常规重玩与题图装饰独立。", [
        ("把旧构筑变成对手，你想看到什么？", "STORE PLAY",
         [("旧摆法到底有多难对付", "f"), ("朋友第一次见它的反应", "o")]),
        ("只抽得出十来分钟再开，你更想玩什么？", "STORE PLAY",
         [("重试一套眼看就能搭好的展柜", "b"), ("用之前没买过的小物开始", "w")]),
        ("回看这一局结束的样子，你更在意什么？", "STORE PLAY",
         [("柜里东西真的连成了一套", "y"), ("魔理沙和背景看着有我的风格", "a")]),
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
            'interpretation_boundary': "魔理沙的十日流程及正式本体免费模式。沙袋、Extra、装饰和成就仅作为适用情境，不要求玩家安装创意工坊或购买 DLC。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-witchs-night-market", "东方魔女夜市", ["steam-3950050"],
    "Meboxen Studio 2025 年正式发行的 Steam Windows 本体，简体中文，1.3.2 / 公开构建 23966006。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("保留白天三个事件与夜晚结算节奏。",
           "用展柜指针、事件和旧存档突出本作差异。",
           "每题可换到不依赖 Extra 或沙袋的本体经历。",),
)]
