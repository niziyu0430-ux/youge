"""Dragon Expedition, Eternal Studio's released Windows game."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DREXP_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Eternal Studio · 正式版、官方中文及原名",
           "https://store.steampowered.com/app/3435310/Dragon_Expedition/?l=schinese",
           "2025 年 5 月 25 日商店发行，Windows 单人，有独立试用版；正式版英文 Dragon Expedition。",
           "同名或类型相近作品、体验版功能另计。"),
    source("PLOT", "Eternal Studio · 先知、少女和龙晶",
           "https://store.steampowered.com/app/3435310/Dragon_Expedition/?l=schinese",
           "东方被身份不明的机器人先知控制；少女前往西方魔界寻找龙晶拯救家园，旅途可搜集龙蛋。",
           "不从结局宣传词推分支、周目或自由地图时序。"),
    source("FLY", "Eternal Studio · 原生御龙与东西方探索",
           "https://store.steampowered.com/app/3435310/Dragon_Expedition/?l=schinese",
           "官方说明有多场景探索、御龙飞行与恶龙、各式技能及首领。",
           "只用游戏内虚构画面及明确场景，不提供实际动作或假设可任意切地图。"),
    source("ACH", "Eternal Studio · Steam 简中六个成就",
           "https://steamcommunity.com/achievements/3435310/?l=schinese",
           "第一关两条恶龙、第二关猪八戒拦住少女、与蜘蛛精小游戏赢水龙蛋、第四关楼上舞女、草原御龙、西方城堡后开启东方新世界。",
           "成就条件依据正式版，只做剧情触点；不要求玩家预先知道解法。", "official_support"),
    source("PATCH", "Eternal Studio · 正式版 2025 年 5 月更新",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=3435310&count=20&maxlength=0&feeds=steam_community_announcements",
           "发售 GID 1800357164503804，更新 GID 1800991756312948 核实任务栏可隐藏、技能页缩小、第一关黑骑士和可攀爬场景；成就 GID 1800991756367442。",
           "排除 Demo 公告中的内容，不把升级后 UI 强加给发售日未更新的经历。", "official_support"),
    source("GATE", "Eternal Studio · 任务截图，石门与院子",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3435310/a66dfa34625392593d40d2caf34e2963ed5f1998/ss_a66dfa34625392593d40d2caf34e2963ed5f1998.1920x1080.jpg",
           "画面为院子石地、牌匾门、粉色花树、右上任务文字，有随从相关前置与获救少女的进度行。",
           "图片用于位置和任务 UI，不推导映射每一家门牌位置。", "official_product"),
    source("HALL", "Eternal Studio · 室内正式截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3435310/d2438f0879b19bb9744d6d8af9dbafd79952ae7f/ss_d2438f0879b19bb9744d6d8af9dbafd79952ae7f.1920x1080.jpg",
           "木地板、红帘、圆窗和暖色灯光；右上任务可见少女获救及相关条目。",
           "此截图不作为第四关楼上舞女具体位置依据。", "official_product"),
    source("CITY", "Eternal Studio · 东方城镇的石道与楼阁",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3435310/582706515c3ff8544db4f2fe8a275502544b4b05/ss_582706515c3ff8544db4f2fe8a275502544b4b05.1920x1080.jpg",
           "石道、木栏、楼阁和花树，任务列表包括城中角色及熊猫相关条目。",
           "只核公开画面、地面逛和任务列，不推额外商店或自由任务。", "official_product"),
    source("LAKE", "Eternal Studio · 水龙蛋相关正式截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3435310/77821a9ed03d84baa33329fe5f7e1313435a4166/ss_77821a9ed03d84baa33329fe5f7e1313435a4166.1920x1080.jpg",
           "水面关的任务右上可见 Find the Water Dragon Egg 0/1，附近有水中倒影及石岸。",
           "小游戏来自独立成就条件，画面本身不证明步骤或得法。", "official_product"),
    source("LAND", "Eternal Studio · 草原与守城龙任务截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3435310/f6d1fe05c65cb9c2bf58c484bf80d5472e70403d/ss_f6d1fe05c65cb9c2bf58c484bf80d5472e70403d.1920x1080.jpg",
           "场景有石城、山坡与御龙视角，任务列显示有与守城的龙对话的目标。",
           "使用任务描述理解角色名，不指定对话解锁路线。", "official_product"),
    source("CASTLE", "Eternal Studio · 临西方石城的御龙截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3435310/1a5a049ee7a428cc00131305cc868f9c8771f448/ss_1a5a049ee7a428cc00131305cc868f9c8771f448.1920x1080.jpg",
           "龙背远景中有西方石城与游戏任务文本，能看到找火龙蛋和冰龙蛋、机器人和龙晶条目。",
           "不声称红柱、城堡或蛋能够由玩家自由改变或掉落；只观察可证画面。", "official_product"),
]


GROUPS = [
    ("刚看到任务栏", "故事目标和已实装的可见度。", [
        ("第一关和右侧任务", "第一关停下来时，你先看看右上角列了什么，还是继续沿场景往前走？",
         [("先认目标，想知道下一步算什么进度", "navigation_information_review"), ("先往前，想看看碰到的第一处场景", "w")], "PATCH ACH"),
        ("把任务栏藏起来", "更新后能藏任务栏。刚走进有红帘和圆窗的房间，你先留着任务字，还是收起来看看屋子？",
         [("留着，先确认这一段还有哪条目标", "management_status_review"), ("收起来，想把圆窗和帘子看完整", "a")], "PATCH HALL"),
        ("石门旁看过关清单", "走到第二关带牌匾的石门旁。你先看院子里面，还是核对右上角少女那条任务？",
         [("往里看看，喜欢从场景里认出地方", "w"), ("核对一下，想知道这段故事到哪一步了", "navigation_information_review")], "GATE ACH"),
    ]),
    ("地面场景多看哪边", "具体城、院和室内造景。", [
        ("石门和院外的粉花树", "第二关到院子时，你先走近牌匾下的石门，还是看看围墙旁的花树？",
         [("走近门，想看看墙那边还有什么", "w"), ("看花树，想多停一下看粉色和石墙放一起", "a")], "GATE"),
        ("圆窗和任务字", "走进第二关那间红帘屋子，你先走到能看清圆窗的位置，还是先扫一遍任务栏？",
         [("看圆窗，最想在这间屋子里随便逛逛", "w"), ("扫任务栏，想对清进来以后该留意什么", "navigation_information_review")], "HALL"),
        ("石道上见到高楼", "东方城里有石道、木栏和一座高楼。你先沿石道去楼前，还是多看一眼街边的木栏与花？",
         [("去楼前，想知道走近了能看到什么", "w"), ("留在街边，想看清这片城怎么布置的", "a")], "CITY"),
    ]),
    ("龙蛋之旅", "有具体剧情目标和收集内容。", [
        ("先玩水龙蛋小游戏", "蜘蛛精的小游戏能拿水龙蛋。你现在试一回，还是先把水边场景看完？",
         [("现在试，想知道小游戏怎么玩", "i"), ("把水边看完，刚走到这里想多看看", "w")], "ACH LAKE"),
        ("水面上再看一次", "水龙蛋任务还显示没完成。你先看看任务栏，还是去找水中的倒影和石岸？",
         [("看任务栏，想确认这段还漏了什么", "management_status_review"), ("看水和石岸，想把这段场景认清", "w")], "LAKE"),
        ("火龙蛋与冰龙蛋任务", "飞到能望见远处石城时，眼前也列了两枚龙蛋。你先看龙蛋进度，还是接着看看城是什么样？",
         [("看龙蛋，想把这一趟的收集目标记住", "c"), ("看城，离得远就已经很想看看全景", "w")], "CASTLE"),
    ]),
    ("继续追着剧情去哪", "可验证的角色与任务，按保留画面的喜好问。", [
        ("猪八戒处的少女线索", "在第二关看到少女的进度行。你先把这条任务记住，还是多看两眼正走进的院落？",
         [("记少女的事，想知道她怎么被卷进来", "s"), ("看看院落，想知道剧情发生在什么地方", "w")], "GATE ACH PLOT"),
        ("龙晶和先知的关系", "任务里终于同时提到机器人和龙晶。你接着看任务文字，还是把注意力放回眼前的西方石城？",
         [("看文字，我想知道龙晶跟这趟有什么关系", "s"), ("看石城，飞了这么远刚好能看全", "a")], "CASTLE PLOT"),
        ("拐进舞女在的楼上", "第四关要接着找楼上舞女。到这段时，你上去继续主线，还是留片刻看看走过的场景？",
         [("上楼，我想知道第四关这段怎么收尾", "q"), ("留一会儿，想把这一区跟前一关对起来", "w")], "ACH FLY"),
    ]),
    ("到草原会先做什么", "草原、队列目标和守城龙。", [
        ("看到守城龙的对话任务", "草原任务列里出现守城龙的对话目标。你先顺着这条线走，还是先把山坡和石城看明白？",
         [("先找对话，想听听守城龙会说什么", "s"), ("先看地形，愿意花点时间认这里", "w")], "LAND"),
        ("御龙能望见整个草坡", "刚开始在草原御龙。你先看前方能见到什么，还是先认右侧哪些是草原任务？",
         [("看前方，想把地上看不到的角度看一遍", "w"), ("认任务，我想这次就沿着它走完", "q")], "LAND ACH"),
        ("远城和屏幕数字", "骑龙望到远处的西方石城时，你先盯一眼画面中的读数，还是先把山和城看两眼？",
         [("看读数，想知道游戏会在这里显示什么", "navigation_information_review"), ("看山和城，飞高后第一次能看这么远", "a")], "CASTLE"),
    ]),
    ("升级版之后先看什么", "已核证的技能页、任务栏与地形。", [
        ("技能页会不会挡住快捷栏", "更新后技能页小了一点。你先打开看一眼技能，还是保持画面清爽继续往前？",
         [("看技能，想知道还有什么没试过", "i"), ("先往前，想保持刚才的节奏", "pace_flexible")], "PATCH FLY"),
        ("第一关停在黑骑士这段", "第一关在黑骑士那段停过。重来后你先看看技能页，还是先沿路认认位置？",
         [("看看技能页，想知道自己还有什么可选", "b"), ("沿路看看，刚才没弄清这段地形", "w")], "PATCH"),
        ("攀爬点和右上目标", "在场景里看到能攀爬的地方。你先试试看上面有什么，还是按任务栏先走眼前的目标？",
         [("去看看上面，好奇落脚处以后是什么", "w"), ("先走任务，想知道这一段怎么接到后面", "q")], "PATCH FLY"),
    ]),
    ("离开前先补一眼", "过程中的记录、收集和场景。", [
        ("水龙蛋写进成就时", "赢到水龙蛋后，你想先截一张获奖的画面，还是继续顺着游戏往下走？",
         [("留画面，第一次看见这一页我想记一下", "game_recording"), ("往下走，想知道带着龙蛋会遇到什么", "s")], "ACH LAKE"),
        ("草原完成与下一段", "草原御龙那段已打过。你先看看这段的成就条件，还是把时间留给后面的景色？",
         [("看条件，想知道刚才哪件事记进去了", "management_status_review"), ("先走，喜欢不知道之后是什么地方", "w")], "ACH LAND"),
        ("地面转到龙背", "刚看到可御龙的草原段。你想在空中多待一会儿，还是顺着屏幕任务看这一关怎么往前？",
         [("多飞一会儿，想看看地上的石城从上面有多小", "a"), ("跟任务，想把这一关的目标接上", "q")], "ACH LAND"),
    ]),
    ("通关前的关注点", "已核实的主线节点和任务栏。", [
        ("接近西方城堡", "到了这趟的西方石城附近。你继续追龙晶相关的任务，还是先看看骑在龙背上能看见的城？",
         [("追任务，想早点知道少女的远征会怎么完", "s"), ("先看城，在天上看到它挺难得", "a")], "CASTLE PLOT"),
        ("先看相关的两条任务", "在右上角同时看见找龙蛋和龙晶相关的两行。你先读哪条？",
         [("读龙蛋，想知道还没找齐的是哪种", "c"), ("读龙晶，想弄清这段故事走到哪里了", "s")], "CASTLE PLOT"),
        ("东方新世界的成就", "结尾弹出了“东方新世界”。你先看成就写的是什么，还是把最后一小段画面看完？",
         [("看成就，想确认这件事被怎么记下来", "management_status_review"), ("看完画面，想把故事收个尾", "s")], "ACH"),
    ]),
    ("留住哪种造景", "回想各场景的具体视觉细节。", [
        ("东方城与西方石城", "关了游戏，最先想起东方街道的木栏和楼阁，还是骑龙远远看到的西方石城？",
         [("东方街道，喜欢那一带花和楼挤在一处", "a"), ("西方石城，最远那个景我还想再看一次", "w")], "CITY CASTLE"),
        ("暖色室内与水中倒影", "最有画面感的是红帘圆窗那间屋子，还是水龙蛋附近的倒影？",
         [("圆窗屋，室内那片暖光一下就认得", "a"), ("水面，那儿让我站着看了好一会儿", "h")], "HALL LAKE"),
        ("院落和草原", "你更能一眼认出石院的牌匾，还是草原上隔着一段路的守城龙所在那片城？",
         [("石院牌匾，地面看过去还有一圈粉花", "a"), ("草原那座城，喜欢先从远处认路", "w")], "GATE LAND"),
    ]),
    ("最难忘的角色", "先知、少女或各关已知人物。", [
        ("先知和启程", "故事里更忘不掉的是机器人先知这个设定，还是遇事后独自出发找龙晶的少女？",
         [("先知，一开始想知道它为何会控制这里", "s"), ("少女，想记住她起程时的样子", "r")], "PLOT"),
        ("二关与四关", "回想地面关，你更记得第二关去找少女，还是第四关出现了楼上舞女？",
         [("第二关，找到少女算是这段有了交代", "s"), ("第四关，玩到那儿才发现楼上还有这一幕", "w")], "ACH"),
        ("守城龙和远方石城", "草原最让你记住的是要找守城龙说话，还是骑龙看见西方石城的时候？",
         [("守城龙，想知道它为何在这个地方", "s"), ("那座城，第一次在空中看到那么远", "a")], "LAND CASTLE"),
    ]),
    ("哪项完成更有记忆", "成就、小游戏、目标反馈。", [
        ("玩赢小挑战或过第一关", "你更记得和蜘蛛精玩赢水龙蛋，还是第一关终于过了两条恶龙那段？",
         [("水龙蛋，没想到奖励会藏在一局小游戏里", "i"), ("第一关，好几处走熟了才接起来", "t")], "ACH"),
        ("任务数字出现变化", "收过水龙蛋以后，最记得屏幕上数字变了，还是拿到水龙蛋这件事本身？",
         [("数字，喜欢清楚看到任务完成", "f"), ("水龙蛋，喜欢这趟终于带回一件东西", "c")], "LAKE ACH"),
        ("地图和已经走完的故事", "玩到最远处后，你更记得新世界的成就弹出，还是御龙经过草原的那一下？",
         [("成就弹出，终于给全程留下一个记号", "f"), ("御龙过草原，喜欢远处的地势一下子展开", "w")], "ACH LAND"),
    ]),
    ("会先讲给别人哪一段", "本作游戏识别和多样动机。", [
        ("讲剧情或看视角", "只能挑一个片段介绍这作，你先讲东方被机器人先知控制，还是展示一次御龙看石城？",
         [("讲先知，想让人知道少女为什么要出发", "s"), ("看御龙，从上面看城一下知道这作有什么", "a")], "PLOT CASTLE"),
        ("地面小故事和远征收尾", "整趟远征只记一件，你会留第二关的获救少女，还是最后要打开东方新世界？",
         [("获救少女，那段小故事更容易想起来", "s"), ("东方新世界，跑完以后最想记住这道门", "q")], "ACH"),
        ("目标字还是大画面", "回想西方石城那一段，你先想到任务里的火龙蛋和冰龙蛋，还是龙背前那个亮着的远方？",
         [("龙蛋，看到两枚的名字就想把它们找齐", "c"), ("远方，第一次看到城那点光很明显", "a")], "CASTLE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DREXPS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DREXP_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只答本人体验过的《龙之远征》正式游戏。遇到不熟的后期剧情或场景可在同位换题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dragonexpeditionsteam", title="龙之远征", game_ids=["steam-3435310"],
    scope="Eternal Studio 在 2025 年 5 月推出的原生 Windows 正式单人本体，涵盖明确证实的任务栏、东西方场景、水龙蛋、草原御龙及西方城堡。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方简中《龙之远征》、繁中《龍之遠征》、英文 Dragon Expedition，Eternal Studio 的 App 3435310 于 2025 年 5 月发行。",
        "水龙蛋小玩法、第四关楼上舞女和草原御龙以开发者维护的成就条件为证；场景物件和文字以 Steam 发行方正式截图为证。",
        "仅讨论幻想场景、任务菜单、故事和龙骑乘的视觉体验。不把试用版、宣称有不同剧情的简短繁中文案或未确认机制作为默认。",
    ],
    modes=[dict(id='default', label="龙之远征 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
