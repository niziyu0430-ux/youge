"""哥布林时代 Steam Windows 正式版专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'AGEGOBLIN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Bruno Valla Steam 本体与简中名称",
           "https://store.steampowered.com/app/2555570/?l=schinese",
           "单人手绘地图、洞穴农场、食物与蘑菇、个人最好用时、祝福和外观自定义。",
           "Steam Windows 2024-07-24 正式发售。"),
    source("ACH", "Bruno Valla 定义的正式版成就",
           "https://steamcommunity.com/achievements/2555570",
           "教学岛、海岛、草地、砂地、雪地、沼泽、暗色图、熔岩图，农场食物、野生蘑菇、大小蘑菇祝福和不装祝福。",
           "成就名称用于确认可体验内容，题目不承诺完成时的掉落或立即解锁。"),
    source("NEWS", "Bruno Valla 官方 1.0.1 至1.0.3实装公告",
           "https://steamcommunity.com/app/2555570/allnews/",
           "1.0.1 简中，1.0.2 图标警示与技能反馈，1.0.3 未装备祝福标记与提示改良。",
           "对应 Steam 正式更新。"),
    source("FIRST", "官方实机：青草图与小洞",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_b02ebdb1b9e60bbdbe87ed09d9d49bc7458fa31c.1920x1080.jpg?t=1738629169",
           "绿色地上有圆洞、幼树、当局计时、食物库存及洞口数字。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("LAVA", "官方实机：红色熔岩窄道",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_da7fd647c1546217b94d9741b564a8dc890f18b6.1920x1080.jpg?t=1738629169",
           "橙红地图中间有深灰岛块、木板连接与晶体。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("SNOW", "官方实机：带桥的雪地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_e756323baad2adc139ea503ea6e586bf0397405a.1920x1080.jpg?t=1738629169",
           "浅蓝雪色、河流和黄木板桥，洞口用不同颜色区分。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("DESERT", "官方实机：沙色地图的绿心岛",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_f677927b086c7d1dc1c43f46d788533e0b2d9535.1920x1080.jpg?t=1738629169",
           "沙色大地中有带水环的绿块、洞、木板和树。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("LOOKS", "官方实机：装扮部落",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_55b633e4bbc948b429d26e85eb97d06533d0edda.1920x1080.jpg?t=1738629169",
           "装扮弹窗出现部落颜色、头顶及其颜色、眼睛、随机变换与完成键。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("PICK", "官方实机：选图和个人记录",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_c25c6218baeccbb4eddc88cfc55a7afc87f1ed9b.1920x1080.jpg?t=1738629169",
           "选图界面展示 Sulfur Mines 地图、详情与个人记录、选图箭头和编辑祝福/部落按钮。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("ISLAND", "官方实机：树林海岛",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_2a4c736622c0c8c3ff8f533167175bf16918c7f0.1920x1080.jpg?t=1738629169",
           "蓝色海面围着绿色树林与数个洞，右侧有库存和洞穴数字。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("FALL", "官方实机：橙树包围的关卡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_ee5b6181556a5445601c50a990a1464b7d4f358f.1920x1080.jpg?t=1738629169",
           "背景浅褐，散落成片橙色树、农场、洞穴和计时条。",
           "开发者展示的 Steam PC 正式本体画面。"),
    source("SWAMP", "官方实机：黑蓝色沼泽地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2555570/ss_295f7f172e36857f43b2b8eaa0aff2804eb10c54.1920x1080.jpg?t=1738629169",
           "水色偏深，绿色小块由浅色木板连接，有紫色点、水域、洞穴与当局计时。",
           "开发者展示的 Steam PC 正式本体画面。"),
]


GROUPS = [
    ("图选哪张", "区分起手练习、向新地貌前进和阅读信息。", [
        ("刚过教学岛", "教学岛打完，回到选图你怎么选？",
         [("再进海岛里比较熟的一张", "t"), ("挑一张没走过的地貌", "w")], "ACH ISLAND PICK"),
        ("硫磺矿选图", "选图翻到硫磺矿，你先点哪个？",
         [("开详情，看看这张图怎么介绍", "navigation_information_review"), ("直接进图，先看里面什么样", "w")], "PICK"),
        ("绿心沙地", "沙色地图中间有个绿岛，你开场先看哪边？",
         [("看看岛里面有几处洞", "w"), ("先查外圈哪边有资源", "y")], "DESERT STORE"),
    ]),
    ("食物从哪来", "比较采集、稳定经营与看库存。", [
        ("树林蘑菇", "草地局里出现野蘑菇，农场也在产，你先顾什么？",
         [("先去收这批野生蘑菇", "c"), ("先照看农场那一头的食物", "y")], "STORE ACH FIRST"),
        ("食物见底", "食物不够的提示亮了，你先怎么做？",
         [("看一眼存量，先弄清缺多少", "management_status_review"), ("看这张地图还有哪块能收", "w")], "STORE NEWS FIRST"),
        ("橙树林田边", "橙树林里有农场也有没采的蘑菇，你怎么安排？",
         [("再围着农场多经营一会儿", "g"), ("去边上的树林收点野生的", "c")], "FALL STORE ACH"),
    ]),
    ("换个长相", "比较自己改、随机和顺着固定搭配。", [
        ("第一次捏部落", "第一次打开哥布林装扮，你先动什么？",
         [("试两种部落颜色", "a"), ("直接按随机，看看会配成什么", "i")], "LOOKS"),
        ("换顶还是换眼", "现在的颜色挺喜欢，你还想改哪个地方？",
         [("选不同的头顶样式和颜色", "a"), ("先换眼睛看表情", "i")], "LOOKS"),
        ("雪地换色", "下一张要进雪地，你会调整部落颜色吗？",
         [("换个一眼看得到的新颜色", "a"), ("继续用一直认得出来的颜色", "h")], "LOOKS SNOW PICK"),
    ]),
    ("要带什么祝福", "比较先看描述、尝试奇幻收集和继续已有节奏。", [
        ("选图下边", "地图底下能编辑祝福，你开图前会做什么？",
         [("先进去看看现在带的是哪个", "management_status_review"), ("就按当前配置进图", "t")], "PICK"),
        ("蘑菇祝福", "有了能变出蘑菇的祝福，你想怎么试？",
         [("用上一次，看看地图多出什么", "i"), ("这次照常收野生的，之后再试", "t")], "ACH STORE"),
        ("空着的标记", "看到这局没带祝福的标记，你怎么开下一局？",
         [("留空，再看看自己能走多远", "k"), ("装上一个没试过的，再看差别", "b")], "NEWS PICK ACH"),
    ]),
    ("关内信息", "比较实时界面和纯观察兴趣。", [
        ("洞口数字", "草地的洞口有数字，右上也有库存，你先看哪个？",
         [("先看离手边最近那个洞的数字", "navigation_information_review"), ("看总库存，先知道局里还有多少食物", "management_status_review")], "FIRST STORE"),
        ("雪地过场", "雪地正开局，你先把眼睛停在哪里？",
         [("看哪几条白蓝色边缘是河", "w"), ("先扫一眼顶端表，记开局时间", "k")], "SNOW"),
        ("沼泽木板", "到沼泽地图，几小块之间都有浅色木板，你先看什么？",
         [("先辨位置，看木板把哪些岛接上", "navigation_information_review"), ("看有哪些绿色小岛被画得最显眼", "a")], "SWAMP"),
    ]),
    ("再跑一回", "比较刷新纪录、探索和调整游戏选项。", [
        ("个人纪录", "一张海岛结算后，看到自己的用时，接着做什么？",
         [("重开这张，试着把记录缩一点", "k"), ("换一个环境，看看新洞和资源", "w")], "STORE PICK ISLAND"),
        ("熔岩新开", "硫磺矿的熔岩图刚玩过，你还想继续一会儿，选什么？",
         [("原样再进一次，看看哪段自己会更熟", "t"), ("翻隔壁一张图，看看有没有不同画法", "a")], "PICK LAVA STORE"),
        ("各地解锁", "过完一类地图后，你接下来选哪个目标？",
         [("去看有没有没拿到的地貌成就", "c"), ("重打一张自己已经喜欢上的图", "h")], "ACH PICK STORE"),
    ]),
    ("学还是自己摸", "观察想看提示、对比记录或用手上的经验。", [
        ("长老提示", "关卡不太顺，长老提示能点，你会怎么做？",
         [("先点一次，看看它给哪条信息", "navigation_information_review"), ("自己再玩一轮，看看会不会顺些", "t")], "ACH NEWS"),
        ("进岛第一秒", "第一次进入树多的海岛，你怎么读开场？",
         [("先环视一遍，弄明白海岸和洞的位置", "w"), ("先盯顶部的库存变化", "management_status_review")], "ISLAND"),
        ("把一局留住", "硫磺矿打完，你接下来想做什么？",
         [("翻回选图确认新用时", "game_recording"), ("先留着这局，挑下一张地图去", "q")], "PICK STORE"),
    ]),
    ("用完就走吗", "比较成就、装扮和图中体验。", [
        ("农场攒起来", "一轮农场开始出食物，你想接着关注哪一头？",
         [("盯一下食物库存，看它涨了多少", "g"), ("看看地图另一边有没有新发现", "w")], "STORE ACH FIRST"),
        ("装扮完成键", "捏好了喜欢的部落头顶和眼睛，你还会做什么？",
         [("按完成，先带去熟悉的地图看看", "a"), ("再随机一下，找更不一样的样子", "i")], "LOOKS PICK"),
        ("暗地图入口", "选图中翻出一张整体偏暗的图，你会怎样选？",
         [("先进去试一局，看看画面怎么变", "w"), ("留到以后，先玩能看熟的草地", "t")], "PICK ACH FIRST"),
    ]),
    ("第一眼留下什么", "比较场景、轮廓和记分感觉。", [
        ("小岛草地", "想起教学和附近的小岛地图，你先想起什么？",
         [("树周围散着彩色小洞", "a"), ("重玩一遍时明显更顺手", "t")], "ACH ISLAND FIRST"),
        ("蓝白雪地", "想起雪地关，一眼记住的是哪一边？",
         [("蓝白地上只露一条小木桥", "a"), ("不同颜色的小洞分布得很清楚", "navigation_information_review")], "SNOW"),
        ("硫磺矿颜色", "熔岩场景看久了，回想时留最深的是什么？",
         [("橙红和石头晶体的反差", "a"), ("从选图的图块认出是打过的关", "c")], "LAVA PICK"),
    ]),
    ("这一局有意思在哪", "比较养成增长、野外收集与试做。", [
        ("农场数字长了", "第一次看到农场产起食物，哪点更有成就感？",
         [("不用每次都等下一丛野蘑菇", "y"), ("我把小小的部落慢慢养起来了", "g")], "STORE ACH"),
        ("野菌回来", "回想满地野蘑菇那局，最有意思的是？",
         [("每次抬眼能发现另一丛", "c"), ("有了资源，自己的洞慢慢亮起来", "g")], "ACH FIRST STORE"),
        ("祝福第一次见", "第一次看到祝福变出蘑菇，哪点最难忘？",
         [("道具一用，画面突然多了一个东西", "i"), ("多了一种能在不同图里准备的选项", "b")], "ACH STORE PICK"),
    ]),
    ("部落怎么认得出", "比较形象、数字和成长。", [
        ("配色跟队伍一起", "第一次换了部落颜色，最有意思的是？",
         [("地图上一眼能看到自己那队是什么颜色", "a"), ("没想过可以搭出这样的怪家伙", "i")], "LOOKS FIRST"),
        ("再认一次洞口", "多玩几张图后，你通常靠什么记得自己的部落？",
         [("洞口和小人一直沿用的颜色", "a"), ("开局养到后面的那个过程", "g")], "FIRST ISLAND STORE"),
        ("绿岛中间", "回想沙地水环中间的小岛，第一件想起什么？",
         [("沙色包着绿色那一圈", "a"), ("一打开就能看到好几种小地标", "w")], "DESERT"),
    ]),
    ("为什么再点进去", "比较收藏地貌、研究菜单和刷新个人用时。", [
        ("成就看一眼", "看完海岛成就，下次打开游戏你最想做什么？",
         [("补一张还没打过的地图", "c"), ("重跑最熟的海岛看用时", "k")], "ACH PICK"),
        ("不装祝福的回味", "打过无祝福的一局，哪种感觉更想重来？",
         [("纯粹看自己能把原来的图练到什么程度", "t"), ("把祝福重新装回去，对比这两局的感觉", "b")], "ACH NEWS PICK"),
        ("沼泽再进", "玩完深色沼泽后，你因为什么还想进去？",
         [("想找另一条以前没注意到的木板连接", "w"), ("想再看暗水上的绿色小岛", "a")], "SWAMP PICK"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'AGEGOBLINS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'AGEGOBLIN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里只记录你在哥布林小地图上喜欢的资源、造型和游玩节奏。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="ageofgoblinssteam", title="哥布林时代", game_ids=["steam-2555570"],
    scope="Steam Windows 2024年7月24日上线的单人本体，含已经实现的简中与界面更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文哥布林时代来自 Steam 简中名，英文 Age of Goblins，开发者在 Aug 1 补丁列出简中实装。",
        "以本体为准；教学岛和常用菜单替换较后地图、成就与挑战印象。",
        "题设只关乎卡通资源、菜单和幻想能力，以及已玩的界面；不问现实攻击、布防与战术。",
    ],
    modes=[dict(id='default', label="哥布林时代 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
