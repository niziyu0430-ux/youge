from question_authoring import SIGNALS, pack


PREFIX = "KOBRAVE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中本体商品", "https://store.steampowered.com/app/1253610/?l=schinese", "official_store", "Windows、简繁、单人、同屏、英雄选择、城堡、随机的精灵和酒馆事件。", "基础本体和另售角色包严格分开。"),
    reference("BUILD", "SteamDB Steam Windows public build", "https://steamdb.info/app/1253610/depots/", "community_reference", "公开构建 26320052。", "仅用于确定分发版本。"),
    reference("DEV", "Tortuga Team 官方作品页", "https://www.tortugateam.com/en/", "official_documentation", "冒险、英雄公会、成员故事、单人和多人成就的游戏范围。", "只看 Knights of Braveland 条目，不混另作系列及移动版。"),
    reference("NEWS", "Tortuga Team Steam 正式补丁", "https://steamcommunity.com/app/1253610/allnews/", "official_documentation", "1.3.5.97、城堡、史莱姆船长故事、河面角色、难度、天赋地图与卡牌事件。", "只用已发布 Steam 更新和基础可见的虚构场景。"),
    reference("ACH", "Steam 本体官方成就", "https://steamcommunity.com/achievements/1253610", "official_documentation", "角色初始装备升级、不同难度和公开关目标。", "无成就限制，拿来互证本体操作。"),
    reference("RUN", "Steam PC 发布时实玩", "https://www.youtube.com/watch?v=vggpbCUbBpw", "firsthand_gameplay", "单人公会、随机选项、城堡和路径。", "只引用界面和日常选择。"),
    reference("COOP", "Steam Windows 发行版完整实况", "https://www.youtube.com/watch?v=pgGkXrk8HDE", "firsthand_gameplay", "公会发行版本中的合作事件、森林、场景和角色分支。", "用录像互证模式，不依赖在线可用性。"),
    reference("REVIEW", "Steam 本体结算与随机事件实玩评价", "https://steamcommunity.com/app/1253610/reviews/?browsefilter=toprated", "firsthand_gameplay", "游戏中城堡材料、地图选择以及随机事件。", "不把玩家提出的建议当成可用功能，不使用金融或实战内容。"),
    reference("MAP", "Black Stark 的 Steam 路线实玩", "https://www.youtube.com/watch?v=An8kIYdD3qM", "firsthand_gameplay", "路线格、食物开销、事件骰子与角色条件。", "早期体验，只用于和正式版实玩、正式补丁中的共同界面互证。"),
]


SLOTS = [
    ("谁从城堡出发", "用角色故事和局内偏好决定先选谁。", [
        ("公会刚能选人物，有农民和铁匠。你想先让谁出去冒险？", "STORE DEV",
         [("从农民开始，想看看他做骑士的样子", "r"), ("先试铁匠，想看看不同角色走同一趟", "i")]),
        ("选人页能换另一位英雄，也能继续用第一位。今天你会换吗？", "STORE DEV RUN",
         [("沿用熟悉的那位，留时间熟悉新事件", "g"), ("挑没玩过的，换一个故事开头", "i")]),
        ("新版地图上看得到人物天赋，出发前也能看角色。你打算先看哪一页？", "NEWS RUN",
         [("先看图上的天赋，想安排这一局", "y"), ("看看人物，按喜欢的形象选一个", "a")]),
    ]),
    ("城堡先修哪里", "比较同版持续解锁、人物成长与出发的取舍。", [
        ("回公会手里有点材料，城堡能修，初始装备也能升级。你先留给哪边？", "STORE NEWS ACH",
         [("先修城堡，给往后的局留个提升", "y"), ("先升最常用英雄的初始装备", "g")]),
        ("城堡有槽位满级会变成绿色，现在只够投一个项目。你先选哪边？", "NEWS STORE",
         [("先把快满的一格升完", "q"), ("把材料给还没整修过的一个格子", "b")]),
        ("故事局刚结束，城堡还可以整修一处。你会先留在这里吗？", "STORE DEV NEWS",
         [("再做一处整修，看看接下来多什么选项", "y"), ("先回地图，开下一段冒险", "w")]),
    ]),
    ("骰子事件先看哪边", "在真实卡牌选择与角色选项之内作决定。", [
        ("林中遇精灵，卡片上可以顺着这个事件，也能继续赶路。你怎么办？", "STORE MAP RUN",
         [("留下来问问那条没见过的路", "w"), ("先继续原路线，把眼前这一趟完成", "q")]),
        ("新开的事件卡有掷骰选项。你现在想怎么做决定？", "NEWS MAP",
         [("选看起来有趣的做法，让骰子定结果", "i"), ("先看看现在的角色有哪项可选", "p")]),
        ("旅店里的人看着寻常，卡片描述却有点奇怪。你会打开这个事件吗？", "STORE DEV MAP",
         [("看完他这段是什么来历", "s"), ("先沿图走，等下一次再看别的事件", "q")]),
    ]),
    ("一格岔路要不要回头", "依照游戏中的道路格和食物做普通决策。", [
        ("地图有两条岔路，画着不同事件。现在先去哪个？", "MAP RUN STORE",
         [("挑没见过的图标，看看会开什么", "w"), ("挑熟悉的图标，先稳稳走完这段", "y")]),
        ("还有个事件没看，但往回走也会花掉这局的食物。你会返回吗？", "MAP RUN",
         [("绕回去，想知道漏了什么", "c"), ("向前走，把剩余补给留到后面", "y")]),
        ("路上先碰到了一个宝箱，地图也显示天赋图标。你先追哪项？", "NEWS STORE RUN",
         [("绕去天赋那边，想试新选择", "b"), ("先把这处宝箱收了，再看还够不够", "c")]),
    ]),
    ("局里要带什么", "用卡牌界面、包中道具和实际难度选择。", [
        ("捡到一个没试过的物品，包里还有熟悉的那件。下个事件前你想怎样准备？", "NEWS ACH RUN",
         [("先看看新物品，想体验不同选择", "i"), ("继续带顺手的，把已有进度保住", "g")]),
        ("这趟城堡已经补了些项目，你想选新开的骑士难度吗？", "NEWS STORE",
         [("开骑士难度，看看自己已练到哪", "k"), ("留在熟悉的难度，多看一回事件", "s")]),
        ("刚回公会，可以先整理这位英雄的基础装备，也能再出发。你准备怎么排？", "ACH STORE",
         [("整理好基础装备再选地图", "b"), ("先选地图，看看下一局出现什么", "w")]),
    ]),
    ("有没有人一起走", "本地同屏或单人选择，全部免联机门槛。", [
        ("手柄够用，朋友也在旁边。这回开同屏，还是自己走一次？", "STORE DEV COOP",
         [("一起开，想看两人碰到同一张事件卡", "o"), ("先一个人跑，按自己的节奏选路", "r")]),
        ("单人跑完一段老地图，还想开一回。你现在会改哪项？", "STORE RUN",
         [("换位英雄，看另一套起点是什么", "i"), ("接着用这位，想把路走得再熟点", "t")]),
        ("三四个人同屏看见骰子事件，画着各人的头像。你更愿意先怎么选？", "NEWS COOP STORE",
         [("先问同伴想看哪条结果", "o"), ("自己先读卡片，把几个结果弄明白", "p")]),
    ]),
    ("哪段故事再多看一眼", "聚焦本体不同时间的故事入口，给没见更新角色留基础选项。", [
        ("选关时比利·桶那条森林路刚能走。你选它还是重开熟悉的任务？", "NEWS STORE",
         [("去看森林里史莱姆船长的出场", "s"), ("回一条旧任务，继续养已经熟悉的英雄", "g")]),
        ("已经走过森林，河面那场新遭遇也能玩了。你想先去哪？", "NEWS DEV",
         [("去河面看看橘子顶在头上的新角色", "a"), ("回森林，看看这次事件会不会换一批", "i")]),
        ("出城前能接下一趟公会任务，城里还有没停留过的地方。你先往哪儿？", "DEV STORE RUN",
         [("先接下一趟，想知道主故事怎么发展", "s"), ("在城堡多逛一处，再看菜单", "w")]),
    ]),
    ("当局要追什么", "用已发布本体选择比较升级、玩地图和分配时间。", [
        ("路上出现一张带新特效的卡，地图另一侧也有熟悉的图标。先选哪条？", "NEWS MAP",
         [("看看新特效背后的事件会怎么走", "i"), ("走熟悉的一边，把这局进度接上", "q")]),
        ("第一次整修城堡后还能选地图，你会先去哪？", "STORE DEV NEWS",
         [("回眼熟的地图，看看调整后有区别没", "f"), ("去没走过的地图，先看新的场景", "w")]),
        ("刚通过一趟，公会还有一项初始装备可提升。想留下一次什么体验？", "STORE ACH",
         [("花材料，把这个英雄继续养起来", "g"), ("保留材料，先给下一位英雄试开一局", "i")]),
    ]),
    ("想起公会什么", "回顾城堡、故事和入门阶段的人物印象。", [
        ("回想第一回走出英雄公会时，哪样更让你记得住？", "STORE DEV RUN",
         [("选的角色从小人物开始的样子", "r"), ("第一次遇见随机事件时的意外", "w")]),
        ("玩过几次之后，回城堡看见修好的东西，什么最有满足感？", "STORE NEWS",
         [("一格一格整修，有了自己的顺序", "y"), ("看到自己的角色一趟趟开始成长", "g")]),
        ("想起公会还有新人这个设定，哪段最愿意再看？", "STORE DEV",
         [("不同英雄刚来时的身份", "s"), ("一位常用英雄慢慢站稳的过程", "g")]),
    ]),
    ("卡片背后的人和场景", "从随机故事、人物造型和选择反馈中回顾。", [
        ("最记得哪次随机事件？是读卡片的时候，还是选完看到结果？", "STORE NEWS MAP",
         [("读到精灵或奇怪旅店主人时", "s"), ("骰子停下，看见选项真的有结果时", "f")]),
        ("碰到过史莱姆船长的话，这段更留住你的是什么？", "NEWS",
         [("他戴着船长身份出现在森林里的反差", "a"), ("听说一个人变成史莱姆的离奇缘由", "s")]),
        ("想起第一趟森林地图，当时的什么体验最想重来？", "STORE RUN DEV",
         [("走一格就出来一个可能没见的人", "w"), ("童话式森林和角色一起出现在画面上", "a")]),
    ]),
    ("单人和同屏留下的印象", "在明确条件下表达社交、早期练习和相处。", [
        ("回想一起玩时的卡牌事件，最想留住哪一类记忆？", "STORE COOP NEWS",
         [("几个人停下来商量掷不掷骰", "o"), ("骰子落下，所有人一起看到发生什么", "f")]),
        ("单人一路做到回城堡，你最认得自己怎么变熟的吗？", "STORE RUN DEV",
         [("终于能读懂地图上几种事件", "p"), ("老角色上手顺，进度也更稳", "t")]),
        ("回想常选的那位英雄，你比较记得什么？", "STORE NEWS DEV",
         [("他从哪个身份进公会", "r"), ("他让一些场景出现自己喜欢的节奏", "g")]),
    ]),
    ("下次想重开哪类局", "用实际同版角色/关卡与城堡选择做收尾。", [
        ("再开骑士团这一趟，你最想补的是哪一件？", "STORE DEV NEWS",
         [("换一位之前没用过的角色走同张图", "i"), ("挑没见过的几张事件卡多看看", "c")]),
        ("要在城堡和地图中间选一个最想重来的片段，你选哪个？", "STORE DEV",
         [("把城堡渐渐修起来的过程", "g"), ("一张地图因为事件不同，走出了又一趟故事", "s")]),
        ("如果再玩一局同样的任务，你最愿意为什么重来？", "NEWS STORE MAP",
         [("沿着符合自己习惯的路，做得更顺", "t"), ("走另一岔路，看看那个事件能选什么", "w")]),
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
            'interpretation_boundary': "回答只描述虚构游戏里的玩法偏好与回忆。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.knights-of-braveland", "骑士团战", ["steam-1253610"],
    "Tortuga Team Steam App 1253610 Windows 正式本体。英雄公会、城堡历次整修、角色、局内卡牌事件、地图和单人／本地同屏。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("2023-02-16，Windows 公共构建 26320052（2026-10-30）。官方简繁中文界面、字幕。",
           "采用 2026 年正式本体更新，包含史莱姆船长、河面 Awawadon、地图天赋图标和难度选项；默认为原有公会、城堡和事件，付费角色包、同系列回合战略作品与移动版不参与。",
           "同屏只出现于可选情境，且本体单人即可完成全卷。题面不详写现实武器、伤害或行军。",),
)]
