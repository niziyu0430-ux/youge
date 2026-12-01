"""雷霆战车：钢铁防线的 Steam 正式本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'TTIS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Crazy Studio 的 Steam 简中店铺",
           "https://store.steampowered.com/app/4486290/?l=schinese",
           "本体 Windows、单人、有限格子、工具箱以及不同占格的虚构物品、章四后新车和各自技能树、废土城市和工厂。",
           "限本体已上线游戏机制，无需线上玩法或随机消费。"),
    source("ach", "Steam 官方成就 · 章节与装备等级",
           "https://steamcommunity.com/achievements/4486290",
           "第 1–7 章、装备阶段和横跨各章的轮次成就。",
           "不用全球达成率及假设额外关卡。"),
    source("extra", "开发公告 · 初进关卡增加方格",
           "https://steamcommunity.com/games/4486290/announcements/detail/1828441623109195",
           "更新明确首次进入关卡有两个附加格，音效已优化。",
           "只用到格子机制，不假定可独立设置不同音效。"),
    source("early", "开发公告 · 前三波难度",
           "https://steamcommunity.com/games/4486290/announcements/detail/1845383656380679",
           "开局前三波的压力与组装调整。",
           "不固定数值及难度更新前后的状态。"),
    source("field", "官方图 · 浅色荒原",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/35739098c4171a847c2333856a896e453901b666/ss_35739098c4171a847c2333856a896e453901b666.1920x1080.jpg?t=1794614801",
           "第一波 1/10，底部绿牌与黄色进度条，斜坡、枯树和方形战车。",
           "只用实际 HUD、场景与游戏推进。"),
    source("snow", "官方图 · 雪城第五波",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/ae4e39423bd91de2a403e96c3aaf0749df4499cf/ss_ae4e39423bd91de2a403e96c3aaf0749df4499cf.1920x1080.jpg?t=1794614801",
           "雪地废楼、第五波提示、屏上角色名条和机体装备图标。",
           "只讨论视觉和进度。"),
    source("bridge", "官方图 · 夜里的蓝桥",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/3be4fce729d07e68f562a29d6d3c3c4bc9515f65/ss_3be4fce729d07e68f562a29d6d3c3c4bc9515f65.1920x1080.jpg?t=1794614801",
           "桥、灯、蓝色天际线和黄色进度条。",
           "不推定可改变天气或驾驶方式。"),
    source("factory", "官方图 · 废弃工厂与黄绿窗",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/257ce46963b3fb858afbf47bca8e45e9747e9770/ss_257ce46963b3fb858afbf47bca8e45e9747e9770.1920x1080.jpg?t=1794614801",
           "工业背景和浅绿色窗口，画面左上暂停符号。",
           "不猜暂停的子菜单。"),
    source("hills", "官方图 · 荒地斜坡与底栏图标",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/dadac442f3104cf1b51b01f130fcd5470ef75158/ss_dadac442f3104cf1b51b01f130fcd5470ef75158.1920x1080.jpg?t=1794614801",
           "车体随画面倾斜，背景有山脊和较亮天色，底栏出现两个特性图标。",
           "只采用美术和 HUD 反馈。"),
    source("industrial", "官方图 · 深色工厂内景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/5b12a656e485b278c5e57ccc4f030a7cac00f69a/ss_5b12a656e485b278c5e57ccc4f030a7cac00f69a.1920x1080.jpg?t=1794614801",
           "深色工厂建筑、进度、名称条和两种颜色的状态条。",
           "不讲攻击或瞄准。"),
    source("traits", "官方图 · 特性选择",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/24d6687012488e1b6588d7c09d9787855f139736/ss_24d6687012488e1b6588d7c09d9787855f139736.1920x1080.jpg?t=1794614801",
           "选择激活一个特性，选项包括燃料罐和随机一个装备提升等级。",
           "抽象特性卡，省略具体伤害和装备使用说明。"),
    source("details", "官方图 · 装备信息面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/0c69ec94e95e4abd1ddcd71fbdf5a901f1cf54c6/ss_0c69ec94e95e4abd1ddcd71fbdf5a901f1cf54c6.1920x1080.jpg?t=1794614801",
           "装备图标、等级/碎片、升级预览和多段效果。",
           "仅问看面板虚拟资源或已知信息。"),
    source("tabs", "官方图 · 底部标签",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4486290/85ace0da8ee63333d5299df6a9680f8a9c3e4ea9/ss_85ace0da8ee63333d5299df6a9680f8a9c3e4ea9.1920x1080.jpg?t=1794614801",
           "车库、出战、装备、商店并列标签。",
           "不问随机宝箱、充值或金币购买。"),
]


GROUPS = [
    ("准备载具", "在实际车库、格盘的不同阶段做初始选择。", [
        ("车库起步", "刚进车库，你先盯哪里？",
         [("先看车体还能腾几格", "y"), ("先把现有装备卡认一遍", "navigation_information_review")], "store tabs"),
        ("首次多两格", "第一次进关多了两格，你会？",
         [("给原搭配再加个小物件", "b"), ("重新挪一遍，腾个完整位置", "y")], "extra store"),
        ("一块不够的位置", "想装的道具塞不下，你怎么做？",
         [("拆开现在的组合重新排", "p"), ("保留熟悉排法，换件更小的", "t")], "store"),
    ]),
    ("在车库和出战间选", "临出战有工作可做，去体验或先整理。", [
        ("底栏两选一", "车库和出战两个栏都在底下，先点哪儿？",
         [("先进车库盘点一遍", "management_status_review"), ("直接出战试现在这辆", "t")], "tabs store"),
        ("装备页先查看", "刚从荒地一局回来，你先开哪？",
         [("打开装备页看新拿了什么", "c"), ("回出战页，接着下一局", "q")], "tabs field store"),
        ("车库的工具箱", "车上只剩一点空间，工具箱放吗？",
         [("先试试让工具箱挤进来", "i"), ("保留我已经用顺的安排", "t")], "store"),
    ]),
    ("特性做决定", "观测到的特性选择和看见图标后的行为。", [
        ("三张特性", "特性弹出来了，哪个更想试？",
         [("试燃料罐那张", "b"), ("试随机给一件装备升级那张", "i")], "traits"),
        ("选前看颜色", "特性有蓝卡也有紫卡，你先看？",
         [("把说明都读完", "navigation_information_review"), ("选一张这局还没试过的", "i")], "traits"),
        ("选完看出现在哪", "选完特性回到画面，你看哪里？",
         [("看看底栏多了哪个图标", "f"), ("接着跑当前波次", "pace_flexible")], "traits hills"),
    ]),
    ("进到关卡看面板", "在营造世界和游戏反馈间取舍。", [
        ("次数到五", "头顶刚到 5/10，你注意哪儿？",
         [("看还有几波才算完", "q"), ("看雪城里露出的新画面", "a")], "snow"),
        ("夜桥暂停", "车到夜桥，你会先暂停看一下吗？",
         [("停一下，确认底下的状态", "management_status_review"), ("先看完车过桥这段", "a")], "bridge factory"),
        ("前三波开场", "前三波刚开，你把注意力放哪？",
         [("先认熟状态条怎么变", "f"), ("先玩着看这章是什么布景", "w")], "early field"),
    ]),
    ("如何消化装备信息", "精简决定到底看卡片、要升级或先试。", [
        ("升级面板的两个区域", "装备详情里，你优先看哪块？",
         [("先看能不能升级", "g"), ("先看升级前后差什么", "b")], "details"),
        ("拿了第一件二阶", "第一件二阶装备来了，你会？",
         [("先配进车库试用", "i"), ("先看还有哪些二阶物件没见过", "c")], "ach store"),
        ("差几片", "想升级的装备还差些碎片，你准备？",
         [("先专心凑这件的进度", "g"), ("先处理其它有空的格子", "y")], "details store"),
    ]),
    ("新车或原车", "按车辆解锁程度设计可答的问题。", [
        ("刚过第四章", "第四章结束解锁新车，你先做什么？",
         [("试新车的技能树", "i"), ("把原车再养一段", "g")], "store ach"),
        ("第一次见新车", "车库里第一次看到另一辆车，你先看？",
         [("对比两辆车的样子", "a"), ("先看各自的升级路线", "b")], "store"),
        ("手上就一辆车", "车库暂时只有起始车，你打算？",
         [("把这辆的方格慢慢排顺", "y"), ("先去把下一章打出来", "q")], "store tabs"),
    ]),
    ("章与轮的安排", "用已经存在的章节、轮次和敌波恢复选择。", [
        ("第一章成就解锁", "第一章亮了，你先去哪？",
         [("直接试试第二章", "w"), ("再玩一遍第一章找节奏", "t")], "ach store"),
        ("第二轮目标", "看到各章第二轮的成就，你想？",
         [("开始凑齐几个章节的第二轮", "k"), ("先把正玩的章节继续推进", "q")], "ach"),
        ("本章卡住", "这一章没撑完，你会？",
         [("回车库换一套方格试法", "i"), ("先积点资源再把现有车养起来", "g")], "store"),
    ]),
    ("留意不同场景", "在具体场景切换前看画面或处理进度。", [
        ("雪地有废楼", "到雪城看到远处废楼，你会？",
         [("多看一眼楼怎么画的", "a"), ("继续关注当前波数", "q")], "snow"),
        ("斜坡上抬了一下", "荒地斜坡把车身抬起来，你看哪里？",
         [("看车体轮廓跟地面的变化", "a"), ("看底部几个小图标", "f")], "hills"),
        ("厂房窗口亮着", "路过发绿光的工厂窗口，你想？",
         [("先看看这一段背景还有什么", "w"), ("接着把游戏这一波跑完", "q")], "factory"),
    ]),
    ("画面回想", "回忆战车以外的三种设定美术。", [
        ("荒地上的枯树", "回想第一眼荒地，你先想起？",
         [("枯树和一整面淡色的天", "a"), ("有个开场就能看懂的波数", "f")], "field"),
        ("蓝桥的灯", "到了夜桥那一幕，什么记得牢？",
         [("桥灯把水边照出轮廓", "a"), ("在那个背景里数值更显眼", "f")], "bridge"),
        ("工厂的不同层", "厂房那关你爱看什么？",
         [("背景里哪一层还有细节", "w"), ("黄绿窗和黑灰厂房的配色", "a")], "factory industrial"),
    ]),
    ("养车体验回顾", "区分布局、成长和装备识别动机。", [
        ("方格塞好的感觉", "把车上的格子排好，什么最有成就感？",
         [("本来塞不下，挪完都进去了", "p"), ("自己搭的车实际动起来了", "y")], "store field"),
        ("换一辆之后", "试过新车以后，哪里更想接着玩？",
         [("车一换，升级方向也换了", "b"), ("外形一看就和原来不一样", "a")], "store ach"),
        ("升级后的装备卡", "装备详情升级后，你当时先高兴什么？",
         [("碎片攒到这一步终于用上", "g"), ("数值变化摆出来，一眼看见", "f")], "details store"),
    ]),
    ("进度的乐趣", "以本体真实节点回想自身喜欢看的反馈。", [
        ("章节走出来", "看到章节成就亮起来，你喜欢哪种感觉？",
         [("原来卡的那一段过了", "k"), ("终于能看看下一章长什么样", "w")], "ach store"),
        ("车能慢慢养", "没过的本局也能攒资源，你喜欢哪点？",
         [("短短玩一轮也有进度", "pace_flexible"), ("想留着把某件东西养起来", "g")], "store"),
        ("低级也能收齐", "回想收了两件二阶物件，你觉得？",
         [("解锁一件就多种搭法", "b"), ("收藏数字会慢慢往上涨", "c")], "ach store"),
    ]),
    ("还想玩一轮", "按特性、观察或章节回忆不同的重玩理由。", [
        ("特性下一轮", "这局特性试过了，你还想开因为？",
         [("下一轮想试没选的那张", "i"), ("想把这次的节奏再打顺", "t")], "traits store"),
        ("废墟的车跑过去", "想起横着跑过废墟的车，哪种感受更深？",
         [("不同地图的背景会换样", "a"), ("下面的反馈让我知道它在进步", "f")], "field bridge snow"),
        ("后面还有章", "关掉前你还惦记什么？",
         [("想慢慢把后面章节做完", "q"), ("想再拼一次新的车库排法", "y")], "ach store tabs"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TTISS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'TTIS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的背包方格、机体养成、进度反馈、色彩和收藏取向。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="thundertankironshieldsteam", title="雷霆战车：钢铁防线", game_ids=["steam-4486290"],
    scope="Crazy Studio 2026 年 Windows 平台的 Steam 单人正式版《雷霆战车：钢铁防线》。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "选择限于车库、道具卡片、虚构机体网格、波数和游戏画面；不涉及真实驾驶、设备或武器控制。",
        "第四章后换车题留有基础车库替换。采用 Steam 成就见证关卡和收藏门槛，不使用真实消费或概率机制。",
    ],
    modes=[dict(id='default', label="雷霆战车：钢铁防线 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
