"""《混沌银河》首代 Steam Windows 正式本体独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CHAOSGX1_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 原版简体商店 · 混沌银河",
           "https://store.steampowered.com/app/1184840/Chaos_Galaxy/?l=schinese",
           "Han Zhiyu 开发，ChaosGalaxyStudio 与 2P Games 发行的原生 Windows 单人 Steam 1184840，2020-06-16 发售，简繁中界面和字幕。",
           "不是 1537910 或混沌宙域。"),
    source("FACTIONS", "Steam 官方本体 · 14个势力",
           "https://store.steampowered.com/app/1184840/Chaos_Galaxy/?l=schinese",
           "游戏围绕第一次异形冲击后的银河，四大帝国舰队、商会、墨子教团和智械等可选；势力有独立政策、事件、外观及结局。",
           "不把异形冲击当作可选势力。"),
    source("GAME", "韩之昱正式公告 · 完整版",
           "https://steamcommunity.com/app/1184840/announcements/?l=schinese",
           "一代加入宇宙航路和专属旗舰；1.13加入额外金钱和物资的新手模式，1.20加入手柄操作。续作建筑体系和可选异形另列。",
           "只使用现版面板，无需网络对局。"),
    source("ECON", "韩之昱开发日志 · 经济系统",
           "https://cowlevel.net/article/2046539",
           "商业产游戏内金钱，工业产物资；每个战略回合按月结算，民忠、国策与指挥官属性会改变收益。",
           "和正式版图表复核，无现实管理指导。"),
    source("GOV", "3DM 转载小魂实玩 · 行星和人事",
           "https://www.3dmgame.com/gl/3809447.html",
           "行星面板可查商业、工业、开发上限、民忠和特征；可任命太守，行政能力改变发展，人物资料有经验、称号及属性。",
           "用正式版兼有的系统，不写固定收益或武器性能。", "firsthand"),
    source("DIP", "3DM 官方实玩教程 · 东海舰队",
           "https://www.3dmgame.com/gl/3809453.html",
           "以东海舰队作例，红阳被称为东海女王；可在势力外交查关系、向朝廷提供或请求虚拟资源。人事任免与年度会议、每月情报可从界面查看。",
           "只写送资源、看消息与选择面板，不写任何战时外交行动。"),
    source("POLICY", "Steam 正式版玩家实玩 · 政策与收入",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2202048730",
           "Steam 版可优先投入贸易或工业与发展政策，各势力有独立政策线。南洋商会、北天舰队、东银河贸易公司的开局差异可见。",
           "仅使用管理部分，忽略攻略中的战斗做法。", "firsthand"),
    source("TRAITS", "3DM 发行期资料 · 行星特征实拍",
           "https://www.3dmgame.com/gl/3809454.html",
           "蔚州和珊瑚湾是矿业要地，顺州是商业要地；北天、西凉等势力的其他可见行星也有特征。",
           "这些例题限定在地图可查或行星已在手，不断言一律初始获得。", "firsthand"),
    source("PERSONNEL", "韩之昱 2020-01 开发日志 · 正式界面与画风",
           "https://cowlevel.net/article/2092569",
           "正式版增画像素角色，用在会议和事件；帝国、商人、沙海等有不同议事厅；在野角色、小地图、行星特征和太守已做。",
           "只用正式版已实装并与商店交叉印证。"),
    source("NORTH", "3DM 图文实拍 · 北天舰队人物",
           "https://www.3dmgame.com/gl/3807871.html",
           "李成松是北天舰队领袖；硬壳是从墨子教团来的情报机器人和该队指挥官。",
           "使用图鉴背景及人物立绘。", "firsthand"),
    source("MOZI", "3DM 图文实拍 · 墨子教团人物",
           "https://www.3dmgame.com/gl/3807896.html",
           "禽德是墨子教团的巨子和工程师，腹胜是使用机械部件改造自己的教团长老。",
           "只看人物设定和外观，不讲实际技术。", "firsthand"),
    source("ARCHIVE", "3DM 实玩界面 · 图鉴、外交地图与回合",
           "https://www.3dmgame.com/gl/3809447.html",
           "主菜单有读档、图鉴（角色、兵种、事件）；外交地图按关系显示不同颜色，星图有舰队状态可查。",
           "题目只用档案和游戏内菜单查看。", "firsthand"),
    source("ENDINGS", "Steam 1184840 成就 · 势力、历史事件",
           "https://steamcommunity.com/stats/1184840/achievements",
           "势力事件、银河统一和以附属势力通关等有原生 PC 成就；活动发生取决于所玩分支。",
           "题面不假定每个人看过同一结局。"),
    source("EPIC", "同作品 PC 官方发行页 · 独立版本",
           "https://store.epicgames.com/p/chaos-galaxy-a33dac?lang=zh-CN",
           "官方产品页对应首代 Windows，确认教团、商会、帝国四舰队等及国策树与像素呈现。",
           "不引用其他商店的体验或联网功能。"),
]


GROUPS = [
    ("开档先选哪个势力", "看玩家重视熟悉框架、开局难度还是阵营故事", [
        ("选势力第一眼", "第一次选阵营，你会先打开谁的介绍？",
         [("北天舰队，想看看帝国舰队的来历", "s"), ("南洋商会，想看看商会怎么发展", "y")], "FACTIONS POLICY"),
        ("开始战役的开关", "开档时看到新手模式，你打算怎么选？",
         [("开启，多点资源来熟悉面板", "t"), ("按普通资源开局，看看自己能经营成什么样", "k")], "GAME"),
        ("想开一个新档", "玩了一阵东海舰队后，另开档想去哪里？",
         [("留在东海，试试不同的开局选择", "i"), ("去墨子教团，看看没玩过的事件", "w")], "FACTIONS DIP MOZI"),
    ]),
    ("把开发留给什么", "看玩家在行星工业、民忠和商业之间的偏好", [
        ("星球两条开发项", "一个行星商业和工业都还能升，这个月先选哪个？",
         [("促进商业，让月结多点金钱", "y"), ("发展工业，给国库多存些物资", "g")], "ECON GOV"),
        ("顺州和蔚州", "顺州和蔚州都在手，钱只够开发一处。先做什么？",
         [("去顺州，把商业值升一升", "y"), ("去蔚州，发展工业", "b")], "TRAITS GOV"),
        ("民忠降下去", "某颗星球的民忠下来了，工业也还没升满。先做什么？",
         [("先用内政安抚民心", "y"), ("接着做原本计划的工业开发", "g")], "DIP GOV ECON"),
    ]),
    ("打开人事任免", "问玩家怎么用角色属性、技能和故事", [
        ("缺个太守", "有颗行星还没设太守，两个候选人都能任命。先看什么？",
         [("看谁的行政配得上这个星球", "b"), ("先看履历，选喜欢的提督", "r")], "GOV PERSONNEL"),
        ("提督新添一颗星", "提督升星了，能力也能新选。你怎么挑？",
         [("选能继续补他原本长处的", "g"), ("想试个没用过的技能", "i")], "FACTIONS GOV"),
        ("新进的在野角色", "录用一位在野指挥官后，你先准备做什么？",
         [("打开图鉴，看他原本在哪一边", "s"), ("先看行政面板，有没有位置合适", "management_status_review")], "PERSONNEL GOV ARCHIVE"),
    ]),
    ("看关系与朝廷的消息", "观察玩家在游戏内互助、资源和关系面板间的侧重", [
        ("东海和帝国朝廷", "玩东海时库里有余钱，朝廷的外交窗口也开着。你怎么花？",
         [("给朝廷一些钱，维持双方关系", "o"), ("留作东海下一轮的行星内政", "y")], "DIP ECON"),
        ("手里短了物资", "物资栏快空了，你正好有可以交涉的关系。下一步怎么选？",
         [("在游戏外交里请求一些物资", "o"), ("回行星面板，先挪预算补工业", "b")], "DIP GOV ECON"),
        ("外交地图几种颜色", "打开外交地图，你先指到哪一块？",
         [("先看友方有哪些星球，认一下位置", "navigation_information_review"), ("先点一块中立区，看势力资料", "w")], "ARCHIVE FACTIONS"),
    ]),
    ("每回合看哪一屏", "看玩家关注地图还是账目及新事件", [
        ("月结出来", "一个月结算结束，你会先看什么？",
         [("看国库金钱、物资比上个月多了多少", "management_status_review"), ("先读新出现的剧情消息", "s")], "ECON DIP"),
        ("点回宇宙星图", "手上星球变多后，你回星图先看哪里？",
         [("从小地图扫一眼全区位置", "navigation_information_review"), ("点回最常管的那颗星，继续开发", "y")], "PERSONNEL GAME GOV"),
        ("新开视线范围", "开局看到星点间的航路，你会先做什么？",
         [("先沿着图上的线认认邻近星球", "w"), ("先去行星列表看自己的资源", "management_status_review")], "GAME GOV"),
    ]),
    ("势力决策现在点什么", "看玩家偏好眼前经营、研究选项与尝试", [
        ("决策栏亮起来", "有足够的钱开始一项势力决策，你先找哪类？",
         [("找能让游戏内经济好起来的", "y"), ("看哪项能开一条新的发展分支", "i")], "POLICY GOV"),
        ("该不该攒一个月", "预算只够开发一颗星球，或者推进一项势力决策。怎么花？",
         [("先让这颗星的收入好起来", "g"), ("先推进决策，看后面的选项", "b")], "ECON POLICY"),
        ("想认识另一棵树", "换了新势力以后，进第一回合先看什么？",
         [("先翻它和旧阵营不一样的决策树", "b"), ("先点开地图认识新起点", "w")], "FACTIONS POLICY GAME"),
    ]),
    ("在会议和图鉴之间", "看玩家愿意先查资料、听故事还是推进", [
        ("第一次年度会议", "第一次开年度会议，界面出现几个议题。你先看什么？",
         [("把提议的条件读一遍", "p"), ("先看看是哪些人物在说话", "r")], "DIP PERSONNEL"),
        ("读档还是翻图鉴", "主菜单里有旧档也有图鉴，只有一点时间。先开哪项？",
         [("读档，继续处理上回的行星", "q"), ("翻图鉴看看新开的事件或人物", "c")], "ARCHIVE"),
        ("图鉴多了一条记录", "图鉴刚亮出一段新事件，你接下来怎么做？",
         [("先点开，把文字看完", "s"), ("等这月内政做完再集中翻", "y")], "ARCHIVE DIP"),
    ]),
    ("管理盘面的小决定", "看玩家习惯记成本、留存进度或试不同设置", [
        ("太守带来的变化", "新太守刚到任，有行星能继续开发。你先做什么？",
         [("看看人物和星球的加成能怎么配", "b"), ("先按熟悉的方式做一个月，再去对比", "t")], "ECON GOV"),
        ("开档停在设置页", "新版既能用手柄也能用鼠标，你先用哪个？",
         [("用鼠标，翻菜单比较熟", "navigation_information_review"), ("试用手柄，看看星图能不能用顺", "t")], "GAME ARCHIVE"),
        ("还有一件事没做", "这个月钱花得差不多了，你准备何时结束回合？",
         [("先看一眼这月剩下的收入和库存", "management_status_review"), ("结束回合，看看会发生什么事件", "s")], "ECON DIP"),
    ]),
    ("这片银河的面孔", "回看玩家最留意的画面、人物和时代", [
        ("两种议事厅", "如果见过两个势力的议事厅，你最容易记住什么？",
         [("商会与帝国一眼能分开的布置", "a"), ("同一张银河图上各有想法的人", "s")], "PERSONNEL FACTIONS"),
        ("看见东海女王", "第一次见到东海提督红阳，你对哪一处印象深？",
         [("立绘和她在地图里的像素小人", "a"), ("为什么帝国里有人叫她东海女王", "s")], "DIP PERSONNEL"),
        ("开档的银河地图", "初看银河大地图时，什么让你想多停一会？",
         [("想看各个行星摆在什么位置", "w"), ("想看看皇帝死后各势力会走向哪里", "s")], "GAME FACTIONS"),
    ]),
    ("玩过的势力与人物", "回看角色背景、游戏身份与进程", [
        ("李成松和硬壳", "玩北天时，哪个人物细节更让你记得？",
         [("李成松接过了父辈留下的舰队", "s"), ("硬壳来自墨子教团，却在北天任职", "r")], "NORTH"),
        ("墨子教团的像素风", "看过墨子教团的角色以后，你对什么更有印象？",
         [("禽德和腹胜截然不同的角色造型", "a"), ("工程师和机械长老一起出现的设定", "r")], "MOZI PERSONNEL"),
        ("去看下一段结局", "如果打过一个阵营的结局，下一档更想看什么？",
         [("沿原来的势力看看还有什么故事", "s"), ("换个派系，认识完全不同的人", "w")], "FACTIONS ENDINGS"),
    ]),
    ("养出一颗星球的成就感", "回看玩家把月结、开发或人员变化视作进步", [
        ("账本慢慢好起来", "回想刚开始管理行星时，哪些变化让你想继续玩？",
         [("物资终于开始稳定增加", "y"), ("能看出哪几颗星逐渐各有所长", "b")], "ECON GOV"),
        ("一颗星有自己的性格", "看过几个行星特征之后，你喜欢哪一点？",
         [("每颗星适合做的事都能分得开", "b"), ("地点不再只是地图上的小圆点", "w")], "TRAITS GOV"),
        ("人事页前后对照", "回看人事任免里自己的提督，你更喜欢哪种变化？",
         [("看着从第一月就用的人一直成长", "g"), ("后来选的新技能正好跟内政搭上", "b")], "GOV FACTIONS"),
    ]),
    ("图鉴与自己的这一档", "回看信息记录、收集目标和下档准备", [
        ("第一次翻开图鉴", "图鉴里同时有角色和事件，你最喜欢翻哪类？",
         [("角色条目，找自己没碰过的人", "c"), ("事件条目，串起银河后来发生的事", "s")], "ARCHIVE FACTIONS"),
        ("记一段有意思的开局", "回想自己第一档，你最想记下什么？",
         [("开头在星图上走过哪些地方", "game_recording"), ("先做内政以后看见的成果", "g")], "GAME ECON"),
        ("多看几个势力", "看过几种势力的选择，你更想多做哪件事？",
         [("把自己感兴趣的派系资料补齐", "c"), ("换一套决策树，看看能不能玩成另一种节奏", "i")], "POLICY ARCHIVE FACTIONS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CHAOSGX1S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CHAOSGX1_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家喜欢这款银河游戏的哪些部分。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="chaosgalaxysteam", title="混沌银河", game_ids=["steam-1184840"],
    scope="韩之昱 2020 年发行的一代《混沌银河》，用于原生 Windows 简中正式本体，包括 1.20 已实装内容。情境集中在星图、内政、外交界面、图鉴和虚构人物故事。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "简体官方名《混沌银河》，繁体《混沌銀河》，英文 Chaos Galaxy。2020-06-16 Steam 正式 Windows 版。",
        "同名系列《混沌银河2》（1537910）和前传、后续作品为独立项目。本体无续作的异形可选派系和行星建筑系统。",
        "特有势力、事件与通关回顾同槽可换一般开局或内政情境。",
    ],
    modes=[dict(id='default', label="混沌银河 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
