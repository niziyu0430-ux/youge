from question_authoring import SIGNALS, pack


PREFIX = "INQUIRY506"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中正式商品页", "https://store.steampowered.com/app/4258180/_/?l=schinese", "official_store", "Windows、临安县、茶食人、公堂、角色、美术、配音", "游戏规则和剧情不当法律史料"),
    reference("TRIAL", "发行方试玩停用及正式版公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832065502820087", "official_documentation", "正式版和已经停用的试玩，旧档可继承", "不要求用旧试玩"),
    reference("SCORE", "开发者章节评分公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1823825466502567", "official_documentation", "错误影响章节评级，档位 S 到 C", "实际正式版评分由实机图再次证实"),
    reference("PLAY", "本 App 中文正式版实玩记录", "https://store.steampowered.com/app/4258180/Inquiry_Counsel/?curator_clanid=45126697&l=schinese", "firsthand_gameplay", "沈笔生、钱包案、粮仓等五个场次、调查与出示、评级", "不提具体作案过程或真实取证方法"),
    reference("PROOF", "Steam 正式线索展示画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4258180/50381f504e0f4e15045035507da32de561633889/ss_50381f504e0f4e15045035507da32de561633889.1920x1080.jpg?t=1778631602", "official_documentation", "线索页、图标、解释、出示键", "不取柱子破裂细节作为行为指导"),
    reference("TEST", "Steam 正式公堂证词画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4258180/d94af28fdb5853f60156934a2ab5e62b48461c5b/ss_d94af28fdb5853f60156934a2ab5e62b48461c5b.1920x1080.jpg?t=1778631602", "official_documentation", "赵管事、公堂、左右箭头翻句和出示线索", "保持叙事选择"),
    reference("ASK", "Steam 正式调查对话画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4258180/99834cdddea6fba98f916532f8b378a127d6a967/ss_99834cdddea6fba98f916532f8b378a127d6a967.1920x1080.jpg?t=1778631602", "official_documentation", "确认剧情的选项与退出菜单、粮米条目", "避开实物处置流程"),
    reference("SPOT", "Steam 正式屋内调查画面", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4258180/aef79c5fadb27653896e9cf8a026bd09e07c8d50/ss_aef79c5fadb27653896e9cf8a026bd09e07c8d50.1920x1080.jpg?t=1778631602", "official_documentation", "粮仓可点标记、卷子、袋子、检视", "不是对真实地点取证"),
    reference("ART", "Steam 正式湖边人物与背景", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4258180/ae88bd57f57f0689f12cac96b7338ab7a95f5256/ss_ae88bd57f57f0689f12cac96b7338ab7a95f5256.1920x1080.jpg?t=1778631602", "official_documentation", "临安湖边与角色演出、场景美术", "不推导未展示剧情"),
    reference("BUILD", "Steam Windows 正式分支", "https://steamdb.info/app/4258180/depots/", "community_reference", "公开 Build 23055371", "不作为玩法解释"),
]


SLOTS = [
    ("沈笔生先查哪里", "按场面的实际按钮和一句话推进", [
        ("钱包失踪那章刚把事情交到沈笔生手里。你先关注哪边？", "STORE PLAY",
         [("点开场上的可查物件", "p"), ("先读找得到的那段对话", "o")]),
        ("调查画面的几个可点标记都在。你会先点什么？", "SPOT PLAY",
         [("先点离自己最近的标记", "q"), ("先看让我最好奇的那一处", "w")]),
        ("刚查到事情有点出乎意料，可继续点物件或读问话。你先做什么？", "SPOT ASK PLAY",
         [("看看旁边还藏着哪个标记", "c"), ("切去读人物怎么说", "o")]),
    ]),
    ("问话先选哪句", "同一实际菜单内可选话题", [
        ("粮仓那段能问“发生了什么”，也有“检查粮米”。你先点哪个？", "ASK SPOT",
         [("先听这位怎么说整件事", "o"), ("先看看粮米那一项写了什么", "p")]),
        ("进堂前还有一页问答。你怎样读比较顺？", "ASK PLAY",
         [("把每个选项挨个翻完", "y"), ("先读我刚起疑的那条", "p")]),
        ("一个人物刚说完，问话选单仍能打开。你通常先做哪件？", "ASK PLAY",
         [("看看这个人还有什么话题没问", "o"), ("翻线索，读读刚收下的东西", "c")]),
    ]),
    ("公堂的第一轮话", "箭头翻句和出示线索的实际选择", [
        ("赵管事开始陈述，界面能翻句，也能出示线索。你先做什么？", "TEST PROOF",
         [("先把他整段话读完", "s"), ("看到有疑问的一句先停下来", "p")]),
        ("第一次读到一句和手里的线索对不上。你眼下怎么处理？", "STORE TEST PROOF",
         [("打开线索页，核准再出示", "y"), ("继续翻后一句看他怎么说完", "s")]),
        ("左右箭头能让证词翻回前面一句。你通常怎么用？", "TEST PLAY",
         [("对两句话有疑问时回去读", "p"), ("顺着读到最后，集中回看", "y")]),
    ]),
    ("线索页里第一眼", "卷宗、说明和先出示哪一项", [
        ("线索展开后有图标和一小段说明。你先读哪边？", "PROOF",
         [("先看图标找熟悉物件", "a"), ("先读能对上证词的说明", "p")]),
        ("两件线索都像和眼前这句话有关。你会先想什么？", "PROOF TEST PLAY",
         [("确认这句话究竟在说哪一件事", "p"), ("先翻两份线索的文字差在哪", "y")]),
        ("卷宗刚添了一条东西，能回到公堂继续。你先怎么做？", "PROOF TEST PLAY",
         [("看清条目写了什么再回去", "y"), ("先听证人下一句，再回来查", "s")]),
    ]),
    ("章节得分算不算要紧", "评级与个人读法", [
        ("公堂上出示错会降这章评分。现在有两条线索拿不准。你会怎么做？", "SCORE PROOF PLAY",
         [("再读一下证词，确认过再选", "p"), ("先试我想到最自然的那条", "i")]),
        ("章节结算给了评级，案情也已经讲完。下一步你会干嘛？", "SCORE PLAY",
         [("把评级记下来，之后还想提高", "k"), ("先接后面另一件案子", "s")]),
        ("开始第一件案子时，章末会结评分。你希望这一章怎样过？", "SCORE PLAY",
         [("尽量把每次出示都弄准", "k"), ("跟完故事，先知道它怎样收尾", "s")]),
    ]),
    ("现场跳到堂内之前", "游戏流程，不涉现实取证", [
        ("粮仓画面有好几个框出来的点。你看完一个之后会先做什么？", "SPOT PROOF PLAY",
         [("继续把其他标记点完", "c"), ("打开线索单看新收的说明", "y")]),
        ("沈笔生刚把一段对话看完，页面又回到调查。你会先点哪边？", "PLAY ASK SPOT",
         [("先看对话说到的那块物件", "p"), ("按屏幕上的标记顺着点一遍", "q")]),
        ("第一案人物说到失踪的钱包，剧情能继续。你会留心什么？", "PLAY PROOF",
         [("先记住哪句话和前面不一样", "p"), ("翻一下已看到的线索，再往下", "y")]),
    ]),
    ("临安城出现的一页", "背景与故事下一句的阅读节奏", [
        ("沈笔生走到一段临安湖边对话。你会先多看哪里？", "ART STORE",
         [("湖面、人物和远处亭子", "a"), ("这次来的人说了什么", "o")]),
        ("公堂动画刚响起“且慢”。你这时愿意先看什么？", "STORE TEST PROOF",
         [("看对方怎么接沈笔生的话", "o"), ("点证词，看看哪些句子能回翻", "p")]),
        ("画面转到公堂，左右翻句箭头也亮了。你先做什么？", "TEST STORE",
         [("把朗读听完再点", "a"), ("照自己看字的速度往下读", "q")]),
    ]),
    ("这一场要怎么往下", "把故事和评分按玩家自己的节奏分开", [
        ("读完一条可能推过去的证词后，你先去看什么？", "TEST PROOF",
         [("翻线索找一件能对上的", "p"), ("看后面还有没有补充这一句的", "s")]),
        ("看到一个没点过的对话选项，主线也还能走。你通常先做什么？", "ASK PLAY",
         [("先点开看刚才漏了什么", "c"), ("按眼下这条线继续", "q")]),
        ("这章快到收束。你希望把注意力放在什么？", "STORE SCORE PLAY",
         [("人物最后怎样说清事情", "o"), ("这一章最终评得怎样", "k")]),
    ]),
    ("记住的第一件案子", "开局身份、公堂和实景呈现", [
        ("最初沈笔生要处理钱包失踪，你记得最清楚的是？", "PLAY STORE",
         [("他作为茶食人第一次办事", "r"), ("小小一件东西引起很多说法", "i")]),
        ("想到首次正式公堂问话，你先记得什么？", "TEST STORE",
         [("堂上的灯和人物站的位置", "a"), ("能一句一句回看对方的话", "p")]),
        ("读完一小段临安故事，最想跟没玩过的人说哪点？", "STORE PLAY ART",
         [("茶食人这个角色在故事里会做什么", "r"), ("游戏画出来的宋代衙门之外", "a")]),
    ]),
    ("线索翻开的那一下", "回顾图标、陈述和推理手感", [
        ("第一次在线索页找到想要的东西，最有感的是哪点？", "PROOF PLAY",
         [("终于能和前面一句对上", "p"), ("拿得到的东西都在一个地方", "y")]),
        ("回看过一段赵管事的陈述，哪块更让你记得？", "TEST PLAY",
         [("他自己一点点补齐的说法", "s"), ("前后几句话可以反过来对照", "p")]),
        ("第一次出示对了线索，你更记得哪一步？", "STORE TEST PROOF",
         [("发现两段话接不上", "p"), ("对方表情变了，故事真往下走", "f")]),
    ]),
    ("证词之外的小地方", "回顾配音、美术和确切的章节反馈", [
        ("走过湖边再进公堂之后，什么让你记住这两处？", "ART TEST STORE",
         [("画面和光照一下换了", "a"), ("人说话的口气也变了", "o")]),
        ("沈笔生第一次说“且慢”时，你更记得什么？", "STORE TEST",
         [("他的动作和声音一起出来", "a"), ("这一句往下终于能出线索", "g")]),
        ("一章结束看到评分，你比较在意哪种变化？", "SCORE PLAY",
         [("我比刚开始更会认这些证词", "t"), ("这次的评级比预计高", "k")]),
    ]),
    ("给另一位玩家讲一段", "亲历意思、非现实破案和早期替代", [
        ("只挑一段《逆转茶食人》给别人看时，你会选哪种？", "PROOF ART STORE",
         [("翻证词和线索的那几步界面", "p"), ("湖边人物讲话的场面", "a")]),
        ("过了粮仓那章，哪块最愿意讲给玩过的人？", "ASK SPOT PLAY",
         [("赵管事有几段话可以对照着看", "p"), ("仓里每个小标记都能点开的样子", "w")]),
        ("玩完头两章时，哪种收获让你还想读下去？", "SCORE PLAY STORE",
         [("想把新的案子又评得更好", "k"), ("想知道下一个找沈笔生的是谁", "s")]),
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
            'interpretation_boundary': "只写沈笔生在虚构临安县的五章案件、问话菜单、证词与游戏线索、评级、场景和人物。已撤下试玩可接到本体存档，但本题用正式版。不写真实司法程序、案件手法、违法步骤或如何规避调查。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.inquiry-counsel", "逆转茶食人", ["steam-4258180"],
    "Steam App 4258180《逆转茶食人》（Inquiry Counsel），ZHENG YUFENG 的简中原生 Windows 单人正式本体，2026-05-12 发售，公开 Build 23055371。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("发行方称北宋题材；题干只用宋代故事与游戏临安县。案名从正式版玩家实录描述，证物只用安全游戏 UI 名词。",
           "主线允许讲剧情，不把晚章或评级成就强加给早期玩家。",),
)]
