from question_authoring import SIGNALS, pack


PREFIX = "BERSERIA469"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 官方简中 Windows 本体", "https://store.steampowered.com/app/2331020/Tales_of_Berseria_Remastered/?l=schinese", "official_store", "简中正式名、标准发行、玛琪露、艾杰恩、艾蕾诺亚、薇尔贝特等正式译名。", "2026 PC 重制独立本体"),
    reference("ASIA", "万代南梦宫亚洲简中正式发售", "https://www.bandainamcoent.asia/hk-sc/news/20260226-01", "official_documentation", "02-27 Steam、密特冈德圣导王国、薇尔贝特与家人、阿托利斯、六郎和莱菲瑟特。", "Steam 本体与其它平台首发日期有时差"),
    reference("NEW", "万代南梦宫北美重制功能说明", "https://www.bandainamcoent.com/news/tales-of-berseria-remastered-whats-new", "official_documentation", "一周目 GRADE 11200、道具半价、跑速与滑板、星号距离与图标、两瓶无限用、调整亮度、设置开关、已读跳过、住宿淡出可跳过。", "全部只用已实装标准版功能"),
    reference("EU", "万代南梦宫欧洲重制功能说明", "https://en.bandainamcoent.eu/tales-of/news/whats-new-tales-of-berseria-remastered", "official_documentation", "地图快捷键、默认移动变快、新目标弹出、收藏小地图和未去区域显示。", "同一 PC 重制发行"),
    reference("PATCH", "万代南梦宫 1.0.5 正式补丁", "https://www.bandainamcoent.com/news/tales-of-berseria-remastered-patch-notes-version-1-0-5", "official_documentation", "Windows Steam v1.0.5 和 120 fps 特定问题修复。", "仅核正式 PC 版本"),
    reference("DEPOT", "Steam Windows 公版分发", "https://steamdb.info/app/2331020/depots/", "community_reference", "公开分支 23466023。", "只作版本证据"),
    reference("REPAIR", "重制本体实玩，早期修船", "https://intoindiegames.com/walkthroughs/tales-of-berseria-remastered-walkthrough-part-2-repairing-the-ship/", "firsthand_gameplay", "六郎、修船、港口、猫灵与装备强化拆解的早期教程。", "仅取游戏内界面和剧情"),
    reference("COAST", "重制版实玩，海岸、罗盘和返回迷宫入口", "https://finalboss.io/tales-of-berseria-remastered-how-to-escape-hellawes", "firsthand_gameplay", "海岸偏路的猫灵箱、莱菲瑟特与罗盘、首个无限瓶可回到当前迷宫入口。", "只取地图、物件和剧情，不复刻攻略动作"),
    reference("CORE", "重制版玩家的装备、料理和远征记录", "https://www.youtube.com/watch?v=aVywgCVd9-o", "firsthand_gameplay", "装备技能掌握、猫灵资源、海上探索和料理。", "用与正式 PC 本体成就和官方功能相符的游戏内菜单"),
    reference("CLIP", "万代南梦宫正式重制上市影像", "https://www.youtube.com/watch?v=a8U5ktw723M", "official_documentation", "本体画风、角色和剧情海港地图。", "仅用已上市重制本体"),
    reference("STEAMACH", "本体的 Steam 公共成就记录", "https://steamcommunity.com/stats/2331020/achievements/?l=schinese", "official_documentation", "角色学会技能、料理和探索的正式版成就。", "只作保留系统交叉证据"),
]


SLOTS = [
    ("新版界面显示什么", "主线星号、进入区域及目标在重制版的显示。", [
        ("海边刚出现星号和距离，边上还有一条小路。你先走哪边？", "NEW COAST",
         [("跟着星号，先到剧情地点", "q"), ("先绕去看看小路上有什么", "w")]),
        ("走到区域入口，弹出了下一张图的名字。你这时一般会？", "NEW EU",
         [("先看名字，确认这就是要去的地方", "y"), ("先进图逛逛，再决定往哪走", "w")]),
        ("看过一段剧情，新目标在屏幕上弹出来了。你先做什么？", "NEW EU",
         [("看清新目标，就顺着办下去", "q"), ("先看看这里还有没有没做的事", "c")]),
    ]),
    ("怎么用重制版跑图", "按具体地图功能选择流程，而非假设都有时间压力。", [
        ("想回港口看之前没拿的东西。路上的遇敌开关要怎么设？", "NEW REPAIR",
         [("暂时关掉，专门走一趟旧图", "c"), ("开着，顺路练一下当前装备技能", "t")]),
        ("地图能显示还没去过的区域。你第一次逛时会打开吗？", "NEW EU",
         [("开着，先弄清路是怎么接的", "y"), ("先关着，用脚一点点走出来", "w")]),
        ("夜色下看不清地图里的东西。你会回菜单调亮吗？", "NEW",
         [("会，先把草药和宝箱看清", "c"), ("保持色调，按现在的画面慢慢找", "a")]),
    ]),
    ("一周目能做的事", "GRADE 配置、原有供给与装备从一开始有实际取舍。", [
        ("一周目开场已有 11200 GRADE。你想先用哪些效果？", "NEW EU",
         [("先买自己确定需要的，边玩边调", "y"), ("先按当前设定玩，卡住了再说", "t")]),
        ("港口装备想添一件，商店半价能开。你打算怎么用？", "NEW REPAIR",
         [("开半价，给后面也留点钱", "y"), ("保持当前价，直接买眼前最缺的", "q")]),
        ("商店分类刚亮了 NEW。你有件装备的技能还没学会，先做什么？", "NEW CORE STEAMACH",
         [("看看新货有没有更想练的技能", "i"), ("先把现有装备的技能练出来", "t")]),
    ]),
    ("两类无限瓶和滑板", "确认取得和可用条件后的虚构旅行活动。", [
        ("刚拿到能无限回洞口的瓶子。洞里还有一块没看，你会？", "NEW COAST",
         [("先用瓶子回去，把现在的事办完", "q"), ("先走进去看，确认没漏东西再走", "w")]),
        ("能用无限次传送去走过的地方后，你第一趟想怎么走？", "NEW EU",
         [("去旧镇补之前没做的事", "c"), ("先继续向前，留着下次再补", "g")]),
        ("在能骑滑板的地图上，两种移动都比原版快。你先用哪个？", "NEW EU",
         [("用滑板赶去下一段", "q"), ("下板步行，顺道看图上的东西", "w")]),
    ]),
    ("收藏地图与猫灵箱", "早期海岸资源、猫灵箱、普通宝箱和探索开关。", [
        ("海岸边的猫灵箱和普通箱不在一处。你先往哪里去？", "NEW COAST",
         [("去猫灵箱，想知道会换出什么", "c"), ("先开普通箱，看有没有能用上的东西", "y")]),
        ("草药在小地图上能看出拿没拿。你会先去哪个点？", "NEW EU",
         [("绕过去补还没采的", "c"), ("先到新的区域，顺路再找", "w")]),
        ("小地图图标和大地图可以分别开关。你第一次走陌生的路怎么设？", "NEW EU",
         [("小地图留图标，边走就能看", "q"), ("只在大地图看，走路时少点提示", "a")]),
    ]),
    ("船上与城里的事", "从早期进度到已经开放的航行和养成。", [
        ("修船那段刚听到港口的人说话。旁边又有人带感叹号，你会？", "REPAIR NEW",
         [("先跟新的感叹号人物聊聊", "o"), ("跟星号把修船这件事办下去", "q")]),
        ("船上远征有结果了，你又快到主线地点。你会先看哪个？", "CORE STEAMACH ASIA",
         [("先开远征页面收结果，再派一次", "y"), ("先看前方主线，等靠岸再收", "s")]),
        ("回到早期港口，刚学会拆装备。你更想怎么理这批旧货？", "REPAIR CORE",
         [("把不打算练的先拆掉", "b"), ("留下还没学完技能的，慢慢换", "t")]),
    ]),
    ("选单、画面与声音", "按已有的工具和演出做当前决定。", [
        ("切换新场景后发现一个游戏地图键不顺手。你想何时调？", "NEW EU",
         [("现在进控制设置改地图键", "y"), ("先按原键把这段走完", "t")]),
        ("熟悉的旅馆那段淡出又开始了。你会用新增的跳过吗？", "NEW",
         [("跳过，尽快回到能动的时候", "q"), ("让它完整过去，想多留会儿", "h")]),
        ("听不清莱菲瑟特他们结算后的短句。会开战后对话字幕吗？", "NEW ASIA",
         [("会，想知道他们刚才说了什么", "o"), ("先保留清爽画面，听出多少算多少", "a")]),
    ]),
    ("决定哪段值得留下", "旅行中的叙事机会和使用阅读便利。", [
        ("薇尔贝特弄丢的罗盘回到了手里。你这时最想先留意什么？", "COAST ASIA",
         [("看看还罗盘的人接下来去哪儿", "o"), ("看看地图上当前要去的地方", "q")]),
        ("要切换到另一个地图，刚才捡到的相同物件可以直接收。你会？", "NEW EU",
         [("按一下收走，省以后找它", "c"), ("先过图，按主线往下走", "g")]),
        ("看过的主线事件可以自动跳过。重读薇尔贝特开头时你会？", "NEW ASIA",
         [("开着，先去看没见过的内容", "w"), ("关着，再看她在村庄的日子", "s")]),
    ]),
    ("最初的角色与变化", "保留早期村子、角色会面及关系回顾。", [
        ("回想薇尔贝特还住在村子的时候，什么最让你记得？", "ASIA CLIP",
         [("她和家人互相照顾的日子", "h"), ("后来绯红月亮出现时，气氛完全变了", "a")]),
        ("莱菲瑟特和罗盘那段留在你脑子里的，是哪一部分？", "COAST ASIA",
         [("他把东西还回来时让人意外", "o"), ("看这件小东西怎么把人物牵到一起", "p")]),
        ("在港口跟着他们忙修船，你更记得什么？", "REPAIR CLIP",
         [("准备好东西终于能继续走", "g"), ("六郎一起走后，队伍变得热闹", "o")]),
    ]),
    ("重制版的地图回顾", "从已见过的改变里选自己受益最大的。", [
        ("第一次看到星号旁边有距离，你觉得它哪点最方便？", "NEW EU",
         [("知道离下一段故事还有多远", "q"), ("能计划中间绕一趟去找东西", "y")]),
        ("无限瓶第一次让你很快回了入口，你更喜欢什么？", "NEW COAST",
         [("想出去时不用翻回头路", "q"), ("敢把岔路先探深一点再走", "w")]),
        ("第一次在小地图上看到猫灵箱，你更想起哪一面？", "NEW COAST",
         [("知道原来路边还有能找的东西", "c"), ("真绕过去时发现另有风景", "a")]),
    ]),
    ("当时的游戏节奏", "用配乐、自动存档和早期成长回顾。", [
        ("第一次过图发现已经自动存了，哪点让你觉得省事？", "NEW EU",
         [("清楚下次能从这张地图接着来", "y"), ("可以安心看完一段剧情再走", "s")]),
        ("第一件装备技能终于显示学会时，你更记得什么？", "CORE STEAMACH REPAIR",
         [("就算换装，那项本事也留下了", "g"), ("这下能试别的装备搭法了", "b")]),
        ("你玩过用重制版更快的移动去逛港口吗？哪点留印象？", "NEW REPAIR",
         [("一口气逛完几个想看的地方", "w"), ("走到码头才放慢去看船和风景", "a")]),
    ]),
    ("谁跟在旁边", "原有队伍成员和重制版演出中的记忆。", [
        ("六郎和薇尔贝特早期一同行动时，你更留意谁？", "ASIA REPAIR",
         [("听六郎在完全不同的处境里怎么说", "o"), ("跟薇尔贝特的心思往下读", "s")]),
        ("第一次从队伍对话听见玛琪露，你更容易记住什么？", "STORE CLIP",
         [("她讲话的调子", "a"), ("队友听到后给的反应", "o")]),
        ("艾杰恩副船长出场后，你更愿意回想哪种场面？", "STORE ASIA CLIP",
         [("船上其他人怎么跟他相处", "o"), ("有船以后地图一下变远了", "w")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "2026 Steam 重制本体，优先首轮 GRADE 11200、星号距离、小地图猫灵箱与草药、早期无限次传送、路线和显示调整。与 429660 原 PC 版及付费豪华 BGM 区分。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.tales-of-berseria-remastered", "绯夜传奇 Remastered", ["steam-2331020"],
    "D.A.G Inc. 与万代南梦宫《绯夜传奇 Remastered》（Tales of Berseria Remastered）。Steam 商店显示 2026-02-26，官方亚洲 Steam 02-27，Windows 公开版 23466023，已含 1.0.5。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("无限退洞与城镇快传按重制版各自实际开放时点，也区分无敌标记开关不覆盖剧情事件。",
           "已读过事件的自动跳过功能不等于自动跳过可选长对话。",
           "中文角色名称用 Steam 简中与官方亚洲发售资料，尚未看到可靠简中菜单专名时以功能描述。",),
)]
