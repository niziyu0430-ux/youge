from question_authoring import SIGNALS, pack


PREFIX = "VILLAGE489"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "官方简体中文 Steam 商品", "https://store.steampowered.com/app/3934250/_/?l=schinese", "official_store", "彼津村、旧屋、庭院、种田畜牧、家具与村民、日夜特征", "仅 Windows 和原生内容"),
    reference("JPN", "日本一软件正式专题", "https://nippon1.jp/consumer/honogurashi/", "official_documentation", "日本发布日期、主线开场、小村规则和安心模式", "按简中统一人名"),
    reference("NEWS", "1.32 官方 Windows 更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1850460852979302", "official_documentation", "简中词形和若干事件修复", "不认为新增事件"),
    reference("FR", "游戏实际初期面板和物品记录", "https://villageshade.wiki/guide/starter?lang=cn", "firsthand_gameplay", "第一季、床和存档、土地、浇水、工作台、草药与笔记", "不采用地图优化捷径或精确根数"),
    reference("FOLKS", "实际村民分阶段日常、送礼、事件", "https://villageshade.wiki/guide/affinity?lang=cn", "firsthand_gameplay", "聊天、礼物、饭约、看心数与居民具体喜好", "安心模式部分后阶有限定"),
    reference("PLOT", "基于简中任务文本的任务表", "https://kriscris.github.io/village-in-the-shade-guide/guides/progression/", "community_reference", "帷的仓库、六角要送的便当、彼津村村规和主线", "不用恐怖动作或结局步骤"),
    reference("FEST", "实机四季活动记录", "https://villageshade.wiki/guide/festivals?lang=cn", "firsthand_gameplay", "春赏花、夏庙会、广场评鉴和秋祭", "只要参加过才用"),
    reference("STAND", "琪娜娜实际店铺库存与解锁记录", "https://villageshade.wiki/shop/stall?lang=cn", "community_reference", "店面、季节种子、家具、家畜", "不用付费扩展"),
    reference("BANK", "村中的静谧田园和安心生活两种模式实测", "https://villageshade.wiki/guide/peaceful-mode?lang=cn", "firsthand_gameplay", "两模式共通生产、不同恐怖约束", "正式官方名称见 JPN 与简中公告"),
    reference("RANK", "实机作物和畜产品品质与品牌", "https://villageshade.wiki/guide/crop-quality?lang=cn", "firsthand_gameplay", "作物质量、图鉴、品牌", "不需要后期品牌经历"),
]


SLOTS = [
    ("庭院和破屋", "开局最先建立的生活支点", [
        ("村里给你一间旧屋和一片荒院。你日头底下先忙什么？", "STORE JPN FR",
         [("先弄出能种的一小块地", "g"), ("先把屋里住人的地方安顿好", "h")]),
        ("工作台和木箱都能搬，回屋就不再走游戏时间了。你更想把哪件事办了？", "FR STORE",
         [("把材料集中到工作台边", "y"), ("先摆屋里其他家具", "a")]),
        ("种下大头菜、能进村逛了。你多出来的一点时间会怎么用？", "FR STORE",
         [("找找村里几家店都在哪", "w"), ("和路上碰见的村民说说话", "o")]),
    ]),
    ("小农地和这一季", "季节、合适的土地、培育取舍", [
        ("杂货店里有大头菜种子，也有你这档没种过的菜。地只空出一小块，你放哪种？", "FR STORE",
         [("再种一茬心里有数的大头菜", "q"), ("换种没收过的菜", "i")]),
        ("一包种子写着更适合田垄，你眼下还有空的普通地。你怎么种？", "FR",
         [("先用手边空地种上", "f"), ("留着等有合适田垄", "y")]),
        ("这一季没剩几天。你还有一块空地，会把它留给什么？", "FR STORE",
         [("种来得及收的短季菜", "q"), ("留白，开新季再种", "g")]),
    ]),
    ("农产交付与生活", "第一笔出货和安排不同日常", [
        ("第一批大头菜刚收完，你的出货箱还是空的。你准备怎么分这点菜？", "FR STORE",
         [("多放些进出货箱", "g"), ("留几颗在自家箱里等用", "y")]),
        ("摊位已经能买普通家畜，这几天也要顾新一茬田。你把现有的钱花在哪？", "STAND STORE",
         [("先添一只家畜", "b"), ("先把手上的田照顾好", "y")]),
        ("今天农活做完，川边还能钓鱼。你想去哪？", "STORE FR",
         [("在村边钓一会儿", "h"), ("回屋看看能添什么家具", "a")]),
    ]),
    ("和谁熟起来", "具体村民、帮忙券和交流", [
        ("你拿到帷的帮忙券，今天也难得碰到六角。先去哪？", "PLOT FOLKS",
         [("先去帷的仓库", "q"), ("先跟六角聊两句", "o")]),
        ("六角拜托你把便当送给林。你手头正巧还留着准备出货的菜，先办哪个？", "PLOT FOLKS FR",
         [("先去找林", "o"), ("先把自家这批菜放进出货箱", "q")]),
        ("礼物挑好了，路上也碰到收礼的村民，今天只打算花一会儿。你怎么做？", "FOLKS",
         [("聊聊他今天在做什么", "s"), ("送出专门给他挑的东西", "o")]),
    ]),
    ("村里的别处", "地图、公开路口、游戏内探索", [
        ("忙完手头的事，在村里还有一段白天。你想先去哪里看看？", "STORE JPN FR",
         [("沿村子走走，看没去过的地方", "w"), ("直奔杂货店看下批货", "q")]),
        ("第一次去狐狸神社附近，任务还没要求你去那儿。你喜欢怎么玩？", "FR PLOT",
         [("有空了先去认认路", "w"), ("等用得上再专程过去", "q")]),
        ("彼津村开了琪娜娜的摊位，你家里也正准备放新的家具。你先做什么？", "STAND STORE",
         [("去找琪娜娜，看看新货", "w"), ("先在家摆摆已经有的东西", "a")]),
    ]),
    ("把日子安排开", "游戏内提醒、体力及日常节奏", [
        ("在杂货店看上一个配方，钱还差一点。你接下来怎么处理？", "FR",
         [("记进笔记，够钱再回来", "y"), ("先买当下能用的东西", "f")]),
        ("活力快见底，但今天的事还没做完。你偏向怎么结束一天？", "FR JPN",
         [("休息，剩下的明天办", "h"), ("在游戏里吃点东西，把活做完", "q")]),
        ("笔记提醒一件家具的材料齐了，你还留着些种子。手边有一段空闲，先做什么？", "FR STORE",
         [("到工作台把家具做出来", "b"), ("先把这一轮田安排好", "y")]),
    ]),
    ("节日和村里的规矩", "村规、游戏模式和节日有线索", [
        ("开新档时，模式可以选静谧田园或安心生活。你更想过哪种彼津村日子？", "JPN BANK STORE",
         [("用静谧田园模式，追追规矩后的故事", "s"), ("用安心生活模式，专心过日子", "h")]),
        ("林叫大家到广场去赏花，你手里还有没做完的农活。你先做什么？", "FEST STORE",
         [("先过去和大家赏花", "o"), ("先把田里这点事收个尾", "q")]),
        ("季末评鉴会要开始了。有能带去的作物，也可以留在家接着经营。你今天怎么过？", "FEST FR RANK",
         [("拿这季的收成去评鉴会", "k"), ("把时间留给自家农场", "y")]),
    ]),
    ("留些东西给以后", "居室、创建公开存档和记录的偏好", [
        ("第一晚已经能睡觉存档，屋里有了个能睡的地方。多出来的一小会儿你做什么？", "JPN FR PLOT",
         [("先睡下，把这一天存下来", "q"), ("再调整一下屋里的布置", "a")]),
        ("木助有一个你想做的工程。眼下材料没齐，你先忙什么？", "FR PLOT",
         [("把工程记在笔记里", "y"), ("回屋把做得出的家具先做好", "f")]),
        ("买到种子和小摆件，回家时两样都带着。你先收拾哪边？", "STAND STORE FR",
         [("把田里等着的种子种了", "q"), ("把新摆件放到看得见的位置", "a")]),
    ]),
    ("记得住的头几天", "回顾第一次住进陌生村子", [
        ("想起第一次到了彼津村，什么画面最先回来？", "STORE JPN",
         [("那间还没收拾的旧屋", "a"), ("村民问愿不愿意为村子做事", "s")]),
        ("头一茬菜从播种到收进手里，你更记得哪一下？", "STORE FR",
         [("空地上终于冒出第一片绿", "a"), ("头一批货能放进箱子拿去卖了", "g")]),
        ("头一次在村里过夜，你印象中更深的是哪一面？", "STORE JPN FR",
         [("小屋能慢慢收拾成自己的样子", "h"), ("彼津村还有些不明白的规矩", "s")]),
    ]),
    ("村民留下的印象", "同一个村里不同的互动反馈", [
        ("在彼津村玩到可以送礼，最容易记住什么？", "FOLKS",
         [("有人一收到就给了特别的反应", "o"), ("猜中谁喜欢哪样东西的感觉", "p")]),
        ("村民把帮忙券交给你，做过几张后你更记得哪块？", "PLOT FOLKS",
         [("活做完，清单少了一项", "q"), ("给他办事才知道的一点故事", "s")]),
        ("广场办活动那天，你更想跟人聊的是？", "FEST",
         [("在广场和谁说上了话", "o"), ("广场跟平常不一样的样子", "a")]),
    ]),
    ("一年过去一点点", "季节、天气、成品的反馈", [
        ("村里第一次换季，你留意到的先是什么？", "STORE JPN FR",
         [("树和路换了一副样子", "a"), ("种子得跟着换一批", "y")]),
        ("玩到开始给家具找位置，你更满意哪种变化？", "STORE FR",
         [("一推门就像自己住的地方", "r"), ("材料放好了，工作台用起来顺手", "y")]),
        ("农场有一点收成以后，什么变化让你愿意再玩一天？", "STORE FR RANK",
         [("有菜了，出货箱不再空着", "g"), ("还能试好几种没种过的东西", "i")]),
    ]),
    ("熟悉村子以后", "回顾模拟生活与暗调叙事", [
        ("白天在彼津村闲下来时，你更喜欢哪个小片段？", "JPN STORE FOLKS",
         [("到顺路的人家附近聊聊", "o"), ("沿水边看看有什么可钓的", "h")]),
        ("玩到能分清安稳日常和村里那点怪气氛时，哪边最让你想接着玩？", "JPN STORE BANK",
         [("惦记哪条规矩还没解释", "s"), ("想看看明天的田和小屋", "h")]),
        ("你想让没玩过的人看看自己的存档。会先带他看哪边？", "STORE JPN FR",
         [("我从荒地弄出来的院子", "b"), ("彼津村好看的那段路", "a")]),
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
            'interpretation_boundary': "村名按官方简中彼津村。涵盖静谧田园和安心生活两种开局模式；恐怖剧情与特定居民后续条件只用于明确题意并有普通替换；不要求数字豪华版、外部攻略或现实采掘狩猎。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.village-in-the-shade", "静谧田园", ["steam-3934250"],
    "Steam App 3934250，《静谧田园》（Village in the Shade／ほの暮しの庭），Nippon Ichi Software 单人原生 Windows 本体。Steam 发行日 2026-07-29，日本官方单独列当地 2026-07-30，Steam 公开版 1.32（Build 26775982，2026-11-25），已含简中与免费更新。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("题里的睡觉、钓鱼、种地、活力、花季和受村规约束的晚上均指游戏模拟。",
           "优先使用基础模式共有事物、官方词形、实测记录，后更新宠物品种、土地数量、恐怖场景具体机制无需体验。",),
)]
