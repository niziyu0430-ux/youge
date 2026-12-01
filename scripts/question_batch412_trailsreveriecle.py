"""《英雄传说 创之轨迹》云豹 Steam Windows 正式本体独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TRAILSCLE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 官方云豹 Windows 商店页",
           "https://store.steampowered.com/app/1562940/?l=schinese",
           "云豹原生 Windows 1562940、简体商店名与繁中界面和字幕，单人，Steam标2021-08-25，亚洲官方2021-08-26。",
           "题包只属该App，非1668540英语发行。"),
    source("CLE", "云豹娱乐 PC 正式官网",
           "https://www.cloudedleopardent.com/game/hajimari/nspc/zh/",
           "Steam 原生 PC 发售载有交错故事、梦幻回廊、幻想丘陵、紧急突袭等，且支持免费更新梦幻的彼方。",
           "不使用页面中的任天堂存档继承说明或购入特典。"),
    source("CROSS", "云豹官方 · 交错故事",
           "https://www.cloudedleopardent.com/game/hajimari/zh/system/",
           "章内可在黎恩、罗伊德与《C》三条已开放线切换，同一地点的不同时间和视角可互补剧情。",
           "尊重路线有剧情推进障碍，条件为可切换。"),
    source("LLOYD", "云豹官方 · 再独立之日",
           "https://www.cloudedleopardent.com/game/hajimari/zh/story/crossbell.html",
           "克洛斯贝尔再独立背景，罗伊德、艾莉和特务支援课。",
           "以主线人物和城市氛围为题。"),
    source("REAN", "云豹官方 · 失去的象征",
           "https://www.cloudedleopardent.com/game/hajimari/zh/story/erebonia.html",
           "黎恩在巨硕黄昏后与伙伴追查新事件，继续以教师身份活动。",
           "不用敌对行动指引和不确定情节分支。"),
    source("C", "云豹官方 · 悲惨的罪人",
           "https://www.cloudedleopardent.com/game/hajimari/zh/story/sinners.html",
           "拉碧丝、《C》、斯温、娜狄雅是本作主线相遇和同行的角色。",
           "承认主线剧情固定，问阅读和顺序偏好。"),
    source("RIFT", "云豹官方 · 真梦幻回廊",
           "https://www.cloudedleopardent.com/game/hajimari/zh/system/",
           "章节推进后可往返随机迷宫，三线人物合流可跨路线编队，封印石开启小剧场、小游戏、稀有物和角色。",
           "初入有本体活动，特定石头和层数明示条件。"),
    source("RAID", "云豹官方 · 幻想丘陵与紧急突袭",
           "https://www.cloudedleopardent.com/game/hajimari/nspc/zh/",
           "丘陵入口是迷宫中的门；虚无枷锁可触发随机待命成员参加的紧急突袭，开始前可换装备和导力器。",
           "只问是否进入或游戏内整备。"),
    source("CORE", "云豹官方 · 幻梦碎片与英勇狂怒",
           "https://www.cloudedleopardent.com/game/hajimari/zh/system/",
           "碎片可开支援栏位、勇气点数 BP 与突击量表 AG 上限，反映到主线。五人以上队伍可用英勇攻击、治愈或魔法。",
           "按游戏 UI 和可用选项描写。"),
    source("EPISODE", "云豹官方 · 追忆篇章一览",
           "https://www.cloudedleopardent.com/game/hajimari/zh/system/episode.html",
           "艾玛发现手记的篇章《魔女们的追忆》、托娃参加同学会的《我所选择的路》、弗雷迪婚宴食物的《究极的野味》。",
           "以相应篇章已开放或看过为前提。"),
    source("UPDATE", "云豹官方 · 现版收录的免费更新",
           "https://www.cloudedleopardent.com/game/hajimari/zh/products/update.html",
           "梦幻的彼方增加深层、第Ⅱ分校研修祭与布莱特家假日、炎之VM道场、波姆碰耐久模式及轨迹问答狂热；PC官网确认收录。",
           "所有深层与追加模式有前中段情境可换。"),
    source("MINI", "云豹官方 · 轨迹问答与魔法少女",
           "https://www.cloudedleopardent.com/game/hajimari/zh/system/",
           "小游戏列表包含贝莉尔主持的轨迹问答、魔法少女亚莉莎RS与提尔锋计划。",
           "只聊选择或回顾，全为虚构游戏节目。"),
    source("NOTES", "轨迹系列 Cafe 云豹 PC 对照实玩 · 笔记",
           "https://trails-game.com/walkthrough/hajimari-notes/",
           "第一章罗伊德线钓公师团有钓鱼笔记，第一章克洛斯贝尔西侧大道商店有独立特集，人物对话刷新笔记，并有料理、卡牌。",
           "不需钓具付费或轮次完成度。", "firsthand"),
    source("PLAY", "轨迹系列 Cafe 云豹 PC 对照实玩 · 路线与回廊",
           "https://trails-game.com/walkthrough/hajimari-walkthrough/",
           "共通本体章节与新发现：第二章含黎恩的帝都博物馆，创始圆亭有追忆石盘、游戏方石；蓝石开剧情、红石开小游戏、金石开队员；VM在第一层后解锁。",
           "目录有另版资料，题面只用云豹已实装共通内容。", "firsthand"),
    source("ACH", "Steam 1562940 成就 · 主线和导力器",
           "https://steamcommunity.com/stats/1562940/achievements",
           "确认各路线章节、勇气指令、可配结晶回路与各元素失落魔法收集。",
           "用现代 PC 发行下原生功能作为交叉核实。"),
]


GROUPS = [
    ("三条故事从哪边看", "观察玩家怎样在已开的视角间安排顺序", [
        ("交错故事第一次出现", "三条线都能选了，你会从哪条继续？",
         [("先跟罗伊德，看克洛斯贝尔重独立", "s"), ("先选《C》，弄清这群人是谁", "p")], "CLE CROSS LLOYD C"),
        ("同一章进行到一半", "正在看黎恩线，罗伊德线也已开放。你怎么安排？",
         [("先把黎恩这段看完整", "r"), ("切去罗伊德，看看同一段时间发生了什么", "s")], "CROSS REAN LLOYD"),
        ("工坊里的拉碧丝", "《C》线刚讲到拉碧丝的身世，另一线也能继续。你先看哪？",
         [("留在《C》线，追她的故事", "r"), ("换条线，看看有没有能对上的线索", "p")], "C CROSS PLAY"),
    ]),
    ("城市里的空档", "看玩家会把即时空档留给城里的人还是主线", [
        ("独立特集在书店", "罗伊德走到西侧大道，商店有独立特集。你先做什么？",
         [("进去买份时报，看看怎么写独立", "c"), ("继续去下一处任务点", "q")], "NOTES LLOYD"),
        ("帝都博物馆", "黎恩在帝都时，手头还有博物馆支线。先做哪个？",
         [("先去博物馆看看支线", "w"), ("留点时间把现在的主线推进", "q")], "REAN NOTES PLAY"),
        ("钓公师团开了钓点", "罗伊德拿到钓竿后，碰见能钓鱼的地方。你会停吗？",
         [("先试一杆，看看能补什么鱼", "c"), ("留到下回，先去见要找的那个人", "q")], "NOTES LLOYD"),
    ]),
    ("梦幻回廊先做什么", "探索、留主线进展或优先熟悉队员", [
        ("回廊刚连上", "第一次能进梦幻回廊，你想先做什么？",
         [("先把刚开的路探一段", "w"), ("先看圆亭都有哪些人到了", "o")], "RIFT PLAY"),
        ("丘陵的门", "回廊里开了一扇通向幻想丘陵的门，你接着做什么？",
         [("进门看看丘陵是什么样", "w"), ("继续走原来这一层", "pace_flexible")], "RAID"),
        ("到了能回去的点", "正在梦幻回廊里，还有主线没看。你先做什么？",
         [("接着探索手头这一层", "w"), ("回现实世界继续故事", "s")], "RIFT CROSS"),
    ]),
    ("回廊与主线的队伍", "看新阵容、熟悉角色和属性搭配的取舍", [
        ("三条线的人同队", "回廊里能跨线选人，你会怎么组第一队？",
         [("挑几个平常见不到一起的角色", "i"), ("先用自己玩得顺的那几个人", "t")], "RIFT"),
        ("导力器添新回路", "主线整备时换到一个新回路，你想给谁？",
         [("交给最熟的队员，补上他现有的搭配", "b"), ("给还没练熟的队员，看看能怎么玩", "i")], "ACH PLAY"),
        ("虚无枷锁的宝箱", "回廊里宝箱旁有虚无枷锁，你会停下来吗？",
         [("试紧急突袭，接手待命队伍", "t"), ("走开去看本层余下的路", "w")], "RAID RIFT"),
    ]),
    ("看资源和整备", "测按习惯养角色与扩大系统的偏好", [
        ("核石的升级", "回廊碎片够用，勇气点数和支援栏都能扩。你先选哪个？",
         [("先加勇气点数上限", "b"), ("先加支援栏，多带一名伙伴", "y")], "CORE"),
        ("角色的旧回路", "黎恩换装时，手上有两块能装的回路。你先看什么？",
         [("先看结晶回路会给出哪些魔法", "b"), ("看现在的能力面板最缺哪项", "management_status_review")], "ACH PLAY"),
        ("量表已经够用", "队里人够，英勇狂怒的量表也够。你倾向怎么用？",
         [("用英勇治愈帮全队缓一缓", "y"), ("把量表留给更想用的英勇魔法", "t")], "CORE CLE"),
    ]),
    ("圆亭活动与短休", "问玩家日常优先剧情、轻松活动或小挑战", [
        ("一蓝一红", "圆亭台座可用，你手里一蓝一红两颗封印石。先用哪颗？",
         [("开蓝石，看看带来哪个故事", "s"), ("开红石，玩一轮新小游戏", "i")], "RIFT PLAY"),
        ("卡牌还是下一层", "圆亭已开 VM，回廊的新一层也能进了。你先做什么？",
         [("去找艾莉打一局 VM", "t"), ("进下一层看看迷宫怎么变了", "w")], "PLAY RIFT"),
        ("主线空档里", "克洛斯贝尔这段能自由走动，你想拿空档做什么？",
         [("去能钓到新鱼的地方试一杆", "h"), ("回街上跟支援课熟人聊聊", "o")], "NOTES LLOYD"),
    ]),
    ("记什么样的进度", "看玩家自己设目标、记笔记或直接走主线", [
        ("深层入口一开", "梦幻的彼方深层已开启，你想先做哪件？",
         [("进深层，继续看看异常从哪来", "s"), ("先把三线队员重新编好再下", "b")], "UPDATE RIFT"),
        ("主线的人物笔记", "在独立仪式前后聊了不少人，菜单也更新了。你先去哪？",
         [("翻人物笔记看看谁有新条目", "game_recording"), ("先往下个剧情地点走", "q")], "NOTES LLOYD CROSS"),
        ("报道的收集", "黎恩到了帝都，有份《帝国时报》号外。你接下来做什么？",
         [("顺路买来，看看报道写了什么", "c"), ("先跟着第Ⅶ班继续跑剧情", "q")], "NOTES REAN"),
    ]),
    ("自己喜欢的玩法节奏", "问玩家先玩一项活动或更愿意按熟悉方式推进", [
        ("再试一下问答", "已经玩过贝莉尔的问答，下次想怎么选？",
         [("选上回玩过的难度，再试一轮", "t"), ("有狂热难度就试一次", "k")], "MINI UPDATE"),
        ("刚开始打第一个回合", "罗伊德线第一次排队伍，你会怎么安排？",
         [("先看两个人的战术连结怎么配", "b"), ("熟悉原来的出场队，再慢慢换", "t")], "CORE ACH LLOYD"),
        ("小游戏和主线", "解锁魔法少女亚莉莎后，主线也还在等。你先做什么？",
         [("先试试这个跟主线风格不一样的小游戏", "i"), ("先接着看现在这一章", "s")], "MINI PLAY CROSS"),
    ]),
    ("三条线像三双眼睛", "回看玩家最喜欢的叙事体验", [
        ("第一次切线", "想起第一次在三条线之间切换，你最喜欢什么？",
         [("同个时段在别人眼里变了样", "s"), ("和新主角及新队友见面", "r")], "CROSS C"),
        ("重回克洛斯贝尔", "罗伊德那条线上，什么特别容易记住？",
         [("支援课的人重新站到一起", "o"), ("走过熟悉的街，看城里准备重新独立", "w")], "LLOYD CROSS"),
        ("黎恩与第Ⅶ班", "回想黎恩和第Ⅶ班同框时，你更想看什么？",
         [("他们偶尔聊起以前的事", "r"), ("现在又要一起做什么", "s")], "REAN CROSS"),
    ]),
    ("回廊和另一种世界", "看玩家是否记住偶然搭档、地图或反差", [
        ("第一次进圆亭", "初进梦幻回廊的圆亭，什么最吸引你？",
         [("平时分开的角色在这儿碰面", "o"), ("马上想去看看第一层通向哪里", "w")], "RIFT PLAY"),
        ("跨线角色的组合", "做过一次跨线编队后，最喜欢它的哪里？",
         [("能把两位喜欢的角色放同一队", "r"), ("能把三条线的队员重新搭配出新用法", "b")], "RIFT"),
        ("走进幻想丘陵", "如果进过幻想丘陵，你更记得什么？",
         [("走出封闭回廊，忽然看见大片天空", "a"), ("再进去时遇到了不一样的路", "w")], "RAID"),
    ]),
    ("角色故事留下回声", "回看玩家喜欢角色闲聊、性格选择或线索", [
        ("拉碧丝的片段", "玩到拉碧丝和《C》一行同行，你最想回看什么？",
         [("拉碧丝慢慢跟大家熟起来", "o"), ("跟着她一点点找回关于自己的事", "s")], "C PLAY"),
        ("两段额外篇章", "已经看过魔女的回忆和托娃的同学会，你还想重看哪个？",
         [("艾玛发现母亲手记那一段", "p"), ("托娃面对自己将来怎么走那一段", "r")], "EPISODE"),
        ("三线有交集的时候", "哪种片段最让你想把另一条线也看下去？",
         [("刚才在街上擦肩的人换到自己视角", "r"), ("一个问题的答案得从另一条线拼出来", "p")], "CROSS"),
    ]),
    ("做过的事最值得回看", "区分收集进度、熟悉技艺与表现偏好", [
        ("钓鱼笔记翻开", "有了钓鱼笔记后，你喜欢看它哪一部分？",
         [("多出一种以前没见过的鱼", "c"), ("到了新地方就知道自己会去找钓点", "w")], "NOTES"),
        ("自己配过的导力器", "回想主线用过的角色，你最有成就感的是哪点？",
         [("终于拼出自己想要的几种魔法", "b"), ("以前不熟的角色已经能用顺手", "g")], "ACH CORE PLAY"),
        ("玩过 VM 之后", "玩过几局 VM，什么会让你再开一局？",
         [("想试试看刚换的一套牌", "b"), ("想跟熟悉的队友再比一局", "o")], "PLAY UPDATE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TRAILSCLES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TRAILSCLE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家在三线故事和回廊里的偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="trailsreverieclesteam", title="英雄传说 创之轨迹", game_ids=["steam-1562940"],
    scope="仅云豹娱乐 2021 年 Steam Windows 正式本体及官方随本体实装的免费更新。晚期活动、额外篇章与小游戏提供常规主线换题。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简体 Steam 商店名为《英雄传说 创之轨迹》，客户端支持繁中界面和字幕。官方本体名《英雄傳說 創之軌跡》，日文 創の軌跡，云豹英文标示 THE LEGEND OF HEROES: HAJIMARI NO KISEKI。",
        "同故事另有 NIS America 发行的 Trails into Reverie（steam-1668540）；这套题对应 1562940，按云豹版界面和章节，不使用前作继承、独家英文版设置或 VR 功能。",
        "更新或解锁后的情境标为已解锁或明确经历，有前中段主线或回廊首入场景供换题。",
    ],
    modes=[dict(id='default', label="英雄传说 创之轨迹 · Steam 云豹版", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
