from question_authoring import SIGNALS, pack


PREFIX = "SHTOWN"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam｜SILENT HILL: Townfall", "https://store.steampowered.com/app/1636440/SILENT_HILL_Townfall/?l=schinese", "official_store", "原生 Windows、正式版、地区语言、第一人称和 CRTV。", "1636440"),
    reference("REL", "KONAMI｜Townfall 发售公告", "https://www.konami.com/games/eu/en/topics/19323/", "official_documentation", "2026-09-24 正式发售、圣阿梅利亚与本篇身份。", "欧洲时间公告；不使用豪华版奖励"),
    reference("OFF", "KONAMI｜Townfall 本篇玩法", "https://www.konami.com/games/eu/en/products/shtf/", "official_documentation", "西蒙·奥德尔、浓雾小镇、便携 CRTV 及信号中的故事碎片。", "KONAMI 正式本体"),
    reference("P1", "PowerPyx｜抵达章实玩收集记录", "https://www.powerpyx.com/silent-hill-townfall-part-1-arrival-collectible-locations/", "firsthand_gameplay", "海岸、旅馆、客房服务单、CRTV日期线索、佐伊的家、诊所及药房道具。", "第一部本篇，各题只采用可见信息与可选探索"),
    reference("P2", "PowerPyx｜佐伊章实玩收集记录", "https://www.powerpyx.com/silent-hill-townfall-part-2-zoe-collectible-locations/", "firsthand_gameplay", "佐伊起始房间、邮件、社区花园、镇里文件、诊所往来。", "第二部本篇"),
    reference("P3", "PowerPyx｜病患章实玩收集记录", "https://www.powerpyx.com/silent-hill-townfall-part-3-the-patient-collectible-locations/", "firsthand_gameplay", "医疗中心、地图、明信片、患者名单和西蒙的手环。", "第三部本篇"),
    reference("P4", "PowerPyx｜克拉拉林地实玩记录", "https://www.powerpyx.com/silent-hill-townfall-part-4-clara-woods-collectible-locations/", "firsthand_gameplay", "林地与 CEG 大厅地图、档案、CRTV彩色显影谜题。", "第四部本篇"),
    reference("FC", "PowerPyx｜Townfall 实玩收集总览", "https://www.powerpyx.com/silent-hill-townfall-collectible-guide-100-walkthrough/", "firsthand_gameplay", "提示与标准解谜模式、线索和可选文档、电话、信号与发现统计。", "适用两个原版解谜档位"),
    reference("ZH", "游民星空｜寂静岭小镇陷落和中文实玩文件", "https://www.gamersky.com/handbook/202609/2217407.shtml", "firsthand_gameplay", "中文通称、抵达、客房服务单、临岸区、线索和文件简中名称。", "不用中文媒体通称替代官方原名"),
    reference("BUILD", "SteamDB｜1636440 Windows public", "https://steamdb.info/app/1636440/depots/", "community_reference", "Windows public Build 26168151。", "只用于版本"),
]


SLOTS = [
    ("海雾里的开场", "开场接电话、广场拿地图，以及第一只便携电视是不同动作。", [
        ("西蒙从码头进镇后拿到临岸区地图。你会怎么用？", "REL P1",
         [("先看清广场和来时的路", "q"), ("边逛边开地图，走过再认", "w")]),
        ("第一次拿起便携 CRTV，你想先看什么？", "OFF P1",
         [("试调几次，看看画面怎么变", "t"), ("先读眼前的客房服务单", "p")]),
        ("到达广场，雾里的店面和下一个目标都能看见。你怎么走？", "OFF P1",
         [("选一家路过时就好奇的店", "w"), ("先奔着地图上的目标走", "q")]),
    ]),
    ("旅店的纸和画面", "三种早期信息呈现，避免替代仅在同一扇门前。", [
        ("旅店日期谜题卡住时，你会先重看哪条线索？", "P1 ZH",
         [("桌上的客房服务单", "p"), ("便携 CRTV 里的那段广播", "t")]),
        ("走到旅店前台，手上已有下一步线索。你会仔细读前台公告吗？", "P1 ZH",
         [("先读完，看看镇上的人怎么说", "s"), ("看一眼跟眼下有关的部分就走", "q")]),
        ("在临岸区第一次收到可选信号，你会停多久？", "OFF P1",
         [("听完，想知道说话的人是谁", "s"), ("确认有收录就继续走", "c")]),
    ]),
    ("进佐伊家先看哪儿", "可选家书、电脑邮件与早段单页文件用途不同。", [
        ("在佐伊家翻到手写信，电话和房间都还没看。你先做什么？", "P1 ZH",
         [("把信读完，再到楼上看看", "s"), ("先看看屋里其他房间有什么", "w")]),
        ("佐伊电脑亮了，收件箱里不止一封。你先怎么翻？", "P1",
         [("先找跟眼前谜题有关的邮件", "p"), ("按顺序逐封看，拼一拼她的处境", "s")]),
        ("进彼得报刊店看到柜台字条，你会怎么处理？", "P1",
         [("读一下，想知道当时镇里发生了什么", "s"), ("先找去佐伊家的线索，字条稍后读", "q")]),
    ]),
    ("镇里散落的物件", "实际的明信片、临岸区支线与每处文件。", [
        ("离开旅馆沿临岸区走，看到一张怪异明信片。你会怎么做？", "P1 FC",
         [("拿起来端详，记清在哪儿找到", "c"), ("扫一眼，继续去找佐伊", "q")]),
        ("在诊所前台，巡诊表和通往里的路都在眼前。你先？", "P1 ZH",
         [("读巡诊表，顺便弄明白这地方过去做什么", "s"), ("先沿着剧情目标进里面", "q")]),
        ("进药房，柜台上的补货问题记录在眼前。你打算怎么逛？", "P1",
         [("把旧记录读完，再看播的是什么", "s"), ("打开 CRTV 先找这间店的信号", "p")]),
    ]),
    ("解谜用哪类信息", "谜题设置可开局回答，另两处基于实际线索但不出答案。", [
        ("开始时看到解谜有提示和普通两档，你会怎么选？", "FC",
         [("开普通，自己把线索接起来", "p"), ("开提示，少卡一阵，早点知道故事后续", "s")]),
        ("药房有屏幕里的提示和纸面信息。你先看哪边？", "P1",
         [("从 CRTV 的播报找对应关系", "p"), ("先看看架旁和墙上有什么信息", "w")]),
        ("医疗中心里，患者名单和西蒙手环都能翻。你习惯先核哪边？", "P3",
         [("把名单里的资料顺一遍", "y"), ("从西蒙身上的线索开始对照", "p")]),
    ]),
    ("路标与路线", "地图分开于个人探索，包含首章和不同可探索阶段。", [
        ("进入医疗中心看到墙上有地图，你会怎么做？", "P3",
         [("先看病房怎么连", "q"), ("先在近处转转，有需要再看", "w")]),
        ("走到克拉拉林地，发现有一份区域地图。拿了之后往哪儿走？", "P4",
         [("跟地图找本来要去的地方", "q"), ("挑一处之前没听过的地标", "w")]),
        ("在广场边发现一家地图能认出的店。你没进过，怎么办？", "P1",
         [("趁现在进去找找故事碎片", "w"), ("先把临岸区主线走下去", "q")]),
    ]),
    ("串起镇里的消息", "电话、佐伊邮件和两种信息换题，皆可选择是否多留一会。", [
        ("旅馆前台公告上留下电话。出去后，你会怎样处理？", "P1",
         [("去游戏里的公用电话听听内容", "s"), ("记下号码，先去广场", "q")]),
        ("佐伊那段从她家开始，桌上的告示和一封邮件都能看。你先看哪边？", "P2",
         [("先找她本人收到的邮件", "r"), ("先看镇里发的告示", "s")]),
        ("走到临岸区广场，CRTV 又有信号。你会在哪儿停一下？", "OFF P1",
         [("就在这儿调到能听清再走", "t"), ("先在广场认清路，之后再回这儿", "w")]),
    ]),
    ("眼前的谜面和旁边的小事", "CRTV颜色与社区、公园实物三类，含首部进门早期替换。", [
        ("碰到克拉拉林地的彩色信号谜题，你先看哪里？", "P4",
         [("先看每格颜色和屏幕提示", "p"), ("先看旁边店里留下的告示", "s")]),
        ("佐伊到社区花园时，你会去看棚里放了什么吗？", "P2",
         [("走过去，看看附近还留了什么", "w"), ("不绕过去，先把她眼前的事办完", "q")]),
        ("旅店谜门打开，洗手台还有一张便笺。你会读完再离开吗？", "P1 ZH",
         [("读完，想知道房间里还有谁的故事", "s"), ("先跟着新开的路走", "w")]),
    ]),
    ("西蒙抵达时", "开场可回顾的环境视觉、声音和角色出发点。", [
        ("西蒙第一次走上圣阿梅利亚的码头，什么让你记到后来？", "REL OFF P1",
         [("船和水面被雾压得很近", "w"), ("声音从看不清的地方传过来", "a")]),
        ("广场周围那些不说话的店，你愿意回头看哪一点？", "P1",
         [("招牌、柜台还像有人每天用", "h"), ("停业后留下的短纸条", "s")]),
        ("刚开始在第一人称里拿着 CRTV，你最想弄清什么？", "OFF P1",
         [("那些零碎的声音和影像在说什么", "s"), ("怎样把反复飘走的画面对清楚", "t")]),
    ]),
    ("换个角色看同一座镇", "佐伊视角、两次看诊所、首部读到的私信各可单独回答。", [
        ("开始用佐伊的视角时，你最想把哪件事对上？", "P2",
         [("她对西蒙究竟了解多少", "r"), ("先前在她家见过的东西有何来由", "p")]),
        ("西蒙和佐伊都走过诊所。你更愿意回看什么？", "P1 P2",
         [("两次进去时对同一地方的印象", "w"), ("换人后，之前没懂的情节就能接上", "s")]),
        ("初读佐伊家里那封信，你后来更记得什么？", "P1",
         [("光看措辞就能想象她当时怎么想", "r"), ("它和后来读到的其他文字凑到一起", "p")]),
    ]),
    ("哪些细节值得停下", "发现、纸张、屏幕三种不同记忆。", [
        ("后来找到的东西很杂。哪一类发现最能留住你？", "FC P1",
         [("客房单、工作表这类镇民留下的纸", "s"), ("可选的怪异明信片", "c")]),
        ("诊所和药房的日常记录给你什么印象最深？", "P1 ZH",
         [("哪怕故事还没说明，也能猜到镇子怎么变了", "p"), ("这两家店原来的日常一点点有了画面", "h")]),
        ("想到临岸区那几段不稳定的 CRTV 播报，什么更吸引你？", "OFF P1",
         [("噪声散去、终于听清的一瞬间", "t"), ("多一段能补懂故事的话", "s")]),
    ]),
    ("怕和好奇怎么取舍", "以游戏内发现和读到的线索为限，可在第一部结束前作答。", [
        ("回想日期门那段，最有意思的是哪一刻？", "P1 ZH",
         [("纸条和频道终于对上", "p"), ("CRTV的画面第一次说清了一件事", "t")]),
        ("两次看到医疗中心地图后，你更想回头补什么？", "P3",
         [("没读的患者资料", "s"), ("漏过的明信片和其他发现", "c")]),
        ("如果再走一次临岸区，你先留时间给什么？", "OFF P1",
         [("去之前漏掉的店里听一段信号", "w"), ("把读了一半的信和公告补完", "s")]),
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
            'interpretation_boundary': "依据西蒙和佐伊的单人本篇、幻象与 CRTV 取景；不要求预购、豪华版道具或二周目。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.silent-hill-townfall", "SILENT HILL: Townfall", ["steam-1636440"],
    "Steam Windows App 1636440，KONAMI／Annapurna Interactive《SILENT HILL: Townfall》，发行版 public Build 26168151。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("KONAMI 官方发售公告日期为 2026-09-24，Steam 部分时区商店页面显示 2026-09-23，Windows 正式版已公开。",
           "Steam 商品名保留 SILENT HILL: Townfall，中文游戏媒体通称《寂静岭：小镇陷落》，支持简体和繁体中文文字，语音英语和日语。",
           "可选收集、佐伊与双版医疗中心放在各有开头替换的题位，单人正常游玩即可。",),
)]
