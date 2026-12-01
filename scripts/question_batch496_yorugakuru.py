"""邪夜将至 Steam 重制本体专属题."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'YORUGA_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PC", "Steam《邪夜将至》Steam Windows 单人重制版",
           "https://store.steampowered.com/app/2901150/?l=schinese",
           "真月、津名、羽村亮、火仓泉、樱水台学园、天文部与光狩，裂隙多层结构、日常、队友、分支、多个结局和音乐。",
           "以发行在 Steam 的简中本体为限。"),
    source("REL", "Alicesoft Steam 版发行通知",
           "https://www.alicesoft.com/information/2025/entry003705.html",
           "Alicesoft 公告重制作品在 Steam 公开并与 Kagura Games 的 Steam 本体接轨。",
           "不使用说明牵涉的第三方补丁。"),
    source("SYS", "Alicesoft 重制版系统说明",
           "https://www.alicesoft.com/yorugakurur/#system",
           "周一分配时间、工作日自动练习、周六选天文部伙伴、周日进裂隙、月片、要素石、剩余时间及本拠地的物品界面。",
           "系统在 Steam 简中公告有对应概述；游戏内物品和软数值，不谈实物或现实行为。"),
    source("OPT", "Alicesoft 重制选项与现代模式官方详解",
           "https://www.alicesoft.com/information/2024/entry003390.html",
           "可改变文字速度、重制选项中的月片等翻倍/隐藏物显示，现代模式有教程，模式在一局开头定下。",
           "经典与现代都是正式重制本体；不套用 2001 原版的限定。"),
    source("CHAR", "Alicesoft 重制版人物与故事说明",
           "https://www.alicesoft.com/yorugakurur/#character",
           "羽村亮名字可改，火仓泉是天文部长，七荻镜花、三轮坂真言美与同伴有对应故事，真月与冻夜的虚构背景。",
           "只引用普通任务、社团与视觉小说中性的情节。"),
    source("GREEN", "官方简中画面：镜花在草地上的对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2901150/936ca6de6b19fd883965953b97a2fb2caa32bae0/ss_936ca6de6b19fd883965953b97a2fb2caa32bae0.1920x1080.jpg?t=1754984274",
           "明亮的草地、镜花的普通对白框、重制版蓝色字幕边框。",
           "Steam Windows 重制本体简中普通情节画面；只采用地点、对话框与视觉表现。"),
    source("BLUE", "官方简中画面：真言美与蓝色陈设",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2901150/fd39f781c98a085ad76904efde6d74563b2ce2f0/ss_fd39f781c98a085ad76904efde6d74563b2ce2f0.1920x1080.jpg?t=1754984274",
           "三轮坂真言美的普通场景、蓝色背景和对白框。",
           "Steam Windows 重制本体简中普通情节画面；只采用地点、对话框与视觉表现。"),
    source("PARK", "官方简中画面：动物园门牌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2901150/862e3ef83cccc03171a7cac02ebc79b0fe3748c6/ss_862e3ef83cccc03171a7cac02ebc79b0fe3748c6.1920x1080.jpg?t=1754984274",
           "几位天文部成员、绿色树木、英文 Animal 开头的场所门牌和正常对话。",
           "Steam Windows 重制本体简中普通情节画面；只采用地点、对话框与视觉表现。"),
]


GROUPS = [
    ("津名的夜晚", "从真月、天文部与城市出发读本作的奇幻线", [
        ("蓝月出现", "开场看到真月罩住津名，你先想弄清什么？",
         [("这轮月亮为什么出来", "s"), ("在它下面生活是什么感觉", "r")], "PC CHAR"),
        ("泉的邀请", "火仓泉邀亮去天文部，你更想跟哪条线？",
         [("看这位部长为什么选亮", "r"), ("看天文部原来都在做什么", "s")], "PC"),
        ("名字改不改", "开局能给羽村亮改名，你怎么选？",
         [("保留羽村亮，跟着他的故事", "s"), ("换个自己喜欢的名字入戏", "r")], "CHAR"),
    ]),
    ("周一的表", "在已有时间和角色培养界面里做清楚的取舍", [
        ("准备下周", "周一要分这周训练时间，你想怎么排？",
         [("就集中把一项养起来", "g"), ("几项都试一点看变化", "i")], "SYS"),
        ("上周的数值", "看到昨天练过的能力，你会？",
         [("顺着刚涨的那项多练一周", "g"), ("换到上周没怎么排的那项", "i")], "SYS"),
        ("自动走完工作日", "平日训练排好后会自动走，你会？",
         [("开始前读清本周安排", "navigation_information_review"), ("先跑一周看看结果", "feedback_engine")], "SYS"),
    ]),
    ("周六跟谁", "不同角色教学及视觉小说可感知的关系", [
        ("周六只有一个", "周六能约一个社团伙伴特训，你怎么选？",
         [("选能补目前想练属性的人", "b"), ("选最想听他说话的那位", "r")], "SYS"),
        ("常约还是新人", "本周六又能选特训搭档，你选？",
         [("约常选的人，看关系后续", "s"), ("约还没选过的那位", "i")], "SYS PC"),
        ("镜花和同伴", "约过镜花后，下一次周六你想？",
         [("还找镜花，想知道她接着说什么", "s"), ("换另一位也看看社团日常", "r")], "CHAR SYS"),
    ]),
    ("星期日的裂隙", "有时间限制的虚构地图，不涉及现实危险操作", [
        ("刚进裂隙", "周日头回进裂隙，你先留意哪儿？",
         [("看看有几个方向没去过", "w"), ("先看剩余时间显示", "navigation_information_review")], "SYS PC"),
        ("一点时间还在", "裂隙剩的时间只够再看一处。",
         [("去看个没查过的角落", "w"), ("把附近发现的物件看清楚", "c")], "SYS"),
        ("隐藏物开关", "你进裂隙前能改隐藏物显示，你会？",
         [("保留隐藏，自己慢慢认", "p"), ("直接显示，想更顺地逛图", "w")], "OPT SYS"),
    ]),
    ("月片和本部", "在收集、出发、制作的虚构菜单间取舍", [
        ("领到月片", "从裂隙拿到月片回本部，你打算？",
         [("看看游戏内物品页能做什么", "b"), ("先留着，等碰到更想做的", "c")], "SYS"),
        ("基地出门前", "本部的物品和队伍页都能开，你先看？",
         [("先把这次同行人选好", "y"), ("看看有没刚带回来的游戏道具", "c")], "SYS"),
        ("要素石入手", "裂隙里见到一颗要素石，你接下来？",
         [("回本部看它在界面上有何效果", "p"), ("继续逛这层，看看还有什么", "w")], "SYS"),
    ]),
    ("两种模式", "现代、经典和可调设置是不同真实取舍", [
        ("第一次选模式", "重制版开新档，准备开哪一档？",
         [("用现代模式，想边玩边看教程", "t"), ("用经典模式，自己慢慢摸明白", "p")], "OPT PC"),
        ("是否要两倍", "看到月片等资源翻倍开关，你想？",
         [("打开，想快点试到更多菜单内容", "i"), ("保留原速，享受一项项攒", "g")], "OPT"),
        ("犹豫一段对白", "读社团对白时发现文字速度能调。",
         [("慢点，想把每句看完整", "s"), ("快些，想早一点自己选下一步", "pace_flexible")], "OPT PC"),
    ]),
    ("普通日常看什么", "真实场景画出美术、对白、人物注意差异", [
        ("草地上镜花", "镜花在草地上开口，你先留意？",
         [("她这句对白什么语气", "r"), ("室外草地画成什么样", "a")], "GREEN"),
        ("真言美转过头", "真言美那段蓝色背景的对白，你会？",
         [("让这页多停一会儿，看光色", "a"), ("接着听她说下一句", "s")], "BLUE"),
        ("动物园牌子", "同伴出现在动物园门牌前，你先看？",
         [("看看几个人怎么聊", "r"), ("认一认门边的景色和牌子", "w")], "PARK"),
    ]),
    ("手头一段何时停", "决定易触达的存档、对白和队伍安排", [
        ("这句刚说完", "泉交代了光狩，你下一步想做什么？",
         [("先把刚讲的来龙去脉理一下", "s"), ("接着看亮进了天文部会怎样", "r")], "PC CHAR"),
        ("要关一会儿", "正停在社团一句对白上，能随时存档。",
         [("就留在这句话，存了下次接", "game_recording"), ("把这一小段读完再存", "q")], "OPT SYS"),
        ("本部有空位", "周日选裂隙队员，还有一个位置。",
         [("带之前很少同行的角色", "i"), ("带自己最熟悉的同伴", "t")], "SYS"),
    ]),
    ("回想真月和夜色", "用读过的叙事与音乐场景形成清晰偏好", [
        ("津名的一幕", "回想津名上空的蓝月，你先想到什么？",
         [("蓝光落在熟悉的城市上", "a"), ("奇怪的夜晚怎样改变亮的日常", "s")], "PC CHAR"),
        ("那句邀请留在脑海", "回想火仓泉请亮帮忙，你更记得？",
         [("她是怎么和亮开口的", "r"), ("这句话开启的天文部故事", "s")], "PC CHAR"),
        ("夜色和音乐", "回想有真月的那幕，你还记得哪样？",
         [("夜空的颜色", "a"), ("场景里让人沉进去的配乐", "h")], "PC CHAR"),
    ]),
    ("回想周安排", "用亲自经历的安排或成长理解动机", [
        ("一周排过的表", "想起你认真排的一周，最满意哪刻？",
         [("终于把想养的属性提起来", "g"), ("分出时间试了另一项", "i")], "SYS"),
        ("某个周六回忆", "回想一次周六特训，哪件事留得最久？",
         [("喜欢的角色有了新对白", "s"), ("看到自己想练的数值变了", "feedback_engine")], "SYS"),
        ("日常和周日切换", "回顾社团的一周，你喜欢哪一段？",
         [("等着周六见这次选的同伴", "r"), ("每到周日就有新的裂隙要看", "w")], "SYS PC"),
    ]),
    ("回想裂隙和菜单", "各取游戏里带来满意感的不同反馈", [
        ("第一次在裂隙停留", "回想最早在裂隙摸索时，你先记住什么？",
         [("第一次找到藏着的宝箱", "c"), ("第一次把附近几处认清", "w")], "SYS"),
        ("剩余几格时间", "回想裂隙时间快用完的那次，你记得？",
         [("自己决定停在哪儿的一刻", "pace_flexible"), ("最后看到一个没见过的角落", "w")], "SYS"),
        ("第一个游戏道具做出来", "想起本部做过的第一个物品，什么有趣？",
         [("原先攒的月片有了实际用途", "g"), ("试出了个以前没配过的东西", "b")], "SYS"),
    ]),
    ("回想读过的路", "以对话、现代和分支做独立经历", [
        ("动物园那些人", "回想动物园门前那几个人，你记得哪样？",
         [("熟人聚起来说话的样子", "r"), ("和津名夜色差很远的日景", "a")], "PARK PC"),
        ("开过一次现代模式", "回想现代模式开档那回，你喜欢哪段？",
         [("教程先把玩法理清楚了", "t"), ("早早能进裂隙看几层", "w")], "OPT PC"),
        ("走完一条结局", "看完一条结局后，哪样让你愿意重开？",
         [("想看看别人那条故事", "s"), ("想从周计划起就换个配法", "b")], "PC SYS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'YORUGAS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'YORUGA_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只描述玩家在重制版里经历的叙事、探索与菜单偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="yorugakururemastersteam", title="邪夜将至", game_ids=["steam-2901150"],
    scope="2025-05-30 公开的 Steam Windows 单人重制本体；津名市的虚构奇幻线、周计划、裂隙和界面",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简中采用 Steam 正名《邪夜将至》，英文 Yoru ga Kuru! -Square of the Moon- Remastered，日文 夜が来る！-Square of the MOON- Remastered。",
        "Steam 日期为 2025-05-30，Alicesoft 2025-05-31 官网发帖；排除 2001 原作、2024 日版单独发行和附加内容。经典及现代是同一重制本体内两个模式。",
        "仅普通校园日常、津名奇幻剧情、虚构迷宫和 UI；不采用成人剧情、非 Steam 补丁或现实武器。",
    ],
    modes=[dict(id='default', label="邪夜将至 · Steam Windows 重制版", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
