"""财富大道 Steam Windows 正式版逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'FORTUNEAVENUE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Binogure Studio Steam 中文商店",
           "https://store.steampowered.com/app/1810050/Fortune_Avenue/?l=schinese",
           "正式日期 2026-09-18，与 2025-04-07 提前体验分开；Windows 简中；篷车、星级酒店、奇观、世界杯、机场、投票、结算奖牌。",
           "Steam App 1810050 正式本体"),
    source("RULE", "Binogure Studio 官方玩法和示范",
           "https://www.fortune-avenue.com/",
           "每 12 次骰子投票、机场飞空格、浮冰、世界杯、自己创建局、不同棋盘和棋子、离线和电脑棋手。",
           "只用 Steam 列出的玩法，不使用网页或 Switch 独有功能"),
    source("NEWS", "Binogure Studio 1.0.0、1.0.4 和 1.1 正式更新",
           "https://steamcommunity.com/app/1810050/allnews/",
           "规则可重提候选；卡牌可选时机；开局自定义能关直升机；小/大盘、单控制器离线可暂停、2v2 等队赛、组队旗、窗口选项；1.1 逆向与浮冰取消租金。",
           "同 App 发布版，不依据抢先体验的老说明"),
    source("VOTE", "发行商正式投票实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1810050/be0e8ac3aa542dfd6e358522d8889130d829bdac/ss_be0e8ac3aa542dfd6e358522d8889130d829bdac.1920x1080.jpg?t=1789984695",
           "表决当时有下一轮前进一格或后退一格的两个候选。",
           "Steam 当前正式商品截图"),
    source("AIR", "发行商正式机场实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1810050/cfd01545b1271faba2620ee8677d520292026905/ss_cfd01545b1271faba2620ee8677d520292026905.1920x1080.jpg?t=1789984695",
           "机场菜单有拒绝、用卡、购票；目标是可落的空格。",
           "棋盘内票与卡，不涉及现实购票"),
    source("HOTEL", "发行商正式建筑面板实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1810050/f0d7640e2d85fa0792b0ad6cdf755cb11f624a30/ss_f0d7640e2d85fa0792b0ad6cdf755cb11f624a30.1920x1080.jpg?t=1789984695",
           "Bombay 的篷车和一至五星建筑格，能关面板或选可用升级。",
           "Steam 正式版示例，不假定各城市价格相同"),
    source("THEME", "发行商正式万圣主题实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1810050/08626bc53bb485da510d098887145fd1164b4447/ss_08626bc53bb485da510d098887145fd1164b4447.1920x1080.jpg?t=1789984695",
           "紫色万圣主题、棋盘外南瓜和枝条，顶端着色棋手栏、路径棋子与酒店。",
           "Steam 正式棋盘视图"),
    source("EVENTS", "发行商正式节日候选实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1810050/3804385aec99c2a2f0899fa9efe2141658418a73/ss_3804385aec99c2a2f0899fa9efe2141658418a73.1920x1080.jpg?t=1789984695",
           "实际候选为让篷车租金等同五星酒店或在一座城市举办节日，均为局内规则。",
           "发行商 PC 牌桌截图"),
]


GROUPS = [
    ("tables", "先选已经存在的开局条件", [
        ("boardsize", "只想在电脑前玩一小会。小棋盘和大棋盘怎么选？",
         [("开小棋盘，想把一局走完", "pace_flexible"), ("开大棋盘，这次先玩到能暂停的地方", "w")], "NEWS"),
        ("friendorcomputer", "有空下棋，有人能坐过来。你想怎么玩？",
         [("本地一块下，轮着拿手柄", "o"), ("先自己跟电脑下几轮", "t")], "RULE"),
        ("hotcouch", "三个人本地玩，面前就一个手柄。你怎么安排？",
         [("大家轮流传这一个", "o"), ("连上各自的手柄后再开", "management_status_review")], "NEWS"),
    ]),
    ("votecards", "出现明确的投票选项时做取舍", [
        ("oneahead", "投票给你下一回合前进一步或倒退一步。你挑哪张？",
         [("前进，看看前面那格", "w"), ("倒退，试一回逆着平常方向走", "i")], "VOTE"),
        ("carnival", "规则让你选办新节日，或把篷车的租金提到五星酒店那档。你选什么？",
         [("办节日，看看这回落在哪座城", "i"), ("选篷车，试试这局的建筑分布怎么变", "b")], "EVENTS"),
        ("rerollvote", "这一轮两条规则你都没兴趣。你打算怎么投？",
         [("用重提功能换一对看看", "i"), ("在眼前两条里挑，接着走棋", "q")], "NEWS"),
    ]),
    ("airplane", "在实际机场提示里决定去不去", [
        ("airportpass", "棋子落到机场，还没决定去哪里。你怎么做？",
         [("打开可选位置，飞到没去过的那边", "w"), ("按拒绝，继续按步数绕棋盘", "pace_flexible")], "AIR"),
        ("ticketcard", "机场面板出现用卡和付游戏币。手里正好有能用的卡，你会？",
         [("这回用卡，试试机场效果", "i"), ("用局里的币，把牌留给下一次", "b")], "AIR"),
        ("emptyspots", "机场允许飞去空格，好几个地方都能选。你先找哪儿？",
         [("找一块自己没走过的角落", "w"), ("找一格靠近现有酒店的空位", "y")], "RULE"),
    ]),
    ("hotelrow", "用可见的建筑面板决定要不要修", [
        ("starstage", "一座城里的篷车还能升星。你怎么接着玩？",
         [("先选一档能升的，看看棋面怎么变", "y"), ("关面板，把这一轮走完", "q")], "HOTEL"),
        ("previewtiers", "在 Bombay 面板看见一排星级。你先看什么？",
         [("看自己现在有哪些档能点", "management_status_review"), ("看高星建筑最后会长什么样", "a")], "HOTEL"),
        ("wonderroute", "这局还能收奇观，但手头有一座想继续升的酒店。你准备做什么？",
         [("先追一项没收齐的奇观", "c"), ("先把现在的酒店继续做起来", "y")], "RULE"),
    ]),
    ("customtable", "开局前先挑自己想改变的规则或样式", [
        ("heliset", "开自定义局时可以关直升机。你打算怎么设？",
         [("开着，试试有人追上来时的节奏", "i"), ("关掉，棋可以按自己的节奏走", "pace_flexible")], "NEWS"),
        ("travelsetup", "想让这盘走起来跟默认局不一样。你先改哪项？",
         [("调整棋盘里坐飞机的条件", "y"), ("先保持规则，只换一块喜欢的棋盘", "a")], "RULE"),
        ("tokenstyle", "准备下小盘，棋子和骰子外观都能换。你先挑哪个？",
         [("挑自己一眼能认出来的棋子", "a"), ("先换一副没用过的骰子", "i")], "NEWS"),
    ]),
    ("timedplay", "从新版和现有仪表决定动作先后", [
        ("icevote", "如果投票出现「浮冰上不收租」这条，你怎么判断？",
         [("读懂这条，再决定要不要投", "p"), ("看看棋盘现在有谁停在浮冰上", "navigation_information_review")], "NEWS"),
        ("cheapturn", "自己的一张牌可攒着等下回合。轮到你时会怎么做？",
         [("这一轮就用，看看它实际改变哪一步", "f"), ("放在手上，再走一个普通回合", "b")], "NEWS"),
        ("offlinepause", "离线大棋盘还没走完，你得离开一会儿。怎么办？",
         [("现在暂停，回来接着走", "pace_flexible"), ("把自己眼前这一手走完再停", "q")], "NEWS"),
    ]),
    ("layout", "在棋盘已出现的场景决定先留意哪处", [
        ("pumplook", "紫色棋盘边摆了南瓜，你下前先看哪处？",
         [("先沿几个角看看这个主题的细节", "a"), ("先认自己棋子和酒店在哪一边", "navigation_information_review")], "THEME"),
        ("worldcupgo", "能把世界杯放到自己的一座城。你怎么开始挑？",
         [("看几个城市名字，挑喜欢的地方", "r"), ("先看自己哪座城已把楼建起来", "y")], "RULE"),
        ("clockwise", "这场在 1.1 触发了改成逆时针。你的下一步是什么？",
         [("先顺着方向确认下个格子是哪儿", "navigation_information_review"), ("马上让棋子走一次，靠自己观察怎么变", "f")], "NEWS"),
    ]),
    ("resultaim", "为后半程或下一局选一个目标", [
        ("colourteams", "如果身边凑够四人，会怎么开下一盘？",
         [("试 2 对 2，认着同队小旗一起下", "o"), ("各下各的，看看谁的棋盘走得顺", "k")], "NEWS"),
        ("waytowin", "牌局已经走了一阵。你更想继续完成哪类目标？",
         [("接着收奇观，试试能不能凑齐", "c"), ("在棋盘同一边连成完整一排", "y")], "RULE"),
        ("medalsnext", "结算给了好几枚不同奖牌。下一局前做什么？",
         [("先看这局的奖牌各是谁拿的", "c"), ("直接开下一局，换个棋盘", "w")], "RULE"),
    ]),
    ("rememberoptions", "回想开局和棋盘最喜欢的画面", [
        ("pumpkins", "想起万圣棋盘，你更容易记住什么？",
         [("棋盘外的南瓜和树枝", "a"), ("不同色棋子绕回起点的位置", "navigation_information_review")], "THEME"),
        ("airview", "机场动画出现时，你印象最深的是？",
         [("从空中看到整片棋盘", "a"), ("一下到了没到过的角落", "w")], "RULE"),
        ("localmemory", "回想一局本地桌游，什么最好玩？",
         [("传手柄时能听到别人吐槽投票", "o"), ("大家最后一起看谁得了什么牌", "k")], "NEWS"),
    ]),
    ("remembervote", "回想投票怎样改变了这一盘", [
        ("forwardmemory", "回想那次前进或倒退一格的投票，你更记得什么？",
         [("自己的棋最后落在哪儿", "w"), ("选之前能按自己的想法表态", "i")], "VOTE"),
        ("neverliked", "两条规则都想换时，什么让你更想接着下？",
         [("发现还有新的一组规则可选", "c"), ("不用散掉这盘，继续现在的棋面", "pace_flexible")], "NEWS"),
        ("doubletheme", "看到城市里的节日规则开始生效，什么有意思？",
         [("哪一个城市出现了节日模样", "a"), ("原来一轮投票真的会改变棋盘", "f")], "EVENTS"),
    ]),
    ("rememberbuild", "回顾建筑和长局里最看重的进展", [
        ("laststar", "第一次把篷车一路修到高星酒店，什么更有成就感？",
         [("棋盘上真多出一座高楼", "y"), ("一档档收进了自己的建筑记录", "g")], "HOTEL"),
        ("wondermemory", "回想第一次追齐奇观的过程，你印象是？",
         [("手里多出的那些不同奇观", "c"), ("找奇观时走过的一圈棋路", "w")], "RULE"),
        ("matchlook", "想到这游戏大盘小盘都能玩，你更想再开哪种？",
         [("小盘走快，很快有结果", "pace_flexible"), ("大盘能多试几次不同规则", "i")], "NEWS"),
    ]),
    ("rememberends", "回顾曾经完成的一局最后留住什么", [
        ("rankmedal", "结束时看到奖牌结算，你最先注意到哪部分？",
         [("有没有给自己一项奖牌", "c"), ("谁拿到最靠前的游戏名次", "k")], "RULE"),
        ("floatmemory", "走到浮冰那块时，什么最想得起来？",
         [("这块格子随局势变了样", "a"), ("投票怎么改了待在这的规则", "p")], "RULE"),
        ("friendmatch", "回想有人和你同队的一盘，什么值得再开？",
         [("看着小旗知道同伴是哪一方", "o"), ("合力追一项大家说好的局内目标", "y")], "NEWS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'FORTUNEAVENUES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'FORTUNEAVENUE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只核 Steam App 1810050 正式 PC 本体。以骰子改变棋位、投票和纸面游戏规则为范围；不使用真钱、现实投资、赌场概率、Switch 特有配置或未兑现路线图。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="fortuneavenuesteam", title="财富大道", game_ids=["steam-1810050"],
    scope="Binogure Studio 原生 Windows《财富大道》正式 1.0（2026-09-18）及发布后的 1.0.4 与 1.1 规则，覆盖单人、本地和已玩过的组队桌游。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "1.1 新增规则按盘面实际出现作为条件；小盘、机场、单人常规对局、主题或菜单可作无需联机的替换。",
        "开启或关闭直升机只在创建自定义局时讨论，不假定局中能关闭。",
    ],
    modes=[dict(id='default', label="财富大道 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
