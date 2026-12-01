"""Rockman EXE collection Volume 1 and its four games."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ROCKEXE1_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Capcom Steam 简中商店页",
           "https://store.steampowered.com/app/1798010/?l=schinese",
           "Windows 正式版的四款菜单作品、重现旧版像素和合集插画与音乐。",
           "限定 Vol.1，普通3代和BLACK分别进入。"),
    source("PRESS", "Capcom 官方发布会资料",
           "https://prtimes.jp/main/html/rd/p/000003168.000013450.html",
           "标题画面有 3D 洛克人，艺术画廊和音乐播放器独立，平滑滤镜可开关。",
           "合集附加功能，无需购买预购外观。"),
    source("MAX", "Capcom 制作人采访",
           "https://news.capcomusa.com/2023/03/09/connect-with-the-latest-mega-man-battle-network-legacy-collection-info",
           "单人 Buster MAX 随时开关；3代开启时无法更新首领记录。",
           "只问打开设置和历史回想。"),
    source("MAP", "Al-gest 亲玩初代地图截图",
           "https://al-gest.com/rexeac/exe-map-kanntyougai/",
           "初代单人去官厅街，从地下铁到科学省，官方机构和爸爸的研究室。",
           "仅场景、外观和探索次序。", "firsthand"),
    source("SCHOOL", "Al-gest 亲玩初代学校剧情",
           "https://al-gest.com/rexeac/exe-story4/",
           "学校场景、教室、老师与同学的对话。",
           "不复述谜底和电子设备操作。", "firsthand"),
    source("ONE", "Capcom 合集1 Steam 初代战斗手册",
           "https://game.capcom.com/manual/REXEAC/vol1/en/steam/page/1/2",
           "虚构自定义画面、同名或同代码芯片可选，ADD 让下一轮出现更多选择。",
           "只用初代显示的游戏选项。"),
    source("TWO", "Capcom 合集1 Steam 2代战斗手册",
           "https://game.capcom.com/manual/REXEAC/vol1/en/steam/page/2/2",
           "芯片显示名称、代码和说明，ADD 按选中数量增加下一轮的槽；结算画面列等级、时间、奖励。",
           "不把2代ADD和初代互换，也不提供最优组合攻略。"),
    source("PET", "Capcom 合集1 Steam 2代基础手册",
           "https://game.capcom.com/manual/REXEAC/vol1/en/steam/page/2/1",
           "光热斗与洛克人各自主导画面，PET 对话，芯片资料夹、常用芯片和资料库。",
           "交替看人和电子伙伴是游戏叙事。"),
    source("STYLE2", "Capcom 合集1 Steam 2代型态手册",
           "https://game.capcom.com/manual/REXEAC/vol1/en/steam/page/2/3",
           "2代能在洛克人菜单来回切换已得型态，还能保留普通型态。",
           "不要求稀有联机型态。"),
    source("STYLE3", "Capcom 合集1 Steam 3代型态手册",
           "https://game.capcom.com/manual/REXEAC/vol1/zh-hant/steam/page/3/3",
           "父亲让玩家选强化当前型态或尝试新型态，普通版特有地面型态，BLACK版特有阴影型态。",
           "不描述触发规律或版本转移。"),
    source("NAVICUST", "Capcom 合集1 3代领航员个人化装置手册",
           "https://game.capcom.com/manual/REXEAC/vol1/zh-hant/switch/page/3/4",
           "3代和BLACK同内容，游戏内装置用形状和颜色不同的程序零件组装，能试运行。",
           "功能与 Steam 3代同收录，题目不依赖手柄操作或错误排列。"),
    source("CHIP", "Capcom 合集1 Steam 官方下载芯片手册",
           "https://game.capcom.com/manual/REXEAC/vol1/en/steam/page/1/6",
           "合集的单人菜单领旧活动配发的虚拟芯片，每档每张可领一次。",
           "游戏内附加，非玩家交换或真实下载。"),
    source("TROPHY", "Steam 合集1 官方成就",
           "https://steamcommunity.com/achievements/1798010",
           "初代假牙小支线、2代留言板任务和许可证、3代捉迷藏均可单人达成。",
           "只用条目中能确认的虚构活动。"),
    source("FIRSTHAND", "Steam PC 合集1 亲玩成就记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3241457376",
           "初代暑校有五道问答，洛克人可提升普通能力或蓄力；3代有动物园捉迷藏、资料夹男孩的问答、看灯按键小游戏。",
           "仅问玩家体验或是否参与；不复制解答。", "firsthand"),
    source("ART", "Capcom 合集正式发售公告",
           "https://news.capcomusa.com/2023/04/14/mega-man-battle-network-legacy-collection-is-available-now/",
           "画廊有官方插画、人物草图，另有神秘资料收录周边照片。",
           "两个合集共用画廊功能；不引用合集2独有的图或双合集数量。"),
    source("LIB", "Capcom 原版 2代电子说明书",
           "https://www.nintendo.com/eu/media/downloads/games_8/emanuals/game_boy_advance_8/Manual_GameBoyAdvance_MegaManBattleNetwork2_EN.pdf#page=18",
           "2代继承的资料库保存已发现芯片和 P.A. 合成记录。",
           "只询问收藏界面与个人评价。"),
]


GROUPS = [
    ("合集入口", "在合集菜单选要进入的作品或存档", [
        ("开两代", "启动合集，初代和2代都在菜单上。你先开哪一个？",
         [("初代，从热斗和洛克人的开头看起", "s"), ("2代，先试试多出的系统", "b")], "STORE"),
        ("三代版本", "3代通关后还想重玩。普通版和BLACK，你这回点哪个？",
         [("回普通版，继续培养地面型态", "g"), ("开BLACK，看看阴影型态怎么玩", "t")], "STYLE3"),
        ("旧档和先看三代", "2代还有旧档，3代也在菜单上。你今晚打开哪个？",
         [("接着玩2代，把没做完的故事收尾", "q"), ("先开3代，看这一回从哪儿讲起", "s")], "STORE"),
    ]),
    ("游戏里的街景和人物", "单人地图先停在哪个地点或跟谁打招呼", [
        ("初代地下铁", "从秋原町坐车到了官厅街。你先往哪里去？",
         [("在官厅街逛逛，认一下建筑位置", "w"), ("去科学省，看热斗爸爸的研究室", "r")], "MAP"),
        ("教室闲聊", "初代回学校，5年A班教室就在眼前。你先做什么？",
         [("和教室里的同学聊几句", "o"), ("过一遍学校地图，看看还有哪些房间", "w")], "SCHOOL"),
        ("热斗和洛克人", "2代卡在下一步。PET里能问洛克人，旁边还有人可聊。你先找谁？",
         [("听洛克人怎么说", "navigation_information_review"), ("先和当地人聊，顺便看看他们在忙什么", "r")], "PET"),
    ]),
    ("虚拟芯片整理", "在眼前的个人化芯片资料夹或面板中做不同取舍", [
        ("初代抽牌", "初代抽到两张同名芯片，还有一张同代码。你先凑哪组？",
         [("凑同名，连用两次熟悉的效果", "t"), ("凑同码，试试不一样的效果接在一起", "b")], "ONE"),
        ("二代起手", "打开2代的芯片资料夹。你想把什么设成常用芯片？",
         [("每回都派得上用场的那张", "y"), ("还不熟，但一直想试的那张", "i")], "PET"),
        ("二代换牌", "2代有几张芯片这轮用不上。你会怎么选？",
         [("选现成的芯片，这轮先出手", "t"), ("把暂时用不到的交给ADD，下轮多看几张", "b")], "TWO"),
    ]),
    ("支线去留", "把游戏时间花在当前的小活动还是推进主流程", [
        ("初代假牙", "初代碰到找假牙的支线。你打算怎么安排？",
         [("先把这件小事办完，看看对方的反应", "r"), ("先推主线，之后再回来找", "q")], "TROPHY"),
        ("二代委托板", "2代留言板有新委托，许可证考核也在眼前。先做哪件？",
         [("挑一个委托，先听听求助者的故事", "s"), ("先去考许可证，看看能开哪些新区域", "k")], "TROPHY"),
        ("动物园孩子", "3代到了动物园附近，有孩子喊你玩捉迷藏。你怎么选？",
         [("参加，跟着孩子们玩一圈", "o"), ("沿着原路推进剧情，路过再加入", "q")], "FIRSTHAND"),
    ]),
    ("合集视听设置", "决定合集辅助或美术界面怎么用", [
        ("初代像素", "初代画面刚载入。你想看平滑滤镜，还是保留像素边缘？",
         [("开滤镜，看细线条顺不顺眼", "a"), ("用原始像素，看当年的画面", "s")], "PRESS"),
        ("标题人物", "回到合集标题画面，3D洛克人在菜单旁。你先做什么？",
         [("在标题停一下，看他怎么回应", "r"), ("进画廊，翻翻这四作的插画", "a")], "PRESS"),
        ("立绘和曲子", "画廊和音乐播放器都能打开。你只有一会儿，准备去哪？",
         [("看角色草图，看看人物怎么画出来的", "a"), ("从音乐列表找一首熟悉的场景曲", "h")], "STORE"),
    ]),
    ("领航员试装", "在菜单切换型态，决定培养方向或试装零件", [
        ("二代型态", "2代刚拿到新型态，菜单还能切回旧型态。下一段你用哪个？",
         [("换上新型态，先试手感", "t"), ("继续用旧型态，熟了再换", "g")], "STYLE2"),
        ("三代培养", "3代里爸爸问你想强化当前型态，还是试别的型态。你怎么答？",
         [("继续强化这一套", "g"), ("尝试不同型态，看看哪里不一样", "i")], "STYLE3"),
        ("初代能力升级", "初代刚拿到一件升级道具。你先点普通能力，还是蓄力？",
         [("先加普通能力，每一轮都用得上", "y"), ("先加蓄力，试试新的节奏", "i")], "FIRSTHAND"),
    ]),
    ("重玩节奏", "选择是否调用只在合集提供的工具或如何保留可比结果", [
        ("单人旧段", "初代一段熟悉的剧情想重看，路上还有不少交手。你会开Buster MAX吗？",
         [("打开，快点到想重看的那段剧情", "pace_flexible"), ("关着，顺便试一个没用过的资料夹", "b")], "MAX"),
        ("三代记录", "3代想再见一次旧首领。你这回是看演出，还是挑战耗时？",
         [("开Buster MAX，快点看到这段演出", "s"), ("关着，和上次的耗时比一比", "k")], "MAX"),
        ("活动芯片", "合集菜单里有能领的旧活动芯片。你准备什么时候拿？",
         [("现在领一张，加入资料夹试试", "b"), ("先玩现有资料夹，想换口味再领", "pace_flexible")], "CHIP"),
    ]),
    ("再玩片刻", "用最后几分钟做清楚的一件小事", [
        ("初代暑校问答", "初代到了暑校，有个同学出了五道问答。你会答完再走吗？",
         [("答完，看看能答对几道", "p"), ("先走，去看暑校里的其他地方", "w")], "FIRSTHAND"),
        ("三代小游戏", "3代看灯按键的小游戏已经玩过一遍。你准备再来一把吗？",
         [("再来一次，试试能不能多跟几步", "t"), ("回主线，去看下段故事", "s")], "FIRSTHAND"),
        ("二代牌库", "结束2代这次游玩前，还有几分钟。你翻资料库，还是再整理一遍资料夹？",
         [("翻资料库，重看新登记的芯片", "c"), ("整理资料夹，留一套下次就能用的", "y")], "LIB"),
    ]),
    ("人物与同行", "回想喜欢NPC还是伙伴反馈或家人关系", [
        ("两边闲话", "在2代，热斗能找洛克人聊，走到电子世界也可以反过来问热斗。哪种更有意思？",
         [("热斗去问洛克人，像两个人商量", "o"), ("洛克人回问热斗，像小伙伴交换位置", "r")], "PET"),
        ("初代学校和科学省", "回想初代，学校教室和科学省，你对哪里的人印象更深？",
         [("教室里碰见的同学，像真的回学校了", "r"), ("科学省的爸爸，好奇他平时研究什么", "s")], "MAP"),
        ("三代型态对话", "3代爸爸问你往哪个方向培养型态。这个小场面有什么吸引你？",
         [("让自己开口决定往哪条路走", "g"), ("像爸爸在关心洛克人接下来的变化", "s")], "STYLE3"),
    ]),
    ("提示与游戏记录", "回忆从资料或短反馈中获得乐趣的区别", [
        ("结算页", "2代一场结束，结算上有时间、等级和奖励。哪一项值得你多看一眼？",
         [("时间和等级，想知道这次打得怎么样", "f"), ("掉的奖励，想看看添了什么芯片", "c")], "TWO"),
        ("合成记忆", "2代资料库里有芯片表，也有P.A.合成记录。哪个更想翻出来看？",
         [("芯片表，看看还有哪些格没填", "c"), ("P.A.记录，想起当时怎么发现的组合", "p")], "LIB"),
        ("三代大赛问答", "3代的大赛上，答对问答能拿到备用资料夹。你最在意什么？",
         [("认出问答里提过的角色和细节", "p"), ("拿到新资料夹，看看里面配了哪些芯片", "b")], "FIRSTHAND"),
    ]),
    ("收藏中的风格", "回看画廊、系列风格或可见的游戏对象", [
        ("画廊神秘资料", "画廊有角色插画，也有当年的周边照片。哪一类让你印象更深？",
         [("角色插画，能看清像素里藏住的衣服细节", "a"), ("周边照片，想起当年见过的东西", "c")], "ART"),
        ("三代样子", "回想3代型态变化，你最在意哪部分？",
         [("洛克人身上的配色和造型变化", "a"), ("换了型态后，能搭出一套不同的资料夹", "b")], "STYLE3"),
        ("三代拼片印象", "3代改装窗里，用彩色零件给洛克人搭能力。哪一步更有意思？",
         [("把形状不同的零件拼进同一块板上", "p"), ("用拼好的能力回关卡试一趟", "t")], "NAVICUST"),
    ]),
    ("系列再玩动机", "回想原版支线、合集新功能或作品偏好", [
        ("初代支线后", "回想初代找假牙那段，小支线里你喜欢什么？",
         [("帮普通角色把一件小事办妥", "r"), ("在主线边上找到原本没留意的内容", "w")], "TROPHY"),
        ("3代动物园回忆", "回想3代动物园附近玩捉迷藏。你记住的是哪一部分？",
         [("跟孩子们聊着聊着就玩了起来", "o"), ("重新走过熟悉的街，才发现能藏在那儿", "w")], "FIRSTHAND"),
        ("常用芯片回顾", "回想2代开局能先用自己设的常用芯片。它最适合帮你做什么？",
         [("把常用的组合打得更顺", "y"), ("让自己多试一张平时用不上的芯片", "i")], "PET"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ROCKEXE1S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ROCKEXE1_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="剧情和界面均为虚构游戏体验。普通3代与BLACK分开；不混入合集2的改造卡、联机交易或外接设备。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="rockmanexevol1steam", title="ROCKMAN EXE 合集1", game_ids=["steam-1798010"],
    scope="Steam Windows 本体，收录《ROCKMAN EXE》《ROCKMAN EXE 2》《ROCKMAN EXE 3》《ROCKMAN EXE 3 BLACK》。只依赖单人内容和合集菜单。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "早期作品的基础机制和合集菜单可覆盖未玩齐四作的玩家；换题有跨作品和合集级选项。",
        "Buster MAX沿用英文识别；3代开启时不会刷新首领耗时记录，题面不把该限制推广给初代与2代。",
    ],
    modes=[dict(id='default', label="ROCKMAN EXE 合集1 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
