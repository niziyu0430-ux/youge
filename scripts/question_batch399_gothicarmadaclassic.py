from question_authoring import SIGNALS, pack


PREFIX = "BFGC"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam Classic 本体", "https://store.steampowered.com/app/363680/Battlefleet_Gothic_Armada/?curator_clanid=26284966&l=schinese", "official_store", "2016 本体 Steam 当前名、四基础派系、帝国战役、Windows 及简中评测。", "无官方简体中文界面，本题用可读译称。"),
    reference("NAME", "3DM 中文首代回顾", "https://www.3dmgame.com/news/201803/3721149.html", "community_reference", "首作的通行中文名。", "仅名称证据。"),
    reference("BUILD", "SteamDB 正式 Windows depot", "https://steamdb.info/app/363680/depots/", "community_reference", "同一原版 Windows 应用，当前公开构建 5636774。", "Steam 分发索引的镜像，不用于剧情。"),
    reference("FOCUS", "Focus 官方本体游戏介绍", "https://www.focus-entmt.com/en/games/battlefleet-gothic-armada", "official_documentation", "Port Maw、单人故事、战舰成长、四个基础阵营与舰体造型。", "不以桌游规则替代电脑游戏。"),
    reference("TRAIL", "Focus 初代单人剧情预告", "https://www.youtube.com/watch?v=Jl4hAD_xhn0", "official_documentation", "哥特星区的系列故事、哥特建筑风格、帝国视角与灵族、兽人出现。", "发布时附加星际战士的广告不是本体游玩步骤。"),
    reference("SHIP", "Focus 2016-11-24 正式补丁", "https://store.steampowered.com/news/posts/?appids=363680&enddate=1498579427&feed=steam_community_announcements", "official_documentation", "船坞涂装、舰队颜色、单舰恩惠外观开关。", "只用船坞界面，不推定每个战役镜头跟着换色。"),
    reference("UI", "Gamepressure 初代实机战役界面", "https://www.gamepressure.com/battlefleetgothicarmada/basics/z98980", "firsthand_gameplay", "帝国声望、回合数、系统属性、委托次数和船坞账目。", "只引用实机截图所示的虚构菜单和安排。"),
    reference("AFT", "Hey Poor Player 的 2016 本体实玩", "https://www.heypoorplayer.com/2016/04/24/battlefleet-gothic-armada-review/", "firsthand_gameplay", "斯派尔、阿巴顿、古物不同结果、存档、船坞支出、四阵营单人遭遇战。", "仅体验和游戏界面。"),
    reference("LAY", "Marion Constante 实玩稿", "https://www.gameindustry.com/reviews/game-review/battle-imperial-navy-battlefleet-gothic-armada-2/3/", "firsthand_gameplay", "Port Maw 实机、星区背景、台词和人物。", "文章 URL 中的 -2 为网页路径，标题、日期和截图都是 2016 初代。"),
    reference("ALLY", "2016 年战役实录：灵族同盟", "https://www.youtube.com/watch?v=naKazwCo5Rw", "firsthand_gameplay", "初代帝国战役灵族同盟相关剧情。", "只用于角色、故事；不引用战术流程。"),
    reference("PLOT", "初代玩家的灵族分支记录", "https://steamcommunity.com/app/363680/discussions/0/357284767236281951/", "firsthand_gameplay", "该会面可以接受或拒绝，以及随后出现的信任分支。", "只采用多名当年实玩者讨论的剧情按钮，不顾及道德优劣。"),
    reference("ACH", "Steam 初代官方成就页", "https://steamcommunity.com/achievements/363680", "official_documentation", "章节名、斯派尔等级与若干舰长等级成就。", "题包不要求解锁成就。"),
]


SLOTS = [
    ("回合的最后安排", "从星区故事、即时短任务和菜单安排中选先做什么。", [
        ("星图上本回合只剩一个名额。有条主线，也有一条普通任务。你先点哪条？", "UI AFT",
         [("沿主线看斯派尔下一段故事", "s"), ("挑普通任务，看看另一个星系", "w")]),
        ("战役一回合刚开，传来角色简报。你先看什么？", "LAY UI",
         [("先听角色把新情况说完", "s"), ("先看星图上这回合有哪几个任务", "q")]),
        ("准备转到下一回合，左上角还有些声望点。你先做哪一步？", "UI FOCUS",
         [("回波特·莫港看能买什么", "y"), ("先结束回合，看星区接下来怎么变", "w")]),
    ]),
    ("船坞用点", "用声望点新添船位、养旧船或存到下一次。", [
        ("波特·莫港的钱够开一个舰槽，也够升级老舰。声望点用在哪？", "UI FOCUS",
         [("开舰槽，把没收过的船加进来", "c"), ("升级老舰，继续养熟悉的那艘", "g")]),
        ("喜欢的舰还要再攒些点数。波特·莫港眼下也有能付得起的升级。你怎么花？", "AFT UI",
         [("留着声望点，等喜欢的舰", "c"), ("现在花，让手上的舰先成长", "g")]),
        ("刚结算完一场，你有富余声望点。船坞先着手哪笔？", "UI FOCUS",
         [("先付维修费，理清现有船况", "y"), ("把点数留给名册里的新增舰位", "c")]),
    ]),
    ("星区的标记", "以剧情、报表和探索倾向来用同一张星图。", [
        ("几个星系都亮了标记。斯派尔的故事刚续上，你往哪张卡看？", "TRAIL UI",
         [("打开带主线标记的星系", "s"), ("选一个没看过属性的星系", "w")]),
        ("战役地图给每颗行星画了属性图标。你现在想查哪种信息？", "UI",
         [("比一比各星系的属性图标", "p"), ("只看所在星系上的任务卡", "q")]),
        ("翻星区图时看到教育设施的标志。你有几分钟，看页面还是继续故事？", "UI AFT",
         [("点星系看它对舰长成长的影响", "y"), ("回主线，接着看斯派尔去哪里", "s")]),
    ]),
    ("船坞配色和识别", "关注舰队一致、阵营特征和个体外观。", [
        ("组好一支遭遇战帝国舰队，停在船坞。舰队颜色怎么选？", "SHIP FOCUS",
         [("调成自己喜欢的统一颜色", "a"), ("保留原来的帝国配色", "r")]),
        ("船上有恩惠外观，也能勾选隐藏。你希望哪种样子？", "SHIP",
         [("留着恩惠外观，保留它的归属", "r"), ("隐藏外观，舰队颜色更整齐", "a")]),
        ("波特·莫港里能同时看老舰和刚开放的新舰种。你先看哪艘？", "FOCUS LAY",
         [("看新舰的船身轮廓和尖塔", "c"), ("打开老舰，看看眼熟的样子", "r")]),
    ]),
    ("跟哪个角色往下看", "区分战役剧情分歧和简单的常规进程。", [
        ("灵族向斯派尔提出合作。到了对话选项，你会怎么答？", "ALLY PLOT",
         [("接受，想看双方接下来怎么相处", "s"), ("拒绝，按自己理解的斯派尔来答", "r")]),
        ("古物的剧情结果跟你预想的不一样。这次战役你准备怎么接着玩？", "AFT ACH",
         [("沿着这条结果继续，看看后面的台词", "s"), ("读回上一档，看看另一种结果", "i")]),
        ("刚重开帝国战役，哥特星区的序章开始了。你想怎么留档？", "AFT UI TRAIL",
         [("等到序章结束再留一个新档", "q"), ("在章节间多留一份，方便回看分支", "s")]),
    ]),
    ("舰长和舰船成长", "从熟人、升级记录和不同阵营体验选择当前方向。", [
        ("波特·莫港刚开，你想先盯一个成长方向。你从哪页开始？", "FOCUS UI AFT",
         [("先看熟悉的舰和舰长还能怎么成长", "g"), ("先看名册缺了哪一类船", "y")]),
        ("遭遇战的帝国提督已经升级了。还想玩一局的话，你开哪个存档？", "AFT ACH",
         [("继续用这位提督，看看下一次升级", "g"), ("另试灵族提督，看看他们的船坞", "i")]),
        ("打开初代的成就页，正好看到舰长等级一栏。你接下来想做什么？", "ACH AFT",
         [("找一艘常用舰，慢慢练它的舰长", "g"), ("先完成手上帝国战役的章节", "q")]),
    ]),
    ("剧情还是遭遇战", "使用非联机入口选择阵营美术、继续主角或自设局。", [
        ("今天只玩一小会儿，帝国战役还有档。主菜单上你点哪个？", "STORE AFT",
         [("进单人遭遇战，选个别的阵营看看", "i"), ("读帝国战役存档，接着看剧情", "s")]),
        ("单人遭遇战可选灵族和兽人。两边你都试过，这次想再看哪个？", "FOCUS TRAIL AFT",
         [("灵族，想再看细长的船身", "a"), ("兽人，喜欢它们像拼起来的样子", "r")]),
        ("初次开这款游戏，帝国故事和单人遭遇战都能进。你先接哪边？", "STORE FOCUS AFT",
         [("开帝国序章，看看斯派尔怎么登场", "s"), ("进遭遇战，把几个基础阵营先看一遍", "c")]),
    ]),
    ("收藏与账目", "花当前空闲时间挑可看、可记或可完成的内容。", [
        ("这一章刚弹结算页。回星图后，你想先确认哪项？", "UI ACH",
         [("翻声望点，看看船坞计划能不能兑现", "y"), ("记住章节名，跟着故事读下一章", "s")]),
        ("港口里新开了个船位。你想要眼熟的舰种，还是补名册没见过的？", "FOCUS UI",
         [("再留个眼熟的型号，凑成一队", "y"), ("看看没买过的船型", "c")]),
        ("帝国战役还没进下一轮。你想把有限时间留给哪件事？", "LAY FOCUS UI",
         [("回船坞，看船的外形和升级结果", "a"), ("看星区上还没翻过的系统说明", "p")]),
    ]),
    ("黑暗古物与斯派尔", "回忆叙事中最难忘的开端、阵营或道具。", [
        ("回想《黑暗之手》那一章，最先想到的是哪段？", "AFT ACH",
         [("斯派尔和帝国舰队碰上古物的故事", "s"), ("古物出现时阿巴顿那边的画面", "a")]),
        ("第一次看哥特星区的开场，最留下印象的是哪样？", "TRAIL AFT",
         [("斯派尔被推到台前的处境", "r"), ("船身像漂在太空里的尖顶教堂", "a")]),
        ("想起灵族出现那一段，你更想回头看什么？", "TRAIL ALLY PLOT",
         [("两边为什么愿意暂时合作", "s"), ("灵族一亮相时船身和星空的对照", "a")]),
    ]),
    ("看舰船留下的印象", "从熟悉感、艺术和观察细节中选择自己的记忆。", [
        ("回忆跟过几个章节的老舰，你最认得它的哪一点？", "FOCUS AFT LAY",
         [("它经常从波特·莫港回到我的名册上", "r"), ("远看船身就能认出来的轮廓", "a")]),
        ("回想舰队换颜色前后，最愿意留下哪个版本的画面？", "SHIP FOCUS",
         [("同一批船换成统一配色以后", "a"), ("恩惠造型还在，每艘舰一眼可分", "c")]),
        ("回想遭遇战的四个基础阵营，什么最让你记得住？", "STORE AFT TRAIL",
         [("帝国和混沌都爱尖顶，但风格不同", "a"), ("能轮流拿不同阵营开单人局", "i")]),
    ]),
    ("实际战役记忆", "复盘在界面、角色和成长三方面更留得住的细节。", [
        ("回忆从序章玩到后面，哪种变化比较满足？", "ACH UI AFT",
         [("看章节一个个过去，斯派尔的故事接上了", "s"), ("看声望点慢慢攒，波特·莫港逐渐添了船", "g")]),
        ("你曾攒点数翻船坞。现在最想记下哪笔？", "UI FOCUS",
         [("替第一批老舰付的整备费", "y"), ("攒许久才添的头一艘大舰", "c")]),
        ("回想你在哥特星图区停留的时间，哪件事让人舍不得关？", "UI LAY",
         [("每回合人物上来交代新局面", "s"), ("各个星系的外观和属性图标慢慢认熟", "p")]),
    ]),
    ("下次从哪儿重新看", "用本体重玩目标反映故事、成长和世界观兴趣。", [
        ("如果重开帝国战役，古物故事这回还想怎么经历？", "AFT ACH",
         [("把上次没跟下去的另一条结果看完", "s"), ("沿着熟悉的章节，把喜欢的老舰带出来", "r")]),
        ("想起初代的虚构星区，下次重开更愿意花时间在哪边？", "TRAIL UI FOCUS",
         [("多翻几颗以前没认真看的行星", "w"), ("把熟悉的几艘船留在波特·莫港养好", "g")]),
        ("如果再玩几局遭遇战，哪一个目标更能让你回来？", "STORE ACH AFT",
         [("把一个认识的提督等级练上去", "g"), ("试完还没细看的基础阵营", "c")]),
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
            'interpretation_boundary': "回答只反映对虚构星港、船员、故事和舰船造型的兴趣。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.battlefleet-gothic-armada-classic", "哥特舰队：阿玛达（经典版）", ["steam-363680"],
    "Steam App 363680，Tindalos 2016 年 Windows 初代，现商店标为 Battlefleet Gothic: Armada (Classic)。本体帝国单人战役及四个基础阵营的单人遭遇战界面。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("Steam Windows 公共 build 5636774，2020-10-27 公布至公有分支。原版目前仍可购买，不混《哥特舰队：阿玛达2》App 573100。",
           "官方客户端未列简体中文。中文通称见 2018 年 3DM，Steam 简体中文商品页可见 251 篇简中评测。",
           "涂装题用经典版 2016 年正式更新中的船坞，外交选择限于游戏里的灵族剧情。所有替换免付费阵营和联机。",),
)]
