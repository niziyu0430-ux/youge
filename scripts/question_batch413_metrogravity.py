"""《重力音轨 Metro Gravity》Steam Windows 正式本体独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'METROGRAV_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 简体页面 · 重力音轨",
           "https://store.steampowered.com/app/2986450/?l=schinese",
           "mrkogamedev 正式本体独立单人，原生 Windows，简中界面和字幕，英文 Metro Gravity。",
           "另有 Demo 和音乐项目。"),
    source("STORY", "Steam 官方简介 · 梦境回廊、问卷与居民",
           "https://store.steampowered.com/app/2986450/?l=schinese",
           "虚构世界开局是问卷后进入回廊，重力可偏转，居民有各自故事和委托；完成委托可以得到礼物或秘密。",
           "选择都发生在游戏里，故事题不下定论。"),
    source("BEAT", "Steam 官方简介 · 节拍和原声音效",
           "https://store.steampowered.com/app/2986450/?l=schinese",
           "游戏内跳跃、闪避、弹反和音轨节拍联动；对白、能力、动作也纳入节拍。",
           "以游戏界面或听觉为题。"),
    source("AUDIO", "开发者配乐页 · 游戏内曲目",
           "https://markopopovic.bandcamp.com/album/metro-gravity-soundtrack",
           "开发者 Marko Popovic 发布的本体原声。环境、脚步、能力和音乐联动，The Doctor 的主题为 Die Before Me。",
           "题面只需记得游戏内听感，不需购买专辑。"),
    source("PATCH", "开发者补丁公告 · 正式版选项",
           "https://steamcommunity.com/app/2986450/allnews/",
           "1.1 加入延长弹反（开启时不记首领分数）、速通模式计时与服装跨存档等，1.1.1 加入通关后可用的首领连战道具。",
           "均标明已实装和限定场景。"),
    source("LOCALE", "开发者补丁公告 · 1.1.5 简中及删题",
           "https://steamcommunity.com/app/2986450/allnews/",
           "1.1.5 加入官方收录的简体中文翻译，移除 Greenbelt 的三重喷焰谜题；1.1.6 官方最后更新。",
           "不借旧实录重新引入被删内容。"),
    source("ACH", "Steam 本体实绩",
           "https://steamcommunity.com/stats/2986450/achievements",
           "正式版确认重力护符、口袋镜、针线、地图全收集、碎心凑生命、首领评分及四位住民的结局互动。",
           "只用能确认的道具和情境。"),
    source("START", "Steam Windows 实录第一部分",
           "https://www.youtube.com/watch?v=HhJvQCBziUA",
           "成品的开局、探索和重力操作，关卡道路和官方简介互相印证。",
           "以版本公告为准选择仍可经历的题。", "firsthand"),
    source("SEWER", "goldenhay Steam 实玩 · 下水道和墓室",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3761549640",
           "开局杆边有第一份文件；大落差后是锁定重力房及地图；墓室最早的地图和存档电脑；画室护符与挪开水道方块。",
           "只考游戏房间、查线索或探索偏好。", "firsthand"),
    source("AQUA", "goldenhay Steam 实玩 · 水道、电话与小屋",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3761549640",
           "水道有蓝电话可问 Oscar、首批电梯、地图与碎心。后段蓝蘑菇通向小屋，里面是口袋镜，屋后有碎心，绿区另见 Sinatra 和电视。",
           "谜题细节以对应房间为准。", "firsthand"),
    source("MID", "goldenhay Steam 实玩 · 沙漠、雪地与档案馆",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3761549640",
           "针线可接节点或荡过空间，红沙漠有沙漏里的人；雪地桥边钓鱼的是 Kori；档案馆雨伞旁有存档点与地图，黄色灯引向任务，有方块供能谜题与蓝电话。",
           "不写现实机械步骤，只写游戏方向和偏好。", "firsthand"),
    source("OUTFITS", "已有玩家的游戏内装扮记录",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3615735647",
           "雪地夹克对应气球挑战，有若干独立服装可收集；配合更新确认解锁服装可跨档。",
           "服装具体情境为已见或已得到，分开处理不同玩法。", "firsthand"),
    source("NPC", "Steam 实玩故事整理 · 文件与回廊居民",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=3812264667",
           "实玩截图确认回廊文档讨论选择和感知，Oscar 是猫、Coltrane 研究回廊，Domitille 有自己的处境。",
           "只用已出现人物、文字和对话，玩家推论不作游戏定论。", "firsthand"),
    source("MAPDEV", "开发者第六期开发日志 · 音叉和地图",
           "https://www.youtube.com/watch?v=HZy6cy67OM8",
           "3:11展示音叉和地图；另有物品追踪方式。",
           "游戏内必要地图机制用正式成就和实录再核。"),
]


GROUPS = [
    ("第一段怎么找路", "看玩家如何主动适应游戏换重力的空间", [
        ("下水道醒来", "在下水道醒来，洞口还没下，杆旁有份文件。先做什么？",
         [("捡起文件，先看看写了什么", "s"), ("先到洞下面看看是什么地方", "w")], "SEWER START STORY"),
        ("还能查的楼梯", "第一次到了能锁定重力的大厅，你会怎么走？",
         [("试着找楼梯和墙上没注意过的角落", "w"), ("顺显眼的箭头接着走", "navigation_information_review")], "SEWER START"),
        ("针线回头试", "已拿到针线，看到旧路的高处还有节点。你先做什么？",
         [("回去试试能不能荡到高处", "i"), ("先往新开的地方走", "q")], "MID ACH"),
    ]),
    ("水流和光线", "问玩家优先动手试、观察还是使用提示", [
        ("画室的堵路方块", "刚拿到重力护符，画室有个方块堵着口。你怎么试？",
         [("先拨一下重力，看方块往哪走", "i"), ("先绕着看看它挡的是哪个口", "p")], "SEWER ACH"),
        ("水路旁的蓝电话", "水道的机关一时没想通，旁边有蓝电话。你会怎么做？",
         [("给 Oscar 打电话要条提示", "navigation_information_review"), ("自己再试一轮方块和水路", "p")], "AQUA"),
        ("档案馆那只方块", "档案馆的方块亮了，门却没开。你先做什么？",
         [("看看亮光是不是一直连得上", "p"), ("去蓝电话听听 Oscar 怎么说", "navigation_information_review")], "MID"),
    ]),
    ("地图和沿途的东西", "看玩家会保存、搜集或继续走", [
        ("墓室电脑前", "到了墓室的存档电脑旁，后面还有路。先做什么？",
         [("先存一下，接着往前", "game_recording"), ("看看附近还有没有没找过的东西", "c")], "SEWER"),
        ("电梯刚开", "开了两个电梯点后，你打算怎么回水道？",
         [("坐电梯，直接到水道", "navigation_information_review"), ("沿原路走，看看漏了哪些角落", "w")], "AQUA"),
        ("档案馆的雨伞", "在档案馆雨伞旁收了地图，你打算怎么用？",
         [("先打开地图理理方向", "navigation_information_review"), ("直接跟着黄灯走，边走边认", "w")], "MID ACH"),
    ]),
    ("节拍什么时候用", "看玩家如何练一次、按声画节奏或调辅助", [
        ("先试一次闪避", "第一次碰到按伴奏动的敌人，你先练哪件事？",
         [("听一遍拍子，再试闪避", "t"), ("盯着画面，试一次弹反提示", "f")], "BEAT SEWER"),
        ("延长弹反开关", "弹反窗口总按不准，你会怎么选？",
         [("打开延长弹反，先熟悉拍子", "t"), ("留着原来的窗口，想留首领得分", "k")], "PATCH"),
        ("医生的几段音乐", "第一次见到医生，曲子换了一段。你会留意什么？",
         [("听清新一段的拍子再继续", "t"), ("先看动作什么时候换了节奏", "f")], "AQUA AUDIO BEAT"),
    ]),
    ("想把故事听到哪", "问玩家怎样看待住民对话、旧文件和当前进展", [
        ("Coltrane 还在附近", "在墓室见过 Coltrane 后，你下一步做什么？",
         [("再聊会儿，听听他知道什么", "o"), ("顺着他刚指出的路继续走", "q")], "SEWER NPC"),
        ("桥边有人钓鱼", "雪地桥边碰到钓鱼的 Kori，你会怎么安排？",
         [("先去聊两句，看看她怎么到这里的", "o"), ("先过去把后面的地图捡起来", "w")], "MID ACH"),
        ("电视前遇到 Sinatra", "第一次见到电视前的 Sinatra，你想先做哪件事？",
         [("留在这儿，多听一会他的话", "r"), ("记一下旁边的电梯，先去看下一间", "navigation_information_review")], "AQUA NPC"),
    ]),
    ("绕不绕路拿东西", "看玩家如何分配给额外物品、生命和主路", [
        ("小屋外的碎心", "从蓝蘑菇旁的小屋拿到口袋镜出来，你先做什么？",
         [("到屋后转转，看看还有什么", "c"), ("走回主路，试试镜子能开哪儿", "q")], "AQUA ACH"),
        ("档案馆电梯下面", "档案馆电梯附近还有颗碎心，下一处也能进了。先去哪？",
         [("先去把碎心收好", "g"), ("沿黄灯去看下一处", "q")], "MID ACH"),
        ("雪地的气球", "雪地的气球挑战已经找到了，主路也还开着。先去哪里？",
         [("试着跑完气球挑战，拿件衣服", "a"), ("沿桥走，把雪地的路先认熟", "w")], "OUTFITS MID"),
    ]),
    ("下一间房是谜题还是路", "看玩家在新道具和熟路之间如何取舍", [
        ("针线和花形节点", "水道后段见到两处花形节点，手上有针线。你怎么做？",
         [("试试两处能不能连起来", "p"), ("先绕一圈，看看房间哪儿还没去过", "w")], "MID AQUA"),
        ("水已经动了", "方块挪开后水开始往外走，你会先做什么？",
         [("顺着水看它流到了哪儿", "p"), ("先把附近还没踩过的墙面走一遍", "w")], "SEWER START"),
        ("红沙漠的沙漏", "红沙漠里看到了沙漏中的人，你下一步想做什么？",
         [("走过去，听听她怎么困在那儿的", "o"), ("先看看地图，认一下周围的路", "navigation_information_review")], "MID"),
    ]),
    ("把这趟玩成什么节奏", "问玩家调界面、回玩首领或留存记录", [
        ("刚想开新档", "新开一档时看到速通计时选项，你怎么开？",
         [("开计时，看看这回用了多久", "game_recording"), ("让计时关着，一路慢慢逛", "pace_flexible")], "PATCH STORY"),
        ("通关道具在背包", "通关后拿到首领连战道具，你接下来想去哪？",
         [("开一场试试熟悉的首领", "k"), ("去地图上补还没走过的房间", "w")], "PATCH ACH"),
        ("想换个手柄手感", "画室试重力束时觉得摇杆反应怪，你先做什么？",
         [("进设置看死区曲线，改完试试", "management_status_review"), ("先在画室练几次，看看手感会不会顺", "t")], "PATCH SEWER"),
    ]),
    ("什么最容易认出回廊", "回看重力空间、地图和环境印象", [
        ("第一次脚踩在墙上", "回想第一次能贴着墙走，你喜欢哪一刻？",
         [("发现原来墙上也藏着路", "w"), ("终于想清楚现在往哪边算上面", "p")], "STORY START"),
        ("从开局过到水道", "下水道和水道的场景里，你最容易想起什么？",
         [("低多边形房间和颜色的变化", "a"), ("拐弯发现水流能带我找到新路", "w")], "STORY SEWER AQUA"),
        ("到了雪地以后", "玩到雪地，你更容易记住哪段？",
         [("桥上有人安安静静在钓鱼", "h"), ("追着原先绕不开的地方找新走法", "w")], "MID"),
    ]),
    ("音轨留在脑子里的片段", "回看玩家从声音、操作和气氛获得的体验", [
        ("躲闪踩在音乐上", "回想一次正好踩着拍子闪开，你更喜欢什么？",
         [("音乐和动作合上的感觉", "a"), ("自己终于学会听哪里该按", "t")], "BEAT"),
        ("走路也有节奏", "回想平常穿过回廊，有什么声音让你记得这里？",
         [("脚步贴着背景曲走的感觉", "a"), ("背景一变就知道进了新地方", "w")], "AUDIO BEAT"),
        ("听过医生的主题", "进过医生那场以后，你哪一点记得最清楚？",
         [("曲子忽然换一截带来的紧张", "a"), ("逐渐能跟上新一段的节奏", "t")], "AUDIO AQUA"),
    ]),
    ("回廊里的人和线索", "回看玩家在人物、世界设定和提示中记住什么", [
        ("问卷后的开场", "刚从问卷来到回廊，什么最让你愿意接着玩？",
         [("想见见还有谁困在这里", "o"), ("想知道这地方为何没有固定的上下", "p")], "STORY"),
        ("画室里碰到的居民", "回想画室遇到 Domitille，你更想回看什么？",
         [("她第一次和我说话的样子", "r"), ("护符交到手上，忽然能换一个方向走", "i")], "SEWER NPC ACH"),
        ("方块旁的电话", "有电话提示的谜题，你更喜欢其中哪部分？",
         [("Oscar 讲话的时候还能听出他的个性", "o"), ("从他那儿拿到一句话，自己接着解", "p")], "AQUA NPC"),
    ]),
    ("留下的地图和东西", "区分收集、玩法变化与完成记录", [
        ("找地图这件事", "拿到地图后，你最喜欢什么时候打开它？",
         [("刚走进陌生区域，想先看懂大概", "navigation_information_review"), ("回来补找还没去过的房间", "c")], "SEWER ACH MAPDEV"),
        ("碎心凑成整颗", "凑够碎心多了一颗生命时，你更在意什么？",
         [("绕进去找的小角落都有回报", "c"), ("感觉自己能更从容地试下一道机关", "g")], "AQUA ACH"),
        ("捡到第一面镜子", "第一次拿到口袋镜，你更喜欢哪部分？",
         [("蓝蘑菇旁原来藏着这么间小屋", "w"), ("新道具到手，想知道它能怎么配合节拍", "i")], "AQUA BEAT ACH"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'METROGRAVS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'METROGRAV_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家在回廊中更喜欢的探索方式或音乐体验。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="metrogravitysteam", title="重力音轨 Metro Gravity", game_ids=["steam-2986450"],
    scope="mrkogamedev 正式 Steam Windows 单人版，含 1.1 至 1.1.6 已实装功能。可选后期和战后活动旁配早期例子。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "本体官方中名《重力音轨 Metro Gravity》。开发者在 1.1.5 收录玩家贡献的简体中文，Steam 的 Windows 主程序可直接用简中界面和字幕。",
        "正式版 Steam 标注 2025-06-19，开发者公告按其时区计划 2025-06-20。独立试玩与配乐附加项目不纳入题面。",
        "已删除的绿带三重喷焰谜题排除。挑战得分、通关回放和可选服装都有早期常规本体换题。地点采用可对应英文的中文描述。",
    ],
    modes=[dict(id='default', label="重力音轨 Metro Gravity · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
