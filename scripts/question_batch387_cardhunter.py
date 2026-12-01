"""Card Hunter Steam native client, equipment decks, tabletop rules, and board editor.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CRDHNT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam 简中商店｜Card Hunter",
           "https://store.steampowered.com/app/293260/?l=schinese",
           "精确身份、Windows、可选合作、编辑器、简中评测情况和本体英文界面。",
           "单人栏不等于离线；不取附加购买内容。"),
    source("basic", "Blue Manchu 官方｜How to play Card Hunter",
           "https://www.cardhunter.com/how-to-play-card-hunter/",
           "Melvin 的规则教学，虚构牌面、默认移动牌、过牌、弃至两张、棋盘和胜利星、卡牌由装备组成。",
           "以原生与浏览器当年共通规则为准。"),
    source("client", "Blue Manchu 官方｜Card Hunter is Coming to Steam",
           "https://www.cardhunter.com/2015/07/card-hunter-is-coming-to-steam/",
           "PC 原生客户端和同账户，单人与可选双人或三人合玩。",
           "早期浏览器服务与今天分开，不假定当前网页版仍支持。"),
    source("handoff", "Blue Manchu 官方｜Passing the Baton",
           "https://forums.cardhunter.com/threads/passing-the-baton.12260/",
           "开发及 2020 年版权维护团队移交，也确认 Gary、Karen 和 Melvin 都是游戏角色。",
           "不把开发史写成可玩情节。"),
    source("coop", "Blue Manchu 官方｜Ganging up on Gary – Cooperative Card Hunter",
           "https://www.cardhunter.com/2015/07/ganging-up-on-gary-cooperative-card-hunter/",
           "单人和合作都能玩战役，合作每人一角色，回合先手轮换，保留独立的队伍，城堡或 Modify Party 可选已有角色。",
           "只取已玩过的合作可替换情境。"),
    source("edition", "Blue Manchu 官方｜Mauve Manticore 5 更新",
           "https://www.cardhunter.com/2014/12/card-hunter-release-2-72-mauve-manticore-balance-changes-and-more/",
           "Goblins in the Woods 后的游戏内社区刊物关卡、玩家制作的三套关卡和编辑器。",
           "仅用已发行历史内容。"),
    source("mag", "Blue Manchu 员工｜Mauve Manticore Submission Thread",
           "https://forums.cardhunter.com/threads/mauve-manticore-submission-thread.4544/",
           "该虚构杂志由 Gary 和 Melvin 所处世界读者阅读，收进实际玩家创建关卡，有棋盘边框与地形标记。",
           "只引用游戏创作方式，不要求二次发布或使用报酬。"),
    source("editor", "论坛直接实录｜Custom Scenario Editor Tutorial",
           "https://forums.cardhunter.com/threads/custom-scenario-editor-tutorial.2982/",
           "亲自使用编辑器所示创建棋盘、图层、格子、饰物、样式、预览和保存文件。",
           "只取商店确认仍属游戏的历史场景编辑功能，不涉及共享或外部程序。", "firsthand"),
    source("early", "论坛直接玩法核对｜Comprehensive Card Hunter FAQ and Glossary",
           "https://forums.cardhunter.com/threads/comprehensive-card-hunter-faq-and-glossary.6913/",
           "入门 Greenfang、初次战役的 Gary 旁白、普通任务和预设人物的社区关卡。",
           "仅用已玩过的一次性序幕和无额外购买的内容。", "firsthand"),
    source("cave", "Blue Manchu 官方｜Caverns of Chaos 介绍",
           "https://www.cardhunter.com/2015/10/coming-soon-caverns-of-chaos/",
           "完成等级 15 冒险的解锁条件和多层随机角色/棋盘，通关有可用自组队的 Return to Caverns of Chaos。",
           "由正式产品玩家 FAQ 佐证已交付，只问玩过的玩家，避开奖励几率。"),
]


GROUPS = [
    ("先往哪张桌子坐", "测听故事、看新区域或接既定任务", [
        ("Gary 推来一张新地图", "Gary 把新的冒险摆到桌上，你还有时间看一会儿。先干什么？",
         [("把他讲的设定听完再动棋子", "s"), ("先看看桌上有哪些格子，准备怎么走", "p")], "steam"),
        ("Greenfang 的入门局", "刚经历完 Greenfang 的开局教学。你接下来想试什么？",
         [("继续 Gary 的冒险，想知道桌边还有什么故事", "s"), ("按刚见过的规则配自己的第一支队伍", "b")], "early"),
        ("树林关过后", "刚打完 Goblins in the Woods，地图上开出了新的刊物关。你先去哪里？",
         [("先试 Mauve Manticore，想看别人做的桌游关", "i"), ("沿自己这支队继续跑 Gary 的主线", "q")], "edition"),
    ]),
    ("新装备就是新卡", "用装备、配牌和查看现有状态测取舍", [
        ("一件装备换来几张牌", "拿到一件新装备，它会给角色换上一组牌。你准备怎么决定？",
         [("先把它和原装备的卡面摆着比较", "management_status_review"), ("带上跑一场游戏关卡，看看新牌用起来顺不顺", "b")], "basic"),
        ("上桌前改小队", "从冒险入口点开改队，可以带城堡里另一人。你准备怎么配？",
         [("用原来的队，熟悉每个人的牌", "pace_flexible"), ("换一个角色，想试另一种手牌组合", "b")], "coop"),
        ("角色卡堆见底", "角色头像旁的牌堆数量快见底了。你会先看什么？",
         [("打开弃牌堆，回想刚才用过哪些牌", "game_recording"), ("照着这轮手上的牌继续玩", "pace_flexible")], "basic"),
    ]),
    ("这回合留下什么", "用保留牌、过牌和移动反馈区分想法", [
        ("回合末只留两张", "回合结束，手里四张牌只能留两张。你更想留下哪类？",
         [("留刚才好几次都用得上的牌", "f"), ("留还没试过、下轮想搭一搭的牌", "b")], "basic"),
        ("轮到自己可以过", "手里有牌能打，界面也能选过。你怎么取舍？",
         [("打已经想好的那张牌", "q"), ("先过，想看看对面怎么出牌", "p")], "basic"),
        ("每轮送的移动牌", "本轮又拿到角色自带的移动牌。棋盘前头还有空格，你选什么？",
         [("先挪小人，看看新格子能做什么", "w"), ("先用手上别的牌，移动留着一会儿再说", "pace_flexible")], "basic"),
    ]),
    ("棋盘出现新格子", "用可视地形、特殊规则和出牌说明选择", [
        ("见到发光的胜利格", "桌上出现发光的胜利格，这轮刚开始。你先看什么？",
         [("先数棋子和格子相隔几步", "p"), ("先看界面离目标还差几颗胜利星", "game_recording")], "basic"),
        ("一格始终没有高亮", "选移动牌后，棋子前有一格没亮。你会怎么做？",
         [("看清是深水还是有东西挡着", "p"), ("选另一个已经亮的格子，先把这轮打完", "q")], "basic"),
        ("带倒数的附着牌", "棋子身上有张附着牌，回合数正在往下减。你先关心什么？",
         [("看还会持续几轮，再定手上这一步", "y"), ("看它这一轮有没有触发新的效果", "f")], "basic"),
    ]),
    ("另外一种冒险摆好了", "用主战役、固定小队、可选随机模块作取舍", [
        ("刊物给了预设小队", "打开 Mauve Manticore，棋子和牌已经配好了。你先做什么？",
         [("翻翻不熟悉的牌，再开第一回合", "p"), ("先玩一回合，想看这一组角色的手感", "t")], "early"),
        ("可去混沌洞穴", "跑过等级 15 的冒险，地图上看见 Gary 新开的混沌洞穴。你会先做什么？",
         [("进去看看会遇到哪些不同的棋盘", "w"), ("先用自己练起来的队接原来的战役", "g")], "cave"),
        ("重返混沌洞穴", "解锁重返混沌洞穴后，这回能用自组队。你会带哪支？",
         [("自己一直在养的熟队", "g"), ("带一组还没放在一起用过的棋子", "b")], "cave"),
    ]),
    ("亲自摆一张桌子", "用不同编辑任务测审美、游玩、复盘", [
        ("编辑器的第一张棋盘", "你打开棋盘编辑器，空桌上还什么都没有。你先摆什么？",
         [("从地板图块开始，想清楚这个地方长什么样", "a"), ("先摆格子轮廓，看看场地够不够走", "creative_edit_trial")], "editor"),
        ("桌边装饰和格线", "自制棋盘的格子已经摆好。下一步你最想做什么？",
         [("给桌边加几件道具，做出自己喜欢的样子", "a"), ("先开一局试试，看看格子识不识别", "f")], "editor"),
        ("自己做好的冒险", "第一份场景编辑完了。你会怎么收尾？",
         [("保存当前版本，留着下回接着改", "game_recording"), ("先试打一轮，想知道和脑中想的是否一样", "f")], "editor"),
    ]),
    ("今天是继续还是换口味", "测记录、机动习惯和合作选择", [
        ("准备第二次单人冒险", "一段冒险已经过了，还能挑下一张地图。你怎么选？",
         [("跑 Gary 刚提到的下一段", "s"), ("挑一张还未试过的棋盘，看看规则怎么变", "w")], "steam"),
        ("还有人没拿定角色", "曾经和朋友开过战役的话，大家还没决定角色，你会怎么选？",
         [("挑自己最熟的，留时间一起聊怎么开始", "o"), ("看朋友选了什么牌组，换个牌组搭一搭", "y")], "coop"),
        ("卡面的常用图标", "一张新卡带着你常见的图标。它第一次进手牌，你想做什么？",
         [("先读完整卡面，再和旧牌比", "management_status_review"), ("等能用时试一回，看看游戏反馈", "t")], "basic"),
    ]),
    ("桌上多了一种新情况", "测先理解规则或先尝试", [
        ("手里的特质牌", "抽到没见过的特质牌，游戏提示它得先打。你最先做什么？",
         [("先展开读效果，看看接下来会改变什么", "p"), ("先照规则打出，直接看棋盘上发生什么", "f")], "basic"),
        ("没看过的棋盘颜色", "刊物里的一个社区关用了和 Gary 完全不同的桌面。开局前你看哪里？",
         [("看图块和边角装饰是怎么搭的", "a"), ("看它和以前的棋盘有哪些规则不同", "p")], "mag"),
        ("合作轮到自己先打", "曾经合作时轮到你先选出牌或过牌。那一刻你更常做哪件事？",
         [("先和朋友说想法，听听他们手里有什么", "o"), ("先试自己想出的那张牌，看看这一轮会怎样", "t")], "coop"),
    ]),
    ("牌、棋子和桌游的笑点", "回顾造型、主持人的说话方式与玩法", [
        ("第一次见 Gary 主持", "回想早期 Gary 当主持的样子，哪点最容易想起来？",
         [("像有人亲自在桌边讲这场冒险", "s"), ("卡片和小人摆在他面前，像真上了桌", "a")], "steam"),
        ("Melvin 讲规则", "想起 Melvin 的规则说明，你更喜欢哪部分？",
         [("原来规则教程也能写成有人在跟你说话", "s"), ("能对照棋盘把回合规则一次弄明白", "p")], "basic"),
        ("像纸棋子的小队", "回想桌上的纸棋子，你最喜欢看哪一点？",
         [("人物剪影和桌面颜色配在一起", "a"), ("觉得自己真在指挥一小队熟悉的角色", "r")], "steam"),
    ]),
    ("组好一套自己的牌", "回顾装备生成、卡面和画面反馈", [
        ("第一次换装备后", "想起第一次换件装备就连带换了几张牌，哪个感觉更深？",
         [("像自己改了一整套打法", "b"), ("突然又有好几张没见过的牌可认", "c")], "basic"),
        ("看胜利星到点", "想起某局在胜利格拿到最后一颗星，你更喜欢哪一点？",
         [("弄明白那张棋盘是怎么计分的", "p"), ("棋盘明确给了我这轮完成的反馈", "f")], "basic"),
        ("整理过弃牌堆", "回想第一次回看弃牌堆，什么让你后来还想看？",
         [("能知道刚刚几步到底用了哪些牌", "game_recording"), ("发现牌组里有的牌进手比自己想的频繁", "management_status_review")], "basic"),
    ]),
    ("从官方桌换到社区桌", "回顾自创、共享成品与规则", [
        ("初见杂志关", "回想第一次玩 Mauve Manticore，你最容易想起什么？",
         [("别的玩家比我想的更会布置桌面", "a"), ("明明还是同一款游戏，挑战却出乎意料", "i")], "edition"),
        ("拿预配牌试路", "回想用刊物里的预配队通关，哪个地方更有趣？",
         [("突然得在同样的桌游里换一种想法", "p"), ("原来有这些牌和角色我还没自己用过", "w")], "early"),
        ("自做棋盘第一次跑", "如果给自己做过棋盘，最想马上再玩的是哪一点？",
         [("让之前想好的地图真的能跑起来了", "i"), ("试完就能知道哪里要重摆", "f")], "editor"),
    ]),
    ("还有哪一局想再开", "比较熟悉规则、多人回忆与新鲜感", [
        ("Caverns of Chaos 的下一间", "走过混沌洞穴以后，什么最容易让你再开一局？",
         [("下一间的棋盘和人物没见过", "w"), ("想看自己能不能把更多关连着过去", "k")], "cave"),
        ("合玩时轮到朋友", "回想曾经和朋友一起跑 Gary 的局，最记得什么？",
         [("每人一个小人，大家互相等着说完", "o"), ("选了平时不会用的人，学了新的一套牌", "t")], "coop"),
        ("再开一张桌面", "哪种场景最让你想回 Card Hunter？",
         [("找件不同装备，用另一套牌再打一张熟图", "b"), ("把 Gary 刚摆上的冒险接着看完", "s")], "steam"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CRDHNTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CRDHNT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="单人战役也依赖游戏服务器，题面只问已经玩过或确实看到的场景，不承诺服务、匹配时效，也不含网页 Flash、现实牌局的投注、付费或掉率。纸棋盘上的回合、卡面和编辑选择完全限于游戏。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="cardhuntersteam", title="Card Hunter（卡牌桌游）", game_ids=["steam-293260"],
    scope="Blue Manchu 创建的 Card Hunter，Steam Windows 客户端 2015 年 7 月 13 日发行，官方 2020 年移交 The Knights of Unity。取原生 Steam 本体服务器里的单人冒险、牌组和可选历史合作。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简中商品页仍叫 Card Hunter，且标注游戏未提供简中。核验时同页显示 242 篇简中评测，超过展示所需 50 篇。中文括注是玩法说明。",
        "保留 Gary、Melvin、Mauve Manticore 和 Caverns of Chaos 等原英文界面名称，必要时附中文说明。",
        "不把新手 Greenfang 引导设成可反复重开，编辑模式和联机均以玩家已解锁或体验为条件。",
    ],
    modes=[dict(id='default', label="Card Hunter（卡牌桌游） · Steam Windows 原生客户端", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
