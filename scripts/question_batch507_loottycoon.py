from question_authoring import SIGNALS, pack


PREFIX = "LOOT507"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("STORE", "Steam 简中公开抢先体验商品", "https://store.steampowered.com/app/4165310/_/?l=schinese", "official_store", "正式开放的 PC 版本、玩法、拾取、货架、成长、装备符文", "开发清单尚未发的内容不用"),
    reference("FIVE", "Parallel Portal 0.5.5 正式分支更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1847286114048396", "official_documentation", "店内引导感叹号、模型旋转、柜台与仓库、早期随机掉落", "不使用技能实战或固定掉率"),
    reference("STAGE", "Parallel Portal 0.5.4 场景更新", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1844751498220801", "official_documentation", "已更换冒险场景，等级到位后随机选场，特效选项", "不使用被移除旧场景"),
    reference("IDLE", "Parallel Portal 0.4.5 自动经营与出发界面", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1832700592791346", "official_documentation", "售货员与过滤、开局后自动出发/推进、冒险时销售反馈", "没有解锁售货员时题面说明不同"),
    reference("COMPARE", "Parallel Portal 0.4.7 比较及整理", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1834602721190034", "official_documentation", "仓库排序、装备属性直接比较", "不讲测试分支"),
    reference("FORGE", "Parallel Portal 0.5.0 正式铁匠", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1836506165582530", "official_documentation", "铁匠、词缀重铸和转移、柜台仓量", "品质材料按后续正式更新"),
    reference("STONES", "Parallel Portal 0.5.1 强化石与正式扩展", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1839041357026031", "official_documentation", "铁匠可改善稀有度、品质与等级", "不要求后期特定材料掉落"),
    reference("VFX", "Parallel Portal 0.4.8 快速出售与视觉", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1835871199303412", "official_documentation", "装备区直卖、顾客模型、掉落光柱和画面调节", "不采用旧设置路径的字形"),
    reference("PLAY", "简中 Steam 正式玩家体验", "https://steamcommunity.com/app/4165310/reviews/?browsefilter=toprated&l=schinese", "firsthand_gameplay", "实机货架、收钱、回店、装备页", "与正式公告的版次交叉"),
    reference("BUILD", "Windows 默认公开分支", "https://steamdb.info/app/4165310/depots/", "community_reference", "默认 Build 26540320", "不拿 Beta 分支当已开放玩法"),
]


SLOTS = [
    ("第一件掉落先留还是卖", "前期装备、东西出手和实用考虑", [
        ("回店后手里第一件装备，可以自己用，也能当商品。你先怎么处理？", "STORE FIVE",
         [("换到自己身上试一轮", "t"), ("先放店里换金币", "g")]),
        ("这次带回两件东西，一件词缀少见，一件看着能补现用装备。你先留哪件？", "STORE COMPARE",
         [("留现在就能装的", "q"), ("留词缀稀有的，想以后试", "i")]),
        ("背包需要腾一点地方，身上装备已经够用。你更愿意先干什么？", "STORE VFX",
         [("把目前不用的先卖了", "y"), ("多看几眼，留一件有趣的", "c")]),
    ]),
    ("货架回到白天再动", "柜台和上架自动售货边界", [
        ("有第一批战利品能摆，店里也还能挣钱升级。你先去看哪边？", "STORE FIVE PLAY",
         [("去柜台看看这批能卖什么", "g"), ("翻角色那页，看看有没有能留的", "y")]),
        ("有东西搁在柜台上，进下一趟冒险时它会收到仓库。你更想怎么做？", "FIVE STORE",
         [("留一点时间在店里等售卖", "y"), ("直接出发，让柜台这批先收回去", "w")]),
        ("柜台有空，仓库里正好有在意的装备。开自动补货前你做什么？", "IDLE FIVE PLAY",
         [("先看看过滤会把什么卖掉", "y"), ("先用目前已有的上架办法", "q")]),
    ]),
    ("排序以后看得懂什么", "仲裁即时对照和收集整理", [
        ("仓库两件装备快分不清了。你先开什么？", "COMPARE STORE",
         [("先排序，把同类放到一起", "y"), ("先比较一件和身上那件", "p")]),
        ("刚买了一点空间，仓库能继续塞。你喜欢接下来怎么理？", "COMPARE FORGE STORE",
         [("想清楚留货和卖货分别有哪些", "y"), ("留空位，继续看看会掉什么", "i")]),
        ("装备页能比较能力，也能直接拖去快速卖。你先做什么？", "COMPARE VFX",
         [("把常用的对比一遍", "p"), ("看到明确不用的先卖掉", "q")]),
    ]),
    ("金币投在哪个地方", "清楚的店面和成长分配", [
        ("第一批售卖攒了一点金币。你想先升级哪边？", "STORE FORGE",
         [("给柜台或仓库多留点空", "y"), ("给角色补一项成长", "g")]),
        ("回店后看到能继续扩仓，也能买角色提升。你更愿意先选哪个？", "STORE FORGE",
         [("先放得下更多会带回的东西", "c"), ("先让下次冒险能更顺一点", "g")]),
        ("招售货员已经开放，手上只想花一笔。你会在哪块先用？", "IDLE STORE",
         [("让店里有人帮忙自动卖", "y"), ("先给现有装备的成长留钱", "g")]),
    ]),
    ("冒险按钮该何时开", "正常前期到公开自动功能", [
        ("你刚回到店里，下一趟已经能出发。你接下来先做什么？", "STORE IDLE",
         [("打开出发页接着走", "g"), ("把上一趟拿到的东西比较一下", "y")]),
        ("过了第一层，出发页能开自动出发。你怎么设置？", "IDLE",
         [("自己定什么时候再走", "y"), ("开自动，按进度接着跑", "f")]),
        ("有售货员后可以边冒险边卖。你本来就要切一项装备，先忙什么？", "IDLE STORE",
         [("先看自动出售的过滤项", "y"), ("先换好装备，再准备出店", "q")]),
    ]),
    ("铁匠铺里怎样选", "虚构重铸、强化和不用立刻抛旧", [
        ("两件普通掉落都能用，一个品质更高，一个词缀更合适。你先留下哪件？", "STORE COMPARE",
         [("留现在比较起来更好的", "q"), ("留能拼进组合的那件", "b")]),
        ("铁匠那边有机会重铸一个词缀。你觉得先怎么试？", "FORGE STONES",
         [("挑一直在用、还差一项的", "t"), ("挑没投过的一件看看结果", "i")]),
        ("拿到对应的强化石后，一件旧装备能跟上等级，你也可以继续等新货。先选什么？", "STONES COMPARE",
         [("把用顺手的旧装备提一档", "t"), ("先留石头，看看下一次掉落", "y")]),
    ]),
    ("店里先开哪块提示", "引导感叹号、自动和设置", [
        ("店里新手引导出现一个感叹号。你现在会点开吗？", "FIVE STORE",
         [("点开，先听能解锁什么", "p"), ("继续收拾柜台，有空再听", "q")]),
        ("装备掉落一多，光柱会很显眼。你喜欢用哪种设置？", "VFX STORE",
         [("留着光柱，方便看出掉了什么", "c"), ("调简一点，看整体画面", "a")]),
        ("这会儿没有要走的行程，店里还能翻菜单。你先看哪边？", "FIVE STORE COMPARE",
         [("点引导，听听有什么提示", "p"), ("看仓库里自己还没理过的货", "y")]),
    ]),
    ("离开店之前要不要等等", "游戏一轮停止点与合理的短活动", [
        ("店里能整理，也能再往前走一层。你什么时候停一下？", "STORE IDLE",
         [("现在回店收拾，不急这层", "h"), ("继续到下一层，结束再弄", "g")]),
        ("有几件想保留，新拿的物品也还在仓库。你先做什么？", "STORE COMPARE",
         [("把要留的认清楚后再走", "y"), ("先安顿可以拿去卖的那几件", "q")]),
        ("玩到会随机换冒险场景以后，你准备怎么接新一趟？", "STAGE STORE",
         [("先出门看看这次是什么地方", "w"), ("在店里把柜台忙完再走", "q")]),
    ]),
    ("从第一批货看出来的", "店主角度和穿搭的成就感", [
        ("第一次卖掉自己打到的货，你更容易记住什么？", "STORE PLAY",
         [("店里确实开始有进账", "g"), ("这件普通东西终于找到用处", "b")]),
        ("刚分清哪些装备自己穿、哪些留给客人时，你最有感觉的是？", "STORE COMPARE",
         [("自己临时凑成一套装备", "b"), ("看起来我真的在管一家商店", "r")]),
        ("第一件很喜欢的词缀捡到后，你会记住哪部分？", "STORE COMPARE",
         [("意外看到这条东西的时候", "i"), ("它怎么刚好接上现在的装备", "b")]),
    ]),
    ("又回商店看一眼", "回顾自动反馈和顾客画面", [
        ("回来发现柜台的东西已经少了。哪种反馈更让你想再来一次？", "STORE FIVE PLAY",
         [("货架真的有人来买", "o"), ("这批已经换成能用的金币", "g")]),
        ("解锁售货员后继续冒险时，你更留意哪点？", "IDLE STORE",
         [("回去再看过滤有没有设顺", "y"), ("能同时看到店里卖掉什么", "f")]),
        ("第一次遇到店里引导来提示时，哪边更让你多看一眼？", "FIVE",
         [("能慢慢听懂它介绍的功能", "p"), ("模型有自己的样子，还能转着看", "a")]),
    ]),
    ("每次装备都有下一步", "回顾比较、词缀和铁匠反馈", [
        ("一次对比两件装备后，什么最像你玩这作的乐趣？", "COMPARE STORE",
         [("以前忽略的数值现在好找了", "y"), ("有一件想留来换新搭配", "b")]),
        ("重铸出一个更合意的词缀以后，最记得什么？", "FORGE STONES",
         [("又多出一种自己能试的组合", "i"), ("让一件早就喜欢的装备继续用", "t")]),
        ("第一次决定升级仓库，什么让你觉得值得？", "FORGE STORE",
         [("出门回来确实能留更多东西", "g"), ("可以慢慢整理各类货了", "y")]),
    ]),
    ("最后一趟记住的事", "游戏身份、不同阶段和画面回顾", [
        ("开自己的游戏档给朋友看，你先带他去哪？", "STORE FIVE",
         [("看柜台和以前带回的东西", "r"), ("翻装备页，看看我怎样搭的", "b")]),
        ("自动冒险回来那一刻，你更容易注意到什么？", "STORE IDLE",
         [("刚才竟然给我带回新东西", "i"), ("手里的循环终于理得顺了", "y")]),
        ("冒险到了能换场景的阶段，游戏哪种变化最明显？", "STAGE STORE",
         [("每次出门能看到不同的背景", "a"), ("从不同场景拿货回同一家店", "w")]),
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
            'interpretation_boundary': "按公开抢先体验已实装范围写仓库、柜台、NPC、装备、词缀、铁匠、自动补货及出发页。避开未发布正式 1.0、测试分支或计划中的地图，所有物品、收入、形象与反馈为游戏机制。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.loot-tycoon", "冒险家商店", ["steam-4165310"],
    "Steam App 4165310《冒险家商店》（Loot Tycoon），Parallel Portal/Gamersky Games 的原生 Windows 简中单人游戏，2026-04-19 公开抢先体验。目前默认 Build 26540320（2026-11-10）；最近完整公开说明为 v0.5.5。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("每槽至少有只玩过早期自动拾取、普通货架或装备页也能答的一种，熟悉铁匠和自动售货的可选后续变体。",
           "暗金早期掉落不保证，新冒险场景和铁匠数值不作固定假设。",),
)]
