from question_authoring import SIGNALS, pack


PREFIX = "HAZ484"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "风雷工作室 Steam 官方简中页", "https://store.steampowered.com/app/787850/?l=schinese", "official_store", "Windows 正式版，母亲留下的别针、咕咕探索、队友、料理、地图及三档难度。", "只用续篇本体；不把别针相关的现实技能带入。"),
    reference("version", "公开正式分支", "https://steamdb.info/app/787850/depots/", "community_reference", "Windows public 16497022、正式发售。", "区分抢先体验。"),
    reference("current", "制作组 1.94 补丁", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1784506359163463", "official_documentation", "存档可滚到第99个、迷踪道和草原地洞地图、俄撒图东口。", "不猜确切存档方式以外的行为。"),
    reference("map", "制作组俄撒图市集和地图更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4706851091190327119", "official_documentation", "俄撒图 NPC 可聊、塔萨拿姆可点击地图、大小地图可切换。", "只使用已实装更新。"),
    reference("merch", "制作组 1.85 商人更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4588629064106607416", "official_documentation", "商人菜单和卖场，符合 PC 移动。", "不硬套章节外货品。"),
    reference("late", "制作组后续章节与功能更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/5151600576601542347", "official_documentation", "俄撒图商人与普通支线，后段地图名称。", "不写潜入或格斗方法。"),
    reference("chap", "Steam 玩家小乞丐的正式 PC 章内记录", "https://steamcommunity.com/sharedfiles/filedetails/?id=2813319459&l=schinese", "firsthand_gameplay", "第2章风车路羊、祈神庙、雅雅、小吉与菜菜可；第3章喵吉克/卢比特，第7章营火瓦因，第16章找贝笛。", "仅用普通对话、收集和店铺。"),
    reference("cups", "Heroine HELP 正式 PC 圣杯说明", "https://steamcommunity.com/sharedfiles/filedetails/?id=2852913748&l=schinese", "official_documentation", "密米尔、法特拉、哈琵雅之杯以及第二至第五章的实装地点。", "不需要背具体加值或走法。"),
    reference("difficulty", "Heroine HELP 官方 PC 游戏难度", "https://steamcommunity.com/sharedfiles/filedetails/?id=3241400788&l=schinese", "official_documentation", "轻松、标准、恶梦；可以到标题设置切换。", "不声称在场景内无须菜单即可随时切换。"),
    reference("task", "Heroine HELP 官方任务提示", "https://steamcommunity.com/sharedfiles/filedetails/?id=3241387596&l=schinese", "official_documentation", "暂停菜单右下有任务位置，短时通知可回来查看。", "只取 UI。"),
    reference("settings", "Heroine HELP 官方 PC 界面显示", "https://steamcommunity.com/sharedfiles/filedetails/?id=2916742569&l=schinese", "official_documentation", "状态效果可设完整、精简或隐藏，传送速度同样可调。", "不使用其他主机菜单。"),
    reference("play", "Steam 玩家 Tidduss 正式 PC 回访和烹饪", "https://steamcommunity.com/sharedfiles/filedetails/?id=2846160316&l=schinese", "firsthand_gameplay", "每章附近可留存档、昼夜回访变化、料理批量或一份及混沌选项。", "旧 EA 成就被移除，不写按成就漏洞或依赖早期游戏构建。"),
    reference("epic", "同正式 Windows 内容的官方简中成就说明", "https://store.epicgames.com/achievements/heroineanthem-zero2-scalescars-oath-314616?lang=zh-CN", "official_documentation", "漫游俄撒图、夏玛的自言自语和普通收集细节。", "只作 Steam 实机场景的中译交叉核证。"),
]


SLOTS = [
    ("俄撒图先逛哪一处", "在早期实际场面用人、地图和目标形成清楚取舍。", [
        ("头一回穿过俄撒图市集，小吉就在路边。你准备怎么逛？", "chap map",
         [("跟小吉聊聊，再过市集", "o"), ("先穿过去，看要去的祈神庙", "g")]),
        ("走到风车路，旁边有一群羊。你打算先做什么？", "chap",
         [("点点看那只看起来不太一样的羊", "i"), ("继续往草原走，先办自己的事", "q")]),
        ("初到胸肌酒馆，夏玛有一段自言自语。接下来你会怎样？", "chap epic",
         [("停一会，把她的话听完整", "s"), ("继续逛酒馆，看看还有什么", "w")]),
    ]),
    ("带着咕咕的调查", "比较直接探索、伙伴探查和已知圣杯回头。", [
        ("路边有个不起眼的探索点，咕咕能帮忙。你怎么查？", "store",
         [("先让咕咕看看这个位置", "o"), ("自己先蹲下，试着探索", "i")]),
        ("第二话进入土波族秘密通道。你先做什么？", "cups chap store",
         [("先用咕咕找找附近有没有宝物", "c"), ("先走通这条路，回头再查", "g")]),
        ("到了塔萨拿姆，有岔路也有咕咕。你会怎么安排？", "cups store map",
         [("先看看地图，再选要查的路", "p"), ("在眼前这段让咕咕找东西", "i")]),
    ]),
    ("帮谁看哪段故事", "用确切角色、章节和实际交互决定时间。", [
        ("第二话在俄撒图城大道遇见雅雅母女。你更想做什么？", "chap",
         [("停下聊聊，看看能不能帮上忙", "o"), ("先去祈神庙，把正篇接下去", "g")]),
        ("第三话要去大空洞，喵吉克还在旁边。你会怎么安排？", "chap",
         [("再找喵吉克聊一次", "o"), ("先走，想看大空洞里有什么", "w")]),
        ("碰到卢比特，他还没说完别针的事。你怎么过这段？", "chap store",
         [("多问一句有没有见过这种别针", "p"), ("先把他的请求办完再回来聊", "o")]),
    ]),
    ("补给和工坊优先什么", "以城镇菜单中的游戏食谱、制作和素材形成游戏特有选择。", [
        ("第一次到菜菜可的摊位，包里有点钱。你先想买什么？", "chap merch",
         [("找能让夏玛做新料理的食谱", "b"), ("先买眼下缺的食材", "y")]),
        ("烹饪菜单里只想先试一种做法。你怎么挑？", "play store",
         [("照已有食谱做一份熟悉的", "t"), ("试下混沌选项，看会出什么", "i")]),
        ("瓦因营火旁提起精致饰品。聊完后你先做什么？", "chap store",
         [("顺着这事聊，看看他还知道什么", "o"), ("看看手上素材够不够做别的饰品", "b")]),
    ]),
    ("把圣杯留到什么时候找", "用不同已可找到的章节收藏对照探索风格。", [
        ("第二话找到了密米尔之杯。你今天还会继续找别的杯吗？", "cups",
         [("继续找，看看地下路还能碰到哪种", "c"), ("先接着做夏玛这章的事", "g")]),
        ("经过土波族地巢，知道这里也有圣杯。你先做什么？", "cups chap",
         [("把适合探索的支路走一走", "w"), ("先认路，等想补收集时再回来", "y")]),
        ("现在第三话还没过完，想找一只杯。你先追哪种？", "cups",
         [("去留心能增加气力的哈琵雅之杯", "b"), ("去留心能加生命的密米尔之杯", "q")]),
    ]),
    ("大地图还是眼前这段", "以明确地图特色和任务界面测视觉规划、探索。", [
        ("回到游戏，忘了夏玛当前要去哪。你先打开什么？", "task map",
         [("先看暂停页右下的任务地点", "q"), ("先切到大地图找自己在哪", "y")]),
        ("塔萨拿姆刚解锁。你更想怎么认路？", "map cups",
         [("开大地图先弄清这块在什么位置", "y"), ("留着小地图，先跑一段看看", "w")]),
        ("回访俄撒图，天色和第一次来时不同。你会怎么逛？", "play chap",
         [("先看看店边和路的人有没变化", "o"), ("先去自己记得的主线地点", "r")]),
    ]),
    ("把设置调顺手", "从确切 1.94 PC 难度、状态呈现、移动选择开始。", [
        ("第一次挑难度，你最想怎么开局？", "difficulty store",
         [("用轻松，从夏玛的故事看起", "s"), ("用标准，体验默认的关卡节奏", "t")]),
        ("状态图标有点多，你打算保留哪种显示？", "settings",
         [("留完整显示，好核对变化", "p"), ("改精简，画面清楚些", "y")]),
        ("已经用过几次传送，看到速度还能改。你会怎么调？", "settings",
         [("改快一点，早点到要去的地方", "f"), ("留默认，按原来的节奏玩", "h")]),
    ]),
    ("走前要不要停一下", "比较留档、提前看支线和准备。", [
        ("一章刚开始，手上还有前章档。你会怎么存这次？", "play current",
         [("留一份新档，想回来就能回", "y"), ("沿用目前的档，接着往前玩", "g")]),
        ("第二话打算离开俄撒图聚落了，你最后在哪儿停？", "chap epic",
         [("去听听可能漏掉的夏玛自语", "c"), ("先去下个场景，看看旅程会到哪儿", "w")]),
        ("第七话回西塔，两位角色就在存档点旁边。你先怎么做？", "chap",
         [("先存下这段位置", "y"), ("先过去聊聊西塔的故事", "o")]),
    ]),
    ("记得初到俄撒图时什么", "用市集、羊、母女等早期实际画面形成替换。", [
        ("若只能重看俄撒图一段，你留哪段？", "chap map",
         [("市场里能和小吉聊几句", "o"), ("去风车路第一次见到成群的羊", "a")]),
        ("回看夏玛到俄撒图的理由，你更记得哪点？", "store",
         [("她只带着母亲留下的别针", "p"), ("她想找到母亲说过的那个人", "o")]),
        ("想起胸肌酒馆附近，你先记起什么？", "chap",
         [("菜菜可的摊位和食谱", "b"), ("夏玛一边走一边说的话", "s")]),
    ]),
    ("还想记住谁的事", "用已落地的同伴、普通支线和物件作情感回顾。", [
        ("早期跟着夏玛走，你先想起咕咕哪一面？", "store",
         [("在身边听夏玛说话", "o"), ("跟她到处找容易漏掉的地方", "w")]),
        ("想到第三话，你最想再听谁说话？", "chap store",
         [("去找喵吉克，再听一段旧事", "o"), ("听卢比特怎么讲那枚别针", "p")]),
        ("要选一个不是主线的忙，你最记得哪件？", "chap",
         [("和雅雅母女说话的时候", "o"), ("替晨曦草原的艾艾寻找贝笛", "q")]),
    ]),
    ("多玩了一会是为什么", "对照真实圣杯、料理、探索及成长反馈。", [
        ("第一次在地下找着一只圣杯，你先想起什么？", "cups",
         [("往岔路多走，果然有东西", "w"), ("看到角色数值因此涨了一点", "f")]),
        ("回想食谱刚学会时，哪件事让你更想继续试？", "store play",
         [("发现现有材料能配合做出新东西", "i"), ("做出第一份够用的便当", "b")]),
        ("想起游戏里自己设置了一样功能，你更记得哪种效果？", "settings task",
         [("少些状态图标，画面更整齐", "a"), ("传送快一些，回到要去的地方", "f")]),
    ]),
    ("想从旧档回来哪里", "以实际回访、声画和旧档选择做经验回顾。", [
        ("想起这作的音乐，你最记得它怎么出现？", "store",
         [("配合对白和插画的时候", "a"), ("进新场景时，想听它会怎么变", "w")]),
        ("如果打开上一章的存档，最想回去做什么？", "play chap",
         [("继续读跳过的一段普通对白", "s"), ("看看当时从没去过的支路", "w")]),
        ("提到夏玛，你更愿意重看她哪段日常？", "epic chap store",
         [("在俄撒图边逛边自言自语", "h"), ("跟咕咕边找东西边走下去", "o")]),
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
            'interpretation_boundary': "题面限夏玛、咕咕、普通地图和对话、图形界面、烹饪游戏数据和圣杯收藏。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.heroine-anthem-zero-2", "圣女之歌ZERO 2：鳞痕誓约", ["steam-787850"],
    "风雷工作室的 Steam Windows 正式版《圣女之歌ZERO 2：鳞痕誓约》（App 787850，2022-02-22，公开 Build 16497022 / 1.94）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("不纳入前篇、两作合辑中的前篇、已移除抢先体验奖励、付费着装或非普通剧情。",
           "俄撒图坊市和初次去地下的场景贯穿各槽早期替换，后章题明确标明内容。",),
)]
