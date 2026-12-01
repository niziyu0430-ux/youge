"""Dedicated questionnaire for XINLINE's original Clash of Warlords Steam campaign."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CLASHWARLORDS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "XINLINE Steam 简中正式商品页",
           "https://store.steampowered.com/app/1430720?l=schinese",
           "Windows 单人商品页、简中、15 个战役、六角格界面、剧情大地图、迷雾、英雄属性和技能进阶。",
           "商店列宽带要求，不声称可离线；只核主 App。"),
    source("HUANG", "XINLINE 正式商品页图｜黄巾之乱",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1430720/extras/16f8f2bf063ca56dce4859035e7daaa8.avif?t=1750126334",
           "首关标题和关卡图；刘备、关羽、张飞和张角分别在关卡介绍。",
           "只取关卡图过场，不写战术、武器或模拟现实行动。"),
    source("CAO", "XINLINE 正式商品页图｜曹操崛起",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1430720/extras/349a1c95f4d0b7feada307246cc49f0a.avif?t=1750126334",
           "第二关标题、曹操从相府离开后的故事和人物画面。",
           "以关卡开局和虚构叙事为据。"),
    source("DONG", "XINLINE 正式商品页图｜群雄伐董卓",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1430720/extras/b0cfd42ba72d74588803b76a47bc3467.avif?t=1750126334",
           "第三关标题、多城池、多方人物和首关介绍图。",
           "只问图面、界面及题目选择。"),
    source("UPDATE", "XINLINE 官方｜2025 大地图和英雄界面更新",
           "https://steamcommunity.com/app/1430720/announcements/?l=schinese",
           "列群雄伐董卓、下邳之战、初露锋芒、横扫吴会、白马之围、千里走单骑、投石问路及更新过的英雄和面板。",
           "取已经实装的名称和面板，不采用装备掉落数值或攻略。"),
    source("MARKET", "同 Steam App 玩家界面记录｜大地图英雄和市场",
           "https://steamcommunity.com/app/1430720",
           "大地图右侧英雄头像和随行列表，两个英雄可显示各自的队伍面板，城中有市场。",
           "只取 PC 版界面可见项、游戏内资源；不使用玩家的配队或行动攻略。", "firsthand"),
    source("DISTINCT", "XINLINE 另一 Steam App 的商品页",
           "https://store.steampowered.com/app/5040660?l=schinese",
           "另一 App 使用《策马三国志》短名，页面与 1430720 分开。",
           "用于区分名称，任何本页面的新章节、附加地图和模式都不用于题面。"),
]


GROUPS = [
    ("要挑哪一张最早的关卡", "比较沿首关推进和复看另一角度的兴趣", [
        ("黄巾之乱的说明图", "打开“黄巾之乱”，你想先做哪件事？",
         [("细看刘关张的开篇简介再进图", "s"), ("直接进图，看最先亮出哪片地方", "w")], "HUANG PC"),
        ("曹操崛起要不要回头", "“曹操崛起”已经能进，“黄巾之乱”还有没走过的角落。你会先去哪？",
         [("回第一关，把那一角也看了", "c"), ("先看曹操出场，换个主角的故事", "s")], "HUANG CAO PC"),
        ("第三关有多少城", "群雄伐董卓的介绍里提到不少城池。刚打开关卡，你最想做什么？",
         [("先看这回有哪些人物被写进开场", "r"), ("先进大地图，看看见得到的城长啥样", "a")], "DONG PC"),
    ]),
    ("大地图上的脚步", "比较沿可见地点走与主动留时间开图", [
        ("首关刚看见一块雾", "首关大地图上刚亮出一条路，旁边还是黑的。你想怎么走？",
         [("沿亮着的路先看看下一处", "q"), ("往旁边探一点，看看雾里是什么", "w")], "HUANG PC"),
        ("曹操崛起的开场路线", "“曹操崛起”刚从说明切进地图。你想用头一轮做什么？",
         [("走远一点，先看看这张图有什么地形", "w"), ("先把开局所在地附近走熟", "y")], "CAO PC"),
        ("图上还差一角", "大地图还有一角没探，你原本的目标已经能继续。现在优先做什么？",
         [("再拨一轮把这个角落开出来", "c"), ("先沿当前目标把这张图接着玩", "q")], "PC"),
    ]),
    ("城池面板怎么选", "比较开图、城里事务及面板明细", [
        ("第一次进城", "首张城池面板打开了，地图那边还有路。你停下来做什么？",
         [("先把城里能点的项目看一眼", "management_status_review"), ("先关面板，回地图看看下一处", "w")], "PC DONG"),
        ("看见市场能换资源", "城里的市场能换游戏资源，你手里刚好有一份余粮。你会怎么处理？",
         [("先换接下来打算用的材料", "y"), ("余粮留着，等用途更明确再说", "g")], "MARKET PC"),
        ("两座城连到一起", "在群雄伐董卓里，一座城已经进过，另一座刚亮出来。你打算怎么选？",
         [("先去新城看它的样子", "a"), ("回去熟悉的城，把资源和选项看清楚", "management_status_review")], "DONG MARKET PC"),
    ]),
    ("英雄页先点哪里", "围绕更新后的 UI、属性和装备怎么安排", [
        ("新关第一次翻英雄页", "开局先翻英雄面板。右侧英雄头像和装备都有内容，你先找什么？",
         [("点头像看现在跟着谁", "management_status_review"), ("先翻装备页，找能换的一件", "b")], "MARKET UPDATE"),
        ("关羽已有进阶条件", "关羽有项技能刚满足进阶条件。你是现在升，还是先放一放？",
         [("先升熟悉的这项，看看变化", "g"), ("先留在原状，多看看别的技能", "i")], "PC UPDATE"),
        ("两个英雄能碰面", "大地图上两个英雄能碰面。你想会合看看，还是先继续走？",
         [("会合，看两个人各自带着什么", "management_status_review"), ("先点回当前英雄继续开图", "w")], "MARKET PC"),
    ]),
    ("旧装和新属性", "看重角色一贯用法、保留可收藏内容或试新玩法", [
        ("首关带回一件装备", "黄巾那关拿到一件适合的装备。你打算先给谁？",
         [("给当前最常用、一下用得到的人", "b"), ("先留着，等自己更想养的英雄", "g")], "HUANG UPDATE"),
        ("装备上的新效果", "装备页出现候选物品，带了没见过的技能。你先做什么？",
         [("装上一件试试，看它带来什么变化", "i"), ("留用原来那套，先把该关走完", "pace_flexible")], "UPDATE PC"),
        ("先看白马还是郭嘉", "关卡界面上能进“白马之围”，你也想翻翻新开的郭嘉属性。先做什么？",
         [("先点英雄，看清他的属性和技能", "management_status_review"), ("先开新关，看到没见过的地图再说", "w")], "UPDATE"),
    ]),
    ("给另一段故事的时间", "比较熟悉章节的回访、角色变化和一次新体验", [
        ("回到曹操离开相府", "重玩曹操崛起，开篇介绍又摆在面前。你会怎么安排这一次？",
         [("再看一遍开篇，想了解他为何会出走", "r"), ("先往新路线转，记住前次没看到的图", "w")], "CAO PC"),
        ("两项后来解锁的关卡", "“横扫吴会”和“千里走单骑”都能进，你第一选择是哪边？",
         [("先进吴会，想继续看这片地图", "w"), ("先玩单骑，想跟一段关羽的戏", "r")], "UPDATE PC"),
        ("旧关与投石问路", "“投石问路”能进，已经打过的初期关也还想回头看。你先开哪个？",
         [("先开新关，地图从头看一遍", "w"), ("重看熟悉的一关，补以前没留意的地方", "c")], "UPDATE PC"),
    ]),
    ("在回合快结束时", "比较组织界面、利用剩余步数和转换节奏", [
        ("还剩几格的开局", "大地图上这轮还够走几格。你想怎么用？",
         [("往没露出来的边上多走两格", "w"), ("先结束这轮，下轮从当前目标接着走", "y")], "PC"),
        ("一局人物页改过", "这局的英雄已经升级，你正有空停下来。会先点哪儿？",
         [("翻属性页看看离技能进阶还差什么", "management_status_review"), ("先在地图走完想去的地方再调", "q")], "PC UPDATE"),
        ("在六角格画面放慢", "第一次到六角格画面，你更愿意怎么上手？",
         [("先看一回棋子怎么亮、怎么切回合", "t"), ("先观察画面上人物和不同格子的画法", "a")], "PC"),
    ]),
    ("选一个角色来玩", "区分跟人物、尝试变化和留心可见面板", [
        ("想试张飞的技能页", "早期队里有张飞和刘备。还没开下一段，你先点谁？",
         [("点张飞，看看有没有没试过的技能", "i"), ("点刘备，接着养手上一直用的人", "g")], "HUANG UPDATE PC"),
        ("初次翻到孙策", "英雄页第一次翻到孙策，下一段也能继续。你停下来看他吗？",
         [("先看看他和之前用过的英雄哪里不同", "c"), ("先把目前这张图的目标做完", "q")], "UPDATE PC"),
        ("地图上的头像小人", "画面右边的英雄头像已经认得出来。你会优先用它来做什么？",
         [("查自己忘了的随行名单", "management_status_review"), ("切去看另一位也在这图里的人", "r")], "MARKET PC"),
    ]),
    ("前三关最记得谁", "回顾人物叙事和图面吸引", [
        ("初见刘关张的图", "“黄巾之乱”开篇里，哪点最先把你带进这款游戏？",
         [("刘备、关羽、张飞一起准备出发", "o"), ("首关开图时不知道会先看见什么", "w")], "HUANG PC"),
        ("曹操离开相府", "回想“曹操崛起”，哪一处更让你想重开？",
         [("看曹操从出走开始怎么走到下一段", "s"), ("从另一张图开局，看看和首关哪里不同", "w")], "CAO PC"),
        ("多城的群雄关", "想起“群雄伐董卓”，你先记得什么？",
         [("地图上隔着雾能陆续见到不少城", "w"), ("不同人物同在一张关卡介绍里的热闹劲", "r")], "DONG PC"),
    ]),
    ("地图露出来时", "回顾发现画面、整理资源和循序摸熟", [
        ("第一次开出雾", "第一次看见英雄走过的地方亮开，你最有感觉的是哪一下？",
         [("角色身边慢慢露出来的画面", "a"), ("终于确定下一处可以往哪儿走", "navigation_information_review")], "PC"),
        ("沿着没去过的路", "完成一关了，回头想想其中一次绕路更喜欢什么？",
         [("看到了原来主路线边上还有别的地图", "w"), ("把自己想看的每个地方都点到了", "c")], "PC"),
        ("市场对上了下一件事", "回想在城里动市场的那次，哪个结果最开心？",
         [("留下的资源刚好能在后面用上", "y"), ("学会了怎么用城里的东西互相调开", "g")], "MARKET PC"),
    ]),
    ("新角色的实际感觉", "回顾跟角色、养成和界面反馈", [
        ("英雄从旧技能进阶", "第一项英雄技能进阶后，最让你继续想玩的是什么？",
         [("用熟的角色又有一点成长", "g"), ("眼看面板变化，想拿去试试", "f")], "PC UPDATE"),
        ("刘备和关羽两张头像", "早期两位英雄在图上，你对什么印象更深？",
         [("一眼看出刘备和关羽各自的画法", "a"), ("能把不同角色各自的情况点开看", "management_status_review")], "HUANG UPDATE MARKET"),
        ("周瑜和孙策的界面", "翻到周瑜或孙策时，你更想把哪种印象留住？",
         [("同一段三国里，两个人看起来气质不同", "r"), ("属性和技能不同，让人想再试一遍", "i")], "UPDATE"),
    ]),
    ("回看一路选过的东西", "回顾玩家最愿意保留的经验与进度", [
        ("结束首关后", "过完“黄巾之乱”，你当时最想马上做什么？",
         [("去看后面一关带来的新主角", "s"), ("把首关放一放，记下自己怎么摸熟这张图", "game_recording")], "HUANG CAO PC"),
        ("到千里走单骑时", "说到“千里走单骑”，什么更让你乐意再玩一遍？",
         [("想再陪关羽走完这段", "r"), ("想把这一关图上没见过的地方补上", "c")], "UPDATE PC"),
        ("后来的地图名", "玩了几张后再看关卡名，你更喜欢记住什么？",
         [("一路自己已经走过哪些章节", "g"), ("每个熟悉的人物在哪一关出现", "s")], "PC UPDATE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CLASHWARLORDSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CLASHWARLORDS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题目只涉及游戏大地图、画面、英雄界面与玩家的关卡内容偏好。不同章节可换，不涉及现实行动。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="clashofwarlordssteam", title="策马三国志之霸王大陆", game_ids=["steam-1430720"],
    scope="XINLINE GAMES 2021 年发行的 Steam Windows 简中单人本体；按 2025 年官方单人地图和英雄面板更新设题。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "标题用“策马三国志之霸王大陆”。可加检索别名“Clash of Warlords”“策馬三國志之霸王大陸”“策马之霸王大陆”；“策马三国志”也是另一个 Steam App 5040660 的正式名，只宜辅助消歧。",
        "商店列网络要求。问题按玩家玩过的单人本体来写，不保证离线、地区可购或其他平台进度互通。",
        "后期关、曾使用过的某个英雄或熟识装备能换成《黄巾之乱》《曹操崛起》、基本装备栏或大地图开图。",
    ],
    modes=[dict(id='default', label="策马三国志之霸王大陆 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
