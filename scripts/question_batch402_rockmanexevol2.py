"""Steam Rockman EXE collection Volume 2, games four through six."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ROCKEXE2_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "Capcom Steam 简中正式商店",
           "https://store.steampowered.com/app/1798020/?l=schinese",
           "列出六个游戏版本、Windows 支持、合集2原画和音乐。",
           "独立 App，不用包含合集1的捆绑包。"),
    source("M4", "Capcom 4 RED SUN 欧洲原版手册",
           "https://www.nintendo.com/eu/media/downloads/games_8/emanuals/game_boy_advance_8/Manual_GameBoyAdvance_MegaManBattleNetwork4RedSun_EN_DE_FR_ES_IT.pdf#page=22",
           "三场锦标赛、多周目对手和道具、保留资料夹和培养结果、商店请求服务。",
           "素材为原版 RED SUN；只用合集继承的单机内容。"),
    source("M4MAP", "VGMaps 4代原图留存",
           "https://vgmaps.de/maps/gba/mega-man-battle-network-4-blue-moon-red-sun",
           "4代Den Dome场馆和外场、电器街、Castillo游乐园广场和城堡像素地图。",
           "亲自采集的原版地图；不问电子设备入口。", "firsthand"),
    source("SOUL4", "Capcom 合集2 官方4代灵魂共鸣指南",
           "https://game.capcom.com/manual/REXEAC/vol2/zh-hant/switch/page/1/3",
           "淘汰赛对手灵魂逐步解锁并出现在PET角色图标中，换造型和能力；红日有萝露之魂。",
           "与PC共通的游戏内容。"),
    source("FACE4", "Capcom 合集2 官方4代画面说明",
           "https://game.capcom.com/manual/REXEAC/vol2/zh-hant/switch/page/1/2",
           "心灵之窗反馈平常心、不安、完全同步等；改装视窗可用芯片灵魂共鸣。",
           "只问虚构界面和对玩家的反馈。"),
    source("SOUL5", "Capcom Steam 5代双重灵魂手册",
           "https://game.capcom.com/manual/REXEAC/vol2/en/steam/page/2/3",
           "BLUES和COLONEL各有所属灵魂和图标；如Proto Soul和Colonel Soul造型与能力不同。",
           "用Steam名称 BLUES 对应英版手册的 ProtoMan 队。"),
    source("M5", "Capcom 合集2 官方5代解放任务手册",
           "https://game.capcom.com/manual/REXEAC/vol2/zh-hant/switch/page/2/4",
           "地图有不同地面、黑暗地面、道具地面、队伍和专属技能、回合与解放结果。",
           "与Steam共通；只使用虚构任务系统。"),
    source("M5MAP", "VGMaps 原版5代地图实录",
           "https://vgmaps.com/Atlas/GBA/index.htm?newwindow=true",
           "5代 Oran 岛、古矿坑和官方绘制的地图。",
           "亲采原版素材；以中性中文描述地点。", "firsthand"),
    source("M5RETRY", "合集正式版5代解放任务亲玩记录",
           "https://note.com/utsukinoel/n/n27e807229651?hl=en",
           "已完成的解放关卡可以再挑战；可比较完成回合和奖励。",
           "记录为 PS4 合集同款模式，问题按Steam本体也可用的内容编写。", "firsthand"),
    source("CROSS", "Capcom Steam 6代跨界变化手册",
           "https://game.capcom.com/manual/REXEAC/vol2/en/steam/page/3/4",
           "操控联动领航员接受试炼，解锁版本专有的跨界变化；二者可与兽化结合。",
           "不假设GREGAR可以直接用FALZAR的变体。"),
    source("BEAST", "Capcom 合集2 6代兽化与心灵之窗",
           "https://game.capcom.com/manual/REXEAC/vol2/zh-hant/switch/page/3/3",
           "电脑兽三回合后疲劳，兽化与普通状态、两版本的外观存在区别。",
           "同合集Steam内容。"),
    source("AQUARIUM", "合集2 原生普通难度水族馆剧情完整实录",
           "https://www.bilibili.com/video/BV1Wz4y1a7u9/",
           "合集2简中FALZAR实录中第二章有水族馆，后段为绿镇。",
           "仅以可见外景和故事为证。", "firsthand"),
    source("PATCH", "Capcom 合集2制作人访谈",
           "https://news.capcomusa.com/2023/03/09/connect-with-the-latest-mega-man-battle-network-legacy-collection-info",
           "游戏菜单可自选过去的改造卡，5与6保留不同佛鲁迪跨界造型；Boktai故事素材、Buster MAX的单机模式和留记录条件。",
           "不使用需要老掌机配件或线上时段的功能。"),
    source("CUST", "Capcom Steam 4代领航员个人化手册",
           "https://game.capcom.com/manual/REXEAC/vol2/en/steam/page/1/4",
           "菜单里的颜色零件、格子、零件说明、试运行与放置方式。",
           "仅游戏内试装。"),
    source("ACH", "Capcom Steam 合集2成就表",
           "https://steamcommunity.com/achievements/1798020",
           "分开登记各版灵魂/跨界变化、4代标准芯片收藏，5代解放成就，6代小游戏和圆满交付。",
           "只写本体有的项目。"),
    source("PLAY", "Steam Windows 合集2亲玩成就记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3303364372",
           "4代二周目/特殊芯片，5代各任务和队伍，6代稀有角色卡、特定地图的联动领航员试炼。",
           "只使用地点、菜单和完成感受，无解题步骤。", "firsthand"),
]


GROUPS = [
    ("出门先去哪", "选定现有地图内先停的一处", [
        ("四代场馆外", "4代到了Den Dome场馆。你先在哪停一下？",
         [("进场看看这一场的对手", "q"), ("绕到外面，看看比赛日都有什么", "w")], "M4MAP"),
        ("五代岛上", "5代到了奥兰岛，岛上的路和旧矿坑都看得见。你先往哪边走？",
         [("先绕岛走走，认认路", "w"), ("去旧矿坑，看看下面有什么", "p")], "M5MAP"),
        ("六代水族馆", "6代走进水族馆，你先跟着故事走，还是先看看展区？",
         [("跟着热斗这段剧情走", "s"), ("先沿展区看看，找找游戏里的海洋动物", "w")], "AQUARIUM"),
    ]),
    ("先配哪一套", "用所属作品菜单反映不同养成或筹备", [
        ("四代萝露之魂", "RED SUN刚拿到萝露之魂，你会动现成的资料夹吗？",
         [("加几张能配合这个新造型的芯片", "b"), ("先用一路带来的资料夹熟悉比赛", "t")], "SOUL4"),
        ("五代队友图案", "5代PET里多了队友的灵魂图标。你下一步做什么？",
         [("去整理一套用得到这个灵魂的芯片", "b"), ("留着旧牌组，继续沿队伍故事走", "s")], "SOUL5"),
        ("六代火版和水版", "6代已经解锁联动领航员。下一场，你想换上他的力量吗？",
         [("换上，看看熟悉的芯片用起来有什么变化", "i"), ("维持普通状态，先练熟现在这套", "t")], "CROSS"),
    ]),
    ("先推进哪一步", "面对确切的本作任务选择", [
        ("四代二周目", "4代红日第一次看完结局。你这就进第二轮吗？",
         [("进，想看看首轮没遇到的人", "s"), ("留在本轮补漏收的芯片", "c")], "M4"),
        ("五代普通格和道具格", "5代解放任务里，一块地面可能有道具，另一块通向目标。先选哪格？",
         [("去道具格，看看有没有能用的东西", "w"), ("走向目标，先让任务往前推", "q")], "M5"),
        ("六代绿镇试炼", "6代来到绿镇，湖边遇见可以开启领航员试炼的人。你怎么安排？",
         [("先聊聊，把这趟试炼接下来", "t"), ("记住他的位置，先办主线手头的事", "q")], "PLAY"),
    ]),
    ("资源和预设", "就手边的道具、零件或辅助做取舍", [
        ("四代零件盘", "4代个人化装置快摆满了，又拿到一件新零件。你会怎么放？",
         [("腾块地方试装新零件", "b"), ("保持现在的摆法，先看看这套顺不顺手", "y")], "CUST"),
        ("五代佛鲁迪造型", "5代合集菜单已有佛鲁迪改造卡。你会在这一段打开它吗？",
         [("打开，想看看洛克人换造型的样子", "a"), ("先沿用自己的设定，走完这段剧情", "pace_flexible")], "PATCH"),
        ("六代计时", "6代想再打一遍遇过的首领。你怎么用Buster MAX？",
         [("开着，早点重看演出", "s"), ("关着，看看能不能刷新用时", "k")], "PATCH"),
    ]),
    ("用哪个按钮", "在该作游戏界面选择下一步", [
        ("四代心灵之窗", "4代洛克人的心灵之窗变成“不安”。手里的芯片还够用，你怎么继续？",
         [("先把这套熟悉的芯片用完", "y"), ("看看当前新增了哪些选择，再决定", "navigation_information_review")], "FACE4"),
        ("五代下一位领航员", "5代解放任务轮到下一位领航员。你会先看他的专长吗？",
         [("先看，看看能不能用得上他的那项本事", "navigation_information_review"), ("先走熟悉的格子，保持这局节奏", "t")], "M5"),
        ("六代倒数", "6代兽化的计数快到底了。下一局你准备怎么开场？",
         [("早一点回到熟悉的普通状态来安排", "y"), ("再试一次兽化，重新体会那几回合", "t")], "BEAST"),
    ]),
    ("小游戏和边线", "在本体明确可选的支线中选择", [
        ("四代城堡广场", "4代逛到Castillo乐园，城堡和广场都在眼前。你先去哪？",
         [("直接进城堡，看看门里什么样", "w"), ("先留在广场，看乐园里的人都在聊什么", "o")], "M4MAP"),
        ("五代有空再打一局", "5代的解放关已经走通了。还有一点时间，你想再打一遍吗？",
         [("再试，看看能不能少花几个回合", "k"), ("继续后面的剧情，看队伍接着去哪", "s")], "M5RETRY"),
        ("六代对战卡", "6代小课室找到对战卡。你会跟着新玩法走吗？",
         [("去看看能登记哪些小怪，留点时间收集", "c"), ("把卡先放着，把热斗眼前这段忙完", "q")], "PLAY"),
    ]),
    ("换队和换版", "从六个单机版本的发展线索做选择", [
        ("四代开启另一版", "刚玩完4代RED SUN，还没打开过BLUE MOON。你想重回哪边？",
         [("开BLUE MOON，看另一版的共鸣角色", "w"), ("留在RED SUN，把之前的灵魂继续用熟", "g")], "SOUL4"),
        ("五代回标题", "5代BLUES队通关了，想接着玩。你下一次进哪个存档？",
         [("开COLONEL队，看看另一队都有谁", "s"), ("回BLUES队，把没试过的共鸣补一遍", "c")], "SOUL5"),
        ("六代双兽", "6代GREGAR和FALZAR各有自己的电脑兽。你想先玩哪种？",
         [("GREGAR，先看兽化后的厚重造型", "a"), ("FALZAR，先体验带翅膀的形态", "i")], "BEAST"),
    ]),
    ("当天收尾", "挑一件自己想今天做完的事", [
        ("四代商店和比赛", "4代下一轮比赛快到了，路过秋原町的芯片店。你会进去吗？",
         [("进去，看能不能补一张惦记的芯片", "c"), ("直奔比赛，把今天这轮先打完", "q")], "M4"),
        ("五代方格一眼", "5代解放任务只剩一块拦路格了。轮到队友，你先准备做什么？",
         [("确认这位队友的特殊能力，再动", "navigation_information_review"), ("按已经想好的走法把这轮收掉", "q")], "M5"),
        ("六代整理跨界", "6代刚解锁另一种跨界变化。临下线前，想先看哪部分？",
         [("翻跨界菜单，把图标认一遍", "c"), ("去下一处顺路试一次这个变身", "t")], "CROSS"),
    ]),
    ("剧情印象", "回想角色故事和场景细节", [
        ("四代淘汰对手", "回想4代淘汰赛，洛克人会和一些对手产生共鸣。你最记得什么？",
         [("之前遇见对手时发生的事", "s"), ("共鸣后洛克人长成了对方的样子", "a")], "SOUL4"),
        ("五代岛屿气氛", "回想5代奥兰岛，你印象更深的是哪一处？",
         [("站在岛上看地面的小路", "w"), ("旧矿坑里一下子变暗的画面", "a")], "M5MAP"),
        ("六代水族馆记忆", "回想6代水族馆章节，你更记得什么？",
         [("热斗和企鹅那段剧情", "s"), ("第一次逛展区，看到那里的动物", "w")], "AQUARIUM"),
    ]),
    ("系统反馈", "回忆地图完成、形态或情绪界面", [
        ("四代洛克人的表情", "4代会用心灵之窗显示洛克人的情绪。你更常为什么留意它？",
         [("好奇洛克人这会儿是什么心情", "r"), ("想弄懂画面变化对这一轮有什么影响", "f")], "FACE4"),
        ("五代清到尽头", "回想5代第一场解放任务。哪种变化让你觉得终于过了？",
         [("原来过不去的格子一块块打开", "p"), ("队伍里每个人都轮到，合起来把任务做完", "o")], "M5"),
        ("六代试炼成就", "6代领航员试炼结束后，哪点最让你觉得值得？",
         [("亲手体验了洛克人之外的领航员", "r"), ("菜单多了一种能随时挑选的跨界变化", "g")], "CROSS"),
    ]),
    ("收集印象", "回顾不同作品实际登记的内容", [
        ("四代芯片和灵魂", "4代玩到后面，芯片资料库和灵魂图标，你更爱补哪边？",
         [("补标准芯片，少一个空位都很开心", "c"), ("等新的灵魂，想碰见没遇过的对手", "s")], "ACH"),
        ("五代全队共鸣", "5代能把一支队伍的共鸣逐一试出来。你的乐趣在哪里？",
         [("确认这一队的几种共鸣都用过", "c"), ("用几件喜欢的芯片凑出能发挥队友能力的组合", "b")], "SOUL5"),
        ("六代角色卡", "回想6代的对战卡玩法。你更惦记卡片里的什么？",
         [("见过哪只新小怪，能记到卡上", "c"), ("用现有小怪试几个不同组合", "i")], "PLAY"),
    ]),
    ("离开后还记得", "回顾艺廊、旧周边与保留内容", [
        ("四代芯片道具", "4代继承芯片再走一轮，你觉得最好玩的是哪点？",
         [("终于能带着旧牌碰没见过的对手", "w"), ("看一路留过来的芯片越攒越齐", "c")], "M4"),
        ("五代音乐印象", "想起5代，你会为哪类声音再打开合集音乐？",
         [("队伍走上解放棋盘时的音乐", "t"), ("回到镇上时慢下来的音乐", "h")], "STORE"),
        ("六代改造卡记忆", "6代能在合集菜单选旧改造卡。哪一点值得你留意？",
         [("一张张翻过去，看过去有哪些卡", "c"), ("用一张卡，让洛克人有一点新的变化", "i")], "PATCH"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ROCKEXE2S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ROCKEXE2_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅单机体验和合集菜单；不计旧掌机外设、网络排名、DLC 装扮或合集1的型态设定。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="rockmanexevol2steam", title="ROCKMAN EXE 合集2", game_ids=["steam-1798020"],
    scope="Steam Windows 正式本体的 EXE 4 RED SUN / BLUE MOON、EXE 5 TEAM BLUES / TEAM COLONEL 和 EXE 6 CYBEAST GREGAR / CYBEAST FALZAR；各代都可用替代题。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "采用 Steam 简中所列的作品版本名，机械名称在题面用简中转换。",
        "伙伴测试、解放棋盘、兽化等均为虚构的游戏界面。",
    ],
    modes=[dict(id='default', label="ROCKMAN EXE 合集2 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
