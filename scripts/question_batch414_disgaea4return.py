"""《魔界战记DISGAEA４Return》Steam Windows Complete+ 版独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'DISGAEA4R_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("TITLE", "Steam 简体官方条目",
           "https://store.steampowered.com/app/1233880/?l=schinese",
           "原生 Windows、本体 2020-09-10、支持简体与繁体，Steam 简中名及本体选择。",
           "另有画集与其他代合售。"),
    source("EDITION", "Steam 英文 Complete+ 官方条目",
           "https://store.steampowered.com/app/1233880/Disgaea_4_Complete/",
           "同一 1233880 英文名为 Disgaea 4 Complete+，包含额外剧情和更多角色。",
           "额外章节需游戏内条件，采用单人功能。"),
    source("PLOT", "日本一官方 Return 剧情页",
           "https://disgaea.jp/sp/4return/story.html",
           "吸血鬼是新手普利尼的教官，原本约好了发沙丁鱼。普利尼突然失踪，引出魔界政腐与主线。",
           "从角色和剧情的角度回顾。"),
    source("CAST", "NIS America PC 官方宣传与日本一故事",
           "https://www.youtube.com/watch?v=kebYZ0tEQhw",
           "原生PC宣传确认瓦尔巴特杰从暴君到普利尼教官。主要角色与Return版官方剧情对应。",
           "用人物对白与角色安排，避开外部操作。"),
    source("STAGES", "Steam PC 正式版实录",
           "https://www.youtube.com/watch?v=LQlPRUX4j7A",
           "第一部分开局章节、基地、关卡内地图与地形效果，跟完整版本系统相校。",
           "不采用速通代码。", "firsthand"),
    source("GEO", "Return 官方基础系统",
           "https://disgaea.jp/sp/4return/system.html",
           "格子地图、角色堆塔、移动指令和彩色地形板效果，角色专属技能有独特动画。",
           "只问游戏内虚构方格与界面。"),
    source("FUSE", "NIS America Complete+ 正式版游戏系统",
           "https://www.nisamerica.com/disgaea/d4-complete/system/",
           "魔物合体会变大；魔变换让魔物暂时改变造型、传递能力并给搭档特殊技；状态可读。",
           "以已开启功能的可选回合为前提。"),
    source("HQ", "Return 官方据点 · 议会与编成",
           "https://disgaea.jp/sp/4return/system.html",
           "据点可创角色，选战士、僧侣、魔法师和魔物；战举事务所可把邪标记放在区域，议案可开放商店项目或新职业。",
           "只问游戏菜单与资源分配。"),
    source("ITEM", "Return 官方 · 道具界和角色界",
           "https://disgaea.jp/sp/4return/system.html",
           "道具内部有迷宫，按层加强；角色界可以养成常规升级无法给到的能力。",
           "仅在设施已开启时回答。"),
    source("TOGGLE", "Steam 简体实玩 · 作弊屋与纯灵",
           "https://steamcommunity.com/sharedfiles/filedetails/?id=2458470998",
           "主线议会通过后解锁作弊屋，可调经验、玛那和钱的分配；本体道具界实玩确认纯灵管理。",
           "作弊屋是官方游戏内设施，不诉诸外部功能。", "firsthand"),
    source("EXTRAUI", "Return 官方 · 纯灵仓库、外观与事件重看",
           "https://disgaea.jp/sp/4return/system.html",
           "纯灵可在仓库管理，同类装备可换已有造型，可用事件鉴赏设施重看剧情和每章预告。",
           "解锁条件按题面给出。"),
    source("SIDESTORY", "Return 官方 · 时间跳跃篇与额外剧情",
           "https://disgaea.jp/sp/4return/story.html",
           "风祭风花与死亡子到过去，能重看主角和阿尔蒂娜初遇；Steam 实录证实完整版本有风花姐妹篇。",
           "不要求另购；替换有早期主线情境。"),
    source("CHECK", "Steam 1233880 本体成就",
           "https://steamcommunity.com/stats/1233880/achievements",
           "有开篇、道具界楼层、稀有道具、回忆篇、额外角色及其他本地剧情成就。",
           "玩家偏好题不要求达成成就。"),
    source("EXPLAY", "Complete+ 全流程与姐妹篇录屏",
           "https://www.bilibili.com/video/BV1qP4y1V7GZ/",
           "录屏分期列有风祭姐妹篇、回忆段落和据点外的额外关。",
           "仅用于成品的一般本地内容。", "firsthand"),
]


GROUPS = [
    ("在地狱据点做准备", "问玩家是先购置、组队，还是去看下一段故事", [
        ("普利尼教官的第一站", "刚过普利尼的开场教学，回到地狱据点。你做什么？",
         [("先看看商店里有什么", "management_status_review"), ("先去选下一张主线地图", "q")], "PLOT HQ STAGES"),
        ("据点多一次编成", "能创建新角色了，你想先补哪个位置？",
         [("加个僧侣，专门负责回复", "y"), ("加个魔法师，多试几种咒术", "b")], "HQ STAGES"),
        ("去下一关前", "据点的关卡入口已经开了，你通常先进哪一页？",
         [("先看现在的队员谁有新技能", "b"), ("先到关卡列表看看下一关", "w")], "GEO HQ STAGES"),
    ]),
    ("遇到会变的格子", "看玩家通过场上说明、试做和路线选择处理格子机关", [
        ("颜色各不相同", "地图上出现好几种彩色地形格，你先做什么？",
         [("看看每种格子写着什么效果", "navigation_information_review"), ("先去无色格上走走，等用到再看", "pace_flexible")], "GEO STAGES"),
        ("图上的魔界方块", "眼前有能移动的彩色方块，你怎么弄懂它？",
         [("先看它影响哪些同色格", "p"), ("先试着换到另一个颜色上", "i")], "GEO"),
        ("队员叠起一座塔", "地图有高台，下面也有路。你想怎么过去？",
         [("让队员叠塔，试试游戏里的抛投", "i"), ("走低处，看看怎么绕上去", "w")], "GEO STAGES"),
    ]),
    ("点开两个养成入口", "看玩家更想整备现有装备还是继续培养队员", [
        ("道具界挑哪件", "道具界刚开，你先选常穿的装备还是备用的？",
         [("拿最常穿的那件先练几层", "g"), ("用备用装备，先熟悉道具界", "t")], "ITEM CHECK"),
        ("角色界还是练级", "已经能去角色界，你想怎么养现在的队员？",
         [("进角色界看看能补什么", "b"), ("重玩熟悉的关卡再升几级", "g")], "ITEM GEO"),
        ("商店换新货", "据点商店上新了，手里还攒着钱。你会怎么用？",
         [("挑件刚刷出来的装备", "f"), ("留着钱，先用这套完成下一关", "y")], "HQ STAGES"),
    ]),
    ("在议会和战举事务所之间", "问玩家倾向改变据点系统还是动手调整自己的队伍", [
        ("第一张议案", "议会的商店和职业议案都能提，你先选哪项？",
         [("先开新职业，想多建一种队员", "i"), ("先把商店等级开高一点", "y")], "HQ"),
        ("邪标记划到谁", "战举事务所的邪标记刚能放，你想把效果给谁？",
         [("先配给长期用的队员", "g"), ("试配给新来的角色看看", "b")], "HQ"),
        ("审批以后就出发", "刚通过一项议案，你想先去哪里？",
         [("回到据点先看看新开的功能", "f"), ("先推新主线关卡", "q")], "HQ STAGES"),
    ]),
    ("想给魔物安排什么", "问玩家使用魔变换、合体或普通队友的偏好", [
        ("首次可魔变换", "带着有魔变换的魔物出场，接下来你想做什么？",
         [("先试试看它变了以后有什么新技能", "i"), ("让魔物照原样留在队里", "r")], "FUSE GEO"),
        ("两只魔物可融合", "游戏提示两只魔物能合体变大，你会怎么用？",
         [("试试合成一个大个子", "i"), ("先留两只，分别看它们的技能", "b")], "FUSE"),
        ("重新挑这队", "在据点把一只擅长魔法的魔物编进队后，你还想做什么？",
         [("和常用的角色配成新组合", "b"), ("先用它走一关熟悉的地图", "t")], "HQ GEO FUSE"),
    ]),
    ("哪种变化值得弄一下", "观察对进度效率、装备外观和战斗动画的偏好", [
        ("作弊屋第一次开", "作弊屋刚开，经验和钱都能调。你先动哪边？",
         [("往经验挪一点，让新人跟上", "g"), ("暂时把钱分多一点，留给商店", "y")], "TOGGLE HQ"),
        ("已解锁换外观", "装备数值合用，换外观也已经开了。你先做什么？",
         [("先换个喜欢的同类造型", "a"), ("保持原样，直接进下一关", "pace_flexible")], "EXTRAUI"),
        ("刚学的专属技能", "队员新学了一项专属技，你先想看什么？",
         [("实际用一次，想看完整演出", "a"), ("打开技能说明，先确认能用在哪", "management_status_review")], "GEO STAGES"),
    ]),
    ("道具怎么留", "看玩家对仓库、收藏和动手强化的取舍", [
        ("仓库能放纯灵", "已经开了纯灵仓库，你现在想做什么？",
         [("把零散的纯灵归到一起", "y"), ("直接挑件手边的道具往里探索", "w")], "EXTRAUI ITEM TOGGLE"),
        ("道具界走了几层", "第一次进道具界走了一段，出来以后你会做什么？",
         [("打开面板看看这件东西涨了多少", "f"), ("换个道具，试试另一种地图", "w")], "ITEM CHECK"),
        ("留不留最早的装备", "有了新装备，你打算怎么处理最早用的那件？",
         [("把旧件先留在物品栏", "c"), ("给用得上的另一位队员", "y")], "HQ STAGES"),
    ]),
    ("有空看哪段故事", "看玩家重点追剧情、角色间的对话或章节气氛", [
        ("刚看完一章预告", "一章结束，预告里角色又开起玩笑。你怎么继续？",
         [("接着看下一章有没有说到刚才那段", "s"), ("先回据点跟熟悉的角色聊聊", "o")], "EXTRAUI STAGES PLOT"),
        ("追看旧的一幕", "事件鉴赏屋已开，晚上只有一会时间。你想看什么？",
         [("重看普利尼教官开场", "s"), ("先回看一期印象最深的预告", "a")], "EXTRAUI PLOT"),
        ("时间跳跃篇能进", "风花和死亡子的时间跳跃篇能进了，你会怎么安排？",
         [("先看她俩碰上主角过去的事", "r"), ("继续做主线通关后手头的养成", "g")], "SIDESTORY EXPLAY EDITION"),
    ]),
    ("在笑话和约定里记住谁", "回看本作的喜剧和主线角色动机", [
        ("教官提起沙丁鱼", "回想开头普利尼教官说起沙丁鱼，你先想起什么？",
         [("他对普利尼说的那份约定", "r"), ("地狱里一本正经聊沙丁鱼的反差", "a")], "PLOT CAST"),
        ("过去的相遇", "玩过时间跳跃篇的话，最想回看哪一段？",
         [("风花和死亡子突然到了过去", "w"), ("瓦尔巴特杰初遇阿尔蒂娜", "s")], "SIDESTORY"),
        ("风花和死亡子", "看过这对姐妹相处后，哪种戏最让你记得她们？",
         [("两个人凑一起就停不住的笑话", "o"), ("她们越来越把彼此当回事", "r")], "SIDESTORY EXPLAY"),
    ]),
    ("新玩法第一次成功", "回看玩家记住的效果、探索与动画", [
        ("方块一变色", "第一次看到彩色方块改变一片格子，什么最有意思？",
         [("整片地图一下子换了颜色", "a"), ("突然理清楚哪块控制哪些格子", "p")], "GEO"),
        ("魔物成了大个子", "首次合体成功，哪一刻让你挺开心？",
         [("屏幕里一下站出一只大魔物", "a"), ("发现熟悉的角色还能玩出新形态", "i")], "FUSE"),
        ("叠塔真能走", "在格子里用过叠塔后，你最记得哪个体验？",
         [("几个角色叠得越来越高", "a"), ("本来看着过不去的地方突然能到了", "p")], "GEO STAGES"),
    ]),
    ("想把自己玩过的东西留下来", "回看玩家更重视养成过程、界面试验和收集", [
        ("第一件练出来的道具", "从道具界回来，最容易让你再玩一件的是哪点？",
         [("能把老装备多练上几层", "g"), ("每件道具里都能碰到不一样的图", "w")], "ITEM CHECK"),
        ("新职业第一次出场", "第一次创建自己的队员时，哪一点让你想继续养？",
         [("这个职业填进了队里缺的一块", "b"), ("亲手建的角色开始有自己的样子", "r")], "HQ"),
        ("看回角色清单", "从地狱据点一路玩下来，哪种变化最让你想打开角色清单？",
         [("想看看最早那批人长成什么样了", "g"), ("想看看还能多收哪些人物", "c")], "EDITION HQ STAGES"),
    ]),
    ("会回味哪一段", "区分角色演出、数据成长和记剧情的方式", [
        ("专属技的记忆", "回想这代角色的专属技能，什么更容易留下印象？",
         [("夸张的动作、表情和画面", "a"), ("不同角色在队里能做的事", "b")], "GEO CAST"),
        ("从新手到教官的队伍", "回看普利尼教官带出来的小队，你更在意什么？",
         [("最早的那些角色终于变强了", "g"), ("每一位最初是怎么加入故事的", "s")], "PLOT HQ STAGES"),
        ("回放选哪段", "如果回到据点重看剧情，你最想重播什么？",
         [("想起哪一章的预告最有意思", "a"), ("把一段没来得及听完的对白补上", "s")], "EXTRAUI PLOT"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DISGAEA4RS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DISGAEA4R_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家喜欢这款游戏里的哪些选择。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="disgaea4returnsteam", title="魔界战记DISGAEA４Return", game_ids=["steam-1233880"],
    scope="Nippon Ichi Software 的 2020 年 Steam Windows Complete+ 正式本体。只用单人剧情、据点、道具界、角色界和随本体的额外章节。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "Steam 简中名《魔界战记DISGAEA４Return》；英文商店名 Disgaea 4 Complete+。2020-09-10 发行原生 Windows 版，支持简中繁中界面与字幕。",
        "旧 PS3 版、单独画集、联网排名与分享不纳入。题面以普利尼教官的主线、完整版本内已有玩法为准。",
        "通关后章节、额外设施及深入养成题有常规本体情境可换。",
    ],
    modes=[dict(id='default', label="魔界战记DISGAEA４Return · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
