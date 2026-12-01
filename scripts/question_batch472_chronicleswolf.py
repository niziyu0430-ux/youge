"""Chronicles of the Wolf, released Windows Metroidvania by Migami Games.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CHRONICLESWOLF_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "PQube 在 Steam 的正式简中 PC 商品",
           "https://store.steampowered.com/app/2371890/Chronicles_of_the_Wolf/?l=schinese",
           "同 App 官方简中名、正式发布日期、马泰奥·隆巴多、热沃当、当地人和互通地图。",
           "原生 Windows 单人正式版"),
    source("OUT", "PQube 正式发售公告",
           "https://pqube.co.uk/news/chronicles-of-the-wolf-is-out-now/",
           "玫瑰十字教团最后一位学徒、热沃当、动态昼夜、插画、旁白、多个结局与客串 Bloodless。",
           "全价正式本体，不要求其他作品"),
    source("DEV", "Migami/PQube 正式公告和开发组访谈",
           "https://steamcommunity.com/app/2371890/allnews/",
           "正式补丁支持键盘与手柄，Apcher 城堡、医院关卡与结局。开发团队介绍吉他、鼓和合成键盘等原声。",
           "采用发布后的实装版"),
    source("EARLY", "原版 PC 逐项实录 暗夜、两地图与日记",
           "https://www.youtube.com/watch?v=p4TFptVpIfc",
           "28:13 夜间推车商人，38:22 西部地图，1:04:33 医院背包、地图、移床谜题及玛丽安日记。",
           "同一原生 PC 游戏实录；只取观察与虚构游戏选择", "firsthand"),
    source("JUMP", "原版 PC 全流程录像 二段跳及路线图",
           "https://www.youtube.com/watch?v=5CTEwTz8Hw4",
           "33:59 路点和西部热沃当地图，53:35 玛丽安日记，55:29 银羽二段跳。",
           "用于核主线普通进度和实际道具", "firsthand"),
    source("ZH", "简体中文正式版实际通关录像",
           "https://www.bilibili.com/video/BV1LcbDzdEkw/",
           "第一部分滑铲，第二部分二段跳，第三部分雾之城；各为游戏中的真实能力及场景。",
           "正式版本实际展示", "firsthand"),
    source("TARGET", "正式游戏成就公示",
           "https://steamcommunity.com/achievements/2371890",
           "结局 A–E、地图探索、收集全装备、怪物图鉴与 Boss Rush。",
           "后期仅可换替代，无需特定结局"),
    source("AUDIO", "发布者官方对应游戏原声曲目",
           "https://store.steampowered.com/app/3795940/Chronicles_of_the_Wolf_Soundtrack/",
           "达恩斯村、存档雕像、教团大厅、湖面昼夜主题的曲名。",
           "用于核本体有这些地点和配乐，不要求购买原声"),
    source("VILLAGE", "原版村庄小女孩对话图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2371890/ss_fad5eb8aa6b9cfd864f85392faa022449b324230.1920x1080.jpg?t=1792143391",
           "石墙藤蔓、村民和一位夜里去树林摘果子的女孩。",
           "Steam 正式本体 PC 图，只取可见场景和 UI"),
    source("WALL", "原版暖红天色的古墙图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2371890/ss_a0ac0f0bb479d06453e42f78b69f007c6e3aa5a9.1920x1080.jpg?t=1792143391",
           "红色天穹、草和爬藤的半截石墙。",
           "Steam 正式本体 PC 图，只取可见场景和 UI"),
    source("SHOP", "原版 Darnes 道具商店",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2371890/ss_1b142d4f4a619ef2b96b80d3bcf7d1d247a81ff3.1920x1080.jpg?t=1792143391",
           "显示高级药水、低价药水、携带栏和北部热沃当地图的标价。",
           "Steam 正式本体 PC 图，只取可见场景和 UI"),
    source("BOAT", "原版夜湖船只",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2371890/2cf5acb44b44017ba4db6d2a0a8f5695304a8af5/ss_2cf5acb44b44017ba4db6d2a0a8f5695304a8af5.1920x1080.jpg?t=1792143391",
           "夜间可见湖、岸树、木船与码头。",
           "Steam 正式本体 PC 图，只取可见场景和 UI"),
    source("GHOST", "原版岩洞与女性幽灵",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2371890/78f0de308cf511ff9347eb6a840ab343a0b3b64a/ss_78f0de308cf511ff9347eb6a840ab343a0b3b64a.1920x1080.jpg?t=1792143391",
           "女性幽灵、发光回复效果与两层岩壁。",
           "Steam 正式本体 PC 图，只取可见场景和 UI"),
    source("CANDLE", "原版夜中亮门小屋",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2371890/391cc3a6d84465d47e0d77ba95b1d52b4bfd2b7d/ss_391cc3a6d84465d47e0d77ba95b1d52b4bfd2b7d.1920x1080.jpg?t=1792143391",
           "夜里的烛台、木屋门和门旁当地人。",
           "Steam 正式本体 PC 图，只取可见场景和 UI"),
]


GROUPS = [
    ("当地人说了什么", "看对话或把注意力留给地图", [
        ("女孩的果子", "女孩说夜里去树林摘果子，你接下来想做什么？",
         [("留下听她讲完，想知道她后来见到谁", "s"), ("先逛村子，之后想沿她说的地方看看", "w")], "VILLAGE"),
        ("烛屋门口", "夜里看见亮着灯的屋子，门边还有人。你先去哪？",
         [("走近和门边的人说几句", "r"), ("先进亮着灯的门，看看屋里是什么", "w")], "CANDLE"),
        ("想接旁白", "开篇旁白讲完玫瑰十字教团，你会直接往前吗？",
         [("先想想刚说的马泰奥来历，再接着走", "s"), ("直接往前，边走边熟悉这个世界", "q")], "OUT"),
    ]),
    ("商店里怎么花游戏金币", "确认真正在 Darnes 同时可选的物品", [
        ("150金币看账面", "Darnes 商店里金币不够样样买，你先挑哪类？",
         [("买用得上的药水，继续走这条路", "management_status_review"), ("先留金币，攒够了想买北部地图", "w")], "SHOP"),
        ("同一家两个价", "商店里普通药水和高级药水都能买，你挑哪种？",
         [("选普通，把余下的金币留着", "management_status_review"), ("选高级，想腾出心思继续逛图", "pace_flexible")], "SHOP"),
        ("药水够了以后", "包里的药水暂时够用，钱也攒够买地图了。你怎么做？",
         [("买地图，这次想弄清北部都连向哪", "navigation_information_review"), ("先留钱，沿走得通的房间摸过去", "w")], "SHOP"),
    ]),
    ("刚解开的路往哪去", "选择新能力该去早期还是下一段", [
        ("银羽有了", "拿到银羽能二段跳了，你先去哪？",
         [("回刚才够不到的台子，试试能不能上去", "p"), ("沿前面新的路走，想先看看下一片图", "w")], "JUMP"),
        ("用新滑铲", "开头刚会滑铲，前头看见低矮处。你怎么走？",
         [("先试钻过去，看看能去到哪", "i"), ("先把当前房间另外一侧看完", "c")], "ZH"),
        ("进雾之城前", "雾之城的入口终于到了，你怎么安排这一段？",
         [("先进去看看城里的样子", "w"), ("回一趟前面的村子，还有东西想补", "c")], "ZH"),
    ]),
    ("先留住还是继续推进", "安排小地图探索和存档", [
        ("存档雕像", "路上遇到存档雕像，但新房间就在旁边。你怎么走？",
         [("先把这个进度存上，再往前", "game_recording"), ("先看新房间，回来再顺手存", "w")], "AUDIO"),
        ("西部地图初次打开", "刚拿到西部热沃当地图，你先关心哪一片？",
         [("先找没去过的门和岔路，回去填一点", "c"), ("找现在所在的位置，认好下一片怎么接", "navigation_information_review")], "JUMP"),
        ("回去还有什么", "在医院拿到东部地图，你接下来想去哪？",
         [("接着沿医院房间看下去", "q"), ("拿新图回去找以前没走过的接点", "w")], "EARLY"),
    ]),
    ("手头新东西先试哪样", "选择收拾、谜题和遗物", [
        ("医院有个背包", "在医院路上拿到背包，你接下来想做什么？",
         [("先看能带哪些东西，把补给慢慢收齐", "management_status_review"), ("先继续探医院，把新道具留给之后的路", "w")], "EARLY"),
        ("看医院的移床谜题", "医院移床的场景绕了两次，你会怎么试？",
         [("留在房里再摆一遍，想自己解开", "p"), ("先看看邻近房间，回来再试这个", "w")], "EARLY"),
        ("日记在手", "拿到玛丽安的日记，你接下来想在哪儿多待一会儿？",
         [("就在她出现的房间附近，再看看有什么", "s"), ("接着探医院，想看看再往里是什么", "q")], "JUMP"),
    ]),
    ("路上哪种气氛最值得停", "以昼夜、场景及视角决定进度", [
        ("夜湖小船", "夜里乘小船到湖对面，你会怎么接着走？",
         [("到岸先停一下，看湖面和码头", "a"), ("直接往岸里面走，想看看会遇见谁", "w")], "BOAT"),
        ("古墙红天", "看见古墙上红红的天空，你想怎么过这段？",
         [("慢几步走，看清连着的树和墙", "a"), ("沿路往前，想尽快看看地形怎么变", "w")], "WALL"),
        ("偏好昼夜", "傍晚过去，屏幕的光和气氛都变了。你会怎么做？",
         [("继续走，想看看夜里会多出什么", "w"), ("先回之前经过的地方，看它和白天有什么变化", "a")], "OUT"),
    ]),
    ("有一点时间的话先做什么", "调整进度、房间熟悉度与输入习惯", [
        ("还想跳一次的平台", "一小段台子一直跳不顺，你现在怎么选？",
         [("在这间房多跳几次，把落点练熟", "t"), ("换一条当前能走的路，之后再回来", "w")], "CN"),
        ("游戏键盘和手柄", "正式更新后键盘和手柄都可用，你先怎么选？",
         [("先用熟悉的那种，留心地图和剧情", "pace_flexible"), ("换另一种，在早期房间摸一下手感", "i")], "DEV"),
        ("到主要房间之前", "准备进下一片区域，背包还没看完。你先做什么？",
         [("先理一下补给，弄清什么能用", "management_status_review"), ("先进去踩一圈，回来再整理", "w")], "CN"),
    ]),
    ("选择这一轮的收尾", "视完成度收拾或继续探索", [
        ("刚探索一个城堡", "刚在城堡打开一条通道，时间只剩几分钟。你做什么？",
         [("沿新通道探一间，想知道下一片是哪", "w"), ("先回存档点，把开通的进度记住", "game_recording")], "OUT"),
        ("初见一个结局", "出第一个结局之后，下一次开游戏你会做什么？",
         [("再从这一线找漏的房间，还想看其他结局", "c"), ("先重玩开头一小段，把当时没懂的地方串起来", "s")], "TARGET"),
        ("遇到地图分叉", "早期地图有两条路能接。你打算先走哪边？",
         [("先查地图，去自己认得的一头多探一格", "navigation_information_review"), ("选没走的岔路，想看看里边是什么", "w")], "JUMP"),
    ]),
    ("谁让你继续走", "回顾人物的最深印象", [
        ("马泰奥还是学徒", "最初认识马泰奥的时候，你记得哪一点？",
         [("他还是教团学徒，得亲自证明自己", "r"), ("他走进当地传说以后，故事越讲越大", "s")], "OUT"),
        ("村里一个小故事", "回想村里和女孩的对话，你喜欢哪种细节？",
         [("知道她偷偷跑去树林，觉得这个人有来头", "r"), ("她讲几句话，就让画面之外的树林有了故事", "s")], "VILLAGE"),
        ("客串登场", "如果遇到客串的 Bloodless，最能记住的是？",
         [("认出来的那一刻，觉得这个世界一下多了连接", "c"), ("她在这作里面的神情和语气", "r")], "OUT"),
    ]),
    ("最认得哪片画面", "回顾本作鲜明的视觉与声音", [
        ("浮影与岩洞", "回想岩洞里的人影，你印象最深的是？",
         [("幽灵的颜色在石壁边一下显出来", "a"), ("在荒凉的地方又见到一个能帮忙的人", "r")], "GHOST"),
        ("那座湖", "夜里的湖，你最先想到什么？",
         [("水面很黑，船和码头很安静", "h"), ("从村子过来后，忽然能到对岸看看", "w")], "BOAT"),
        ("村和森林听起来", "在村庄和森林走过，哪种声音最容易认出来？",
         [("村庄的旋律，常回来就有熟悉感", "h"), ("夜里一换曲子，整个森林像变了样", "a")], "AUDIO"),
    ]),
    ("多探几格有何感受", "回顾探索的动力与节奏", [
        ("第一片西区", "记得点开西部地图以后做了什么，你最享受哪个？",
         [("原先认不出的地图慢慢连成完整的一片", "p"), ("再往外面走，总有个以前没注意的东西", "w")], "JUMP"),
        ("自己的二段跳", "银羽之后再回老地方，什么让你觉得值得？",
         [("以前只能看见的平台，这次确实上去了", "g"), ("才发现同一片地方还有新的路", "w")], "JUMP"),
        ("收藏的衣饰", "回想整理装备，你更喜欢哪种感觉？",
         [("各种稀有东西都能把缺的那块补上", "c"), ("角色用惯了一套，穿着它继续认识地图", "r")], "TARGET"),
    ]),
    ("下一次回哪里", "回想下一局最想重温什么", [
        ("再跑一个结局", "看过某个结局，你还想为什么重来？",
         [("以前没走过的结局，我想知道故事分在哪", "s"), ("地图各处还有空，想看看能补到多少", "c")], "TARGET"),
        ("给朋友看开头", "如果介绍《狼之编年史》，你最想给朋友看哪段？",
         [("开篇旁白和插画，先让他认识马泰奥", "s"), ("让他去第一个村子逛逛，看屋子和树林", "w")], "OUT"),
        ("想留第一幕声音", "如果再听一次开头，你更愿意听什么？",
         [("角色讲热沃当传说的旁白", "s"), ("从村子走进森林时换下来的背景音乐", "a")], "OUT"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CHRONICLESWOLFS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CHRONICLESWOLF_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="2025 年 6 月 19 日正式发布，题取主线前期与公开发行后的本体。晚期探索不是必答，也不需要原声带或付费内容。只问游戏世界内能力、路线、人物与外观。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="chronicleswolfsteam", title="狼之编年史", game_ids=["steam-2371890"],
    scope="Steam 2371890 原生 Windows 简中正式单人 PC 本体，取马泰奥、村民、区域地图、昼夜、遗物与多结局。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "原名 Chronicles of the Wolf 可作搜索。地名首用游戏正式简中用语，少量未确认简中专名仍用界面英文或明确泛称。",
    ],
    modes=[dict(id='default', label="狼之编年史 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
