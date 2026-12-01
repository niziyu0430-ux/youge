"""Dedicated scenes for the Windows original Red Alert with Counterstrike and The Aftermath on Steam.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'REDALERTCLASSIC_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "EA 正式 Steam 产品页",
           "https://store.steampowered.com/app/2229840/_/?l=schinese",
           "Red Alert 原版、反击战 16 关和灾后 18 关、同 Windows App 及 EA 简中商店名",
           "不假定地区在线服务"),
    source("MANUAL", "Westwood 原版 Windows 现场手册",
           "https://manualzz.com/doc/62325140/westwood-studios-command-and-conquer--red-alert-manu%C3%A1l",
           "新游戏难度、选盟军/苏联、重看开场、读档、任务选项、声音控制、游戏速度、矿资源和电脑遭遇战",
           "历史服务和现实军事内容不入题"),
    source("ENC", "Westwood 原版现场手册中的早期盟军章节",
           "https://gamepedia.cursecdn.com/cnc_gamepedia_en/7/7b/Red_Alert_1_Manual.pdf#page=81",
           "第一段盟军的坦娅和爱因斯坦剧情，雪地早期关和游戏界面",
           "只用角色及关卡视觉，手册其他内容不纳入"),
    source("CS", "Westwood《反击战》已发内容引述及套装档案",
           "https://cnc-comm.com/red-alert/counterstrike",
           "初代反击战有独立任务关目，原版另有隐藏巨蚁篇。可见性与 PC 原版由旧目录相互确认",
           "不询问获得隐藏内容的步骤", "firsthand"),
    source("AM", "Westwood 1997 目录中的《灾后》说明",
           "https://www.mocagh.org/miscgame/westwood-catalog-alt.pdf#page=12",
           "Westwood 本身发布的第二资料片与 18 个独立任务，原版内容区别主机新增过场",
           "只用当年 PC 发售通常内容"),
    source("AMMEM", "PC 原版灾后关目与任务画面",
           "https://gamerwalkthroughs.com/aftermath/",
           "Time Flies 与 Testing Grounds 是确切灾后任务名，分属可选分组",
           "只用同版实录附带的任务列表", "firsthand"),
    source("MUSIC", "Frank Klepacki 原版作曲作品页",
           "https://www.frankklepacki.com/ost/vg/cnc-ra1",
           "1996 年原版 Red Alert 音乐和 Hell March 原版曲目",
           "区别续作、重制录音"),
    source("CAST", "玩家实录的原版红警真人片段",
           "https://www.youtube.com/watch?v=KQ1c_xL_OlY",
           "0:52 爱因斯坦、8:15 坦娅的原版真人画面，时间线开场见玩家第一手录制",
           "只核对原作剧情与角色出场", "firsthand"),
    source("WATER", "临水地形",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229840/ss_f044365b6df49fa6623f91810edbd4e753e808fb.1920x1080.jpg?t=1779987212",
           "蓝色海湾、水边、红色屋顶和受像素表现限制的反差",
           "Steam 同 App 经典版官方截图，只问画面呈现的像素地形、配色和界面"),
    source("GREEN", "常温地图配色",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229840/ss_284a5738ffae1c1ae6bec4ae4fc44cbdbfb624af.1920x1080.jpg?t=1779987212",
           "像素林地、土路、红蓝建筑和颜色轮廓",
           "Steam 同 App 经典版官方截图，只问画面呈现的像素地形、配色和界面"),
    source("ORE", "红警矿石与彩色宝石实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229840/ss_8b1e1969d33fcbd252586338f66faff6eb717811.1920x1080.jpg?t=1779987212",
           "深绿地、黄色矿区、彩色宝石点、山壁和不同屋顶颜色",
           "Steam 同 App 经典版官方截图，只问画面呈现的像素地形、配色和界面"),
    source("SNOW", "红警雪地实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2229840/ss_9c3694983e2718c3cfb2ddaec32e8caa27f70876.1920x1080.jpg?t=1779987212",
           "白雪、灰道、松树、红蓝模型",
           "Steam 同 App 经典版官方截图，只问画面呈现的像素地形、配色和界面"),
]


GROUPS = [
    ("重新看初代故事", "在不同视角与起步节奏之间行动", [
        ("新档选哪边", "新开初代战役，刚到盟军和苏联的选择页。你点哪边？",
         [("去盟军故事，想接着看爱因斯坦那条线", "s"), ("进苏联战役，体验另一边的开头", "r")], "MANUAL"),
        ("难度只有开场能定", "开始新战役会先问难度。你这回选哪种感觉？",
         [("按平常难度，先把故事接起来", "s"), ("开高一点，想花时间练这一作", "t")], "MANUAL"),
        ("上次只玩初代正传", "你已走过一边的故事，另一边和两张资料片都能开始。你怎么选？",
         [("补另一个阵营的故事", "s"), ("挑一条资料片任务试试", "w")], "BASE"),
    ]),
    ("反击战和灾后入口", "已有资料片体验时选择单关或正传", [
        ("顺序不要求全打", "《反击战》任务可以挑着玩。今天只想开一项，你怎么挑？",
         [("挑名字让我想知道发生什么的", "s"), ("回以前失败过的一项再试", "t")], "CS"),
        ("灾后不是同一个关目", "已打开《灾后》列表，Time Flies 和 Testing Grounds 都在。你会？",
         [("先看 Time Flies 的任务故事", "s"), ("先试另一边的 Testing Grounds", "w")], "AMMEM"),
        ("只想打一小段", "正传已经存了一档，资料片也能单独选。你有一点时间会？",
         [("读出原来的档，接起来", "q"), ("新开一条资料片的独立任务", "i")], "BASE"),
    ]),
    ("盟军开头的剧情", "让早期任务人物或字幕成为实际目标", [
        ("第一个雪地故事", "盟军开头让你找爱因斯坦。刚进入雪地图，你先看哪里？",
         [("先认认雪地上的地形和建筑", "r"), ("先去菜单把关卡目标读清", "navigation_information_review")], "ENC"),
        ("坦娅第一次出现在故事里", "看到了坦娅，你接着想把注意力放在哪边？",
         [("看她怎么跟故事里其他人相处", "s"), ("进操作画面，看看这段能怎么玩", "q")], "CAST"),
        ("真人片段没有看全", "主菜单能重看开场，你上次没把时空故事看明白。你会？",
         [("放一遍开场，把来龙去脉看清", "s"), ("直接开盟军第一关，在游戏里慢慢拼起来", "p")], "MANUAL"),
    ]),
    ("选一局遭遇战", "在单人对电脑的原有模式中作选择", [
        ("一直玩故事没开过遭遇战", "菜单上还能开一局对电脑的 Skirmish。你怎么安排下一局？",
         [("开个电脑局，用自己喜欢的地图", "i"), ("留在原版战役，接着听故事", "s")], "MANUAL"),
        ("想换对手的数量", "以前玩过对电脑局，现在你想改一项再开。你会怎么设？",
         [("换一个电脑对手数量", "t"), ("先把地图换成没玩过的", "w")], "MANUAL"),
        ("雪地和绿地怎么选", "自己选电脑局的图，过去玩过雪地，也有没试过的绿地图。你先去哪？",
         [("沿用会认路的雪地图", "t"), ("开绿地，想看看新地方", "w")], "MANUAL"),
    ]),
    ("矿与宝石的色块", "关注红警特有游戏资源和面板", [
        ("地图上两种亮点", "同一张绿地图上有金黄矿点和彩色宝石。你初见先观察哪样？",
         [("看得更清楚的彩色堆", "a"), ("先追踪资源栏这些东西带来什么变化", "f")], "ORE"),
        ("矿石送回去", "一批矿刚回到画面里的精炼厂，你下一个动作是什么？",
         [("看 Credits 到账多少", "management_status_review"), ("继续在地图上看看矿区还剩多大", "w")], "MANUAL"),
        ("开电脑局前看资源", "对电脑开局前能设置起始 Credits。你觉得怎样开好？",
         [("改成手头宽松些，想试更多事", "i"), ("保留熟悉的数，从老节奏开始", "t")], "MANUAL"),
    ]),
    ("地形的颜色看法", "在像素地图和小图信息之间主动选择", [
        ("水边那张图", "画面一边是海湾，另一边是带红屋顶的陆地。你先去看哪块？",
         [("扫一下海湾对岸还有什么地形", "w"), ("看红屋顶这侧能分出哪些建筑", "y")], "WATER"),
        ("白底城路", "雪地画面里道路和松林之间颜色很浅。你想怎么认？",
         [("以路的转弯做自己记得住的标记", "navigation_information_review"), ("停下来看松林和雪的边界", "a")], "SNOW"),
        ("森林和建筑的配色", "一关开始后，蓝色屋顶旁边是长山壁。你会先观察哪里？",
         [("顺着山壁看已出现的像素地形", "w"), ("先把几个醒目屋顶认成地标", "navigation_information_review")], "GREEN"),
    ]),
    ("回到原版控制页", "在实际菜单之间取舍", [
        ("开局想慢下来", "爱因斯坦那关已经开始，你一进图觉得节奏太快。会怎么办？",
         [("先用控制页把游戏速度放慢", "pace_flexible"), ("按原来的速度走一小段再定", "t")], "MANUAL"),
        ("一局中声音太多", "配乐、游戏提示都在响，打开声音菜单准备调一点。你先动哪里？",
         [("降一点音效，把配乐听清", "a"), ("减一点音乐，优先听游戏提醒", "management_status_review")], "MANUAL"),
        ("中途要停", "正在玩反击战的一关，得离开一阵。你会怎么收？",
         [("用存任务留这一段", "game_recording"), ("退到列表，下次从这关开头再来", "t")], "MANUAL"),
    ]),
    ("少见场景怎么跟进", "从实际答到的隐藏章或本体入口作选择", [
        ("进入巨蚁任务时", "以前玩到过《反击战》的巨蚁篇。又打开其中一关，你先留意什么？",
         [("先确认开头说巨蚁是怎么回事", "s"), ("进地图，辨认它跟常规图哪里不同", "w")], "CS"),
        ("地图开始听到旧配乐", "刚进红警地图，熟悉的配乐响起。你接着会怎么做？",
         [("让这首放着，接着玩这张图", "a"), ("开声音设置，从列表试另一首", "i")], "MANUAL"),
        ("另一个未读的存档", "读档页里还留着一份不同阵营的战役。你现在更想去哪边？",
         [("接着上次的阵营，把这一段往下走", "q"), ("读另一边的旧档，换个角度看看", "s")], "MANUAL"),
    ]),
    ("旧版人物怎么留在脑里", "回想真实角色、演员和架空故事", [
        ("爱因斯坦的开头", "想起初代开场，哪样最让你记得爱因斯坦？",
         [("带着整个故事改变了走向", "s"), ("他坐在那里出现的真人录像", "a")], "CAST"),
        ("坦娅和她的任务", "回想盟军雪地见到坦娅，你最记得什么？",
         [("她在初代故事里敢做决定的样子", "r"), ("我第一次把爱因斯坦那关做完", "t")], "ENC"),
        ("换个阵营之后", "两边都玩过时，你有哪一类记忆更深？",
         [("一件事换另一个人讲感觉就变了", "s"), ("红蓝颜色和各自画面能一眼分清", "a")], "BASE"),
    ]),
    ("两张资料片还想看什么", "回顾独立任务体验和原创场景", [
        ("反击战每关各自成篇", "回想《反击战》的关目，哪点让你愿意回来？",
         [("想补几条一直没点过的单关", "c"), ("想再试一次没上手的那一关", "t")], "CS"),
        ("灾后给的许多新关", "想起《灾后》增加的选项，是什么让你愿意多开一个？",
         [("看本来熟悉的阵营会遇到什么新故事", "s"), ("想看看新关的地图长什么样", "w")], "AM"),
        ("第一次进普通战役", "如果只玩过正传，哪个片段足以让你记住这款？",
         [("一开头就给我一边自己的故事", "r"), ("一张张地图从雪地换成别的地方", "w")], "BASE"),
    ]),
    ("声音和像素场景", "回忆作品自己的视觉或原版音色", [
        ("听到 Hell March", "一想起初代的 Hell March，你脑里先回来哪样？",
         [("配乐自己的节拍", "a"), ("某张一直想再玩一次的老地图", "w")], "MUSIC"),
        ("松林旁雪路的反差", "回想白雪里的松树和红色像素，你记得哪种细节？",
         [("白底里一下跳出来的颜色", "a"), ("自己在地图上认出转弯那一刻", "navigation_information_review")], "SNOW"),
        ("旧视频怎样进到游戏", "真人画面切进老版像素地图，这个变化最打动你的地方是？",
         [("像看一段架空故事突然变得能玩", "r"), ("两个画面用完全不同的方式交代气氛", "a")], "CAST"),
    ]),
    ("再开一遍的原因", "回顾清楚想再体验的内容", [
        ("回去选起始配置", "玩过对电脑开局后，哪点会让你再选一次？",
         [("想把自己常用的那套玩得更顺", "t"), ("改变几项开场设置，看看感觉差多少", "i")], "MANUAL"),
        ("再看海湾颜色", "想起海湾边那张老图，你又想回去看什么？",
         [("暖色屋顶和冷蓝水面的对比", "a"), ("我还没有去看的海湾另一边", "w")], "WATER"),
        ("第一次看到巨蚁的区别", "如果确实玩过巨蚁任务，哪件事会让你再开其中一关？",
         [("找回忽然不像普通红警的感觉", "i"), ("想看看后面的关还怎样接故事", "s")], "CS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'REDALERTCLASSICS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'REDALERTCLASSIC_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="可答当年原生 PC 或对应 Steam 经典版体验。常规剧情、电脑遭遇战、音乐与原版菜单作基础情境，两资料片按已玩内容换题。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="redalertclassicsteam", title="命令与征服：红色警戒，反击战及灾后", game_ids=["steam-2229840"],
    scope="Steam App 2229840，EA 于 2024-03-07 重发行的红色警戒初代 PC 原版、Counterstrike 和 The Aftermath。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "商品标题使用反击战和灾后。EA 同页说明亦写作《反戈一击》和《劫后余生》。题干选用商品名中的简称。",
        "Steam 有正式简中商品标题，老版游戏自身不支持简中界面。避免重制版特有界面、主机独有影片和社区补丁。",
    ],
    modes=[dict(id='default', label="命令与征服：红色警戒，反击战及灾后 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
