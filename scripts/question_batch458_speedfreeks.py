"""Dedicated scenes for the Windows 1.0 release of Warhammer 40,000: Speed Freeks.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SPEEDFREEKS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "Steam Windows 正式产品与简中名",
           "https://store.steampowered.com/app/2078450/Warhammer_40000_Speed_Freeks/?l=schinese",
           "正式简中、死亡拉力赛和杀戮车队、兽人车库调配轮毂/涂装、机器人对手和创造模式",
           "同 App 2078450，主机于 2026 年另发"),
    source("LAUNCH", "Wired Productions 1.0 正式发行与功能",
           "https://wiredproductions.com/game-news/warhammer-40000-speed-freeks-launches-on-steam/",
           "2025-05-22 Windows、Free Roam 探索与自定义路线、Trukk、Da Dust Up、Da Gorge、可定制 Pit Boss",
           "只取 Windows 1.0 已推出内容"),
    source("BUILD", "Caged Element 1.0 已上线更新全表",
           "https://steamcommunity.com/app/2078450/discussions/0/591772052728326325/",
           "游戏浏览器、自定义房间、电脑对手和私人局、Free Roam 路线、两地图不同光照、车库功能",
           "本体发布期可玩特性"),
    source("EDITOR", "Wired Productions 创作更新正式发行",
           "https://wiredproductions.com/game-news/speed-freeks-update-unlocks-creativity/",
           "2025-11-27 的 MEK 工坊，显示作者、难度和截图，可收藏用于 Kustom Rally。创造模式有地形建筑装饰与特效，可实时共建",
           "仅已见到地图或该版入口才使用"),
    source("PUBLISH", "官方制作与游玩更新详目",
           "https://store.steampowered.com/news/app/2078450/view/1817483467037178",
           "自制坡道、工坊列表与下载可供编辑、创建 Kustom Rally 选收藏地图、WAAAGH! 外观进度、模式颜色与地图轮换",
           "按 2025-11-27 更新；无需上传自己的地图即可做题"),
    source("COPTA", "Wired Productions 公开 Deffkopta 更新",
           "https://media.wiredproductions.com/pressreleases/waaagh-takes-flight-warhammer-40000-speed-freeks-takes-flight-with-the-new-deffkopta-vehicle-plus-two-intense-new-maps-in-a-free-update-for-orktober/",
           "2025-10-23 的已玩虚构机体与两图，包括 Scrap In Da Yard 立体废料场",
           "只用虚构机体外观与地图，不问现实飞行或机动车操作"),
    source("MARCH", "2026 Steam 已上线选项",
           "https://store.steampowered.com/news/app/2078450/view/1826362059932950",
           "2026-03 的手柄操作替代设置、创建模式手柄可用、Kustom Rally 与编辑器新增检查点计数",
           "涉及新版本的具体菜单仅作替题"),
    source("ORK", "游戏车库角色页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2078450/398ff498b54f6c4d3377ffa398a6eedfeaa5b450/ss_398ff498b54f6c4d3377ffa398a6eedfeaa5b450.1920x1080.jpg?t=1795568485",
           "Kustomize 内可选择不同兽人样子和预设，屏幕右侧模型预览",
           "同 App 官方实机宣传，取画面可见的美术或界面，不依赖旧商店"),
    source("KIT", "Looted Wagon 车库套件图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2078450/95253b6252e67148bd656732ae91f812fb8e7dde/ss_95253b6252e67148bd656732ae91f812fb8e7dde.1920x1080.jpg?t=1795568485",
           "车辆套件面板上有模型预览、套件小图和预设入口",
           "同 App 官方实机宣传，取画面可见的美术或界面，不依赖旧商店"),
    source("DUST", "峡谷暖橙实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2078450/226ae99ac09e4003ef8877b7b0bf1e8bf9d4553e/ss_226ae99ac09e4003ef8877b7b0bf1e8bf9d4553e.1920x1080.jpg?t=1795568485",
           "兽人车、粗糙石墙、高崖、斗篷和摇晃的车体风格",
           "同 App 官方实机宣传，取画面可见的美术或界面，不依赖旧商店"),
    source("SNOW", "雪地图实机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2078450/ss_125ed5c2120ebd18d34d90665dcfc349026cf39f.1920x1080.jpg?t=1795568485",
           "雪地、冰蓝光、前景长轮印与背景大建筑",
           "同 App 官方实机宣传，取画面可见的美术或界面，不依赖旧商店"),
    source("STOMPA", "冰蓝场地的践踏巨机图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2078450/e4756feb45c67eade94c60db09d2e8ecb4ae6c88/ss_e4756feb45c67eade94c60db09d2e8ecb4ae6c88.1920x1080.jpg?t=1795568485",
           "大比例践踏巨机有兽人拼装外形，关卡雪地场景",
           "同 App 官方实机宣传，取画面可见的美术或界面，不依赖旧商店"),
    source("HELI", "Deffkopta 外观",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2078450/50b79a21f7372001617319ee2dd730cb531bf646/ss_50b79a21f7372001617319ee2dd730cb531bf646.1920x1080.jpg?t=1795568485",
           "旋翼、红色拼装外观、面前棕红高地",
           "同 App 官方实机宣传，取画面可见的美术或界面，不依赖旧商店"),
]


GROUPS = [
    ("在车库配出自己的车", "在实际涂装、轮毂与套件之间取舍", [
        ("战车第一笔颜色", "车库能换涂装，也能先换轮毂。你先弄哪样？",
         [("选好整车最显眼的颜色", "a"), ("先换轮毂，看车子的轮廓能变多少", "i")], "STEAM"),
        ("Looted Wagon 的套件预览", "Looted Wagon 的套件有好几种。你想先看哪套？",
         [("挑零件造型最夸张的", "a"), ("先看和我现在这套最不一样的", "i")], "KIT"),
        ("新东西刚解锁", "正式版进度刚解锁了一个车身零件。你会？",
         [("回车库，看看能否配上已有涂装", "a"), ("再跑一场，晚点统一换", "q")], "BUILD"),
    ]),
    ("兽人和战车相配", "从预设、创建的角色情绪和角色的显示看选择", [
        ("两种表情", "兽人预览里一张脸看着凶，另一张更滑稽。你会先装哪种？",
         [("凶点的，更符合我想演的车手", "r"), ("滑稽的，和我的车一出场就看得见", "a")], "ORK"),
        ("结尾会看见谁", "已经知道结尾会出现选过的兽人。开下一场前你还想干什么？",
         [("翻翻有没有和上局反差大的样子", "a"), ("用现在这个，先去比赛", "q")], "LAUNCH"),
        ("直接用预设", "模型旁有预设，也能自己挑。你这次怎么弄？",
         [("选一套预设立刻开局", "pace_flexible"), ("把角色样子自己配到顺眼", "a")], "ORK"),
    ]),
    ("地图要先看哪块", "在可独自开始的游戏形式与真实地图里做选择", [
        ("自由探索前", "自由探索能选一张图自己跑。你会怎么挑？",
         [("回已经跑过的图，把路线认熟", "t"), ("找一张没去过的，先看看景", "w")], "LAUNCH"),
        ("两张发行时的地图", "Da Gorge 和 Da Dust Up 都能选。你今天怎么定？",
         [("进 Da Gorge 看峡谷地形", "w"), ("进 Da Dust Up 试还不熟的路线", "t")], "LAUNCH"),
        ("废料场的新图", "看到 Scrap In Da Yard 可以进，有认识的地图也在。你会？",
         [("进废料场，看高低落差做得怎样", "w"), ("先回熟图，把上一场没看懂的地方补上", "t")], "COPTA"),
    ]),
    ("检查点和赛程", "从虚拟路线、关卡与已显示计数上选择", [
        ("死亡拉力赛开局", "刚进死亡拉力赛，检查点还没遇到几个。你更想弄清什么？",
         [("记住一个个检查点的次序", "navigation_information_review"), ("先感受一回跑到终点的节奏", "t")], "STEAM"),
        ("自己摆检查点", "自由探索里可以顺次放检查点。你会从哪一段开始摆？",
         [("自己熟的那一段，先试能不能跑通", "t"), ("选一段一直没试过的地形当开头", "i")], "LAUNCH"),
        ("路点计数", "Kustom Rally 显示路点数了。进陌生赛道时你先怎么做？",
         [("把计数当参照，知道还剩多少", "management_status_review"), ("先看地图本身怎么指引我", "w")], "MARCH"),
    ]),
    ("先看别人的图还是自己试", "用准确的工坊和可替换的本体功能", [
        ("主菜单角落的地图", "看到 MEK 工坊的一张推荐图，你想怎么处理？",
         [("先点开图片和简介看一遍", "p"), ("直接收藏起来，下回从列表选", "c")], "EDITOR"),
        ("工坊列表有好几张", "工坊里两张图都挺想玩。你凭什么先挑一张？",
         [("看截图，挑画面有意思的那张", "a"), ("读难度提示，挑今天想试的", "t")], "EDITOR"),
        ("原版自由探索的小路", "自己试地图时发现一段没人带路的空地。你会？",
         [("进空地绕一圈，看看还能去哪儿", "w"), ("继续在刚刚跑的路线练习", "t")], "LAUNCH"),
    ]),
    ("自己摆一段路", "区分创造模式素材与本体路线工具", [
        ("先搭什么", "创造模式给你岩石、建筑和装饰。做第一段时，你先放什么？",
         [("先放建筑，定路线要绕哪些地方", "y"), ("先摆装饰，找到喜欢的风格", "a")], "EDITOR"),
        ("下载别人的地图", "工坊上玩过的图能下载来编辑。你现在更想？",
         [("打开编辑页，看看里面怎么搭的", "p"), ("回工坊，再挑张自己没见过的图", "w")], "PUBLISH"),
        ("只用原版地图", "在自由探索里摆了几个点，第一段已经能跑。你做什么？",
         [("先跑一回，再改走起来不顺的地方", "f"), ("接着放点，把后面那一段也定好", "y")], "LAUNCH"),
    ]),
    ("一局想怎么开", "分别取有过经验的机器人局、模式与房间选择", [
        ("自己先试一遍", "回到玩法菜单，一局可以只和电脑玩。你想先做什么？",
         [("开电脑局，熟悉还记不全的地图", "t"), ("回自由探索，照自己的节奏逛", "w")], "BUILD"),
        ("玩法两种都碰过", "死亡拉力赛和杀戮车队都玩过。这会儿再开一局，你想追什么？",
         [("跑完一条检查点赛程", "t"), ("跟着践踏巨机那段大场面走", "r")], "STEAM"),
        ("曾选大家一起玩", "过去你在房间菜单能自己开局，也能挑现成的。你倾向哪样？",
         [("自己设好地图和模式再开", "y"), ("进现成的房，看看大家已经选了啥", "o")], "BUILD"),
    ]),
    ("外观进度与回头", "按已见的菜单与游戏体验操作", [
        ("刚跑完一局", "结束一局后，想再玩前你先看什么？",
         [("看刚试的载具还能换哪些外观", "a"), ("回地图选择，找一张刚才没跑到的", "w")], "STEAM"),
        ("车库预设回来", "在车库换了样子，还留着熟悉的预设。你打算这局怎么摆？",
         [("换回预设，沿用当时那套", "pace_flexible"), ("保留改过的外表，看看上场效果", "f")], "KIT"),
        ("换新手柄布局", "手柄设置里已经能改扳机与摇杆两种操控。你现在会？",
         [("先短开一场试试新的", "i"), ("保留熟悉的一套，直接开始", "t")], "MARCH"),
    ]),
    ("自己记得哪张赛道", "回忆真实美术、体验和虚拟路线", [
        ("峡谷墙面", "回想那段橙红色岩壁沿途，什么画面印象最深？",
         [("高处用废铁搭出的兽人建筑", "a"), ("我第一次认出两段路接起来的位置", "navigation_information_review")], "DUST"),
        ("雪地的画面", "想起雪地关卡，你更容易记住哪处？",
         [("冰蓝光里很显眼的轮印", "a"), ("一路跑过去，建筑慢慢露出来", "w")], "SNOW"),
        ("巨机出现", "玩过杀戮车队后，践踏巨机留给你哪个印象？",
         [("一眼看出大个子是拼装起来的", "a"), ("它从赛道背景贴近时的巨大比例", "r")], "STOMPA"),
    ]),
    ("兽人世界里的造型", "用外形与角色风格回顾玩过的实际内容", [
        ("自己选的兽人", "想到自己车库里那张兽人脸，你为什么会用它？",
         [("它更像我想象里的那位车手", "r"), ("它配我车上的颜色最顺眼", "a")], "ORK"),
        ("战车做成小模型的话", "看过 Looted Wagon 的车库模型，你最记得哪处？",
         [("外壳上堆着奇怪的拼装细节", "a"), ("自己挑出的套件一眼就能认出", "c")], "KIT"),
        ("旋翼车一眼认出", "试玩过 Deffkopta，你想到的是哪部分？",
         [("旋翼下拼了好多零件的造型", "a"), ("它进一张普通地图后那种新鲜感", "i")], "HELI"),
    ]),
    ("曾经反复跑一段", "复盘能继续试的自定义与本体关卡", [
        ("反复过同一个检查点", "死亡拉力赛里最能让你想再跑一轮的是？",
         [("一段我一直没跑顺的地方", "t"), ("想看看熟图再跑一次会发生啥", "w")], "STEAM"),
        ("头一次自己串路", "自由探索第一次连出一条能跑的路线，你最开心哪一点？",
         [("从简单的几个点变成了自己的赛道", "y"), ("熟悉的地方换个跑法就像新图", "i")], "LAUNCH"),
        ("跑别人的奇怪地图", "玩过一张工坊图后，你记得更多的是？",
         [("作者用了哪种我没想过的游玩点子", "i"), ("我照自己的节奏摸熟这条路线的过程", "t")], "EDITOR"),
    ]),
    ("最想从哪个入口回来", "回忆外观、路线或交流的主要动机", [
        ("同一个地图不同光", "玩过同图不同光照版本，哪个理由更让你重来？",
         [("想再看另一种天色下的建筑", "a"), ("想看看环境变了我还能不能认路", "t")], "BUILD"),
        ("捡起拼装想法", "想起最喜欢的那辆战车，哪件事还想再去做？",
         [("回车库试一种完全不同的涂装", "a"), ("开着原来那辆回最喜欢的图", "r")], "STEAM"),
        ("跟人跑同一张工坊图", "一起玩过自制路线后，哪一件更值得再跑一回？",
         [("想和当时玩的人再碰一局", "o"), ("想看看自己现在能不能跑得更顺", "t")], "PUBLISH"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SPEEDFREEKSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SPEEDFREEKS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="一人对电脑是游戏中的局型，不推定为断网离线。按玩家玩过的车库、虚构赛道和比赛界面出题，多个本体场景可替换已见过的工坊或联机场景。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="speedfreekssteam", title="战锤40K：极速狂飙", game_ids=["steam-2078450"],
    scope="Caged Element、Wired Productions 的原生 Windows Steam 本体，2025-05-22 正式版及实际推出的更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "与同 App 旧抢先体验区分。正式版增加了玩家开房、单人机器人局与 Free Roam，并取消了第三方账号要求。",
        "2025-11-27 正式加入创造模式、MEK 工坊和 Kustom Rally。2026 有跨平台和连接更新，不以当前某区或某房仍可连接为答题条件。",
    ],
    modes=[dict(id='default', label="战锤40K：极速狂飙 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
