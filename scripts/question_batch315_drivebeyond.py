"""Original PC questions for the public Early Access build of Drive Beyond Horizons."""

from question_authoring import SIGNALS


GARAGE = 'https://store.steampowered.com/news/posts/?enddate=1774375575&feed=steam_community_announcements'
PUBLIC = 'https://steamcommunity.com/app/2625420/allnews/'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'DBH_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam Windows 商品页 · 当前公开抢先体验',
           'https://store.steampowered.com/app/2625420/Drive_Beyond_Horizons/?l=schinese',
           '2025-03-24 进入抢先体验，Windows 本体支持单人、简中界面，快照显示 279 篇简中评测。',
           '官方商品名为英文，用中文玩法说明，不把在做的重建版本当正式上线。', 'official_store'),
    source('ROAD', '开发者抢先体验正式发布视频',
           'https://www.youtube.com/watch?v=vOSjlmBC5uE',
           '正式公开的原始体验为独自探索变化的场景、途中获得虚拟物件、收藏并自定义车辆。',
           '只用虚构探索场景，不提供现实求生、驾驶或修车建议。'),
    source('INFINITE', '开发者 Steam 答复 · Infinite 可沿途寻找零件',
           'https://steamcommunity.com/app/2625420/discussions/0/796715232585140142/',
           '开发者确认车库更新后也可在 Infinite 继续沿途找物；电脑店与任务都可不用。',
           '不承诺每个生成的点一定有相同物件。'),
    source('GARAGE', '3 月公开车库更新 · 主菜单和 ChickenMediaPlayer', GARAGE,
           '从主菜单开独立车库，可展示已保存车辆；内置电脑有四段教学、部分游戏内 DVD 和商店分类。',
           '只采用明确已发布的车库菜单，无网络或外部商店依赖。'),
    source('QUEST', '公开车库更新 · Horizon Quests 和 Express Hub', GARAGE,
           '电脑 Quest App 同时最多接三项、可放弃，游戏内寻找虚拟零件，交给 Express Hub。',
           '只为游戏选择，不给现实交易或运送建议。'),
    source('LOCKER', '公开车库更新 · Part Sniffer 和 Horizon Locker', GARAGE,
           '有空位时可把路上物件存入运输终端及车库柜，柜物可在同一用户的其它存档里取回。',
           '只用已有柜位、自己游戏存档，不要求线上同步。'),
    source('SAVE', '公开车库更新 · 停车终端和家用展台', GARAGE,
           '停车终端存车，车库能叫出已存车辆并旋转展台。',
           '只问保存、展示和本机车辆选择，无实际改装指引。'),
    source('PARK', '公开补丁 · 已存车辆选择车位',
           PUBLIC, '存新车后进独立车库，官方补丁加了个人车位选择。',
           '只有在相应的空位选择 UI 已可用时才采用。'),
    source('PAINT', '公开车库更新 · Paint Tron 与初始夜景模式', GARAGE,
           'Paint Tron 是虚拟调色机；新游戏可选暗夜或默认较明亮的夜景。',
           '只问色彩、画面或新存档设定，不写真实化学或驾驶灯光调整。'),
    source('CAR', '7 月和 10 月公开版本 · Speedle、Kaiju G54、Rotor GT7', PUBLIC,
           '官方车库更新发布了 Speedle；后续 10 月公开发布了 Kaiju G54 与 Rotor GT7，且为虚构车型。',
           '只问已遇见或存下的这些车辆，避免承诺部件兼容。'),
    source('CIRCUIT', '10 月已发布 Tuning Update · 52’ Driften Nuggets 赛道', PUBLIC,
           '公开加入该赛道点、独立车库、单机计分显示与新停车终端。',
           '只比较游戏地点、车库与读数，不写现实危险驾驶技巧。'),
    source('STYLE', '10 月已发布 Tuning Update · 挂件、涂鸦和拍照', PUBLIC,
           '正式发布 Photo Mode、取景和灯光、部分外观样式、车内虚拟挂件、车库及赛道墙面涂鸦与撤除。',
           '问虚拟装饰和软件画面，不要求上传或用未公开装饰。'),
    source('DISPLAY', '11 月 4 日公开小补丁 · TAA、摆放提示和画面保存',
           'https://steamcommunity.com/app/2625420/',
           '正式版可选 TAA、TSR、FXAA，摆放提示更新，修复重启时设置未恢复。',
           '只用 Windows 本体画面菜单；重建分支与 beta 不在题包范围。'),
]


GROUPS = [
    ('在无限模式先去哪里', '给无限探索或车库一个具体时间取舍。', [
        ('沿途寻找物件或打开车库', '无限模式刚到一个没看过的路边点。你会进去看看有什么，还是回主菜单车库找以前存下的零件？',
         [('去路边点，想知道这次随机碰到什么', 'i'), ('回车库，先把已有的车继续整理', 'y')], 'STORE ROAD INFINITE GARAGE'),
        ('大型变色龙加油站与另一段公路', '大型变色龙加油站就在眼前。只剩一点时间，你会去看看更新后店里长什么样，还是继续找下一处路边点？',
         [('看店里，刚好能补上这里的新画面', 'a'), ('继续找，今晚还想碰到不熟的地方', 'i')], 'GARAGE ROAD'),
        ('发现赛道 POI 与保留原计划', '沿途第一次看到 Driften Nuggets 赛道。你会进去看看它的车库，还是先做原来想完成的交件？',
         [('看赛道车库，今天这个新地点比较想弄清楚', 'i'), ('先交件，想把已经答应的事收尾', 'f')], 'CIRCUIT QUEST'),
    ]),
    ('台式电脑里先开哪一页', '虚拟车库电脑的明确入口与选择。', [
        ('教学视频与 Horizon Quests', '车库电脑上有 ChickenMediaPlayer 教学，也有委托页。今晚先打开哪个？',
         [('先看教学，想知道这间车库能做哪些事', 'navigation_information_review'), ('先看委托，想现在就找件可以完成的事', 'f')], 'GARAGE QUEST'),
        ('RS Parts 和定制商店', '电脑可看 RS 零件店和定制店。你刚保存了自己的车，先看缺的外观部件，还是找能给它加点特色的小东西？',
         [('看零件，想先凑齐这一辆的样子', 'f'), ('看小东西，想给这辆车留个自己的标记', 'creative_edit_trial')], 'GARAGE SAVE STYLE'),
        ('显示放置模式的提示或看片', '刚进主菜单车库，放置模式有新提示，电脑也能重看车库介绍。你会先尝试一次摆放，还是先把介绍翻出来？',
         [('试摆放，想边试边看提示有什么用', 'creative_edit_trial'), ('看介绍，想先知道这页是怎么用的', 'navigation_information_review')], 'DISPLAY GARAGE'),
    ]),
    ('委托卡怎么留', '本体 Horizon Quests 的上限、放弃与交付有明确取舍。', [
        ('三项上限不一定填满', 'Horizon Quests 最多能同时接三项。你先只接一个已经有线索的委托，还是把看顺眼的三张都留着？',
         [('只接一个，想知道哪项现在能完成', 'f'), ('接三个，想一路碰到哪一项就处理哪一项', 'pace_flexible')], 'QUEST INFINITE'),
        ('久未找到的委托', '有个走了很久都没碰到的委托，占了最后一格。你会保留它继续找，还是放弃换一个眼下能去看的？',
         [('保留，已经留意了很久，想接着找', 't'), ('换一个，今天想给自己一个能完成的目标', 'pace_flexible')], 'QUEST'),
        ('Express Hub 交件或继续逛', '找到能交给 Express Hub 的游戏零件，旁边又有没看过的地点。你会先去交件，还是先看这个新地点？',
         [('去交件，趁东西在手里把任务完成', 'f'), ('先看地点，倒想知道这里还有什么', 'i')], 'QUEST ROAD'),
    ]),
    ('路上找到的东西去哪里', 'Horizon Locker 槽位、个人携带与跨自有存档。', [
        ('Part Sniffer 对一件旧饰物', '找到一个喜欢的小物件，附近有 Part Sniffer，柜里也有空间。你会送它回车库，还是留车上陪这一段？',
         [('送回车库，之后还能取出来做布置', 'y'), ('先带着，想让这趟游戏里一直有它', 'a')], 'LOCKER STYLE'),
        ('柜子里只留最后一格', 'Horizon Locker 剩最后一格，你想留刚找到的稀罕装饰，也找到另一件还缺的外观件。你会存哪个？',
         [('存装饰，过了这次也许就不好再碰见', 'i'), ('存外观件，想把那台没齐的车接着补完', 'f')], 'LOCKER CAR STYLE'),
        ('新档还是旧档用来领回小物件', '柜里这件旧装饰能在自己的不同存档拿回。你会带去新档布置一下，还是让它继续留给原来的车？',
         [('拿去新档，想看看换环境之后会怎样', 'creative_edit_trial'), ('留原来的车，搭配好之后没打算拆开', 'a')], 'LOCKER SAVE STYLE'),
    ]),
    ('存车选展示还是留给下趟', '以有空位的停车终端、车库与本地展台作决策。', [
        ('Kaiju 新存并选车位', 'Kaiju 刚从停车终端保存，进车库能选空位。你会放到常看的位置，还是留它靠近还在整理的车？',
         [('放常看的位置，想每回进来先看到它', 'a'), ('挨着要整理的车，看两台放一起方便安排', 'y')], 'CAR PARK SAVE'),
        ('Rotor 和 Speedle 展示哪一台', '你的 Rotor GT7 和 Speedle 都存好了，展台一次选一辆。你先叫哪台出来看？',
         [('Rotor，刚存进来还没仔细看过它的样子', 'i'), ('Speedle，一直喜欢它圆圆的轮廓', 'a')], 'CAR GARAGE SAVE'),
        ('停靠车库还是保存路上车辆', '路边终端已显示可存当前这台车。你会先按保存给它留个位置，还是继续游玩，等确定真想留它才回来？',
         [('现在存，能保留这次一路玩到的样子', 'game_recording'), ('先继续玩，想看看它会不会成为我喜欢的车', 'i')], 'SAVE ROAD'),
    ]),
    ('虚拟外观优先改到哪', '只用可用零件外观、Paint Tron 和纯装饰。', [
        ('先试配色或凑原本样式', 'Paint Tron 已开着，车库里这台 Froggy 还有外观件没凑齐。今天是先试配色，还是先找它原来的样式？',
         [('先试颜色，想看看半完工时这车是什么样', 'creative_edit_trial'), ('凑原样，想把这辆车最初的轮廓找回来', 'f')], 'PAINT STYLE CAR'),
        ('把虚拟小物件留在车上或柜里', '游戏里找到一件小饰品，摆放模式可把它挂车上。你会先试一试位置，还是把它收回车库柜？',
         [('试位置，想让车的画面有点特别', 'creative_edit_trial'), ('收柜里，想哪天找到更合适的车再用', 'y')], 'STYLE LOCKER DISPLAY'),
        ('赛道画一面墙或保留白墙', '赛道旁那面墙可以涂鸦。你会先画个背景再拍车，还是保留原来的墙直接拍？',
         [('先做背景，想留一张自己摆过的画面', 'creative_edit_trial'), ('保留原墙，想让车是画面里唯一的重点', 'a')], 'STYLE CIRCUIT'),
    ]),
    ('拍照模式先动什么', '控制游戏取景、灯光和本机画面去向。', [
        ('车库涂鸦取景或车身细节', '车库墙上有你画过的涂鸦。给车拍照时，是把那面墙也留进去，还是只拍车身的细节？',
         [('留墙面，希望看图就知道当时喜欢怎么布置', 'creative_edit_trial'), ('拍车身，想看清这车自己最喜欢的地方', 'a')], 'STYLE SAVE'),
        ('赛道的游戏分数还是照片', 'Driften Nuggets 刚在游戏里留下一次分数。你会先看计分，还是趁光线合适打开拍照模式？',
         [('先看分数，想知道刚才那次记录怎么样', 'management_status_review'), ('先拍照，脑子里已经有那张图的样子', 'a')], 'CIRCUIT STYLE'),
        ('在虚拟展台换车或换角度', '展台上已经是你的 Speedle。照片第一张只够试一个变化，你会动取景角度，还是换另一台已存车看看？',
         [('换角度，想把这台车自己最喜欢的线条拍出来', 'creative_edit_trial'), ('换车，想看同一展台放另一台会是什么样', 'i')], 'STYLE SAVE CAR'),
    ]),
    ('留新档还是留这次的画面', '围绕本体保存、画面模式与软件界面。', [
        ('新存档两种夜景', '新一段无限之旅还没开始。夜景可选默认亮度或暗夜。你会开哪种游戏画面？',
         [('默认，想先看清这次沿路有哪些东西', 'pace_flexible'), ('暗夜，想看看同一游戏夜里能有多不同', 'a')], 'PAINT INFINITE'),
        ('新抗锯齿还是旧画面', '更新后画面里多了 TAA。你会用熟悉的 TSR 继续，还是进游戏看看 TAA 的画面？',
         [('留 TSR，今天主要想继续档里的进度', 'pace_flexible'), ('试 TAA，想对照车库边缘现在显示什么样', 'creative_edit_trial')], 'DISPLAY GARAGE'),
        ('光线变动时留什么', '在新光线下看到了车库布置，沿途存档也能继续。剩一点游戏时间，你会先拍一张车库的样子，还是加载原来的旅行？',
         [('拍车库，这一晚整理到哪儿值得留着', 'game_recording'), ('继续旅行，想早点看到下一个路边点', 'i')], 'PAINT ROAD STYLE GARAGE'),
    ]),
    ('重温的是路边地点还是得到的东西', '回顾本人确实在开放版本中遇到的地点。', [
        ('加油站和赛道两个第一次', '你在路上第一次进过大型变色龙加油站，也进过 Driften Nuggets。想找一段旧存档的话，会选哪次的画面？',
         [('加油站，当时觉得里面的布置比想象丰富', 'i'), ('赛道，记得车库和那一圈灯光是什么样', 'a')], 'GARAGE CIRCUIT ROAD'),
        ('车库接过的委托', '你从车库电脑找过委托，也有一次在无限模式里完全随便逛。最想重温的是最后交件，还是那次碰到新地方？',
         [('最后交件，路上找到的东西终于用上了', 'f'), ('新地方，原来没计划的那段更容易想起来', 'i')], 'QUEST GARAGE INFINITE'),
        ('两种夜景印象', '你在两个档用过明亮夜景和暗夜。现在更想回的是画面容易辨认的那一版，还是更能记住自己第一眼反应的那一版？',
         [('容易辨认的，很快就能想起那个虚拟地方', 'pace_flexible'), ('第一眼更难忘的，游戏氛围一下就不同了', 'a')], 'PAINT ROAD'),
    ]),
    ('存档留下什么会让你回来', '回顾已实际使用的停车位、柜子或可展示车辆。', [
        ('车库两种收藏记忆', '车库里你存过第一辆完整车，也把一路找到的物件放过柜子。再回库里，最先想看什么？',
         [('第一辆车，重新看到它就知道那趟做了什么', 'f'), ('柜里的物件，常常能想起来是哪次随手找到的', 'i')], 'SAVE LOCKER GARAGE'),
        ('柜子跨自己的档后改变什么', '一件饰物从本来存档里找到，后来带进新的存档。现在更怀念原来发现那次，还是把它组进新布置那次？',
         [('发现那次，记得在没想到的地方遇到它', 'i'), ('新布置那次，它变成了我想留的画面', 'creative_edit_trial')], 'LOCKER ROAD STYLE'),
        ('选车位还是上展台', '已经用过存车位，也用过旋转展台。现在再想整理车库，最想做的是把几辆车安排好，还是把最喜欢的那台放上去看？',
         [('安排车位，想到整间车库就想继续整理', 'y'), ('看一台，想回到第一次看成品的感受', 'a')], 'SAVE PARK'),
    ]),
    ('最想留下哪一次外观制作', '回顾已有的配色、虚拟零件与拍照成果。', [
        ('调色和找旧外观件', '你用 Paint Tron 试过颜色，也把一套原样外观凑完整过。哪一次改完后更想打开照片模式？',
         [('试色那次，做出来的样子原来不常见', 'creative_edit_trial'), ('凑齐那次，终于能看到车原来的样子', 'f')], 'PAINT STYLE CAR'),
        ('赛道或车库背景', '你在车库墙面和赛道墙面都试过涂鸦。现在最想留下自己的那张图，是待在车库慢慢布置的，还是在赛道边临时想到的？',
         [('车库，记得自己怎样把整个画面弄顺眼', 'y'), ('赛道，临时想到的那幅最能代表那晚', 'a')], 'STYLE CIRCUIT'),
        ('固定物件设计或另一张景', '你有一张照片拍的是车上的小饰物，另一张拍了路边景。哪张更像自己这一路的故事？',
         [('小饰物，换别人的车不会拍出一样的图', 'creative_edit_trial'), ('路边景，当时本来没想到会遇上它', 'i')], 'STYLE ROAD'),
    ]),
    ('下一回最想在菜单里重新打开什么', '从已实际使用的功能回顾下一次玩什么。', [
        ('整晚先从车库开始或续开旅行', '有一晚你开机后在车库待很久，另一次直接续了路上存档。如果今天还能再选，你更想接哪头？',
         [('车库，想把一台车慢慢理出自己的样子', 'creative_edit_trial'), ('续旅行，想接着往前遇到一点新东西', 'i')], 'GARAGE ROAD INFINITE'),
        ('ChickenMediaPlayer 记住哪一刻', '车库小电脑的教程看过，也自己打开过 Horizon Locker。最喜欢的是第一次弄懂界面，还是第一次取回东西？',
         [('弄懂界面，后来知道该去哪里找功能', 'navigation_information_review'), ('取回东西，路上留下的就这样接到了车库', 'f')], 'GARAGE LOCKER'),
        ('分数或成品图提醒哪一趟', '赛道有过一次你记得住的游戏分数，也拍过 Rotor 的成品图。想给这一段留个记号，会选哪一个？',
         [('游戏分数，以后再开还有一项能对照', 't'), ('成品图，想记住那台车最后长什么样', 'game_recording')], 'CIRCUIT CAR STYLE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DBHPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'DBH_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='适用于本人 Windows 单人公开抢先体验版里能看见的虚拟菜单和已遇到的场景。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='drivebeyondhorizonspc', title='Drive Beyond Horizons（公路探索与车辆装扮）', game_ids=['steam-2625420'],
              scope='Windows Steam 公开抢先体验单人，限车库、无限模式的探索、虚拟装饰与已上线赛道摄影。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['官方英文商品名与简中界面，Steam 可见 279 篇简中评测。DBH 为官方宣传所用简称。',
                               '覆盖 2026 年车库与 Tuning 正式补丁、11 月画面设置；重建分支、测试内容与线上竞争不作前提。',
                               '只写游戏菜单、虚构场景和虚拟外观，无现实修车、驾驶操作或打斗。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='Drive Beyond Horizons · Windows 单人', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
