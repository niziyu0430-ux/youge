"""IL-2 Sturmovik: Battle of Stalingrad, original Steam Windows base package."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ILBOS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("ID", "FOR-GAMES · 斯大林格勒 Steam 简中本体",
           "https://store.steampowered.com/app/307960/?l=schinese",
           "App 307960，正式 Windows 版，简中界面及字幕，2014-10-22；有快速任务、单人生涯和编辑器。",
           "不纳入目录里的其他战区、豪华版或收费叙事任务。"),
    source("PLANES", "IL-2 官方 · 本体八个模型与机型亚型",
           "https://il2-series.com/en/store/item/bos-premium/",
           "斯大林格勒项目的八款标准机体包括两款 Bf 109、LaGG-3 29 型、Yak-1 69 型、IL-2 1942 型、Ju 87D-3、He 111 H-6、Pe-2 87 型。",
           "页面的高级版额外两台机不用于题；Steam 官方对应活动再次确认标准八台。"),
    source("STD", "IL-2 官方 · Steam 25 周年本体说明",
           "https://store.steampowered.com/oldnews/?appgroupname=IL-2+Sturmovik%3A+Battle+of+Stalingrad&appids=307960&feed=steam_community_announcements&l=french",
           "官方活动明确 standard base game 八款和单人生涯；游戏内可另建快速任务。",
           "免费活动仅用来核机型和模式，不称此活动当前还可参加。", "official_support"),
    source("SEASON", "1CGS · 1.104 季节地图实际落地",
           "https://il2sturmovik.com/news/188/update-1104/",
           "本体在冬季地图基础上增加斯大林格勒夏秋及 Lapino 夏秋。",
           "早期旧生涯与后续版本不同；此证据只使用地图的外观，禁止引用实际飞行与军事部分。", "official_support"),
    source("STEPPE", "1CGS · 地图草原、峡沟、峭壁截图",
           "https://il2sturmovik.com/news/366/dev-blog-182/",
           "3.001 的斯大林格勒夏秋地图重做地貌，正式实机图中的草原、峡沟、崖壁和平野可识别。",
           "地形只用于画面，不能表述为现实可复用路线。", "official_support"),
    source("AQM", "1CGS · 单人高级快速任务、时间与天气",
           "https://il2sturmovik.com/news/670/update-4605/",
           "4.605 正式启用高级快速任务。已拥有的斯大林格勒地图可选机型、时间和天气；与普通快速任务不同。",
           "只使用已交付的视觉设置面板，无军事目标与任务手段。", "official_support"),
    source("FREE", "玩家亲测 · 斯大林格勒夏景快速任务自由飞",
           "https://forum.il2sturmovik.com/topic/73017-quick-mission-career-and-single-missions/page/3/",
           "Steam 本体同版本玩家在夏季图使用普通快速任务，单机可无其他敌机看场景。",
           "论坛帖只为事实旁证，不用特定旧版 bug、场地参数或移动方法。", "firsthand"),
    source("CAREER", "1CGS · 3.001 及 Steam 生涯页面",
           "https://forum.il2sturmovik.com/topic/12826-game-updates/?comment=503128&do=findComment",
           "替换旧动态故事的原版新版生涯；Steam 本体页核角色传记、中队历史、每周报纸。",
           "生涯是否可进依 Steam 指南联网条件，不把战役包或付费剧本当成标准本体。同一人跨剧院需要拥有另售内容。", "official_support"),
    source("LOGIN", "IL-2 官方 · Steam 首次进入和离线范围",
           "https://il2sturmovik.com/m/SteamAndIL2AccountGuide.pdf#page=4",
           "官方 Steam 手册说明初次激活后，普通快速任务、脚本和自定义可离线；生涯和多人需联网。",
           "与官网购买记录连接不是题目条件。这是官方文档描述，不承诺区域在线服务。", "official_support"),
    source("LIV", "IL-2 官方 · 本体实机公布与涂装",
           "https://www.youtube.com/watch?v=e4aGYa7QdAQ",
           "官方本体画面有 Yak-1 Series 69、LaGG-3 Series 29、IL-2 1942、Bf 109 F-4 等机库外观和涂装可辨；Paint Scheme 出现在原版界面。",
           "只写游戏内基础涂装和视觉识别，不混创始套装、外部贴图和真机细节。"),
    source("VIEW", "1CGS · 本体界面服务、录像、镜头",
           "https://forum.il2sturmovik.com/applications/core/interface/file/attachment.php?id=44515#page=1",
           "官方功能页列出游戏截图、开始或关闭内部录像、显示 HUD、暂停、简报切换、自由外部镜头、游戏内地图。",
           "题目仅涉及游戏镜头和界面，不给真实飞行方法或快捷键表。", "official_support"),
    source("EDIT", "1CGS · 本体编辑器手册与场景镜头",
           "https://forum.il2sturmovik.com/applications/core/interface/file/attachment.php?id=26072#page=81",
           "编辑器能安排场景镜头，游戏中可从外部角度预览同一地点。",
           "只使用自己制作的虚拟观景内容，不引用游戏手册的真实军事动作、武器、线路或复刻教程。", "official_support"),
]


GROUPS = [
    ("这次打开哪个快捷入口", "本体快速任务、自由场景和实际菜单。", [
        ("普通快速任务和高级菜单", "只想玩一小段斯大林格勒。你开普通快速任务，还是进高级快速任务先看看天气？",
         [("开普通快速任务，我今天主要想随便看看画面", "pace_flexible"), ("进高级快速任务，想先选这个场景的光和天气", "a")], "ID AQM"),
        ("单人夏图的一小趟", "快速任务选到夏季的斯大林格勒。你开一段无其他敌机的自由场景，还是先看看地图上有哪些能选的位置？",
         [("直接开，想在场景里看看伏尔加河", "w"), ("看地图，想先了解这一页都有什么入口", "navigation_information_review")], "SEASON FREE ID"),
        ("已进游戏的两个栏目", "快速任务开始后，你先看看简报上那段字，还是把文字关了先看游戏地图？",
         [("看简报，想知道游戏给这段安排了什么背景", "s"), ("看地图，想认一下河和城市在画面里哪儿", "navigation_information_review")], "VIEW ID"),
    ]),
    ("季节菜单怎么选", "同一套地图可比较的季节与色彩。", [
        ("秋色或雪地", "旧地图你已经认得。再开快速任务，你选斯大林格勒秋季，还是换成冬季？",
         [("秋季，想把树色和河边的颜色多看一眼", "a"), ("冬季，想知道熟悉的地形盖雪后还能否认出来", "w")], "SEASON STEPPE"),
        ("两个夏季场景", "地图菜单里有夏季斯大林格勒和夏季 Lapino。你这一趟先开哪个？",
         [("斯大林格勒，想再看看大河和草原在一张图里的样子", "a"), ("Lapino，还没把这个夏季场景看熟", "w")], "SEASON FREE"),
        ("同一地点试季节", "刚看过夏季那片草原。下一场你在同一张图里换成秋天，还是保留夏色去认别的地方？",
         [("换秋天，想把同一片地方的变化放一起看", "i"), ("留夏季，想先看完刚才还没认出来的地形", "w")], "SEASON STEPPE"),
    ]),
    ("桌面菜单先挑哪个模型", "八台基础机体中的外观与界面。", [
        ("Yak-1 或 LaGG-3", "快速任务能选 Yak-1 69 型和 LaGG-3 29 型。你先看哪个游戏模型的样子？",
         [("Yak-1，想在外部镜头里认一认它的轮廓", "a"), ("LaGG-3，喜欢换个上次没选的视角", "i")], "PLANES STD LIV VIEW"),
        ("同图换 IL-2 或继续", "上一趟用的是 Bf 109 F-4。下一局你换 IL-2 1942 型，还是保留原模型看另外一个季节？",
         [("换 IL-2，想比较机窗和机身的画面", "i"), ("保留上一个，想让季节变化更明显", "a")], "PLANES LIV SEASON"),
        ("看 Pe-2 或默认机型", "这次打开快速任务的机型页，你停下来看看 Pe-2 87 型，还是点自己最熟的一款继续？",
         [("停一下，想看看这台机的外观布局", "w"), ("点熟悉的，今天主要想看看地图", "pace_flexible")], "PLANES STD AQM"),
    ]),
    ("涂装选哪一眼", "本体默认或已可用的颜色，虚拟镜头。", [
        ("先看涂装还是先看地图", "出发前来到了 Paint Scheme 涂装页。你多看几个已可选的外观，还是直接保持默认去看地图？",
         [("多看看，想选一个外部镜头里最好认的", "a"), ("保持默认，想把今天的时间留给地图", "w")], "LIV VIEW AQM"),
        ("同一场景多看一眼", "你刚给本体模型换了个可选涂装。开下一趟前是先看模型的轮廓，还是把这次画面留张截图？",
         [("先看轮廓，想比较换了颜色还认不认得出来", "a"), ("留截图，换过以后想找得到这次的样子", "game_recording")], "LIV VIEW PLANES"),
        ("换外观还是换地点", "已经在一个季节看清外观了。下一趟不改地点先试另一个可选涂装，还是保留原装换地方？",
         [("先换外观，看这片背景会把颜色衬成什么样", "creative_edit_trial"), ("换地方，想看看本体地图新的角落", "w")], "LIV VIEW SEASON"),
    ]),
    ("场景先动什么", "时间、天气和地图屏幕的实际 UI。", [
        ("同一处改时间或天气", "高级快速任务选好了斯大林格勒。你先改时间看光线，还是先改天气看云？",
         [("改时间，想看看河面光会不会跟着变", "a"), ("改天气，想试屏幕上哪种云最合我口味", "creative_edit_trial")], "AQM ID"),
        ("留时段或留云", "刚在高级快速任务里试了一趟多云的画面。下一次你留天气改时段，还是留时段换种天气？",
         [("留天气，想看同一种云到别的时段会怎样", "a"), ("换天气，想看同一个时段是哪里变化最明显", "i")], "AQM ID"),
        ("整页地图和满屏画面", "已经进了一段单人场景。你暂时把 HUD 收起来看整幅图，还是先把游戏内地图打开看一眼？",
         [("收 HUD，想看看没文字的画面", "a"), ("先看地图，想认一认刚进的是哪一块", "navigation_information_review")], "VIEW SEASON"),
    ]),
    ("录下以后怎么看", "可录制的游戏片段和真实镜头选择。", [
        ("截图或保存一段游戏", "快速任务刚进到想看的河湾画面。你留一张截图，还是录它接下来几秒的游戏画面？",
         [("截图，有这个角度一张就够了", "game_recording"), ("录一段，想留住背景在镜头里的变化", "a")], "VIEW SEASON FREE"),
        ("从窗内或外面看", "有一段画面想回看。你从座舱窗框看，还是用外部镜头多看模型和场景？",
         [("窗框，保留当时坐在里面的感觉", "r"), ("外部，想知道从旁边画面是什么样", "w")], "VIEW LIV"),
        ("记录一条还是重新开一趟", "刚保存了一段有秋色的游戏录像。你先回看它，还是用同一季节再开一段取景？",
         [("先回看，想挑一处最该留的画面", "game_recording"), ("再开一趟，想试一个刚才没看到的背景", "i")], "VIEW SEASON"),
    ]),
    ("多看点故事还是多试画面", "以快速任务为主，生涯记录可替换。", [
        ("画面结束再开哪张", "刚结束一段单人快速任务。你用同一个季节改时间再开，还是先看一张新季节的地图？",
         [("改时间，想看看这熟地方随光线变成什么样", "i"), ("换季节，想看地图菜单还有哪些样子我没开", "w")], "AQM SEASON"),
        ("生涯刚建角色", "如果你曾进过单人生涯，建立虚拟飞行员时，你先多读两份角色传记，还是先看页面上的中队历史？",
         [("读传记，想找一个愿意一直跟着的人", "r"), ("看历史，想先弄懂这段故事的背景", "s")], "CAREER ID LOGIN"),
        ("每周报纸或角色记录", "生涯已经过了一周。在游戏里你先看这周的报纸，还是继续翻自己虚拟飞行员的记录？",
         [("读报纸，想弄明白游戏这周讲到了哪里", "s"), ("翻自己的记录，想知道这几天玩到了什么", "management_status_review")], "CAREER ID LOGIN"),
    ]),
    ("让一个场景变好看", "编辑器可选项目、独立单人与地图选择。", [
        ("内置场景换光还是换图", "没有开其他战区。就用斯大林格勒，你是换一个时段继续看同一景，还是去 Lapino 看看？",
         [("留斯大林格勒，想看看这一次光线能差多少", "creative_edit_trial"), ("去 Lapino，地图上有些地方我还没认过", "w")], "SEASON AQM"),
        ("编辑器里的取景", "如果摆过斯大林格勒的观景镜头，你先留个能看清河岸的远景，还是试一个看得到地面纹理的近景？",
         [("远一点，想把河岸整个形状留下", "a"), ("近一点，想试试这块地的纹理好不好看", "creative_edit_trial")], "EDIT STEPPE"),
        ("晴天和云层留下哪档", "选了喜欢的季节后，你先开一段光线清楚的游戏场景，还是选有些层次的云再开？",
         [("光线清楚，想看河和岸边的颜色", "a"), ("云多一点，想看看场景会上怎样的颜色", "creative_edit_trial")], "AQM SEASON"),
    ]),
    ("最像斯大林格勒地图的样子", "真实地图的虚拟造景与色彩。", [
        ("草原或大河", "回想夏季图，你脑中先出现一大片草原，还是城市旁那条伏尔加河？",
         [("草原，游戏一眼看远的地方很容易认", "a"), ("伏尔加河，我总先靠它认出是哪张地图", "w")], "STEPPE SEASON FREE"),
        ("开过两季后", "玩过斯大林格勒秋冬两季后，你对秋天的树色更有印象，还是冬天整幅淡色的画面？",
         [("秋天，几块颜色放在一起太好认", "a"), ("冬天，第一次能认出雪下面原来熟悉的形状", "w")], "SEASON STEPPE"),
        ("小场景和大场景", "你更能想起斯大林格勒远处的草原，还是较少打开的 Lapino 夏季？",
         [("草原，打开就能看到画面的尺度", "a"), ("Lapino，因为没玩过几趟总想再去看看", "w")], "SEASON STEPPE"),
    ]),
    ("从哪个角度记住它", "游戏外观、记录与本体模型。", [
        ("机身和窗框", "回想 Yak-1 的游戏画面，先出现整台模型的外形，还是座舱窗框里框住的景色？",
         [("整台模型，一拉开看到轮廓就认出来", "a"), ("窗框，感觉自己正在看那张图", "r")], "PLANES LIV VIEW"),
        ("录像里切到外部", "回想自己回看的那段游戏录像，更记得第一次切到外部镜头，还是留下的一张游戏截图？",
         [("镜头，换视角才看清背景长什么样", "i"), ("截图，我每次翻回去都能认出是这段", "game_recording")], "VIEW"),
        ("改日照还是地图换季", "记住屏幕变化的一次是调了时段后光线变了，还是换季后认出原来熟悉的河？",
         [("改时段，同一地方换了光就像新画面", "creative_edit_trial"), ("换季，想不起来时看河就知道是哪一段", "w")], "AQM SEASON"),
    ]),
    ("哪种故事片段留下了", "本人已有的历史主题与简报文本。", [
        ("简报开头还是进场后", "最先想起单人快速任务里的什么？进场看到地图和季节，还是自己认真读过一回游戏简报？",
         [("地图和季节，画面一换就知道到哪了", "a"), ("简报，有文字时对这趟游戏更有印象", "s")], "ID VIEW SEASON"),
        ("虚拟角色和报纸", "如果玩过生涯，最先想起给虚拟飞行员挑传记，还是第一次读到游戏的每周报纸？",
         [("传记，选了这个人以后更想跟着走", "r"), ("报纸，喜欢从游戏文档里对上事情的时间", "s")], "CAREER ID LOGIN"),
        ("中队背景或初次打开发布页", "玩过生涯后，你更记得中队历史那一页，还是第一次看见斯大林格勒作为生涯战区出现？",
         [("中队历史，先有背景才更想往下走", "s"), ("选择战区，熟悉的地方突然有一段能跟着看的故事", "w")], "CAREER ID"),
    ]),
    ("留个画面给别人", "所玩版本、季节与本体菜单。", [
        ("入门时先看哪一种", "朋友只看一幕。你给他看原版涂装和机库画面，还是给他看冬季地图上的河？",
         [("看机库，我一眼认出本体最熟的一台机", "a"), ("看冬地图，先给他看熟悉的大河是什么样", "w")], "LIV VIEW SEASON"),
        ("留一张不用配文字的", "你先想分享关掉 HUD 的画面，还是近处就能认出老模型的一张图？",
         [("关 HUD 那张，少点界面字留给景色更多地方", "a"), ("模型那张，会想起自己第一次选这款的样子", "r")], "VIEW LIV"),
        ("天气菜单或保存的轨迹", "说到这作自己的记忆，你先想到高级快速任务能挑时间天气，还是能回看以前录的一段？",
         [("调时间天气，有时真想在同一地方过好几回", "i"), ("回看旧记录，想留住以前最喜欢的一段画面", "game_recording")], "AQM VIEW"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ILBOSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ILBOS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="按本人在 Steam 斯大林格勒本体里体验过的游戏界面和造景作答。生涯或编辑器没碰过时可换题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="il2stalingradsteam", title="IL-2捍卫雄鹰：斯大林格勒战役", game_ids=["steam-307960"],
    scope="Steam 正式 Windows 斯大林格勒标准本体，斯大林格勒季节地图、游戏单人设置、机库、保存的录像与已体验的单人生涯菜单。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方简中《IL-2捍卫雄鹰：斯大林格勒战役》，英文 IL-2 Sturmovik: Battle of Stalingrad，Steam 2014-10-22。与同系列莫斯科、库班、韩国和旧 IL-2 分开。",
        "标准版八款，题里出现的 Yak-1 Series 69、LaGG-3 Series 29、Bf 109 F-4、IL-2 1942 型和 Pe-2 Series 87 都是本体名单。无豪华机体、涂装包和付费剧本。",
        "主问题均可按单人快速任务、可选自定义或录像回答。官方 Steam 手册记录初次在线鉴权，之后快速、自定义和脚本任务可离线；生涯需要联网，不作为主问题条件。",
        "题面只问游戏 UI、色彩、区域、录像和角色报纸，回避所有现实操作与作战方案。",
    ],
    modes=[dict(id='default', label="IL-2捍卫雄鹰：斯大林格勒战役 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
