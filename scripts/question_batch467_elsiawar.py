"""Elsia War, the native Windows SRPG by SRG.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'ELSIAWAR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "SRG 的 Steam 简中正式发行资料",
           "https://store.steampowered.com/app/2298570/_Elsia_War/?l=schinese",
           "官方本体、剧情分支、授勋、政务、通关后内容及 Windows 版本。",
           "本体页面，独立 Windows 单人"),
    source("DEV", "作者 SRG 的正式发行及机制说明",
           "https://www.ptt.cc/bbs/Steam/M.1685606619.A.D93.html",
           "小图不重复、技能冷却、授勋用途、政务占用队员、支持度提升赞助和商店、友好度与支线。",
           "作者一手说明，不引用帖子措辞"),
    source("START", "SRG 官方加入分歧指南 早期章节",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2986877580",
           "开局克特兹与夏菲娜；贝菲砦二选一，韩契加入选择、曼德尔与依凡禔招募、瓦睿去留。",
           "按具体可触发的对话位置写"),
    source("LATER", "SRG 官方加入分歧指南 中段章节",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2986877580",
           "第八关两派会影响第九关加入者；绯尔、夏蓉，费洛镇与霸龙祠是不同分支。",
           "后期题给无需特定进度的替换"),
    source("CG", "作者 SRG 的 CG 条目与触发释义",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2986919007",
           "过场动画结束便登记、标题可看 CG，寄存随剧情分支变化。",
           "不逐条提供解锁条件"),
    source("CHEST", "原版早期城镇章节通关实录附图",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2984106783",
           "艾狄肯镇第十二关有宝箱及可不打开宝箱的通关选择。",
           "仅收集目标取舍，不引用玩家打法", "firsthand"),
    source("ROSTER", "原版人物页截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/f7cad5b1ced443f103fdc16a2f3d9dc9f267ca26/ss_f7cad5b1ced443f103fdc16a2f3d9dc9f267ca26.1920x1080.jpg?t=1750836473",
           "人物方格、一侧立绘和待授勋章数；列表包括修和露欣蒂等不同路线角色。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("FOREST", "原版林地 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/afd889b5e6e0866a4e5aee8fa5b5ce0b0920c504/ss_afd889b5e6e0866a4e5aee8fa5b5ce0b0920c504.1920x1080.jpg?t=1750836473",
           "树林、断木、溪水和草坡；右栏为角色头像，左栏显示角色状态数据。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("STREET", "原版石街 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/866718f75a5d376bf3d36e550839f300f44f996d/ss_866718f75a5d376bf3d36e550839f300f44f996d.1920x1080.jpg?t=1750836473",
           "灰石巷、桶罐、屋顶与石墙，右栏按头像显示行动人物。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("FARM", "原版镇郊 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/4cb1c6044aec46a21c80cef65e50df44439d09a5/ss_4cb1c6044aec46a21c80cef65e50df44439d09a5.1920x1080.jpg?t=1750836473",
           "木屋、作物、桶和树，以及彩色格。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("SKILL", "原版技能列表 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/1573a5226caaac12c7d7671cd9190733ab1989a1/ss_1573a5226caaac12c7d7671cd9190733ab1989a1.1920x1080.jpg?t=1750836473",
           "技能顶部说明列出冷却回合、范围，侧边还有属性状态和行动头像顺序。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("HOME", "原版章间管理 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/d978ad77c557e60cd3c35a49447c0a445a502469/ss_d978ad77c557e60cd3c35a49447c0a445a502469.1920x1080.jpg?t=1750836473",
           "主菜单军备、政务、交易、对谈、记录和进军，右侧是下一场预定出击人数与资金。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("MEDAL", "原版勋章精研 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/6d61f25e87fb5c9962aa8a1f7c645758b9b8ffcb/ss_6d61f25e87fb5c9962aa8a1f7c645758b9b8ffcb.1920x1080.jpg?t=1750836473",
           "装备与技能栏显示等级，精研前后数值及预计冷却。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
    source("CIV", "原版政务派遣 PC 图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2298570/53760b8bddc2978213169b24a31fb43d02cfa249/ss_53760b8bddc2978213169b24a31fb43d02cfa249.1920x1080.jpg?t=1750836473",
           "政务列表和候选人分栏，界面可见候选人的不同政务说明、势力支持度。",
           "开发商发布的 PC 实装截图，采用画面直接可见的内容"),
]


GROUPS = [
    ("分岔时跟谁走", "做出明确的角色或故事选择", [
        ("贝菲砦之后", "贝菲砦打完，要从克特兹和夏菲娜里派一人单独行动。选谁？",
         [("派克特兹，继续跟夏菲娜一起走", "r"), ("派夏菲娜，想看看克特兹留队会怎样", "w")], "START"),
        ("艾希塔镇新人", "艾希塔镇过后，如果只留一位新人，你更想带谁？",
         [("选曼德尔，想看看他那边的观点", "r"), ("选依凡禔，让队里多个人能讲另一面", "s")], "START"),
        ("后段港镇或古祠", "走到费洛镇和霸龙祠的路口，你想看哪边？",
         [("去费洛镇，想见见港镇的那群人", "r"), ("去霸龙祠，想看看这个地方藏着什么", "w")], "LATER"),
    ]),
    ("勋章花在哪", "在角色成长分配稀缺勋章", [
        ("初次授勋", "第一次能颁勋章，你会先用在哪儿？",
         [("加常用人物的属性，想看他稳步变强", "g"), ("开一个装备栏，想配个新组合", "b")], "DEV"),
        ("技能面板对比", "精研页能看升级前后，你会先比哪栏？",
         [("先看技能升一级能变化多少", "f"), ("先看装备栏，弄清还有多少可改", "navigation_information_review")], "MEDAL"),
        ("刚入队谁受勋", "新人跟了上来，只够给一个人颁勋章。你选谁？",
         [("给新人，想早点看出这个人的特点", "w"), ("给最早一路跟着我的那个人", "r")], "CN"),
    ]),
    ("谁去做政务", "在支援、奖赏与个人安排之间选择", [
        ("常用队员去留", "最常用的人能接政务，但这关就不能出场。你怎么选？",
         [("派他做政务，先攒势力支持", "y"), ("让他继续随队，这一章还想带他", "r")], "DEV"),
        ("政务两种答法", "一项政务的两个候选人会交出不同成果，你先怎么选？",
         [("看他们各自的做法，再派我中意的人", "p"), ("选我还没用过的那个，看看结果是什么", "i")], "CIV"),
        ("商店刚出新品", "做完政务，商店上了新货。你先做什么？",
         [("翻新装备，看看有哪些能补进现有搭配", "b"), ("先看势力支持还差多少，决定下次派谁", "management_status_review")], "DEV"),
    ]),
    ("队里聊什么", "在关系和剧情推进之间安排时间", [
        ("未看的对谈", "章间的对谈还没看，时间只够做一件事。你先选什么？",
         [("打开对谈，看看队里谁想说几句", "r"), ("直接进下一关，接着刚才的故事", "q")], "HOME"),
        ("韩契可加入", "开场过后出现邀请韩契的选项，你会怎么做？",
         [("让他加入，想听听他之后怎么想", "r"), ("先进下一章，想继续看现有这几个人", "s")], "START"),
        ("可留瓦睿", "艾希塔北道过后，决定瓦睿的去留。你会怎么选？",
         [("替他说话，看看留下会怎样", "r"), ("选择让他离开，想看看其他人如何反应", "s")], "START"),
    ]),
    ("读图还是看面板", "选择先用哪种虚构战棋界面", [
        ("林地第一眼", "林地图刚展开，画面满是断木。你先看哪边？",
         [("先把眼前那片树林和小溪扫一遍", "w"), ("先看右边头像，确认轮到哪些人", "navigation_information_review")], "FOREST"),
        ("状态栏两列", "鼠标停在棋子上，左边有技能和属性图标。你先看哪？",
         [("读技能名和等级，认出两项常见的", "c"), ("先看下半截属性表，弄懂各图标含义", "navigation_information_review")], "FOREST"),
        ("镇郊颜色格", "镇郊里选中棋子，木屋旁冒出几圈彩格。你先看什么？",
         [("看彩格铺出多大一块，再回来读菜单", "p"), ("先看草地和屋子的布景，想知道这是什么地方", "a")], "FARM"),
    ]),
    ("这一章先做什么", "分配章间资金或地图时间", [
        ("城镇箱子", "艾狄肯镇那关还有个宝箱，离过关只差一点。你选什么？",
         [("先开宝箱，再结束这一关", "c"), ("不为箱子多花回合，接着看下一段", "q")], "CHEST"),
        ("章间预算", "军用资金攒出一笔，你想先看哪儿？",
         [("去交易，看看能给老队员换件什么", "b"), ("先留着，下一章看清需要再花", "management_status_review")], "HOME"),
        ("预定出场人数", "章间右上角写着下关可出几人，你先做什么？",
         [("按这个人数打开军备，检查几位常用人物", "management_status_review"), ("先把没读的对谈打开，决定这次最想带谁", "r")], "HOME"),
    ]),
    ("为下一幕做准备", "调整游戏信息与熟悉度", [
        ("冷却几回合", "新技能写着自己的冷却回合，你先怎么决定要不要升？",
         [("读完冷却和范围，再决定给不给勋章", "p"), ("先留勋章，实际用几回再回来选", "t")], "SKILL"),
        ("队员永续成长", "想把一位熟悉的人练起来，你这次先改什么？",
         [("把他一直用的技能提高一级", "g"), ("给他扩装备栏，想试个不同搭配", "b")], "DEV"),
        ("重开故事线", "重开一档又回到最早的对谈，你会怎么选？",
         [("选一项以前没点过的，看看是谁留下", "w"), ("重走原来的选择，把喜欢的队伍留住", "r")], "CN"),
    ]),
    ("今天就玩到哪", "给一次游玩设定收尾点", [
        ("章间记录", "退游戏前停在章间菜单，你现在想做什么？",
         [("先点记录，把进度留在这儿", "game_recording"), ("把一段没读的对谈看完，再退出", "s")], "HOME"),
        ("回标题看画", "刚看完一幕新 CG，你下一步做什么？",
         [("回标题看看这张图有没有进图鉴", "c"), ("留在这条线上，把下一段剧情接起来", "s")], "CG"),
        ("通关后留在故事还是试挑战", "结局看完，从菜单回来更有兴致做哪件？",
         [("试通关后开放的挑战", "k"), ("从序章重开，看看没走过的人物线", "s")], "CN"),
    ]),
    ("最记得哪种关系", "回顾跟不同角色同行时印象", [
        ("席勒的变化", "还记得楔子后加入的席勒吗？你更惦记什么？",
         [("他后来愿不愿意和大家接着走", "r"), ("他这条线怎么接到玺烈城那场戏", "s")], "START"),
        ("港都的新人", "回想港都进队的新面孔，你更在意哪一点？",
         [("队伍里突然出现个能聊出不同观点的人", "r"), ("以前的选择一路累积，把不同的人带来", "s")], "LATER"),
        ("开头二选一", "贝菲砦后分开行动，你后来最常想起什么？",
         [("少了一个熟面孔后，队里的感觉马上就变了", "r"), ("很想知道当时选另一个会接上什么故事", "w")], "START"),
    ]),
    ("画面里的耶尔希雅", "回想像素地图、立绘和章间大地图", [
        ("石街细节", "回想灰色石街，你记住什么多些？",
         [("屋顶跟石墙挤得很近，配色很统一", "a"), ("一条条巷子露出来，想看看各处长什么样", "w")], "STREET"),
        ("荒林色次", "忘了关卡名但还记得林地。你脑中先浮现哪一处？",
         [("地上的树桩和溪水", "a"), ("小棋子站在树林里，画面一下变得很大", "r")], "FOREST"),
        ("选人物看屏幕", "还记得章间选人物时，你爱看哪里？",
         [("右边的大立绘，和地图上小人是两种感觉", "a"), ("左边的人脸一个个补进来，能记住谁来过", "c")], "ROSTER"),
    ]),
    ("哪里体现进步", "回顾授勋、政务和队伍成长", [
        ("技能升上去", "想起一次技能精研，你为什么觉得值？",
         [("以前跟不上那几回合，后来用起来有数了", "t"), ("看到熟悉角色多了新本事，我想接着养", "g")], "MEDAL"),
        ("支持度涨起来", "做成一项政务时，你容易因为什么满足？",
         [("人物的安排产生了我想要的结果", "y"), ("商店又多了东西，有新内容可以翻", "c")], "DEV"),
        ("小地图基本功", "在早期小图里渐渐顺手，你记得最清楚的是什么？",
         [("终于读懂了技能冷却和状态提示", "p"), ("已经能跟上角色轮流行动的节奏", "t")], "DEV"),
    ]),
    ("为什么还会开", "回顾最想再看的内容", [
        ("找一张没见过的画", "关了游戏再回想，你为什么想补一张 CG？",
         [("还有几段没看的人物故事", "s"), ("想把这条线漏掉的画填进图鉴", "c")], "CG"),
        ("出场名单换了", "假如再玩一遍，哪种变化让你觉得这一档值得？",
         [("能和上次没同行的角色多见几面", "r"), ("同一个地方这回接出了全新的剧情", "w")], "CN"),
        ("授勋玩法留人", "如果朋友问你《辉灭》哪部分最耐玩，你会先提什么？",
         [("授勋怎么把几个喜欢的人逐步养起来", "g"), ("政务人选怎么改变队伍和后面能拿到的东西", "y")], "DEV"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'ELSIAWARS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'ELSIAWAR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="用 Steam 2298570 对应原版。部分角色与地图由走过的剧情分支决定，未玩到可换同题位的早期或常规场景。对话问题取虚构人物关系和演出，不含现实战术。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="elsiawarsteam", title="辉灭 Elsia War", game_ids=["steam-2298570"],
    scope="SRG 工作室原生 Windows 正式单人本体的耶尔希雅故事、政务、授勋和像素地图。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "繁中正式名《輝滅 Elsia War》，简中正式名《辉灭 Elsia War》。题干不整句搬录游戏对话，短写已核实的分支选项。",
    ],
    modes=[dict(id='default', label="辉灭 Elsia War · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
