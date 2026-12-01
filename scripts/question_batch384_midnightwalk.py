"""The Midnight Walk native Windows story, clay settings, and optional flatscreen controls.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MDWALK_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam 简中商店｜午夜漫步",
           "https://store.steampowered.com/app/2863640/?l=schinese",
           "中文官方名、Windows、可选 VR、单人、手工黏土和灯笼伙伴。",
           "仅取同一 App 的本体故事，不使用付费原声或其他捆绑游戏。"),
    source("launch", "MoonHood、Fast Travel Games｜发行声明",
           "https://www.gamespress.com/en-US/The-Midnight-Walk-is-Out-Now-A-Creepy-Narrative-Adventure-In-A-Handcra",
           "正式 PC 发行、The Burnt One 和 Potboy、篝火与黑暗的故事、定格和 3D 扫描。",
           "不以宣传故事数替代游戏章节菜单。"),
    source("mechanics", "PlayStation 发布体验｜A stroll through the brand-new creepy narrative adventure",
           "https://blog.playstation.com/2025/05/02/the-midnight-walk-a-stroll-through-the-brand-new-creepy-narrative-adventure/",
           "实机玩到平面版闭眼时突出声音、眼睛符号、藏匿和异常声响、贝壳电话叙事。",
           "来自主机版的共通玩法须同时有 PC 实录或 Steam 佐证，排除 PS VR2 的专属真闭眼。", "firsthand"),
    source("pc", "IGN｜The Midnight Walk: First 14 Minutes of PC Gameplay",
           "https://www.youtube.com/watch?v=JNBtge3A0KQ",
           "Windows 平面实录 01:48 衣柜、02:28 篝火、03:08 蜡烛、05:31 闭眼、06:56 Potboy、09:46 桥、10:16 平台。",
           "只用已录入画面的故事、按钮意图和虚构谜题。", "firsthand"),
    source("longplay", "Steam PC 全流程实录｜The Midnight Walk",
           "https://www.youtube.com/watch?v=CJ4SSnDgujc",
           "木桥与黏土村庄、Housy、Loathsome Molgrim、Coalhaven、月山与 03:52:56 Stop、03:57:14 Burn 两段结局。",
           "不用实录提及的战斗细节，题中无结局攻略。", "firsthand"),
    source("collect", "Steam 成就｜The Midnight Walk",
           "https://steamcommunity.com/achievements/2863640",
           "重燃火苗、第一章、闭眼时间、Shellphones、黏土人偶、唱片和收集完整 Murkle 故事。",
           "不采用未在本页明示的成就数量或条件。"),
    source("housy", "Gamer Social Club｜Housy 成就实机",
           "https://gamersocialclub.ca/2025/05/08/the-midnight-walk-home-is-where-the-heart-is-trophy-guide/",
           "已玩版第一次进 Housy、里面查看收藏、安静休息。",
           "仅采用 PC 全流程亦存在的角色与空间共通内容，不引用主机提示键。", "firsthand"),
    source("film", "Dot Esports｜全黏土人偶实机截图",
           "https://dotesports.com/indies/news/all-the-midnight-walk-doll-locations",
           "人偶可在 Housy 回看、主菜单 Story 访问、可选择已玩章节，人物造型。",
           "不复制地点列表或具体走法。", "firsthand"),
]


GROUPS = [
    ("在开场慢一步或继续走", "比较环境细节、好奇和推进", [
        ("醒来的柜子旁", "开场走到那只柜子前。你会先仔细看它，还是继续找路？",
         [("先把柜子周围多看一眼", "w"), ("先找这段故事接下来往哪走", "q")], "pc"),
        ("第一次看到篝火", "黑暗里第一次找到亮起来的篝火。眼下有空，你想做什么？",
         [("在亮处站一会儿，看看周围的样子", "h"), ("接着走，想早点知道前面是什么", "q")], "pc"),
        ("从第一处蜡烛开始", "第一处蜡烛谜题摆在眼前。你准备怎么试？",
         [("先看蜡烛和旁边的物件有什么联系", "p"), ("先用游戏给的互动试一下，看画面怎么变", "i")], "pc"),
    ]),
    ("换用耳朵找线索", "在谜题和沉浸之间选择注意点", [
        ("闭眼听什么", "游戏第一次提示闭眼能听见线索。你会怎么试？",
         [("停下来，把刚才听不清的声音听一遍", "p"), ("先记住周围有什么，再切到闭眼对照", "navigation_information_review")], "pc"),
        ("视线停在眼睛记号", "路边出现了眼睛记号。你会怎么安排？",
         [("当场试试游戏里的闭眼，听听有没有变化", "i"), ("先看看这个记号放在这里和周围有什么联系", "p")], "mechanics"),
        ("平面版闭眼键", "用平面版玩过的话，碰到黑屏闭眼的那段，你更常怎么做？",
         [("按住一会儿，听清楚再松开", "p"), ("先短按体验一下，习惯了再慢慢听", "t")], "pc"),
    ]),
    ("有灯笼陪着走", "比较与角色相处、观察可交互物和尽快推进", [
        ("头一次遇见 Potboy", "第一次见到小灯笼 Potboy 后，你会先做什么？",
         [("多看看它怎么动，等它自己走两步", "r"), ("先找要它帮忙照亮的地方", "p")], "pc"),
        ("让小灯笼走过桥", "Potboy 带出一座桥，你已经能走过去。你怎么选？",
         [("直接过桥，想看看下一个地方", "q"), ("留一步看看灯火照到桥上的样子", "a")], "pc"),
        ("小平台的机关", "看到要 Potboy 帮忙的小平台。你会先看哪里？",
         [("先理清平台和要点亮的位置怎么连起来", "p"), ("先试一次游戏内互动，用画面反应弄清楚", "f")], "pc"),
    ]),
    ("半路被声音或小物件拦一下", "选择支线、临时一停或原定路线", [
        ("路边一只贝壳电话", "路过一个贝壳电话。你想停着听它，还是先赶路？",
         [("停下来听，想知道这里以前发生过什么", "s"), ("先过眼前这一段，下次再留心录音", "pace_flexible")], "mechanics"),
        ("角落的黏土人偶", "角落露出一只黏土人偶，主路也在眼前。你先去哪？",
         [("拐过去收人偶，想看看认不认识它", "c"), ("沿主路走，想把这一段完整看下去", "q")], "collect"),
        ("找到一张唱片", "刚捡到一张留声机唱片，之后你准备做什么？",
         [("找机会先听听这张唱片", "a"), ("把这次捡到的唱片留下，接着找遗漏的东西", "c")], "collect"),
    ]),
    ("第一次进 Housy", "以收藏、休息或接续故事做选择", [
        ("小屋的门开了", "Potboy 带你进了会走路的小屋 Housy。你想先看什么？",
         [("先瞧瞧这间屋子装了些什么", "w"), ("先看看之前找到的收藏放在哪里", "c")], "housy"),
        ("在 Housy 歇脚", "回到 Housy，收藏暂时整理完了。你准备接着做什么？",
         [("多待一会儿，安静下来再走", "h"), ("继续往下一段故事去", "q")], "housy"),
        ("回主菜单再去小屋", "准备下线，主菜单还能回 Housy。你要怎么收尾？",
         [("先进去看一遍今天找到的东西", "game_recording"), ("留着下次打开，今天到这里正好", "pace_flexible")], "film"),
    ]),
    ("在不同故事里第一眼看哪", "用村名、角色和场景区分取舍", [
        ("Loathsome Molgrim 那一章", "刚进 Molgrim 的小镇，前面的故事还没开始。你想先做什么？",
         [("看看斜屋檐和村里的摆设", "a"), ("往前听村里角色说了什么", "s")], "longplay"),
        ("在 Coalhaven 停留", "第一次走到 Coalhaven，主路已经能走。你愿意为什么多留一下？",
         [("找一处没细看过的矿镇角落", "w"), ("把注意力留给这里角色的故事", "s")], "longplay"),
        ("山下的夜路", "月山已经能从远处看见。你会怎么走完眼前这一段？",
         [("多抬头看看山在夜里的样子", "a"), ("沿当前的路接着走，想把故事看完", "q")], "longplay"),
    ]),
    ("卡住时换一种玩", "选择游戏内观察、复试或短暂停留", [
        ("蜡烛亮了却没走通", "蜡烛已经亮了，眼前的谜题还没解开。接下来你怎么试？",
         [("回看亮处是不是还露出了什么线索", "p"), ("试另一件可以互动的游戏物件，看有没有新反应", "i")], "pc"),
        ("刚经过一段紧张的路", "刚带 Potboy 过完一段让人紧张的黑路。你愿意怎么缓一下？",
         [("先找个亮一点的地方停一停", "h"), ("接着走，趁着故事还连贯", "q")], "launch"),
        ("明白闭眼用处后", "刚解出一处声音谜题，附近一时没有新提示。你会怎么做？",
         [("再试一下闭眼，看看有没有刚才漏听的声音", "t"), ("看见前路就接着走，声音谜题下次再遇", "q")], "mechanics"),
    ]),
    ("支线与结尾", "比较连贯叙事、换章节和保留一种结果", [
        ("故事还缺一段", "发现 Murkle 的故事还差一段。你接下来更想做哪件事？",
         [("先回已经过的地方找故事片段", "s"), ("继续手头这章，通关后再补收藏", "q")], "collect"),
        ("选择一个旧章节", "通关后有时间回一章。你会按什么挑？",
         [("回留了空位的那章，补漏掉的东西", "c"), ("回最喜欢的一章，再看一遍那段场景", "a")], "film"),
        ("让结尾先停在那里", "看完月山的一种结尾，菜单还能让你继续。你怎么选？",
         [("留着这个结局收尾，记住第一次的故事", "s"), ("回去试另一种选择，看看这趟路会怎么结束", "i")], "longplay"),
    ]),
    ("光照到黏土时", "回顾色调、动效与声音", [
        ("黏土村庄亮起来", "想起灯火照到黏土小镇那会儿，你先想到什么？",
         [("墙面凹凸和一层层的颜色", "a"), ("好像真有人住过，想知道这儿的来历", "s")], "launch"),
        ("一停一顿的走路动作", "回想游戏里的黏土人物走路，你印象更深的是哪种感觉？",
         [("像看手做的定格动画，每步都有点停顿", "a"), ("好像不止在看故事，是自己跟着这些人走", "r")], "launch"),
        ("只剩声音的黑屏", "想起闭着眼才听清的那段，哪点更有意思？",
         [("得靠声音去猜线索在哪儿", "p"), ("画面一暗，那几下声音突然特别清楚", "a")], "mechanics"),
    ]),
    ("跟同伴走过的那段路", "回顾灯笼、小屋和个人投入", [
        ("小灯笼重新亮起来", "回想小灯笼 Potboy 重新亮起那一刻，你觉得哪点更动人？",
         [("它又能陪自己的角色往前走了", "r"), ("黑暗里又出现一小片亮的地方", "a")], "collect"),
        ("在 Housy 多坐一会儿", "回想在 Housy 停下来时，什么让你愿意多待？",
         [("歇一下，看着这个小屋就安心", "h"), ("里面有这一路找来的收藏，可以挨个再看", "c")], "housy"),
        ("第一次跟上 Potboy", "回想刚开始跟着 Potboy 往前走，你最记得哪一点？",
         [("它跑在前面，好像真的在带自己走", "r"), ("想知道那一点光接下来会照见什么", "w")], "pc"),
    ]),
    ("留下来的几类收藏", "区分声音、人物造型和故事拼图", [
        ("贝壳里收着的声音", "几通贝壳电话都听过了，你觉得更想再听哪类？",
         [("能告诉自己这里曾发生什么的一段", "s"), ("声音和环境配得特别好的一段", "a")], "mechanics"),
        ("黏土人偶摆在一起", "想起在 Housy 看到收来的人偶，你更喜欢哪一点？",
         [("那些遇过的角色可以挨个再认一遍", "r"), ("看出自己已经找齐哪些，还缺哪些", "c")], "film"),
        ("支线故事凑齐", "回想把 Murkle 的故事收全，满足感更多来自哪？",
         [("零散片段终于连成一段故事", "s"), ("知道这一路藏的片段都找到了", "c")], "collect"),
    ]),
    ("最后会想起哪个部分", "回顾结尾选择、独特构造及旅程节奏", [
        ("月山做决定", "想起月山最后的选择，你更在意什么？",
         [("这个选择怎样给 Potboy 的故事收尾", "s"), ("自己第一次见到选项时的那一下犹豫", "r")], "longplay"),
        ("再看一段童话", "如果只回来重玩一小段，你最想重看哪部分？",
         [("那个场景的黏土布景和灯光", "a"), ("有一个角色说到心里的那段故事", "s")], "launch"),
        ("从黑路回到火光", "回想刚从黑暗处走回亮处，你记得哪种时刻更多？",
         [("紧张过后，终于可以慢慢往前走", "h"), ("点亮了什么以后，眼前的路突然好懂了", "p")], "pc"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MDWALKS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MDWALK_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="围绕 Potboy、Housy、听觉谜题、童话、黏土定格、游戏内物件和月山结局。题面可提剧情，描述只限游戏场景。不同版本的体感或眼动硬件要求不纳入默认。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="midnightwalksteam", title="午夜漫步", game_ids=["steam-2863640"],
    scope="MoonHood、Fast Travel Games 的《午夜漫步》Steam Windows 本体，2025 年 5 月 8 日发行。本体原生支持平面和 PC VR。共享玩法为主，平面版闭眼按键只用于明示的替换。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "游戏名称使用 Steam 简体中文商店官方标题。Potboy、Housy、Shellphone、Coalhaven 等采用英文专名加必要说明，不硬造本地化名称。",
        "发行方宣传中的五则光与暗故事与视频所用章节计数不强行对应。参考实录时只按能核实的片段和原生 PC 版机制出题。",
        "平面与 VR 共通设计不要求玩家经历不同输入设备，也不引用 PS VR2 独有的眼动体验。",
    ],
    modes=[dict(id='default', label="午夜漫步 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
