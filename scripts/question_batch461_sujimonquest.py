"""Dedicated scenes for the Steam Windows base release of Sujimon Quest.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SUJIMONQUEST_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 官方简中本体",
           "https://store.steampowered.com/app/1551630/Sujimon_Quest/?l=schinese",
           "Steam Windows、2023-11-10、角色嘉尔和辰巳、白日委托、村落日夜及幻想招募剧情",
           "只取 Steam 公共基础内容"),
    source("RELEASE", "Kagura Games 正式发售",
           "https://www.kaguragames.com/sujimon-quest-is-now-available/",
           "公开发行、Windows、嘉尔之所以想救村子，辰巳从异世界到来的故事",
           "不使用其他渠道独立附加内容"),
    source("ROLES", "Kagura Games 本体角色简介",
           "https://www.kaguragames.com/product/sujimon-quest/",
           "嘉尔与辰巳各自人物动机、同行和村落问题",
           "只用其角色设定中普通冒险和人物关系"),
    source("PLAY", "正式版玩家从寻人剧情开始的实录",
           "https://www.youtube.com/watch?v=DmMSNi7j7RM",
           "2023-11-18 实录第一段寻找传说中的存在，昼夜探索村庄与道具状态",
           "采用该实录标题与正式截图互证的游戏主线", "firsthand"),
    source("GEAR", "Steam 同 App 已发行玩家实玩",
           "https://store.steampowered.com/app/1551630/Sujimon_Quest/#app_reviews_hash",
           "玩家本人记录游戏地图能捡小宝箱、队员装备、辰巳与其他人的界面差别",
           "仅用正式试玩亲身所述的普通装备与地图交互，不写金钱概率或武器", "firsthand"),
    source("ROOM", "室内首次与辰巳对话的界面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1551630/ss_8551db4982b5ae569c727e6fdd8fb24089ecf1b5.1920x1080.jpg?t=1749385651",
           "两人立绘、人物对话框，以及室内两区间的桌和书架。另一位在该处暂时未显示姓名",
           "Steam 该 App 官方简中截图，取可见房间、像素地形、字幕或游戏菜单"),
    source("LOTUS", "有花的池边",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1551630/ss_639179eddb308b9907d6bbf72e64c0c9275c3455.1920x1080.jpg?t=1749385651",
           "茂密树林和有花的池塘，嘉尔谈到安全到森林神社、想让父亲回来",
           "Steam 该 App 官方简中截图，取可见房间、像素地形、字幕或游戏菜单"),
    source("DAWN", "未日出的树路",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1551630/ss_e5de9fedaa8cc0a74903c71ebe824e5a89df87ea.1920x1080.jpg?t=1749385651",
           "嘉尔独白，太阳尚未升起，目标提示前往东边森林深处。可见乡间路与树线",
           "Steam 该 App 官方简中截图，取可见房间、像素地形、字幕或游戏菜单"),
    source("MENU", "林间基础回合画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1551630/ss_0b29b069ea9ee2c90cdf64af66a1d20153ec7af5.1920x1080.jpg?t=1749385651",
           "菜单可见魔法、防御和道具，有角色 HP、MP、列名和立绘",
           "Steam 该 App 官方简中截图，取可见房间、像素地形、字幕或游戏菜单"),
    source("SHRINE", "森林神社的石台",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1551630/ss_c9831dc27625c1c0eaee890af0caa50250b84f10.1920x1080.jpg?t=1749385651",
           "位于水边的灰白神社建筑和石阶、不同深浅的地砖，嘉尔的寻人叙事",
           "Steam 该 App 官方简中截图，取可见房间、像素地形、字幕或游戏菜单"),
]


GROUPS = [
    ("白天先去哪儿", "村落的已知行动和出发方向", [
        ("村民白天有事找你", "白天，村里有人提起想请你帮忙，你也准备出村。你先做什么？",
         [("留下问清楚村民需要什么", "s"), ("先出发，继续找传说中的那个人", "q")], "BASE"),
        ("已经熟悉的各间屋子", "白天回村，想接着帮忙或再看没去过的地方。你会去哪？",
         [("找刚才请我帮忙的那位", "q"), ("看看第一次来时走漏的地方", "w")], "BASE"),
        ("天色变了再绕村", "同一片村子白天走过一遍，天黑后有时间。你要怎么走？",
         [("先看原路有哪里不一样", "p"), ("从白天没去的那头走", "w")], "BASE"),
    ]),
    ("通往深林的路", "根据可见树林和主角方向提示选择", [
        ("去森林深处", "太阳还没升起，嘉尔说要往东去森林深处。你接下来会？",
         [("沿她说的方向进森林", "q"), ("先看看现在这片空地和路口", "w")], "DAWN"),
        ("进树线前的空地", "出了开阔地就要进森林。要是方向有点拿不准，你先怎么做？",
         [("记住来时的树线和路口再进去", "navigation_information_review"), ("先走一小段，看看面前能通到哪", "w")], "DAWN"),
        ("第一次看见神社", "灰白台阶和水边的神社刚出现在眼前。你会先去哪？",
         [("沿台阶进神社，接着找人", "q"), ("先把水边和台阶的方位认清楚", "navigation_information_review")], "SHRINE"),
    ]),
    ("池边停留", "以眼前的地标、提示与路程为取舍", [
        ("有花的池塘", "到了有花的池边，你听见嘉尔想起父亲。接着会？",
         [("读完，看看她为什么惦记父亲", "s"), ("记下这个地方，继续去神社", "q")], "LOTUS"),
        ("树林中的水", "看见林间那一小片水，前面的草路也通。你会？",
         [("沿水边走看看能到哪里", "w"), ("沿草路往神社方向继续", "q")], "LOTUS"),
        ("进神社前的提示", "池边提示目标是森林神社。你判断该往哪走时，更信哪种线索？",
         [("按刚才读过的台词找方向", "navigation_information_review"), ("先沿眼前的地形探一段", "w")], "LOTUS"),
    ]),
    ("第一次见辰巳", "把具体对话与代入感变成可见选择", [
        ("屋里第一次对话", "屋里的人还没说自己是谁，就答应帮嘉尔。你会怎么接着看？",
         [("先听他说打算怎么帮村子", "s"), ("往下一句读，想知道他是不是要找的人", "p")], "ROOM"),
        ("辰巳从另一处世界来", "知道辰巳来自另一个世界后，你想先顺着哪个问题玩？",
         [("追他怎么到了这一边", "s"), ("跟两个人去解决村里的事", "q")], "BASE"),
        ("屋内台词说完", "房里和辰巳的对话结束了。你下一步会？",
         [("在屋里走走，把刚才的地方认一下", "w"), ("直接跟到两个人同行的下一段", "q")], "ROOM"),
    ]),
    ("回合只看菜单", "用实机按钮、状态和养成取舍", [
        ("一开面板", "林间突然进回合，右下有魔法和道具。你先看哪个？",
         [("先看嘉尔这时有哪些魔法", "p"), ("先打开道具，看手头备了什么", "management_status_review")], "MENU"),
        ("状态与操作栏", "回合面板左边写着体力和魔力。你接下来会先？",
         [("确认这次魔力还有多少", "management_status_review"), ("先看当前菜单亮着哪些可选项", "navigation_information_review")], "MENU"),
        ("回合里两种做法", "进第一次林间回合，你想先按哪一类游戏选项？",
         [("选防御，看一回合之后状态怎么变", "f"), ("开魔法栏，先读当前招式的效果", "p")], "MENU"),
    ]),
    ("路上捡不捡", "基于装备和可观察的掉落决定时间", [
        ("掉在树边的宝箱", "经过树林时看到地上有小宝箱。你原本正往下一张图走。会怎么办？",
         [("折过去看宝箱里有什么", "c"), ("先走到下一个地点，再决定回不回来", "q")], "GEAR"),
        ("路上拿到新装备", "游戏路上发现一件装备，你已经有用顺的那套。你怎样处理？",
         [("开装备页看新旧差在哪儿", "b"), ("先放进物品栏，沿原路继续", "q")], "GEAR"),
        ("出村先查东西", "去神社前，你想确认准备够不够。你先花时间在哪？",
         [("看看道具栏里已经有什么", "management_status_review"), ("找村民把这趟要去的地方问清楚", "s")], "BASE"),
    ]),
    ("见过不同的同伴", "尽量用早期主线和后来确有的幻想组队", [
        ("两人的第一段路", "嘉尔和辰巳终于同行，你会先多看看哪边？",
         [("嘉尔还在担心的村里那些事", "s"), ("辰巳跟着她来到陌生地方的反应", "r")], "ROLES"),
        ("新面孔愿意加入", "有位能加入的游戏同伴出现。原来的两人已经玩顺，你会？",
         [("把新同伴带上试一段", "b"), ("先照熟悉的一队继续推进", "t")], "BASE"),
        ("对传说好奇", "进神社前只知道传说那位在附近，你更想先弄清什么？",
         [("去找答案，看看那位到底是谁", "p"), ("回想嘉尔一路为什么非来不可", "s")], "SHRINE"),
    ]),
    ("环境信息怎么选", "在场景和文本之间作行动判断", [
        ("树下的独白", "嘉尔停下来对自己说话，画面里也能看见分岔。你先留意什么？",
         [("先读台词里的去向", "navigation_information_review"), ("往两边扫一眼，看哪条路自己没走过", "w")], "DAWN"),
        ("神社地砖和入口", "进森林神社后，灰石地砖铺出几段不同的路。你接着怎么看？",
         [("先找台词指向的那一边", "q"), ("靠边走走，把建筑布局看明白", "w")], "SHRINE"),
        ("再要进一段林地", "从村里出来重新进林地时，你一般先做什么？",
         [("按先前熟悉的方向走", "t"), ("先换一条没多走过的边路", "w")], "PLAY"),
    ]),
    ("主角两人印象", "回顾开场对话与关系", [
        ("嘉尔出村的原因", "回想嘉尔第一次决定离开村子，你最记得哪部分？",
         [("她想救下村里那些人", "s"), ("我跟她一起走出熟悉村子的一刻", "r")], "BASE"),
        ("辰巳的前后反差", "从屋里相遇开始，辰巳哪一点留下印象？",
         [("看起来不好说话，开口却愿意帮忙", "s"), ("突然发现他是从另一处世界来的", "p")], "ROLES"),
        ("屋里还没亮出名字", "第一次见到屋里的人时，他还没说名字。你喜欢哪个瞬间？",
         [("他张口就肯定嘉尔做过的事", "s"), ("开始猜他和传说有什么关系", "p")], "ROOM"),
    ]),
    ("路上的风景", "回想三种确切场景的像素视觉与方向", [
        ("林池很安静", "回想那片林间池塘，你一想到哪里就知道是那里？",
         [("水里那小片颜色不同的花", "a"), ("那条贴着水面绕过来的小路", "w")], "LOTUS"),
        ("一眼看见树线", "进森林前的亮色空地，什么更留在脑里？",
         [("成排树和亮草地拼在一起的样子", "a"), ("找东边方向时反复对了几次路", "navigation_information_review")], "DAWN"),
        ("森林神社的模样", "到神社的时候，你更记得游戏的哪部分？",
         [("灰石台阶和旁边的水", "a"), ("终于弄清嘉尔要到的地方是什么样", "w")], "SHRINE"),
    ]),
    ("玩的过程为什么有意思", "回顾回合界面、任务和分路选择", [
        ("林间第一次开菜单", "回想第一次看到魔法和道具都在的那场，你最记得哪点？",
         [("发现能在同一回合切着看不同选项", "p"), ("越来越熟悉这套经典回合节奏", "t")], "MENU"),
        ("白日帮过一次忙", "回想在村里接受的那件事，什么让你还愿意管下一件？",
         [("想听村民亲口说清他遇到什么", "s"), ("喜欢把答应的事一个个做完", "q")], "BASE"),
        ("拐回去捡到了", "回想一次偏离原定方向找到的游戏道具，哪点满足感更强？",
         [("走漏的角落真有东西能捡", "c"), ("我想起路怎么接，回头很快找到了", "navigation_information_review")], "GEAR"),
    ]),
    ("想再回到哪段", "按普通剧情、走图与养成回顾", [
        ("开头重新走一次", "如果要从开场再玩一段，你会补什么？",
         [("在村里多问两句，把大家的情况弄明白", "s"), ("在进森林前把每条路多逛一下", "w")], "BASE"),
        ("再看池边那段", "想起池边嘉尔说想让父亲回来，你还想看什么？",
         [("她接下来的决定怎么受这件事影响", "s"), ("那次经过池边时我忽略了哪些画面", "a")], "LOTUS"),
        ("已经找到的同伴", "想起第一次带进队伍的新同伴，你更愿意重玩什么？",
         [("换一组伙伴，比较菜单里的选择", "b"), ("接着看他们后来还有什么故事", "s")], "BASE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SUJIMONQUESTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SUJIMONQUEST_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只问 Steam 本体里真实可见的村落、委托、去神社的路、虚构角色、游戏菜单和叙事。普通开场可回忆不用安装可选外置内容。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="sujimonqueststeam", title="勇闯一线天", game_ids=["steam-1551630"],
    scope="Black Train 开发、Kagura Games 发行的 Steam Windows 单人本体，2023-11-10 发行。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "英文 Sujimon Quest。Steam 简中店页称女主嘉尔，官方截图里也有加鲁的称呼。题目统一采用店页的嘉尔。",
        "出版商对本体设有成人提示。题面和评分只取普通村庄冒险内容以及已证实的游戏菜单，不呈现成人内容或现实伤害。",
    ],
    modes=[dict(id='default', label="勇闯一线天 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
