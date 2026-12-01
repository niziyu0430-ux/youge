"""Original local-mode questions for Assetto Corsa EVO Early Access 0.9.1."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/3058630/Assetto_Corsa_EVO/'
DEV = 'https://assettocorsa.gg/'
UPDATE_02 = DEV + 'assetto-corsa-evo-release-0-2/'
UPDATE_04 = DEV + 'assetto-corsa-evo-release-0-4-out-now/'
UPDATE_05 = DEV + 'assetto-corsa-evo-release-0-5-out-now/'
UPDATE_09 = DEV + 'assetto-corsa-evo-early-access-09-out-now/'
SUPPORT_09 = ('https://support.505games.com/hc/en/assetto-corsa-evo/articles/'
              'assetto-corsa-evo-0-9-update-steam-45')
NEWS = 'https://steamcommunity.com/app/3058630/allnews/'


def source(key, title, url, supports, limits, kind='developer'):
    return {'id': f'ACEVO_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    source('STORE', 'Steam 简中商店 · 原生 PC、本体和中文名', STEAM + '?l=schinese',
           ['Steam App 3058630，是《神力科莎EVO》独立作品', 'Windows、单人、简体中文界面、抢先体验'],
           '只就目前已发布的 Windows 正篇单人内容出题，和原版、竞速版以及拉力版分开。', 'official_store'),
    source('SINGLE', 'Steam 本体说明 · 单人练习和快速赛', STEAM,
           ['单人菜单含 Practice 和 Quick Race', '铃鹿、拉古纳塞卡、富士和巴瑟斯特已在首批本体名单'],
           '只用普通单人练习和快速赛，不使用联网提交成绩的特殊活动。', 'official_store'),
    source('OPEN', 'KUNOS 0.2 公告 · 单机开放模式和可直接选用的车库', UPDATE_02,
           ['Open Mode 可完全离线进入，车辆和游戏内自定义可直接选择，不依赖驾照或进度'],
           '开放模式是普通单机入口，和尚未在此版本上线的开放世界是不同功能。'),
    source('WEEKEND', 'KUNOS 0.2 公告 · 自定义比赛周末', UPDATE_02,
           ['可在正赛前组合练习、排位和热身', '赛段可按圈数或时间配置'],
           '题面仅限已开放的单机自建赛程，不采用联机赛事的强制进站。'),
    source('AI', 'KUNOS 0.2 公告实机图 · 自定义 AI 发车阵容', UPDATE_02,
           ['自定义 AI 发车阵容中的车位、对手和赛事设置', '可分别设置 AI 水平与激进度'],
           '改动仅作用于本地游戏电脑对手，不保证名次和过程。'),
    source('REPLAY', 'KUNOS 0.2 公告实机图 · 回放库', UPDATE_02,
           ['可保存和重看单圈或全场比赛', '回放有慢放和多种镜头'],
           '只能访问实际已保存的游戏录像，保存行为不依赖在线榜单。'),
    source('LEGACY', 'KUNOS 0.2 公告 · Donington、COTA 和可选旧车', UPDATE_02,
           ['本体有多宁顿公园、美国赛道 COTA', '初代 Mazda MX-5 NA、Honda NSX-R、Lotus Exige V6 Cup、Porsche 911 Turbo 3.6 [964]'],
           '本体名单和游戏画面为准，仅讨论单机选车。'),
    source('NURB', 'KUNOS 0.4 公告 · 纽北和 Oulton Park 布局', UPDATE_04,
           ['纽北有多个赛道版本，包括 Touristenfahrten', '奥尔顿公园两个布局；蒙扎和 Road Atlanta 已加入'],
           'Touristenfahrten 在题中指 0.4 已提供的赛道版本，不取后续开放地图。'),
    source('MAP', 'KUNOS 0.4 公告 · 维修区屏幕和 HUD 小地图', UPDATE_04,
           ['赛道图在 HUD 和维修区界面显示', '通知、挡位和轮胎组件已发布'],
           '只关注游戏提示和界面，不由这些组件推出现实操作。'),
    source('BASE04', 'KUNOS 0.4 公告 · 车库和声音', UPDATE_04,
           ['Ferrari SF-25、Ferrari Daytona SP3、Toyota Supra Turbo RZ 已加入', '本体 MK IV Supra 有普通与漂移两个版本',
            '游戏中的环境、发动机、变速箱及雨滴声音各有表现'],
           '只回顾游戏的声音、镜头和选车界面。'),
    source('MULTI05', 'KUNOS 0.5 公告 · 多布局赛道和新车', UPDATE_05,
           ['Watkins Glen 和 Paul Ricard 各有四种布局', 'Toyota AE86、初代 Golf 和 Porsche 911 GT3 RS 已加入'],
           '只取正式提供的布局，玩家按本地选择画面确认。'),
    source('FREECAM', 'KUNOS 0.5 公告 · 已开放的早期自由镜头', UPDATE_05,
           ['可用自由镜头观看车、赛道和回放', '自由镜头是早期版本，可从其他角度观看'],
           '以回放中的自由取景为限，不把功能写成专门的摄影模式。'),
    source('ROSTER', 'KUNOS 官网 · 赛道布局和本体体验', DEV + 'assetto-corsa-evo/',
           ['纽博格林 GP 和 Sprint；纽北标准与 Touristenfahrten；奥尔顿 GP 和 Fosters',
            '多宁顿公园游戏画面有雨；游戏提供动态天气及不同时间环境音'],
           '只取已上线赛道，不取路线图或开放世界展示。'),
    source('PAINT', 'Steam 官方更新说明 · 0.7 与 0.8 的车库界面', STEAM + '?l=english',
           ['车辆版本选择屏有规格页，喷漆间有车牌选择器，展示厅有场景选择器',
            'Golf 8 R、KTM X-Bow GT2/GT4、Kyalami 已在 0.8 发布', 'Datsun 240Z 与 2019 Porsche 935 已在 0.7 发布'],
           '只用内置车库外观、规格和展示选项，不要求导入改装及素材。', 'official_store'),
    source('SETTINGS', '505 官方 0.9 补丁 · 单机辅助和实时画面预览', SUPPORT_09,
           ['单机辅助菜单有损伤比例', '画面选项中曝光偏差、曝光融合、后处理预设可直接预览',
            '开发者提到修正下雨赛段的雨滴和回放 TV 镜头'],
           '只使用本地画面和辅助界面；多人强制进站及联网榜单均不在出题范围。', 'official_support'),
    source('CARS09', 'KUNOS 0.9 公告 · Mazda RX-7 和两款 Audi R8', UPDATE_09,
           ['公开版加入 Mazda RX-7 FD Spirit R Type A、Audi R8 V10 performance quattro、Audi R8 LMS GT2'],
           '仅选本体公开车辆，分清公路版和 GT2 赛车。'),
    source('CURRENT', 'Steam 开发者公告 · 0.9.1 已发布与 0.10 时间', NEWS,
           ['0.9.1 加入 Golf 8 R 特殊涂装及 TrackIR', '当日所查 0.10 开放世界公告发布日期为 2026-12-09'],
           '2026-12-01 以 0.9.1 公共抢先体验版做题，排除开放世界、测试分支及重做规划。'),
    source('WEATHER', '原版实机手册图 · Single Player / Weather 设置页',
           'https://api.pageplace.de/preview/DT0400.9783832857110_A62767866/preview-9783832857110_A62767866.pdf',
           ['附有 Assetto Corsa EVO 单人天气设置界面实机截屏'],
           '只使用游戏单人天气设置，不采用手册的现实驾驶理论。', 'firsthand_gameplay'),
]


def scene(title, prompt, choices, sources, limit):
    return title, prompt, choices, sources.split(), limit


GROUPS = [
    ('今晚开哪种单机局', '按 EVO 已上线的赛程入口和时间安排决定先玩什么。', [
        scene('多宁顿的单人菜单', '今晚只想玩十来分钟。多宁顿能单独练习，也能开快速赛。你选哪一个？',
              [('独自练习，想隔多久停都行', 'pace_flexible'), ('开快速赛，想结束时有一张名次表', 'k')],
              'SINGLE LEGACY', '使用普通单人练习和快速赛，十来分钟仅指玩家空闲时间。'),
        scene('美国赛道的自建周末', '你在美国赛道建周末。正赛前还能留一个环节，想加练习还是排位？',
              [('留练习，先有一段不争名次的时间', 't'), ('留排位，让排位结果排出发车顺序', 'k')],
              'SINGLE LEGACY WEEKEND', '本地自建周末，无需参与官方赛程。'),
        scene('富士的赛程长度设置', '富士周末的正赛长度可以按时间或圈数设。你今天会按哪种排？',
              [('按时间，想留出确定的一段游戏时间', 'pace_flexible'), ('按圈数，想看最后几圈的倒数', 'f')],
              'WEEKEND SINGLE', '只使用本地赛段长度单位。'),
    ]),
    ('电脑对手怎么排', '用自定义 AI 界面决定本场和谁一起跑，以及希望比什么。', [
        scene('铃鹿的 AI 水平', '上一场铃鹿的电脑全在你身后。重开前，你会提高 AI 水平，还是留住原设置再跑一次？',
              [('提高一点，想和前后都有车的阵容比一局', 'k'), ('留原设置，想对照自己两次的成绩', 't')],
              'AI SINGLE', '只调整本地 AI 水平；之后的名次和阵容间距不保证。'),
        scene('激进度要不要动', '拉古纳塞卡的 AI 水平刚好适合你。你会留住这个水平，另外试一下激进度吗？',
              [('只改激进度，想看这一项会让电脑跑法有多大变化', 'compare_available_setup'),
               ('两个都留，想和熟悉的那组电脑接着跑', 'h')],
              'AI SINGLE', '讨论自建赛的 AI 设定；两项均以当前本地菜单为准。'),
        scene('待选车位', '自定义发车表还有空位。你想排一组车名都熟的对手，还是加几台平常没见过的？',
              [('用熟悉的车，想把这组阵容保留下来再比', 'systems_builder'),
               ('加生面孔，想从比赛里认识它们', 'w')],
              'AI OPEN PAINT', '限当前可加入本地 AI 名单的本体车型。'),
    ]),
    ('从车库带哪一台', '在外形、驾驶感受和已熟悉的车型之间作取舍。', [
        scene('EVO 两款 R8', '选车页有 R8 公路版和 R8 LMS GT2。只够玩一局，你更想开哪台？',
              [('开公路版，想看看日常用车的座舱', 'a'), ('开 GT2，想试它在游戏里的比赛感', 'available_operation_trial')],
              'CARS09 OPEN', '车型均在本体 0.9 公开车库，两车只在单人练习中比较。'),
        scene('选车页看规格', '普通 Supra 和漂移版都在。你想在版本页对照规格，还是挑一辆进练习看手感？',
              [('先看规格页，想确认游戏把两个版本哪里分开了', 'game_reference_first'),
               ('先开进练习，想用实际游玩来选', 'available_operation_trial')],
              'BASE04 PAINT OPEN', '游戏内原厂和漂移预设均可选，只问菜单及感受。'),
        scene('车库里两个年代', '车库看到 Datsun 240Z 和 Porsche 935。进单人练习前，你会点哪台？',
              [('240Z，想在游戏里看看那台老车', 'r'), ('935，想试一台自己少开的赛道车', 'i')],
              'PAINT OPEN', 'Porsche 935 使用 0.7 已发布的 2019 (991) 版本。'),
    ]),
    ('同一条赛道选哪张图', '在本体已经可选的长短布局之间取舍。', [
        scene('奥尔顿的两个布局', '奥尔顿公园同时有 GP 和 Fosters 布局。你常跑 GP，这次会换吗？',
              [('换 Fosters，想看看同一赛道连法变了哪里', 'w'), ('留 GP，想和保存过的那次对照', 't')],
              'NURB ROSTER', '两布局均为正式本体，历史成绩无需自动叠加。'),
        scene('皮卡尔布局小图', '保罗·里卡尔的四个布局都摊在选图页。你先挑个新布局，还是回上次那条？',
              [('先看轮廓，挑一条走向差最多的', 'navigation_information_review'), ('回上次那条，今天只换车', 'compare_available_setup')],
              'MULTI05 OPEN', '只用本体四种布局。'),
        scene('纽博格林的两段时间', '纽博格林 GP 和 Sprint 都能开练习。现在空闲不长，你会从哪张图开一局？',
              [('Sprint，想在短布局里完整跑几个来回', 'pace_flexible'), ('GP，想重温自己记得的全长布局', 'r')],
              'NURB ROSTER SINGLE', '使用已上线的闭合场地赛道，Sprint 不指 0.10 公路活动。'),
    ]),
    ('赛道上的界面看什么', '用赛道图和本地游戏的画面辅助决定从哪里了解当局。', [
        scene('纽北发车前的小地图', '第一次点开纽北标准赛道。维修区屏幕有赛道图，你会先看它，还是直接开始练习？',
              [('先看图，想把一圈大致的走向认出来', 'navigation_information_review'),
               ('先进练习，想边玩边认识这圈', 'available_operation_trial')],
              'MAP NURB SINGLE', '本地游戏场地的赛道图，仅比较查看时机。'),
        scene('赛中画面实时预览', '0.9 的画面设置能边改边看。车内画面看着太暗，你想先改曝光还是先换后处理预设？',
              [('先改曝光，想只看亮度变了多少', 'compare_available_setup'), ('先试预设，想看整幅画面的色调', 'creative_option_review')],
              'SETTINGS', '只看本地画面，按设备显示和游戏设置可用性判断。'),
        scene('下局准备试辆新车', '单人辅助菜单有损伤比例。第一次开 SF-25 进练习，你会把比例调低，还是保留平常设置？',
              [('调低，想给自己多留点试车时间', 'pace_flexible'), ('照旧，想保留平常那套游戏规则', 'route_choice')],
              'SETTINGS BASE04 SINGLE', '只改变游戏单人辅助的虚拟损伤，不给参数。'),
    ]),
    ('设置这局的天气', '用原版的单人赛道和天气体验决定留住还是改变场景。', [
        scene('多宁顿的雨天', '单人天气页能改条件。你已经在多宁顿跑过晴天，下局想保持晴天还是看看雨景？',
              [('留晴天，想确认熟悉的画面还有哪些地方没看清', 't'), ('选雨天，想看看同一张图湿了是什么样', 'i')],
              'WEATHER ROSTER LEGACY', '实践仅指 PC 本地单人练习预设，不涉及现实驾驶。'),
        scene('夜里的法拉利', '刚在蒙扎玩完一局夜场。想继续开 Daytona SP3，你会再开一个夜场还是换到白天？',
              [('再开夜场，想留住车灯照到赛道时的画面', 'a'), ('换白天，想把车里和看台看得更清楚', 'w')],
              'BASE04 NURB WEATHER', '只比较本地练习的时段和画面，以当前页面选项为准。'),
        scene('先换时段还是先换赛道', '刚跑完巴瑟斯特的白天练习。还剩一局，你会留赛道换时段，还是保留白天换富士？',
              [('留巴瑟斯特，想看同一段风景变成另一种光线', 'a'), ('换富士，想用新的路线收尾', 'w')],
              'SINGLE WEATHER ROSTER', '仅用同版本已选的本体练习和时段设置。'),
    ]),
    ('回放库下一步', '从保存、复看和取景选择想留下的部分。', [
        scene('蒙扎回放留哪一场', '回放库里有一段蒙扎单圈和一场蒙扎比赛。今晚只回看一段，你点哪个？',
              [('单圈，想再看那段自己跑顺了的过程', 't'), ('整场，想从头看看几辆车的位置怎么变', 'navigation_information_review')],
              'REPLAY NURB', '两段录像都已实际保存，可以在本地查看。'),
        scene('一瞬间怎么复看', '富士赛后的录像里，两辆车在同一个画面做了位置交换。你先切慢放还是先换镜头？',
              [('先慢放，想看清两辆车谁先过去', 'navigation_information_review'),
               ('先换机位，想看镜头外的车当时在哪', 'w')],
              'REPLAY SINGLE', '录像确实录到该段，回放中可切慢速或现有机位。'),
        scene('取景时从哪里看', '回放里有一段 Golf 8 R 在 Kyalami 的画面。你会留转播视角，还是用自由镜头选一个角度？',
              [('保留转播视角，喜欢像看一场完整赛事的画面', 'a'),
               ('用自由镜头，想让车和赛道标志出现在同一个画面里', 'creative_option_review')],
              'FREECAM REPLAY PAINT SETTINGS', '采用本地实装回放和自由镜头，不需要截图工具。'),
    ]),
    ('车库外观先看哪里', '从 EVO 的本体外观菜单选择车牌、涂装或展示。', [
        scene('高尔夫特殊涂装', 'Golf 8 R 现在有特殊涂装。准备跑 Kyalami，你想换这款还是用原来的车色？',
              [('换特殊涂装，想在回放里一眼就认出这台', 'creative_option_review'),
               ('留原来的色，想继续用自己认得的那台车', 'h')],
              'CURRENT PAINT OPEN', '0.9.1 的内置特殊涂装已发布，不要求下载玩家外观。'),
        scene('先看车牌还是先开车', 'RX-7 在喷漆间能选车牌。上赛道前，你会先改一块自己的牌，还是现在就开一局？',
              [('先改车牌，想让录像里的车有个自己的记号', 'creative_option_review'),
               ('先开一局，刚选的车想马上在游戏里试试', 'available_operation_trial')],
              'CARS09 PAINT OPEN', '游戏中车牌为虚拟外观，不涉及照片或真实牌照。'),
        scene('展示厅有场景可换', 'AE86 在车库里刚选好。你会换个展示厅场景看看它，还是直接带它去练习？',
              [('换场景，想看看同一车色在另一种灯光里什么样', 'creative_option_review'),
               ('进练习，想在赛道画面里看看它', 'available_operation_trial')],
              'PAINT MULTI05 SINGLE', '使用本地展示场景及本体单机练习，不承诺展厅资源以外功能。'),
    ]),
    ('记住的是哪一个环节', '回顾本体单人比赛周末、发车阵容或练习。', [
        scene('美国赛道比赛周末', '玩过美国赛道的自建周末后，你最容易想起排位结束的成绩，还是正赛开始时的车阵？',
              [('排位成绩，当时终于知道自己能在哪儿发车', 'k'), ('正赛里的车阵，突然感觉这周末真开始了', 'f')],
              'WEEKEND LEGACY AI', '玩家确实开过包含排位的完整本地周末。'),
        scene('组过一次 AI 阵容', '想起你自己挑的电脑阵容。记得最清楚的是排出想要的名单，还是赛中出了没料到的局面？',
              [('那张名单，几台想看在一起的车总算排好了', 'systems_builder'),
               ('那个赛中场面，跑之前根本没想到会这样', 'i')],
              'AI SINGLE', '回顾自己配置过的本地 AI 和实际结果。'),
        scene('不赶时间的多宁顿', '有次只在多宁顿练习，没开正赛。你后来更惦记跑顺的一圈，还是第一次认出那几个弯？',
              [('跑顺的一圈，想把它当下次的比较目标', 't'), ('第一次认出弯道，感觉这张图突然熟了', 'w')],
              'LEGACY SINGLE MAP', '只回顾个人练习和实际见过的赛道，不要求计时排行。'),
    ]),
    ('本体车型给你留下什么', '回顾车库里真正玩过的车型、比赛中的画面与声音。', [
        scene('原版 MX-5 NA 的座舱', '回想在 EVO 开初代 MX-5。你先想起它的老式座舱，还是在练习里一圈比一圈熟？',
              [('老式座舱，进游戏第一眼就被它吸引了', 'a'), ('一圈圈跑熟，最后觉得自己懂了这台车', 't')],
              'LEGACY SINGLE', '只回顾游戏里实际开过的初代 MX-5 NA。'),
        scene('两种位置听 Supra', '你用游戏里的 Supra 跑过也看过回放。哪段声音更容易让你想起这台车？',
              [('车里听见的声音，能想起自己在驾驶位的感觉', 'f'),
               ('回放里车从镜头前过去那一下，好像又看到它出现', 'a')],
              'BASE04 PAINT REPLAY', '游戏内音效及录像；两段都是玩家确实听过的版本。'),
        scene('同一张图换了 R8', '在同一条赛道开过两款 R8。你更在意试出了区别，还是找到了想继续开的一台？',
              [('体验不同，想接着找下一对同名不同版本的车', 'i'),
               ('找到了那台，下一次想选它好好玩一场', 't')],
              'CARS09 SINGLE OPEN', '两款已发布的本体车均实际玩过。'),
    ]),
    ('赛道哪个画面浮出来', '用玩家记得的地图、赛道和条件区分重视的体验。', [
        scene('纽北入口和赛道轮廓', '回想 0.4 已加入的纽北游客赛道布局。你先记起游戏里的入口，还是跑完后看懂了地图？',
              [('入口和道闸，刚进这张图的画面留得最久', 'a'), ('那圈的地图，跑完后路线终于能连起来', 'navigation_information_review')],
              'NURB ROSTER MAP', '题中指 Touristenfahrten 的赛道入口，和开放地图无关。'),
        scene('沃特金斯格伦不同布局', '你换过沃特金斯格伦布局，哪一种感觉更想再来一次？',
              [('同名赛道里发现一段自己没走过的路', 'w'), ('碰到两种布局共用的地段，感觉一下子认出了老地方', 'r')],
              'MULTI05 SINGLE', '已玩过有共用部分的本体布局，回顾实际经过的赛段。'),
        scene('雨里的多宁顿记忆', '想起有雨的多宁顿练习。你更容易记住车窗的雨滴，还是赛道上的反光？',
              [('车窗上的雨，记得坐在车里的那个感觉', 'f'), ('赛道上那块反光，换回晴天还想起它', 'a')],
              'ROSTER WEATHER SETTINGS', '仅回顾游戏已有的雨天视觉效果。'),
    ]),
    ('哪些小功能会让你再打开', '回顾 0.9.1 实际可用的回放、车库和 PC 体验。', [
        scene('回放库的旧录像', '你下次翻回放库，最想找回的一段是第一次跑完的全场，还是自己常重播的一小段？',
              [('第一次跑完全场，想记住那次完整跑完的过程', 's'),
               ('常重播的一小段，想换个镜头再看看有什么细节', 'navigation_information_review')],
              'REPLAY FREECAM', '录像来自本地回放库，短片段可以在已保存的比赛中定位。'),
        scene('车库里调过的颜色', '你在 EVO 留过一辆改过外观的车。回忆起来，先想到展示厅里的车色，还是它出现在赛道上的样子？',
              [('展示厅的车色，记得自己最后选了哪一种', 'creative_option_review'),
               ('它上赛道的样子，感觉这辆车开始有自己的经历', 's')],
              'OPEN PAINT FREECAM', '回顾游戏内编辑过的真实外观；不依赖外部涂装。'),
        scene('第一次用驾驶位转头', '用过 0.9.1 的 TrackIR 之后，哪一点让你更想用它再跑一局？',
              [('车内四周能多看点，感觉自己就在那辆车里', 'a'),
               ('习惯了转头就能看向别处，玩起来少一个界面操作', 't')],
              'CURRENT STORE', '只回顾兼容外设的亲身体验；无外设的玩家可直接换题。'),
    ]),
]


def make_slot(number, group):
    title, purpose, scenes = group
    slot_id = f'ACEVOPC{number:02d}'
    variants = []
    for index, (variant_key, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        name, prompt, choices, sources, limit = entry
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'id': f'{slot_id}.{variant_key}', 'scene': name, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'ACEVO_{key}' for key in sources], 'modes': [],
            'options': [{'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                        for position, (label, signal) in enumerate(ordered)],
            'design_purpose': purpose, 'interpretation_boundary': limit,
        })
    return {'id': slot_id, 'number': number, 'scene': title, 'variants': variants}


PACKS = [{
    'id': 'assettocorsaevoea', 'title': '神力科莎 EVO', 'game_ids': ['steam-3058630'],
    'scope': 'Steam Windows 抢先体验公开版 0.9.1 的本体单人练习、快速赛、周末、回放和车库。',
    'author_review': 'edition_verified_official_mechanics_checked_and_copy_reviewed',
    'player_trial': 'not_performed', 'status': 'released_exploratory',
    'editorial_notes': ['2026-12-01 核对 PC 抢先体验公开版。题面只使用已发布且可从单人界面进入的功能。',
                        '排除 0.10 的开放世界、测试分支、学院重做、线上特殊活动与游戏外操作。',
                        '12 道专属题加 4 道跨游戏题，最多补问 2 道，专属题各有 2 道换题。'],
    'modes': [{'id': 'default', 'label': '神力科莎 EVO · PC 抢先体验单人', 'initial_variants': {}}],
    'slots': [make_slot(number, group) for number, group in enumerate(GROUPS, 1)],
}]
