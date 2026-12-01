"""爆弹战车：放置点击 Steam Windows 本体题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'BOMBVEH_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "RimmindGame Steam Windows 正式公开的抢先版",
           "https://store.steampowered.com/app/3376850/Bomb_Vehicle/?l=schinese",
           "中文名、发行日期、单机本体、车辆收藏、游戏资源与车库定制、关卡场景选取及放置刷宝。",
           "EA 和完整未来版本分开；不引用计划尚未实装的功能或 DLC。"),
    source("UPDATE", "Steam 社区开发团队发布的 PC 更新",
           "https://steamcommunity.com/app/3376850/allnews/?l=schinese",
           "11 月 4 日加入选项中的挂机/简化显示；11 月 10 日记录车图翻新。10 月 20 日发布可装备锁定物和后台批量强化。",
           "只问设置和画面观感，版面以玩家已体验的为准。"),
    source("SUN", "官方游戏中沙土与仙人掌场景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/d57b5e407c7c97a6b740e03d0e15875d5ae040a7/ss_d57b5e407c7c97a6b740e03d0e15875d5ae040a7.1920x1080.jpg?t=1795910578",
           "画面可见上栏车辆卡与空位、右下进度和当前区域条，黄色沙地、仙人掌及石柱。",
           "不主张固定地图中文名或编队效果。"),
    source("CLOUD", "官方游戏中暗紫云层与风车场景",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/d2410cd774b62c8d27277a1fa8141f140aef8769/ss_d2410cd774b62c8d27277a1fa8141f140aef8769.1920x1080.jpg?t=1795910578",
           "深紫云、风车、车卡组合、右下任务显示已计数。",
           "主要是背景色调和进度习惯。"),
    source("MEADOW", "官方游戏中明亮花田与白云",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/dff45a0e53172b32c3f0f86518512f9f3afe2abe/ss_dff45a0e53172b32c3f0f86518512f9f3afe2abe.1920x1080.jpg?t=1795910578",
           "右下区域内任务计数，横屏花田、几个树形、白蓝浅云，底栏图标。",
           "只用地图和进度显示，不假设新玩家都有图中的车。"),
    source("FACTORY", "官方战车工厂页，强化车间",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/4bce5ce47bee46272a4b399fdde86e96de129eed/ss_4bce5ce47bee46272a4b399fdde86e96de129eed.1920x1080.jpg?t=1795910578",
           "强化车间有一排车卡，带信息与选择，底部翻页，可切到战斗队列。",
           "不列收藏价、强化成本、伤害或付费获取。"),
    source("GEAR", "官方车辆装备的左右视图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/34d84b6eee37b44771e18ccaf9ee585302310526/ss_34d84b6eee37b44771e18ccaf9ee585302310526.1920x1080.jpg?t=1795910578",
           "车辆预览、多个图标装备格、右侧仓库、详情框、锁标和滤镜样式图标。",
           "使用布局作证，不限定画面中的付费车款。"),
    source("QUEUE", "官方车辆队列图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/2bc0b1998876a1e83d7acdd3537a0057c6d0bb7f/ss_2bc0b1998876a1e83d7acdd3537a0057c6d0bb7f.1920x1080.jpg?t=1795910578",
           "上方三个已选车辆展示，下方颜色和样式各异可选车卡；按钮可更换。",
           "只谈游戏编队、选择角色地位和预览。"),
    source("WORK", "官方战争工厂的车间页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/88001ea8b2aedea3255a60b9b17eebd4692be90b/ss_88001ea8b2aedea3255a60b9b17eebd4692be90b.1920x1080.jpg?t=1795910578",
           "强化、升级、回收、材料车间；选择两个符合条件的游戏装备融合，有单次与一键。",
           "仅问游戏内菜单与整理方式，不给任何实物步骤和交易建议。"),
    source("LAB", "官方研究中心的不同行与学院",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/98c7e407e8301c6ad5c8b09e753811042a4813dc/ss_98c7e407e8301c6ad5c8b09e753811042a4813dc.1920x1080.jpg?t=1795910578",
           "研究中心有项目列表、学院、条形进度和研究员头像，可见人卡信息与虚构研究值。",
           "仅讨论游戏进度和角色整理。"),
    source("FARM", "官方末日农场面板与虚拟地块",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/3376850/096d0de8bcb6519696d8804c34c275c18f876fca/ss_096d0de8bcb6519696d8804c34c275c18f876fca.1920x1080.jpg?t=1795910578",
           "农场地块、培育中心、建筑中心、地块格、作物倒时条、产量预估。",
           "不谈农业方法、现实物资或交易中心。"),
]


GROUPS = [
    ("选车时先看什么", "车库信息与喜欢的车辆外观", [
        ("两张车卡", "强化车间里有一辆眼熟的皮卡和一辆没用过的车。你先点哪个？",
         [("先开皮卡的信息，看目前养到哪儿了", "g"), ("先点新车看看外观和介绍", "w")], "FACTORY"),
        ("还在第一页", "车卡排满了，底下还有翻页。你这会儿做什么？",
         [("先把眼前喜欢的那辆选好", "r"), ("往后翻一页，看看还有什么车型", "c")], "FACTORY"),
        ("已有新车", "刚收下一辆游戏车。这会儿时间不多，你想做什么？",
         [("先从队列页换上，看看它出现时什么样", "b"), ("先读这辆的信息，其他之后再说", "navigation_information_review")], "BASE FACTORY QUEUE"),
    ]),
    ("把车摆进队列", "在游戏界面保持熟悉组合或试外观差异", [
        ("队列里的老车", "队列里全是熟悉的车，今天只想改一处。你怎么选？",
         [("把最喜欢的留在栏里，换另一个", "r"), ("给新拿到的腾个位置，先看这一局", "b")], "QUEUE"),
        ("等到三张车卡都亮起来", "队列有三张车卡，你想只留下两种车身样式。怎么排？",
         [("先让几辆在画面上看起来好认", "a"), ("留着上次的队列，省点时间开下一局", "q")], "QUEUE SUN"),
        ("换车就只有几分钟", "眼前车卡可以换了，你会怎么试？",
         [("只换掉一张，记得比较前后的感觉", "f"), ("一口气排成没用过的一组", "i")], "QUEUE"),
    ]),
    ("装备格和零碎快塞满", "在游戏装备菜单整理或维持进度", [
        ("有锁的小角标", "仓库里有些格带小锁。你会怎么翻？",
         [("先把锁住的留在收藏里，再查看新东西", "c"), ("先找刚进来那件的详情，其他不用现在仔细看", "navigation_information_review")], "GEAR UPDATE"),
        ("车旁几个空格", "车周围有几格装备还空着。你先做什么？",
         [("打开一件新部件，看看它有没有对应的格", "b"), ("先看看原来常用的装法能不能补齐", "y")], "GEAR"),
        ("一堆东西刚落进来", "挂机回来，装备页多了不少图标。你怎么收尾？",
         [("先点开几件有意思的，读它们的游戏属性", "c"), ("等退回车库再一次处理，先接着过关", "q")], "GEAR BASE"),
    ]),
    ("去哪个车间", "在游戏功能选择里的整理和阶段安排", [
        ("两件游戏装备符合升级", "升级车间里有两件能融合的游戏装备。你怎么来？",
         [("自己挑一次，看看页面的结果", "f"), ("有多件需要整理时用一键，再继续玩", "y")], "WORK"),
        ("现在不想翻那么多", "战争工厂开着，手上还有重复的图标。你先去哪？",
         [("去回收车间，逐件处理不想留的", "management_status_review"), ("去材料车间看看手上几种颜色还缺什么", "y")], "WORK"),
        ("批量跑在后面", "已经有一批强化工作要处理。你会怎么安排？",
         [("让它在后台跑，先回关卡界面", "pace_flexible"), ("留在车间，等这批出来再核对装备", "f")], "WORK UPDATE"),
    ]),
    ("先看进度还是看风景", "对已经进入的普通关卡读任务或观看", [
        ("右下有个任务数字", "深紫天空下车队自己跑着。你目光先放哪儿？",
         [("看看右下任务数字还差多少", "q"), ("先看两辆车从风车背景前开过去", "a")], "CLOUD"),
        ("换了沙地颜色", "车队跑到有仙人掌的区域，你先留意什么？",
         [("看看地区里还有哪些没见过的图案", "w"), ("沿着任务条跟这一段的游戏进度", "q")], "SUN"),
        ("一眼发现车卡", "花田那页，左上车辆卡和右下任务都看得见。你怎么跟进度？",
         [("先认车卡，看看谁正和自己想的一样", "r"), ("先跟任务计数，等它走完这一段", "q")], "MEADOW QUEUE"),
    ]),
    ("留着完整画面还是换设置", "调整注意力或画面负担", [
        ("挂机要不要换显示", "要让游戏先跑一会儿。选项里有简化显示，你会用吗？",
         [("先切简化，让它安静跑上一阵", "pace_flexible"), ("留在完整模式，回来看颜色和车怎么动", "a")], "UPDATE BASE CLOUD"),
        ("回来先按哪页", "挂了一阵回来，当前区域还在跑。你先做什么？",
         [("看游戏右下目前跑到哪一步", "q"), ("直接去车库，翻翻刚才有哪些新收获", "c")], "MEADOW FACTORY GEAR"),
        ("想仔细看场景", "之前一直用简化显示，今晚想坐下玩几分钟。你先做什么？",
         [("切回完整画面，看看花田背景和车辆", "a"), ("保持简化，先理理车库待处理的事", "y")], "UPDATE MEADOW FACTORY"),
    ]),
    ("颜色背后的管理", "在研究/普通车库做可达的进度安排", [
        ("绿色研究页的两栏", "研究中心左边是项目进度，右边有研究员。你先看哪栏？",
         [("看一眼哪条快跑完，接着安排项目", "y"), ("先查看研究员头像，看看这一组都有谁", "r")], "LAB"),
        ("学院是另一个页签", "研究项目还在走，学院能点开了。你要去哪里？",
         [("翻学院看看研究员能做什么", "g"), ("留在当前列表，先理好进行的项目", "y")], "LAB"),
        ("车库回来只剩片刻", "车库里显示不少车卡和可提升栏目。你现在优先哪件事？",
         [("把力气留给现在常用的一辆", "g"), ("先把自己能选的车都认一遍", "c")], "FACTORY BASE"),
    ]),
    ("自由留一段时间", "在游戏地块、车库和关卡之间安排活动", [
        ("农场右栏有倒时", "农场的地块里显示产量预估和倒时。你准备怎么做？",
         [("看看当前地块什么时候跑完", "management_status_review"), ("翻去建筑中心，看看有哪些东西能摆", "y")], "FARM"),
        ("新地块已经能看", "末日农场里刚看见一块新地。你怎么花剩下的时间？",
         [("点开新地，看看能安排怎样的虚拟用途", "y"), ("先切回之前的车库进度，地块下回再看", "q")], "FARM FACTORY"),
        ("现在车还在自己跑", "车还沿着花田跑，你想办完一项别的事再关。去哪？",
         [("去车间查一件刚攒到的游戏零件", "c"), ("先把右下的这段目标等完，再停", "q")], "MEADOW GEAR WORK"),
    ]),
    ("划过横屏的背景", "回想游戏区域画面和放置反馈", [
        ("沙地和紫云", "玩过沙地或紫云区域回想起来，哪点留得更久？",
         [("两段颜色差很多，连风车和仙人掌也好认", "a"), ("边跑边看到任务条一格格走过去", "f")], "SUN CLOUD"),
        ("花田图比想象明亮", "想起花田背景，你更记得哪样？",
         [("蓝天、白云和画在一条线上开过去的车", "a"), ("队列里熟悉的那辆车出现在新的地方", "r")], "MEADOW QUEUE"),
        ("那次挂了一会儿", "有一回挂在当前区域相当顺，什么感觉最明显？",
         [("离开几分钟不需要一直盯屏幕", "pace_flexible"), ("回来一对比，知道当前那段前进了多少", "f")], "BASE CLOUD UPDATE"),
    ]),
    ("车库里留下的记忆", "回想载具外观、收藏和装备菜单", [
        ("认识皮卡和跑车", "车库那几屏里，哪一点让你记住了一辆车？",
         [("车子的颜色和轮廓一眼认得", "a"), ("它是我一直没舍得从队列换下去的一辆", "r")], "FACTORY QUEUE"),
        ("车身旁一圈零件", "装备页你更容易回想起什么？",
         [("车身周围一圈格，配好的零件看着很整齐", "y"), ("右边有些我一直想收藏的独特图标", "c")], "GEAR"),
        ("车画换过以后", "如果经历过新车图更新，你先想到什么？",
         [("我常用的车换画法以后更好认", "a"), ("重新翻一遍，发现还有以前没留意的车", "c")], "UPDATE FACTORY"),
    ]),
    ("车间和研究留下什么", "回想清理、移动资源和培养进度", [
        ("车间点完一轮", "用过升级车间以后，哪件事让你更省心？",
         [("能在页面上一点点确认想留下的东西", "f"), ("有一键处理，赶时间也能把背包整理掉", "y")], "WORK"),
        ("研究员的头像", "研究中心让你印象比较深的是什么？",
         [("右侧一排表情和衣着不一样的研究员", "a"), ("左侧几条各走各的研究进度", "management_status_review")], "LAB"),
        ("地块的样子", "末日农场里，地块那块方格图对你意味着什么？",
         [("布局有一大块空间让我慢慢安排", "y"), ("很喜欢地块从空着变成有颜色的过程", "a")], "FARM"),
    ]),
    ("下次登录还想做什么", "回想下一次回到本体的真实动机", [
        ("开进另一个区域", "回想某次跨到新背景，你当时最想做什么？",
         [("看看接下来的场景换成什么", "w"), ("让我常用的几辆继续攒进度", "g")], "SUN CLOUD BASE"),
        ("仓库里那一页", "之前在车库见到过漂亮的新物件，哪一点觉得值？",
         [("能看出每格各放的是什么", "y"), ("拿到没见过的图标就想继续找", "c")], "GEAR"),
        ("玩得顺的一晚", "有一晚这作玩得顺，隔天还想开它。为什么？",
         [("想检查挂着的那段有没有接上任务", "q"), ("想用不同外形的车辆重新排个画面", "a")], "BASE QUEUE MEADOW"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'BOMBVEHS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'BOMBVEH_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅问虚构游戏菜单、物件、车辆外观、放置进度和角色管理，不涉及现实爆炸、武器、车辆维修、交易或数值套利。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="bombvehiclesteam", title="爆弹战车：放置点击", game_ids=["steam-3376850"],
    scope="2025-06-19 发行的 RimmindGame Windows 简中单机 Steam App 3376850 本体，含正式公开的抢先体验更新。只问已经玩到的美术、放置、车库和管理栏目。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方英文 Bomb Vehicle Idle Clicker。Steam 是已经公开的抢先体验本体。车图 UI 以更新后实际玩过的版本理解；不假定展示图里的每个载具都包含在本体。",
        "避开需另买的列车、赤红狼王、猛犸、战争女仆等。农场、研究、更新新增渲染为体验后才选的替换，每槽仍有普通汽车、装备或进度替换。",
    ],
    modes=[dict(id='default', label="爆弹战车：放置点击 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
