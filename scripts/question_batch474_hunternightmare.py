"""Hunter Nightmare, the Windows horror release by Pluto.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'HUNTERNIGHTMAREPLUTO_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "该 Steam App 简中正式元数据",
           "https://store.steampowered.com/api/appdetails?appids=2445440&l=schinese",
           "猎人梦魇、Windows、2023 年已发售，Pluto 原作。",
           "正片完整 Steam App"),
    source("PLAY", "Pluto 的 Steam 本体介绍",
           "https://store.steampowered.com/app/2445440/Hunter_Nightmare/",
           "玩家受委托进入村庄，单人及双人，诅咒物位置随机、普通物品与诅咒物混放，需处理三件。游戏声响提供线索。",
           "采用纯游戏目标；无现实做法"),
    source("CLIP", "Pluto 官方实机 HunterNightmare 短片",
           "https://video.akamai.steamstatic.com/store_trailers/2445440/610488/18f171d4022d140473f47f491951fc4e1529fa70/1750919867/hls_264_master.m3u8",
           "15 秒附近村街门口，22 秒石拱和推车，28 秒蓝壶收集/取消，34 秒道具交接台，40 秒两色光的拱墙。",
           "已发行本体配套实际界面", "firsthand"),
    source("LOBBY", "本体图一·选角色和开始游戏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_3e4c5df4bc2a0a088574e72f64736c4628b8b60e.1920x1080.jpg?t=1697958481",
           "显示废弃区域地图、人物外观键、玩家列表与开始游戏，场景内可见不同的游戏角色。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("MAGNET", "本体图二·磁铁与道具栏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_b3e9335aba1f56580e78f75d56c5a19e4362bfb0.1920x1080.jpg?t=1697958481",
           "磁铁预览、右侧物品格、左下角物品图标及投放页面。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("STREET", "本体图三·街道与外楼梯",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_faf3856824342b9696ec4b3b031e0e3e12dcf379.1920x1080.jpg?t=1697958481",
           "湿润路面、两层楼、外部楼梯、上方红窗和灰色远景。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("TIN", "本体图四·罐头检视",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_a05d482b01a1c20826a43a6640eb8b525286e6e9.1920x1080.jpg?t=1697958481",
           "放大的罐头显示收集和取消选项。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("ROOM", "本体图五·墙与柜子",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_cbf1784ddd71f0791cf093c0b32abbbf26f8f748.1920x1080.jpg?t=1697958481",
           "暗室柜子与桌上物件，蓝色光斑及红色顶部光。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("STATION", "本体图六·游戏交接台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_2ce2805c6a7f8753a681921e62dc2067d6bce9a8.1920x1080.jpg?t=1697958481",
           "重质灰色台子，白蓝进度反馈和橙色粒子效果。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("DOOR", "本体图八·主街与开门提示",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_aa73f9e788c4a365ff9dd6969e7b4dff3971b5c6.1920x1080.jpg?t=1697958481",
           "蓝灰建筑街面、路灯、红窗，以及游戏开门提示。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
    source("LAMP", "本体图十·灯下静物",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2445440/ss_af18bec7b7494e15d06e8421f6305ab256b2ae26.1920x1080.jpg?t=1697958481",
           "蓝墙、局部红光，台面淡色容器与蓝色扁物。",
           "Pluto 正式 Windows 游戏实装图，按直接可见内容取题"),
]


GROUPS = [
    ("进村前先挑什么", "选择能直接操作的启动项目", [
        ("单人想进图", "还在废弃区域的开始界面，你会立即进去吗？",
         [("先翻看两个人物外观，挑个喜欢的", "a"), ("直接开这一局，想知道村里是什么样", "w")], "LOBBY"),
        ("以前怎么开局", "想起能双人玩的那次，开新一局你会怎么选？",
         [("先看看有没有人一块来，想边玩边聊", "o"), ("直接开单人，自己慢慢认这个图", "pace_flexible")], "PLAY"),
        ("角色已经用熟", "人物用了几局，今天进新局前你想怎么选？",
         [("保留这身外观，感觉像自己原来用的那位", "r"), ("切一个没见过的外观，想看看进图是什么样", "a")], "LOBBY"),
    ]),
    ("到门口往哪边看", "在不同的游戏场景选下一眼", [
        ("红窗和主街", "走到湿街上，看见红窗和外楼梯。你先看哪边？",
         [("先朝楼梯和窗户那头走，想看看近景", "w"), ("先把主街两头认清，再决定进哪扇门", "navigation_information_review")], "STREET"),
        ("拱门旁推车", "石拱门旁边摆着推车和箱子。你先做什么？",
         [("先看看箱子上那一点东西", "c"), ("直接过拱门，想知道另一头是什么", "w")], "CLIP"),
        ("碰到开门提示", "街边出现开门提示，前面还有一段主路。你去哪？",
         [("点开门看一眼，想看看屋里有什么", "w"), ("顺主路走完这段，想先记清外面是什么样", "navigation_information_review")], "DOOR"),
    ]),
    ("捡还是先看看", "在道具检视页面作出确切选择", [
        ("罐头两按钮", "罐头的检视框弹出，你想点哪边？",
         [("先收下，想看看这个小东西之后有没有用", "c"), ("点取消，给还没找到的东西留空位", "management_status_review")], "TIN"),
        ("蓝色水壶", "检视时弹出一只蓝水壶，你接下来选什么？",
         [("收进道具栏，这局想从它试起", "i"), ("取消，先去看屋里另一件东西", "w")], "CLIP"),
        ("墙边小柜", "暗屋的柜子上有好几件东西，你先怎么做？",
         [("先检查那件看起来最不常见的物品", "c"), ("先认清柜子在房间哪里，后面想回来好找", "navigation_information_review")], "ROOM"),
    ]),
    ("先理道具栏还是继续找", "选择怎样用游戏格子与眼前的道具", [
        ("磁铁的格子", "看到磁铁的图标和旁边的道具格，你会先看哪里？",
         [("先认清手里的东西到底是什么", "navigation_information_review"), ("先看看还空几个格，这轮想接着找", "management_status_review")], "MAGNET"),
        ("罐头拿到手", "刚按下收集把罐头拿了，你还想做什么？",
         [("先回看自己刚拿到的那一件", "game_recording"), ("走到下一个能检视的位置，想再找几件", "c")], "TIN"),
        ("看见的是普通物品", "这局才发现有些东西只是普通物品。接着你会怎么做？",
         [("先把刚找到的几件在脑子里分一分", "p"), ("继续往没进过的屋走，这局想多看几间", "w")], "PLAY"),
    ]),
    ("三件诅咒物的进度", "决定继续探索，还是推进游戏目标", [
        ("交接台第一次出现", "第一次来到游戏的道具交接台，你先做哪件事？",
         [("看一下界面提示，弄懂这局往哪推进", "navigation_information_review"), ("先记住这处地方，接着去找还没拿到的物品", "q")], "STATION"),
        ("还差最后一件", "这局的三个诅咒物目标只差一件，你接下来去哪？",
         [("看看先前漏过的房间，想把这局走完整", "c"), ("先看看物品栏，回想上一件是怎么认出来的", "p")], "PLAY"),
        ("手里的物件没交", "已经拿到一件想交的物品，旁边又有道具。你怎么办？",
         [("先去游戏里交这一件，确认进度", "q"), ("再点开另一件看看，回来一起处理", "w")], "MAGNET"),
    ]),
    ("房里发生什么", "选择更依赖画面还是游戏声音", [
        ("第一次听到怪声", "村里的游戏音效突然变了，你先留意什么？",
         [("听一小会儿，想学会辨认这种声响", "t"), ("看当前画面，先弄清自己刚走到了哪", "navigation_information_review")], "PLAY"),
        ("灯里有两种颜色", "走进红蓝两种光的小屋，你想先看哪？",
         [("先看亮起的柜面，看看摆了哪些物件", "c"), ("停一秒看灯打到墙上的颜色", "a")], "LAMP"),
        ("石拱另一头", "站在石拱里，能看见另一边的冷光。你怎么走？",
         [("走过去看看那道光照在什么地方", "w"), ("先停一会儿，感受室内和街上的声音差别", "a")], "CLIP"),
    ]),
    ("时间给熟路还是新路", "在新一轮分配注意力", [
        ("同一村不同点", "重开以后东西不在刚才的位置，你先去哪？",
         [("到之前没细看的房间，想试试新路线", "w"), ("先把最熟的几处按自己的节奏看一遍", "t")], "PLAY"),
        ("低矮屋里两件东西", "矮柜上有一只淡色瓶和一件蓝色东西，你先看哪个？",
         [("先点淡色瓶，它在光下很显眼", "a"), ("先看蓝色那件，猜不出它是什么", "c")], "LAMP"),
        ("从灯下直接出去", "刚看完一个暗屋，街面还没逛熟。你怎么花这段时间？",
         [("先从门口出去，把街面连起来认清", "navigation_information_review"), ("留在屋里多检视几件东西，再去外面", "c")], "DOOR"),
    ]),
    ("根据上一局决定", "安排继续、重复和结束的取舍", [
        ("上一局没弄完整", "上一局没找齐诅咒物。下一局你会怎么开始？",
         [("再走一遍早期场景，把认物件的节奏练顺", "t"), ("当成另一轮探索，看看它这次把物品放哪", "w")], "PLAY"),
        ("有伙伴时的开始", "以前双人刚进时，你们更愿意先做什么？",
         [("站在门口讨论刚看到的物件和提示", "o"), ("先各自看一眼画面，碰到新物件再聊", "w")], "PLAY"),
        ("一局临近收尾", "快把三件都交完了，你要不要先看漏掉的房？",
         [("先把这局结束，这次主要想完成目标", "q"), ("再转进一个没看过的门口，留点探索时间", "w")], "PLAY"),
    ]),
    ("哪种声音和光记得住", "回顾用来理解气氛的游戏元素", [
        ("第一条街", "想起第一条暗街，最先记得什么？",
         [("湿路和微亮的红窗", "a"), ("自己一步步认出哪扇门可以进去", "w")], "DOOR"),
        ("第一次听见怪物", "回想一局里第一次听见怪物，你印象更深的是？",
         [("声音渐渐出来，画面暂时还没告诉我发生什么", "a"), ("自己终于会从声音认出它在附近", "t")], "PLAY"),
        ("红灯蓝墙", "那间有红灯的小屋，你为什么记得它？",
         [("红点和大片蓝墙的反差", "a"), ("光刚好把几个普通物品照得很显眼", "c")], "LAMP"),
    ]),
    ("记得哪种小物件", "回顾玩过的可交互细节", [
        ("检视罐头像什么", "隔很久回想那个罐头，你喜欢这段什么？",
         [("一个很平常的东西，突然在黑背景上亮出来", "a"), ("点击以后能留下，像在这地方捡了一件证据", "c")], "TIN"),
        ("蓝壶拿在眼前", "回想蓝壶的检视页，什么比较有意思？",
         [("旧壶本身的小细节，像是村里有人用过", "s"), ("有收集和取消之分，每次我都想试着选", "i")], "CLIP"),
        ("磁铁不是熟人", "想起磁铁那件东西，你更记得什么？",
         [("很普通的磁铁在这个世界里变成了线索", "p"), ("和其他物件一起放进小格，看着越收越全", "c")], "MAGNET"),
    ]),
    ("完成一轮最满足什么", "回顾阶段进度、记方向和探索", [
        ("交到最后一件", "想起凑齐三个目标后的感觉，你更满意哪块？",
         [("这轮终于做完了，有个明白的结果", "k"), ("一路找物品，自己把村里的角落走熟了", "w")], "PLAY"),
        ("熟悉交接画面", "回想交接台出现蓝色进度反馈，什么比较吸引你？",
         [("亮色和光点那一下，黑屋里特别明显", "a"), ("看见明确进度，知道自己刚才交对了", "f")], "STATION"),
        ("熟悉的入口", "刚开始老找不到门，玩顺之后你喜欢什么？",
         [("见到熟悉的红窗就知道大致在村里哪儿", "navigation_information_review"), ("还是会想走条以前没进过的路", "w")], "STREET"),
    ]),
    ("想再开什么样的一局", "回顾重开的理由", [
        ("随机带来什么", "东西每轮重新放，这点让你为什么还想再开？",
         [("上一回漏掉的小物件，这次想多见几件", "c"), ("试试自己能不能更快看懂这轮的布局", "t")], "PLAY"),
        ("给朋友挑画面", "要给朋友看《猎人梦魇》，你想先让他看到什么？",
         [("打开门的暗街，先感受这里的气氛", "a"), ("一件普通物品忽然弹到屏幕中间", "i")], "CLIP"),
        ("哪种陪伴更记得", "如果再玩一次废弃村落，你想重新体验什么？",
         [("一个人听游戏的声音，按自己的速度慢慢找", "h"), ("和认识的人一起聊刚看到的东西", "o")], "PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'HUNTERNIGHTMAREPLUTOS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'HUNTERNIGHTMAREPLUTO_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="2023 年 10 月 22 日正式发行；只用游戏环境、检视、诅咒物登记进度和角色外观。合作题只问已经玩过的体验。无现实躲避、伤害或用火步骤。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="hunternightmareplutosteam", title="猎人梦魇", game_ids=["steam-2445440"],
    scope="Pluto 的 Steam 2445440 原生 Windows 正式版，默认废弃区域的单人寻物与少量可替换的两人历史体验。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简中接口确认正式名《猎人梦魇》，原名 Hunter Nightmare。专属场景取 Pluto 官方实录与截图。",
    ],
    modes=[dict(id='default', label="猎人梦魇 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
