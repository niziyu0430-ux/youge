"""Dedicated scenes for the original Steam Windows launch of 东方王朝-丝路保卫战.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SILKROADDEFENSE_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("BASE", "Steam 正式版简中说明",
           "https://store.steampowered.com/app/2050510/Oriental_Dynasty_Silk_Road_defense_war/?l=schinese",
           "原生 Windows、单人、简中、架空大黎使团、地图、英雄、天赋、图鉴、可招募角色与彩蛋",
           "确切 App 2050510"),
    source("RELEASE", "星环游戏正式版公告",
           "https://steamcommunity.com/app/2050510/announcements/?l=schinese",
           "2023年8月正式推出，发财、安西白首，罗刹国游记与尼罗河之殇，改版神器界面加背景说明，新增夜战教学",
           "仅以正式公告确认上线的内容"),
    source("JUNE", "星环游戏 6 月实装玩法与营地",
           "https://steamcommunity.com/app/2050510/allnews/?l=schinese#:~:text=%E5%B7%A5%E5%99%A8%E5%9D%8A",
           "营地工器坊、粮仓、靶场等、攒星和加点。三神器槽，夜战灯塔与光照，万朔和灵均的幻想效果",
           "配合 2.0 图片，保留正式版也有的功能"),
    source("ACH", "同 App 成就页面",
           "https://steamcommunity.com/achievements/2050510",
           "早期关卡、不同模式、建筑师和各式地图内成就可核实",
           "不以获得成就为作答前提"),
    source("HERO", "英雄与成长页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_a7583433bd6e8eb80f32f0ac87919ccf4ede066c.1920x1080.jpg?t=1703132138",
           "英雄介绍、等级、五项技能图标、选择、重置、完成",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("ARTIFACT", "三格神器面板",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_d267dee567789558854356ad1b428654e1eaf856.1920x1080.jpg?t=1703132138",
           "神器列表、右侧游戏效果与背景、三装备格、装备按钮",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("CAMP", "营地建筑入口实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_556155a336497c47e29fd8184dacd77f4f0c2b3d.1920x1080.jpg?t=1703132138",
           "星数、重置、关闭、不同营地功能建筑，以及环形步道",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("SNOW", "雪城关卡实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_8a3b5c4938cd0f4b954c7d61bf4551bde5d8a6bf.1920x1080.jpg?t=1703132138",
           "蓝绿半球屋顶、粉红雪城、左右道、波次与塔位标志",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("EGYPT", "尼罗河风格河岸实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_2ea330ee5c9f4d4dae12fc39cec1fc0514a0b9d1.1920x1080.jpg?t=1703132138",
           "蓝绿河、船、土色房屋、游戏波次与可选等待位",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("REPORT", "第八关战报书页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_0821486cb57ccb8e2737cb994f7a8ba8b48edf72.1920x1080.jpg?t=1703132138",
           "地图插图、星级记录、剧情说明、出征和多种模式选项",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("DAY", "白日城街的正式图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_87ab13323cd9148fca9c31c1dff90dae6fcb8401.1920x1080.jpg?t=1703132138",
           "白昼直街、塔楼、荷池、路牌和波次资源区",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("NIGHT", "夜色城街的正式图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_2e58f8a863034e3649497c52ca1afb49765e8c2b.1920x1080.jpg?t=1703132138",
           "同一条城中街入夜后的光线、窗灯与关卡显示",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("BRIDGE", "荒漠木桥地图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_91a932b03a8b99af782b32cb15fa37391a2e23c0.1920x1080.jpg?t=1703132138",
           "两侧荒漠与林地、木桥、石兽、建造位、晴空天气提示",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("ROME", "地中海石桥和喷泉画面",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_b6209c0479edcdbb2538a600ffbc8b170b29fea1.1920x1080.jpg?t=1703132138",
           "浅色石桥、河湾、喷泉雕像、屋顶和关卡可用地",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
    source("MURAL", "金色地下长道实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2050510/ss_6ef52289d3027c682cb2aa0573898fa8b5934bb6.1920x1080.jpg?t=1703132138",
           "顶部仪式计时、墙画、盘旋道路和分层走道",
           "星环游戏在同 App 发布的官方画面，只取显示的游戏对象与界面"),
]


GROUPS = [
    ("出征前翻哪页", "从同一关的真实读图、星级和模式作选择", [
        ("第一次翻开战报", "关卡战报左边有地图，右边有剧情。点出征前你先看哪边？",
         [("先看路线的样子", "navigation_information_review"), ("先读这一关讲的事", "s")], "REPORT"),
        ("三星还差一颗", "战报上差一星，下一关已经能进。你这会儿只有时间打一关。",
         [("重打一回把漏掉的星补上", "c"), ("去新关，看使团后来遇到什么", "s")], "REPORT"),
        ("已经走过战役", "同一关战役已玩过，旁边还有其他模式。你先做什么？",
         [("换到精英之路，看看条件有什么不同", "t"), ("去主线下一关接着走", "q")], "ACH"),
    ]),
    ("营地的星先给谁", "围绕真实建筑和营地点数做不同取舍", [
        ("工器坊与粮仓", "营地刚攒够些星，你会先开哪个建筑看提升？",
         [("先去工器坊看建造改动", "y"), ("先去粮仓看英雄恢复相关的提升", "g")], "JUNE"),
        ("营地还有好多建筑", "营地星数只够升一点。新建筑和熟悉的旧项都能看，你会？",
         [("先翻还没怎么用过的建筑", "w"), ("继续升常用建筑里的那项", "g")], "CAMP"),
        ("记得有个重置", "营地里有重置。回头发现自己改了想玩的英雄，你会？",
         [("重置一次，按新想法分配", "b"), ("先留旧点法，试一关再看", "t")], "CAMP"),
    ]),
    ("英雄页怎么挑", "取角色介绍、升级和实际上阵作选择", [
        ("万朔当使者", "玩万朔的主线要出发了。你先补一点常用技能，还是先读英雄简介？",
         [("先把常用的一项升一点", "g"), ("先看他在使团里是什么身份", "s")], "HERO"),
        ("换到安西白首", "安西白首已经能选，原先的英雄等级更高。你下一关选谁？",
         [("换安西白首，看看不同的手感", "i"), ("保留高等级的常用英雄", "g")], "RELEASE"),
        ("英雄技能进入新等级", "英雄页右边有几个技能，剩下的点只够先选一个。你会？",
         [("把点给最常用的那项", "t"), ("解锁还没见过动效的那项", "i")], "HERO"),
    ]),
    ("神器是换还是留", "以确切三格菜单和选中说明安排选择", [
        ("第一件解锁", "刚靠成就开出一件神器，你先做什么？",
         [("打开神器页，试着装进空格", "b"), ("继续下一关，先把神器留在列表", "q")], "ARTIFACT"),
        ("三格装满以后", "三个神器位都满了，又有新神器解锁。你怎么选？",
         [("换掉很少用的一件试新搭配", "b"), ("保留熟悉的三件，等过一关再换", "t")], "ARTIFACT"),
        ("神器的来历", "神器详情同时写了背景和效果。出征前你先读哪段？",
         [("读它和这趟旅途有什么关系", "s"), ("看能怎样和当前装备搭", "b")], "RELEASE"),
    ]),
    ("关卡里的选择", "绕可见游戏资源和风格标记控制节奏", [
        ("开场金币要不要花", "进了荒漠木桥，路旁好几个标记点，金币只够先用一处。你怎么开始？",
         [("先点一块，花金币试第一样建筑", "y"), ("先留钱，看看这张图怎么走", "navigation_information_review")], "BRIDGE"),
        ("城镇标牌", "白天的城街有几个都能点的建造位。波次还没开始，你会？",
         [("先对比几处标牌能盖什么", "p"), ("挑一个熟悉的位，盖完直接开波", "q")], "DAY"),
        ("一波结束留空格", "这一波结束，棋盘上还有空位。你更想？",
         [("把钱用在已有的建筑升级", "g"), ("留够一片地，试没建过的东西", "i")], "BASE"),
    ]),
    ("天气与日夜", "以现场光照、夜战教学或场景选择为题", [
        ("晴空标志", "荒漠桥头刚加载，上方是太阳图标。开波前你先干什么？",
         [("先扫一遍地图标出的路线", "navigation_information_review"), ("先完成熟悉的建造准备", "t")], "BRIDGE"),
        ("夜战第一次提示", "第一次进夜战，教学提示能浏览。你会先看完吗？",
         [("看完教学再点开始", "p"), ("看过第一条就进关，边玩边懂", "t")], "RELEASE"),
        ("点亮灯塔后", "夜关的灯塔刚点亮，画面和原先不一样了。你下一眼看哪儿？",
         [("看哪部分因为有光变清楚了", "f"), ("看上方波次，准备接着玩", "management_status_review")], "JUNE"),
    ]),
    ("在主线与支线间选", "按玩家经历挑回去看剧情或再走一关", [
        ("使团刚出发", "看过使团为什么重开丝路的开场，你会先做什么？",
         [("接着看下一地图里有哪些人", "s"), ("回打开过的早期图，补还没注意的细节", "w")], "BASE"),
        ("罗刹国出现异象", "罗刹国支线已经开了，天生异象那段你还没看。现在去哪？",
         [("先走皇都那条故事线", "s"), ("先回本章，做完没收尾的关", "q")], "RELEASE"),
        ("收到尼罗河来信", "尼罗河支线已经解锁，跟着求援信还能走一段。你会？",
         [("顺信去看看对岸的国度", "w"), ("等主线结束再来，把眼前一关先走完", "q")], "RELEASE"),
    ]),
    ("局里或局后要看什么", "不同界面里的信息或再次动手", [
        ("看初始波次", "刚进白天的城街，金币和波次都在左上。你先看哪项？",
         [("这一关有几波，知道留多少时间", "management_status_review"), ("地图里想先试的建筑需要多少资源", "y")], "DAY"),
        ("图鉴新条目", "又遇到一处新地图，图鉴也有新东西可看。你会？",
         [("回图鉴，看看沿途收录了什么", "c"), ("继续下一关，让新地方先出现", "w")], "BASE"),
        ("地底的仪式进度", "进到有金色壁画的地底长道，上面有剧情事件计数。你先看什么？",
         [("先读屏幕上的进度提示", "management_status_review"), ("先沿地图弄清为什么会绕成这样", "navigation_information_review")], "MURAL"),
    ]),
    ("记住丝路哪种风景", "想起玩过的画面与自己的读图体验", [
        ("城街变成夜里", "同一条城街，白天和夜里都玩过。你重点记住了什么？",
         [("屋檐和窗灯在夜里变得特别显眼", "a"), ("路还是那条路，自己却重新认了一次", "navigation_information_review")], "NIGHT"),
        ("尼罗河边的船", "看过尼罗河关卡后，哪件事更愿意再看一次？",
         [("河水边停船和土色房屋的画法", "a"), ("地图还有哪处通道我没弄明白", "w")], "EGYPT"),
        ("白雪与蓝绿屋顶", "罗刹国的雪城里，哪点你想到就能认出来？",
         [("蓝绿屋顶和雪叠在一起", "a"), ("城里几条路绕得不一样", "navigation_information_review")], "SNOW"),
    ]),
    ("想继续结交谁", "回顾角色本身与队伍养成", [
        ("大黎使团开始的理由", "玩过开场后，哪部分让你更愿意随着使团往下走？",
         [("想知道使者到了新地方会遇见谁", "s"), ("想看看每个新地方长什么样", "w")], "BASE"),
        ("安西白首的角色缘由", "见过安西白首以后，你怎么记住他的？",
         [("他为什么多年都在边陲", "s"), ("我第一次选他去打下一关的感觉", "r")], "RELEASE"),
        ("自己手里一路用的人", "玩了一阵，回想英雄页里一路留下的人，哪点有分量？",
         [("我慢慢把他的技能点亮了", "g"), ("我喜欢他站在这段故事里的样子", "r")], "HERO"),
    ]),
    ("玩法哪一处好玩", "回想实际成长和附加玩法", [
        ("第一次给营地加星", "第一次给营地用过星后，你更乐意回味什么？",
         [("场景里真的有了我想升级的地方", "y"), ("拿几颗星就能试一套新思路", "i")], "CAMP"),
        ("英雄和神器配起来", "当你换了一件神器，和常用英雄一起继续一关。哪点更值得记？",
         [("新搭配和原先玩起来不一样", "b"), ("那件以前锁着的神器也终于用过了", "c")], "ARTIFACT"),
        ("第一回读夜战提示", "夜战里先看了正式版的提示，回想后更喜欢什么？",
         [("画面变暗后还有不同规则能摸索", "p"), ("游戏把原先熟悉的地图变了样", "a")], "RELEASE"),
    ]),
    ("旅途过去还想回哪儿", "从看场景、复盘与补关方面回顾", [
        ("再翻一次战报", "隔了一阵再翻战报书，你会先看哪样？",
         [("曾想继续读的那段剧情", "s"), ("自己哪一关还有没填满的星", "game_recording")], "REPORT"),
        ("浅色石桥和河湾", "走过有喷泉、石桥和船的地图后，哪点更愿意多看一回？",
         [("喷泉和建筑让这里认得出来", "a"), ("桥连着河两边，路线让我想重新认一遍", "w")], "ROME"),
        ("继续收藏途中见闻", "图鉴已经有了几页，什么还会让你再进游戏？",
         [("想补全一路错过的奇闻", "c"), ("想知道使团最后怎样回去", "s")], "BASE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SILKROADDEFENSES{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SILKROADDEFENSE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="以玩家实际体验的主地图、营地、英雄、架空故事和棋盘为准。正式版的两条额外支线只做可换情境。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="silkroaddefensesteam", title="东方王朝-丝路保卫战", game_ids=["steam-2050510"],
    scope="星环游戏 2023 年 8 月正式发行的 Windows 单人本体界面和内容。Steam 显示 8 月 25 日，开发商公告时区为北京时间 8 月 26 日。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方简中商品名使用连字符。公告中有《东方王朝：丝路保卫战》，英文曾为 Oriental Dynasty - Silk Road defense war，当前购买行也用 Eastern Empire - Silk Road。",
        "以正式版地图、图鉴、天赋和虚构技能演出为依据，不写现实军事做法或概率数值。",
    ],
    modes=[dict(id='default', label="东方王朝-丝路保卫战 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
