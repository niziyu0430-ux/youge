"""Questionnaire for the Windows Steam Transport Fever 3 base game."""

from question_authoring import SIGNALS, pack


PREFIX = 'TF33493540'
MANUAL = 'https://wiki.transportfever3.com/doku.php?id=gamemanual:'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
        'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Urban Games 与 Paradox 简体中文 Steam 商店',
              'https://store.steampowered.com/app/3493540/Transport_Fever_3/?l=schinese', 'developer',
              ['Windows、三代本体、2026-09-29、简中正文称《狂热运输 3》'], '独立商品标题仍然显示英文。'),
    reference('BUILD', 'SteamDB Windows 正式构建', 'https://steamdb.info/app/3493540/depots/',
              'store_build_history', ['Windows depot 3493542、public 26643808（2026-11-19）'], '仅标准版本。'),
    reference('PATCH', 'Urban Games 正式补丁说明', 'https://wiki.transportfever3.com/doku.php?id=releasenotes',
              'developer', ['正式 40444，线路按货物、乘客或错误筛选，替代站台，车辆商店改动'], '只用 40444 已上线功能。'),
    reference('LINE', 'Urban Games 手册：线路、站台和车辆', MANUAL + 'management:linesvehicles', 'developer',
              ['线路颜色，装货、货类比例、任一货物满载和所有货物满载、替代站台、运输量和盈亏'], '任一或所有的差异只放在有不同车厢或舱室的载具。'),
    reference('STATS', 'Urban Games 手册：统计与数据图层', MANUAL + 'management:statisticsdatalayers', 'developer',
              ['线路报错、车辆利用率、站点拥挤、仓储、城镇人口；客流、货流、货物满意度、噪音和交通图层'], '以 40444 的正式界面为准。'),
    reference('WH', 'Urban Games 手册：通用仓库与专业模块', MANUAL + 'infrastructure:warehouses', 'developer',
              ['通用仓可混放、分类型仓每模块只能设一种货、暂停送达计时、加快装卸、覆盖范围和仓库统计'], '仓库用于车辆间中转，不自动给附近商户供货。'),
    reference('CITY', 'Urban Games 手册：本体城镇详情', MANUAL + 'simulation:towns', 'developer',
              ['城镇经验和等级、商住工区、声望评级、供应、商区新增需求与庆祝、历史保留建筑'], '只比较模拟参数及城镇管理。'),
    reference('RES', 'Urban Games 手册：居民个体模拟', MANUAL + 'simulation:overview', 'developer',
              ['居民居住、购物、工作与幸福日志，公共与私人交通偏好'], '只采用游戏内可点开的人物。'),
    reference('FIN', 'Urban Games 手册：公司与财务',
              'https://nnbuzahb.transportfever3.com/doku.php?id=gamemanual:management:companyandfinances', 'developer',
              ['收支、资产统计和贷款、送达时限、公司人口等级、总部、地标、推广活动和探勘'], '只涉及游戏中的虚拟余额和设定。'),
    reference('SUB', 'Urban Games 手册：补贴合同',
              'https://nnbuzahb.transportfever3.com/doku.php?id=gamemanual:management:subsidies', 'developer',
              ['接受或拒绝、期限、城市供货、产业供货、城市直达线路、奖励面板'], '不假设每个新档都会同时刷到所有类型。'),
    reference('SHOP', 'Urban Games 手册：原版车辆商店与车况', MANUAL + 'management:linesvehicles#vehicle_store_window',
              'developer', ['机车及车厢分类、车队编组、噪音、载客舒适度、维护、配色及车辆盈亏'], '题面仅比较当前年代已可用的车辆。'),
    reference('DEPOT', 'Urban Games 手册：车站模块和车库', MANUAL + 'infrastructure:stationsdepots', 'developer',
              ['车站候车区、客货组合、车库与维护设施职责'], '只描述原生建筑菜单中的选项。'),
    reference('FREE', 'Urban Games 手册：自由游戏设置', MANUAL + 'gamemodes:freegame', 'developer',
              ['标准自由模式的气候、年代、补贴可用性和灵敏度、装载与地图生成'], '不依赖模组工具或豪华版。'),
    reference('MAP', 'Urban Games 手册：地图编辑器', MANUAL + 'gamemodes:mapeditor', 'developer',
              ['地图生成、种子、地形、城市、产业保留、编辑地图后用于自由游戏'], '不假定编辑器本身能运行线路。'),
    reference('STORY', 'Urban Games 手册：本体战役与星章', MANUAL + 'gamemodes:campaign', 'developer',
              ['新奥尔良狂欢节、辛普朗隧道星级、考古任务、伍德斯托克观众和乐器、马尼拉补贴和跨岛铁路'],
              '采用实际游戏章节目标，中文地名为常见翻译。'),
    reference('CARGO', 'Urban Games 手册：产业和货物', MANUAL + 'simulation:industriescargos', 'developer',
              ['可互作原料或城市消耗的货类，产业供应与需求、货物流向图及年度数据'], '原版运输路线的产业图标。'),
    reference('VIDEO', 'Urban Games 模拟经营实机演示', 'https://www.youtube.com/watch?v=yrDfByRhl6Q', 'developer',
              ['公司发展、不同交通和城市界面'], '以正式版手册复核每项机制。'),
]


SLOTS = [
    ('第一条线路改哪里', '在原生线路菜单中比较客货筛选、装卸规则和线路记录。', [
        ('线路管理器有点满。你会先筛出货运线，还是先筛报错线路，把红色提示看完？', 'PATCH LINE STATS',
         [('先筛货运，想一条条看清手里的送货线', 'y'), ('先看报错，想弄明白是哪一段出了问题', 'p')]),
        ('同一列车挂了两种货车厢。你会让它等其中一种装满就开，还是等两种都装满？', 'LINE CARGO',
         [('一种满就走，想让这班车别被另一种货拖住', 'f'), ('等两种齐了，这趟出门我想把车用足', 'y')]),
        ('两个站台都能停这条客线。你会在线路菜单加备用站台，还是先留原样，看看哪几班受影响？', 'PATCH LINE STATS',
         [('先设备用站台，想让线路多一个可选位置', 'y'), ('先翻站点和班距的数据，弄清到底哪里在等', 'f')]),
    ]),
    ('给中转货留位置', '通过第三代新增仓储选择考察多货种、时限与容量。', [
        ('中转库要同时接原油和燃油。你会先建一个通用仓，还是为两种油各留一个液体模块？', 'WH LINE CARGO',
         [('先建通用仓，想给以后不同的货也留个位置', 'i'), ('分开设液体模块，希望这类货在仓里不继续计时', 'y')]),
        ('专用仓只打算再加一格。你会给已经堆满的货扩容量，还是给刚接进来的新货开一格？', 'WH CARGO STATS',
         [('给老货扩，先把已在运行的线路接稳', 'y'), ('给新货留位置，想试试这次能接出哪条产业线', 'w')]),
        ('进仓时一批货的剩余送达时间已经不多。你先看库存里的时限，还是开货物满意度看哪里变红？', 'WH STATS FIN',
         [('看库存，先弄清这批货还剩多少时间', 'y'), ('开地图图层，想把延时的路段找出来', 'p')]),
    ]),
    ('城市等级刚涨', '以第三代的城镇经验、供应及居民窗口形成行动取舍。', [
        ('城镇到 5 级，商区多了一种新需求。你这轮先接它的货，还是先补现有公交？', 'CITY STATS LINE',
         [('先送新货，想把刚开的需求接进现有网络', 'y'), ('先补公交，想继续把老城区的日常出行做顺', 'h')]),
        ('城镇增长放慢了，面板上噪音和交通都不理想。你先点开哪个图层查？', 'CITY STATS',
         [('看噪音，想弄明白哪几栋住宅受影响', 'h'), ('看交通，想从地图上找出哪段路一直堵', 'p')]),
        ('车站附近一位居民说等车太久。你先看他的出行记录，还是去城镇面板看大家的去向？', 'RES CITY STATS',
         [('看这位居民，想知道他每天跑的是哪几站', 'o'), ('看城镇的客运供应，想先确认这样的情况有多少', 'y')]),
    ]),
    ('公司账面只有一笔', '在虚拟公司账户、车辆和地标菜单中区分长期规划。', [
        ('账上终于够提前还一笔贷款，车库也有你想买的新车。你会优先动哪笔钱？', 'FIN SHOP',
         [('先还贷款，想让这张账的月度开支轻一点', 'y'), ('先买新车，最想看的那段运输终于能开起来', 'b')]),
        ('资产页能看货种曲线，财务页能查各运输方式的开支。刚改完一条船线，你先翻哪页？', 'FIN LINE STATS',
         [('看货运曲线，想验证这次运量涨了没有', 'f'), ('翻财务明细，想弄清船线花的钱都在哪儿', 'y')]),
        ('公司刚升到有新总部模块的等级，地图也能放一个地标。预算和货只想先投一处，你选什么？', 'FIN CITY FREE',
         [('先扩总部，喜欢看到整家公司有个新的样子', 'g'), ('先筹地标的货，想在城里留下一处看得见的变化', 'h')]),
    ]),
    ('补贴这份要不要接', '利用本体补贴的期限、目标及完整界面区分决策。', [
        ('城里发来限期供货补贴。你会按期限接下，还是先把自己正在运的货稳定下来？', 'SUB FIN CITY',
         [('接下，当前的运力刚好能试这项期限目标', 'q'), ('先不接，想让原本的货线先跑顺', 'y')]),
        ('同一天看到了城市直达客运和给工厂供货两份补贴。只接一份，你选哪张？', 'SUB CARGO CITY',
         [('做直达客运，想让两座城里的人能直接来往', 'o'), ('做工厂供货，想把还没运起来的产线盘活', 'y')]),
        ('新档不想改地图，只想调整补贴设定。你会改报价出现的频率，还是改合同的风险和期限？', 'FREE SUB',
         [('改出现频率，想控制平时有多少可接的事', 'q'), ('改风险，想在同样的路线面对更紧的时间', 't')]),
    ]),
    ('车库里怎么选车', '用第三代车辆商店、维护与车站模块做可执行选择。', [
        ('车店两款公交都能买。一款载客多，另一款更舒适。现有线路只换一台，你先试哪台？', 'SHOP CITY STATS',
         [('试载客多的，先看站台上还有多少人等', 'f'), ('试更舒适的，我想看看乘客对新车有什么感觉', 'h')]),
        ('老车的状态和维护历史都能点开。你会继续维护它，还是换台更低噪音的新车型？', 'SHOP DEPOT CITY',
         [('先维护，这条线我还想保留原来的车型', 'r'), ('换新车型，想看看住宅旁边的噪音图会不会变', 'f')]),
        ('车站的候车区快满了，你会先加候车空间，还是先给线路里加一辆车？', 'DEPOT LINE STATS',
         [('先加候车空间，想把这座站的等候条件弄好', 'h'), ('先加一辆车，想让人尽快坐上下一班', 'y')]),
    ]),
    ('自由档先设哪一项', '借助随机地图、起始年代与编辑器反映玩家的开档关注。', [
        ('新自由档想换一张图。你会生成有峡湾的亚寒带，还是换到能出现小岛的热带？', 'FREE STEAM VIDEO',
         [('选亚寒带，想在峡湾之间找合适的城镇', 'w'), ('选热带，想试试几座岛上不同的运输组合', 'i')]),
        ('同一张地图要重开。你选从 1900 年逐步等新车，还是从近年代直接挑熟悉的车型？', 'FREE SHOP',
         [('从 1900 年来，想看一路出现了什么新车型', 'g'), ('从近年代开，想先把想到的线路摆出来', 'b')]),
        ('编辑器里已画好地形。你想保留城镇重排产业，还是保留产业、重新放城镇？', 'MAP CARGO CITY',
         [('先动产业，想在不换城市的情况下换一套供应路线', 'y'), ('先动城镇，想让客运从一开始就有不同去向', 'i')]),
    ]),
    ('战役页亮了两种目标', '用实际主线、小任务与可重开的勋章目标做不同选择。', [
        ('伍德斯托克演出已够 500 名观众。你想再等一批冲更高星，还是把目标转去找乐器？', 'STORY',
         [('等更多观众，想看看这一趟能拿到几颗星', 'k'), ('去找乐器，想把这关的额外勋章也拿到手', 'c')]),
        ('辛普朗隧道这关还有时间。你想冲 1923 年前送够 300 名乘客，还是先接送采尔马特滑雪客？', 'STORY',
         [('先冲时限，想把上次差了一点的星数补上', 't'), ('先接滑雪客，没走过的支线我更想看看', 'w')]),
        ('马尼拉战役的补贴已经做够五份。你会再接几张冲星，还是把时间留给额外的跨岛铁路目标？', 'STORY SUB',
         [('接着做补贴，想把这关的星数再提一级', 'k'), ('做跨岛铁路，想把这张地图上的专属项目补全', 'c')]),
    ]),
    ('第一次看懂一张图', '回忆三代地图和图表中真正影响游戏体验的反馈。', [
        ('第一次开客流图时，你更记得公共和私人交通分出颜色，还是城镇居民的具体出行线路？', 'STATS RES CITY',
         [('记得颜色，整张图的出行构成一下能读了', 'y'), ('记得那个人，才知道自己铺的车真有人坐', 'o')]),
        ('回想第一次发现货物超时，你更记得路网被标红，还是仓库里那批货的倒计时？', 'STATS WH FIN',
         [('记得路网颜色，马上看到哪一段运得不顺', 'p'), ('记得倒计时，第一次意识到货也会在仓库里等久了', 'f')]),
        ('你给几条线换了颜色。回看更喜欢一下就能认出路线，还是看到每条线路有了自己的样子？', 'LINE STATS SHOP',
         [('喜欢好认，点表格之前就知道是哪条', 'y'), ('喜欢现在的外观，原来一团线路也能配出不同颜色', 'a')]),
    ]),
    ('城市变大时记住了什么', '从真实的城市庆祝、建筑留存和片区需求回忆对网络的投入。', [
        ('老城升到下一级，你最记得出现庆祝的那刻，还是点开供货面板发现新货物需求？', 'CITY STATS CARGO',
         [('记得庆祝，好久没看到这座城这么热闹', 'h'), ('记得新需求，原来这片商区又能多接一条线', 'y')]),
        ('城里一栋老住宅标了历史保留。你更记得它还留着旧样子，还是旁边新街和新车慢慢铺开？', 'CITY DEPOT',
         [('记得那栋楼，变了这么多年还认得出来', 'h'), ('记得旁边的新街，想从同一张地图看出年代变化', 'g')]),
        ('公司的等级也跟着地图人口涨。回看最想打开的是已经扩建的总部，还是统计里的城市人口曲线？', 'FIN CITY STATS',
         [('看总部，想看看这些升级在地图上长成什么样了', 'g'), ('看曲线，想找出哪一年整张地图开始长得快', 'f')]),
    ]),
    ('真实战役留下哪一幕', '以实际地名与文案目标回忆故事、装备与指标。', [
        ('新奥尔良那关，你更记得风暴后办成的狂欢节，还是冲三星时还有哪些事没做？', 'STORY',
         [('记得狂欢节开起来，喜欢城里整个热闹回来的感觉', 's'), ('记得星级目标，想把自己那次还欠的一截补上', 'k')]),
        ('回想瓦迪拉姆的考古任务，你更记得挖出了土里的东西，还是发现零损耗也能拿更高星？', 'STORY',
         [('记得发掘，最想跟着纳斯拉把这一趟看完', 's'), ('记得零损耗目标，总想把原来的纪录再做顺一点', 't')]),
        ('阿德莱德章结束后，你更记得市长得到居民认可，还是交通、噪音等指标终于好看了？', 'STORY CITY STATS',
         [('记得故事的收尾，想看这座城市终于缓过来', 's'), ('记得数据变好，想拿前后的图作对照', 'f')]),
    ]),
    ('翻回一家公司的旧档', '用车库、仓库及自由游戏的积累回看重玩方向。', [
        ('要介绍一张养了很久的自由图，你先展示从未换掉的老车，还是地图上的第一座专用仓？', 'SHOP WH FIN',
         [('先看老车，它几乎跟这张图同岁', 'c'), ('先看仓库，这里第一次把两种交通接起来了', 'y')]),
        ('公司资产页能翻到最长和最老的车。你想先去找历史最久的那台，还是看看运输量曲线爬得最快的时候？', 'FIN SHOP STATS',
         [('找老车，想在地图上亲眼再看一趟它的线路', 'c'), ('看曲线，想知道公司是什么时候突然变大的', 'f')]),
        ('想重开自由档时，你更想用同一个种子改线路，还是换种气候重新选地图？', 'FREE MAP LINE',
         [('同一种子，想试试原来的城镇还可以怎样连', 'i'), ('换气候，想先看看没有见过的地形会给什么题', 'w')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《狂热运输 3》40444 本体、当前存档和该战役目标作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.transport-fever-3', '狂热运输 3', ['steam-3493540'],
    'Windows Steam 标准本体 40444（public 26643808）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        '原生 Windows Steam App 3493540，2026-09-29 正式发布，最新核对正式 40444／public 26643808（2026-11-19）。',
        '简中官方正文称《狂热运输 3》，商品名 Transport Fever 3。',
        '本体的仓储、线路、城镇模拟、补贴、财务、编辑器和战役。豪华版、预购包和模组均非题目依赖。',
    ),
)]
