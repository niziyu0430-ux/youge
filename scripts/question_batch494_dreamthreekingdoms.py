"""梦幻三国志 Steam 5208810 Windows 专属题。"""

from question_authoring import SIGNALS, pack, source


def _source(key, name, url, note):
    return {
        **source("DREAMTHREEKINGDOMS494_" + key, name, url, 'official_product', note,
                 "YOU SHUAI《梦幻三国志》（Fantasia Sango），Steam 5208810 官方简中和 Windows 单人正式本体，2026 年 10 月 1 日发行。以 Steam 5208810 为唯一范围。试玩 5215110、Playtest 5215300 及宇峻奥汀的《幻想三国志》不计入；问单人牌组和游戏内选项。"),
        'checked_at': '2026-12-01',
    }


SOURCES = [
    _source("store", "YOU SHUAI Steam 正式购买页",
            "https://store.steampowered.com/app/5208810/Fantasia_Sango/?l=schinese",
            "正式购买、Windows、六十余英雄、剧情九章及旧的回忆、通关后无尽、名望与货架、羁绊、即时预览和切语言。"),
    _source("package", "Steam 正式 App 数据",
            "https://store.steampowered.com/api/appdetails?appids=5208810&l=schinese",
            "本体 App 5208810 已发行，购买包 1802172，试用 App 5215110 独立。"),
    _source("title", "YOU SHUAI 实机截图：初始菜单",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/b4ee429d625c9b16285bd5a57b6689a0320723ed/ss_b4ee429d625c9b16285bd5a57b6689a0320723ed.1920x1080.jpg?t=1793019469",
            "花树、远山、山河逐梦和天命对弈两个标签。"),
    _source("preview", "YOU SHUAI 实机截图：山河逐梦",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/34552e6509bc5d6a00744d0f96c2750ba1b10d10/ss_34552e6509bc5d6a00744d0f96c2750ba1b10d10.1920x1080.jpg?t=1793019469",
            "山河逐梦牌桌、点数与势力整理键、王师列阵、加算、乘算、总伤害、独立战斗信息和牌库。"),
    _source("library", "YOU SHUAI 实机截图：牌库",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/29a9cb55c6e09d4a0290a4f220c5ef241fdeb1b1/ss_29a9cb55c6e09d4a0290a4f220c5ef241fdeb1b1.1920x1080.jpg?t=1793019469",
            "吴国英雄牌面、周瑜详情和小传，旁边孙策、孙权、陆逊等卡。"),
    _source("reward", "YOU SHUAI 实机截图：战法三选一",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/a3abbba65c4b915800accdde8c29bf5637e53e57/ss_a3abbba65c4b915800accdde8c29bf5637e53e57.1920x1080.jpg?t=1793019469",
            "画面三选一、确认领悟、初演法诀对首次出牌、连诀进阶对之后出牌、已有战法升星。"),
    _source("shop", "YOU SHUAI 实机截图：普通商店",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/d5336c22c8be09aaf831773f46d1bd798854fbdc/ss_d5336c22c8be09aaf831773f46d1bd798854fbdc.1920x1080.jpg?t=1793019469",
            "普通商店有刷新与离开、物品栏，实例中的三才战策、蜀国令旗、战舞士气。"),
    _source("ready", "YOU SHUAI 实机截图：整军备战",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/86e3733c9bb84e104015d7104b8ddbf1ae422aa0/ss_86e3733c9bb84e104015d7104b8ddbf1ae422aa0.1920x1080.jpg?t=1793019469",
            "左边已选和其他英雄，高亮与提示，召唤、点数、势力、装备附魔栏和出征/规则。"),
    _source("duel", "YOU SHUAI 实机截图：沙场决胜",
            "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5208810/d21d591df03a273349a64fb85d9d392d0ded59a1/ss_d21d591df03a273349a64fb85d9d392d0ded59a1.1920x1080.jpg?t=1793019469",
            "天命对弈截图组的沙场决胜，点牌和连线、数值、战斗信息、规则、点数、势力、弃牌和出牌按钮。"),
    _source("clip", "YOU SHUAI Steam 官方实机视频",
            "https://video.akamai.steamstatic.com/store_trailers/5208810/397876655/9fdec1aaa49840db50e27a4bd3b117d036803233/1790246014/hls_264_master.m3u8?t=1790464871",
            "山河逐梦回合预览、选卡高亮、刷新货架、牌库详情和对张梁后的战法选择。"),
]


def _slot(number, purpose, rows):
    variants = []
    for index, (scene, text, refs, choices) in enumerate(rows):
        turn = (number + index - 1) % len(choices)
        options = choices[turn:] + choices[:turn]
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': scene, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ["DREAMTHREEKINGDOMS494_" + key for key in refs.split()], 'modes': [],
            'options': [{'id': chr(65 + pos), 'label': name, 'signal': SIGNALS[signal]}
                        for pos, (name, signal) in enumerate(options)],
            'design_purpose': purpose,
            'interpretation_boundary': "以 Steam 5208810 为唯一范围。试玩 5215110、Playtest 5215300 及宇峻奥汀的《幻想三国志》不计入；问单人牌组和游戏内选项。",
        })
    return {'number': number, 'scene': rows[0][0], 'variants': variants}


PACKS = [pack(
    "dreamthreekingdoms494", "梦幻三国志", ["steam-5208810"],
    "YOU SHUAI《梦幻三国志》（Fantasia Sango），Steam 5208810 官方简中和 Windows 单人正式本体，2026 年 10 月 1 日发行。",
    [
        _slot(1, "决定这次要开的单人玩法或进度", [
            ("mountains-or-duel",
             "花树主菜单两边都能进，你选山河逐梦还是天命对弈？", "title store",
             [("山河逐梦，想继续闯章", "q"), ("天命对弈，想换个规则试试", "i")]),
            ("old-record",
             "旧的回忆还能打开，你会继续这套牌还是重选主公？", "store",
             [("拿熟悉的构筑继续挑战", "b"), ("换一位主公，看看开局会怎样", "w")]),
            ("endless-stage",
             "通关解锁无尽后，你会马上试，还是回剧情换套牌？", "store package",
             [("进无尽，看看能撑到哪一关", "k"), ("回剧情，换一套开局继续试", "i")]),
        ]),
        _slot(2, "先在牌库认人物或继续当前出牌", [
            ("zhouyu-library",
             "点开周瑜的牌，你会先读小传还是找吴国同伴？", "library",
             [("读周瑜小传，先认清他是谁", "s"), ("看看旁边还有哪些吴国角色", "b")]),
            ("lushu-or-sunce",
             "牌库里鲁肃和孙策都在，你想先翻哪张？", "library",
             [("鲁肃，看看这游戏怎么画他", "a"), ("孙策，我总想先认熟悉的英雄", "r")]),
            ("browse-hand-deck",
             "手上没出到想用的英雄，你会先翻牌库吗？", "clip preview",
             [("翻一下牌库，看看有哪些人还在", "y"), ("先用眼前这手，看看能拼出什么", "i")]),
        ]),
        _slot(3, "在出牌界面决定先处理哪种信息", [
            ("points-or-faction",
             "手里蜀吴牌混着，你先按点数整理还是按势力？", "preview ready",
             [("按点数，把大小排清楚", "y"), ("按势力，先看看哪边容易组成一组", "b")]),
            ("preview-breakdown",
             "山河逐梦的预览有总数和倍率，你先看哪个？", "preview store",
             [("总数，先判断现在出牌的效果", "f"), ("倍率，弄清哪些牌给了加成", "y")]),
            ("duel-linked-lines",
             "沙场决胜的线把点牌连起来了，你会先看线还是看面板？", "duel",
             [("沿着线找它们连到了哪里", "p"), ("看面板，直接确认数值怎么变", "y")]),
        ]),
        _slot(4, "挑商店里现在真正想要的投入", [
            ("refresh-or-leave",
             "普通商店没见到想要的，你花金币刷新还是离开？", "shop",
             [("刷新一次，看看还能遇到什么", "i"), ("先离开，把金币留给后面", "b")]),
            ("store-real-items",
             "三才战策和蜀国令旗都在货架上，你先看哪个？", "shop store",
             [("先看能不能把现有战法接起来", "b"), ("先看蜀国令旗，想试一套势力牌", "i")]),
            ("fame-store",
             "名望起来后货架多了，你先看道具还是找新英雄？", "store",
             [("先看能补当前组合的道具", "b"), ("去找还没带上过的英雄", "c")]),
        ]),
        _slot(5, "在一局中的真实奖励和反馈之间行动", [
            ("reward-first-later",
             "初演法诀和连诀进阶同场出现，你想领悟哪个？", "reward",
             [("初演法诀，想先做强首轮出牌", "f"), ("连诀进阶，想把后续连起来", "b")]),
            ("same-strategy-star",
             "三选一能升已有战法，也有新战法，你选什么？", "reward",
             [("升已有战法，沿这套继续玩", "b"), ("领悟新战法，看看和现有牌怎么搭", "i")]),
            ("zhangliang-result",
             "过了张梁，你先看结算消息还是选下一项战法？", "clip reward",
             [("先看这关都拿到了哪些奖励", "g"), ("先选接着会用到的战法", "b")]),
        ]),
        _slot(6, "用组牌、整理和规则入口处理初次上手", [
            ("prep-before-out",
             "整军备战排好了，你会直接出征还是点规则核一下？", "ready",
             [("直接出征，实际打一手看看", "t"), ("打开规则，再确认牌怎么配", "y")]),
            ("summon-next",
             "整军备战还能召唤，你会再看一张还是先出征？", "ready",
             [("再用一次召唤，看看有没有新搭配", "i"), ("先出征，用选好的那组试一关", "q")]),
            ("duel-sort-or-rule",
             "进沙场决胜还看不懂点牌，你先看规则还是先整理手牌？", "duel",
             [("点规则，把这几块数字认清楚", "y"), ("先按势力理好手里的英雄", "b")]),
        ]),
        _slot(7, "把触发和组合的深度留给自己决定", [
            ("hidden-link-or-reliable",
             "面前有熟牌和可能触发新羁绊的一组，你试哪套？", "store preview",
             [("试新羁绊，看游戏会亮什么效果", "i"), ("用熟牌，让这关先照计划收尾", "q")]),
            ("weapon-or-new-hero",
             "店里能强化现有羁绊，也能买新英雄，你想先做哪个？", "store shop",
             [("先补当前队的羁绊", "b"), ("加一位这套牌还没带过的人", "c")]),
            ("played-or-next",
             "山河逐梦出了王师列阵，你更想先做什么？", "preview clip",
             [("回看这次是什么牌让加成亮了", "y"), ("接着出下一手，看看这一套能跑多远", "q")]),
        ]),
        _slot(8, "按自己的目标安排一个游戏时段", [
            ("story-after-chapter",
             "剧情过完一章，你会换主公重开，还是继续往下闯？", "store",
             [("换主公，想试试开局构筑的差别", "i"), ("继续闯，看剩下章节怎样变化", "q")]),
            ("language-switch",
             "设置能切中文和英文，你会在哪种界面里看牌？", "store clip",
             [("保持中文，先把已有的战法读熟", "y"), ("换到英文，看看熟牌在那边怎么命名", "w")]),
            ("rank-or-break",
             "无尽打了一趟，你会看榜还是回旧的回忆？", "store",
             [("看 Steam 榜，看看这次到了哪儿", "k"), ("回熟悉的剧情牌组再玩一会儿", "h")]),
        ]),
        _slot(9, "回想牌面人物、场景与实际效果", [
            ("zhouyu-memory",
             "想起吴国牌库，你先记得周瑜的样子还是搭配？", "library store",
             [("白衣和吴旗的那张立绘", "a"), ("后来围着吴国牌凑出的组合", "b")]),
            ("other-side-memory",
             "想起标题画面，你更记得花树，还是右边天命对弈？", "title",
             [("花树下的光和远处山峰", "a"), ("看到另一个入口时想点进去试", "w")]),
            ("ordinary-yellow-memory",
             "想起山河逐梦的「普通黄巾」，你留意的是哪一块？", "preview clip",
             [("画面中央站着的对手", "a"), ("选牌以后左侧数值立刻变化", "f")]),
        ]),
        _slot(10, "回顾奖励和构筑什么时候最有意思", [
            ("reward-memory",
             "回想战法选到已有的一张，你喜欢它带来什么？", "reward",
             [("看熟悉的战法升了一星", "g"), ("试试升星后的战法和别的牌怎样接", "b")]),
            ("store-memory",
             "想到过关后的商店，你最记得哪一步？", "shop clip",
             [("第一次刷出想找的物品", "c"), ("当时得想清楚留钱还是现在花", "b")]),
            ("enchant-memory",
             "玩到带附魔的英雄时，你更喜欢看哪类变化？", "ready store",
             [("同一英雄有了另一种搭法", "i"), ("这次效果把原先的构筑接顺了", "b")]),
        ]),
        _slot(11, "回想左侧预览和其他显示怎样影响理解", [
            ("same-faction-memory",
             "回想一排吴国牌亮起来，你最记得什么？", "preview library",
             [("常带的吴国人物终于能一起出场", "r"), ("亮起来后总数和倍率突然变了", "f")]),
            ("color-memory",
             "选牌时势力颜色一齐亮起，你最常靠什么记住一手？", "preview ready",
             [("牌的边框颜色，一眼就认得", "a"), ("同一组带来哪些能读懂的效果", "y")]),
            ("domino-memory",
             "想起沙场决胜，你先想到交叉的线还是倍率面板？", "duel",
             [("点牌之间连起来的彩线", "p"), ("结果面板里一串数怎样合在一起", "y")]),
        ]),
        _slot(12, "回想后续愿意重开的原因", [
            ("nine-chapters-memory",
             "回想第一次把剧情打完，你最满意什么？", "store",
             [("九章终于连成一条走过的路", "q"), ("几次卡住以后，终于弄懂自己的构筑", "t")]),
            ("old-save-memory",
             "旧的回忆最让你想回去哪一局？", "store",
             [("有一个特别喜欢的主公开局", "r"), ("有一套还没发挥完的牌组", "b")]),
            ("endless-memory",
             "回想第一次进无尽，你更在意名次还是试过的组合？", "store",
             [("Steam 排名能看出走了多远", "k"), ("一套原先没想到能磨下去的牌", "b")]),
        ]),
    ],
    SOURCES,
)]
