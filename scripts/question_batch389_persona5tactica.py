"""Persona 5 Tactica native PC campaign, hideout, and Persona menus.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'P5TACT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("steam", "Steam 简中商店｜女神异闻录５ 战略版",
           "https://store.steampowered.com/app/2254740/?l=schinese",
           "精确本体、Steam Windows、官方中文、单人、1MORE、总攻击、另售附加篇。",
           "采用普通正式本体。"),
    source("home", "SEGA 亚洲版官方｜P5T 主页",
           "https://asia.sega.com/p5t/cn/",
           "普通 Windows 与 Steam、埃尔的开场、配乐、游戏风格、正式地区发售日期。",
           "故事页面还有对 P5 系列的介绍，日常日程功能不套用到本作。"),
    source("characters", "SEGA 简中官方｜CHARACTER",
           "https://asia.sega.com/p5t/cn/character/",
           "埃尔救场、提出交易，统志郎获救及擅长分析，摩尔加纳、亚森、杏、佑介、双叶的正式称呼。",
           "忽略同页另列的 DLC 角色。"),
    source("systems", "SEGA 简中官方｜SYSTEM",
           "https://asia.sega.com/p5t/cn/system/",
           "三人、可换未行动成员、电梯、蓄力、革命之旗、五档难度、副人格面具、GP 返还、TALK、拉雯妲、人格面具合体、REPLAY、AWARD 与继承。",
           "仅用棋盘、叙事、菜单和幻想效果。不引用战术打法。"),
    source("news", "SEGA 简中官方｜Nyahoo! 新闻",
           "https://asia.sega.com/p5t/cn/nyahoo/",
           "Vol.02 真理惠和统志郎，Vol.03 由喜王国和蒸汽朋克天鹅绒房间，Vol.05 任务挑战和重玩。",
           "另售故事从题面排除。"),
    source("talk", "PowerPyx 实玩记录｜Persona 5 Tactica Hideout Conversations",
           "https://www.powerpyx.com/persona-5-tactica-all-hideout-conversations/",
           "秘密基地 Talk 实录顺序，关于埃尔的力量、真理惠、佐仓双叶和统志郎的讨论。",
           "不照搬台词或要求全部对话。", "firsthand"),
    source("achieve", "Steam 官方成就｜Persona 5 Tactica",
           "https://steamcommunity.com/achievements/2254740",
           "所有秘密基地对话、首次合体事故、任务成就、最终技能与 AWARD 可作为经历背景。",
           "以玩家亲历情况为准，未设固定达成阈值题。"),
    source("dlc", "SEGA 简中官方｜DLC 篇章",
           "https://asia.sega.com/p5t/cn/dlc/episode/",
           "明智与霞的额外篇章和新增挑战有单独归属。",
           "只用于版本界线确认。"),
]


GROUPS = [
    ("怪盗团遇到新的人", "在角色故事和接下来去哪之间选", [
        ("埃尔提出来帮革命军", "埃尔在异世界解了围，又提出交易。你当时更想听什么？",
         [("先听她为什么要怪盗团帮忙", "s"), ("先弄清眼下两边应该一起做什么", "q")], "characters"),
        ("统志郎脱困后", "怪盗团刚把统志郎救出来，你先想了解哪部分？",
         [("他怎么跑到这个王国来了", "s"), ("他接下来能怎么帮这群人", "y")], "characters"),
        ("真理惠的王国", "进入真理惠的王国后，你更容易先看什么？",
         [("王国的布景和人物造型", "a"), ("真理惠与这个王国有什么关系", "s")], "news"),
    ]),
    ("回秘密基地先干什么", "用 TALK、技能与推进测时间分配", [
        ("TALK 跳出新闲谈", "回秘密基地，TALK 有新对话。今晚只剩一点时间，你怎么选？",
         [("听完这段，想看看角色私下怎么相处", "s"), ("先开下一关，闲谈以后回来点", "q")], "systems"),
        ("埃尔和大家比食量", "TALK 里还有没听过的闲谈和提示。今晚你先选哪段？",
         [("先听和埃尔比食量那段，想看大家放松时什么样", "h"), ("先听给游戏提示的那段，看看有什么没弄懂的", "p")], "systems"),
        ("双叶和统志郎的想法", "基地出了双叶和统志郎讨论方案的对话。你会先点它吗？",
         [("先听，他们会怎么看同一个问题", "s"), ("先到准备菜单，把要上场的小队配好", "y")], "talk"),
    ]),
    ("给三人小队腾位置", "区分熟角色、尝试与游戏内机关", [
        ("空出来的第三个位置", "准备菜单剩一个位置，埃尔和摩尔加纳都能上。你想先选谁？",
         [("埃尔，刚认识她，想多用几关", "t"), ("摩尔加纳，已经熟悉跟它一起玩的节奏", "r")], "characters"),
        ("同一回合有两人未行动", "棋盘上还有两人没行动，你想先换谁过来？",
         [("先用本来想好的那个，把这一手做完", "pace_flexible"), ("换一位，看看不同角色能到哪些格子", "p")], "systems"),
        ("可以上下的升降台", "发现关里有能上下的电梯。你会先把注意力放在哪？",
         [("看高处走过去能到哪里", "w"), ("看电梯变化前后，棋盘多了哪些落脚点", "p")], "systems"),
    ]),
    ("GP 先花在哪里", "用树状技能和点数回收测培养习惯", [
        ("新到手一笔 GP", "刚拿了一笔成长点数，只够点一部分。想先花在哪儿？",
         [("补自己常用角色的下一项技能", "g"), ("点一个以前没试过的分支", "b")], "systems"),
        ("技能树可重置", "技能树能返还已经花掉的 GP。到下一关前你想怎么做？",
         [("重置后试一套不一样的组合", "b"), ("留着手上这一套，玩顺了再改", "pace_flexible")], "systems"),
        ("听完对话拿点数", "刚听完基地的对话，拿到一点 GP。你会怎么处理？",
         [("现在就翻技能树，看看多开什么", "g"), ("等攒几次再一起改，不耽误往下玩", "pace_flexible")], "systems"),
    ]),
    ("天鹅绒房间的三件事", "比较收藏、搭配、视觉和物品的试验", [
        ("刚能做第一次合体", "在天鹅绒房间刚能合成新面具。你更愿意先做哪种？",
         [("做还没见过的，想把它记到全书里", "c"), ("选自己想搭起来的一组技能", "b")], "systems"),
        ("同伴的副人格面具", "一件新副人格面具带着有用的效果，可以交给不同怪盗团成员。你会给谁？",
         [("给平常最常上场的人，把这套接着养下去", "g"), ("给少用的人，看看能不能玩出新组合", "b")], "systems"),
        ("拉雯妲的冶炼厂", "第一次进本作的天鹅绒房间。拉雯妲在里面，你先看哪里？",
         [("先看看台子和蒸汽朋克布置", "a"), ("先看能把哪些面具合起来", "b")], "systems"),
    ]),
    ("两个任务都想做", "用目标、难度和可选要求测优先级", [
        ("出现一回合的任务", "基地开了要求一回合完成的支线。今晚想玩一关，你怎么选？",
         [("进支线，花一关时间琢磨这个限制", "p"), ("接着推进故事，想知道新王国怎么了", "s")], "systems"),
        ("把老关打到三星", "一关已经过了，AWARD 还少一颗星。你会立刻重玩吗？",
         [("会，想知道漏掉的条件该怎么补", "k"), ("先去没打过的关，旧关以后再说", "w")], "systems"),
        ("五档难度随时能调", "进新章节前，菜单能选难度。你怎么定？",
         [("愿意调高一档，看看熟悉的规则还能怎么玩", "t"), ("选好顺着玩的难度，把心思放故事上", "pace_flexible")], "systems"),
    ]),
    ("虚构技能与规则的取舍", "用蓄力反馈、成长和可选挑战安排", [
        ("蓄力留到下回合", "一个未行动的成员可留下来蓄力。你会先做什么？",
         [("结束这轮，看看该角色的蓄力效果", "t"), ("这一轮就让这个角色做已经想好的动作", "q")], "systems"),
        ("革命之旗已经亮起", "埃尔的革命之旗技能亮了。你有什么打算？",
         [("现在就用，看看这次围绕旗子的动画和反馈", "a"), ("留着下一次自己更想用的时候", "pace_flexible")], "systems"),
        ("支线解锁新面具", "任务完成后已经能合出新的赛特。你会先做哪件事？",
         [("回天鹅绒房间，想看看赛特这次长什么样", "c"), ("先准备下一关，需要的时候再回来研究", "q")], "systems"),
    ]),
    ("旧记录和新故事选哪个", "用 REPLAY、记录目标与是否继承选择", [
        ("REPLAY 刚好能用", "基地里的 REPLAY 能回以前打过的关。你想挑哪种？",
         [("进一关已经熟的，换个组合试试", "b"), ("挑一关自己还记得很卡，看看现在顺了没有", "f")], "systems"),
        ("回战前先看清 AWARD", "想补一颗漏掉的星，关卡页有 AWARD 条件。你怎么开始？",
         [("先读完条件，进关后只盯那一项", "y"), ("先按自己的思路重打一遍，再看哪里能改", "f")], "systems"),
        ("通关后开的继承档", "通关后准备开继承档，这次最想先做什么？",
         [("留着原队伍思路，挑更高难度试试", "t"), ("把面具全书剩下的空白补一补", "c")], "systems"),
    ]),
    ("想起的是人还是地方", "回顾具体人物、由喜王国和叙事", [
        ("第一次跟埃尔去革命军", "回想埃尔出现的第一段，你记住的是哪一点？",
         [("她一下就把大家拉到自己的节奏里", "r"), ("原来这次的故事从一个条件交换开始", "s")], "characters"),
        ("在由喜王国见到新样子", "想起去由喜王国的那段，你先想到什么？",
         [("怪盗团的画风进到这片布景里很新鲜", "a"), ("想知道这片王国在讲谁的故事", "s")], "news"),
        ("统志郎的两面", "回想统志郎加入后，你更记得他哪一面？",
         [("遇事能一条条分析的人", "r"), ("做起决定来要跟大家磨合的同伴", "s")], "characters"),
    ]),
    ("小队之外的几段闲话", "回顾基地、图像风格和角色感受", [
        ("看完一串 TALK", "想起基地里的 TALK，什么让你愿意一个个点开？",
         [("看到几位角色平时没机会说的闲话", "s"), ("想把秘密基地里没看过的对话都补上", "c")], "achieve"),
        ("杏的那段婚礼玩笑", "看过 TALK 里“和杏办婚礼”的那段的话，哪点让你记住？",
         [("终于听到杏自己怎么看这种场面", "r"), ("怪盗团聊着聊着，话题能转得这么突然", "i")], "systems"),
        ("回到秘密基地的节奏", "想起清完关又回秘密基地时，你更想再体会什么？",
         [("缓一缓，听大家聊几句再继续", "h"), ("把这一关留下的星和点数理好", "management_status_review")], "systems"),
    ]),
    ("哪个结果让你想再试", "回顾关卡要求、视觉技能和人格面具", [
        ("重玩拿到缺的星", "用 REPLAY 补到原来没拿的那颗星，你更喜欢哪个时刻？",
         [("发现自己比头一遍熟练了", "f"), ("关卡那一栏终于凑齐了", "c")], "systems"),
        ("第一次合体事故", "看过拉雯妲的合体出意外，你最记得哪一点？",
         [("想看看意外合出了原本料不到的什么", "i"), ("这段突然变调的演出很好记", "a")], "achieve"),
        ("角色亮出个性技能", "想起 VOLTAGE 满了之后的个性技能，你更爱哪部分？",
         [("每人都有自己的动作，画面一眼认得出来", "a"), ("想看之前配的三人能不能各有各的用处", "y")], "systems"),
    ]),
    ("通关之后更想回哪里", "回顾游玩重点和本作音乐", [
        ("第二轮还惦记的事", "通关后想再来一轮，你更惦记什么？",
         [("让同一批角色用不同副人格面具", "b"), ("把第一轮漏掉的任务挑出来", "q")], "systems"),
        ("为了哪个面具回房间", "回天鹅绒房间时，什么最常让你继续点开合体页？",
         [("想把图鉴里还空着的几页填起来", "c"), ("想找跟现在队伍搭得上的新效果", "b")], "systems"),
        ("开场吉他再次响", "想起《战略版》开场的吉他，你更可能想到什么？",
         [("画面跳出来那股利落劲", "a"), ("埃尔带着怪盗团一起卷进新故事", "s")], "home"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'P5TACTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'P5TACT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="题目调取本体棋盘机关、角色对白、关卡 UI、奇幻人格面具和虚构技能效果。与《皇家版》《乱战》及额外篇章分开，不写现实武器或实战操作。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="persona5tacticasteam", title="女神异闻录５ 战略版", game_ids=["steam-2254740"],
    scope="ATLUS 与 SEGA 的《女神异闻录５ 战略版》Steam 原生 Windows 单人本体。Steam 条目记录 2023 年 11 月 16 日，亚洲官方为 11 月 17 日。只问正式本体故事、秘密基地、三人角色选择、人格面具和关卡条件。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "沿用 SEGA 简中官方术语：埃尔、春日部统志郎、真理惠、由喜王国、拉雯妲、秘密基地、成长点数 GP、TALK、REPLAY 与 AWARD。",
        "只有支持的怪盗团角色参与副人格面具情境；不默认埃尔能装副人格面具。明智与霞所处的附加章节、特典人格面具不采用。",
        "涉及重玩或二周目都明示解锁条件。关卡题讨论目标和尝试，不指定现实战术。",
    ],
    modes=[dict(id='default', label="女神异闻录５ 战略版 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
