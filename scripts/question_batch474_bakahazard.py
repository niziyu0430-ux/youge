from question_authoring import SIGNALS, pack


PREFIX = "BAKA474"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "简中 Steam 官方商店", "https://store.steampowered.com/app/2857730/Bakahazard_12/?l=schinese", "official_store", "Windows 合辑由独立启动项选择两代，早点高中、共同市、避难所和超空间。", "不以三部曲购物捆绑决定本体内容。"),
    reference("version", "Windows 公开分支及支持功能", "https://steamdb.info/app/2857730/depots/", "community_reference", "Windows 与默认发行 Build 20919857。", "仅用于确定发行范围。"),
    reference("config", "Steam 两个应用内启动项", "https://steamdb.info/app/2857730/config/", "community_reference", "核 App 内两个分别可启动的游戏。", "不把启动项目当成应用号。"),
    reference("index", "开发者的 Steam 合辑新闻", "https://steamcommunity.com/app/2857730/allnews/?l=schinese", "official_documentation", "发行公告、任务菜单提示、补丁与另发第三代。", "仅合辑发行与补丁。"),
    reference("oct4", "开发者补丁：公园、女寝、博物馆", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6350729003495874483", "official_documentation", "一代公园后门提示、女寝 406 鸡蛋、地图、玩前必读；二代博物馆玄关、QQ 与 nobi 对话、通关后 NPC。", "只使用确认过的普通场景，题干不包含旧版报错。"),
    reference("oct4b", "开发者补丁：博物馆钥匙和零二号说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6350729003497619320", "official_documentation", "二代有博物馆的寝室钥匙、背包和零二号的魔法加护说明。", "不宣称钥匙可以直接从背包消耗。"),
    reference("oct5", "开发者补丁：二代编队界面及结局", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6350729003501234845", "official_documentation", "二代有编队空位、上城区、坏结局 NPC；一代的实验室触发剧情。", "不写触发坏结局的方法。"),
    reference("oct6", "开发者补丁：数学办公室2和教学楼1", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6350729003505057602", "official_documentation", "一代数学办公室2、下水道文档、地铁出口、警局门口灯光；二代第五章有早点高中、教学楼1及可调难度。", "不要求玩家跳过关卡。"),
    reference("oct8", "开发者补丁：二代编队", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6350729003512117586", "official_documentation", "二代可以打开编队界面，未调整队伍不耗回合。", "题目只问菜单内选择，不问战法。"),
    reference("oct20", "开发者补丁：二章花坛和五章共同市", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6212244583186511955", "official_documentation", "二代二章花坛及方向提示、共同市第五章酒吧地图。", "不写位置绕行或互动故障。"),
    reference("market", "官方画面：找三个孩子", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2857730/ss_5b0f6fadd79c93179049983271406c309ed449fb.1920x1080.jpg", "official_documentation", "货架之间，NPC 委托寻找三个孩子。", "仅虚构的找人委托与像素背景。"),
    reference("supply", "官方画面：补给券与房间", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2857730/ss_cfe9ebc143f03392c4b3a0f240d90844abdb6474.1920x1080.jpg", "official_documentation", "室内画面右下角有补给券计数，队伍角色站在一起。", "不推断道具价格或具体用途。"),
    reference("nobi", "官方画面：nobi 与两队会面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2857730/ss_29f8d9647b24d0a24ac79cc53138e76b76fefcb8.1920x1080.jpg", "official_documentation", "nobi 的对白画面和其他人物像素排位。", "可对照二代公告确认 nobi 对话，不混三代。"),
    reference("space", "官方画面：超空间的 D", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2857730/ss_91692a88442a2ca5c3b04eccd573501e8fe634e6.1920x1080.jpg", "official_documentation", "D 的对白与浮在异空间的格子路和两只箱子。", "不猜箱中物件。"),
]


SLOTS = [
    ("第一次进游戏", "用同一个合辑的入口和新手资源，区分先熟悉还是直接玩。", [
        ("打开《逗比危机1+2》的 Steam 启动选项，你会先选哪一项？", "store config index",
         [("先从一代的早点高中看起", "s"), ("先开二代，碰到旧角色再补一代", "w")]),
        ("一代开着“玩前必读”，你会怎么过这一页？", "oct4",
         [("先弄清楚菜单怎么用再开始", "t"), ("先去早点高中转转，卡住再查", "f")]),
        ("进二代后第一次站到博物馆玄关，你准备先去哪？", "oct4",
         [("沿下一段走廊推进", "g"), ("先在玄关看看摆设和路口", "w")]),
    ]),
    ("跟提示还是搜场景", "在两代各自已知地图选择先找目标还是逛周围。", [
        ("一代左上角说去公园后门。已经到了公园，你往哪走？", "oct4",
         [("朝后门走，先把正事办了", "q"), ("从公园左路走一圈再去", "w")]),
        ("二代第二章走到花坛边，画面出现往回的提示。你会怎么走？", "oct20",
         [("顺着眼下的提示走", "g"), ("先在花坛附近看看，再接着走", "w")]),
        ("隔了几天才接着玩一代，正好站在公园路口。你先看什么？", "oct4 index",
         [("开任务栏，确认现在要去哪", "y"), ("先走一段，看能不能想起来", "i")]),
    ]),
    ("道具与路口", "用一次真实调查、一个钥匙或一件提示区分行动。", [
        ("一代逛到女寝406，看到床上有颗蛋。你怎么做？", "oct4",
         [("走过去调查那颗蛋", "c"), ("先看看这间寝室还有哪些角落", "w")]),
        ("二代在博物馆拿到寝室钥匙，接下来你先做什么？", "oct4 oct4b",
         [("在背包里确认道具名，再继续走", "y"), ("先把正在走的博物馆这段逛完", "w")]),
        ("D在超空间开口，旁边还能看到两只箱子。对白结束后，你留意什么？", "space",
         [("箱子那边是不是还有东西可查", "c"), ("先看D交代的事会把故事带去哪", "s")]),
    ]),
    ("队伍与设置", "选择用可见提示组织队伍，或先探索。", [
        ("二代打开编队，页面上有空位。你会怎么处理？", "oct5 oct8",
         [("先把准备带的人排好", "y"), ("保持原队，之后有需要再开", "f")]),
        ("二代第五章又回到早点高中。要继续前你手头有时间，会先做什么？", "oct6 oct8",
         [("开编队看看一路过来有哪些人", "y"), ("直接进教学楼看后续", "s")]),
        ("一代刚进学校，还不熟任务提示。你先试什么？", "store oct4",
         [("把任务栏和说明对一遍", "t"), ("照左上角的提示走一段", "g")]),
    ]),
    ("分配一次探索时间", "从地图、文档、钥匙选择具体的下一步。", [
        ("一代到了下水道，手边正好有文档。你怎么安排？", "oct6",
         [("先停一下，把文档读完", "p"), ("先看看档案室附近还有什么", "w")]),
        ("二代从博物馆玄关走到前走廊了。你会马上往下走吗？", "oct4 oct4b",
         [("先看看寝室钥匙写了什么", "p"), ("先走下去，看看走廊通向哪儿", "w")]),
        ("一代从地铁站出口出来时，你想怎么走这一段？", "oct6",
         [("先留意出口的灯光和街景", "a"), ("先去看下一段任务", "q")]),
    ]),
    ("对白和岔出的事", "比较当场看角色互动和照游戏进度往下走。", [
        ("一代走到数学办公室2，剧情刚触发。你怎么过这段？", "oct6",
         [("慢点看，先弄懂几个人在说什么", "o"), ("早点看完，想知道接下来去哪", "g")]),
        ("二代听见QQ误把nobi当保安。你会怎么过这段？", "oct4 nobi",
         [("逐句看两人怎么接话", "h"), ("接着往后看认错人会引出什么", "s")]),
        ("货架旁的老婆婆请你找三个孩子。你先做哪件事？", "market",
         [("先在当前房间转一圈", "w"), ("先把她交代的事看明白", "p")]),
    ]),
    ("新章节或存下旧处", "在存档、难度、重玩和新内容间衡量优先度。", [
        ("一代刚看到公园后门的指引，差不多该下线了。你怎么收尾？", "oct4 version",
         [("留个存档，下次从这里找", "y"), ("到后门看一眼再停", "g")]),
        ("二代走过博物馆，想把第五章的故事接下去。开玩前你先做什么？", "oct4 oct6 version",
         [("先看现在的设置难度合不合适", "t"), ("先走进第五章的早点高中", "s")]),
        ("一代在地铁出口，刚发现警局门口的灯光也很显眼。你想存在哪儿？", "oct6 version",
         [("就留在地铁口，下次还能看这一幕", "c"), ("走到警局门口再停", "g")]),
    ]),
    ("结尾附近还做什么", "对照前后段的可停可走选择，不要求两代通关。", [
        ("一代进了实验室。发现这里有剧情可看，你怎么过？", "oct5",
         [("把这场对话看完再走", "s"), ("先把这一段存下，留到下次慢慢看", "y")]),
        ("二代通关后的场景里还有人站着。你打算怎么收尾？", "oct4",
         [("再找几个人聊聊，听有没有新话", "o"), ("看到剧情结束就关掉", "q")]),
        ("一代女寝的大门开了。你进门后是接着逛，还是先停一下？", "oct4",
         [("继续看看走廊还有哪些房间", "w"), ("存一下，改天再逛这栋楼", "y")]),
    ]),
    ("想起哪张地图", "在可见画面中选个人记得最深的细节。", [
        ("一代的地铁出口，回想起来你记得什么？", "oct6",
         [("出口附近的灯光", "a"), ("走出地铁后又得接着找路", "w")]),
        ("想起二代第五章，你先想起哪处场景？", "oct6 oct20",
         [("进教学楼1那一段", "s"), ("共同市酒吧那张地图", "a")]),
        ("二代的博物馆让你更容易想起什么？", "oct4 oct4b",
         [("玄关往前走的长廊", "a"), ("背包里那把寝室钥匙", "c")]),
    ]),
    ("最记得谁说的话", "用各代能遇到的人物和叙事片段区分偏好。", [
        ("想起一代，你记得最牢的是哪段？", "store oct4 oct6",
         [("高中办公室突然起剧情", "s"), ("到公园时一点点认识地图", "w")]),
        ("回想二代QQ认错人的一幕，什么更有印象？", "oct4 nobi",
         [("QQ居然认成了保安", "h"), ("nobi跟这些人重新见上面", "o")]),
        ("你更容易想起哪件像素日常？", "market oct4",
         [("货架边的找孩子委托", "o"), ("一代寝室床上摆的那个鸡蛋", "c")]),
    ]),
    ("回忆自己最常用的手段", "问玩家实际用过的游戏内按钮。", [
        ("想起一代的公园，你是怎么找到事做的？", "index oct4",
         [("多看左上的指引和任务栏", "y"), ("常从另一条路走过去看看", "i")]),
        ("二代里你回想起来会先打开哪个界面？", "oct4b oct5",
         [("编队，看看现在跟谁同行", "o"), ("背包，想想刚拿的东西是什么", "c")]),
        ("两代都在同个 Steam 条目里。你第一次回去重玩时更想怎么开？", "store index config",
         [("从习惯的一代继续", "t"), ("回到启动选项，换另一代", "w")]),
    ]),
    ("哪种反差留得久", "回忆合辑以普通和荒诞互相衬托的单项体验。", [
        ("想起一代从早点高中走到下水道，你更想再看哪一边？", "store oct6",
         [("办公区像真的学校，里面却发生怪事", "h"), ("下水道里还能翻到文档", "p")]),
        ("二代有博物馆，也能回到早点高中。回想起来你更喜欢哪处？", "oct4 oct6",
         [("换个地方逛博物馆", "w"), ("再次回学校，看看还是不是原来的样子", "s")]),
        ("像素画面里，你更难忘哪件奇怪的小事？", "market space",
         [("有人在货架旁认真请你找孩子", "h"), ("超空间的路旁还放着两只箱子", "a")]),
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
            'interpretation_boundary': "题目只用游戏菜单、地图、道具、对话和像素剧情。没玩过另一代时，可以切到本槽其他题。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.bakahazard-1-2", "逗比危机1+2", ["steam-2857730"],
    "流比奈梦工厂的已发行 Steam Windows 合辑《逗比危机1+2》（App 2857730，默认分支 Build 20919857），同一应用各自启动初代与二代。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("每槽至少一题有明确的一代情境、至少一题有明确的二代情境。",
           "Steam 启动项并列逗比危机和逗比危机2，两项同属一个应用；另发的三代与旧独立版本不在此题包。",
           "场景依据合辑现有官方说明、更新公告与画面。窗内新闻如遇地区跳转，可用来源记录中的社区公告索引。",),
)]
