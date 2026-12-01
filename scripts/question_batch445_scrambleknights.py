"""乱斗骑士 Scramble Knights Online Windows 正式公开抢先体验逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SCRAMBLEKNIGHTS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Funktronic Labs Steam 简中正式抢先体验本体",
           "https://store.steampowered.com/app/2379350/Scramble_Knights_Online/?l=schinese",
           "2026-10-26 对外发售、原生 Windows、简中；泰拉科特群岛，在线世界可只身做任务、至多四人组队，城镇钓鱼与造型，接委托探索。",
           "Steam App 2379350 正式公开抢先体验"),
    source("NEWS", "Funktronic Labs 正式发售和更新公告",
           "https://steamcommunity.com/app/2379350/allnews/",
           "10 月 26 日首发实装一星系列和主动选择阵营玩法；发布后更新确认配方地图标记、钥匙与搬块、暂停页队伍管理、队友小地图与营房。11 月将稳定性列为当前事项。",
           "Steam 同 App 10 月 26 日至 11 月 16 日已发内容"),
    source("TOWN", "Funktronic Labs 本体城镇广场实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2379350/04d6e80edb86f53686ada93b427a88fa6e272661/ss_04d6e80edb86f53686ada93b427a88fa6e272661.1920x1080.jpg?t=1794493325",
           "广场喷泉、装备箱、任务 NPC、制作台、升级骑士、铁匠、技能点提醒和地图，游戏中线程显示其他玩家发出任务。",
           "发行商公开实机 Build v2936"),
    source("QUEST", "Funktronic Labs 本体一星任务板实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2379350/c30c42a5c298bc4ee386e583f1d77572c5f1e4b3/ss_c30c42a5c298bc4ee386e583f1d77572c5f1e4b3.1920x1080.jpg?t=1794493325",
           "实际显示 1-01 扎营、1-02 螃蟹、1-04 护送 Earnest Appleton、1-05 找回王室遗物，以及 1-07 Fishhead's Den；已完成绿勾、新任务叹号，首通奖励及详情栏。",
           "仅核截图显示的一星条目"),
    source("FORGE", "Funktronic Labs 本体铁匠实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2379350/222a49b040db202e43f4fa8dd77b6d00ec5aeb28/ss_222a49b040db202e43f4fa8dd77b6d00ec5aeb28.1920x1080.jpg?t=1794493325",
           "训练大剑装备树与分支，左栏见木板盾、服装、当前装备，右侧可预览强化分支的材料与铁匠等级。",
           "发行商公开实机 Build v2936"),
    source("KEY", "Funktronic Labs 本体地下城钥匙机关实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2379350/cb55176a0ba235bd096683ff52b82d1479790dee/ss_cb55176a0ba235bd096683ff52b82d1479790dee.1920x1080.jpg?t=1794493325",
           "地下城石墙、蓝色方头钥匙、地面蓝锁孔和举着道具的骑士，与正式更新说明的钥匙/搬块功能相符。",
           "发行商本体截图"),
    source("SHORE", "Funktronic Labs 本体水边地图实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2379350/6e5db5ee5960d8e3d85a2dec1cbfc03d08f31e75/ss_6e5db5ee5960d8e3d85a2dec1cbfc03d08f31e75.1920x1080.jpg?t=1794493325",
           "Greenfield Falls、水面、沙地、高低草地、任务追踪、小地图队友头像和左侧队伍红心。",
           "发行商本体截图，只核 UI 与空间特征"),
    source("DEV", "Funktronic Labs 发售日作者文章",
           "https://news.xbox.com/en-us/2026/10/26/scramble-knights-online-genre-change/",
           "制作方确认城镇作为出任务、锻造、好友表情和钓鱼中心；使用 Win/Steam 商店也确认存在的内容。",
           "仅用共通玩法，不将 Xbox 所列分屏等平台功能套给 Steam"),
    source("RUN", "Steam 首发同期 PC 实玩",
           "https://www.youtube.com/watch?v=rmgjRIdGnw0",
           "2026-10-26 同期 PC 版实况索引包括钓鱼、背包、商店物品和箱子；仅使用能与正式本体和更新交叉确认的部分。",
           "早期实玩；不把独立测试当正式资格", "firsthand"),
]


GROUPS = [
    ("plaza", "第一次在广场先去哪里", [
        ("fountainstart", "进城镇广场，看见喷泉和任务板。你先去哪？",
         [("走到板前，接一件一星委托", "q"), ("绕喷泉走一圈，把广场认熟", "w")], "TOWN"),
        ("skillpoint", "级别旁亮起可用技能点，任务 NPC 就在附近。你先做什么？",
         [("找升级骑士那处，看看可以加哪项", "g"), ("先在板上挑下一件委托", "q")], "TOWN"),
        ("otherposting", "广场提示其他骑士发了委托。你会怎么接着玩？",
         [("看看别人发的是哪项", "o"), ("先跟着自己在做的一星任务", "q")], "TOWN"),
    ]),
    ("boardchoice", "看着一星任务板做一个决定", [
        ("camporcrab", "一星板上有扎营和螃蟹的委托。你先玩哪件？",
         [("选扎营，试试驻点任务", "y"), ("选螃蟹，去海边看看", "w")], "QUEST"),
        ("heyorfish", "护送 Appleton 和 Fishhead 的巢穴都能接。你更想先玩哪件？",
         [("先去接人，看看这个人物", "r"), ("先去巢穴，看看那儿长什么样", "w")], "QUEST"),
        ("shownrewards", "任务 1-05 要找回遗物，也有首通奖励。你先看什么？",
         [("读清楚遗物委托要做什么", "p"), ("看首通和奖励详情", "c")], "QUEST"),
    ]),
    ("forgeorlearn", "在亲手挑装备、留材料与推进之间选", [
        ("forgebranches", "铁匠铺里，训练大剑连着好几个分支。你先怎么挑？",
         [("看两个分支各差什么材料", "b"), ("先用刚才这把，继续做委托", "q")], "FORGE"),
        ("redrequirements", "所选升级需要的物件还有一项标红。你怎么安排？",
         [("照要求去找那件缺的材料", "c"), ("先把手上的材料省着，换件现在能用的", "management_status_review")], "FORGE"),
        ("squaregear", "出发前路过广场装备箱，还没换今天要穿的那套。接下来呢？",
         [("开装备箱，把骑士换成喜欢的样子", "a"), ("直接去接委托，先穿现有的", "pace_flexible")], "TOWN"),
    ]),
    ("bluekey", "在游戏的地牢解谜中选择怎么配合或观察", [
        ("stonekey", "地下城前头放着蓝钥匙，地上也有锁孔。你先试什么？",
         [("先把钥匙举起来，去最近的锁孔试", "i"), ("先认一圈各个锁孔，再挑一个", "p")], "KEY"),
        ("friendkey", "队友已经把蓝钥匙举过头顶。你想帮哪件事？",
         [("走到锁孔边让对方看清位置", "o"), ("沿眼前通道看看有没有另一块锁孔", "w")], "KEY"),
        ("dungeonmap", "第一次进一星地下城，有谜题和向前的路。你怎么安排？",
         [("先弄懂脚边这个谜题会开到哪", "p"), ("沿可走的路看看，回来再试", "w")], "STORE"),
    ]),
    ("outside", "在泰拉科特户外找路或挑一件事", [
        ("falls", "到了 Greenfield Falls，脚下是沙地和草地。你先去哪？",
         [("沿水面绕一下，看清能从哪过去", "w"), ("开小地图，对照自己和任务的位置", "navigation_information_review")], "SHORE"),
        ("freeroam", "一星委托已经做完一件，接下来想闲逛群岛。你会？",
         [("挑自由探索，去地图上没踩过的地方", "w"), ("再接一份一星任务，给这一趟定个目标", "q")], "NEWS"),
        ("recipemarker", "地下城地图上看见一个配方标记。你会现在去吗？",
         [("拐过去看看是哪张配方", "c"), ("先完成正做的委托，下次再找", "q")], "NEWS"),
    ]),
    ("squadtime", "选择彼时的同伴、单人节奏或组队点位", [
        ("squadmenu", "暂停页已经有队伍管理。下个一星任务怎么开？",
         [("从这里拉朋友，凑好再走", "o"), ("先自己进去，按自己的速度逛", "pace_flexible")], "NEWS"),
        ("squarequiet", "回到广场只有几分钟。你想怎么用？",
         [("找人打个招呼，留个表情再走", "o"), ("自己去水边钓几次", "h")], "DEV"),
        ("mapfriend", "在任务里一时没看到队友，你会先看哪？",
         [("认小地图上队友的头像", "navigation_information_review"), ("找身边容易认的地方，跟队友说在哪", "o")], "SHORE"),
    ]),
    ("singlestops", "把接任务、钓鱼或整理分出先后", [
        ("finishingcatch", "广场回来可以钓鱼，任务板也有新任务。你先干吗？",
         [("先钓一会儿，放松一下", "h"), ("先做新任务，看看要帮谁", "q")], "STORE"),
        ("bagshop", "回城后背包里塞着上次带回的东西。你先做什么？",
         [("去箱子那边腾点位置", "y"), ("去店里看看今天还有哪些可用道具", "c")], "RUN"),
        ("workbench", "喷泉边看见制作台，从委托回来也有新材料。你先去哪？",
         [("去制作台看看这批材料用得上吗", "b"), ("去找任务 NPC，先把下一件接好", "q")], "TOWN"),
    ]),
    ("nextstep", "从已可见的进度信息选下一步", [
        ("greenticks", "一星板上有几个绿勾和新任务标记。你先看哪类？",
         [("数一下自己已经做完哪些", "c"), ("直接读新标记那条的目标", "q")], "QUEST"),
        ("redoptin", "当时能自己选要不要参加阵营对抗。你怎么安排这次行程？",
         [("先玩一星委托，接着探群岛", "w"), ("有队友就一起试一下阵营模式", "o")], "NEWS"),
        ("fieldgoal", "走着走着忘了当前在干吗。你先看向哪里？",
         [("右边的目标计数，弄清这趟缺什么", "management_status_review"), ("小地图，弄清现在走到哪儿", "navigation_information_review")], "SHORE"),
    ]),
    ("rememberplaces", "回想鲜明的地标和环境细节", [
        ("fountainmemory", "想起第一次到泰拉科特广场，你更记得什么？",
         [("池水往下垂的喷泉", "a"), ("附近散着装备、任务和制作的几个摊位", "navigation_information_review")], "TOWN"),
        ("coastmemory", "回想 Greenfield Falls，哪处画面印象更深？",
         [("一片偏蓝的水挨着浅沙", "a"), ("从一块高低不同的草地绕上去的路线", "w")], "SHORE"),
        ("keymemory", "回想地下城的蓝钥匙谜题，你记得哪一个瞬间？",
         [("先把同色钥匙和锁孔联系起来", "p"), ("看到有人把一大块钥匙举过头顶", "a")], "KEY"),
    ]),
    ("rememberpeople", "回想一个人或与别人同玩时的乐趣", [
        ("teammoji", "在广场遇见别的骑士，哪种瞬间更开心？",
         [("陌生人回了我的表情", "o"), ("看到一套我没见过的打扮", "a")], "DEV"),
        ("soloagain", "自己做过一星委托后，哪点让你愿意再走一趟？",
         [("随时能停下来看看旁边的路", "w"), ("把板上一件缺的任务做掉", "q")], "STORE"),
        ("rememberfriend", "回想和朋友在同一个任务里，哪点你会说给别人听？",
         [("在地图上找到彼此的那刻", "o"), ("各自拿到材料后回城研究新装备", "b")], "STORE"),
    ]),
    ("rememberkits", "回想本体的装备与成长反馈", [
        ("newarmour", "第一次换到想穿的护甲，你更在意什么？",
         [("跟自己的披风摆在一起好看", "a"), ("手头配方和材料终于派上用场", "b")], "STORE"),
        ("firstpoint", "看到广场上升级提示亮起，最让你期待什么？",
         [("自己有了能用的新技能点", "g"), ("试试换一种加点方向的手感", "i")], "TOWN"),
        ("forgeview", "在铁匠装备树看到好几条路线时，什么最有趣？",
         [("比较不同分支预览的外形", "a"), ("从缺什么、要去哪整理出路线", "b")], "FORGE"),
    ]),
    ("rememberjob", "回想哪类短任务值得在广场多待一会儿", [
        ("campremember", "回想板上头一条扎营任务，你更记得什么？",
         [("第一次照着板上的目标把一件事做完", "q"), ("自己把营地放在了那片地图上", "y")], "QUEST"),
        ("artefactremember", "看见找遗物的任务，哪样最勾你回去玩？",
         [("这件遗物到底出了什么事", "s"), ("任务板上的首通物品图标", "c")], "QUEST"),
        ("fishremember", "回想任务之间在广场钓鱼，什么最容易想起来？",
         [("水边能慢下来歇一会儿", "h"), ("好奇这次会钓到哪一条", "c")], "STORE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SCRAMBLEKNIGHTSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SCRAMBLEKNIGHTS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只用 Steam App 2379350 的一星阶段、公共区域、实际发布的功能或修补。作品需要连接并曾有服务器不稳定，题面不承诺当前有队友或连接正常；规划中的二星起始内容、旧 Royale 测试、本地分屏和 Demo 专属流程均不作为条件。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="scrambleknightssteam", title="乱斗骑士 Scramble Knights Online", game_ids=["steam-2379350"],
    scope="Funktronic Labs 原生 Windows 正式公开抢先体验，从 2026-10-26 起实际提供的一星委托与可核的同版本改动。支持曾独自在共享世界游玩的玩家。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "技能点、装备、铁匠和任务板分别取材，不把装备树当前标题误判为所选分支的升级成果。",
        "用简中商店的泰拉科特等正式叫法。未核任务精确中文 UI 译名时，以实发任务板编号和白话目标对应。",
    ],
    modes=[dict(id='default', label="乱斗骑士 Scramble Knights Online · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
