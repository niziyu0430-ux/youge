"""Command & Conquer Renegade, original campaign in the Steam PC release.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'RENEGADE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "EA 在 Steam 的正式商品页",
           "https://store.steampowered.com/app/2229890/Command__Conquer_Renegade/",
           "Steam App 2229890 是西木原作的 Windows 发行并包含单人剧情，以 Havoc 体验 C&C 原作中的建筑与世界。",
           "原版游戏和再发行身份"),
    source("API", "Steam App 2229890 的简中发行元数据",
           "https://store.steampowered.com/api/appdetails?appids=2229890&l=schinese",
           "正式简中商品名，原生 Windows 的 game 条目。",
           "仅取身份，不据此判断用户地区供应情况"),
    source("PLAY", "Westwood 原版 PC 手册 单人和存档",
           "https://gamepedia.cursecdn.com/cnc_gamepedia_en/c/cd/Renegade_-_English.pdf#page=5",
           "单人菜单包括教程、战役、读档；星标为独立任务、战役自动档是最新一章开头、快速档两个、手动档可命名。",
           "历史单人菜单"),
    source("EVA", "Westwood 原版 PC 手册 EVA 数据链",
           "https://gamepedia.cursecdn.com/cnc_gamepedia_en/c/cd/Renegade_-_English.pdf#page=5",
           "EVA 暂停游戏，分目标、人物、地图和建筑栏目，数据盘补充档案，简表可以看眼下的任务。",
           "只使用可见小说式档案与界面"),
    source("HUD", "Westwood 原版 PC 手册 HUD",
           "https://gamepedia.cursecdn.com/cnc_gamepedia_en/c/cd/Renegade_-_English.pdf#page=9",
           "HUD 任务页绿星为主要、蓝星为次要；小图标可切换，独立的 EVA 有进度和已完成项目。",
           "读游戏界面，无任务的现实做法"),
    source("CAM", "Westwood 出版的 First Decade 原版说明",
           "https://manuals.plus/m/7d97edf04b04ee4ac363ca07d70afac52821b1641f94cc6b846f2268fcb843b4.pdf#page=17",
           "可切第一和第三人称，默认支持截图和 EVA 任务帮助。",
           "同原作重发行的本体按键"),
    source("SOUND", "Westwood 原版 PC 手册 游戏选项",
           "https://gamepedia.cursecdn.com/cnc_gamepedia_en/c/cd/Renegade_-_English.pdf#page=7",
           "可独立调整音效、过场和配乐音量，支持键位设定。",
           "只问游戏偏好"),
    source("SCORE", "EA 授权 Prima 原版手册 难度与评分",
           "https://manuals.plus/m/4d5ee08d051c8c2365b27e76336f7177538b153d1c3a761614eb2f1cbb361735.pdf#page=6",
           "Recruit、Soldier、Commando 三档；单关评分看难度、用时、额外目标和读档。",
           "仅复盘用时和两个目标类型"),
    source("CAST", "EA 授权 Prima 原版手册 角色",
           "https://manuals.plus/m/4d5ee08d051c8c2365b27e76336f7177538b153d1c3a761614eb2f1cbb361735.pdf#page=41",
           "Nick Parker 外号 Havoc，Sydney 和 Ignatio Mobius 的父女关系、Sakura 与 Havoc 的旧缘。",
           "角色剧情回顾"),
    source("LOC", "EA 授权 Prima 原版手册 艺术场景与早期关卡",
           "https://manuals.plus/m/4d5ee08d051c8c2365b27e76336f7177538b153d1c3a761614eb2f1cbb361735.pdf#page=88",
           "Rescue and Retribution 有峡谷和 Hand of Nod 建筑，章节 Stowaway 有船与舱室，附原版截图。",
           "不使用解法或路线步骤"),
    source("RECORD", "原版 Windows PC 全章节录屏",
           "https://www.youtube.com/watch?v=adSNh8PCWxM",
           "原版任务开头与过场，00:00 The Scorpion Hunters，08:04 Rescue and Retribution，2:56:33 Stowaway。",
           "证实早期和中期章节画面、演出及结算", "firsthand"),
    source("TOWER", "Steam 第一张原版截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229890/ss_e2b2dec6b7aa04dbc40d86c8aacb836e21fd3de1.1920x1080.jpg?t=1779987211",
           "低角度可见黑塔、红色轮廓与 Nod 标记。",
           "对应 App 正式截图，采用可见场景的颜色、构图或角色模型"),
    source("CANYON", "Steam 第三张原版截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229890/ss_f98f30d81aac624aaecf14d9b8dc49458ab82be7.1920x1080.jpg?t=1779987211",
           "第三人称角色模型、岩地、机舱与室外反差。",
           "对应 App 正式截图，采用可见场景的颜色、构图或角色模型"),
    source("TOWN", "Steam 第四张原版截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229890/ss_07db4092f0b50aa46fb108db57067acd6b462620.1920x1080.jpg?t=1779987211",
           "蓝黑天空、斜顶楼房、广场和颜色鲜明的模型。",
           "对应 App 正式截图，采用可见场景的颜色、构图或角色模型"),
]


GROUPS = [
    ("从单人菜单进游戏", "这一次从哪里开始", [
        ("单人菜单", "进单人菜单时还没上手，你会直接开战役吗？",
         [("先走一遍教程，熟悉 EVA 跟镜头", "t"), ("直接进战役，跟着 Havoc 的剧情慢慢懂", "r")], "PLAY"),
        ("两个档各有理由", "回游戏看到自动档和昨晚的手动档，你读哪个？",
         [("读最新一关开头的自动档，整段接着走", "q"), ("读手动档，从记得的那处继续", "pace_flexible")], "PLAY"),
        ("带星存档", "存档列表里有个打过的星标任务，你今天想玩什么？",
         [("重玩星标关，这次看看评分能不能高一些", "k"), ("打开战役存档，往下看没玩过的剧情", "s")], "PLAY"),
    ]),
    ("选个镜头看看", "用不同的镜头留意角色或布景", [
        ("从机舱到岩地", "从机舱看出去是片岩地，你用哪个镜头看？",
         [("留第一人称，像自己刚踏进这个地方", "r"), ("切到第三人称，看看 Havoc 在画面里的样子", "a")], "CANYON"),
        ("红黑高塔", "Nod 的红黑高塔出现在眼前，你会换镜头吗？",
         [("留第一人称，仰头看塔有多高", "a"), ("切第三人称，让人物和高塔一起入画", "game_recording")], "TOWER"),
        ("蓝夜小镇", "一抬头就是夜里的小镇，你想怎么走过这幕？",
         [("从第一人称慢慢看房檐和街灯", "w"), ("切第三人称，看看 Havoc 在这景里的样子", "a")], "CAM"),
    ]),
    ("读一眼 EVA", "给游戏信息留多少时间", [
        ("谁在说话", "收到一段 EVA 消息却没听全，你先翻哪？",
         [("开 EVA 的目标页，把刚才那件事读明白", "navigation_information_review"), ("先看游戏里的简短提示，边玩边跟这段", "q")], "EVA"),
        ("人物和建筑条目", "EVA 新增了人物资料和建筑资料，你先读哪页？",
         [("点开人物，看看他和 Havoc 什么关系", "s"), ("翻建筑，想知道刚才认出来的东西叫什么", "c")], "EVA"),
        ("目标列表里两种颜色", "目标栏同时有绿标和蓝标，你先读哪条？",
         [("先读绿标，把当前这一章接上", "q"), ("先看蓝标，想知道沿途多了件什么事", "w")], "HUD"),
    ]),
    ("给进度留个位置", "在单机关卡里如何记住现场", [
        ("特殊场景手动档", "刚看到一处喜欢的场景，怎么留下它？",
         [("手动存一份，名字写成我记得的画面", "game_recording"), ("留一张截图，继续玩这一关", "a")], "CAM"),
        ("新阶段前快存", "事情才做了一半，马上得停。你怎么留档？",
         [("用快存，回来就能接上刚才这步", "pace_flexible"), ("开手动存档，给这一步写清楚名字", "game_recording")], "PLAY"),
        ("入关中途想重玩", "打完一段才发现自己更想体验关卡开头，你怎么做？",
         [("下回读那一关的入口档，把开头再看一遍", "s"), ("保持现在的进度，下回从自己停的地方开始", "q")], "PLAY"),
    ]),
    ("留意长任务之外的小东西", "对额外游戏内容的先后偏好", [
        ("数据盘拾起", "路上拿到了数据盘，接下来你会怎么做？",
         [("打开 EVA，看看它添了什么档案", "c"), ("继续这段任务，等停下来时再读盘", "q")], "EVA"),
        ("简图和场景", "在建筑旁觉得有点迷路，你会先开哪一页？",
         [("先看地图，确认自己在关卡哪个位置", "navigation_information_review"), ("先读建筑档案，看看眼前是什么地方", "s")], "EVA"),
        ("主次一起更新", "画面接连弹出两条新任务，你会怎么处理？",
         [("翻简表，只看还有哪些待办", "q"), ("开 EVA 完整列表，连已经做过的也扫一遍", "navigation_information_review")], "HUD"),
    ]),
    ("改一条设置", "找适合自己听和看的方式", [
        ("过场听不清", "过场里的几句话没听清，暂停后你先怎么调？",
         [("调高过场音量，下段听清对白", "s"), ("先保留声音设置，下次开局多听一遍", "t")], "SOUND"),
        ("游戏配乐太响", "走在关卡里音乐比环境声响，你想怎么改？",
         [("调低配乐，留着脚步和场景的声音", "h"), ("保留配乐的存在感，游戏音效再小一点", "a")], "SOUND"),
        ("镜头键找不到", "切视角的键总按错，你会怎么解决？",
         [("到键位里换成手边好找的位置", "pace_flexible"), ("留着原来的键，在教程里多试几次", "t")], "CAM"),
    ]),
    ("打关前后定个目标", "在练习、推进和记录间取舍", [
        ("新建档选档位", "新开战役时停在 Recruit 和 Soldier 之间，你偏哪档？",
         [("先用 Recruit，想早一点弄懂人物", "s"), ("从 Soldier 开始，先试试自己能不能适应", "t")], "SCORE"),
        ("星数一般", "关卡过了，星数比想的少。你接下来做什么？",
         [("拿这关练一次，想刷高一颗星", "k"), ("先往下看剧情，这关已经够我回味了", "s")], "SCORE"),
        ("结算两栏", "过关后用时和额外目标都有记录，你先看哪个？",
         [("看用时，和上次的节奏比一比", "f"), ("看额外目标，找有没有漏掉游戏里的小故事", "c")], "SCORE"),
    ]),
    ("一幕结束接哪里", "把故事和画面接下去", [
        ("蝎猎者第一幕", "《The Scorpion Hunters》结束，你想先干什么？",
         [("直接接下一章，看看 Havoc 会去哪里", "s"), ("先看本关结算，记住第一次玩的结果", "f")], "RECORD"),
        ("谷地里看见建筑", "《Rescue and Retribution》里看到 Nod 之手，你先看什么？",
         [("多看一眼整栋楼在谷地里的样子", "a"), ("翻 EVA 认一下这个建筑名字", "navigation_information_review")], "LOC"),
        ("船里和船外", "玩到《Stowaway》那段船上场景，你想先看些什么？",
         [("多看看船上房间是怎样画出来的", "w"), ("继续下一段，我想先知道 Havoc 会遇到谁", "s")], "RECORD"),
    ]),
    ("人物留下的印象", "回顾记住角色的原因", [
        ("Havoc 怎么说话", "最初几段过场里，你更记得 Havoc 哪一面？",
         [("他说话又快又冲的样子", "r"), ("他怎么把故事从一个地点带到下一个", "s")], "RECORD"),
        ("Mobius 父女", "回想 Mobius 父女，你更惦记哪条线？",
         [("Sydney 自己在这一段里怎么面对局面", "r"), ("博士和他的家人为什么会被卷进来", "s")], "CAST"),
        ("Sakura 的独立戏", "想起 Sakura 出场时，你先想起什么？",
         [("她和 Havoc 之间好像没讲完的旧事", "s"), ("她出场的神态和那股气场", "a")], "CAST"),
    ]),
    ("什么值得留一张图", "回顾能认出这作的画面", [
        ("高塔的两种尺度", "那座高塔你会留哪种画面？",
         [("只看红线勾出一整座塔的黑色轮廓", "a"), ("从地面看小小的 Havoc 站在塔旁", "r")], "TOWER"),
        ("镇上夜色", "小镇那一幕，你更记得什么？",
         [("蓝黑的天和广场上的建筑", "a"), ("自己跑过街上、看见屋檐逐个出现的感觉", "w")], "TOWN"),
        ("舱边的光", "回想从机舱朝外看的画面，你更喜欢哪部分？",
         [("舱里暗，外头的岩地一下亮起来", "a"), ("第三人称看过去，Havoc 显得特别小", "r")], "CANYON"),
    ]),
    ("游戏外也会记得什么", "回想界面、声音和评分的记忆", [
        ("EVA 的帮助", "回想 EVA 的作用，你最舍不得少哪一块？",
         [("能在暂停时慢慢看的世界资料", "c"), ("平时冒出来的简短提醒，知道下一段做什么", "q")], "EVA"),
        ("游戏声音", "重想刚开战役那阵声音，你最有印象的是？",
         [("关卡里一直跟着画面的配乐", "a"), ("角色对白和屋里屋外不同的声音", "r")], "SOUND"),
        ("给自己一次重玩", "想起一次重开旧任务，你爱的是哪部分？",
         [("发现当初漏看的次要目标", "c"), ("自己越来越顺，看结算用时缩短", "t")], "SCORE"),
    ]),
    ("把它推荐给谁", "回顾最想让别人体验的一部分", [
        ("熟悉系列的人", "朋友只玩过早期 C&C，你想给他看这作哪一面？",
         [("熟悉的 Nod 地标变成能站在前面看的一栋楼", "a"), ("Havoc 有自己的一条线，想给他看看那些过场", "s")], "STORE"),
        ("初次玩的人", "朋友没玩过 C&C，你最想让他先试什么？",
         [("试试视角切换，看看两种构图喜欢哪种", "i"), ("开战役，认识这个叫 Havoc 的人", "r")], "CAM"),
        ("五年之后", "隔几年再开《变节者》，你先做哪件想做的事？",
         [("翻 EVA，找回以前收集过的世界资料", "c"), ("读一个星标任务，看看老关卡还能不能顺手", "t")], "PLAY"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RENEGADES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'RENEGADE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只问历史正式本体可体验的游戏内容，采用单人章节、EVA 界面、星级、过场、场景和视角；不涉及 Renegade X、模组、未完成续作或需要当前联机的内容。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="renegadesteam", title="命令与征服：变节者", game_ids=["steam-2229890"],
    scope="Westwood 原版《Command & Conquer Renegade》原生 Windows 的教程和单人战役，包含 EA 2024 年同一原作的 Steam 重发行版。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "原正式简中标题为《命令与征服：变节者》。Steam 简中 API 核实同一 App，部分区域的当前商店页面可见性存在差异。",
        "任务名以游戏英文名为核对依据，题中按已发布章节的场景提问，采用官方原版资料与 PC 实录。",
    ],
    modes=[dict(id='default', label="命令与征服：变节者 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
