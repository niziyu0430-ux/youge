"""Steam Windows《真・三国无双７ Empires》专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DW8EMP_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "光荣特库摩 Steam 本体资料",
           "https://store.steampowered.com/app/322520/?l=schinese",
           "发布日、Windows、同屏、本体商品及支持繁中。",
           "版本独立于正传或编号 8 的亚洲版帝国。"),
    source("EDIT", "光荣特库摩 繁中编辑专题",
           "https://www.gamecity.com.tw/smusou7e/mode-editmode.html",
           "可编辑武将、兵服、军马、军旗和自定势力剧本，旗帜出现于军略背景。",
           "排除旧主机数据继承。"),
    source("SCEN", "Steam Windows 官方手册 自建军团与剧本",
           "https://cdn.akamai.steamstatic.com/steam/apps/322520/manuals/Steam_DW8Emp_EN.pdf?t=1687156143#page=21",
           "自建军团 10 个武将上限、在 A Gathering of Heroes 登场、自建疆域与文本、推荐武将。",
           "只采用本地保存和游玩。"),
    source("EMPIRE", "光荣特库摩 争霸模式繁中专题",
           "https://www.gamecity.com.tw/smusou7e/mode-souhamode.html",
           "势力分布、武将职位、军议三项目标上限、军略、在地委托与君主交接。",
           "只取虚构游戏决策。"),
    source("LIFE", "Steam 官方手册 结局与生涯",
           "https://cdn.akamai.steamstatic.com/steam/apps/322520/manuals/Steam_DW8Emp_EN.pdf#page=10",
           "称号、人生阅历、下一档自建角色表现、子女成年加入。",
           "生涯按已发生游戏事件提问。"),
    source("POL", "Steam 官方手册 军略与设施",
           "https://cdn.akamai.steamstatic.com/steam/apps/322520/manuals/Steam_DW8Emp_EN.pdf#page=12",
           "个人资料、地区资料、城市市场/学问所/道具店、军略每月一次、个人和友军资料。",
           "只写可视菜单和游戏项目。"),
    source("MENU", "Steam 官方手册 游戏模式、存档和鉴赏",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/322520/manuals/Steam_DW8Emp_EN.pdf?t=1748480092#page=2",
           "本地自由、争霸、鉴赏原创年表、快速档和普通档。",
           "不要求在线。"),
    source("FEATURE", "光荣特库摩 繁体产品目录",
           "https://www.gamecity.com.tw/products/products/ee/Rlsmusou7e.htm",
           "武将成长、结婚、生子、君主引退和继承，丰富的外观与剧本。",
           "与 Steam 手册双核本体系统。"),
]


GROUPS = [
    ("先做哪种剧本", "在本体历史剧本和架空创作中安排", [
        ("编辑局从哪起", "打开剧本编辑，你想给自己的三国先定什么？",
         [("先决定地图哪些城属于谁", "y"), ("先给剧本取名，写一句开场", "s")], "SCEN"),
        ("选一个开局推荐", "自己的剧本排好了，想先标哪位推荐武将？",
         [("让最能代表这段故事的人排在前面", "r"), ("推荐一个最少人点过的角色", "i")], "SCEN"),
        ("原来的地图先看", "刚选中黄巾之乱的剧本，你最先看什么？",
         [("看各家起始版图，再考虑选谁", "navigation_information_review"), ("去武将列表，看看这年哪些人登场", "c")], "EMPIRE"),
    ]),
    ("自己的队伍长什么样", "定本地版的旗、马、士兵", [
        ("旗帜的图案", "做军旗时，图样和底色都能改。你会先选什么？",
         [("想一个看得出是谁的印记", "r"), ("先挑底色，进军略场景也能一眼认出来", "a")], "EDIT"),
        ("给军马做外观", "马的鬃毛和体格都能改，你想先动哪里？",
         [("改鬃毛颜色，找和队伍相配的", "a"), ("改体格，想看看能做出多不同的马", "i")], "EDIT"),
        ("士兵的颜色", "自己做了一套士兵外形，你想怎么上色？",
         [("统一成跟自建军旗相近的色", "y"), ("做个和武将反差很大的颜色", "a")], "EDIT"),
    ]),
    ("把人放到哪", "按独立剧本与自建军团的真实选项取舍", [
        ("自建十人军团", "想做一支自建军团，最多能放十个武将。你怎么选？",
         [("一次挑满，想让各个人都进同一档", "c"), ("先放关系最紧的几个人，做一个小团", "o")], "SCEN"),
        ("群英同一局", "本体的 A Gathering of Heroes 会出现自创军团。你接下来想怎样玩？",
         [("自己选这支军团里的人开局", "r"), ("用另一个人开局，再看看它的发展", "i")], "SCEN"),
        ("更换剧本已有武将", "编辑剧本时多了一个自建武将。你会怎么放？",
         [("让他在一个本来没人熟悉的地方出场", "w"), ("把他放进熟悉的势力，看看他和谁最搭", "o")], "SCEN"),
    ]),
    ("军议不一样", "自己设定数月目标与身份变化", [
        ("最多三项", "军议的个人目标最多能选三项。你会怎么选？",
         [("只挑一件最想做成的", "q"), ("选满，让接下来几个月都有要做的事", "y")], "EMPIRE"),
        ("君主给的政策", "在这档当部下，军议上听到君主交代方针。你先准备什么？",
         [("看看这期个人目标有没有能先完成的", "q"), ("看自己的地位能不能提出另一个方针", "i")], "EMPIRE"),
        ("太守的地区", "这档升成太守，能对自己地区下指令。你想先打开哪边？",
         [("看领内资料，弄清现在有什么设施", "management_status_review"), ("看看自己能办的事多了哪些", "g")], "EMPIRE"),
    ]),
    ("城市与每月决定", "游戏内经营菜单和记录所需的信息", [
        ("城里的收入", "领地资料显示各处每月的收入与民心。你会先查什么？",
         [("看收入，再决定下月怎么建", "y"), ("看民心，想知道哪边需要照顾", "o")], "POL"),
        ("市场或道具店", "能安排这座城的新设施。你想先开哪一个？",
         [("建市场，留下一份每月的收入", "y"), ("建道具店，想看看多出哪些东西", "c")], "POL"),
        ("月末还做不做", "军略现在可以交流，也能直接休息到次月。你怎么结束这个月？",
         [("先交流，和这位武将把关系拉近点", "o"), ("先休息，下个月再做新安排", "pace_flexible")], "POL"),
    ]),
    ("武将这辈子如何过", "用游戏里有验证的角色生涯变化", [
        ("拿到称号", "通关前看到自己已经赚到好几个称号，你准备做什么？",
         [("去个人资料翻一下，看看这档有哪些", "c"), ("先接着走，想看结局怎么写我的生涯", "s")], "LIFE"),
        ("别家邀请", "玩到中途，游戏里另一势力邀请你过去。你倾向什么？",
         [("接受，想看看新身份能玩出什么", "i"), ("留下，把现在这一段故事走完", "r")], "EMPIRE"),
        ("成年家人", "争霸这档里孩子已经成年并加入势力。你先去看哪项？",
         [("看看新武将继承了哪些人物特点", "r"), ("翻势力名单，想想给他放在哪个位置", "y")], "LIFE"),
    ]),
    ("具体的记录方式", "挑手册确证的存档和本地切换", [
        ("快速档会覆盖", "军略页能快速存档。今天想停的时候你怎么存？",
         [("用快速档，我只想下次从这儿继续", "pace_flexible"), ("进系统另存，想保留这个阶段", "game_recording")], "MENU"),
        ("下个境况再玩", "两份争霸存档都还在玩，你今晚先读哪个？",
         [("读刚做了独立剧本的档，看发展到哪", "i"), ("接主要档，想把这名武将的故事走完", "q")], "MENU"),
        ("本地一起玩", "两个人坐一台电脑，选自由还是争霸？",
         [("自由，挑一关让两个人都选到喜欢的武将", "o"), ("争霸，继续这档刚发生的事", "s")], "MENU"),
    ]),
    ("编完再看看", "在编辑模式里完成几个独有的本地工作", [
        ("推荐人物太多", "自设剧本里推荐人物挺多。你准备怎么收尾？",
         [("只留两三个最像剧本主角的人", "r"), ("保留多几位，开档时好试不同身份", "i")], "SCEN"),
        ("同名不同版", "想把自己的剧本做一版变化。你先调整什么？",
         [("改地盘和君主，把地图摆出另一种开局", "y"), ("先改标题和说明，把故事的出发点讲清", "s")], "SCEN"),
        ("同队旗与马", "自创军团的姓名列表录完了，外观还没有定，你先做什么？",
         [("定军旗，把大家用一面旗连起来", "o"), ("定军马外形，想让这个队伍马上好认", "a")], "EDIT"),
    ]),
    ("自写剧本有哪里好玩", "从真实地图设定和未来回放中回忆", [
        ("自己写的开场", "做过原创剧本后，哪件事你更愿意再试？",
         [("让不同时期的人在同一个剧本相遇", "i"), ("把原三国里我最关心的那段认真拼出来", "s")], "EDIT"),
        ("旗出现在背景", "第一次在军略场景看见自己做的旗。回想时你更在意什么？",
         [("那一眼能认出颜色和花纹", "a"), ("看到自己取名的部队确实出现在这档", "r")], "EDIT"),
        ("做过的马", "做过军马后，哪个细节更愿意继续试？",
         [("换个不同的本体名马当外观底子", "c"), ("用这匹熟马再换一种鬃毛颜色", "a")], "EDIT"),
    ]),
    ("自己的结局怎么记", "回想原创年表、系统生涯和继任", [
        ("原创年表", "通完争霸，在鉴赏看到按你这一档生成的年表。你最想看什么？",
         [("回查有几次决定改变了整个经过", "game_recording"), ("沿着时间看几位最喜欢的人后来怎样了", "s")], "MENU"),
        ("下档变成NPC", "自建武将这次以 NPC 登场，能沿用上一档体现出的生涯。你想记住什么？",
         [("知道以前自己做过的选择会留下来", "s"), ("想让下一位自建武将走个完全不同的人生", "i")], "LIFE"),
        ("君主交接", "玩到过君主退休和继任的戏，你记得什么？",
         [("对角色来说，身份忽然变了", "r"), ("同个势力的故事继续交到别人手上", "s")], "FEATURE"),
    ]),
    ("玩过几局之后", "回想收集、官位和当地委托", [
        ("称号的意义", "已经解锁不同称号后，哪种感受让你想再玩？",
         [("翻资料看哪些称号还有空白", "c"), ("再演一位处事完全不同的武将", "r")], "LIFE"),
        ("一次小委托", "争霸接过一些地区委托，你最容易记住什么？",
         [("最初是在哪里接到的", "w"), ("任务完成后见到原来的人", "o")], "EMPIRE"),
        ("地区民心", "看到几个地区的民心表现过后，你回顾什么更多？",
         [("城市数据，想知道自己管理得怎么样", "management_status_review"), ("一路在这个势力认识的人和改变", "s")], "POL"),
    ]),
    ("什么值得留存", "回看人物与多人、架空和历史开局", [
        ("家里多了一个人", "玩到子女长大加入势力后，你更记得什么？",
         [("从出生到进入名单这段时间感", "g"), ("家里两代人逐渐成了同一段故事", "s")], "LIFE"),
        ("自由分屏那局", "和朋友用本地分屏玩自由时，最难忘哪一刻？",
         [("互相挑了平时不会用的人", "i"), ("在同一个画面玩到最后", "o")], "MENU"),
        ("自建和赤壁", "玩过赤壁历史开局，也玩过自己编的剧本，你更想留一个什么档？",
         [("自己编的，想保住这套原创的人和地盘", "i"), ("赤壁，想回去看那段熟悉历史在我这档怎么走", "s")], "EMPIRE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DW8EMPS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DW8EMP_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="以本地争霸与自由模式、编辑原创新军旗及剧本、本作的生涯、鉴赏年表和游戏政务菜单为题材。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="dw8empiressteam", title="真・三国无双７ Empires", game_ids=["steam-322520"],
    scope="2015 Steam Windows 原生正式本体。繁中名《真・三國無雙７ Empires》，英文 DYNASTY WARRIORS 8 Empires。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "默认官方繁中可用，问卷用简中；A Gathering of Heroes 题保留英语定位原本剧本。",
        "采用 322520 Steam 版手册核实，本体不使用其他作的散步、同伴摄影、衣物叠穿或其他平台导入。",
    ],
    modes=[dict(id='default', label="真・三国无双７ Empires · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
