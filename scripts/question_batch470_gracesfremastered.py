from question_authoring import SIGNALS, pack


PREFIX = "GRACES470"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中本体", "https://store.steampowered.com/app/2530980/Tales_of_Graces_f_Remastered/?l=schinese", "official_store", "正式简中名、艾斯贝尔、理查、苏菲、兰特花田和誓言、同化称号、迈向未来的系谱篇。", "独立 Windows 重制本体"),
    reference("NEW", "万代南梦宫欧洲重制功能说明", "https://en.bandainamcoent.eu/tales-of/news/whats-new-tales-of-graces-f-remastered", "official_documentation", "冲刺、地图加速、沙漏、主线图标和距离、自动、控键、过场和小剧场快进、术技绿色、色觉标记、一周目 GRADE。", "只使用 Steam 重制版实装功能"),
    reference("QA", "万代南梦宫重制答疑", "https://en.bandainamcoent.eu/tales-of-graces-f-remastered-qa", "official_documentation", "来源为 PS3 的 f 版本，标准含系谱篇，故事发生在正篇结束后半年。", "不拿豪华版或 Wii 原版当标准"),
    reference("LAUNCH", "万代南梦宫正式版发布", "https://www.bandainamcoent.com/news/tales-of-graces-f-remastered-now-available", "official_documentation", "2025-01-17 PC Steam 正式发布、现代 PC 改动、标准本体。", "正式 Windows 版"),
    reference("PATCH", "Steam 11 月官方发布记录", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1816849002009409", "official_documentation", "2025-11-19 已发布更新的公版。", "作为版本依据，不把维护更新当新玩法"),
    reference("DEPOT", "Steam Windows 公共分发", "https://steamdb.info/app/2530980/depots/", "community_reference", "公开 build 20566712。", "仅版本记录"),
    reference("SETUP", "重制版实玩，称号、同化及元素壶", "https://www.youtube.com/watch?v=INmXvZ_KqSc", "firsthand_gameplay", "配装菜单用于称号、同化、元素壶槽位。", "只采用虚构游戏数值及菜单"),
    reference("MENU", "重制版实玩各菜单说明", "https://www.gamerguides.com/tales-of-graces-f-remastered/guide/basics/gameplay/menus/", "firsthand_gameplay", "称号 SP、称号技能习得、旅店委托、同化、图鉴、元素壶。", "只采用正式版已开放的早期机制"),
    reference("MIX", "重制版实玩元素壶机制", "https://www.gamerguides.com/tales-of-graces-f-remastered/guide/basics/gameplay/battle-basics/guide", "firsthand_gameplay", "成年篇从马利克获得，放料理、登记道具或书，容量和槽位分别与不同用途有关。", "不假设童年篇可用"),
    reference("LHANT", "重制版实玩，童年回兰特", "https://www.gamerguides.com/tales-of-graces-f-remastered/guide/walkthrough/chapter-1-childhood/return-to-lhant/", "firsthand_gameplay", "兰特限时沙漏通向雪莉亚，宅邸与父亲对话、称号、桌上小剧场。", "重制早期，专名与 Steam 简中对照"),
    reference("HILL", "重制实玩，兰特山丘与北路", "https://www.gamerguides.com/tales-of-graces-f-remastered/guide/walkthrough/chapter-1-childhood/lhant-hill-north-lhant-road/", "firsthand_gameplay", "开局 GRADE，少年艾斯贝尔与休伯特，兰特山丘场景与后续去处。", "正确开局"),
    reference("GSHOP", "Steam 重制版实玩 GRADE 条目", "https://steamcommunity.com/app/2530980/discussions/0/4852155320357114233/", "firsthand_gameplay", "同化折扣、更多 SP、元素壶消耗品生成等装备，并区分周回限制。", "只采用和官方重制公告相符的配置项"),
]


SLOTS = [
    ("兰特童年篇", "真实早期场景的留意对象与下一步。", [
        ("兰特花田里出现失去记忆的女孩。你这时更想先看什么？", "STORE HILL",
         [("她还记得什么、怎么回应大家", "o"), ("花田这一幕怎么把几个人带到一起", "s")]),
        ("在兰特宅邸里，父亲喊艾斯贝尔过去。你想怎么走这段？", "LHANT",
         [("先去见父亲，接着看主线", "q"), ("想走一趟雪莉亚那边的沙漏", "o")]),
        ("回到宅邸，艾斯贝尔房里的桌子也有小剧场。你会先看吗？", "LHANT NEW",
         [("先看看桌子上能触发什么", "w"), ("先出去，把下一段故事看了", "s")]),
    ]),
    ("重制地图的帮助", "距离、沙漏和加速移动光标的可用选择。", [
        ("兰特的主线地点标了距离。这是第一次走，你先做什么？", "STORE HILL NEW",
         [("按距离提示找下一段剧情", "q"), ("先往山丘边上去看看", "w")]),
        ("在世界地图上要从兰特挪到远处。你会加速地图光标吗？", "NEW",
         [("加速，直接挪到想找的地方", "t"), ("不加速，沿路看看附近的位置", "w")]),
        ("主线标了感叹号，另一头是沙漏。你这次会先去哪？", "NEW LHANT",
         [("先看雪莉亚这类会过期的支线", "o"), ("跟感叹号，把刚才的主线顺下去", "s")]),
    ]),
    ("可选的 GRADE", "正式一周目已开放的成长和同化偏好。", [
        ("还在童年篇，开场就能逛 GRADE。你准备怎样开档？", "NEW HILL",
         [("选上自己用得上的便利项", "y"), ("先照默认打第一段，再决定", "t")]),
        ("开始常去商店做同化。你会开 GRADE 的同化折扣吗？", "NEW GSHOP STORE",
         [("开着，多试几样配方也不心疼", "i"), ("留正常费用，只做眼下要用的", "y")]),
        ("要练苏菲的几个称号。你想怎么安排额外 SP？", "GSHOP MENU STORE",
         [("愿意用 GRADE 加成，想快点看技能", "g"), ("先不用加成，照常一步步把称号练完", "t")]),
    ]),
    ("称号不是装饰", "根据新标记与实际培养选择留存和更换。", [
        ("新称号能解锁技能，你现有的还没练完。先做什么？", "STORE MENU SETUP",
         [("先把现在那个称号练完", "t"), ("换新的，试它能学什么", "i")]),
        ("刚学的术技用绿色显示。你这会儿会先做什么？", "NEW MENU",
         [("打开看看它能给现有配装添什么", "b"), ("留给下次，在游戏里先继续前进", "q")]),
        ("艾斯贝尔刚得到领主继承者相关的称号。你先换上吗？", "LHANT MENU",
         [("先换上，看看这一段得到的奖励", "g"), ("先留原称号，把没学的能力补完", "t")]),
    ]),
    ("同化和旅店的东西", "真实队伍管理菜单与资源取舍。", [
        ("兰特的旅店想收一种你正好有的道具。你会先怎么用？", "MENU STORE",
         [("先交给旅店，把一项委托划掉", "q"), ("先留着，看看同化要不要用它", "b")]),
        ("站在商店同化页，能做一个新道具。材料正好够，你会？", "STORE MENU",
         [("先做出来，看看用途合不合适", "i"), ("先带走材料，留给更确定的配方", "y")]),
        ("成年篇刚拿到元素壶，位置还少。你先放什么？", "MIX SETUP",
         [("放一种会触发的料理", "b"), ("放登记过的道具，走路顺便多出几个", "c")]),
    ]),
    ("跑图和小剧场", "配合当前游戏图、输入及读故事的速度。", [
        ("兰特路上还想找几样东西。你会用新版的冲刺吗？", "NEW HILL",
         [("会，先冲过熟的路段", "q"), ("先用普通跑步，看清周围的东西", "w")]),
        ("重看花田以后又遇到熟悉的小剧场。你想怎么读？", "NEW LHANT STORE",
         [("按键加快台词，早点到下一段", "q"), ("按平时速度，听完角色那几句", "o")]),
        ("走山丘时移动键老按错。你会马上改配置吗？", "NEW HILL",
         [("先去按键界面改顺手", "y"), ("照当前按键多走一段练练", "t")]),
    ]),
    ("另一条可能去的路", "重制辅助和一般探索、存读、事件进度。", [
        ("想折回兰特找遗漏的东西。路上普通遇敌要怎么设？", "NEW STORE",
         [("临时关掉，专心去找漏的", "c"), ("留着，让现在的称号顺便成长", "g")]),
        ("切过地图，已经自动存档。你在这时通常怎么安排？", "NEW",
         [("先停，记住下次从这张图接", "y"), ("再往前走一段，看看下一处", "w")]),
        ("玩到颜色标得不一样的谜题机关。你先看哪样？", "NEW",
         [("先分辨重制版做出的标记区别", "p"), ("先看这些机关分别接向哪里", "w")]),
    ]),
    ("再看一段还是留到下次", "按实装的语音和正篇之后的入口分配注意力。", [
        ("来到雪莉亚的沙漏事件。你现在想怎么留住这段？", "LHANT NEW",
         [("看完她的话，再接着赶路", "o"), ("先记下这处，下次有空再细读", "y")]),
        ("重看一段过场时，你会换另一种配音吗？", "NEW LAUNCH",
         [("换一种，听相同场面的演法", "a"), ("留原来的声音，按习惯再看一遍", "r")]),
        ("正篇走完，能继续《迈向未来的系谱篇》。你会先做什么？", "STORE QA",
         [("进入后日谈，看看半年后的苏菲", "s"), ("先处理正篇里自己留着的事情", "c")]),
    ]),
    ("花田和誓言", "两种可各自成立的早期角色回顾。", [
        ("第一次看艾斯贝尔在花田给人取名时，你更记得什么？", "STORE LHANT HILL",
         [("那位少女变成了苏菲的瞬间", "s"), ("花田的画面和她当时的表情", "a")]),
        ("几个孩子和理查立下友谊誓言时，你更留意谁？", "STORE LAUNCH",
         [("看理查原来想交怎样的朋友", "o"), ("看艾斯贝尔当时把承诺说得多认真", "r")]),
        ("童年之后又回到兰特时，你最在意哪部分？", "STORE QA",
         [("想看艾斯贝尔长大后还记不记得那天", "r"), ("回到熟悉的地方，看看哪里变了", "w")]),
    ]),
    ("养成里留下的东西", "同化、壶和称号各自的成就体验。", [
        ("第一次给苏菲练成一个新称号，你觉得哪里好玩？", "STORE MENU",
         [("不用总戴这个称号，也留下了新能力", "b"), ("终于有一个称号练完整了", "k")]),
        ("第一次在商店把材料同化成新道具，哪点更让你想试第二回？", "STORE MENU SETUP",
         [("没想到两个旧东西真能凑成新的", "i"), ("包里攒的材料终于有地方用", "b")]),
        ("元素壶第一次自己做出东西时，你更看中什么？", "MIX SETUP",
         [("从前已经登记的道具能再拿到", "c"), ("槽位能安排成自己习惯的用途", "y")]),
    ]),
    ("重制版让你记住哪一步", "找距离、限时和字幕对应具体体验。", [
        ("第一次发现兰特的沙漏和主线标记分开，你觉得哪点最方便？", "LHANT NEW",
         [("终于知道哪些地方得早点去看", "y"), ("不用先问攻略，也能看见隐藏对话", "o")]),
        ("地图会报离目的地还有多远。你最常拿它干嘛？", "NEW",
         [("判断这趟要不要现在走到底", "q"), ("看看时间够不够先岔出去一趟", "w")]),
        ("打开结算后的语音字幕后，什么更有印象？", "NEW",
         [("终于看到同伴刚才互相说了什么", "o"), ("看见以前没听清的简短演出", "a")]),
    ]),
    ("一路看完的心情", "苏菲、朋友和实际后日谈形成不同回顾。", [
        ("还记得雪莉亚家那次带沙漏的对话吗？你更喜欢什么？", "LHANT NEW",
         [("听她把心里想的说出来", "o"), ("刚好在主线之外发现一段新东西", "w")]),
        ("如果你读过半年后的苏菲，你更想回顾什么？", "STORE QA",
         [("她开始自己琢磨的问题", "r"), ("大家怎么再次一起管这件事", "o")]),
        ("最后想到艾斯贝尔小时候的誓言，你更想起哪一面？", "STORE QA",
         [("那时和理查、苏菲刚认识的画面", "a"), ("后来大家怎样理解同一个承诺", "s")]),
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
            'interpretation_boundary': "标准重制本体。童年篇、青年篇及随本体的「迈向未来的系谱篇」均有独立依据，晚期题另有常规替代。优先重制功能和原版保留的称号、同化、元素壶与旅店委托。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.tales-of-graces-f-remastered", "美德传奇f Remastered", ["steam-2530980"],
    "TOSE CO., LTD. 开发、万代南梦宫发行的《美德传奇f Remastered》，Steam 商店 2025-01-16，官方 PC 2025-01-17，Windows 公版 20566712（2025-11-19）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("初轮 GRADE 不包括角色等级继承等周回项目，购买效果按允许的设置项开关。",
           "新加的目的地感叹号与沙漏限时支线分开。屏幕色觉调整是部分迷宫谜题的标记更易区分，不虚构新增关卡。",
           "不使用付费豪华及已取消的原版在线排行。",),
)]
