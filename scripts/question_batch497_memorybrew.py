from question_authoring import SIGNALS, pack


PREFIX = "BREW497"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中本体介绍", "https://store.steampowered.com/app/4489930/_/?l=schinese", "official_store", "正式版、角色、遗忘主题、汤屋、神鬼职务、现代地府", "不沿用手游资料"),
    reference("LAUNCH", "暗箱制作完整游戏首发", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1842212951299119", "official_documentation", "8 月 27 日正式开张、六章", "仅本体，不采用组合包作品"),
    reference("DEV", "制作人正篇体验说明", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1841579228675751", "official_documentation", "本体单结局、商店自动熬汤、角色完整故事线、音乐", "进度只按条件写，无需抢第三章"),
    reference("HOT", "8 月 28 日正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1842212951302949", "official_documentation", "100% 出炉进度、家具、剧情音乐时播放器提示", "不重现以前故障"),
    reference("CLOSE", "8 月 29 日正式更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1842212951305477", "official_documentation", "打烊还能看收集、旁白音轨、设置静音", "不要求旁白全程配音"),
    reference("SCREEN", "PC 开场演出图", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/3187cb81e775822af57c4a6824eb46902abab16c/ss_3187cb81e775822af57c4a6824eb46902abab16c.1920x1080.jpg?t=1788156385", "official_documentation", "新任孟婆开场、地府横画卷", "不以图猜结局"),
    reference("POT", "PC 游戏孟婆特调和汤碗画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/ba36226c409e8372513f5de480448124d6d7916e/ss_ba36226c409e8372513f5de480448124d6d7916e.1920x1080.jpg?t=1788156385", "official_documentation", "汤碗教学、主辅调味分类、预计结果", "仅虚构操作，不照搬材料组合"),
    reference("CAB", "PC 游戏更衣画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/55cd09cc99fe994d89b131b5f516babe29887e54/ss_55cd09cc99fe994d89b131b5f516babe29887e54.1920x1080.jpg?t=1788156385", "official_documentation", "住处更衣、传统服装、切换和确认", "无后续规划皮肤"),
    reference("MENU", "PC 游戏住处菜单", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/118efe1abf85b1dbfac9a257853fb403fe8e17fa/ss_118efe1abf85b1dbfac9a257853fb403fe8e17fa.1920x1080.jpg?t=1788156385", "official_documentation", "住处、文献、商店、手机画面按钮", "不猜额外功能"),
    reference("PAPER", "PC 游戏酆都夜报画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/ff08f933f3ecb1cf9edbe03193c7f6260355d3dc/ss_ff08f933f3ecb1cf9edbe03193c7f6260355d3dc.1920x1080.jpg?t=1788156385", "official_documentation", "新闻报纸、剧情图文线索", "不对应现实新闻"),
    reference("FEED", "PC 游戏魂友圈画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/c944fa77297ba0c3753222fded80bc24be16c245/ss_c944fa77297ba0c3753222fded80bc24be16c245.1920x1080.jpg?t=1788156385", "official_documentation", "魂友圈虚构角色动态", "只看游戏内动态"),
    reference("REF", "PC 游戏文献画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/3b13616999de2b2d0c8b60a9810f4cf54ae80255/ss_3b13616999de2b2d0c8b60a9810f4cf54ae80255.1920x1080.jpg?t=1788156385", "official_documentation", "阴间百科、酆都夜报、汤品图鉴和收藏条目", "不假定未见栏目"),
    reference("STORY", "PC 官方画面：小孟娘望绪的试营业对话", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/8ef34701c2f0bd4b11bbc32dafc5f1f2aa06f726/ss_8ef34701c2f0bd4b11bbc32dafc5f1f2aa06f726.1920x1080.jpg?t=1788156385", "official_documentation", "小孟娘望绪失忆和早期接手汤屋", "望绪是新孟婆，旧孟婆另属剧情"),
    reference("CAP", "PC 官方角色工作资料画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4489930/a9de850fb1a5200966b253404911bad4c165b495/ss_a9de850fb1a5200966b253404911bad4c165b495.1920x1080.jpg?t=1788156385", "official_documentation", "人物角色资料、游戏内实习编辑和新台词", "角色剧情仅取明示"),
    reference("FIRST", "同一主作正式上线公告与多种实际来客", "https://www.bilibili.com/video/BV1G28X62EGH/", "official_documentation", "正式视频发售、客人与现代地府", "是代理宣传实拍素材，不要求看到站外视频"),
    reference("BUILD", "Steam Windows 正式分支", "https://steamdb.info/app/4489930/depots/", "community_reference", "Build 25936999", "不推断额外功能"),
]


SLOTS = [
    ("第一位客人把话放下", "对客人愿望的游戏内解读", [
        ("有客人只想忘掉电影被剧透的那一段。开熬前，你会先看什么？", "STORE POT",
         [("先从对话里确定他要忘的是哪种事", "p"), ("先翻汤谱，找看起来对得上的一碗", "y")]),
        ("客人说了一串事，选汤时只要对准其中一个愿望。你会怎么准备？", "STORE POT",
         [("回想他自己最强调的那句话", "o"), ("先看汤谱写这些回忆怎么分", "y")]),
        ("试营业就遇到奇怪的遗忘要求。准备下一碗时，你先做什么？", "STORE POT FIRST",
         [("看伙伴刚教的调汤步骤", "t"), ("再想一下客人真正要忘什么", "p")]),
    ]),
    ("跟会说话的汤碗学", "教程、调饮和结果信息", [
        ("汤碗刚教你认主料、辅料和味道。你先从哪块下手？", "POT",
         [("先按汤谱把这碗要的找齐", "q"), ("先翻几页，看看不同汤怎么区分", "p")]),
        ("预计结果还显示问号，旁边能翻汤谱。你想先做什么？", "POT REF",
         [("用已有的分类提示继续挑", "i"), ("先回去对一下汤谱里的要求", "y")]),
        ("两碗用料看起来有点像。你会先凭什么区分这次做哪一碗？", "POT REF STORE",
         [("看看要处理的回忆有什么不同", "p"), ("把各自的调配页对照一下", "y")]),
    ]),
    ("让汤出炉", "手调、自动选项和就地反馈", [
        ("炉子里这碗快完成了。你更愿意先关注哪边？", "POT HOT",
         [("盯着进度，等可以出炉", "q"), ("顺手确认预计结果对不对", "p")]),
        ("商店能买自动熬汤了。接下来你想用哪种方式调这几碗？", "DEV POT",
         [("自己熬，保留挑料的过程", "t"), ("用自动熬汤，把时间留给故事", "s")]),
        ("新汤选完料准备出炉。你这次主要想看什么？", "POT HOT REF",
         [("游戏给的汤名和结果", "f"), ("把它交出去以后客人怎么接话", "o")]),
    ]),
    ("在文献里找哪一页", "百科、报纸和汤品图鉴", [
        ("文献里有阴间百科，也有汤品图鉴。刚开店的时候你先翻哪页？", "REF MENU",
         [("翻百科，弄清来客提的名词", "p"), ("翻汤品图鉴，先认几个名字", "c")]),
        ("《酆都夜报》出现在眼前，你本来正要看下一段客人对话。你会先做什么？", "PAPER STORE REF",
         [("先读报纸，看地府刚发生什么", "w"), ("先接着看眼前的人", "o")]),
        ("打烊后还能开收集页。这会儿你更想对着哪类东西多看一眼？", "CLOSE REF",
         [("翻今天新见过的汤", "c"), ("回去找刚才没弄懂的一条文献", "p")]),
    ]),
    ("魂友圈里的熟人", "群像的日常交互模式", [
        ("回小孟娘住处后，屏幕上的魂友圈能打开，你还想看看文献。先开哪个？", "FEED REF MENU",
         [("开魂友圈看熟人说了什么", "o"), ("去文献看地府资料", "p")]),
        ("在魂友圈碰到熟面孔发动态。你更愿意关注哪一点？", "FEED STORE",
         [("这人离开汤屋以后还在忙什么", "o"), ("动态里还有什么原来没见过的设定", "w")]),
        ("看完一个客人的片段，回住处能开不同菜单。你先点什么？", "FEED MENU REF",
         [("看看魂友圈有没有动静", "o"), ("翻回汤品图鉴", "c")]),
    ]),
    ("替小孟娘收拾住处", "更衣、收藏和商店界面的真选项", [
        ("回屋以后已经能更衣，可继续换，也可留原样。你这次怎么选？", "CAB MENU",
         [("试穿更衣页展示的传统一套", "a"), ("今天留着原来的样子继续", "h")]),
        ("商店和收集都能看，眼下还没想好怎么花。你先点哪块？", "MENU REF DEV",
         [("开店里的商店看看以后想买什么", "y"), ("翻一下今天新收的东西", "c")]),
        ("看完更衣页，马上就能关掉回到住处。你会先怎么做？", "CAB MENU",
         [("在住处多看一眼换装的样子", "a"), ("看看接下来还有哪段故事", "q")]),
    ]),
    ("在开店和打烊之间", "体验配乐、继续和私人的节奏", [
        ("打烊了，汤屋安静下来。你更喜欢接着怎么做？", "CLOSE REF",
         [("打开收集页看看这一晚留下什么", "c"), ("继续看下一段剧情", "s")]),
        ("播放器已经能用，住处也能看文献。你这会儿先做什么？", "HOT REF MENU",
         [("放段游戏里已经收过的音乐", "a"), ("看刚收的阴间资料", "p")]),
        ("店里有一段剧情音乐，你可以按自己喜欢的声音设置听。你玩时怎么设？", "HOT CLOSE",
         [("留声音，听过场怎么演", "a"), ("调安静一点，专心读对话", "s")]),
    ]),
    ("到店以后先认什么", "人物读法和另一个可看来源", [
        ("望绪说起自己稀里糊涂接了这间汤屋。你会留心听哪边？", "STORY STORE",
         [("她对失忆前的事想起什么没有", "s"), ("她打算怎么跟到店的客人相处", "o")]),
        ("见到黑无常或马面时，你习惯怎么看这段？", "STORE CAP",
         [("先听这位客人想忘什么", "o"), ("先认一下对方在新地府的职务", "r")]),
        ("地府人物带着自己的职业出场，画面还有资料能翻。你会怎么读？", "STORE CAP REF",
         [("先读角色资料，再看他说的话", "y"), ("先顺着对白走，资料晚点翻", "s")]),
    ]),
    ("记住那间店", "开场、新老孟婆和现代地府", [
        ("第一次看到地府画卷，你最容易记住什么？", "SCREEN STORE",
         [("层层地府全画在一起的样子", "a"), ("新孟婆要在这样的地方开店", "r")]),
        ("试营业第一天，哪个部分更让你想继续玩？", "STORE STORY POT",
         [("想听今晚谁会进汤屋", "o"), ("想知道下次能熬成哪种汤", "b")]),
        ("想起小孟娘的开场，你更惦记哪件事？", "STORE LAUNCH STORY",
         [("她为什么不记得以前的事", "p"), ("她当新孟婆会碰上什么客人", "o")]),
    ]),
    ("忘的究竟是什么", "回想一碗汤的剧情第一现场", [
        ("第一位让你记住的汤屋客人，哪点更难忘？", "STORE POT",
         [("他偏偏想忘掉这么一件小事", "i"), ("听完才理解这件事为什么要忘", "o")]),
        ("玩过一次从听客人到选汤，你更享受哪一段？", "STORE POT",
         [("把诉求和汤谱对上的时候", "p"), ("看客人喝完以后如何接话", "s")]),
        ("回想制作一碗孟婆特调，什么最容易给你成就感？", "POT HOT",
         [("把名称和客人的回忆对上了", "p"), ("画面从预计结果走到可以出炉", "f")]),
    ]),
    ("现代地府的日常", "报纸、住处和人物服饰的真实细节", [
        ("游戏把旧地府的人画成一群上班的。哪一块更对你胃口？", "STORE CAP",
         [("每个神鬼如今还有自己的岗位", "i"), ("工作之外还会来店里聊点私事", "o")]),
        ("想起那台能打开魂友圈的设备，你更记得什么？", "MENU FEED",
         [("老故事里的人也会更新动态", "i"), ("小孟娘回到住处后的感觉", "h")]),
        ("你选过一次更衣。最想留下哪种印象？", "CAB STORY",
         [("传统样子和汤屋画风放在一起", "a"), ("这次打扮很像我自己心里的孟婆", "r")]),
    ]),
    ("给朋友留一段", "可接近的音乐与正式故事", [
        ("想让朋友知道《孟婆靓汤》是什么样，你会先讲哪幕？", "STORE SCREEN POT",
         [("小孟娘和汤碗在店里学怎么熬", "i"), ("第一个为怪愿望到店的客人", "s")]),
        ("玩过几个打烊时段，你多半记住了什么？", "CLOSE REF HOT",
         [("能把这晚的汤和资料翻一遍", "c"), ("住处就剩下画面和那点音乐", "a")]),
        ("主线越往后，旧孟婆失踪和小孟娘的记忆慢慢联系上。哪一面更让你想重看？", "STORE STORY DEV",
         [("两件事怎样从小线索接在一起", "p"), ("她听到真相以后的人情和心情", "o")]),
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
            'interpretation_boundary': "以开店、来客、虚构的孟婆特调界面、客人在台词里的回忆、屋内更衣、文献、魂友圈、酆都夜报、音乐为主。制作组说明本体单结局。题干不虚构剧情分支，也不要求试玩渠道、独立音乐 DLC 或未核实的后续新增衣装。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.memory-brew-tales-of-underworld", "孟婆靓汤", ["steam-4489930"],
    "Steam App 4489930《孟婆靓汤》（Memory Brew: Tales of Underworld），暗箱制作 OBSCURA 与 Gamirror Games 的原生简中 Windows 正式单人版。Steam 商店列 2026-08-26，制作方中国首发公告 08-27 中元节。核默认正式 Build 25936999（2026-10-14）。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("制作组选主打视觉小说，游戏内已实装的是调配、自动熬汤、店内 UI 等，题面不将它当成自由经营模拟或现实食疗。",
           "人物与菜单直接核对 Steam PC 画面。所有调汤选项只描述游戏 UI 和虚构记忆，预期效果不是现实承诺。",),
)]
