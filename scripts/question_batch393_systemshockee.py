from question_authoring import SIGNALS, pack


PREFIX = "SHOCKEE"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("PC", "Looking Glass Studios / Nightdive 增强版商品页", "https://store.steampowered.com/app/410710/?l=schinese", "official_store", "2015 商品、仍在售、Windows、单人、经典版随附与无简中、KEX 和显示控件。", "仅指 410710。"),
    reference("UPDATE", "Nightdive 增强版 Windows 源码移植与更新", "https://steamcommunity.com/app/410710/announcements/", "official_update", "1.2.16 自动地图注记修复、原图/高清资源、改键、不同配置及视角模式。", "只用增强版已上线功能。"),
    reference("TRAILER", "Nightdive 增强版源代码移植的官方演示", "https://www.youtube.com/watch?v=hhFP-vGmh9I", "official_material", "KEX 的宽屏、视角、按键方案、渲染和操作切换。", "对应 2018 起的增强版 Windows 分支。"),
    reference("MAN", "Steam 附带的 Looking Glass / Origin 原版图文手册", "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/410710/manuals/Manual_%28English%29.pdf?t=1591116076", "official_docs", "开局设置、空间站第一间房、双屏和自动地图、录像邮件、注释、多媒体阅读、视野控制和手动存档。", "原版剧情和 HUD 可对照增强版实机，具体新版图像与设置以 Nightdive 公告为准。"),
    reference("LOG", "pumpkinkake 增强版全日志与地图实测", "https://kosgames.com/system-shock-enhanced-edition-all-audio-logs-maps-30425/", "firsthand_playthrough", "各楼层实际资料位置、作者、标题、文字长度设置、影像和邮件区分。", "用于楼层和剧情，剧中的操作方法不写入题包。"),
    reference("PLAY", "World of Longplays 2019 增强版 Windows 实录", "https://www.youtube.com/watch?v=jE5LpOGMeak", "firsthand_playthrough", "增强版开场、初代实际 HUD、加亮的双侧屏与城堡空间站区域构造。", "同版早期记录，用于不随小补丁改变的内容。"),
    reference("DEV", "Nightdive 访谈原版程序员 Marc LeBlanc", "https://www.youtube.com/watch?v=WkFZusNYjUU", "official_material", "原版音频笔记、无常规任务单、玩家在探索时听故事的设计。", "访谈同时谈到续篇，仅引用初代。"),
    reference("VOICE", "Nightdive 访谈初代 SHODAN 配音与音效作者", "https://www.youtube.com/watch?v=L9guNVQ2nbI", "official_material", "Terri Brosius 的 SHODAN 声音和 Eric Brosius 游戏音频创作。", "非后续重制配音。"),
    reference("ZH", "3DM 当年亲测增强版与中文专题", "https://www.3dmgame.com/news/201510/3528275_12.html", "firsthand_review", "明确使用《网络奇兵：增强版》对应 2015 年本体中文名。", "不用媒体安装和发行建议。"),
    reference("BUILD", "SteamDB Windows 公开分支", "https://steamdb.info/app/410710/depots/", "platform_record", "公开 Build 6057092；与 Nightdive 1.2.16 稳定补丁时间互证。", "仅发行核对。"),
]


SLOTS = [
    ("KEX 开局显示与操控", "按新版设置选择像素观感、视野和操作配置。", [
        ("增强版能在高清 Mac 素材和原 DOS 素材间切换，你想先用哪套？", "PC UPDATE",
         [("用 Mac 素材，想看清空间站细节", "a"), ("开 DOS 素材，想看看老图的样子", "s")]),
        ("KEX 选项能改视野，医疗层的走廊看着有点窄。你会怎么调？", "UPDATE TRAILER",
         [("视野调宽些，多看两边的转角", "w"), ("先用原来的视野，保留贴近走廊的感觉", "a")]),
        ("开局还没顺手，增强版有原版按键和自定义方案。你打算怎么选？", "UPDATE",
         [("直接换成自己熟悉的按键", "y"), ("先试试原版那套操作", "t")]),
    ]),
    ("四种独立难度", "选择用四项难度保留不同体验。", [
        ("新档可以单独调任务难度。你更想先留住录音剧情，还是只逛空间站？", "MAN LOG",
         [("保留剧情，边走边听空间站的人说过什么", "s"), ("任务难度调到最低，先熟悉空间站地形", "w")]),
        ("已经走过医疗层，重开时你会把谜题难度设在哪一档？", "MAN",
         [("调低一点，想少停下来卡在同一处", "s"), ("把谜题留得难些，想自己想通", "p")]),
        ("下一轮想仔细看游戏里那个几何世界。你会怎么设它的独立难度？", "MAN PLAY",
         [("把限时压力放低，给自己时间观察", "w"), ("保留原先的难度，习惯它的节奏", "t")]),
    ]),
    ("医疗层醒来后的房间", "把站内第一段路线与多媒体物件作为真实取舍。", [
        ("刚在医疗层醒来，拿到自动地图和最早那份日志。你先看哪个？", "MAN PLAY",
         [("打开地图，先看看自己在哪儿", "w"), ("先听日志，想知道醒来前发生了什么", "s")]),
        ("第一次听见阅读器响，进来的是丽贝卡的消息。你习惯怎么听？", "MAN LOG DEV",
         [("停下来把丽贝卡的话听完", "s"), ("边走边听，先看看走廊长什么样", "w")]),
        ("医疗层拿到了工程师报告和另一份医疗记录，你先读哪份？", "LOG",
         [("先读工程师说空间站怎么出问题了", "p"), ("先读医疗记录，看醒来之前的情况", "s")]),
    ]),
    ("左右两块多功能屏", "选择将地图、资料及全屏显示怎样组合。", [
        ("左右两块小屏各能放资料。逛医疗层时你更舍不得切掉哪个？", "MAN PLAY",
         [("自动地图，走几步还能知道自己在哪儿", "w"), ("读日志的那块屏，刚看的内容还没看完", "s")]),
        ("想看看堡垒站的中庭。你会把视图切成全屏，还是继续留两块小屏？", "MAN PLAY",
         [("先切全屏，只看场景一会儿", "a"), ("留着小屏，地图和物件能随手看", "y")]),
        ("硬件列表里能查看已装部件的版本。刚加了新地图部件，你先看什么？", "MAN",
         [("打开硬件栏，看看换上的是第几版", "g"), ("直接开自动地图，看看多出什么", "f")]),
    ]),
    ("自动地图上的标记", "辨认全图、个人注记以及何时用旧路线。", [
        ("快离开医疗层了，有条走廊还想回来。你会怎么记住它？", "MAN UPDATE",
         [("在全屏地图给那条走廊写个标记", "y"), ("先去看一眼，靠房间的样子认路", "w")]),
        ("研究层看地图时缩放来回好多次。你先把图拉回自己，还是先拉远？", "MAN LOG",
         [("先回到自己的位置，认清这个路口", "p"), ("先缩小，看整层长什么样", "w")]),
        ("从仓储层准备转去飞行甲板，你想先看哪种图？", "MAN LOG",
         [("切到空间站楼层侧视图看自己走了几层", "y"), ("放大本层地图，确认刚逛的库房", "w")]),
    ]),
    ("站内发来的阅读材料", "用原版阅读器的具体形式和叙事对象决定顺序。", [
        ("阅读器里有新信时，前面还有没读完的旧日志。你会先看什么？", "MAN LOG",
         [("先开新信，看现在是谁在找你", "q"), ("继续读旧日志，把上一段过去弄清楚", "s")]),
        ("录音的文字可以显示长版或简略版。你会选哪一个？", "LOG MAN",
         [("开长版，听到名字能对着读", "p"), ("用简略版，一扫就能继续走", "q")]),
        ("阅读器里既有空间站状态的影像邮件，也能翻文字邮件。你想先开哪个？", "MAN LOG",
         [("先看那段站内状态影像", "f"), ("先把丽贝卡发来的邮件读一遍", "s")]),
    ]),
    ("站内楼层与本地留档", "以真实地图、日志和回访情境观察探索动机。", [
        ("飞行甲板一号机库的大厅能找到舒勒的日志。你找到后会？", "LOG",
         [("站在机库听完，看看她提到了谁", "s"), ("先逛机库，换层后再回放", "w")]),
        ("高管层的剧场和生态园大厅都藏了资料。两处还没去过时，你先去哪？", "LOG",
         [("进剧场，看看是谁把日志留在这里", "p"), ("去生态园大厅，先看跟走廊不一样的地方", "w")]),
        ("到仓储层螺旋坡道下看到两条奥布里的日志，你怎么听？", "LOG DEV",
         [("按日期连起来听", "p"), ("先听更近的那天，看当时出了什么事", "s")]),
    ]),
    ("文本留存、显示调整和进度", "三种增强版明确可做的本地取舍。", [
        ("要离开值班区去还没逛过的一层。你怎么留这个档？", "MAN UPDATE",
         [("单独起个名字存，想回来还能找到这段", "y"), ("沿用现在的存档位，继续往前走", "w")]),
        ("回到全屏视图，消息字和背景有点混在一起。你会怎么改？", "MAN",
         [("给全屏的文字换个好认的颜色", "a"), ("退出全屏，把阅读器放回边上的小屏", "y")]),
        ("高管层逛到一半，自动地图上有你先前留的备注。你现在要先？", "MAN LOG UPDATE",
         [("打开旧备注，核对看过的地方", "p"), ("先把刚找到的剧场标上", "y")]),
    ]),
    ("两道声音如何讲故事", "依据已听场景回想角色偏好。", [
        ("第一次从阅读器听见丽贝卡和 SHODAN，哪种声音让你想继续听？", "MAN LOG VOICE",
         [("丽贝卡像在跟一个具体的人说话", "s"), ("SHODAN 的声音总像有好几层叠在一起", "a")]),
        ("回想收来的站员录音，你更想重听哪种？", "LOG DEV",
         [("名字出现过好几次的那个人，想补齐前后", "c"), ("一下听出空间站出了变化的那一段", "s")]),
        ("回听飞行甲板的舒勒日志或高管层里的迭戈，你想先弄懂哪边？", "LOG",
         [("听舒勒怎么说，想知道她看见了什么", "o"), ("听迭戈留下的话，想知道他为什么这么想", "p")]),
    ]),
    ("初代画面与声音", "通过具体场景和增强版可切换选项回忆。", [
        ("回想刚醒来的医疗层，什么更容易让你想起那段开场？", "MAN PLAY",
         [("阅读器突然响，终于听到一个人说话", "s"), ("一眼望出去，低矮的像素走廊空着", "a")]),
        ("在高管层走过剧场和生态园大厅后，你更想重看哪处？", "LOG PLAY",
         [("剧场那一排屏幕", "a"), ("生态园前厅，像走到了另一座站", "w")]),
        ("如果重新打一轮，你更想带回哪种增强版体验？", "PC UPDATE TRAILER",
         [("宽屏下看老 DOS 素材的像素", "a"), ("原来的双屏布局和原版按键", "t")]),
    ]),
    ("空间站的探索乐趣", "从医疗、研究与地图界面比较自己的空间记忆。", [
        ("自动地图在走动时慢慢补全。回想医疗层，你最愿意再体验什么？", "MAN PLAY",
         [("走进地图之前没画出来的一段", "w"), ("从小图认出自己刚走过的房间", "p")]),
        ("研究层有不同日期的站员日志。你会因为什么想回去？", "LOG",
         [("补还没听到的人留下的录音", "c"), ("试试能不能把前后发生的事接起来", "p")]),
        ("有一回你翻出了很久前在地图上写的备注。最帮到你的是哪种记法？", "MAN UPDATE",
         [("给觉得会回来的房间写上名字", "y"), ("只标自己还没看过的岔路", "w")]),
    ]),
    ("空间站故事回访", "区分回看过场、回听声音与重玩日志拼图。", [
        ("再进增强版主菜单，你更想先回看什么？", "MAN PLAY",
         [("重放片头，看迭戈是怎么出场的", "r"), ("载入医疗层的档，重听丽贝卡最早的邮件", "s")]),
        ("玩到后段，再看到早期记下的迭戈。你最想复查什么？", "MAN LOG",
         [("看他从开头到高管层的说法有没有变化", "p"), ("看看他在空间站还留下哪些没找全的记录", "c")]),
        ("通关后，哪种回去看堡垒空间站的方式更有意思？", "PC MAN LOG",
         [("重开一局，把每层的站员故事听仔细", "s"), ("回旧存档，用地图把两三个没逛清的地方走完", "w")]),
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
            'interpretation_boundary': "按堡垒空间站本篇的探索、故事和界面体验作答。难度和显示取舍只记录个人偏好。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.system-shock-enhanced-edition", "网络奇兵：增强版", ["steam-410710"],
    "Steam Windows《网络奇兵：增强版》2015 年首发，采用增强版 KEX 1.2.16 正式 Build 6057092。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("本体商品当前仍有购买入口，附送 Classic 启动项；题目按增强版运行。",
           "商品主标题为英文。采用中文媒体常见且明确对应 2015 产品的《网络奇兵：增强版》。官方未提供简体中文界面。",
           "目录排除近年重制版、续篇和第三方地图。",),
)]
