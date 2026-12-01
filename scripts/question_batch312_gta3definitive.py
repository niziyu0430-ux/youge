"""Grand Theft Auto III – The Definitive Edition, the Steam PC release (1546970)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('GD312_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：Grand Theft Auto III – The Definitive Edition',
            'https://store.steampowered.com/app/1546970/?l=schinese', 'official_product',
            '2023 Steam 上架|独立的 GTA III 最终版|Rockstar 和简中支持',
            '2021 最终版发行与 2023 Steam 发行是同一版本的两个日期。'),
    _source('ROCKSTAR', 'Rockstar 最终版官网：界面与画质改进',
            'https://www.rockstargames.com/GTATrilogy', 'official_product',
            '导航与自选标记、车载电台轮盘、任务立即重试|水面、树木、天气和 PC DLSS',
            '只用三部中 GTA III 的内容。'),
    _source('RELEASE', 'Rockstar 2021 年最终版发布说明',
            'https://www.rockstargames.com/newswire/article/4kaa7414o5k979/grand-theft-auto-the-trilogy-the-definitive-edition-coming-november-11',
            'official_product', '重制的车与人、灯光、表面、界面与 Windows 选项',
            '采用原生 PC 上可见特征。'),
    _source('PATCH', 'Rockstar 1.04：检查点与最终版 GTA III 的具体修复',
            'https://support.rockstargames.com/articles/6e6MeU5TnW1dGWUtFPBUa7/grand-theft-auto-the-trilogy-the-definitive-edition-title-update-notes-1-04-playstation-5-playstation-4-xbox-series-x-s-xbox-one-switch-pc',
            'official_update', '任务从检查点重试、小地图缩放、K-JAH 图标和海岸水坝',
            '重试题限确实看到提示的场景。'),
    _source('SKY', 'Rockstar 1.112：PC 新增经典灯光开关',
            'https://support.rockstargames.com/articles/4e0yPJAj1C2GtrbdzhkEaR/grand-theft-auto-the-trilogy-the-definitive-edition-title-update-notes-1-112-playstation-5-playstation-4-xbox-series-x-s-xbox-one-nintendo-switch-pc',
            'official_update', '2024 年电脑也可切换 Classic Lighting|经典天空观感',
            '以打过 1.112 的 PC 版为准。'),
    _source('LIGHTVIDEO', '最终版 PC 实玩：经典灯光开与关',
            'https://www.youtube.com/watch?v=sARPccc4QU4', 'firsthand_gameplay_reference',
            '最终版电脑画质选项和同场景两种天空画面',
            '只对比同版设置。'),
    _source('RUN', '最终版实录：启程、人物与三个城区',
            'https://rumble.com/playlists/RaHofaHyY8I', 'firsthand_gameplay_reference',
            '经典灯光最终版流程实况|人物模型、昔日过场与城区',
            '仅使用城市、界面、人物和进度体验。'),
    _source('CN', '最终版中文实录',
            'https://www.youtube.com/watch?v=cSqZc1Wvxfg', 'firsthand_gameplay_reference',
            '中文系列名称|波特兰、斯汤顿、海岸之谷|具体过场、任务界面',
            '地区名采用游戏玩家易辨认的译名。'),
    _source('AUDIO', '最终版各电台同作音轨对照',
            'https://www.gtabase.com/gta-3/radio-stations/', 'firsthand_gameplay_reference',
            '原版与最终版实录的电台名称与音乐类型|Head Radio、K-JAH、MSX、Flashback',
            '只取确认保留的电台，不使用原版自定义台。'),
    _source('COLLECT', '最终版实玩：三地藏品与地标',
            'https://www.powerpyx.com/gta-3-definitive-edition-all-hidden-package-locations/',
            'firsthand_gameplay_reference', '各区地标与隐藏包裹|地图截屏',
            '不用寻找藏品的解法。'),
    _source('STEAM', 'Steam 同版正式成就列表',
            'https://steamcommunity.com/achievements/1546970', 'official_product',
            'Where To?、Liberty City Secrets、Is That All You’ve Got? 等成就',
            '只问明确标出的无害游戏目标。'),
    _source('CITY', 'Steam 同版玩家三地区纪实',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2920501193',
            'firsthand_gameplay_reference', '自由城三地、公共交通、藏品、出租小游戏与成就',
            '不涉及游戏的犯罪活动细节。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['GD312_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按最终版 PC 玩过的场面作答。没遇到的内容可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'gta3definitivepc312', '侠盗猎车手3：最终版', ['steam-1546970'],
    'Rockstar 的 Grand Theft Auto III – The Definitive Edition，2021 年发布，2023 年上架 Steam。',
    [
        _slot(1, '导航还是自己认路', '观察主动标记、就近探路和利用地标的偏好。', [
            ('海岸水坝设点', '第一次想逛海岸之谷的科克伦水坝，你会先在大地图上标个点吗？', 'PC ROCKSTAR PATCH COLLECT',
             [('先放标记，按小地图过去', 'p'), ('不设点，沿河往水坝方向找', 'w')]),
            ('地图上的斯汤顿住处', '刚到斯汤顿，想回新住处。你会跟着地图导航，还是先记住附近的街口？', 'ROCKSTAR RUN CITY',
             [('在最终版地图上标住处', 'p'), ('先把附近几个街口认熟', 't')]),
            ('港口与预先标记的终点', '波特兰码头还想多看一会儿，地图已标了下一站。你会怎么安排？', 'ROCKSTAR COLLECT RUN',
             [('暂时清掉标记，留在港边走', 'w'), ('留着标记，把下一站先走完', 'g')]),
        ]),
        _slot(2, '把全城地图怎么看', '区分先看全局、按计划走与临时改目的地。', [
            ('三岛连通后的地图', '三片城区已打通。打开暂停地图，你先看各区怎么连，还是直接挑一处？', 'ROCKSTAR RELEASE RUN',
             [('先看城区之间的连接', 'p'), ('先给想去的地方放一个点', 'g')]),
            ('犹豫留在纽波特还是跨区', '在纽波特闲逛，你会标记下一个城区，还是留着逛新街口？', 'ROCKSTAR COLLECT CITY',
             [('换个城区，在全图上规划下一站', 'g'), ('留在这区，顺着新街口逛', 'w')]),
            ('港湾开放后的大地图', '地图上中央区和海岸之谷都开了，你会先用地图找机场一带，还是看看两边的桥？', 'ROCKSTAR RUN COLLECT',
             [('先找到机场，把下一站定下来', 'g'), ('先比较两边的桥怎样接上城区', 'p')]),
        ]),
        _slot(3, '电台轮盘里换不换', '观察在同一声音场景主动选台或保留环境原声。', [
            ('最终版轮盘的两种音乐', '从哈伍德那边出来，电台轮盘里 Head Radio 和 MSX FM，你选哪个？', 'ROCKSTAR AUDIO COLLECT',
             [('Head Radio，听会儿流行和摇滚', 'h'), ('MSX FM，听鼓和贝斯的节奏', 'i')]),
            ('过桥时换 K-JAH 或 Flashback', '游戏里正过升降桥，轮盘上的 K-JAH 和 Flashback 95.6 你想听哪个？', 'PATCH AUDIO RUN',
             [('K-JAH，听慢一些的重拍', 'h'), ('Flashback 95.6，听复古流行', 'a')]),
            ('从河边进城区时的电台开关', '沿斯汤顿河边走这一趟，车里电台正开着，你会让它继续放吗？', 'ROCKSTAR AUDIO CITY',
             [('留着音乐，带着这个节奏逛进城', 'a'), ('关掉电台，听当地街声和车声', 'w')]),
        ]),
        _slot(4, '刚失败以后选什么', '比较立即重试、暂缓、选择过去进度。', [
            ('波特兰的即时重试', '波特兰任务没完成，弹出重试。你会立刻重来，还是先去别处？', 'ROCKSTAR PATCH RUN',
             [('接着重试，刚才思路还记得', 't'), ('先回自由漫游，换件事做', 'w')]),
            ('推进到斯汤顿的检查点提示', '在斯汤顿玩到中途，游戏问要不要从检查点再来。你会接受吗？', 'PATCH ROCKSTAR RUN',
             [('用检查点，接着把这一截走过', 'g'), ('先放下这段，等下一次来玩', 'h')]),
            ('海岸之谷保留更早手动档', '海岸之谷的一段任务重新提示检查点，你手上还有早一点的存档。你从哪继续？', 'ROCKSTAR PATCH CITY',
             [('用当前检查点，先过这一段', 'g'), ('翻到旧档，从更前面重新安排', 'y')]),
        ]),
        _slot(5, '怎么选最终版画质', '观察重视原版天空、现代呈现和运行流畅的区别。', [
            ('试经典灯光再回同一面路', '在最终版设置里看到经典灯光开关，你想怎么试？', 'SKY LIGHTVIDEO',
             [('开经典灯光，回街上看看天空', 'a'), ('先留着当前设置，接着走这一段', 'g')]),
            ('PC 画质和帧数', '斯汤顿楼比较多，你的电脑支持 DLSS。出现卡顿时会先怎么调？', 'PC ROCKSTAR RELEASE',
             [('先开 DLSS，让走动更顺畅', 'y'), ('先保留现在的画质，慢慢看街景', 'a')]),
            ('同一地点的设置比一比', '更新后回到海岸之谷，你会在同一处试两种灯光，还是挑一种一直用？', 'SKY LIGHTVIDEO',
             [('同一地点来回切，自己比效果', 'f'), ('挑眼下更喜欢的样子，接着逛', 'h')]),
        ]),
        _slot(6, '在城里每次只找一样', '比较留意重制环境、具体地标和收集。', [
            ('波特兰的广播楼与可选藏品', '想在哈伍德找隐藏包裹，你会先去 Head Radio 楼附近，还是沿着海边逛？', 'COLLECT CITY',
             [('先去广播楼，找有辨识度的地方', 'p'), ('沿海边走走，看还能遇见什么', 'w')]),
            ('斯汤顿的多层停车楼', '纽波特的停车楼已经逛到入口，你会留着看看里面，还是继续逛市区？', 'COLLECT CITY RUN',
             [('去看看多层停车楼的内部样子', 'p'), ('继续往市区走，找下一处地标', 'w')]),
            ('海岸之谷水坝和花园', '海岸之谷的水坝和附近住区都能去，你想先看看水面，还是逛有院子的街？', 'PATCH COLLECT RUN',
             [('去水坝边看看最终版的水面', 'a'), ('沿着住区走走，看看每家门前', 'w')]),
        ]),
        _slot(7, '还要不要再做一轮', '观察成就、普通游戏活动与剧情的排序。', [
            ('出租游戏内的百位乘客', '出租支线的 Steam 成就快达到了，你会继续接游戏里的客人吗？', 'STEAM CITY',
             [('再接几单，把这个成就完成', 'k'), ('先休息，去熟悉的城区慢慢逛', 'h')]),
            ('隐藏包裹快到头', '最终版还差几个隐藏包裹就能解锁对应成就，你会现在找完吗？', 'STEAM COLLECT',
             [('接着找缺的几个，给这次收集收尾', 'c'), ('先把开着的一段主线走完', 's')]),
            ('整体完成度成就', '故事走完后还开着一个全完成成就，你先查成就列表，还是先逛最熟那片街？', 'STEAM CITY',
             [('先查列表，看看还缺哪些体验', 'p'), ('先去喜欢的街上走，不看完成度', 'h')]),
        ]),
        _slot(8, '哪个画面值得停下来', '观察拍摄式观察与按叙事推进的行动习惯。', [
            ('到斯汤顿后留在岸边还是去见人', '和玛丽亚、阿苏卡到了斯汤顿。能自由走动后，你想在岸边多待会儿吗？', 'RELEASE CN RUN',
             [('在岸边看看最终版的水面', 'a'), ('去找阿苏卡接下一段故事', 's')]),
            ('桥上看远楼还是地面', '在卡拉汉桥一带停下来，你会先看远处楼群，还是近处灯牌和道路的新贴图？', 'ROCKSTAR RELEASE RUN',
             [('看看两片楼群隔水是什么样', 'w'), ('找几处近看的路面和招牌', 'a')]),
            ('乔伊车库外的街区', '最终版到乔伊车库附近时，你先停在外面看环境，还是去接下一段剧情？', 'RELEASE CN RUN',
             [('先看看车库门口和附近站牌', 'a'), ('直接进下一段，看乔伊怎么说', 's')]),
        ]),
        _slot(9, '记住最终版的哪种灯', '比较复古天色、水面和城市氛围。', [
            ('波特兰的经典光照', '波特兰用经典灯光时，你更留意旧味的天色，还是街道上还在的新版细节？', 'SKY LIGHTVIDEO RELEASE',
             [('留意天空颜色，有我记忆里的感觉', 'h'), ('更想看新贴图和楼体细节', 'a')]),
            ('雨天的高架下', '最终版下雨时，更让你记住的是水面反光，还是高架下面的阴影？', 'ROCKSTAR RELEASE LIGHTVIDEO',
             [('地面上倒映的光', 'a'), ('天黑后高架底下的轮廓', 'p')]),
            ('高处的两种看法', '从高处看斯汤顿，你更喜欢远处的楼清楚，还是经典灯光里远处慢慢淡下去？', 'ROCKSTAR SKY LIGHTVIDEO',
             [('想看清一整片楼群', 'w'), ('喜欢远处渐渐淡下去的天际线', 'a')]),
        ]),
        _slot(10, '旧故事在新镜头里怎么留下', '比较角色、建筑与美术更新的印象。', [
            ('桥这头两人的新版过场', '回想最终版开场，8-Ball 和克劳德站在大桥那边，你先想起人物还是城市？', 'PC CN RUN RELEASE',
             [('先想起 8-Ball 跟克劳德走在一起', 'r'), ('先想起镜头里的桥和街灯', 'a')]),
            ('米丝蒂第一次说话', '米丝蒂出场时，你更记得她说话的声音，还是最终版角色的样子？', 'CN RUN RELEASE',
             [('记得她说话时那股熟络劲', 'r'), ('记得她在重制画面里的神态', 'a')]),
            ('唐纳德办公室的画面', '想起最终版见唐纳德·洛夫，你印象更深的是他本人，还是办公室的陈设？', 'CN RUN RELEASE',
             [('他在过场里讲事情的样子', 's'), ('室内摆设和灯光的样子', 'a')]),
        ]),
        _slot(11, '衣食街道里的放松时候', '比较散步、找特定物件和选择音景。', [
            ('公园绿化和市区商标', '最终版里散步，你更愿去贝尔维尔公园看树，还是去纽波特看店铺标识？', 'ROCKSTAR COLLECT CITY',
             [('去公园，看看树和远处的光', 'h'), ('去纽波特仔细看看各家招牌', 'a')]),
            ('电台的配乐轮廓', '最终版里，你更记得 Head Radio 还是 Flashback 95.6？', 'AUDIO ROCKSTAR',
             [('Head Radio，常能顺着听下去', 'h'), ('Flashback，觉得每首都有旧时代的味道', 'a')]),
            ('刚见到新的桥连上', '第一次看到最终版的三片区域都可通行，最想记住什么？', 'ROCKSTAR COLLECT RUN',
             [('地图上路线连成一片的感觉', 'p'), ('站在岛上就能望见另一边的新景', 'w')]),
        ]),
        _slot(12, '再玩一次最想用上什么', '观察重玩过程对帮助功能、探索和回顾的偏好。', [
            ('重玩早期靠重试还是地图', '重开最终版前几段，你觉得新地图和任务重试哪个最改变你的玩法？', 'PC ROCKSTAR PATCH',
             [('地图，我会更愿意往没走过的街去', 'w'), ('重试，我可以紧接着把卡住的一段做下去', 't')]),
            ('重制版重回旧街的两种兴趣', '再打开最终版，你会第一时间去看新灯光，还是载入跑到一半的剧情？', 'SKY LIGHTVIDEO RUN',
             [('回到熟悉的城区看光照', 'a'), ('接着看角色的故事进展', 's')]),
            ('百件藏品或路边风景', '回自由城再玩几晚，你更想把藏品成就做完，还是各区慢慢逛两趟？', 'STEAM COLLECT CITY',
             [('想把剩的几件找出来', 'c'), ('在主干道外找找平时没走的街', 'w')]),
        ]),
    ],
)]
