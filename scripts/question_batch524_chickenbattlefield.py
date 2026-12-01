"""鸡群战场的 Steam Windows 本体题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CHBF_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中店铺 · 鸡群战场",
           "https://store.steampowered.com/app/4841480/?l=schinese",
           "克拉克谷鸡群及鸡舍堡垒、单人短局、多个可选角色、随机局内道具、收集游戏材料得到经验并建造基地。",
           "正式本体 2026 年 7 月 Windows 可玩；道具与贴图不涉及真实装置。"),
    source("factory", "开发者公告 · 更多工厂",
           "https://steamcommunity.com/games/4841480/announcements/detail/1849827110439990",
           "11 月已实装工厂设备、部门接续生产、箱体和资源在传送带上移动。",
           "只问当前游戏画面与反馈，不讲现实流水线和同名设施的施工操作。"),
    source("ach", "Steam 官方成就 · 完成所有关卡",
           "https://steamcommunity.com/achievements/4841480",
           "本体存在 All Levels Completed 成就。",
           "只用实际成就定义，不假设关卡总数或章节名。"),
    source("trailer", "Steam 官方实机 · 俯视关卡",
           "https://store.steampowered.com/app/4841480/Chicken_Battlefield/",
           "片段 0 秒彩色气球与圆形石路、约 18 秒绿顶棚摊、24 秒水边机械、48 秒舞龙样式、84 秒灰色机器人与木地板。",
           "只问画面中确定出现的场景，不假定舞龙或机器人是可选角色。"),
    source("hud", "官方画面 · 克拉克谷的资源和进度",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/7d4de8f9be469500808c8cfe40bb4387360c8bda/ss_7d4de8f9be469500808c8cfe40bb4387360c8bda.1920x1080.jpg?t=1795391580",
           "上方资源图标、多种颜色的局内栏、左上暂停图标、红衣角色、鸡舍旁草地。",
           "不猜未清晰的标签名称和号数。"),
    source("lantern", "官方画面 · 灯笼石塔",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/8f2d0ee8948657b05440a1b4b2900f0e94d7ecbd/ss_8f2d0ee8948657b05440a1b4b2900f0e94d7ecbd.1920x1080.jpg?t=1795391580",
           "带红旗的石塔、小屋、红灯笼和绿色圆形物件指示。",
           "绿色只是地图可见标志。"),
    source("berries", "官方画面 · 红果灌木和灰色设施",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/9c724ef8468a2e79bc6cbcbee2818ca0fb6d6e97/ss_9c724ef8468a2e79bc6cbcbee2818ca0fb6d6e97.1920x1080.jpg?t=1795391580",
           "红果灌木、蓝车与工业机器、地上红色圆块。",
           "不假定植物可采或红块具体作用。"),
    source("boxes", "官方画面 · 木箱与机械臂",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/cf9633ffa3f4d9b25494474b465ffc55d7efcc3d/ss_cf9633ffa3f4d9b25494474b465ffc55d7efcc3d.1920x1080.jpg?t=1795391580",
           "黄色机械臂、木箱、带黄箭头的传送带、混合工业地貌。",
           "关注虚构资源呈现，不是现实机器。"),
    source("yard", "官方画面 · 方块工地",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/39cb4c48dfbd93fbebdd4c71cd9caea217448cae/ss_39cb4c48dfbd93fbebdd4c71cd9caea217448cae.1920x1080.jpg?t=1795391580",
           "方格、石料、黄色吊机，红色圆块散在场景中。",
           "不猜物件功能或现场作业。"),
    source("cross", "官方画面 · 拐弯的带子与白色盒子",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/eafee3b36f92943f3a551613be4e2bac1d786b37/ss_eafee3b36f92943f3a551613be4e2bac1d786b37.1920x1080.jpg?t=1795391580",
           "拐弯的传送带、白色纸盒、白色小车和卷帘门。",
           "只用视觉。"),
    source("stall", "官方画面 · 竹林与红白摊位",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/6438240b68ea23bf5326f27df383193abe0c4875/ss_6438240b68ea23bf5326f27df383193abe0c4875.1920x1080.jpg?t=1795391580",
           "竹林、红白顶的小摊和道路两旁物件。",
           "不假定是能买卖的商店。"),
    source("statue", "官方画面 · 鸡像喷泉和停车处",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/7c999d0d13264380858e269642d162bf49abc58f/ss_7c999d0d13264380858e269642d162bf49abc58f.1920x1080.jpg?t=1795391580",
           "建筑前有鸡形雕像、三辆蓝车和道路。",
           "不假定雕像有加成或可触碰。"),
    source("delivery", "官方画面 · 红色集装箱附近",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/4841480/22ff84689b52ca7f60dcece9e3ed925f24f40481/ss_22ff84689b52ca7f60dcece9e3ed925f24f40481.1920x1080.jpg?t=1795391580",
           "红货箱、路边设施、黄色箭头与绿色杂草。",
           "仅讨论游戏地图和生产更新。"),
]


GROUPS = [
    ("进谷以后看哪", "对照核心地图摆设和界面习惯。", [
        ("谷地先看资源", "刚进克拉克谷，你先看哪儿？",
         [("认顶栏上那排资源图标", "management_status_review"), ("先在画面里找到鸡舍旗子", "w")], "store hud lantern"),
        ("红旗在哪儿", "灰石塔上挂着红旗，你会？",
         [("先看看周围小屋的样子", "a"), ("先弄清自己所在的那片地", "navigation_information_review")], "lantern"),
        ("第一轮的颜色", "场上亮了几条不同颜色的栏，你先？",
         [("确认哪条在变化", "f"), ("照着这一轮继续玩", "q")], "hud"),
    ]),
    ("该换只鸡吗", "角色可选，关注第一轮或换玩法时的实际选择。", [
        ("开局选不同的鸡", "第一次摆出几个角色，你怎么选？",
         [("选造型最合眼缘的", "a"), ("选一个想仔细了解的角色", "r")], "store hud"),
        ("刚结束想换只", "第一轮结束，再开要不要换角色？",
         [("换一只还没试过的鸡", "i"), ("先把同一只玩得更熟", "t")], "store"),
        ("新角色被看到", "选人时看到没见过的角色，你先干什么？",
         [("直接用一次看看区别", "i"), ("先看清样子再决定", "a")], "store"),
    ]),
    ("基地要先做什么", "围绕可收集材料、经验与虚构基地建设。", [
        ("材料和基地", "基地附近有材料，你先做什么？",
         [("先去攒点材料经验", "g"), ("先想好基地要往哪儿建", "y")], "store hud"),
        ("回来查建设", "用材料做完一次建设，你先看？",
         [("看基地新添的东西长什么样", "a"), ("看看手里的材料还够什么", "management_status_review")], "store hud"),
        ("第一段经验", "刚靠材料拿到点经验，你会？",
         [("继续攒到下一个成长节点", "g"), ("转头去看看基地周围", "w")], "store"),
    ]),
    ("工厂更新的环境", "以可见运输部件决定关注点，同槽也有基础场景。", [
        ("拐弯的白盒", "白盒子拐进另一条传送带，你会？",
         [("跟着看它会运到哪头", "w"), ("先去看当前的基地进度", "q")], "factory cross hud"),
        ("黄机械旁箱子动", "木箱开始顺着黄箭头走，你先？",
         [("多看一眼传送带怎么衔接", "y"), ("直接接着走这局", "pace_flexible")], "factory boxes"),
        ("灯笼旁的圆标", "石塔旁边先看到一个绿圆图标，你会？",
         [("瞧清图标里画了什么", "navigation_information_review"), ("先看看旁边那排红灯笼", "a")], "lantern"),
    ]),
    ("短局怎么花", "围绕一局时间做真选择，不锁定后期。", [
        ("还有十几分钟", "只想再玩一小段，你打算？",
         [("开熟悉的一关，看看节奏", "t"), ("先试一关没见过的地形", "w")], "store ach"),
        ("局内停一下", "场上几条进度栏都在变，你会？",
         [("先暂停一会儿把符号认清", "navigation_information_review"), ("顺着眼前的节奏继续", "pace_flexible")], "hud"),
        ("没玩到结束", "这一轮没撑到最后，你准备？",
         [("马上再开一轮熟悉节奏", "t"), ("先停下，留到有空再试", "pace_flexible")], "store"),
    ]),
    ("走到地标旁", "在已见俯视场景中选取探索与推进。", [
        ("竹林旁的摊", "走到竹林旁的红白摊，你会？",
         [("看看远一点还能发现什么", "w"), ("先继续当前关卡的进度", "q")], "stall store"),
        ("石台上的鸡像", "看到鸡像喷泉，你先看哪里？",
         [("停一下看看雕的是哪种姿态", "a"), ("瞄一眼地图旁边还有什么", "w")], "statue"),
        ("一串彩球", "场边冒出一串彩色气球，你会？",
         [("绕过去看这个角落", "w"), ("继续在原来那片收集材料", "g")], "trailer store"),
    ]),
    ("这轮里试什么", "随机变化、固定目标和可见资源的三类决定。", [
        ("新的道具认不出", "局内随机给了件没见过的道具，你会？",
         [("先试一次看看游戏反馈", "i"), ("先按已经熟悉的节奏来", "t")], "store"),
        ("菜丛和工地", "看到红果丛与工地挨着，你注意哪里？",
         [("先认地标，免得下回认不出", "w"), ("看看周围哪儿有可收集的材料", "g")], "berries store"),
        ("树边红货箱", "经过红货箱和传送带，你想？",
         [("看看两段工业画面怎么接上", "y"), ("转回去推进本局目标", "q")], "delivery factory"),
    ]),
    ("玩完该继续哪", "以已经证实的本体关卡与单局目标续玩。", [
        ("过了一关", "打完一关，接着你更想？",
         [("继续往后，凑通关成就", "k"), ("重开这关换个鸡试试", "i")], "ach store"),
        ("谷地里没看够", "一轮结束了，什么值得再开？",
         [("去看没逛到的那段村路", "w"), ("把没完成的基地进度再推一点", "y")], "store lantern hud"),
        ("和上一轮不一样", "这次随机内容变了，你更想先？",
         [("看看给了什么新东西", "w"), ("还是先定好自己的基地目标", "y")], "store"),
    ]),
    ("谷地图案回忆", "回忆关卡中具象的独特美术组合。", [
        ("灯笼和红旗", "想起红旗石塔，哪样最有印象？",
         [("有红灯笼的石头小屋", "a"), ("地图里一眼能认石塔位置", "f")], "lantern"),
        ("竹林与小摊", "竹林边小摊给你什么感觉？",
         [("想看看旁边有没有别的细节", "w"), ("红白篷和竹子的搭配很好记", "a")], "stall"),
        ("灰色机器人", "木地板那段出现灰色机器人，最意外的是？",
         [("屋子不高，放了个这么大的东西", "a"), ("换片景就会碰到新的造型", "w")], "trailer"),
    ]),
    ("工厂和养成回顾", "回忆看得见的运输与资源路线。", [
        ("白盒跑过来", "传送带送白盒子的画面，哪里好看？",
         [("拐弯也会沿着黄箭头走", "f"), ("在村落画风里看到在转的设备", "a")], "factory cross"),
        ("吊机边一个个木箱", "想到工厂的木箱，你更喜欢？",
         [("不同设备之间真的有东西传过去", "y"), ("俯视下能一眼看清每格摆件", "a")], "boxes yard factory"),
        ("捡材料变经验", "这作捡材料会涨经验，你喜欢哪点？",
         [("每次捡东西都能看见进度", "f"), ("看见什么就想顺路转过去", "w")], "store"),
    ]),
    ("角色氛围回忆", "看看主角形象与背景故事的兴趣差异。", [
        ("鸡舍堡垒", "想起为什么要守鸡舍，哪里打动你？",
         [("鸡群守着自己原本的小家", "r"), ("鸡舍和堡垒竟放一起，挺逗", "i")], "store lantern"),
        ("看见舞龙", "场边那条舞龙样的造型，你记得？",
         [("红黄配色从绿地上跳出来", "a"), ("没料到会在这里看见它", "w")], "trailer"),
        ("换不同的鸡", "试玩过不同角色，你喜欢什么变化？",
         [("每只鸡的样子和气质不同", "r"), ("同一关换一只又可以试新节奏", "i")], "store hud"),
    ]),
    ("再打一盘的原因", "本作用于短局、关卡收藏和看基地的分歧。", [
        ("一局不到半小时", "想再开一盘时，你最看重什么？",
         [("这局时间不会拖很久", "pace_flexible"), ("还想再试一次随机给的东西", "i")], "store"),
        ("还差几个关卡", "想到全关通关的成就，你会记挂什么？",
         [("还有哪些关卡没打上勾", "c"), ("想看看后面场景画成什么样", "w")], "ach trailer"),
        ("重新看鸡舍", "隔了几天想起游戏，你先想到？",
         [("想再弄个像样的鸡舍基地", "y"), ("想再挑一次自己喜欢的鸡", "r")], "store lantern"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CHBFS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CHBF_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的角色造型、克拉克谷画面、虚构基地经营、资源反馈与短局喜好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="chickenbattlefieldsteam", title="鸡群战场", game_ids=["steam-4841480"],
    scope="chickenbattlefielddevs 的 Steam Windows《鸡群战场》2026 年 7 月单人本体及官方工厂更新。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "已证实有角色选择、材料经验、基地建设、短局、工业运输和关卡成就。未认证的设备按钮和具体数值不作假设。",
        "工业版本题同槽都有早期场景可换。",
    ],
    modes=[dict(id='default', label="鸡群战场 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
