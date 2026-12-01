"""《勇者斗恶龙 怪物仙境3 魔族王子与精灵的旅程》Steam Windows 独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DQMON3_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 简体官网 · 发行平台与版本内容",
           "https://store.steampowered.com/app/2175540/?l=schinese",
           "Steam 2175540 正式 Windows 版，2024-09-11 发行，内含简中和繁中界面与字幕。PC 没有主机实时对战，内含三个附加迷宫/宝箱内容。",
           "不写手机控制、实时对战或已结束活动。"),
    source("RELEASE", "Square Enix Steam 本体上市公告",
           "https://press.na.square-enix.com/en-US/DRAGON-QUEST-MONSTERS-THE-DARK-PRINCE-NOW-AVAILABLE-ON-STEAM-AND-MOBIL",
           "摸索季节变化、怪物配种、故事任务为 Steam 内容；回忆的鼹鼠迷宫回收图鉴伙伴，虾师傅的修练迷宫为随机层，时之无限宝箱定时可开。",
           "这三项在 Steam 无需另买。"),
    source("STORY", "Square Enix Asia 官方中文预告与本体故事",
           "https://www.youtube.com/watch?v=xvXwW-uebbI",
           "主角皮萨罗和精灵少女罗莎莉同行，父王的诅咒使皮萨罗无法亲自攻击怪物，改为培养伙伴。",
           "剧情跨版一致，宣发的Switch模式不用于PC题。"),
    source("WORLD", "Square Enix 世界页 · 村镇、魔界与季节",
           "https://www.dragonquest.jp/monsters3/world/index.html",
           "罗莎莉山有人和怪物同住，内有塔、商店、牧场和配种处；魔界按等级分层，有点心世界、熔岩世界等，季节天气改变路线与怪物。",
           "情境以已开放地图为前提。"),
    source("SEASONS", "Square Enix Playable Demo · 四季的地形例子",
           "https://www.square-enix-games.com/en_US/news/dragon-quest-monsters-dark-prince-demo",
           "四季机制中冬天水面冻成路，夏天植物能形成新路，春季有植物开花；这些机制同样在正式PC上市资料中确认。",
           "结合正式版发布；不使用体验版限定。"),
    source("START", "正式版开局实录 · 最初的伙伴",
           "https://www.youtube.com/watch?v=GtEU_nzDGlM",
           "玩家与怪物大师对话，通过可爱、外形类型等问题获得四种可能的初始怪物之一。",
           "只用正式版可见的问答环节，核对 Windows 开局录像。", "firsthand"),
    source("PCCAPTURE", "Windows 4K60 开局实录",
           "https://www.youtube.com/watch?v=-fFK72roLpw",
           "Steam Windows 发行版本的故事开局、画面和前期原野。",
           "开局选择与官方机制和完整实录交叉核对。", "firsthand"),
    source("SCOUT", "Square Enix 系统页 · 驯服与怪物蛋",
           "https://www.dragonquest.jp/monsters3/system/index.html",
           "指令里可主动驯服，某些怪物会在结束时主动请求入队；野外可以发现怪物蛋。",
           "问卵与格子等游戏系统，不给收服率或固定掉落。"),
    source("SYNTH", "Square Enix 系统页 · 游戏内配种",
           "https://www.dragonquest.jp/monsters3/system/index.html",
           "从现有伙伴选择两个，预先显示可能出现的种类，可以带入亲本技能或选择新种类的技能。",
           "纯虚构怪物；不假定特定组合的产物或列算式。"),
    source("TEAM", "Square Enix 系统页 · 技能和队伍大小",
           "https://www.dragonquest.jp/monsters3/system/index.html",
           "可在技能树投入升级的技能点，S 怪占一格，L 怪占两格，L 有独特特性，可以编组四只小型或一大两小。",
           "所有比较以这些伙伴已经在名册为前提。"),
    source("ARENAS", "Steam 本体成就 · 两个竞技场、徽章、配种",
           "https://steamcommunity.com/achievements/2175540",
           "Endor 与魔界的竞技场分别有成就，可通过培养挑战阶级，也有收集小徽章和配种图鉴相关的成就。",
           "只写故事内本地场，不用快速连战或在线。"),
    source("FIELDS", "Square Enix 正式攻略手册地图摘注",
           "https://dqm.mtwildwood.net/dark-prince/basics/exploring/",
           "官方书页码及图示与成品相校：平原夏季藤蔓、秋季落叶下有道具或怪物、冬季冻结；有季节精灵提示地形。",
           "不写需要参考概率或操作教程的细节。", "firsthand"),
    source("MEDALS", "人界平原与牧场实玩汇总",
           "https://dqm.mtwildwood.net/dark-prince/places/the-ranch/",
           "牧场有角落罐子和与季节有关的小徽章，平原可找到各类小道具；与 Steam 徽章成就相核。",
           "不承诺每种箱罐都有奖励。", "firsthand"),
    source("CHARS", "中文版合作发行详情 · 人物名",
           "https://www.bandainamcoent.asia/tw-sc/news/20230622-01",
           "简体官方用名皮萨罗、罗莎莉、亚格皮皮，说明角色的旅途关系。",
           "主机版宣传仅核对人物正式中文名称。"),
]


GROUPS = [
    ("最初的伙伴", "问玩家怎么挑第一批队友", [
        ("第一只怪物", "开局有人问你喜欢可爱的怪物吗。你会怎么答？",
         [("答喜欢，想挑个可爱的搭档", "a"), ("答不喜欢，看看会推荐什么", "w")], "START PCCAPTURE"),
        ("平原上邀同伴", "在第一片原野见到想带走的怪物，你准备怎么做？",
         [("用驯服指令试一次", "c"), ("先走下去，看看还有谁", "w")], "SCOUT PCCAPTURE"),
        ("怪物主动加入", "战斗结束，有只新怪物想跟你走。接下来怎么安排？",
         [("带进出场队试试它的技能", "b"), ("让它先去牧场，保留原来的队", "g")], "SCOUT WORLD TEAM"),
    ]),
    ("四季会换路线", "看玩家对新路、当前进度和季节收集的取舍", [
        ("平原刚结冰", "冬天平原的水面结冰了，你打算先去哪？",
         [("顺着冰面看看以前到不了的地方", "w"), ("走认识的路，继续做手头的事", "q")], "SEASONS WORLD"),
        ("夏天多出藤蔓", "夏天回来，发现崖壁上多了能攀的藤蔓。你怎么走？",
         [("先沿藤蔓上去看看", "w"), ("先去找这个季节才出没的怪物", "c")], "FIELDS SEASONS WORLD"),
        ("原野多了落叶堆", "秋天的平原多了几处落叶堆，你会停下吗？",
         [("过去看看底下藏着什么", "c"), ("沿着原来的路继续往前", "pace_flexible")], "FIELDS WORLD"),
    ]),
    ("在配种处看结果", "问玩家如何处理熟悉伙伴、新形态和技能继承", [
        ("看见意外的预览", "配种预览里冒出没见过的种类，你会怎么做？",
         [("选它，想把图鉴多补一个", "c"), ("换两只看看，找想要的技能搭配", "b")], "SYNTH TITLE"),
        ("留不留旧队员", "配种要用上一只陪你很久的怪物，你怎么决定？",
         [("先留着它，继续用现有队伍", "r"), ("让它留下常用技能，培养一只新怪", "b")], "SYNTH TEAM"),
        ("配种继承单", "新怪能拿亲本的技能，也有自己的技能。你优先选哪边？",
         [("优先带上亲本一直好用的技能", "g"), ("先留新怪的专长，看看怎么养", "i")], "SYNTH TEAM"),
    ]),
    ("技能点和队伍位置", "问玩家怎么分配已获得的成长与队伍名额", [
        ("一只大怪占两格", "一只大怪要占两个位置，你有足够的小怪。怎么排？",
         [("上一大两小，试试大怪的特性", "b"), ("留四只小怪，把各自的用处都留着", "y")], "TEAM"),
        ("新技能点", "常用的怪物又拿到技能点，你想先点哪里？",
         [("先点出新招，看实战合不合手", "i"), ("先补它一直缺的属性", "g")], "TEAM"),
        ("治疗和拿手招", "队里已有一个会治疗的伙伴，另一只也能点恢复。你怎么分？",
         [("把治疗交给原来的，给它点自己的拿手招", "b"), ("也给它练些回复，轮着上阵", "y")], "TEAM SYNTH"),
    ]),
    ("从罗莎莉山再出发", "观察玩家是先看菜单和保留资源，还是多走一步", [
        ("塔和牧场", "刚回罗莎莉山，下一趟要进魔界。走之前先去哪？",
         [("进塔看看新开的魔界入口", "q"), ("去牧场看看谁能换进队伍", "b")], "WORLD"),
        ("商店和配种处", "你回村还没出发，手里两只怪物也能配种了。先去哪？",
         [("先去商店补一趟道具", "y"), ("先去配种处看新搭配", "b")], "WORLD SYNTH"),
        ("徽章藏在罐子里", "在牧场附近找到一枚小徽章，你接下来先做什么？",
         [("再去几个角落看看有没有罐子", "c"), ("先走主线，逛过的地方稍后再补", "q")], "MEDALS ARENAS WORLD"),
    ]),
    ("到竞技场试一轮", "观察练习、挑战升级和留在主线的偏好", [
        ("人界的竞技场门口", "人界竞技场开了，第一轮你想怎么上？",
         [("用一路练来的伙伴直接报名", "k"), ("先把刚加入的怪物练一练", "t")], "ARENAS TEAM"),
        ("魔界新一档开了", "魔界竞技场开了新一档，队伍也刚换过。你先做什么？",
         [("报名看看这套队伍能走多远", "k"), ("先去熟悉的魔界试队", "t")], "ARENAS WORLD TEAM"),
        ("在竞技场卡住", "如果更高一档竞技场还没过，你会先做什么？",
         [("看看能不能换一种队伍搭配再去", "b"), ("先把主线往前走，再回头挑战", "q")], "TEAM ARENAS"),
    ]),
    ("要不要进另一座迷宫", "看玩家选择寻回伙伴、试新图或先跑主线", [
        ("回忆里的怪物", "想再带回以前配种用掉的怪物，你先去哪？",
         [("去回忆的鼹鼠迷宫找它", "c"), ("走原来的配种路线再养一只", "y")], "RELEASE SYNTH"),
        ("虾师傅的门", "虾师傅的修练迷宫已开放，主线也能继续。你先走哪边？",
         [("试一次随机生成的修练迷宫", "w"), ("接着跟罗莎莉去新一段主线", "s")], "RELEASE STORY"),
        ("宝箱到了时间", "时之无限宝箱刚能打开，你原本要去新魔界。怎么办？",
         [("先顺路去开箱，再出发", "f"), ("直接去新魔界，箱子留到回来", "pace_flexible")], "RELEASE WORLD"),
    ]),
    ("认路时顺手做什么", "观察对路线提示、怪物蛋与探索反馈的选择", [
        ("看见野外的蛋", "原野上看见一个怪物蛋，前面的路也通着。你先干什么？",
         [("先绕过去看看是什么蛋", "c"), ("沿着眼下的路去找下一片地", "w")], "SCOUT WORLD"),
        ("同层的新路", "同一层魔界又多了一条当季能走的路，你会怎样安排？",
         [("沿新路走一段看看", "w"), ("先用这段时间找当季怪物", "c")], "WORLD SEASONS"),
        ("季节精灵出现", "原野上遇见提示路线的小精灵，你打算怎么走？",
         [("跟过去看看它带我去哪", "w"), ("照我原来的方向继续走", "navigation_information_review")], "FIELDS WORLD"),
    ]),
    ("哪些魔界让你想回去", "回想玩家记住场景、季节还是收集的方式", [
        ("两种魔界", "想起点心和熔岩两种魔界，你更舍不得哪一样？",
         [("点心堆成了整张地图的样子", "a"), ("第一次沿着熔岩边找出一条路", "w")], "WORLD TITLE"),
        ("隔一季再回去", "以前走过一个魔界，什么会让你主动回去看看？",
         [("换季后地形跟上回不一样", "w"), ("听说那儿会出现上回没找到的怪物", "c")], "WORLD SEASONS"),
        ("回到罗莎莉山", "在魔界转了一圈回村，你更喜欢这个地方的什么？",
         [("人和怪物一起住的热闹劲儿", "h"), ("每次都能去牧场看看自己的队伍", "g")], "WORLD"),
    ]),
    ("这趟旅程的人", "回看角色、故事动机与同伴体验", [
        ("皮萨罗中诅咒之后", "父王的诅咒让皮萨罗换一种方式前进。你最想看哪部分？",
         [("他怎么跟怪物从陌生变成伙伴", "r"), ("他跟父王的事后来怎么收场", "s")], "TITLE STORY"),
        ("罗莎莉同行", "罗莎莉跟上队伍以后，哪一类片段最让你记得她？",
         [("她决定陪皮萨罗进魔界的时候", "r"), ("她的力量把冒险带到下一段的时候", "s")], "STORY CHARS"),
        ("第一次带队", "回想皮萨罗全靠怪物队伍前进，哪一刻你觉得最好玩？",
         [("发现原来可以组一队模样很不一样的伙伴", "i"), ("看到开局带着的小怪物后来能打竞技场了", "g")], "STORY START ARENAS"),
    ]),
    ("怪物的成长留下什么", "回看选队、配种与找蛋带来的收获", [
        ("弄懂一只大怪", "最早用上 L 体型怪物时，你对什么记得更清楚？",
         [("它在队伍里一只就占两个位置", "management_status_review"), ("从它身上看到以前没有的特性", "b")], "TEAM"),
        ("那次怪物蛋", "找过几次怪物蛋以后，你更喜欢什么？",
         [("边走地图边发现角落里有蛋", "w"), ("打开后看到队伍里没见过的种类", "c")], "SCOUT"),
        ("终于配出来", "养出自己想要的怪物以后，你更高兴的是哪一点？",
         [("把几代的技能接到了一起", "y"), ("名册上终于有想收的那一只", "c")], "SYNTH ARENAS"),
    ]),
    ("下一轮的动力", "回看玩家更重视重复验证、搜集还是个人挑战", [
        ("两个竞技场", "打过人界和魔界竞技场之后，什么让你想继续？",
         [("想把下一个等级也过掉", "k"), ("想看重新养的队伍能不能更顺手", "t")], "ARENAS TEAM"),
        ("修练迷宫会变", "玩过虾师傅的修练迷宫后，什么让你愿意再下去一趟？",
         [("想看看这次会走到怎样的岔路", "w"), ("想让刚换的队伍经受一轮检验", "t")], "RELEASE"),
        ("找回老朋友", "如果从鼹鼠迷宫找回过怪物，你更喜欢接下来做什么？",
         [("让熟悉的小家伙再次上场", "r"), ("拿它去试一条之前没试过的配种路线", "i")], "RELEASE SYNTH"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DQMON3S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DQMON3_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家在皮萨罗的魔界旅途里更重视什么。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dqmonsters3steam", title="勇者斗恶龙 怪物仙境3 魔族王子与精灵的旅程", game_ids=["steam-2175540"],
    scope="Square Enix 2024 年发售的 Windows Steam 单人故事本体，含原主机数字豪华版的三项内容；不依赖联机或活动。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 本体正式简中名《勇者斗恶龙 怪物仙境3 魔族王子与精灵的旅程》，繁中常搜《魔族王子與艾爾芙的旅程》，英文 DRAGON QUEST MONSTERS: The Dark Prince，DQM3 可作短名。",
        "2024-09-11 正式推出 Windows Steam 原生版本。Steam 含三个家机增补内容，实时线上对战是家机版功能，问卷只用单人情境。",
    ],
    modes=[dict(id='default', label="勇者斗恶龙 怪物仙境3 魔族王子与精灵的旅程 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
