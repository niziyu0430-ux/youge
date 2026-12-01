from question_authoring import SIGNALS, pack


PREFIX = "SCRIPTORIUM"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("PC", "Yaza Games Steam 简体本篇", "https://store.steampowered.com/app/3119540/?l=schinese", "official_store", "Windows 正式发行、中文名称、故事和沙盒、装修、合成画面和导出。", "独立付费艺术包与支持包只作版本划界。"),
    reference("SITE", "Yaza Games 创作与模式常见问题", "https://www.yazagames.com/faq", "official_docs", "文本框、字号、字体、简体输入、故事模式和沙盒独立性。", "发布前写作；采纳可由正篇印证的已实装功能。"),
    reference("RELEASE", "Yaza Games 首发说明与补丁", "https://store.steampowered.com/news/posts/?enddate=1776882615&feed=steam_community_announcements", "official_update", "正式版及大号花体首字、身体部件在首发后已实装。", "仅采用已上线功能。"),
    reference("JUNE", "Yaza Games 6 月正式更新公告", "https://steamcommunity.com/app/3119540/allnews/", "official_update", "沙盒作品集、PNG 透明背景、编辑复用图案、Jimbo 和卡片纸、鸽子等免费素材、图书和界面。", "新闻页同列未来消息。本卷只用标明已上线的功能。"),
    reference("AUG", "Yaza Games Wholesome Update 上线公告", "https://steamcommunity.com/app/3119540/allnews/?l=english", "official_update", "自存沙盒图案模板及可着色花朵、小岛、模块树、房屋、母猪和小猪。", "免费更新主体；不用收费扩展的家具和皮肤。"),
    reference("PIGMENT", "Yaza Games 颜料工坊玩法日志", "https://store.steampowered.com/news/posts/?enddate=1769201937&feed=steam_community_announcements", "official_docs", "故事颜料花园、色彩实验、不同日用品、龙与液态金。", "开发期内容和正式 Steam 成就互查。"),
    reference("ACT", "Steam 本篇成就清单", "https://steamcommunity.com/stats/3119540/achievements", "official_platform", "买草图、花园花卉、发现颜色、首个客单、王室订单、装饰支出与闯关。", "不将成就计数误当委托过关的强制门槛。"),
    reference("BUILD", "SteamDB Windows 分发分支", "https://steamdb.info/app/3119540/depots/", "platform_record", "Windows depot 3119541，public Build 24574666。", "仅用于核版本。"),
    reference("ORDERS", "Yaza Games 委托开发日志", "https://store.steampowered.com/news/posts/?enddate=1745603799&feed=steam_community_announcements", "official_docs", "回头客和变化的要求、客户性格与手稿订阅。", "正式商店与实际成就交叉，未发内容不用。"),
    reference("LAUNCH", "Yaza Games 和 Mythwright 正式发行稿", "https://www.gamespress.com/Create-Medieval-Masterpieces-in-SCRIPTORIUM-MASTER-OF-MANUSCRIPTS-Out-", "official_material", "交付委托、书写与构图工具和工坊局部装修、宠物。", "正式 PC 上线稿。"),
]


SLOTS = [
    ("来信、草图和委托", "工作室收到订单后，从委托要求、具体角色或构图资源着手。", [
        ("早上收到委托信，今天要画一封情书。你会先做什么？", "PC JUNE",
         [("把对方要求读清楚，再挑图", "q"), ("先试一个花边，看整张信像什么", "a")]),
        ("画一张委托地图时，只差一个醒目的地标。你怎么挑？", "PC",
         [("从已有图案里找一栋合适的楼", "y"), ("去翻没用过的素材找点意外", "w")]),
        ("Jimbo 来工坊订中世纪卡片。你会先想卡面线索，还是先试画？", "JUNE",
         [("先照着他这封单子的要求排", "q"), ("拿卡片纸摆两种画面再选", "i")]),
    ]),
    ("羊皮纸的用途和摆放", "手稿边饰、底纸和画面留白的选择。", [
        ("打算做一张深色手稿，你先放正中的大图，还是先看首字？", "PC RELEASE",
         [("先把大图摆好，其他跟着它走", "y"), ("先试大花体首字在深底上醒不醒目", "a")]),
        ("舞会邀请函的图已经选好，该定羊皮纸了。你会挑哪种？", "PC",
         [("挑长一点的，文字和画分开摆", "y"), ("挑紧凑的，把文字嵌进画面", "a")]),
        ("画中古手稿的边角时，边上还能添些小图。你想加什么？", "PC",
         [("配上几条藤蔓，让边框有个样子", "a"), ("塞一只怪模怪样的虫子", "i")]),
    ]),
    ("故事模式的颜料工坊", "按当前稿件、快速用现有资源或试未知颜色。", [
        ("故事里在颜料工坊攒了花材。你会把它先用在哪？", "PIGMENT ACT",
         [("先做当前手稿缺的那种颜色", "q"), ("试一个还没发现过的颜色", "b")]),
        ("稿子底色已经搭好，颜料工坊也能做金色。你怎么安排？", "PIGMENT ACT",
         [("做点金色给首字提亮", "a"), ("保留现有颜色，先把画稿寄走", "q")]),
        ("花园刚能添一盆花。你更想买哪种？", "PIGMENT ACT",
         [("自己常用颜色的那盆", "y"), ("从来没在作品里用过颜色的那盆", "w")]),
    ]),
    ("文字、首字和画面", "用文本工具选择内容与可读性。", [
        ("羊皮纸上的字排得有点挤。你会先改哪儿？", "SITE PC",
         [("把字号调小，让句子落进原来的位置", "y"), ("挪动文本框，留住大字的样子", "a")]),
        ("做一页自己的中文手稿，长句和大花体首字都想放。你先试哪块？", "SITE RELEASE",
         [("先把中文段落排顺", "y"), ("先用花体首字试一个醒目的页角", "a")]),
        ("沙盒在做一页歌词，配图已经有了。你会怎么摆文字？", "SITE PC",
         [("整段放一起，让人顺着读", "q"), ("把歌里最有画面的两句拆出来", "i")]),
    ]),
    ("日常积累和工坊花销", "故事模式的金币与空间用途。", [
        ("刚交完前三单，工坊还有点空。你想先拿金币买什么？", "PC ACT",
         [("买几张之后画稿常用的草图", "g"), ("换块地毯，把工作台边布置舒服", "h")]),
        ("下个订单画得起，但草图店有你一直没收过的图。你会？", "JUNE ACT",
         [("先买下那张没见过的草图", "c"), ("先按现有图案画，把钱攒着", "y")]),
        ("工作台边终于能添东西了。你更想先加什么？", "PC LAUNCH",
         [("换盏灯，把看纸的那一角弄亮", "a"), ("添个宠物，让它在画稿时待在旁边", "h")]),
    ]),
    ("沙盒作品集的整理和重新打开", "离开委托后管理多个创作。", [
        ("作品集里两张沙盒稿都还没收尾。你今晚先做哪件？", "JUNE",
         [("挑最接近完成的那张收尾", "q"), ("每张都试一版，看看哪张更好", "i")]),
        ("给朋友做了一套几张小卡，沙盒作品集打算怎么存？", "JUNE",
         [("放进同一组，一起看整套", "y"), ("先留各自的版本，等画完再归在一起", "f")]),
        ("上周完稿的羊皮纸可以重新打开。发现边框还想动，你会？", "JUNE",
         [("回到旧稿，只把那圈边修细", "f"), ("开一张空白纸，试一圈全新的边", "i")]),
    ]),
    ("沙盒新素材与模板", "完成后保留组件，或以明场景选择主题。", [
        ("沙盒用几块图拼出满意的纹章。下一张也要用，你怎么做？", "AUG",
         [("存成自己的草图模板", "y"), ("下张另外拼一枚，让它长得不一样", "i")]),
        ("新素材里有模块树和小岛，打算画一小片风景。先从哪儿起？", "AUG",
         [("把岛定好，再想上面长什么", "y"), ("先拼一棵树，顺着它搭地方", "i")]),
        ("沙盒刚开一张小纸，图案挑了半天。鸽子和小猪你先拖谁？", "AUG JUNE",
         [("摆鸽子做一枚小角标", "a"), ("让小猪占主位，当画里的主角", "r")]),
    ]),
    ("透明导出和朋友之间传作品", "分别按文件用途与作品能否接着做选择。", [
        ("做了个沙盒页角，想给朋友当贴图用。导出时留不留纸底？", "JUNE PC",
         [("导成透明 PNG，只留图案", "q"), ("连羊皮纸一起留，让对方看到整张", "a")]),
        ("朋友也玩《缮写室》，想接着改你拼的花边。你怎么给？", "JUNE",
         [("传图案组合，让对方在沙盒里接着改", "o"), ("先发一张成图，看看他想改哪儿", "f")]),
        ("作品集里有一张以后还会用的请柬，你现在想先留什么？", "JUNE AUG",
         [("把排好的图案存成模板，留给下一张", "y"), ("现在导出整张，把这个版本存下来", "c")]),
    ]),
    ("委托和角色印象", "从不同已经可接触的角色事件回顾投入点。", [
        ("想起第一次接国王的订单，你当时更在意什么？", "ACT PC ORDERS",
         [("终于接到王室来信，想看看后续", "s"), ("这张稿子得做出一眼能认的样子", "a")]),
        ("同一个客户又来了一封信。回想你最喜欢那几单，什么让你想继续接？", "PC ORDERS",
         [("想知道他上次的事后来怎样了", "s"), ("想试试同一个人能给多少不一样的画题", "i")]),
        ("回想你做过的委托，哪件事最想再体验一次？", "PC JUNE",
         [("跟着 Jimbo 的来信做中世纪牌", "i"), ("交完一封情书，看客人接下来怎么说", "o")]),
    ]),
    ("插图语言和细节", "由画格与材料选择回想创作审美。", [
        ("回看一张放了很多小图的羊皮纸，你最喜欢哪部分？", "ACT PC",
         [("角落里乍一看不起眼的小东西", "w"), ("整张纸上图案和文字排得很顺", "a")]),
        ("从小画幅换到大羊皮纸时，你玩得最投入的是哪一步？", "PC",
         [("把原来想放的角色和背景都画满", "r"), ("留出一块空地，让中心最醒目", "a")]),
        ("做过有首字和插图的手稿后，哪一种内容更想再做？", "PC SITE RELEASE",
         [("先写一句话，其他图围着它排", "s"), ("先拼出角色，再给画找一句字", "i")]),
    ]),
    ("回想工坊成长", "用单次 campaign 的实际收集与装修感受区分投入。", [
        ("翻到颜料工坊已经解开一排颜色时，你最开心的是什么？", "PIGMENT ACT",
         [("又多收了一种没见过的色", "c"), ("以后配色不必总用同一套", "b")]),
        ("还记得新工坊的第一笔报酬吗？最容易让你觉得有进展的是？", "PC ACT LAUNCH",
         [("买下自己的第一张新草图", "g"), ("摆出自己喜欢的一角", "h")]),
        ("如果回去看原来的工作室存档，你会先去看什么？", "PC LAUNCH",
         [("现在还在那里陪着你画稿的宠物", "h"), ("已经能拿来接新单的收藏图案", "c")]),
    ]),
    ("自己的画、分享和重做", "从游戏内沙盒、图库和本次创作经验回顾选择。", [
        ("哪件沙盒作品值得你再打开一次？", "JUNE PC",
         [("那套还可以接着补齐的中世纪卡", "g"), ("那张已经完稿但还想再试一次构图的羊皮纸", "f")]),
        ("如果请朋友看存下来的手稿，你更想让他看哪件？", "JUNE PC",
         [("一看就知道只会是我做的那张", "a"), ("花边还能拆开，一起接着画的那张", "o")]),
        ("现在想在《缮写室》再坐一会儿。你会先开哪边？", "PC SITE",
         [("回故事工坊，拆开下一封来信", "s"), ("开沙盒，找张没用过的纸试画", "w")]),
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
            'interpretation_boundary': "按游戏内缮写、工坊和沙盒创作偏好选择；委托风格、收藏与创作习惯均无标准答案。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.scriptorium-master-of-manuscripts", "缮写室：羊皮卷大师", ["steam-3119540"],
    "Yaza Games 的 Steam Windows 正式版，Build 24574666。故事模式、沙盒和 2026 年公开免费更新。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("商品名按 Steam 简体中文本体规范化冒号前空格。",
           "联动委托和沙盒模板来自免费的 6 月和 8 月正式更新。",
           "故事进度、颜料店与客户选项另有沙盒创作替换情境。",),
)]
