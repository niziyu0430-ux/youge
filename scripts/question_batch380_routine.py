"""ROUTINE, Lunar Software's released Windows Steam base game."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'RTINE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Lunar Software 与 Raw Fury · Steam 简中本体",
           "https://store.steampowered.com/app/606160/?l=schinese",
           "Steam App 606160，西元 2025-12-04 Windows 正式单人，官方中文《月球任务》。",
           "方向仅正式游戏，不包含早期预告、DLC 音乐或主机专属设置。"),
    source("GAME", "Lunar Software · 官方第一人称设施与 C.A.T.",
           "https://www.routinegame.com/",
           "出现废弃商场、老旧宿舍；低界面、环境内声音和手上 C.A.T. 游戏道具。",
           "只问外观、个人阅读或导航选择，不问真实技术、设备或步骤。"),
    source("RAW", "Raw Fury · 80 年代想象的月球设施",
           "https://rawfury.com/games/routine/",
           "月面废弃基地，居住区、电车站、商场，使用环境线索拼出前史。",
           "游戏不是现代真实月面设施，世界内线索也无需真实知识。"),
    source("START", "Adventure Gamers PC 亲玩 · 开场与电车站",
           "https://adventuregamers.com/walkthroughs/routine-walkthrough#chapter-1-birth",
           "开场隔离/报到、简短问卷、终端印证件、第一次窗外月面，Gateway 红走廊有关于 Kei 的录音；电车的站名包括 Mall。",
           "仅核叙事物和镜头，不展示任何凭据或如何访问。", "firsthand"),
    source("MALL", "Adventure Gamers PC 亲玩 · Megazone 等商场区域",
           "https://adventuregamers.com/walkthroughs/routine-walkthrough#chapter-1-birth",
           "Megazone 粉色入口、蓝色游乐区、白板旁录音、Galaxy Video 的红光、O’Neill’s Electronics 在中庭另一侧。",
           "只采商场颜色、地标和可听录音；不讲通关、门禁及技术操作。", "firsthand"),
    source("HOME", "Adventure Gamers PC 亲玩 · 宿舍和 04B 影像",
           "https://adventuregamers.com/walkthroughs/routine-walkthrough#chapter-2-incision",
           "车厢便签提到 04B；过洗衣房一区后见 Kei 的房间，可看影像与存档；宿舍接待桌录音。",
           "不能依据该题拼出具体进门方法或密码；只问已到达后的阅读选择。", "firsthand"),
    source("ORB", "Adventure Gamers PC 亲玩 · 第三章 ASN 与光球",
           "https://adventuregamers.com/walkthroughs/routine-walkthrough#chapter-3-recreate",
           "第三章标为 Recreate，进入 ASN 后有旁边的录音和保存点、主房间中心发光球体、红色屏幕。",
           "剧情主题与观景；不提供终端交互序列、信息组合或具体界面数据。", "firsthand"),
    source("WARD", "Adventure Gamers PC 亲玩 · Canal 与 Ward 的记录",
           "https://adventuregamers.com/walkthroughs/routine-walkthrough#chapter-4-adrift",
           "树屋一带和接待区，Sophia 的屏幕与录音，隔室 Kali 终端和柜子，桌面事故与水道采样报告，James Mason 最后有自己的日志和录音。",
           "仅从玩家可读到的信息问读音频还是文档或观景；无访问限制解法。", "firsthand"),
    source("LAB", "Adventure Gamers PC 亲玩 · 月面到实验室的实录",
           "https://adventuregamers.com/walkthroughs/routine-walkthrough#chapter-5-endure",
           "穿越月表后见实验室，Laboratory 01 有 Kenneth 已显示记录和房内录音。",
           "只问环境、人物线和数据是否阅读；不引用任何程序、配方或材料。", "firsthand"),
    source("SAVE", "Neoseeker PC 亲玩 · 游戏内保存点",
           "https://www.neoseeker.com/routine/walkthrough",
           "游戏内固定存档点带 Save Data，保存写入所选进度。可在电车站及后期地区见到。",
           "说明玩家习惯，无跳过验证或操作方式。", "firsthand"),
    source("LETTERS", "Steam 原生玩家实录 · 员工留言与普通生活",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3628198597",
           "游戏内记录有 Kei Koyama、John Cooper、Todd Lanser、Jackie Huntley；关于商店饮料机的约定和租影片后约观影等普通留言。",
           "只用玩家直接转写可见条目，避免其推测、露骨内容或任何操作细节。", "firsthand"),
]


GROUPS = [
    ("从第一间房带走什么", "开场报到与第一次月景。", [
        ("表格和初见月面", "开场终端的报到表就在眼前。你仔细看一遍字，还是赶紧结束报到去看看窗外？",
         [("先读表，想知道我在这里被当成什么人", "r"), ("先看窗外，进基地最想看看月球什么样", "w")], "START GAME"),
        ("证件刚印出来", "证件已经从机器出来了。你多留一秒看看上面的字，还是把注意力放回第一次走的走廊？",
         [("看证件，想知道这作让自己从哪种身份开始", "r"), ("看走廊，想看看第一个房间外面是什么地方", "w")], "START"),
        ("旁边的录音与红色的走廊", "到 Gateway 红色走廊时，看到一份录音。你先听下去，还是多看看这段走廊本身？",
         [("听完，想知道为什么里面会提到 Kei", "s"), ("看看走廊，这里跟刚才的区域颜色完全不一样", "a")], "START RAW"),
    ]),
    ("空商场从哪认", "原版商场里可验证的多处明显地标。", [
        ("粉紫和蓝色", "第一次进商场，看到 Megazone 的粉色灯和蓝色游乐区。你先留心哪一个地标？",
         [("Megazone，想知道这个名字后面是什么店", "w"), ("游乐区，最想看看没人玩的地方摆成什么样", "a")], "MALL GAME"),
        ("白板边的留言", "到 Megazone 办公室，白板边有一段录音。你留在这里听，还是打算把时间留给大厅商店？",
         [("听录音，想知道这里原来是谁在用", "s"), ("看大厅，想先把几块招牌的位置认出来", "w")], "MALL RAW"),
        ("中庭的两家店", "商场中庭两个名字都认过了。你再去看看 O’Neill’s Electronics，还是沿路去红灯下的 Galaxy Video？",
         [("看电子店，想认一下这里卖的旧式造型", "a"), ("去录像店，想知道在月球上会租来什么看", "w")], "MALL LETTERS"),
    ]),
    ("从电车到宿舍", "实际地图、便签与生活环境。", [
        ("车站的两个动作", "刚回到电车站，旁边有存档点。你先存一下，还是接着走去看看车厢里面？",
         [("先存，想先保住刚才走到的地方", "game_recording"), ("进车厢，想早点看看下一个站名", "w")], "START SAVE"),
        ("04B 小纸条到底有多重要", "车厢里有张提到 04B 的便签。你先读清纸条，还是等进宿舍再慢慢认楼里的牌子？",
         [("读纸条，想知道为何单独写着这个门牌", "navigation_information_review"), ("先进宿舍，喜欢到了实地再一块块认", "w")], "HOME"),
        ("第二章愿意多留一会吗", "到宿舍经过能看清的洗衣房。你停下来看看这些日常物件，还是继续去 04B？",
         [("看看洗衣房，这些普通东西反倒容易记住", "a"), ("继续去 04B，便签提到的地方我想赶紧看见", "q")], "HOME GAME"),
    ]),
    ("听人说话还是看记录", "已经打开的游戏文档、影像和生涯碎片。", [
        ("员工日常邮件", "看到同事相约看《The Hatching》的邮件。你读完他们各自说了什么，还是先去看看提到的 Galaxy Video 招牌？",
         [("把邮件读完，基地还热闹时的人更让我好奇", "s"), ("看看招牌，想让这封邮件和实际场景对上", "w")], "LETTERS MALL"),
        ("04B 的记录和离开", "已在 04B 看到 Kei 留下的画面。你多看一会儿，还是到电车站继续？",
         [("看画面，想知道 Kei 到底经历过什么", "s"), ("回电车站，想看看这个房间带出的下一段", "q")], "HOME"),
        ("录音与眼前的人名", "接待区桌上有音频，屏幕上能看 Sophia 的文字。你先听声音，还是先读她的记录？",
         [("听声音，想知道这里的事情怎么被说出来", "r"), ("看看文字，想确定现在读到的是谁的那一段", "s")], "WARD"),
    ]),
    ("到没来过的地方怎么办", "ASN 和病区的辨识与推进。", [
        ("红色屏幕与中间光球", "进 ASN 的大厅看到中间发光的球。你多看一会儿它的样子，还是先看看旁边的红色屏幕显示了什么？",
         [("先看光球，没想到月面基地里会有这种东西", "a"), ("看屏幕，想知道游戏让人关注哪条信息", "p")], "ORB"),
        ("第一次看见整间树屋", "到 Ward 的树旁边。你先看看这棵树和房间，还是去读接待区里能看的资料？",
         [("先看树，好奇这种房间怎么会在病区里", "w"), ("先读资料，想知道这里以前有人在做什么", "s")], "WARD"),
        ("事故还是水道记录", "桌面同时放了事故记录和水道报告。你先翻哪一份？",
         [("事故记录，想先知道这段故事出过什么事", "s"), ("水道报告，想看看这些零散资料里有什么联系", "p")], "WARD"),
    ]),
    ("今天最想弄清的人", "有名称的职员、物件、档案。", [
        ("宿舍里熟悉的名字", "在宿舍找到那段录音后，你想先听完，还是先到挂着 04B 的这间房看它是什么样？",
         [("听完，怕错过这里的人在说什么", "s"), ("看房间，喜欢先把自己走到哪儿认清", "w")], "HOME"),
        ("受理处的两个痕迹", "来到 Kali 留下东西的那间。你先看看柜子在房间里的摆设，还是先读她屏幕上已有的文字？",
         [("看摆设，想知道这个人平时待的地方怎样", "w"), ("看文字，更想知道她留在这里的事", "s")], "WARD"),
        ("名字旁边的一次准备", "已经到了 James Mason 的档案场景。你先听他的声音，还是先读屏幕上能看到的日记？",
         [("听声音，想知道他讲那件事时的语气", "r"), ("读日记，想用文字把自己刚看过的事对起来", "p")], "WARD"),
    ]),
    ("要留个记号还是往前", "存档、复古戏剧和场景的取舍。", [
        ("刚走进空车厢", "电车门刚开。你在空车厢里先听一会儿，还是直接去看站名屏？",
         [("听一会儿，车厢空着时声音特别清楚", "h"), ("看站名屏，想知道这条线还去哪里", "navigation_information_review")], "START RAW GAME"),
        ("字幕前的那段声音", "在隔离区第一次听到基地的介绍声。你停下来再听几句，还是往前看一下声音从哪边传来？",
         [("停一下，想听清这地方先介绍了什么", "s"), ("往前看，环境里的声音方向我更想弄懂", "w")], "START GAME"),
        ("用一个画面记住走廊", "从宿舍回到车厢时，你先留张游戏截图，还是把看到的房间和洗衣区在心里对一下？",
         [("留图，想把那一站记在这次游玩里", "game_recording"), ("对一下，之前没看清普通房间怎么连着", "navigation_information_review")], "HOME RAW"),
    ]),
    ("不同声音选哪一种", "可听见的变化和任务进度。", [
        ("接着听实验室录音", "走进 01 号实验室时，桌上能听录音，屏幕也有 Kenneth 的资料。你先做哪一件？",
         [("听录音，想先听到来这里的人怎么说", "r"), ("读资料，想先记下来是哪件事的记录", "management_status_review")], "LAB"),
        ("再看一下月表还是进室内", "第五章第一次踩到月面。你多看看地上和远处的新设施，还是先往那座建筑去？",
         [("多看看，好一会儿没在画面里看到这么开阔的地方", "a"), ("先过去，想知道另一座设施要把故事带去哪", "w")], "LAB RAW"),
        ("寻常的两件事", "商场资料里既有约着买饮料的留言，也有约看录像的。你对哪一件会多看几行？",
         [("买饮料，小事更容易让我想到人还在这里的时候", "h"), ("看录像，想弄清谁约了谁和那家店的关系", "s")], "LETTERS MALL"),
    ]),
    ("闭上眼先想起哪处", "复古设计和不同真实游戏场景。", [
        ("一片商场和一排宿舍", "离开游戏后，先想起商场亮着的招牌，还是宿舍没人用的洗衣房？",
         [("商场，灯依然亮着却没什么人", "a"), ("洗衣房，像熟悉的日常突然停下来了", "s")], "MALL HOME"),
        ("一段开头的旁白还是第一次沉默", "第一次认出这作靠的是隔离区的介绍声，还是刚从屋里走出来之后不像有人生活的安静？",
         [("介绍声，它和空房间放在一起很有感觉", "r"), ("安静，玩到这里就觉得这基地以前一定发生了什么", "a")], "START GAME"),
        ("大厅中间的两种东西", "先浮现在脑子里的是 ASN 那个发光的球，还是 Ward 房间中间那棵树？",
         [("发光的球，进屋那一下不知道它是什么", "a"), ("树，想知道这种地方为什么会留下这个", "w")], "ORB WARD"),
    ]),
    ("拿到了哪种线索", "从游戏道具、记录和声音了解自己在这儿干什么。", [
        ("04B 影像和一段音频", "想理解基地发生过什么，你更记得 04B 里的片段，还是第一次在红色走廊听到 Kei 的名字？",
         [("04B 的画面，看完后终于知道该记住哪个人", "s"), ("红走廊的录音，第一次听见那名字就想追下去", "w")], "HOME START"),
        ("袖口那件东西或小屏", "记住的道具是手里的 C.A.T. 外观，还是电车里显示站名的那块屏？",
         [("C.A.T.，看着就知道月球上的东西是这种复古造型", "a"), ("站名屏，顺着那些叫法才把区域串在一起", "navigation_information_review")], "GAME START HOME"),
        ("文字或配音能认谁", "回想 Ward 最清楚的是听到一位员工的声音，还是在屏幕里看到一份署名的日记？",
         [("声音，记得说话时那个人像真的就在房间里", "r"), ("日记，读过他的名字才知道是哪段故事", "s")], "WARD"),
    ]),
    ("哪一种停下来最有印象", "短暂停留和可保存体验。", [
        ("独自逛一圈", "回想选了一站后自己慢慢看的时候，你更记得蓝色游乐区，还是一路安静的电车站？",
         [("蓝色游乐区，没人用的装饰让我停了会儿", "a"), ("电车站，喜欢空下来听远处有什么声音", "h")], "MALL START RAW"),
        ("固定存档和继续", "你更容易想起终于在站台存下这一段，还是后来沿着 04B 纸条看到新的门牌？",
         [("存下那一段，有个地方能留住自己的进度", "game_recording"), ("新门牌，原来车上的那张小纸条有用", "p")], "SAVE HOME"),
        ("中庭和红色招牌", "商场里你记得在哪个画面停得久？空的中庭，还是 Galaxy Video 门前的红灯？",
         [("中庭，站到那里才看清商场有多宽", "w"), ("红灯，这家店的名字和颜色一下就留下来了", "a")], "MALL"),
    ]),
    ("想把哪段带给别人", "本体剧情和体验特点。", [
        ("要介绍一次游戏", "只选一个片段给朋友看，你挑窗外第一次露出的月面，还是几封邮件写出的人物故事？",
         [("看月面，这是我最想让人第一眼看到的", "a"), ("讲邮件，几句寻常的话就能想象这里以前怎样", "s")], "START LETTERS"),
        ("中段两处有名字的地方", "让你最想再回看的地方是实验室里 Kenneth 的记录，还是 Ward 里 Sophia 的接待桌？",
         [("Kenneth 的记录，还有些意思自己没看全", "p"), ("Sophia 的接待桌，最喜欢听音频时那处的气氛", "s")], "LAB WARD"),
        ("忙过的商场和还亮着的屏", "想起 Union Plaza，你更先想到从前有人约看录像，还是自己独自站在很亮的老终端前？",
         [("有人约看录像，那时候这里有日常生活", "s"), ("还亮着的终端，复古的屏幕就是最记得的样子", "a")], "LETTERS GAME"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RTINES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'RTINE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="按你自己走过的剧情和游戏资料回答。没到过相应区域时可换题。题面只限虚构游戏内的观察和阅读。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="routinesteam", title="月球任务", game_ids=["steam-606160"],
    scope="Lunar Software / Raw Fury 原生 Steam Windows 2025 正式单人。聚焦 Union Plaza 月面虚构空间、叙事资料、声音和游戏存档。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方简中《月球任务》，原名 ROUTINE，Steam 2025-12-04 正式单人。区分 2012 预告、主机版特有选项和原声包。",
        "题面中的终端只读已呈现的文档、声音和画面。项目代号、地点、人名为虚构叙事，不提供任何密码、验证规避、实物改造或现实操作。",
        "没有将观景或看留言写成故事分支，不假定随时可重选章节。没进入后期区域可用前期替换。",
    ],
    modes=[dict(id='default', label="月球任务 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
