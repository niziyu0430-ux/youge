"""Richard Burns Rally, original Warthog and SCi Windows game."""

from question_authoring import SIGNALS


MANUAL = 'https://manualzz.com/doc/31463515/richard-burns-rally-rally-game-user-manual'
RECORDS = 'https://petrbenes.info/rbr.html'


def source(key, title, url, detail, limit, kind='official_support'):
    return dict(id=f'RBR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('PC', 'SCi/Warthog · 原版英文 PC 手册，封面与第 2–7 页', MANUAL,
           '扫描转录标识 rbr_manual_PC_ENG；Windows 游戏、车手资料及主菜单，Richard Burns 署名介绍学校与赛季。',
           '2004 Windows 原版所附手册，不代表主机版或现代插件版功能。'),
    source('CN', '2006 中国大陆简体光盘上市和产品图', 'https://www.gamersky.com/news/200607/24620.shtml',
           '当年上市报道附产品及说明书图，中文发行名《理查德·伯恩斯拉力赛》，星空娱动本地化和发行。',
           '仅用于证明中文版与名称，不采用报道里宽泛的联机说法。', 'firsthand'),
    source('SCHOOL', 'SCi/Warthog · 第 8–9 页，森林拉力学校', MANUAL,
           'Forest Experience Rally School 由 Richard Burns 在游戏内引导，完成基础后可打开进阶，并满足开启赛季的前置条件。',
           '用课程菜单、结果和开放顺序，不取现实运动教学。'),
    source('QUICK', 'SCi/Warthog · 第 9 页，快速拉力与完赛选项', MANUAL,
           '快速拉力按国家和赛段选，再选天气和车；出发前可选四级损伤。单段完成后能观看、另存回放或重来。',
           '可选的是游戏内设置，损伤等级题没有处理真实损伤。'),
    source('SEASON', 'SCi/Warthog · 第 9–11 页，完整赛季', MANUAL,
           '新赛季需要完成基础课，可选 Rookie、Professional、Champion；赛季菜单有勘察、继续和本季数据。',
           '赛季中暂停没有重新开始当前关的选项。'),
    source('TRIAL', 'SCi/Warthog · 第 10 页，虚拟试车场或学校赛段', MANUAL,
           '赛季开始前在改装菜单返回后可以在 Rally Yard 或 Forest Experience Rally School 赛段测试，随后可开赛。',
           '不写真实车辆参数、维修或赛道技巧，仅用游戏菜单。'),
    source('SERVICE', 'SCi/Warthog · 第 11–12 页，游戏维修站', MANUAL,
           '赛季维修站显示预计作业时间，可自己挑任务或交车队经理，也可查看作业进度；超过菜单时间有游戏罚时。',
           '不讨论实际维修工作或优先修哪个实际部件。'),
    source('HOTSEAT', 'SCi/Warthog · 第 12 页，同一台机器轮流比赛', MANUAL,
           '多人功能为 Hot-Seat，最多四人同机轮流，可选计时赛段或整场拉力和参考车。',
           '普通 Windows 原版，不涉及新增网络比赛或分屏操作。'),
    source('CHALLENGE', 'SCi/Warthog · 第 13 页，使用伯恩斯车辆挑战', MANUAL,
           'Richard Burns Challenge 对照伯恩斯多赛段，可选他用的同款或已有其他车，然后出发。',
           '以前实际玩过的挑战为准。'),
    source('HUD', 'SCi/Warthog · 第 13–15 页，HUD、报路和声音', MANUAL,
           '数字仪表完全、精简与关闭，分段计时与屏幕图标独立；能调整 Robert Reid 领航语音、引擎音、重播音乐。',
           '只关乎游戏画面和声道，无路书解码或现实驾驶步骤。'),
    source('SAVE', 'SCi/Warthog · 第 15–17 页，本机资料与暂停', MANUAL,
           '不同车手资料各存名字、设置及进度，可保存或载入。普通单段可暂停重开，赛季段可续而不能重开。',
           '只取本地原版存档，不采用模组管理。'),
    source('LAND', '2006 玩家 · 原版 PC 实机计时和地点', RECORDS,
           '原版回放记录含英国 Harwood Forest、Chirdonhead；日本 Noiker/Sipirkakim；芬兰 Mustaselka 和 Kaihuavaara；法国 Joux Verte/Joux Plane；澳洲 New Bobs/East-West。',
           '只用于核对已出现赛段的名字及所属国家，不采用页面自制设定。', 'firsthand'),
    source('PLAY', '原版 PC 实机 · 森林学校与伯恩斯演示', 'https://www.youtube.com/watch?v=K2ziu9TO4pk',
           '以 2004 SCi/Warthog 版录制，画面和记录中有森林学校主题、伯恩斯演示和旧菜单。',
           '证实历史经验，不能代表今天的现代平台兼容性。', 'firsthand'),
    source('MOD', 'Rallysimfans 插件制作团队 · 原版和插件的区别',
           'https://www.rallysimfans.hu/rbr/downloads/dokumentum/RBR_instructions_2024.pdf#page=15',
           '作者资料说明 vanilla RBR 和插件生成的赛段的区别。',
           '只用于做版本排除，不采用插件专有车型、赛事、启动器或设置。'),
]


GROUPS = [
    ('森林拉力学校第一件事', 'Richard Burns 的原版学校、下一课和进阶。', [
        ('先上基础课或先试正式赛段', '第一次开 RBR，你先进森林拉力学校，还是直接用快速拉力试一段？',
         [('进学校，想跟着伯恩斯把游戏弄明白', 't'), ('去快速拉力，想先看看游戏里的整段比赛', 'w')], 'SCHOOL QUICK'),
        ('基础课通完后', '森林学校基础课都过了。你进新开的进阶课，还是去开始第一个赛季？',
         [('进阶课，想看学校还有什么没教到', 't'), ('开赛季，想知道正式跑一季是什么样', 'f')], 'SCHOOL SEASON'),
        ('演示结束就在学校重试', '看完伯恩斯的演示，你想马上再试这关，还是先去点开另一节课？',
         [('再试这关，刚才有一段想看看自己能不能接起来', 't'), ('开另一课，想先知道后面几节各在玩什么', 'i')], 'SCHOOL PLAY'),
    ]),
    ('快速拉力只开这一段', '国别、天气、虚拟损伤。', [
        ('英国开林地或新的一段', '快速拉力选英国。你去熟悉的 Harwood Forest，还是试 Chirdonhead？',
         [('去 Harwood Forest，还想把同一段跑完整', 't'), ('去 Chirdonhead，今晚想认一条不同的英国赛段', 'w')], 'QUICK LAND'),
        ('同一段自己选天气', '还想玩同一段。下局留上次的天气，还是换一种再出发？',
         [('留原天气，我想把这次和旧成绩放一起看', 'game_recording'), ('换天气，想看同一条路在屏幕上有何变化', 'i')], 'QUICK'),
        ('简化或完整损伤', '想体验一个没玩过的快速赛段。车损设简化，还是开完整模拟？',
         [('简化，先想把这条赛段从头看到尾', 'pace_flexible'), ('完整，想保留这作原来的比赛压力', 'r')], 'QUICK'),
    ]),
    ('新赛季开跑前怎么选', '原版等级、测试地点和赛季勘察。', [
        ('首个赛季的级别', '第一个赛季能开了。你从 Rookie 开始，还是选 Professional？',
         [('Rookie，一季要跑很久，想先看看各站', 'pace_flexible'), ('Professional，好奇默认更难的比赛会到哪', 'k')], 'SCHOOL SEASON'),
        ('Rally Yard 或学校赛段测试', '开赛季前想试一下游戏车辆。你先去 Rally Yard，还是去森林学校赛段？',
         [('去小场地，想只试刚在游戏里改的那一项', 't'), ('去学校赛段，想在熟悉的完整环境感觉差别', 'game_recording')], 'TRIAL'),
        ('继续赛季或先勘察', '新一站在赛季菜单里等着。你先进游戏勘察，还是直接选继续赛季？',
         [('勘察，想把新路线先单独看一遍', 'navigation_information_review'), ('直接继续，想把第一次看到它的感受留到正赛', 'i')], 'SEASON'),
    ]),
    ('维修站时间花在哪', '只在维修页看列表、时间与经理抉择。', [
        ('自己排还是车队经理', '赛季第一次进维修站。你自己排作业，还是交给车队经理安排？',
         [('自己排，想看列表里的项目是怎么挤在一段时间里的', 'y'), ('交给经理，想体验在游戏里有人替我做这部分', 'r')], 'SERVICE'),
        ('少选一项或者接受罚时', '维修列表再加一项就会超时。你先留在限时内，还是接受游戏罚时把它加上？',
         [('留在限时内，想把选项压在现有的额度里', 'management_status_review'), ('加上去，想用罚时换一次完整的安排', 'i')], 'SERVICE'),
        ('两项的合计用时与经理建议', '两个维修项目看起来都能选。你先查清这两项加在一起的耗时，还是打开经理建议？',
         [('查耗时，想知道列表到底还留了多少余地', 'navigation_information_review'), ('看建议，想知道游戏里的经理这回更在意什么', 'r')], 'SERVICE'),
    ]),
    ('一个挑战或同机轮流', '伯恩斯挑战和 Hot-Seat 比较用范围。', [
        ('和伯恩斯同车或常用车', '打开伯恩斯挑战。你选和他同款，还是继续用自己最常用的车？',
         [('选同款，想把这次的时间直接放在一起看', 'k'), ('用常用车，想按自己熟悉的画面跑这一轮', 't')], 'CHALLENGE'),
        ('同机单段或整场', '朋友来一起玩原版 RBR。你们同机轮流比一段，还是玩完整场拉力？',
         [('比一段，想让很快就轮到下一人', 'o'), ('玩整场，想看几段加起来名次会怎么变', 'k')], 'HOTSEAT'),
        ('同机参考车开或关', '同机赛轮到你设置。你们开启参考车，还是各跑自己的时间？',
         [('开参考车，好奇看到上一次的节奏玩起来怎样', 'i'), ('关掉，想先各自跑完再揭晓成绩', 'o')], 'HOTSEAT'),
    ]),
    ('在这一段想看或听到什么', '同一游戏三个互不重复的可调显示选择。', [
        ('精简还是全数字仪表', '快速拉力前，数字仪表能设精简或完整。你留哪一种？',
         [('精简，想让路和车占更多画面', 'a'), ('完整，成绩以外也想看游戏给了哪些读数', 'navigation_information_review')], 'HUD'),
        ('屏幕报路或保留语音', '想更专心听 Robert Reid。你保留屏幕路书图标，还是关图标只听声音？',
         [('保留图标，有时喜欢把听见的和屏幕上对一下', 'navigation_information_review'), ('只听声音，想体验整段都由副驾来报的感觉', 'r')], 'HUD'),
        ('重播音乐保留还是调低', '开回放前，你把回放音乐调低，还是保留原来的音量？',
         [('调低，想听清游戏里的车声和环境', 'a'), ('保留，喜欢回放有一段配乐', 'r')], 'HUD QUICK'),
    ]),
    ('跑完一段要不要留足迹', '赛季数据、赛段回放及 PC 车手存档。', [
        ('快段完赛保存或重跑', '快速拉力跑完，菜单能存回放也能重来。你先存这一段，还是再跑一回？',
         [('先存，刚才有一段画面以后还想再看', 'game_recording'), ('再跑，想马上试能不能把同一段接得更顺', 't')], 'QUICK'),
        ('本季数据或下一站', '赛季菜单里能看本季数据。你先打开它，还是继续下一站？',
         [('看数据，想知道自己前几站合起来怎样', 'game_recording'), ('继续，想保住刚才一段接一段的感觉', 'f')], 'SEASON'),
        ('已有车手资料或新资料', '想把另一套显示设置单独留着。你开新车手资料，还是继续用已有进度的存档？',
         [('开新资料，想把两套用法分开试', 'build_alchemist'), ('沿用旧资料，想让现在这个赛季接下去', 'f')], 'SAVE HUD'),
    ]),
    ('这次去哪个原版赛段', '各国原版进图路线。', [
        ('初见日本两段地图', '选到日本，你挑名字熟的 Noiker，还是点平时没选的 Sipirkakim？',
         [('选 Noiker，想完整跑完已经认得的地方', 't'), ('去 Sipirkakim，想看看这次会是什么景色', 'w')], 'LAND QUICK'),
        ('法国 Joux Verte 或 Joux Plane', '法国还剩时间玩一段。你留在跑过的 Joux Verte，还是切 Joux Plane？',
         [('回 Joux Verte，想多留一次同段可比的成绩', 'game_recording'), ('换 Joux Plane，想接着认另一条法国赛段', 'w')], 'LAND QUICK'),
        ('芬兰两条雪地赛段', '芬兰的菜单有 Mustaselka 和 Kaihuavaara。预览后你先开哪条？',
         [('Mustaselka，喜欢先去认得那张场景的地方', 'r'), ('Kaihuavaara，想让今晚有个没重复过的起点', 'i')], 'LAND QUICK'),
    ]),
    ('回想学校过到哪一幕', '原版人物、自己通过的过程和后续。', [
        ('伯恩斯演示或自己首次通过', '森林学校里你最记得哪一幕？伯恩斯的演示，还是你第一次把课程过完？',
         [('演示，一开头就觉得有个人在带我认识游戏', 'r'), ('自己过关，前面试过几次，最后这一回终于接上', 't')], 'SCHOOL PLAY'),
        ('出现进阶或第一次新赛季', '当时你更记得列表里出现进阶课，还是第一次从赛季菜单进入首站？',
         [('出现进阶，刚熟一套，发现学校又多了几项', 'i'), ('进首站，那一刻才觉得是自己的赛季', 'r')], 'SCHOOL SEASON'),
        ('挑战同款还是快速拉力的完赛', '第一次觉得自己和游戏的节奏对上，是用伯恩斯同款挑战，还是单段终于跑到回放页？',
         [('挑战，喜欢和游戏里那位老师有一次直接比较', 'k'), ('到了回放页，第一次能坐下来看看自己从起点到终点', 'game_recording')], 'CHALLENGE QUICK'),
    ]),
    ('先记得哪个原版地点', '以已经体验的赛段画面表达选择。', [
        ('芬兰雪和英国森林', '只留一张原版画面，你留 Mustaselka 的雪地，还是 Harwood Forest 的树影？',
         [('雪地，记得整条路忽然只剩很淡的颜色', 'a'), ('树林，喜欢从两旁都是树的画面一路跑出来', 'w')], 'LAND PLAY'),
        ('日本 Noiker 或澳洲 New Bobs', '你最早认得赛道名字的是日本 Noiker，还是澳洲 New Bobs？',
         [('Noiker，看了几回赛段列表就想起对应的画面', 'w'), ('New Bobs，那回成绩页的名字后来一直记得', 'game_recording')], 'LAND QUICK'),
        ('车外风景与车内读数', '回忆原版的一段完整比赛，最像你记得的是窗外的景色，还是游戏仪表数字？',
         [('窗外，换一个国家就感觉进入新的地方', 'w'), ('仪表，看到那一排就记得当时怎么读这场进度', 'navigation_information_review')], 'HUD LAND'),
    ]),
    ('轮流计时留下的体验', '原版同机多人和发车比较方式。', [
        ('先跑时当纪录或等后一人', '同机轮流比一段，最有意思的是第一个人跑出参考成绩，还是最后一位快碰到它时？',
         [('第一个成绩，后面大家一下都有东西可比', 'game_recording'), ('最后一位，旁边的人都在等他进终点', 'o')], 'HOTSEAT'),
        ('参考车和赛后才看的时间', '和朋友轮流玩过，记得更清楚的是屏幕上有参考车，还是完赛后一起看时间？',
         [('参考车，原来同一段能看到另一台车的节奏', 'i'), ('一起看时间，最记得每个人看见结果的反应', 'o')], 'HOTSEAT'),
        ('同机共同决定天气或试新车', '同机玩那次，你还记得大家选赛段天气，还是自己挑了辆平时不选的车？',
         [('选天气，开赛前就有人在猜会是什么画面', 'o'), ('挑新车，在旁边看熟了才发现自己也想试它', 'i')], 'HOTSEAT'),
    ]),
    ('赛季里哪件东西最属于你', '本地存档、维修选择、场间和回放回顾。', [
        ('档案名字或累计数据', '回到当年的车手档案，你先想起自己填的名字，还是赛季数据里的成绩？',
         [('名字，那是我自己开始第一季时留下的', 'r'), ('赛季数据，翻其中几站还能想起当时怎么一路跑来', 'game_recording')], 'SAVE SEASON'),
        ('修理时间或者进入新一站', '这个赛季最有印象的是维修站最后确认那刻，还是下一站第一次认得全条路线？',
         [('确认维修，记得各个项目最后是怎么拼在一起的', 'y'), ('认得新路线，那一站终于不只是菜单里的地名', 'w')], 'SERVICE SEASON'),
        ('完赛回放或游戏的领航声', '想记下一场经典 RBR，你最想留完赛后那段回放，还是当时熟悉的副驾声音？',
         [('回放，看得见自己过去那一回留下了什么', 'game_recording'), ('副驾声音，一听那个说话声就认出是这作', 'r')], 'QUICK HUD'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RBRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'RBR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(sig, sig))
                     for i, (option, sig) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='按 2004 Windows 原版（含大陆正版简中发行）中本人真正玩过的阶段回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='richardburnsrallywindows', title='理查德·伯恩斯拉力赛', game_ids=['richard-burns-rally'],
    scope='Warthog/SCi Windows 原版的森林学校、快速拉力、完整赛季、伯恩斯挑战及同机轮流。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '2004 Windows 原版 Richard Burns Rally / RBR，大陆星空娱动正式简体光盘名《理查德·伯恩斯拉力赛》，2006-07-12 上市。',
        '按当年原版玩法答题；快赛重跑不能等同赛季重跑，原版多人为 Hot-Seat 轮流，题面不要求较新系统兼容、联机或插件。',
        'RSF/Rallysimfans、NGP、RSRBR 或其他插件赛段和浏览器网络排名不在这套题的范围。',
    ],
    modes=[dict(id='default', label='理查德·伯恩斯拉力赛 · 原版 Windows', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
