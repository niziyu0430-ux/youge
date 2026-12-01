"""网瘾少年2005 Steam Windows 正式版专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'INTERNETYOUTH_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "KayKay工作室 Steam Windows 正式产品介绍",
           "https://store.steampowered.com/app/2461780/2005_Internet_addicted_youth_2005/?l=schinese",
           "2023-10-03 发行。王小愣、2005 年小县城、学校和网吧、人物状态切换、对话和轻解谜、仿 War3 的内置像素对战、WCG 背景。",
           "对应原生 Windows 本体；虚构人物与真实时代背景分开。"),
    source("AUTHOR", "开发者 KayKay 访谈（电玩帮）",
           "https://www.vgover.com/zh-tw/news/77012",
           "开发者明确创作取自自己生活的部分、受 Sky 2005 WCG 影响，并说明王小愣、林星凡、冷阳以及《勇气》一章和创作缘起。",
           "只核角色、人物关系、媒体背景及普通校园场景。", "firsthand"),
    source("PLAY", "YuiHzZi Steam 版实玩画面与全成就",
           "https://www.taptap.cn/moment/742430195855657332",
           "第一章厕所对白、林星凡、门口两人及走进网吧、早期电竞、网吧找人；第二章小游戏可略过、WCG 梦境；第三章仙人掌下的日记；第四章宿管大爷；通关选章。",
           "实玩截图只采非伤害情境，不涉及剧中校园冲突和其他作品。", "firsthand"),
    source("VIDEO", "Vercertti 正式本体实录：我要上网吧",
           "https://www.youtube.com/watch?v=YWlaumeTPtA",
           "录者标记 Steam 正版，一周目第一章及完整章节名。",
           "发行后原版实录，其他流程按成就与发行截图核对。", "firsthand"),
    source("CONTEST", "官方实机：孙小白赛后对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_b81dca8e501024c18e47bd1ed820725764657c40.1920x1080.jpg?t=1760420511",
           "孙小白谈刚才的比赛，街边可见比赛告示与角色。",
           "凯凯工作室本体画面。"),
    source("ARCADE", "官方实机：显示器里的小游戏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_c2ba9e69cbe6fd21d4742e697e527705246ecb35.1920x1080.jpg?t=1760420511",
           "仿电竞界面嵌在老式显示器中，有便签、底栏头像、状态条、人数与资源数字。",
           "凯凯工作室本体画面。"),
    source("ROWS", "官方实机：网吧的机位",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_5294c6f4ccdbcd0e645ac324106b9aad746f4d97.1920x1080.jpg?t=1760420511",
           "数排背靠座椅，前方显示器各自亮着游戏；有人坐在机位上。",
           "凯凯工作室本体画面。"),
    source("PAPER", "官方实机：写什么内容",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_4e13d7e58513665f5c154948dcba48c94199f885.1920x1080.jpg?t=1760420511",
           "纸张上是真实选项，包含孙华周末玩电脑游戏，以及王小愣在课堂不专心。",
           "凯凯工作室本体画面。"),
    source("GATE", "官方实机：流星网吧街景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_c736e6fcc6c7026280e509221783918f45a014fb.1920x1080.jpg?t=1760420511",
           "准确招牌名流星网吧；临街有门口两人和带游戏海报的外墙。",
           "凯凯工作室本体画面。"),
    source("DORM", "官方实机：寝室里",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_a85133a264f55bb21135d2e8380b2b876418dcae.1920x1080.jpg?t=1760420511",
           "寝室的铁架上下铺、柜子、蓝床和照着书页的学生。",
           "凯凯工作室本体画面。"),
    source("RIVER", "官方实机：县城河岸",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_9126655db7fbd591c7aed57499690d764a6689b4.1920x1080.jpg?t=1760420511",
           "夜景中能看到路灯、成排树、河中倒影和路边人物。",
           "凯凯工作室本体画面。"),
    source("PRESS", "官方实机：琴河书报亭",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_db7dfb3175e6ad8b3893b823e58e897b18570365.1920x1080.jpg?t=1760420511",
           "取有书报亭、门边海报和亮起的路灯，王小愣在街上。",
           "凯凯工作室本体画面。"),
    source("CLASS", "官方实机：课堂讨论",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2461780/ss_67849fc66c43742c56964d80cd2167c1f84f49a5.1920x1080.jpg?t=1760420511",
           "教室像素画上有标语、学生、老师，王小愣说到在县城开网吧。",
           "凯凯工作室本体画面。"),
]


GROUPS = [
    ("走进县城", "比较地点、界面推进和路人。", [
        ("到流星网吧门口", "刚到流星网吧门口，你先做什么？",
         [("跟门口那两个人说两句", "r"), ("走进去看看机位", "w")], "GATE PLAY"),
        ("书报亭那条街", "走过琴河书报亭，你接下来会做什么？",
         [("停下看看一排报刊和路灯", "a"), ("接着往目的地走", "q")], "PRESS STORE"),
        ("蓝床寝室", "王小愣刚出现在宿舍铺位旁，你会先做什么？",
         [("停一下，看室友都在忙什么", "r"), ("顺着本章眼前的目标继续", "q")], "DORM VIDEO"),
    ]),
    ("菜单给你什么", "区分直接作答、先了解互动和切换角色状态。", [
        ("纸上写谁", "纸上让王小愣填个情况，你先点哪条？",
         [("选王小愣自己上课犯困", "r"), ("选孙华周末玩电脑", "s")], "PAPER"),
        ("问是不是朋友", "第一章别人问你和那同学什么关系，你怎么回？",
         [("直接选「他是我朋友」", "r"), ("先把两条看完，再选另一句", "pace_flexible")], "PLAY"),
        ("状态哪里看", "第一次发现能切换王小愣的状态，你会怎么试？",
         [("换个状态，再去和近处的人说话", "i"), ("先用当前状态多聊两句", "r")], "STORE PLAY"),
    ]),
    ("老显示器里的赛场", "比较开始熟悉规则、推进情节和挑战游玩。", [
        ("开始第一局", "仿 War3 的小窗弹出来，你先看哪里？",
         [("扫一眼边上的便签提示", "navigation_information_review"), ("先试一下手上的操作", "t")], "ARCADE STORE"),
        ("六级的变化", "小游戏里角色升到六级，你接下来怎么选？",
         [("开一下新形态，看像素演出", "i"), ("沿用熟悉的玩法把这一局打完", "t")], "PLAY ARCADE"),
        ("后面再赛", "第二章碰上可以略过的小游戏，你会怎么做？",
         [("自己打完这一场", "t"), ("跳过比赛，接着读剧情", "s")], "PLAY STORE"),
    ]),
    ("讲不讲得出口", "比较联系情境、人物和叙事顺序。", [
        ("课堂上梦想", "小愣说想在县城开网吧，你会怎么读下去？",
         [("慢一点，等大家反应完再走", "r"), ("读完他的想法就接下一段", "s")], "CLASS"),
        ("小白夸完一局", "孙小白说起刚才那局，你更愿意把注意放哪？",
         [("接着读小白的赛后对话", "r"), ("先想一想自己那局是怎么打的", "feedback_engine")], "CONTEST ARCADE"),
        ("又碰到大爷", "回到后来那条线，见到宿管大爷你会怎么做？",
         [("换街溜子状态跟他说两句", "i"), ("沿用原状态看看有什么话", "r")], "PLAY STORE"),
    ]),
    ("网吧里找线索", "区分先观察、从第一手线索推理或问角色。", [
        ("面对一排屏幕", "进网吧看到两排机位，你先怎么找人？",
         [("扫一眼整排，记清楚谁坐哪", "navigation_information_review"), ("先走近一两台，看看坐着谁", "w")], "ROWS PLAY"),
        ("网吧找人一回合", "网吧要你猜事情是哪个人做的，你先怎么选？",
         [("根据现有线索先指一个", "p"), ("先看一遍其余的人再开口", "navigation_information_review")], "PLAY ROWS"),
        ("仙人掌下纸页", "找到仙人掌下的日记，你会怎么读？",
         [("停一会儿，把日记完整看完", "s"), ("先确认它和此前哪条线索连得上", "p")], "PLAY AUTHOR"),
    ]),
    ("走不走快点", "比较停下来观察和保持节奏。", [
        ("县城河灯", "小愣走到河边一排路灯，你会怎么走下去？",
         [("停一下看看水里的倒影", "a"), ("沿岸继续走向下一段", "q")], "RIVER"),
        ("宿舍角色上下铺", "看见同学在上下铺照着书，你先干什么？",
         [("把这几张床上是谁看清楚", "r"), ("接着操作，看看游戏要去哪", "q")], "DORM"),
        ("比赛门前海报", "从比赛出来看到门口的告示，你会注意什么？",
         [("留步看看画面保留了什么年代细节", "a"), ("跟着赛后情节继续走", "s")], "CONTEST STORE"),
    ]),
    ("要不要多试一次", "比较当局成绩、故事前进与观察小细节。", [
        ("第一场小赛完了", "网吧那第一局刚打完，你先做什么？",
         [("想想自己刚才哪一段打得最顺", "k"), ("直接接着看王小愣遇到谁", "s")], "PLAY CONTEST ARCADE"),
        ("章节可选", "通关后能选章，你会从哪一章重玩？",
         [("回第一章，看看当时没聊到的人", "c"), ("回《遗失的心》，把日记那段重看", "s")], "PLAY"),
        ("找回小比赛", "通关选章回到《划破夜空的星》，你会再打小游戏吗？",
         [("再打，看看这次比上次顺不顺", "t"), ("选略过，把那段人物对白读一遍", "r")], "PLAY"),
    ]),
    ("一段结束先想什么", "比较记下进度、投入人物和看游戏取景。", [
        ("最早的画面", "网吧第一章玩到一半时，你想截哪一幕？",
         [("流星网吧门口整条街", "game_recording"), ("亮着各色游戏的机位那间屋", "a")], "GATE ROWS VIDEO"),
        ("梦里的WCG", "梦境里的 WCG 打完，你接下来想留意哪条线？",
         [("接着读小愣离开梦境后的反应", "r"), ("回想现实和梦里对电竞的说法怎么接上", "s")], "PLAY STORE"),
        ("换状态的下一次", "和一个人聊完后，你还记着状态能切换，会做什么？",
         [("想试试换状态再说话会有啥变化", "i"), ("按当前状态把对话往前推进", "s")], "STORE PLAY"),
    ]),
    ("老县城长什么样", "观察靠人物和景物回忆第一次进入小县城。", [
        ("招牌和海报", "想起第一次找流星网吧，哪样画面最容易浮现？",
         [("门边那张游戏海报", "a"), ("在门口站着聊天的两个人", "r")], "GATE PLAY"),
        ("书报亭和年代", "回想琴河书报亭那条街，哪处最像你记得的县城？",
         [("亭子里排着的小杂志", "a"), ("晚上还有人站着聊天的街面", "r")], "PRESS CONTEST"),
        ("像素河岸", "回想县城河边，你记得哪一种感觉？",
         [("路灯映在水里的颜色", "a"), ("终于有一处让故事慢下来的地方", "pace_flexible")], "RIVER STORE"),
    ]),
    ("在意的是谁", "观察人物侧写、机制和故事主题。", [
        ("课堂那句", "小愣在教室说出想开网吧，你记得更清楚的是？",
         [("他说话前犹豫的样子", "r"), ("整个班一时都听进去了的气氛", "s")], "CLASS"),
        ("星凡初见", "回想最早见到林星凡，你更记得什么？",
         [("他第一次开口聊的事", "r"), ("原来主路上还藏着这么一段见面", "w")], "PLAY AUTHOR"),
        ("后来读到日记", "看过仙人掌下的日记，你更想记住哪一块？",
         [("那几段写出来的心事", "r"), ("纸页把前面几件事连上了", "s")], "PLAY AUTHOR"),
    ]),
    ("游戏里的游戏", "比较竞技手感、年代形象和故事线索。", [
        ("显示器边框", "回想初次进电竞小游戏，你先想起什么？",
         [("老显示器和旁边那张便签", "a"), ("看懂地图后终于能自己打下去", "t")], "ARCADE"),
        ("第一局对战的快乐", "那场网吧小游戏最让你来劲的是什么？",
         [("试着把自己这一局打好", "k"), ("看故事里的人终于说起共同喜欢的游戏", "r")], "STORE CONTEST"),
        ("梦里离冠军多近", "回想梦里的WCG，你更记得哪一点？",
         [("游戏字体和比赛让年代有了样子", "a"), ("小愣离他一直想要的多近", "s")], "PLAY AUTHOR STORE"),
    ]),
    ("为什么再回来", "比较更懂角色、重练或补上没遇到的分支与画面。", [
        ("重玩第一章开头", "再玩第一章，你更愿意多花一会儿在哪？",
         [("看看校园里哪些小角色没聊到", "c"), ("在网吧小游戏里练熟自己那局", "t")], "PLAY VIDEO"),
        ("街溜子回来", "看过两种人物状态后，你最想试什么？",
         [("同一个人用另一状态还能聊出什么", "i"), ("听完整段故事里他们真正想说什么", "s")], "STORE PLAY"),
        ("通关翻到勇气", "看到通关后可回选《勇气》，你为什么想重看？",
         [("还惦记大爷那段对话", "r"), ("想重新体会最后一章的推进", "s")], "AUTHOR PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'INTERNETYOUTHS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'INTERNETYOUTH_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录哪些人物、选择和2005年的县城回忆最吸引你。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="internetaddictedyouth2005steam", title="网瘾少年2005", game_ids=["steam-2461780"],
    scope="2023年10月3日发行的 Steam Windows 单人本体。围绕县城、课堂与网吧、人物对话、游戏内像素电竞、章节回访。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "中文保留网瘾少年2005，官方商店附列 Internet addicted youth 2005。以凯凯工作室这个 App 为准，后续作品不适用。",
        "校园冲突只记录角色关系和对白印象，不给出伤害选择、夜间路线或现实规避指示。",
        "部分问题谈论通关后的章节重玩、后期人物或可选小游戏，可替换同一槽位的早期日常情境。",
    ],
    modes=[dict(id='default', label="网瘾少年2005 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
