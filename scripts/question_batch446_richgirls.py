"""大富翁少女 Steam Windows 正式本体棋盘逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'RICHGIRLS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "Twilight Sonata Studio Steam 本体",
           "https://store.steampowered.com/app/1802860/Rich_Girls/?l=schinese",
           "2022 年简中 Windows 正式单人版；与电脑棋手对局，八关、骰子、卡牌、造楼和十余首原创音乐；不同棋盘场景和章节人物。",
           "Steam App 1802860 本体"),
    source("STAGES", "发行商简中关卡菜单实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1802860/ss_f8036ee0415bcc26fe857de886e6b18830ea8030.1920x1080.jpg?t=1792186291",
           "第一关方然、第二关紫荆，第三关在右；后续页箭头、商店入口、开始游戏。",
           "正式本体截图，题面以已能选择的章节为条件"),
    source("INFLUENCE", "发行商简中影响力局实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1802860/ss_393cb509613d50988c4601275ac476de0264cab7.1920x1080.jpg?t=1792186291",
           "双方影响力、头像、棋面小红楼和彩格、手牌关系网/充足的现金/保护政策、左下保护伞与骰子图标。",
           "正式本体棋盘实机图"),
    source("GOLD", "发行商简中金币局实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1802860/ss_ce32e22a6fe0940eb177511b02699e857a213d69.1920x1080.jpg?t=1792186291",
           "金币图标、剩余回合、踩着云登场的财神、矮屋和小楼，外侧绿色树篱。",
           "正式本体棋盘实机图"),
    source("FREEZE", "发行商简中冻结时间事件实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1802860/ss_2ec2345456a924db7961631356fc99db72e34923.1920x1080.jpg?t=1792186291",
           "同一金币局棋盘上的冻结时间事件卡、闹钟画、剩余回合与头像下的金币读数。",
           "正式本体截图，不假定冻结时间由玩家主动触发"),
    source("SHOP", "发行商简中道具商店实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1802860/ss_a70e71ba7309d827567d222cfbf29ef1f1a313a1.1920x1080.jpg?t=1792186291",
           "道具商店可见保护伞、秘书、遥控骰子等；按钮及返回的实际位置。",
           "只用屏上已有道具，不引用其交易成本"),
    source("PATCH", "Twilight Sonata Studio 正式 Steam 公告原文",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1802860&count=25&maxlength=0&feeds=steam_community_announcements",
           "gid 4224939931834271776 列同色关系网建造、建房配音、电脑主动技能、金币局冻结时间、教学说明、角色静音。另见商店销售预告 1836506165568190。",
           "首发后同 App 更新，以及停售预告边界"),
]


GROUPS = [
    ("chapter", "从可用章节和道具页决定怎么开局", [
        ("fangran", "关卡页第一次亮出方然。你会先做什么？",
         [("直接开始，和她走一盘", "q"), ("先逛左上角商店，认认几个道具", "p")], "STAGES"),
        ("chaptersecond", "方然和紫荆两关都能选时，你想先玩哪边？",
         [("回方然那关，把还不熟的牌练一下", "t"), ("点紫荆那关，试试新的对手", "w")], "STAGES"),
        ("tutorialstart", "第一次过游戏教学，你会怎么接下去？",
         [("看清出牌再走到正式棋面", "p"), ("大概看懂了，先打一盘摸索", "i")], "PATCH"),
    ]),
    ("hand", "从手中的已证实卡牌选择下一步", [
        ("protectcard", "手里有「保护政策」。影响力已经掉了一些，你会现在用吗？",
         [("这一轮先用，看看保护怎么显示", "f"), ("暂时留着，先照常走这一轮", "b")], "INFLUENCE"),
        ("relationcash", "手里既有「关系网」，也有「充足的现金」。你先看哪张？",
         [("看关系网，想怎么接着盖楼", "y"), ("看充足的现金，了解它在棋盘上做什么", "p")], "INFLUENCE"),
        ("yellowcard", "有一张黄卡和棋面地块颜色相近。你先做哪步？",
         [("对着彩格读牌，看看能用在哪", "p"), ("先看棋子落在哪儿，再回来选牌", "w")], "PATCH"),
    ]),
    ("stock", "在游戏道具栏里选目标或整理", [
        ("umbrelladie", "道具页有保护伞和遥控骰子。你先重点看哪个？",
         [("看保护伞，想弄清它什么时候能用", "p"), ("看遥控骰子，好奇它会怎么改变走格", "i")], "SHOP"),
        ("numberedicons", "左下的伞和骰子旁都有数字。轮到你时怎么做？",
         [("先认清各剩几次，再做决定", "management_status_review"), ("先按普通回合走，等用到再看数字", "pace_flexible")], "INFLUENCE"),
        ("shopsecretary", "关卡选择页左上有商店。已经看过保护伞，这次要不要再进？",
         [("进去看看秘书图标还有哪些说明", "c"), ("直接回棋盘，先用知道怎么操作的道具", "t")], "SHOP"),
    ]),
    ("building", "在彩格和小楼中决定在哪花时间", [
        ("buildgreen", "刚凑到能盖楼的关系网。这一手怎么走？",
         [("先造一座新楼，看看棋面怎么变", "y"), ("先留着牌，等下个更想建的机会", "b")], "PATCH"),
        ("samecolours", "棋面两段都有同色格。下回合前，你会先看哪边？",
         [("看看靠近自己棋子的那段", "navigation_information_review"), ("对照旧楼，看看还有哪片没建过", "w")], "INFLUENCE"),
        ("housevoice", "第一次盖完楼，配音和动画一块出现。下一步你会？",
         [("听完盖楼后的这句再走", "r"), ("先看小楼在棋盘上落在哪格", "y")], "PATCH"),
    ]),
    ("gamepace", "通过金币或影响力看当局还有什么要做", [
        ("coinlate", "金币局剩下的回合不多。你最后几步想做什么？",
         [("先看双方的金币差，再定这一手", "management_status_review"), ("找机会再建一座喜欢的小楼", "y")], "GOLD"),
        ("portraitmeters", "影响力牌局里，两个角落都有头像和蓝条。你先看哪里？",
         [("盯自己的条，知道还能不能照原计划走", "management_status_review"), ("先认对手在哪段，再看对方还有多少", "p")], "INFLUENCE"),
        ("keepcount", "刚落地，金币局左上还有剩余回合。接下来先注意什么？",
         [("还剩几轮，算今天能玩到什么时候", "pace_flexible"), ("棋盘上出现了什么可操作的地块", "navigation_information_review")], "GOLD"),
    ]),
    ("events", "根据正式牌面或镜头效果做观察选择", [
        ("clockevent", "牌局跳出「冻结时间」的闹钟牌。提示过了你先查什么？",
         [("看左上的剩余回合有什么变化", "f"), ("找棋子停在哪一块，接着走", "navigation_information_review")], "FREEZE"),
        ("fortunecloud", "财神从屏幕中间飘进来，你先留意什么？",
         [("看财神动画走完，记住这次登场", "a"), ("看两边头像旁的数有没有变", "management_status_review")], "GOLD"),
        ("opponentmove", "电脑棋手主动用了一个技能。你下一步先做什么？",
         [("看看它刚才让棋面哪处变了", "p"), ("照原来计划走一轮，再感受差别", "f")], "PATCH"),
    ]),
    ("settingspace", "按自己的节奏决定试什么", [
        ("mutevoice", "第一次听到盖楼语音后，你接下来怎么玩？",
         [("保留语音，听听不同回合的反馈", "a"), ("静音，专心看牌面和落格", "pace_flexible")], "PATCH"),
        ("learningagain", "刚玩过第一关，再开时最想试什么？",
         [("试把原来没出的牌实际打一次", "i"), ("继续熟悉棋子怎么跟着骰子走", "t")], "STEAM"),
        ("earlyeconomies", "正式棋盘跳出建楼相关事件画面。你怎么接着玩？",
         [("等画面回去，再看楼有何变化", "f"), ("等提示完，照当前这一轮接着走", "q")], "PATCH"),
    ]),
    ("readturn", "进入回合前决定该不该改变玩法", [
        ("greenpath", "棋子停在花坛边，前头几种颜色的格子挨着。你先看什么？",
         [("先记各色格子在棋盘上的位置", "navigation_information_review"), ("先看手牌，有哪张正好想试", "i")], "INFLUENCE"),
        ("bluefull", "开局双方影响力都满。第一轮你怎么安排？",
         [("按普通掷骰先走，认认棋盘", "w"), ("先看牌的说明，再决定这轮想做什么", "p")], "INFLUENCE"),
        ("coinhouses", "金币局已经有几座红底楼和蓝底楼。你下一手先看什么？",
         [("认清双方的楼各在棋盘哪一段", "p"), ("先注意自己想再搭一栋的那片", "y")], "GOLD"),
    ]),
    ("rememberboard", "回想棋盘美术的明确信息", [
        ("flowerpath", "回想第一盘，哪种棋面细节更难忘？",
         [("彩色格子绕在一圈花丛外面", "a"), ("哪段边上第一次出现了自己的小楼", "y")], "INFLUENCE"),
        ("eventpicture", "想起「冻结时间」那张牌，你记住什么？",
         [("突然铺满画面的闹钟图", "a"), ("当时回合数让我想重新排先后", "management_status_review")], "FREEZE"),
        ("godmotion", "想起金币局里的财神，你更记得什么？",
         [("红帽子和一大朵白云", "a"), ("突然有一幕和普通走格不一样", "f")], "GOLD"),
    ]),
    ("rememberpeople", "回想章节人物，选自己想继续的那部分", [
        ("secondmemory", "回到关卡选择，你先想到方然还是紫荆？",
         [("方然，第一次和电脑对局认的是她", "r"), ("紫荆，翻到下一关时新鲜", "w")], "STAGES"),
        ("bossmemory", "回想电脑棋手用过的技能，哪类感受更强？",
         [("我终于认出她准备做什么", "p"), ("一个性格鲜明的对手让一关变有意思", "r")], "PATCH"),
        ("crossmusic", "已经看过几关的人设和配乐，最想重温哪样？",
         [("下一章换了对手的感觉", "r"), ("桌游进行时能听到的曲子", "a")], "STEAM"),
    ]),
    ("rememberitems", "回想道具和卡牌成为自己玩法的过程", [
        ("raincover", "回想第一次研究保护伞，你最喜欢哪一点？",
         [("知道左下角哪个图标是它", "p"), ("终于把一个看起来有用的道具试了", "i")], "SHOP"),
        ("builtline", "用同色的关系网建出楼时，什么最让你满意？",
         [("原先想搭的组合真的成形", "b"), ("棋盘上出现了看得见的新楼", "y")], "PATCH"),
        ("rememberhand", "手里第一次见到三张牌时，你更记得什么？",
         [("好多牌可以认，想知道还有哪些", "c"), ("同一轮先做什么得想一下", "p")], "INFLUENCE"),
    ]),
    ("remembertime", "回顾一个棋盘阶段给自己留下的节奏", [
        ("goldscore", "想起金币局剩最后一小段时，你更牵挂什么？",
         [("两边的结算会不会翻过来", "k"), ("最后一轮在什么格子收尾", "w")], "GOLD"),
        ("impactmem", "玩影响力局时，哪一刻最有感？",
         [("看到卡牌变化直接显示在蓝条上", "f"), ("终于知道什么时候要去看两人的状态", "p")], "INFLUENCE"),
        ("simpleend", "把一关玩熟后，什么最能让你再来一盘？",
         [("掷完才知道会走到哪格", "w"), ("能换个顺序出牌试试", "i")], "STEAM"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RICHGIRLSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'RICHGIRLS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只取 Steam App 1802860 正式本体的棋盘和道具界面。商店公告曾预告可能停售，题包回顾玩过的内容，排除扩展和成人内容，不涉及投注、真实交易和算概率。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="richgirlssteam", title="大富翁少女/Rich Girls", game_ids=["steam-1802860"],
    scope="Twilight Sonata Studio 的简中 Windows 正式单人版，只用本体八关、对电脑棋手、掷骰、建筑、道具图标、手牌及两种牌局显示。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "金币局与影响力显示分开；每个涉及后面关卡的题位均有早期棋盘或初始页面替换。",
        "物品或牌按画面显示与当局可用的条件描述，不从图标推断未公开的计算结果。",
    ],
    modes=[dict(id='default', label="大富翁少女/Rich Girls · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
