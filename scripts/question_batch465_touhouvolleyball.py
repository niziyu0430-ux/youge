from question_authoring import SIGNALS, pack


PREFIX = "TOUVOL465"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中《东方排球》", "https://store.steampowered.com/app/3813380/Touhou_Volleyball/?l=schinese", "official_store", "正式简中名、Windows、1v1、发球、接球、跳跃、扣球及在线对战。", "独立本体"),
    reference("DEV", "现行 Steam 中文 API 元数据", "https://store.steampowered.com/api/appdetails?appids=3813380&l=schinese", "official_documentation", "2025-06-27 商店发行、月影工房当前制作发行名、Win x64、音量控制。", "以当前元数据覆盖早期页面的制作名"),
    reference("DEPOT", "Steam Windows 分发状态", "https://steamdb.info/app/3813380/depots/", "community_reference", "Windows x64，public 20367323。", "只作分发证据"),
    reference("CLIP", "Steam 官方正式游戏实机片", "https://video.akamai.steamstatic.com/store_trailers/3813380/636363787/ada4d6e5291911e3471d0c0da2de913ced3e9bd3/1759639243/hls_264_master.m3u8", "official_documentation", "0–15 秒灵梦对咲夜 AI、比分与落点反应，16–24 秒魔理沙和琪露诺、回合提示，随后有魂魄妖梦。左上为 offline 时，无须在线。", "只采用实际 PC 游戏画面"),
    reference("RE", "开发者 1.2 再战公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1813041031334988", "official_documentation", "1.2 已添加 Rematch。", "已发布版本"),
    reference("END", "开发者 1.2 的结算实机画面", "https://clan.akamai.steamstatic.com/images/45658740/92785a9beb8a0631c5cd35eb20a16eeb5f20f1a9.png", "official_documentation", "5:15、离线、魔理沙 AI 获胜、右上紫色再战与红色退出。", "只按截图事实，不推断所有比赛的终局规则"),
    reference("BGM", "开发者 1.1 音乐更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1811772772563220", "official_documentation", "公开版添加背景音乐。", "区别最早未加背景音乐的版本"),
    reference("GROUND", "Steam 首发版玩家实玩，贴地冲刺与角色卡", "https://steamcommunity.com/profiles/76561198103530451/recommended/3813380/", "firsthand_gameplay", "本体有共用的贴地冲刺，低球被轻轻挑起，角色选项有咲夜 Precision，AI 和线上匹配。", "只用与官方画面相符、未被 1.1 或 1.2 改掉的机制"),
    reference("SETTINGS", "Steam 1.2 玩家实玩，音量下拉和画质选择", "https://steamcommunity.com/id/catimesa/recommended/3813380/", "firsthand_gameplay", "可从音量下拉项选档、可选画质、1.2 仍有贴地冲刺。", "不采纳关于性能或画质影响的主观结论"),
    reference("HALT", "Steam 玩家实玩，对局得分后有短暂停顿", "https://steamcommunity.com/id/cheesytaco1230/recommended/3813380/", "firsthand_gameplay", "得分显示后比赛进入下一球，未有连续无停顿模式。", "与正式实机片的得分提示对照"),
    reference("PAIR", "Steam 实机图，灵梦和魔理沙", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3813380/149ab1b99bfc0cee2c576b67ceeaecd7c3d58982/ss_149ab1b99bfc0cee2c576b67ceeaecd7c3d58982.1920x1080.jpg", "official_documentation", "灵梦与魔理沙实际出现在球场，显示比分、白色球尾、Ping。", "用于版本、构图和回顾"),
    reference("ICE", "Steam 实机图，咲夜对琪露诺", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3813380/6098e5292704cc0e865c50e039ce54436808b269/ss_6098e5292704cc0e865c50e039ce54436808b269.1920x1080.jpg", "official_documentation", "咲夜在左半场跳起，琪露诺站在右半场，过网高球有白色尾迹。", "不用此图推断专属技能"),
    reference("YOUMU", "Steam 实机图，妖梦与灵梦", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3813380/04c395fd0edd3b8dd86be56a2c71985bad8fb5ab/ss_04c395fd0edd3b8dd86be56a2c71985bad8fb5ab.1920x1080.jpg", "official_documentation", "妖梦和灵梦在两半场，比分 2:2，白色排球从高处落向灵梦。", "可直接将此作为设想状态"),
]


SLOTS = [
    ("开局怎么选", "在本体选人、离线入门和开始匹配之间行动。", [
        ("进球场前，你这次想选灵梦还是魔理沙？", "PAIR CLIP",
         [("灵梦，先用最熟悉的脸上手", "r"), ("魔理沙，想看看换人后接球什么感觉", "i")]),
        ("还没摸准这作的起跳，菜单能玩离线和线上。你先开哪种？", "CLIP STORE END",
         [("离线先和 AI 打几球", "t"), ("先找真人，看看他们怎么打", "o")]),
        ("咲夜的选人标签写着 Precision。你会？", "GROUND ICE",
         [("先选咲夜，看实际回击是什么样", "i"), ("先用熟人，把动作弄明白再换", "t")]),
    ]),
    ("低球队的两种解法", "在见过的低球和冲刺里选马上处理或留在落点。", [
        ("球已经落到膝盖附近。你想用贴地冲刺还是普通接球？", "GROUND CLIP",
         [("试一次贴地冲刺，把低球挑起来", "i"), ("在落点附近等，用自己熟的接法", "t")]),
        ("刚看见灵梦贴地冲了出去。下一球你想怎么学？", "GROUND CLIP",
         [("把冲刺的时机试熟", "t"), ("先留着不用，看看普通接球多稳", "p")]),
        ("对面打回一记很低的球。你上次冲早了，这次会？", "GROUND CLIP",
         [("等它下来再用贴地冲刺", "t"), ("这球照平常那样接，先留住回合", "q")]),
    ]),
    ("高球落在哪", "游戏里叫得上名的不同对局位置和回球时机。", [
        ("灵梦这边比分 2:2，球正从头顶落下。你想怎么回？", "YOUMU GROUND",
         [("先跳起来，在空中争取碰到它", "t"), ("等球下来些，再在下方接", "p")]),
        ("咲夜把球从高处送过了网，你用的是琪露诺。你先看什么？", "ICE STORE",
         [("先看白线，猜球会在哪落", "p"), ("盯着球，跟着它挪位置", "w")]),
        ("魔理沙接球后球又飞得很高。下一拍你更想练什么？", "CLIP GROUND",
         [("在半空赶上球时的出手时机", "t"), ("接住落下来的球，把回合留住", "q")]),
    ]),
    ("比分的压力", "蓝红记分、得分提示和实机差距影响回合选择。", [
        ("蓝方 0:2，轮到你要接球。你想先把哪件事做好？", "ICE STORE",
         [("接下来先让球回到对面", "q"), ("找一次空中扣回去的机会", "t")]),
        ("一球结束，屏幕刚跳出咲夜 AI 得分。你会先干嘛？", "CLIP HALT",
         [("想想刚才球打在哪落地", "p"), ("不多想，赶快准备下一球", "f")]),
        ("刚追到 4:4，自己也开始跟得上了。下一分你会？", "CLIP STORE",
         [("延续前一分用顺了的接法", "q"), ("试一次没敢用的空中扣球", "i")]),
    ]),
    ("回球角度", "利用该作实际眼前关系练习，不许愿能精确指定球路。", [
        ("球来到人物身前，你有机会打回去。你更想试哪种？", "GROUND STORE",
         [("趁球在身前，试着扣回对面", "t"), ("先调到球下方，把球顶起来", "p")]),
        ("灵梦对魔理沙时，你刚把高球顶回去。下一次想试什么？", "PAIR CLIP GROUND",
         [("照刚才的位置，再打出一次", "t"), ("换个站位，看看球会往哪走", "i")]),
        ("一球打出很长的白尾迹，下一球你想关注什么？", "PAIR ICE CLIP",
         [("留意球一离手之后会拐到哪", "p"), ("试着跟住更快的回击", "t")]),
    ]),
    ("出声和设置", "在正式背景音乐、双方回合或可见联网状态中偏重不同东西。", [
        ("有背景乐的版本刚开球，你会把音量先往哪边调？", "DEV BGM SETTINGS",
         [("保留能明显听到背景音乐的档", "a"), ("先调低，专心追眼前的球", "t")]),
        ("一局下来球场挺小。想再试时，你会先改什么？", "SETTINGS CLIP",
         [("看画质菜单，把画面调到习惯的档", "y"), ("设置先不动，就在同个场地再打一局", "t")]),
        ("线上场左上有 Ping，球在你这边回弹。你会更留意什么？", "PAIR ICE",
         [("扫一眼连接数字，再准备接球", "y"), ("眼睛跟球走，打完这局再看", "q")]),
    ]),
    ("结算后的决定", "与 1.2 的再战和退出真实按钮关联。", [
        ("5:15 输给魔理沙 AI，紫色再战按钮亮着。你会？", "RE END",
         [("马上再打一遍，看能不能追几分", "t"), ("先退出来，这次换个人物再打", "i")]),
        ("一局离线打得顺，进了结算。你想接着干嘛？", "RE END STORE",
         [("点再战，把刚接顺的几球再练练", "t"), ("退出，找真人打一回", "o")]),
        ("终于打过了熟悉的对手。你先看哪边？", "RE END",
         [("看最后比分，记一下打到了多少", "k"), ("按再战，趁手热再打一次", "f")]),
    ]),
    ("选下一轮对手", "在同一正式版中用角色、对手或当前要练的东西作决定。", [
        ("这次只想玩一小会儿。你会再打离线 AI 还是出去排线上？", "CLIP END STORE",
         [("就打一盘离线，马上能进球场", "q"), ("去匹配，想看看真人的节奏", "o")]),
        ("你用妖梦接了几球，又想试别的。下一局更愿意？", "YOUMU STORE",
         [("继续用妖梦，把落球看得更准", "t"), ("换灵梦，看看自己跟得上哪一个", "i")]),
        ("连输给咲夜 AI 几局。下次你更想做什么？", "CLIP GROUND",
         [("继续打她，先适应这位对手", "t"), ("自己也选咲夜，体验她的角色手感", "r")]),
    ]),
    ("球场初印象", "早期看到的布景和身体反应，区别画面与目标。", [
        ("第一次看红白灵梦和黑帽魔理沙隔网站着，你记住什么？", "PAIR CLIP",
         [("两人变成小小一只的画风", "a"), ("他们认真打一对一这件事", "r")]),
        ("第一次看到场内排球拖着亮亮的尾巴，你更记得？", "PAIR ICE",
         [("白线划过像素场地的样子", "a"), ("我居然能跟着白线判断球往哪走", "p")]),
        ("妖梦和灵梦那种很小的球场，哪点更合你口味？", "YOUMU STORE",
         [("一个画面就能看到两边的反应", "p"), ("两个小人能在里面跳得很高", "a")]),
    ]),
    ("接住一球的手感", "可用早期回球分出尝试技巧、连回合和场地阅读。", [
        ("第一次在这作接住一个高球，你更记得什么？", "CLIP STORE",
         [("跳起来刚好撞上的那一拍", "t"), ("球重新过去，回合还在打", "f")]),
        ("贴地冲刺第一次把低球顶起来时，什么让你记得它？", "GROUND CLIP",
         [("突然发现多了一个救低球的办法", "i"), ("在球碰地前接住了那一下", "t")]),
        ("你打出过一记白尾迹很长的扣球吗？更记得哪一点？", "STORE PAIR",
         [("那一下的亮光和飞出去的样子", "a"), ("比分跳了一格时的痛快", "k")]),
    ]),
    ("谁在另一侧", "不同的电脑、真人和熟悉人物留下的体验。", [
        ("第一次和咲夜 AI 打，你最有印象的是？", "CLIP ICE",
         [("看她起跳后我也开始盯起跳时机", "t"), ("她和灵梦同框的像素小人", "a")]),
        ("和真人连打几局后，哪一段更有印象？", "STORE PAIR",
         [("两边打久了，开始看懂对方的节奏", "p"), ("互相抢救一球，连着谁都没打丢", "o")]),
        ("看到琪露诺也进了这块球场，你更想起什么？", "ICE CLIP",
         [("她站在另一边，球飞过她头顶", "a"), ("我看到她上场就想选人再试一场", "r")]),
    ]),
    ("留在结算前后", "对正式版计分、背景和再战构成的具体印象。", [
        ("第一次屏幕报出得分方、等着下一球时，你记得哪种感觉？", "CLIP HALT",
         [("看到领先了，心里踏实一点", "k"), ("短暂停一下正好回想刚才那一球", "p")]),
        ("第一次发现结算能再来一局，你更喜欢这个按钮哪点？", "RE END",
         [("立刻再试，动作熟了就能用上", "t"), ("能跟同一个对手多打会儿", "o")]),
        ("如果更新后听过了球场背景乐，什么更让你想起比赛？", "BGM CLIP",
         [("音乐从开球一路跟过来的感觉", "a"), ("跑位和球来回时自己找到的节奏", "t")]),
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
            'interpretation_boundary': "只写 App 3813380 的一对一球场、离线 AI、线上对战、同局的接球与选人、音画设置和结算。与《Touhou Volleyball Danmaku》及《Touhou Brawl》的排球模式区分。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.touhou-volleyball", "东方排球", ["steam-3813380"],
    "《东方排球》Touhou Volleyball，现 Steam 制作与发行名为月影工房，旧商品页称 FIVE DUCK GAMES。2025-06-27 Steam 商店发行，Windows x64 公版 20367323，含 1.2 再来一局更新。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("实机可见离线 AI，即使商店分类重点列在线对战。没有虚构生涯、角色专属必杀、二对二、其他球场或转职。",
           "左上角的 Frame 或 Ping 与球上方的量持续变化，问题只问实机可见数字，不把中央量认作正式计时器。",
           "同一位置至少一项用早期比赛和离线功能，无须在线匹配或达成特定比分。",),
)]
