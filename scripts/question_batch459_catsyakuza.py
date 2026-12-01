"""Dedicated scenes for kan.kikuchi's native Windows Cats Yakuza.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CATSYAKUZA_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 开发者发布的简中本体说明",
           "https://store.steampowered.com/app/2083670/Cats_Yakuza__Online_card_game/?l=schinese",
           "原生 Windows、已发布的顽皮模式和黑手党模式、多个场地交替出牌、三张成组、特殊卡、表情、好友局与排名",
           "只按商店和实机佐证曾提供的功能"),
    source("HOME", "kan.kikuchi 官方作品目录",
           "https://www.kan-kikuchi-vr-game.com/#:~:text=%E7%8C%AB%E3%83%A4%E3%82%AF%E3%82%B6%E3%81%AE%E4%BB%81%E7%BE%A9%E3%81%AB%E3%82%83%E3%81%8D%E6%88%A6%E3%81%84",
           "确切日文名称、Steam 客户端、发行时间和真实猫图风格",
           "作者公开发行的跨平台作品。题用 Steam 客户端"),
    source("TABLE", "实玩整理与棋面演示",
           "https://ninkyokamo.com/game/neko_yakuza/",
           "简模式五个场地，标准模式九个、六色牌和特别牌说明，出一张后补牌、亮起与结算的判定前提",
           "以本 App 官方多栏截图互证。只采用作者实机中可见的模式规则现象", "firsthand"),
    source("EMOTE", "kan.kikuchi 1.0.5/1.0.6 修订记录",
           "https://steamcommunity.com/app/2083670/announcements/",
           "游戏内和结算表情、表情静音、加入表情、调整界面。1.0.6 改善连通与结算按钮",
           "Steam 官方 API 同 App 有原文。无实时在线保证"),
    source("START", "比赛开场与玩家评分",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2083670/ss_4567924edfe5420742f33c8811f0f58855592eb7.1920x1080.jpg?t=1726577938",
           "绿色棋面、猫头像、星级或胜负记录、顶部状态和左下表情",
           "同 Steam Windows 本体的简中界面实机图。用同 App 公开游戏规则互证"),
    source("FIVE", "五栏对局实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2083670/ss_e6cfa21a52a47746ec58f977ddb7e1a228970f2c.1920x1080.jpg?t=1726577938",
           "手中七张不同猫卡、多栏的对照位置、黄色已标记栏，中间白色小判标志、左上放置状态与左侧问候表情",
           "同 Steam Windows 本体的简中界面实机图。用同 App 公开游戏规则互证"),
    source("NINE", "九栏与特殊卡实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2083670/ss_0724fd70ec3da438bf641db93e40cdb6db3e270c.1920x1080.jpg?t=1726577938",
           "场地九栏、顶部特殊限制和牌堆数目、右下特殊猫卡、左下猫咪表情",
           "同 Steam Windows 本体的简中界面实机图。用同 App 公开游戏规则互证"),
    source("WIN", "获胜结算与界面按钮",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2083670/ss_aae548e4dc43003796e44ac67b39c7dc3c280367.1920x1080.jpg?t=1726577938",
           "胜利画面、评分快照、结束重试结果、左下猫咪表情",
           "同 Steam Windows 本体的简中界面实机图。用同 App 公开游戏规则互证"),
    source("LOSS", "败局结果与界面按钮",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2083670/ss_b73b0badeb113d7c01dd87b5a83e4dfe35706b66.1920x1080.jpg?t=1726577938",
           "不同头像、已有评分变化、打败条件、结束重试结果及点点表情",
           "同 Steam Windows 本体的简中界面实机图。用同 App 公开游戏规则互证"),
]


GROUPS = [
    ("先玩哪个模式", "用已公开的两种模式挑下一回", [
        ("第一回和朋友开桌", "第一次玩好友局，你们能选顽皮或黑手党。你会选哪边？",
         [("先玩五栏的顽皮模式", "t"), ("直接试多栏和特殊卡都在的黑手党模式", "i")], "BASE"),
        ("刚熟顽皮模式", "顽皮模式的一局打顺了。想再开时你怎么选？",
         [("再来一局，把这五栏玩熟", "t"), ("换到黑手党模式看看多出来的东西", "w")], "TABLE"),
        ("开始前规则忘了", "下局准备开了，你忘了猫卡怎样组一栏。你先做什么？",
         [("打开游戏规则，看一遍三张牌的搭法", "p"), ("先开熟悉的模式，边打边想起来", "t")], "BASE"),
    ]),
    ("这张牌放在哪边", "摆放一个虚构猫卡时决定如何分配注意力", [
        ("手上有张两边都能接的牌", "轮到你放一张。同一张猫卡，空栏和已开一栏都能摆。你放哪里？",
         [("继续凑已经开始的那一栏", "q"), ("先在空栏留一种新的搭法", "b")], "FIVE"),
        ("一栏快满", "你的一栏已有两张。手里的猫牌既可补第三张，也能放旁边。你会？",
         [("先把这栏的三张凑完", "q"), ("在另一栏试着开一个新组合", "i")], "TABLE"),
        ("对手新开的一栏", "对方在一个空栏放了第一张。轮到你，你先接这栏吗？",
         [("在这里回一张，让双方都开了头", "o"), ("先接自己早先开始的那栏", "y")], "BASE"),
    ]),
    ("牌面怎么整理", "只用本体的颜色、数字与三张面板布局", [
        ("同色也同数", "手里一张猫卡能接上同色，也能接上同数字。你先凑哪一栏？",
         [("先把颜色统一的那栏补齐", "a"), ("先把同数字的那栏补齐", "b")], "TABLE"),
        ("手牌来了新花色", "补进一张颜色不一样的猫卡，这会儿你想怎么用？",
         [("在还没定型的白栏试一套", "i"), ("接进早先已经摆过的那组", "y")], "FIVE"),
        ("九栏里有几个没看完", "九栏一铺开，有两组差一张。你会先确认什么？",
         [("看看手里哪些牌能接上这两栏", "management_status_review"), ("判断哪栏的搭法还可调整", "b")], "NINE"),
    ]),
    ("怎么读桌面", "在场地状态、观察牌面或继续一局间取舍", [
        ("中间刚亮黄一栏", "桌面有个栏刚标成黄色。你下一眼看哪儿？",
         [("看这栏两边刚组成了什么", "p"), ("看还没结算的场地上放了什么", "navigation_information_review")], "FIVE"),
        ("对面也凑了三张", "有一栏两边都摆了三张。你接下来先确认什么？",
         [("看看两边各是哪种牌型", "p"), ("看看还有哪一栏没开始摆", "navigation_information_review")], "TABLE"),
        ("小判附近的一片空", "一边的几个小判栏已有牌，中间仍有空栏。你这一轮先看哪边？",
         [("把还没动过的空栏看清楚", "w"), ("先认清已经摆过的那些组", "management_status_review")], "FIVE"),
    ]),
    ("普通与特殊牌", "给已经看到特殊牌者留用法，基础轮也能作答", [
        ("特殊卡没读过", "黑手党模式摸到一张第一次见的特殊猫卡。你先怎么做？",
         [("点开读它的效果再决定", "p"), ("先放一张自己熟悉的普通猫卡", "t")], "TABLE"),
        ("侦探猫卡在手里", "抽到侦探猫卡，顶部还显示能用特殊牌。你这回会？",
         [("用一次，体验侦探牌的游戏效果", "i"), ("先留着，这回照常放猫牌", "management_status_review")], "NINE"),
        ("普通猫卡该下哪", "这轮手里只有普通猫卡，两栏都还没凑齐。你会？",
         [("接着补先开始的那栏", "y"), ("换栏试一次不同的配法", "i")], "BASE"),
    ]),
    ("表情交流", "以实际猫贴纸在三种时机做选择", [
        ("刚开局的猫咪表情", "对手开局发了猫咪打招呼。轮到你时会？",
         [("回一个猫表情", "o"), ("先把手上的一张牌放好", "q")], "FIVE"),
        ("牌桌上一直跳表情", "大家来回发表情时，你眼睛有点顾不过来。你会？",
         [("调成静音，专心看牌面", "management_status_review"), ("继续开着，保留对局的热闹", "o")], "EMOTE"),
        ("结算还有猫能发", "结算时左下表情还在。你通常怎么收尾？",
         [("发个猫咪谢谢，再去看结果", "o"), ("直接点结果，看看这局哪里不同", "f")], "WIN"),
    ]),
    ("上栏的信息量", "在状态、比分和场内标记间取舍", [
        ("开场评分一闪", "开局弹出两只猫的头像和各自的评分。你先留意哪个？",
         [("看我这场对上的是谁", "o"), ("看会上下变化的比赛评分", "k")], "START"),
        ("手边的下一次补牌", "打完一张系统又补了一张。你先注意哪边？",
         [("先认出刚补到的那只猫", "c"), ("先看自己哪一栏还在等一张", "management_status_review")], "TABLE"),
        ("九栏上方有两项", "黑手党模式顶部同时有牌堆和特殊限制。你会经常瞄哪边？",
         [("看牌堆还有多少张", "management_status_review"), ("看特殊牌这时还能不能用", "b")], "NINE"),
    ]),
    ("结算怎么点", "按游戏可见按钮便捷决定一局之后的行动", [
        ("赢了出现三个按钮", "结算有「结束」「重试」「结果」。你先点哪个？",
         [("点结果，看看这局怎么赢下来的", "f"), ("点重试，趁手热再玩一次", "t")], "WIN"),
        ("落败的结果页", "输了一局，评分已经变了。你现在想去哪儿？",
         [("把结果留在眼前，看变化多少", "game_recording"), ("先结束，按自己的节奏休息", "pace_flexible")], "LOSS"),
        ("好友的再来一次", "好友对局结束后，重新来和退出都可以。你会？",
         [("想和这位朋友接着玩", "o"), ("先回去，下次换个模式再约", "i")], "BASE"),
    ]),
    ("猫牌的样子", "回想猫的照片、表情和头像的差异", [
        ("记住一只猫", "玩过一局后，你容易先记住猫牌的什么？",
         [("那只瞪眼或歪头的猫照片", "a"), ("那只猫在我凑出的哪种牌组里", "b")], "FIVE"),
        ("那个会招手的贴纸", "回忆桌上弹出的招呼猫表情，哪点更让你笑出来？",
         [("猫咪自己的动作和表情", "a"), ("对手刚好在那个时候打招呼", "o")], "FIVE"),
        ("开场两张头像", "回想开场弹出的两只猫头像，哪一点你更有印象？",
         [("我一眼就认出的那张猫脸", "a"), ("这次碰上之前没和我玩过的人", "o")], "START"),
    ]),
    ("记起那种玩法", "回味实际的节奏、组合或模式", [
        ("五栏刚刚开始习惯", "回想懂得五栏怎么玩以后，什么最让你愿意接着玩？",
         [("一张张交替放牌的节奏", "t"), ("从三张猫卡里发现一种能凑的搭法", "p")], "TABLE"),
        ("第一次摆九栏", "第一次碰到九栏，你最享受哪一部分？",
         [("好多栏一起开，我还能安排得过来", "y"), ("多了特殊猫卡，能试出没想过的组合", "i")], "NINE"),
        ("一栏突然亮起来", "看到某个栏先亮起来，你最在意什么？",
         [("想明白这个小判为什么这时能拿到", "p"), ("看到我刚摆的三张有了结果", "f")], "TABLE"),
    ]),
    ("和对手过的一轮", "回顾对手反馈和自己选择", [
        ("两人一来一回", "想起对手出一张、再轮到你的感觉，什么更喜欢？",
         [("对手的下一张总会让我想一下", "p"), ("我们很快能你一轮我一轮接下去", "o")], "BASE"),
        ("赢或输之后还想看", "在结算里看到评分变化，你最想留下什么？",
         [("这局会在评分上留下怎样的记录", "k"), ("看到这一局自己的几组牌是怎么成的", "f")], "WIN"),
        ("输的时候发个猫", "想起输掉以后对手发的猫咪表情，什么比较记得住？",
         [("对方用小猫把这一局收了尾", "o"), ("输局的猫贴纸还挺好看", "a")], "LOSS"),
    ]),
    ("为什么再开一场", "回顾已玩的模式、好友和收藏式观察", [
        ("下一局再试熟规则", "打过几盘顽皮模式后，哪点会让你再回来？",
         [("想把几个不顺手的牌型练懂", "t"), ("想跟朋友轻松打几轮牌", "o")], "BASE"),
        ("熟悉的猫和新颜色", "见过黑手党模式的几种新颜色后，你想再遇到什么？",
         [("想看没怎么见过的猫牌照片", "c"), ("想配一种之前没接出来的组合", "b")], "NINE"),
        ("记住结果页", "看完一局结果后，下一次你更期待什么？",
         [("看到比赛记录慢慢变成另一条走势", "game_recording"), ("遇上肯和我互发表情的对手", "o")], "WIN"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CATSYAKUZAS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CATSYAKUZA_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="面向曾体验 PC 版的玩家。聚焦猫卡、棋面、模式、表情和结算。双人模式曾公开，当前每区匹配及服务连通情况未实测。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="catsyakuzasteam", title="猫咪的黑手党 - 联机对战卡牌游戏", game_ids=["steam-2083670"],
    scope="kan.kikuchi 发布的原生 Steam Windows 版《猫咪的黑手党》，Steam 标注 2022-07-29，设有官方简中。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "英文 Cats Yakuza - Online card game，日文 猫ヤクザの仁義にゃき戦い。开发者官网日期为日本时区 2022-07-30。",
        "只用虚构猫咪桌游的牌面与得分，不采用真实牌局、现金、赔率、犯罪或非法活动。",
    ],
    modes=[dict(id='default', label="猫咪的黑手党 - 联机对战卡牌游戏 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
