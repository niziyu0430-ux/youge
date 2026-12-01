"""魔法觉醒：英雄战歌 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MAHS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Happy Games 的 Steam 简中正式页",
           "https://store.steampowered.com/app/5323650/Magic_AwakeningHero_Saga/?l=schinese",
           "不同占格的英雄、随机招募、英雄合成与双分支、城堡升星解锁技能、女神词条。",
           "选取已实装的本游戏功能，排除付款、其它游戏捆绑或错误文案。"),
    source("ach", "Steam 简中成就页 · 关卡、女神、暴风之城",
           "https://steamcommunity.com/achievements/5323650?l=schinese",
           "关卡 1-1 至第三章、首位女神、英雄 2 级、暴风之城升星。",
           "只用可核实命名与成长节点，不报道当前完成率。"),
    source("blue", "官方截图 · 深蓝地图与光线",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/f02d68b694bc1edf41be5bf221fc2310002c734e/ss_f02d68b694bc1edf41be5bf221fc2310002c734e.1920x1080.jpg?t=1793198200",
           "深蓝地面、四塔小城、界面进度与青色亮光。",
           "只问配色、进度和界面。"),
    source("lava", "官方截图 · 熔岩关画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/dd1373979595af4bc742cbcbbda573e4d4e32d7f/ss_dd1373979595af4bc742cbcbbda573e4d4e32d7f.1920x1080.jpg?t=1793198200",
           "暗褐地、岩缝里橙光、城堡与顶部关卡。",
           "不假定地貌影响数值。"),
    source("desert", "官方截图 · 橙色沙地与光圈",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/e542e01461bb1c847cf22c0c98c6ec7af6be73f4/ss_e542e01461bb1c847cf22c0c98c6ec7af6be73f4.1920x1080.jpg?t=1793198200",
           "沙地、仙人掌、橙色圆环和中间城堡。",
           "只描述图形，不推定技能来源。"),
    source("prepare", "官方截图 · 关卡 1-7 准备",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/38b123e0b4ce46761c1b3f5e3b4271490a6db4c2/ss_38b123e0b4ce46761c1b3f5e3b4271490a6db4c2.1920x1080.jpg?t=1793198200",
           "比较清晰的城堡格子、右边数据入口和底部开战/刷新。",
           "只用局内格盘和按钮，不写真实战术。"),
    source("rune", "官方截图 · 选择符文",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/b0637e12ec89d03d3e7e0a80cc3465de8c52d5fb/ss_b0637e12ec89d03d3e7e0a80cc3465de8c52d5fb.1920x1080.jpg?t=1793198200",
           "三项不同色的符文和词条强度提示，城堡叠在后面。",
           "只问界面与虚构增益。"),
    source("hall", "官方截图 · 女神页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/74e330b353e4ece6077193ef19cb512962d00520/ss_74e330b353e4ece6077193ef19cb512962d00520.1920x1080.jpg?t=1793198200",
           "四位人物立绘、蓝毯宫殿、女神卡名单和未解锁灰卡。",
           "不问内购、招募费用或概率。"),
    source("roster", "官方截图 · 英雄名册",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/5ee8870d00b5b6df40465ae540e8bc169f41e387/ss_5ee8870d00b5b6df40465ae540e8bc169f41e387.1920x1080.jpg?t=1793198200",
           "上阵、已拥有、未解锁分栏，地精、巨人、龙妈、矮人、魔女、精灵、冰冻鹰、树精等卡片，底栏英雄/挑战/城堡/女神。",
           "注意局外名册与局内方格不同。"),
    source("witch", "官方截图 · 魔女详情",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/61086b62437b32442059116512dfc548fc5d19fe/ss_61086b62437b32442059116512dfc548fc5d19fe.1920x1080.jpg?t=1793198200",
           "魔女碎片、等级 2 至 5、等级 5 的炽焰魔女与黑魔仙预览。",
           "仅角色幻想分支和虚拟成长。"),
    source("map", "官方截图 · 第三章地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5323650/14c46fe25496955aabe2b1ea8c03895cb8a19ec4/ss_14c46fe25496955aabe2b1ea8c03895cb8a19ec4.1920x1080.jpg?t=1793198200",
           "可见进度旗、已解锁和灰锁关卡、冒险/无尽试炼、营救任务与设置。",
           "仅菜单和画面，不推定任务细则或开放时限。"),
]


GROUPS = [
    ("选来看哪几张英雄", "用截图中的真实名字和名单安排。", [
        ("地精和矮人", "名册先看到地精和矮人，你会？",
         [("先用已经认得出的那位", "t"), ("换一位没怎么用过的", "i")], "roster"),
        ("上阵区的空栏", "上阵区还有一个空位，你会？",
         [("补上刚认到的树精", "i"), ("先留给熟悉的魔女", "r")], "roster store"),
        ("精灵还在右边", "精灵在已拥有栏，你想？",
         [("点开看她的格数和等级", "navigation_information_review"), ("装进名单，下局试一次", "i")], "roster store"),
    ]),
    ("局内方格怎么处理", "跟局外名单区分，问单局图形取舍。", [
        ("城角一小格", "城堡格里只剩一点空，你先做什么？",
         [("挑一个能直接放进小格的角色", "p"), ("先挪动原有角色看能否放下大卡", "y")], "prepare store"),
        ("准备时有刷新", "1-7 的准备页还有刷新键，你会？",
         [("先看看这一轮能换出谁", "i"), ("保留现在的人直接继续", "t")], "prepare"),
        ("摆完后等着开局", "小城盘面排好，你先确认？",
         [("看还有没有格空着", "management_status_review"), ("去开一轮，看排好的结果", "f")], "prepare store"),
    ]),
    ("看符文的习惯", "采用能点到的三选页、不同词条和具体可见效果。", [
        ("绿蓝符文一起", "一张蓝符文两张绿符文，你先看什么？",
         [("看颜色提示怎么分档", "f"), ("把文字读一遍再定", "navigation_information_review")], "rune"),
        ("突然弹符文", "符文框突然出现在城堡上，你会？",
         [("找能跟目前人物搭起来的", "b"), ("挑一条这局还没试过的", "i")], "rune store"),
        ("已经选完卡", "符文选完闭窗，你继续做什么？",
         [("看右边记录里能不能读出差异", "f"), ("先顺着这一波玩完", "pace_flexible")], "rune prepare"),
    ]),
    ("城堡和人物", "真实两项外部养成对比。", [
        ("资源只够一次", "资源只够升一边，你先升什么？",
         [("给城堡添一颗星", "y"), ("给常用英雄升一级", "g")], "store ach"),
        ("暴风之城刚亮星", "暴风之城刚升到二星，你想？",
         [("去看这颗星解锁的新效果", "f"), ("继续养城堡朝下一星走", "g")], "store ach"),
        ("第一页的选项", "刚回主菜单，英雄和城堡都有提示，你先去哪？",
         [("去英雄页看看哪张卡够碎片", "management_status_review"), ("看城堡还差哪一级", "y")], "roster store"),
    ]),
    ("魔女的选择", "区别具体双分支和基础状态。", [
        ("魔女两个进阶", "魔女两种进阶刚出现，你更想？",
         [("试炽焰魔女，看新形象", "a"), ("试黑魔仙，想换个以前没玩的方向", "i")], "witch store"),
        ("碎片才一点", "魔女还差碎片才能升，你会？",
         [("先攒她的碎片，想做出分支", "c"), ("现在先养另一张常用卡", "g")], "witch roster"),
        ("详情还灰了几条", "看到魔女详情有好几条灰字，你先？",
         [("看清各条要多少等级", "navigation_information_review"), ("先返回名单熟悉其他角色", "r")], "witch roster"),
    ]),
    ("地图的下一步", "普通冒险、无尽、地图内实际营救入口。", [
        ("刚泽地区的锁", "第三章地图里灰锁还不少，你会？",
         [("先按已经开的节点推进", "q"), ("多看两眼这区有些什么地标", "w")], "map ach"),
        ("冒险还是试炼", "冒险和无尽试炼都亮着，你先开？",
         [("按编号做下一关冒险", "q"), ("开试炼看看这回到哪节点", "k")], "map"),
        ("有个营救入口", "地图角落亮着营救任务，你先？",
         [("看看这次任务里等着谁", "s"), ("照着原来的冒险路线继续", "q")], "map store"),
    ]),
    ("走到不同地图", "深蓝、沙色和岩缝都是已证实的关卡视觉。", [
        ("蓝色地图的城楼", "深蓝关一开，你先看哪里？",
         [("看小城蓝光把地面照成什么样", "a"), ("看顶部这局从第几波开始", "f")], "blue"),
        ("红岩裂隙", "换到有橙色裂隙的深地，你会？",
         [("先看看周围哪儿在发光", "w"), ("转去关注关卡进度数", "q")], "lava"),
        ("沙地的橙圈", "沙地上亮起一个橙色大圈，你先看？",
         [("追着橙圈外沿看形状", "a"), ("先认清格子上有哪些英雄", "management_status_review")], "desert prepare"),
    ]),
    ("局间回去做什么", "普通替换和女神已实装界面的可行选择。", [
        ("第一页解锁女神", "第一位女神出现后，你先做什么？",
         [("去大厅看角色立绘", "a"), ("看看她的词条和旧配置合不合", "b")], "store ach hall"),
        ("英雄刚到二级", "第一个英雄到二级，你下一步想？",
         [("去已拥有的名单养第二个", "g"), ("带这张卡再试刚才的关", "t")], "roster ach"),
        ("结束 1-1", "1-1 的通关成就已亮，你会？",
         [("现在试 1-2，看看有什么变化", "w"), ("先回英雄页打理已认识的角色", "r")], "ach roster"),
    ]),
    ("记得什么画面", "同一作品的几套视觉区分。", [
        ("四个蓝屋顶", "小城四个屋顶你记住什么？",
         [("四角的蓝瓦一眼就能认", "a"), ("方框一圈正好替我划清格盘", "f")], "prepare"),
        ("大厅里排着人", "回想女神大厅，你最记得？",
         [("带蓝色长毯的亮大厅", "a"), ("每位女神的样子不一样", "r")], "hall"),
        ("地图有海湾", "第三章那张图，哪处更难忘？",
         [("蓝海湾和橙色高地拼在一起", "a"), ("点线把一个个关卡连成路", "q")], "map"),
    ]),
    ("角色成长回顾", "以真实等级与人物说出吸引点。", [
        ("魔女两种名字", "看到炽焰魔女和黑魔仙的名字，你最想？",
         [("两种都认一眼，哪次都别错过", "c"), ("固定喜欢的那一种，多用几轮", "r")], "witch store"),
        ("从一级慢慢升", "从第一张一级卡养起，什么最开心？",
         [("卡片数字越来越大", "f"), ("常用的人有新的东西可解锁", "g")], "ach roster"),
        ("城堡技能随星", "城堡升星会开技能，哪里最合意？",
         [("不光角色，地图中间的小城也在长进", "y"), ("下一关就能看到上次升级的差别", "f")], "store ach"),
    ]),
    ("游戏节奏回顾", "用普通波数、符文、地图解锁回答。", [
        ("十波进度", "每局看到波数一段段过去，最舒服的是？",
         [("把每轮的目标做完", "q"), ("看这个数字随表现更新", "f")], "blue prepare"),
        ("符文颜色条", "回想符文页，哪一点先记得？",
         [("绿蓝一眼能认出", "a"), ("每轮都能从中试出新搭法", "i")], "rune store"),
        ("锁掉下来", "看到地图上一处灰锁打开，你更在意？",
         [("自己的关卡进度往前挪了", "q"), ("接下来的地方尚没见过", "w")], "map ach"),
    ]),
    ("再次进入的理由", "不同入口的实际重玩动机。", [
        ("又能认新英雄", "再进游戏你更想做什么？",
         [("看看下一张没出现过的角色卡", "c"), ("继续把最喜欢的人养起来", "g")], "roster store"),
        ("暴风之城在中间", "如果再玩一局，你最惦记？",
         [("试试刚升级的城堡", "y"), ("从绿地转到另一处全新布景", "w")], "store map lava"),
        ("短短一关也来", "有空再开一小局，你愿意为哪件事回来？",
         [("填上这次还没完成的编号", "q"), ("重排一下小城里的卡片", "p")], "ach prepare store"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MAHSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MAHS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的幻想角色、城堡养成、符文卡、地图和虚构格盘的偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="magicawakeningherosagasteam", title="魔法觉醒：英雄战歌", game_ids=["steam-5323650"],
    scope="Happy Games 于 2026 年 10 月发行的 Steam Windows 单人本体《魔法觉醒：英雄战歌 / Magic Awakening：Hero Saga》。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "按本体实际界面采用城堡、女神、英雄三项，商店中混入的其它游戏说明不作证据。",
        "无尽试炼、后期分支和城堡升星槽均留普通章节或基础面板的可选替代。",
    ],
    modes=[dict(id='default', label="魔法觉醒：英雄战歌 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
