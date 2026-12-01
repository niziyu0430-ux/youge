"""Live for Speed, the official Windows standalone simulator."""

from question_authoring import SIGNALS


HOME = 'https://www.lfs.net'
MANUAL = 'https://en.lfsmanual.net/wiki'


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'LFS_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('RELEASE', 'Live for Speed · 官方 Windows 下载与版本说明', f'{HOME}/downloads',
           '正式版 0.7G 与 0.8C 图形公测分别提供独立 Windows 安装包；默认启动为 Demo，其他内容以许可解锁。',
           '采取 0.7G 可玩功能。公共测试功能和版本间可联机性不作为答题条件。', 'official_support'),
    source('LANG', '开发组 · 简体和繁体游戏文本', f'{HOME}/lfs_translate/public_translation_viewer.php',
           '开发者下载区可查简体与繁体游戏文本，部分当前文案未翻；英文主名 Live for Speed。',
           '《速度生活》是中文社区用名，简中可用性不等于该中文名称为厂商产品名。', 'official_support'),
    source('COMMUNITY', '中文玩家使用《速度生活》及 LFS 的命名实例',
           'https://search.bilibili.com/all?keyword=LFS%20%E9%80%9F%E5%BA%A6%E7%94%9F%E6%B4%BB',
           '玩家实机或外设分享把 Live for Speed、LFS、速度生活并用。',
           '仅用以确认检索用的中文叫法。所有玩法来自下列开发组资料。', 'firsthand'),
    source('LICENSE', '开发组 · Demo、S1、S2 和 S3 内容', f'{HOME}/content',
           'Demo Blackwood、XF GTI、XR GT、Formula BMW FB02；S1 加 South City/Fern Bay/Autocross；S2 加京都环线及 Westhill；S3 加 Rockingham 和 Layout Square。',
           '许可依次累加；可用车型和热门圈场地不是所有组合都支持。'),
    source('BLACKWOOD', '开发组 · Blackwood 正式组合', f'{HOME}/tracks/BL',
           'Blackwood 有 GP 公路和 Rallycross 混合路面，可用 Demo 轿车体验；另有 Historic 公路。',
           'Demo 题目只要求 GP 和 Rallycross；不把同页全部变体当作免费。'),
    source('SOUTH', '开发组 · South City 赛道', f'{HOME}/tracks/SO',
           'S1 South City 街景、Classic、Sprint 和 City Long 布局。',
           '赛道改版在本人配置中已存在时可答。'),
    source('FERN', '开发组 · Fern Bay 赛道', f'{HOME}/tracks/FE',
           'S1 Fern Bay 牙买加海岸主题，有较短的 Club、较长的 Black 两种公路赛，也有独立的混合路面。',
           '不写没有核对的车与赛道配对。'),
    source('KYOTO', '开发组 · Kyoto Ring 赛道', f'{HOME}/tracks/KY',
           'S2 Kyoto Ring 的三角椭圆沿线连起 Oval、National、GP Long；主题为日本。',
           '只采用原图已发布的组合，不取公测独有的新布局。'),
    source('ROCKINGHAM', '开发组 · Rockingham 正式场地', f'{HOME}/tracks/RO',
           'S3 Rockingham 以激光扫描制作，游戏内包括 Oval、International、Lake 等。',
           '只问已解锁且跑过的原生布局。'),
    source('LOBBY', '游戏官方手册 · 单人大厅', f'{MANUAL}/Game_Lobby_Screen',
           '单机可选 AI 水平、参与赛车还是观战、起跑名单保存、0 圈自由练习、比赛圈数和排位。',
           '不同版本 AI 上限变化，所以题面不采用具体上限。', 'official_support'),
    source('TRACK', '游戏官方手册 · 赛道配置与天气图', f'{MANUAL}/Track_Selection_Screen',
           '选择赛道后显示俯视图和布局长度，旧画面版本可以选择照明效果，风由单人大厅设定。',
           '基础版只问亮度，不当成已经开启昼夜、降雨或新版物理。', 'official_support'),
    source('TRAIN', '游戏官方手册 · 训练课程', f'{MANUAL}/Game_Modes/Training',
           '训练可从清单选关卡、看目标和出分，许多课程含规定时间与物件限制。',
           '描述关卡菜单和通关反馈，无现实技巧教学。', 'official_support'),
    source('HOTLAP', '游戏官方手册 · 单圈计时有效性', f'{MANUAL}/Game_Modes/Hot_Lapping',
           'Hot Lapping 有 HLVC 有效性判断，作废圈不会拿来作榜单成绩；有效个人最好圈可另存回放。',
           '保存于本地即可，不依赖榜单或上传。', 'official_support'),
    source('REPLAY', '游戏官方手册 · 回看镜头、速度、暂停', f'{MANUAL}/Game_Modes/Replays',
           '单人回放 SPR 和多人回放 MPR 分开，能改不同视角、暂停、重播、减速或加速。',
           '只采用受支持的本人回放文件。', 'official_support'),
    source('OPTIONS', '游戏官方手册 · 回放保存和倒序发车', f'{MANUAL}/Options/Game',
           '可为单人回放选择自动保存或手动保存；无排位重开支持完赛顺序、倒序、固定及随机。',
           '按菜单所支持的回放保存条件答题，不承诺中断过的单人回放仍存在。', 'official_support'),
    source('DISPLAY', '游戏官方手册 · 小地图、分段和成绩显示', f'{MANUAL}/Options/Display',
           '小图可关、设左右并可旋转；正赛结果可用全程用时或相对第一的差距，过分段可切换有无时间。',
           '只比较数据展示和游戏画面。', 'official_support'),
    source('VIEW', '游戏官方手册 · 车内和自订镜头', f'{MANUAL}/Options/View',
           '默认视角可选车内与可调自订，游戏提供视野宽度与车内方向盘显示。',
           '只谈屏幕显示、沉浸和可读性。', 'official_support'),
    source('GARAGE', '游戏官方手册 · 车库、预制色与另存', f'{MANUAL}/Garage_Screen',
           '车库可旋转预览、查看车辆信息及选择预制颜色，配置可以另存新名做副本。',
           '仅操作存档标签和画面，不提供真实车辆调校或车辆操作流程。', 'official_support'),
    source('EDITOR', '游戏官方手册 · Autocross 布局编辑器', f'{MANUAL}/Autocross_Editor',
           'S1 及以上可编辑布局，预览、放置或调整锥桶与检查点，保存、加载布局。',
           'S3 Layout Square 超过 S1 的许可；S1 的 Autocross 已可独立作答。', 'official_support'),
]


GROUPS = [
    ('Blackwood 的演示版选择', '只用 demo 有的赛道与三台车。', [
        ('Blackwood GP 与混合赛道', '只开 Blackwood。你今晚去跑 GP 公路，还是换到混合路面的 Rallycross？',
         [('去 GP，想把记熟的那圈再跑一遍', 't'), ('去混合路面，想看看同一台车换场地是什么感觉', 'i')], 'BLACKWOOD LICENSE'),
        ('Demo 两台有车顶的车', '演示版车库里，XF GTI 和 XR GT 都能选。你先把哪台带到 GP？',
         [('XF GTI，想继续试熟悉的掀背车', 't'), ('XR GT，想用这个车形看同一条路', 'a')], 'LICENSE BLACKWOOD GARAGE'),
        ('第一次看 Formula BMW', 'Blackwood GP 开练前，你先选 Formula BMW FB02，还是留常用的 XF GTI？',
         [('选 FB02，好奇方程式的画面和原来差多少', 'i'), ('留 GTI，想拿上次同一台车的圈时对照', 'game_recording')], 'LICENSE BLACKWOOD HOTLAP'),
    ]),
    ('单机大厅按什么节奏', '圈数、排位、队列和电脑的实际取舍。', [
        ('零圈练习和三圈赛事', '第一次在这条布局跑。单人大厅里你设零圈自由练习，还是开三圈电脑赛？',
         [('自由练习，这一轮只想先认地图', 'w'), ('三圈赛，想一开始就和电脑跑到终点', 'k')], 'LOBBY'),
        ('选更强电脑还是加车', '刚在单机跑完一局。下一场提高电脑难度，还是保留难度再多加几台？',
         [('提高难度，想知道自己能不能跟上', 't'), ('多加几台，想知道队列一满画面能多热闹', 'i')], 'LOBBY'),
        ('短排位或直接开赛', '圈数已经定了。你加一段短排位来排起跑顺序，还是直接进正赛？',
         [('加排位，想从成绩排出来的位置开局', 'k'), ('直接开赛，今晚想多留时间跑正赛', 'pace_flexible')], 'LOBBY'),
    ]),
    ('一圈有效之后要做什么', '单圈有效、本地存档、官方训练反馈。', [
        ('快了一点却掉了有效标记', 'Hot Lapping 这圈快了一点，却被判无效。你再试同一组合，还是转去跑电脑赛？',
         [('再试，想留一圈同样快而且有效的', 't'), ('去电脑赛，这场想跟着其他车跑完', 'k')], 'HOTLAP LOBBY'),
        ('个人最快回放留或再试', '计时刷出个人有效最快圈。你先存回放，还是马上再跑一圈？',
         [('先存，想以后还能打开这一圈', 'game_recording'), ('再跑，想把刚找到的感觉接下去', 't')], 'HOTLAP REPLAY'),
        ('训练通关后重试还是下课', 'GTI 训练刚过关，游戏给了结果。你再做一次，还是去看下一课的目标？',
         [('再做一次，刚才有一段还想看能不能更稳', 't'), ('去下一课，想知道游戏下次会考什么', 'i')], 'TRAIN'),
    ]),
    ('车库给熟悉的车留哪一份', '选择预制色、看资料、另存配置。', [
        ('新名字存副本或继续使用', '这套游戏配置跑顺了。要试另一份时，你先另存副本，还是先跑原来的？',
         [('另存，想把两份分开试', 'build_alchemist'), ('还跑原来的，今天先把同一套多跑几圈', 't')], 'GARAGE'),
        ('先看数据或预览颜色', '刚在车库选了 XR GT。你先翻车辆信息，还是转一圈预览挑颜色？',
         [('翻信息，先知道自己选了什么', 'navigation_information_review'), ('转预览，我想先看看哪种颜色贴这台车', 'a')], 'GARAGE LICENSE'),
        ('AI 各选车或同一款', 'Blackwood 想开混合 AI 赛。给车队都选 XF GTI，还是让 XR GT 也出场？',
         [('都用 XF GTI，想看一样的车最后会分成什么样', 'k'), ('两种都有，喜欢一场里能认出不同的车', 'a')], 'LICENSE LOBBY BLACKWOOD'),
    ]),
    ('屏幕想留下哪一层信息', '实际 HUD、镜头和结果显示选择。', [
        ('固定小地图或车头朝上的地图', '显示设置里小地图能旋转。你让车头总朝上，还是把全图固定？',
         [('随车头转，想看当前面前是哪一段', 'navigation_information_review'), ('全图固定，喜欢一眼看认得的线路形状', 'w')], 'DISPLAY'),
        ('默认车内和自订镜头', 'LFS 视角设置里，你留游戏的车内视角，还是用自己摆好的默认镜头？',
         [('车内，喜欢每台车有不同的座舱', 'r'), ('自订，想让打开比赛时先看到自己选的构图', 'a')], 'VIEW'),
        ('完赛用时和相对头车', '赛果显示可以看每台车的总时间，也可以看落后头车多久。你先看哪种？',
         [('看总时间，想知道和上次同圈数差多少', 'game_recording'), ('看差距，想看这场各个对手有多接近', 'k')], 'DISPLAY LOBBY'),
    ]),
    ('回放要怎么留和怎么过', '本机重播界面的存储、时间与镜头。', [
        ('单人自动存或自己挑', '电脑赛的回放要设成自动保存，还是只手动留特别的一场？',
         [('自动存，想让以前的比赛都能找回', 'game_recording'), ('手动留，想以后打开列表只看到记得的几场', 'c')], 'OPTIONS REPLAY'),
        ('放慢关键一段或从头回放', '回放里看到两车交错那一段。你放慢这里，还是重播从起点看一遍？',
         [('放慢这里，想弄清这一刻两辆车各在画面哪里', 'navigation_information_review'), ('从头看，想看这场是怎么慢慢走到这里的', 's')], 'REPLAY'),
        ('车内或换外部视角回看', '单人回放开始播了。你留车内画面，还是切外面看整串车？',
         [('车内，想重新体验当时屏幕上只看见的那部分', 'r'), ('切出去，想看几台车一起经过时的画面', 'a')], 'REPLAY VIEW'),
    ]),
    ('已经解锁的场地跑哪条', 'S1、S2、S3 分开，覆盖不同正版赛道。', [
        ('S1 Fern Bay Club 或 Black', 'S1 的 Fern Bay，你空下来的这局选短的 Club，还是长的 Black？',
         [('Club，想用一局多经过几次同样的地方', 't'), ('Black，想看看绕完整个海岸主题会遇到哪些路', 'w')], 'LICENSE FERN TRACK'),
        ('S2 Kyoto Oval 和 National', 'S2 的 Kyoto Ring 都开了。接着跑 Oval，还是去 National 看内场？',
         [('Oval，想看几辆车在同一环上拉开多少', 'k'), ('National，想看看刚才外圈之外还有哪几段', 'w')], 'LICENSE KYOTO TRACK'),
        ('S3 Rockingham Lake 和 International', 'S3 里准备第一次试 Rockingham。你先开 Lake 短布局，还是去 International？',
         [('Lake，想先短短跑完一轮认个路', 'pace_flexible'), ('International，想一开始就看看完整一些的布局', 'w')], 'LICENSE ROCKINGHAM TRACK'),
    ]),
    ('这份虚拟赛再多动一处', '原生编辑器、保存名单和非排位重开选项。', [
        ('S1 布局先加检查点或锥桶', 'S1 的 Autocross 编辑器打开了。你先摆检查点，还是先用锥桶画出一段？',
         [('先摆检查点，想知道自己设计的一圈在哪分段', 'y'), ('先摆锥桶，想边摆边看这段路长什么样', 'creative_edit_trial')], 'LICENSE EDITOR'),
        ('存旧电脑队列或重新搭', '刚刚那队电脑跑得有意思。你存好起跑名单，还是趁机搭一队新的？',
         [('存旧名单，想过几天接着拿这一组跑', 'game_recording'), ('重新搭，看看换一批车会是什么样', 'i')], 'LOBBY'),
        ('无排位重开按完赛或倒序', '没有排位，单机要再开一轮。起跑用完赛顺序，还是倒过来排？',
         [('留完赛顺序，想看上一轮的局势会不会继续', 'k'), ('倒过来排，想让同一批电脑跑出另一种局面', 'i')], 'OPTIONS LOBBY'),
    ]),
    ('画面里记得哪一场', '基础赛道、落日照明和虚拟座舱的回顾。', [
        ('Blackwood 公路和混合', '回想初玩 Demo，先想起 Blackwood 公路的乡间景色，还是跑到混合路段的画面？',
         [('公路，记得开场那圈路边的颜色', 'a'), ('混合路段，觉得它一下就和前半圈不一样', 'w')], 'BLACKWOOD LICENSE'),
        ('South City Classic 与 City Long', 'S1 的 South City，你更记得 Classic 的熟悉街角，还是 City Long 多走过的街道？',
         [('Classic，跑多了每次到那个路口都认识', 't'), ('City Long，最初还以为一转过去就回到原处', 'w')], 'SOUTH LICENSE'),
        ('同一赛道不同照明', '同一条赛道在旧版打过明亮和偏暗两种光。哪一种更想留在截图里？',
         [('明亮，想让同屏的车和赛道细节都看得清', 'a'), ('偏暗，光一换就觉得那是另外一场', 'creative_edit_trial')], 'TRACK RELEASE'),
    ]),
    ('哪次觉得这一圈终于熟了', '练习、单圈记录和计时读法的不同回顾。', [
        ('训练出结果或首次完整电脑赛', '哪次更有“玩明白了”的感觉？GTI 训练出结果，还是第一次把三圈电脑赛跑完？',
         [('训练过关，终于认出游戏在考我哪一项', 't'), ('跑完三圈，第一次从开赛看到自己有完整赛果', 'f')], 'TRAIN LOBBY'),
        ('分段数字和整圈个人最好', '想起某次刷圈，你还记得先亮的分段时间，还是最后整圈的个人最好？',
         [('分段，一小段原先差多少终于能对上', 'game_recording'), ('整圈，等到结算才知道这一回从头到尾都接顺了', 't')], 'DISPLAY HOTLAP'),
        ('重看快圈或第一次用新车', '回头看单人回放，更想放的是已经存好的有效快圈，还是刚换到 FB02 跑的第一场？',
         [('有效快圈，想看看当时哪些地方连得特别顺', 't'), ('FB02 第一场，车内画面一出来就有点陌生', 'r')], 'REPLAY HOTLAP LICENSE'),
    ]),
    ('用许可增加的内容先想起哪次', '明确使三种许可的不同内容可追溯。', [
        ('S1 场地与摆自己的线', 'S1 最难忘的是第一次看 Fern Bay 的海岸，还是自己摆完一个 Autocross 布局？',
         [('Fern Bay，第一次知道 Blackwood 之外的赛道可以长成这样', 'w'), ('摆布局，最后能把自己划的路完整跑一遍', 'y')], 'LICENSE FERN EDITOR'),
        ('S2 京都和 Westhill', '玩过 S2，你先想起京都环线的三角大圈，还是 Westhill 的宽直道？',
         [('京都环线，喜欢场地形状一眼就认得出来', 'a'), ('Westhill，记得和电脑的车队整个铺开', 'k')], 'LICENSE KYOTO WESTHILL'),
        ('S3 实景与更大的空场', '玩过 S3 后，你更记得 Rockingham 的椭圆外圈，还是 Layout Square 的空场？',
         [('椭圆外圈，最想再看一圈原来就存在的场地', 'a'), ('Layout Square，想得起第一次看到那么大的地方能自己摆', 'y')], 'LICENSE ROCKINGHAM EDITOR'),
    ]),
    ('一局结束后最想留下什么', '该作特有的回放和车库菜单印象。', [
        ('本地成绩和保存的起跑名单', '电脑赛打得最有意思的那回，你更想留下整场时间，还是那个起跑名单？',
         [('整场时间，想记得几台车最后到底差多远', 'game_recording'), ('起跑名单，想以后还能把同一群车叫回来', 'c')], 'LOBBY DISPLAY'),
        ('别人看得到的车形和自己看到的座舱', '回想最常用的车，你第一眼认出来的是车库里那身颜色，还是比赛时的车内画面？',
         [('车身颜色，几台排一起也知道哪台是我选的', 'a'), ('车内，最记得当时眼前摆着哪些东西', 'r')], 'GARAGE VIEW'),
        ('少看分段还是保留小地图', '回想一次你主动改了显示。更管用的是关掉分段提示，还是留着固定小地图？',
         [('关分段，终于能少惦记几次数字', 'pace_flexible'), ('留地图，每次回到同一个位置都能对上', 'navigation_information_review')], 'DISPLAY'),
    ]),
]

SOURCES.append(source('WESTHILL', '开发组 · Westhill 正式版主赛道',
                      f'{HOME}/tracks/WE', 'S2 Westhill 有 National 和 International；共同有宽终点直道。',
                      '不把完整公测布局列表当作 0.7G 可用。'))


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LFSS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'LFS_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=opt, signal=SIGNALS.get(sig, sig))
                     for i, (opt, sig) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='以本人玩过的官方 Windows 独立本体、已解锁的许可和赛道版本为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='liveforspeedwindows', title='速度生活', game_ids=['live-for-speed'],
    scope='官方 Windows 独立版 0.7G 的训练、单机、自由计时、车库及回放。Demo/S1/S2/S3 以本人已解锁为准。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '英文正式名 Live for Speed、简称 LFS；中文玩家常用《速度生活》，开发组工具提供简繁游戏语言文本。',
        '0.7G 是官网稳定旧图形线。另有 0.8C 图形公测，题面只用稳定版明确已有的虚拟体验。',
        'Demo 题覆盖三款车、Blackwood GP 和 Rallycross。S1 增加 South City/Fern Bay/Autocross，S2 增加京都和 Westhill，S3 增加 Rockingham 和 Layout Square。许可逐级累加。',
    ],
    modes=[dict(id='default', label='Live for Speed · Windows', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
