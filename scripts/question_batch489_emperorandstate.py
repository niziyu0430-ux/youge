"""皇帝与社稷 Steam 本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'EMSTATE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《皇帝与社稷》本体及抢先体验说明",
           "https://store.steampowered.com/app/2716930/?l=schinese",
           "涂途原生 Windows 单人本体，上朝理政，秋试与制举，四项皇帝属性，建设与省府区划。",
           "2024-07-26 公开抢先体验；排除试玩、支持者包和路线图。"),
    source("ACT", "Steam《皇帝与社稷》本体成就",
           "https://steamcommunity.com/achievements/2716930",
           "本体有求贤诏、房谋杜断（房玄龄和杜如晦同时任职）、行省初创、延英奏对、勤政、仓廪等。",
           "成就仅核实已经实现的玩法，题不要求拿成就。"),
    source("VERS", "《皇帝与社稷》官方新闻：已经实施的更新",
           "https://steamcommunity.com/app/2716930/allnews/?l=tchinese",
           "v0.65 御花园四季和族谱；v0.68 翰林院及延英殿拟策；v0.72 落榜回流、无名臣模式。",
           "有更新要求的体验都以实际见过为条件，有早期替换。"),
    source("NOW", "Steam《皇帝与社稷》官方近期公告",
           "https://store.steampowered.com/app/2716930/_The_Emperor_and_State/?curator_clanid=35402408&l=schinese",
           "v0.74 已于 2026-11-20 更新，公告继续定位抢先体验。",
           "版本边界，非题文素材。"),
    source("COURT", "官方界面：大殿奏议",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_2fb6d7c6287a49a24d85020951c24e351a72659c.1920x1080.jpg?t=1786712790",
           "红毯朝堂、官员立绘、数份可选奏议及右侧政令影响提示。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
    source("MAP", "官方界面：各色州地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_0e4a7fb7dec35ebc63208d4345a3dcaf3d4ae395.1920x1080.jpg?t=1786712790",
           "本体各色州区相接，州名、右下选中地区的数据、小人图与提示。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
    source("LIST", "官方界面：官员列表",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_bd996ad035ddcd76179e505c34d635c0a2fdf85a.1920x1080.jpg?t=1786712790",
           "朝堂官员列表有多列数值、左右信息、右侧发挥筛选作用的控制。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
    source("BIO", "官方界面：人物详情",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_dc89b690bcf0d6445746de4bfb0dc0565dc42a37.1920x1080.jpg?t=1786712790",
           "画面左侧全身官员立绘，人物详情含数值、标签和段落说明。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
    source("BUILD", "官方界面：御花园营造",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_e964a6db236cd452e7abf0c453855401653a05c0.1920x1080.jpg?t=1786712790",
           "一屏不同建筑简图，御花园彩绘预览、工程天数及资源信息。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
    source("STOCK", "官方界面：内府库",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_a35df6c3e46771baa192934deaca2c0d4c8add0d.1920x1080.jpg?t=1786712790",
           "内府库货架有宝物与木料格子，每格数量说明、右侧详情区。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
    source("PREF", "官方界面：省府地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2716930/ss_a96c0f06e86de550fa0dd44c0e1f121981378d83.1920x1080.jpg?t=1786712790",
           "多块州域地图、州色切换、信息窗和各项治理类按钮。",
           "官方 Steam Windows 本体实机图；题目只依据可见内容。"),
]


GROUPS = [
    ("坐上朝堂", "读奏议时先从哪一类游戏信息取舍", [
        ("大臣开口", "朝臣拿出一份奏议，你先看什么？",
         [("把他说的缘由读完", "s"), ("先看右侧会变哪些数", "y")], "COURT"),
        ("选项摆开", "朝会好几种处理法，你怎么挑？",
         [("先找合这位皇帝作风的", "r"), ("把几个选项的影响看一遍", "p")], "COURT"),
        ("下朝以后", "朝堂告一段落，还有一点时间。",
         [("去看看皇帝属性", "management_status_review"), ("接着翻下一道政令", "q")], "PC"),
    ]),
    ("名臣怎么选", "在官员名单、个人档案和科举可见信息间取舍", [
        ("新榜单", "秋试发榜，你最先翻什么？",
         [("榜上有没有熟悉的名臣", "c"), ("哪几个人的能力对得上空缺", "y")], "PC"),
        ("两人都不错", "官员表上两人都合适，你怎么定？",
         [("并排比一比两人的数值", "management_status_review"), ("点进详情读读人物经历", "s")], "LIST BIO"),
        ("回流开关", "开新档看到落榜回流，你怎么设？",
         [("打开，想以后再遇见错过的人", "c"), ("关着，顺着这次发榜玩", "i")], "VERS"),
    ]),
    ("皇帝的几项属性", "在养成资源和眼前待办之间做短选择", [
        ("理政还是才艺", "四项属性摊开，今天只想练一项。",
         [("练理政，把常用的养顺", "g"), ("练才艺，看看这条路", "i")], "PC"),
        ("理政门槛", "理政离成就还差一点，你会？",
         [("花这一段时间把理政补上", "k"), ("先接着处理当前奏章", "q")], "ACT PC"),
        ("勇健和仁德", "这次宫里有空，你想养哪项？",
         [("把没怎么练的勇健补一补", "g"), ("继续走这个档的仁德路线", "r")], "PC"),
    ]),
    ("宫中怎么走", "宫城的空间与建造给不同玩家的短行动", [
        ("建筑翻页", "营造图一打开，你先翻哪边？",
         [("看各殿的画和布局", "a"), ("先看费用和建造天数", "y")], "BUILD"),
        ("御花园换季", "御花园换季了，正好路过。",
         [("留一会儿看这季园景", "h"), ("今天还有一条奏议，先走", "q")], "VERS PC"),
        ("延英殿计划", "你看到了延英殿，眼下有别的工程。",
         [("把延英殿排进计划", "y"), ("先把手里的工程收尾", "q")], "ACT BUILD"),
    ]),
    ("疆域阅读", "从州域、边界及详尽数值中选自己最想先弄清的", [
        ("初开州图", "头回展开各色州地图，你先看哪？",
         [("顺着色块认地名", "w"), ("点开当前州的数据", "management_status_review")], "MAP"),
        ("省府定名册", "省府的州名单和地图颜色都在眼前。",
         [("按地图把相邻几州连起来", "w"), ("逐个看一遍这些州的资料", "y")], "PREF PC"),
        ("州旁又一州", "看完一州详情，旁边还有没点过的州。",
         [("理清手里这州的数值", "p"), ("点开邻州认个地方", "w")], "MAP"),
    ]),
    ("厅局项目", "三种本作可见的命令或机构", [
        ("求贤诏", "今儿能发求贤诏，你还有政令没批。",
         [("先发诏，想见见新人", "c"), ("把当前政令批完再说", "q")], "ACT PC"),
        ("粮储总数", "看到粮储够用，你在界面接着看什么？",
         [("想看看库里还存了哪些东西", "c"), ("看看地方州的数值", "management_status_review")], "ACT MAP STOCK"),
        ("翰林院新建", "能建翰林院了，宫里还有别处想修。",
         [("先做能推进学术的翰林院", "y"), ("先把眼前那组宫殿修完整", "a")], "VERS BUILD"),
    ]),
    ("官员是人还是数字", "在官员个性、合适的位置和故事之间分配注意", [
        ("房杜在名单上", "房玄龄和杜如晦都已在朝，你会？",
         [("读读两人的详情", "s"), ("看看他们在朝中各管什么", "y")], "ACT BIO"),
        ("人选有履历", "提拔前翻开一份人物资料，你先读？",
         [("读他经历过的事", "s"), ("看属性适不适合这差事", "p")], "BIO"),
        ("初识立绘", "朝堂来了个你不认识的官员。",
         [("先看他的名字和样子", "r"), ("先看他提出了什么", "q")], "COURT"),
    ]),
    ("内府与行程", "确定游戏内物品与这回合时间如何花", [
        ("内府一格", "内府库格子不少，你想先点哪类？",
         [("点一个没认出来的宝物", "c"), ("点建造常用的木料", "y")], "STOCK BUILD"),
        ("看图还是盖", "营造页开着，这项工程也能晚些再做。",
         [("选中想盖的那一处", "y"), ("再看看园林预览再关", "a")], "BUILD"),
        ("奏事还是进宫", "这段时间还能办事，你想去哪？",
         [("回朝堂读奏议", "q"), ("进宫练一项皇帝属性", "g")], "PC"),
    ]),
    ("回想一段朝堂", "记住角色或当时最费心的事", [
        ("记下是非", "回想一场难选的朝会，你记得哪样？",
         [("大臣们递上来的理由", "s"), ("选完时属性的变动", "feedback_engine")], "COURT"),
        ("记朝臣", "隔一阵想起那列朝臣，你还记得？",
         [("哪位官员有鲜明的样子", "r"), ("自己当时在忙哪道政令", "q")], "COURT"),
        ("记一任皇帝", "回想你玩过的一任皇帝，有意思的是？",
         [("一点点养出的属性", "growth_keeper"), ("你替他做的那些决定", "r")], "PC"),
    ]),
    ("回想宫城", "记真正看过的景色、建筑或养成", [
        ("御园那一季", "想起换季后进过的御花园，你记得？",
         [("那一季的园子长什么样", "h"), ("当时还在想下一处修什么", "y")], "VERS BUILD"),
        ("营造页一眼", "回想宫殿营造图，你还记得？",
         [("几处建筑各自的样子", "a"), ("自己先做了哪项工程", "q")], "BUILD"),
        ("看过族谱", "想起你翻开的那页族谱，什么有意思？",
         [("人物一代代接上的关系", "s"), ("盘算培养过的人怎么接班", "y")], "VERS PC"),
    ]),
    ("回想中意的名臣", "找出让人记住某个游戏角色的理由", [
        ("榜上名字", "想起一次秋试发榜，你还记得哪样？",
         [("榜上出现的熟悉姓名", "c"), ("哪人刚好能填我的空缺", "y")], "PC"),
        ("记下房杜", "你的档里房杜同朝过，你印象更深？",
         [("两个熟名字终于都上了榜", "c"), ("他们各自安排得顺不顺", "y")], "ACT LIST"),
        ("读到经历", "回想你认真看过的一份官员详情。",
         [("他身上的一段故事", "s"), ("那页有意思的特质", "b")], "BIO"),
    ]),
    ("回想一张铺开的表", "挑一个在游戏中留下感觉的可视化版面", [
        ("州图回看", "想起当时展开的地图，你记得哪样？",
         [("某几个州总能从颜色认出来", "a"), ("几次改划区前后的差别", "y")], "MAP PREF"),
        ("仓里收藏", "回想你翻内府库时，有意思的是？",
         [("见过一件造型挺特别的宝物", "c"), ("想要的料子都在手边", "y")], "STOCK"),
        ("四项属性回看", "想起皇帝的四项属性，最有成就感的是？",
         [("有一项终于养起来了", "g"), ("每项都试过后选出自己顺手的", "i")], "PC"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'EMSTATES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'EMSTATE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅描述玩家在本作里的游玩习惯，不评判治国能力，不把虚构数值当作现实判断。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="emperorandstatesteam", title="皇帝与社稷", game_ids=["steam-2716930"],
    scope="已经公开的 Steam Windows 抢先体验本体；朝堂奏议、宫城、名臣、州府和内府库",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "2024-07-26 Windows 抢先体验发行，2026-11-20 官方载明 v0.74，仍为抢先体验；不以商店路线图为现成功能。",
        "支持者包独占内容不入题；不要求走到某个朝代、后期或结局。",
    ],
    modes=[dict(id='default', label="皇帝与社稷 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
