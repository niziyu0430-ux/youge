"""寻觅绝世功法 Steam Windows 本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DIVINITYHUNT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Yamate Steam Windows 正式本体",
           "https://store.steampowered.com/app/2617140/",
           "2023-10-19 发行、Windows 单人、可用简体中文，离乡后找功法和仙药；开放俯视寻宝、装备系统、收集草药仙药、灵活组功法、多档难度挑战。",
           "不指定具体难度名、选难度的菜单或改档时机。"),
    source("CN", "Yamate 经 Steam 接口提供的简中本体信息",
           "https://store.steampowered.com/api/appdetails?appids=2617140&l=schinese",
           "Windows 本体简中商品名与机制描述。",
           "简体商品名直接依据 AppDetails。"),
    source("SPROUT", "官方实机：青色小妖与洞景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2617140/ss_248284f4ee7378b2eef6fcd6a6bd1108c63c781b.1920x1080.jpg?t=1697795000",
           "红发小人和绿色草叶状妖怪对立，底部有有色神通图标、包裹入口与结束回合。",
           "Yamate 在 Steam 2617140 产品页展示的简中实机。"),
    source("WORLD", "官方实机：高视角大地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2617140/ss_f4440df7d3658999f307e857943de2178a85a789.1920x1080.jpg?t=1697795000",
           "可见黄绿旷野、短石壁、岔路、许多颜色的生物和地标。",
           "Yamate 在 Steam 2617140 产品页展示的简中实机。"),
    source("BEAR", "官方实机：岩壁对面的棕色兽",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2617140/ss_8b551a1ad47f7f3eb3390dd95878da35b349a25b.1920x1080.jpg?t=1697795000",
           "岩壁天光场景、棕色虚构兽、仅两项图标的神通栏、状态条和结束回合文字。",
           "Yamate 在 Steam 2617140 产品页展示的简中实机。"),
    source("SKILL", "官方简中实机：技能面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2617140/ss_dac067de4c89bde08e09544a0834db0a189e4b0e.1920x1080.jpg?t=1697795000",
           "顶栏为物品、技能、修炼，技能分天赋、装配神通、已学神通、已学心法；图标可见灵精术、精灵术、金刚罩、金刚经、长生诀、长春功。",
           "Yamate 在 Steam 2617140 产品页展示的简中实机。"),
    source("PATH", "官方实机：红发角色与石墙路",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2617140/ss_daebd70b4dd657e7fb4f8d0b0924885eae16a35c.1920x1080.jpg?t=1697795000",
           "石墙、拐弯黄路、狐形生物、紫色小生物与绿色草叶小妖，左上有主角数值。",
           "Yamate 在 Steam 2617140 产品页展示的简中实机。"),
    source("TREE", "官方简中实机：修炼的领悟与树",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2617140/ss_4ad20a9a9d11dd5110e2517d0b845a8e415f68c5.1920x1080.jpg?t=1697795000",
           "左有领悟、修炼以及神魂秘法、长生术等书，右侧金刚罩、金刚心法、金刚经、大梵金身的树状界面与功法经验。",
           "Yamate 在 Steam 2617140 产品页展示的简中实机。"),
]


GROUPS = [
    ("离乡后的地图", "区分顺路推进、留心视觉和走没去的地方。", [
        ("石墙开口", "红发小人走到一排石墙的开口，你往哪边走？",
         [("沿已经看得清的黄土路往前", "q"), ("从开口钻进去看看墙后", "w")], "PATH WORLD STORE"),
        ("头一次拉远", "第一次逛大地图，你先认什么？",
         [("石墙都在哪儿，路往哪里弯", "navigation_information_review"), ("哪侧有还没见过的小生物", "w")], "WORLD PATH"),
        ("远处石路", "旷地里一边草多，一边能看到一条长路，你先去哪？",
         [("横过去，看看草地上有什么可收", "c"), ("沿长路走到没到过的地方", "w")], "STORE WORLD"),
    ]),
    ("一本书先打开", "比较功法的收集、养成、试验顺序。", [
        ("神魂秘法和长生术", "领悟栏见到神魂秘法和长生术，你想先点哪本？",
         [("点神魂秘法，看和现有的差什么", "b"), ("点长生术，想看看另一条长生路线", "g")], "TREE"),
        ("金刚罩打开", "金刚罩的树就在右边，你第一眼先看哪里？",
         [("看已经亮出来的是哪些节点", "management_status_review"), ("翻最下边，想看看最后能领悟什么", "g")], "TREE"),
        ("手上第一本", "第一次想研究一本到手的功法书，你先做什么？",
         [("打开修炼看这本能学到什么", "g"), ("回地图再找找能不能添上别的书", "c")], "TREE STORE"),
    ]),
    ("格子留给哪个", "区分整理已用技能、试新技能和看图。", [
        ("神通还有空", "装配神通还空一格，右边有学过的图标，你怎么填？",
         [("挑一个和常用几项能搭上的", "b"), ("把一直没试的那个先放进去", "i")], "SKILL STORE"),
        ("几个图标相像", "技能里灵精术和精灵术看着像，你会怎么分？",
         [("把名字和说明对一下", "p"), ("记住它们各自的图标和位置", "navigation_information_review")], "SKILL"),
        ("下方心法", "技能页右下角列着长生诀、长春功，你该看哪一处？",
         [("看看已学的两本哪里不同", "p"), ("先整理左边真正装着的神通", "b")], "SKILL"),
    ]),
    ("地图上捡什么", "比较搜资源和直接走新路线。", [
        ("第一株草药", "路上找到一株能收的草药，你怎么安排？",
         [("先收，回物品页看看写了什么", "c"), ("记住它的位置，先走一段新路", "w")], "STORE PATH SKILL"),
        ("翻行囊", "回到能看物品的时候，你第一眼查哪一块？",
         [("看这次摸到的草药和仙药", "management_status_review"), ("翻新找到的装备", "b")], "STORE SKILL"),
        ("寻找仙药", "这次出门本来想找功法，又碰到可收的仙药，你怎么选？",
         [("先收仙药，把眼前的发现拿到", "c"), ("沿石墙往下一块地去找功法", "q")], "STORE WORLD PATH"),
    ]),
    ("领悟页上的选择", "观察条件、分支和已学成果的注意。", [
        ("功法经验数字", "修炼页右上写了功法经验，你先看哪儿？",
         [("先看看经验栏，心里有数再点", "management_status_review"), ("先顺着树看自己想往哪个节点走", "g")], "TREE"),
        ("右边金身", "金刚罩树下方分出大梵金身的一支，你先做什么？",
         [("点大梵金身看看是什么", "i"), ("沿已经点开的一边继续看金刚经", "g")], "TREE"),
        ("修炼与物品", "拿到新书以后，物品和修炼两个页签都亮着，你先开哪个？",
         [("开物品，先看看手头还有什么", "management_status_review"), ("开修炼，看看新书能不能领悟", "g")], "TREE SKILL STORE"),
    ]),
    ("进到回合画面", "区分读面板、看幻想演出与继续节奏。", [
        ("草叶小妖出场", "岩洞里出现草叶小妖，你第一眼会看哪？",
         [("看小妖头顶的叶子和绿色", "a"), ("看底下现在能用的格子", "navigation_information_review")], "SPROUT"),
        ("岩洞棕兽", "棕色兽出现时手边图标还很少，你先做什么？",
         [("先认清底部已有的图标", "navigation_information_review"), ("照自己刚习惯的节奏推进这轮", "t")], "BEAR"),
        ("包裹进回合", "回合界面右手边有包裹，你现在会？",
         [("点开看看有没有刚找到的游戏道具", "c"), ("先结束这一轮，再去琢磨物品", "t")], "SPROUT STORE"),
    ]),
    ("换路前准备", "比较完善操作、走新地图和回到当前任务。", [
        ("新难度", "想在下次挑战前换个难度，你准备怎么做？",
         [("先用熟悉的难度再试一遍", "t"), ("试另一档，看熟悉的流程哪里变了", "i")], "STORE"),
        ("两排新技能", "神通页右边刚多几项，你关页前想做什么？",
         [("把现在的装配记一下，之后好对比", "game_recording"), ("先关页，带同一套继续走地图", "w")], "SKILL"),
        ("接下去做哪件", "走过一段石路想歇一下，你会先怎么安排？",
         [("翻修炼，看看最近练到哪儿", "g"), ("走到下一处地标再说", "q")], "TREE PATH STORE"),
    ]),
    ("时间只够一件事", "比较收看当前状态、养成和地图好奇。", [
        ("转过石墙", "石墙那一角还有一块没去，你这次还走过去吗？",
         [("走过去看看角落里有什么", "w"), ("打开技能栏先换一项装配", "b")], "PATH WORLD SKILL"),
        ("心法颜色", "看见已学心法排了几排，你还想把时间花在哪？",
         [("看有没有不同的功法能配起来", "b"), ("回到地图，等下次有新书再整理", "pace_flexible")], "SKILL TREE"),
        ("远处看狐形", "在土路上看到一只狐形小兽和另一条岔路，你会？",
         [("绕近看小兽的样子", "a"), ("沿岔路走走，看路往哪儿拐", "w")], "PATH"),
    ]),
    ("最早记住了什么", "比较世界图、角色外观与寻物动机。", [
        ("刚离开家乡", "想起最初离乡上路，哪一刻更打动你？",
         [("一个红发小人进到大地图的感觉", "s"), ("第一次发现别处还有东西能找", "w")], "STORE WORLD PATH"),
        ("岩洞朝天光", "想起前几次回合画面，更记得哪一点？",
         [("岩壁里透进来一片天光", "a"), ("结束回合和技能都在屏幕下边", "navigation_information_review")], "SPROUT BEAR"),
        ("旷地小生物", "大地图上各色小生物，哪一点留在你脑子里？",
         [("小生物形状颜色都不一样", "a"), ("有它们在的拐角更容易想起", "w")], "WORLD PATH"),
    ]),
    ("功法上手之后", "观察形成搭配、学到更多与辨认反馈。", [
        ("记住第一项神通", "第一次装配一项神通，你最有印象的是？",
         [("能在底下认出自己刚装的那格", "t"), ("有了一个理由去找能接上的下一项", "b")], "SKILL SPROUT STORE"),
        ("金刚树记忆", "回想金刚罩那页，你印象更深的是？",
         [("同一本书能分出几个方向", "g"), ("黄色和紫色的几个圆图标", "a")], "TREE"),
        ("一册册积累", "修炼页上终于多了些功法，你最喜欢哪件事？",
         [("认出又填满了原来空着的一格", "c"), ("有了空间多试一种搭配", "b")], "TREE STORE"),
    ]),
    ("地图留给你的", "比较养成、发现与可辨画面。", [
        ("收过仙药以后", "后来回想第一次找到仙药，哪点更难忘？",
         [("走到没来过的地方才发觉有东西", "w"), ("能把它放进自己的养成计划", "g")], "STORE WORLD"),
        ("草叶和棕色兽", "碰到过两种不同的小兽后，更容易记起哪件事？",
         [("叶子小妖和棕兽一眼就分开", "a"), ("回合栏里自己常用的那几格", "t")], "SPROUT BEAR"),
        ("第一件新装备", "寻宝找到第一件新装备时，你更喜欢什么？",
         [("一点点攒出新物品的感觉", "c"), ("有了想重新试搭配的理由", "b")], "STORE SKILL"),
    ]),
    ("打开下一次", "比较继续原有成长、再探地图和重练节奏。", [
        ("又见一排石墙", "看到一局旧地图，你最想做什么？",
         [("接着走没拐进去的那个路口", "w"), ("再找几样当时路过的东西", "c")], "WORLD PATH STORE"),
        ("翻一页功法", "再次打开这游戏，想先进修炼页是因为什么？",
         [("想把熟悉的树再往下一点", "g"), ("想看看另一本从没练过的书", "i")], "TREE"),
        ("一次打得顺", "试过一种多档挑战后，下次最想看到的是？",
         [("在同一档里自己更弄得明白", "t"), ("改一档后游戏会给什么不同的感觉", "i")], "STORE BEAR"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DIVINITYHUNTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DIVINITYHUNT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里只记录在寻觅功法的这段游玩里，你更想探索、琢磨或继续练什么。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="divinityhuntingsteam", title="寻觅绝世功法", game_ids=["steam-2617140"],
    scope="Yamate 2023年10月19日发行的 Steam Windows 单人本体。题目基于2D大地图、包裹、修炼页与回合画面。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文版主名寻觅绝世功法，Steam 英文名 Divinity Hunting，二者是同一 App。",
        "一手材料限官方产品和简中截图，所有实操题以可见的按钮以及地图、装备和多档难度等已明示功能为基础，不推测未展示的任务。",
        "涉及功法的说明均为虚构界面与资源条件。",
    ],
    modes=[dict(id='default', label="寻觅绝世功法 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
