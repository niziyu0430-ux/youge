"""Soccer Online: Ball 3D, official Steam Windows game."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/485610/?l=schinese'
NEWS = 'https://steamcommunity.com/app/485610/allnews/'
MANUAL = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2049413701'


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'B3D_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('PC', 'Unusualsoft · Steam 简中本体', STEAM,
           'Steam 485610，原生 Windows，2017-03-31 发行，简中《足球在线：球3D》，英文 Soccer Online: Ball 3D；支持简繁中界面。',
           'Steam 元数据的账号和联网提示按所用入口；单人对机器人不等于队友一起对机器人。'),
    source('TUTOR', 'Unusualsoft · 单一圆盘球员和可重开的教程', STEAM,
           '操控一名圆盘球员；教程中可看移动、跳、弧线和冲刺提示，并继续单人练习。',
           '不取已移出教程的低球专门教学。'),
    source('BOTS', 'Unusualsoft · 机器人难度与角色',
           'https://store.steampowered.com/app/485610/Soccer_Online_Ball_3D/?curator_clanid=44819059&l=arabic',
           '同 App 官方介绍可选四档机器人难度，并可练前锋或守门员。',
           '只说该作单人入口实际角色，不套用联机球场、规则和队伍切换。'),
    source('LIMIT', '创作者 · 2026 联机房不提供机器人填位',
           'https://steamcommunity.com/app/485610/discussions/0/573793962962390257/',
           '开发者确认不能在多人房加机器人，提问者所称离线机器人为独立入口。',
           '仅验证入口区别，不保证首次认证或特定区域网络状态。', 'official_support'),
    source('TEAM', '创作者 · 机器人模式与普通房间的队伍调整区别',
           'https://steamcommunity.com/app/485610/discussions/0/594015574338572147/',
           '机器人模式不切换红蓝队；普通房间有相应权限可拖选队伍或用昵称右侧菜单。',
           '联机场景按当时能连接且已有权限的历史经历。', 'official_support'),
    source('PLAY', '开发者演示 · 球星造型、训练机器人及统计',
           'https://www.youtube.com/watch?v=sZYyTwthUys',
           '官方原生 Steam 发行演示，记录球员圆盘、队服、不同球场、回放和训练机器人。',
           '配合当前商店和补丁核对，不采用旧版固定场地总数。', 'firsthand'),
    source('GUIDE', 'Unusualsoft · 圆盘动作、草地显示与回放标记', MANUAL,
           '开发者写明球员为圆盘；草地 3D 显示、切弧线输入和录回放时加绿点标记。房间可按名称、标签、球场查找。',
           '旧版指南只与仍能证实的游戏菜单互证，不涉及网络配置步骤。', 'official_support'),
    source('REPLAY', 'Unusualsoft · 转播、动作、俯视、跟随回放', STEAM,
           '可看 TV、Action、Top Down、Follow Player 等回放视角。球员统计与全场最佳记分板可见。',
           '只讨论比赛时已经保存的可用回放。'),
    source('CUSTOM', 'Unusualsoft · 2026-02-07 v4.23 实装',
           'https://steamcommunity.com/games/ball3d/announcements/detail/540003980950897334/',
           '增加 Custom Mode 参数选项和设置中的自动记录回放。',
           '自定义对局以所用的房间和权限为准，不假定机器人模式可用这套参数。', 'official_support'),
    source('ARENAS', 'Unusualsoft · 球场、季节和网络选项',
           'https://store.steampowered.com/app/485610/Soccer_Online_Ball_3D/?curator_clanid=45552498&l=english',
           '有 Classic、Real、Urban、Small、Big 等体育场与季节设定；篮球、手球、冰球明确是网络体育项目，冰球用冰球饼。',
           '只在玩过的在线房或回放提到这些；题不依赖今天的房间人口。'),
    source('LOOK', 'Unusualsoft · 队服、既得徽章与虚拟配饰', STEAM,
           '可选球员外观、徽章、队服和已有配饰，如帽子，庆祝有相应特效。',
           '只用自己的已有物件或默认外观，避开交易、随机箱及付费建议。'),
    source('EMOTE', 'Unusualsoft · 4.20–4.22 徽章与表情', NEWS,
           '4.20 后徽章可在进球画面出现，4.22 增加比赛中表情选择器。',
           '仅问已玩过的呈现与本地设置，不要求现场向别人发消息。', 'official_support'),
    source('ACH', 'Steam 原生数据 · 教程、完赛、首球和帽子戏法',
           'https://steamcommunity.com/stats/485610/achievements',
           '开发者成就列 Will To Learn、Knowledge、First Goal、Hattrick、Ball 3D Player 和 UFO 画面。',
           '不假定各成就可在机器人模式解锁，不用百分比或成就有无判断能力。', 'official_support'),
]


GROUPS = [
    ('第一次先在哪练', '菜单教程、重复练习和明确已有的沙盒动作。', [
        ('先教程还是先机器人', '刚打开 Ball 3D。你先进圆盘球员的教程，还是去和最低档机器人踢一场？',
         [('进教程，想先看懂这个圆盘怎样碰球', 'navigation_information_review'), ('和机器人踢，想直接在比分里感受一回', 'k')], 'TUTOR BOTS'),
        ('教程结束多停一会还是进模式', '教程刚出现完成提示，场上还能继续练。你多放几次球，还是转去机器人比赛？',
         [('留在教程，刚学的动作再连一轮', 't'), ('去机器人，想看场上多了别的球员以后怎样', 'i')], 'TUTOR BOTS ACH'),
        ('先练弧线或起跳', '回到教程沙盒。还想再练一件事，你先试屏幕里的弧线球，还是先试圆盘跳起来？',
         [('先试弧线，好奇球在画面里怎么拐出去', 'i'), ('先练跳，想把按键和动作的时间对上', 't')], 'TUTOR GUIDE'),
    ]),
    ('不进多人房也能踢一场', '机器人角色、难度和已核准重赛。', [
        ('机器人练前锋或守门', '机器人菜单让你练前锋或门将。你今天站哪边？',
         [('练前锋，想看自己能不能先把球送进网', 't'), ('练门将，想体验队里最后这一道位置', 'r')], 'BOTS LIMIT'),
        ('机器人同难度或升一档', '这一档机器人刚打赢。下一场留原档，还是升一档？',
         [('留原档，想把偶尔能做到的事多做几次', 't'), ('升一档，看看这一轮自己还能不能拿分', 'k')], 'BOTS'),
        ('刚输后重赛或回教程', '这场机器人赛输了。你开同样的一局重踢，还是回一次教程沙盒？',
         [('再踢一场，想把手上的感觉接下去', 't'), ('回沙盒，先弄清圆盘和球是怎么挨到一起的', 'navigation_information_review')], 'BOTS TUTOR GUIDE'),
    ]),
    ('场上只由你控制这一名', '球员圆盘的责任和选择。', [
        ('反弹球来了自己触还是交给队友', '以前踢过一场多人局，队友已经靠近球。你让他先碰，还是自己去接下一脚？',
         [('让队友先碰，想留一点空让他把这下接稳', 'o'), ('自己接，想弄清这个圆盘能不能接住反弹球', 't')], 'TUTOR GUIDE'),
        ('机器人训练中的轻触和直接尝试得分', '单人练前锋时，下一颗球已经到圆盘前。你先试轻触，还是直接试一次射门？',
         [('轻触，想知道少用一点力画面会有什么区别', 'i'), ('射门，想把这一回从接球打到出结果', 'f')], 'TUTOR BOTS GUIDE'),
        ('守门机器人练一次还是回看', '机器人练过守门。你接着开同样一局，还是先回看已经录好的那场比赛？',
         [('开一局，想多接几次球再换项目', 't'), ('看回放，想知道球到了门前时其他人站在哪', 'game_recording')], 'BOTS REPLAY'),
    ]),
    ('回放怎么留住想看的那秒', '不同实际回放设置及画面选择。', [
        ('自动录制或手动挑', '你用的版本可以自动录回放。你让它每回都录，还是只手动留特别的一场？',
         [('自动录，想以后还有机会找到普通的场次', 'game_recording'), ('手动挑，只留下我记得有意思的比赛', 'c')], 'CUSTOM REPLAY'),
        ('给有意思的回合加标记', '正在录比赛，刚有个进球想重看。你立刻留个绿点标记，还是赛后从头找？',
         [('留绿点，打开回放就先找到这一次', 'navigation_information_review'), ('从头看，想记住它是怎么从上一轮接来的', 's')], 'GUIDE REPLAY'),
        ('跟随球员还是俯视', '重播一场熟悉的球。你用球员跟随镜头，还是切到俯视看全场？',
         [('跟随，想重看自己当时屏幕上出现了什么', 'r'), ('俯视，想看看其他圆盘分别在什么位置', 'navigation_information_review')], 'REPLAY'),
    ]),
    ('开场之前先定哪件事', '历史房间的设置、场地和单人训练替换。', [
        ('开普通足球或 Custom', '想起以前能开房的一次。你用原足球规则，还是打开 4.23 的自定义规则试一场？',
         [('原规则，想继续用大家都熟的一套', 'o'), ('自定义，喜欢看换参数后同一场能玩成什么样', 'i')], 'CUSTOM PC LIMIT'),
        ('已可进入的 Classic 与 Urban', '以前两个球场都能进时，你先选 Classic，还是去街头的 Urban 球场？',
         [('Classic，最想用熟悉的球场和人打完一局', 'o'), ('Urban，先想看街景里圆盘踢球是什么样', 'w')], 'ARENAS'),
        ('个人只练新角色或继续同一位置', '今天只玩单人。上回练的是门将，下一轮你切前锋，还是继续留在门前？',
         [('切前锋，想换个角色看看同一群机器人怎么动', 'i'), ('继续门将，想把刚刚有点顺的感觉接下去', 't')], 'BOTS LIMIT TEAM'),
    ]),
    ('屏幕上要留几样东西', '使用真实画面选项和既有外观。', [
        ('球场三维草地开关', '想让球在屏幕上更醒目。你关 3D 草地，还是留着球场原来的样子？',
         [('关草地，想看清球和圆盘的相对位置', 'navigation_information_review'), ('留着，想继续看有立体草地的球场', 'a')], 'GUIDE PLAY'),
        ('队服颜色或换已有徽章', '想给圆盘球员换个样子。你先挑队服，还是换一个已经有的徽章？',
         [('队服，想一碰球就认出自己是哪一个', 'a'), ('徽章，想看看进球画面跟着变成什么样', 'creative_edit_trial')], 'LOOK EMOTE PLAY'),
        ('已有帽子或保留简洁圆盘', '你已经有一顶能戴的帽子。下一场想用它，还是保留最简单的圆盘外观？',
         [('戴帽子，想让这个圆盘像自己的角色', 'r'), ('保留简洁，跑起来更容易一眼认出轮廓', 'a')], 'LOOK TUTOR'),
    ]),
    ('比赛结束先查还是再来', '赛后记分板与本机回放、不同脑内比较。', [
        ('赛后最佳和自己的统计', '一场踢完，记分板出了全场最佳。你先看是谁，还是先翻自己的比赛统计？',
         [('看全场最佳，想知道刚才谁的表现最出彩', 'k'), ('看自己的统计，想和同样位置的上一场比一比', 'game_recording')], 'REPLAY'),
        ('进球和门前没进球的回合', '手上有一场回放。你先找那个进网的球，还是看之前门前没进的那几秒？',
         [('找进球，想留下记得最清楚的那一刻', 'c'), ('看没进的球，想知道事情从哪里发生了变化', 't')], 'REPLAY GUIDE'),
        ('转播镜头或动作视角', '有个空当想重看整场。你用电视转播视角，还是用游戏的动作视角？',
         [('转播，想像看一场比赛一样完整看完', 'r'), ('动作视角，想看看同一个进球放到另一角度', 'i')], 'REPLAY'),
    ]),
    ('过去的线上体育房还想玩哪项', '只取以前参加的特定项目且有替代的单人来源。', [
        ('冰球饼与足球的圆球', '以前在线玩过两种。再选一次，你会回普通足球，还是去用冰球饼的冰球？',
         [('普通足球，想用熟悉的圆球和大家接一场', 'o'), ('冰球，想试同一个圆盘碰上冰球饼时的不同', 'i')], 'ARENAS'),
        ('篮球与手球模式', '如果这两个你都玩过，此刻更想重开篮球还是手球？',
         [('篮球，想看看这场几个圆盘怎么跑成一队', 'o'), ('手球，想知道回到不同的门前能打出什么', 'i')], 'ARENAS'),
        ('不等人先踢单人或练操作', '今晚只想自己玩。你先开一场机器人训练，还是进教程沙盒随便碰一会儿球？',
         [('开机器人，想留一个完整比分', 'f'), ('进沙盒，不设比分慢慢玩就好', 'h')], 'TUTOR BOTS LIMIT'),
    ]),
    ('什么时候觉得自己开始会玩了', '本体教程、角色玩法和使用手感。', [
        ('练成弧线或第一次一球入门', '哪一幕更像学会了这作？教程的弧线球踢出来，还是第一次在比赛里进球？',
         [('弧线球，终于看出圆盘能把球送到另一边', 't'), ('正式进球，进网后才想到自己刚刚做成了', 'f')], 'TUTOR ACH'),
        ('守门或前锋的第一次有效动作', '练机器人时，最记得门将头一次挡住球，还是前锋第一次跑出一个进球？',
         [('挡住球，从那球起才觉得自己像门将', 'r'), ('前锋进球，试了好几趟终于有一回进网', 't')], 'BOTS TUTOR'),
        ('难度升档和完赛比分', '玩机器人那阵，印象更深的是自己敢升难度，还是把一场原本想重来的比赛踢完？',
         [('升难度，想知道下一档自己能撑到什么程度', 'k'), ('踢到结束，第一次看到那个完整结果还挺想记住', 'game_recording')], 'BOTS ACH'),
    ]),
    ('只有这一作长这样的画面', '已有表情、虚构庆祝、场景和圆盘。', [
        ('记分板或 UFO 庆祝', '有一场看过 UFO 庆祝。你更记得飞碟画面，还是记分板上亮出来的全场最佳？',
         [('飞碟，进球时画面突然成了另一回事', 'a'), ('全场最佳，想知道整场到底谁最亮眼', 'k')], 'ACH REPLAY'),
        ('徽章和原始圆盘', '重看以前的比赛，你一眼认出自己是靠进球时的徽章，还是球场上圆盘本来的颜色？',
         [('徽章，那张图一出来就知道是谁进的', 'a'), ('圆盘颜色，移动起来就知道自己在场上哪', 'navigation_information_review')], 'EMOTE LOOK PLAY'),
        ('自己先看圆盘还是机器人开球', '第一次和机器人踢，你先记得自己只是一个圆盘，还是别的圆盘一起跑起来那一幕？',
         [('自己的圆盘，最喜欢那么简单的样子也能踢球', 'a'), ('一队跑起来，突然想看它们会去哪边堵球', 'i')], 'PLAY GUIDE BOTS'),
    ]),
    ('赛后哪一格讲得清楚', '复盘视角、记录与拿分里程碑。', [
        ('俯视的跑位和球员跟随', '看过一场保存的重播，你记得更细的是俯视时两队的位置，还是跟着自己看那回合的画面？',
         [('俯视，才看出当时每个人是怎么散开的', 'navigation_information_review'), ('跟自己，画面和当时手里玩的感觉一下接上了', 'r')], 'REPLAY'),
        ('绿点还是全场看完', '回顾常看的回放，你最享受跳到自己记了绿点的那一段，还是从头看出比分怎么变？',
         [('跳到那一段，有心留的一球很快就找到了', 'game_recording'), ('从头看，想顺着比赛自己发生的顺序再过一遍', 's')], 'GUIDE REPLAY'),
        ('第一次进球和一次帽子戏法', '如果两种都经历过，你先想起第一次进网，还是一场里连续积到三个进球？',
         [('第一次进网，那一刻我才觉得真的玩进去了', 'r'), ('三个进球，记得整场反复有能接下去的机会', 'k')], 'ACH PC'),
    ]),
    ('记得的是一场球还是换个项目', '本体历史玩法、单人练习和真实不同的争球体验。', [
        ('第一次划过冰面或本体足球', '过去玩过冰球后，你先想起换成冰球饼的画面，还是回到本体足球后第一脚？',
         [('冰球饼，第一次看它跑出去就觉得跟以前不一样', 'i'), ('足球第一脚，还是认得原来圆球的反应', 'r')], 'ARENAS'),
        ('最常用外观与经常打开的练习', '对你来说最像自己在玩 Ball 3D 的，是换好队服那一刻，还是又开了一场自己的机器人赛？',
         [('队服，想起自己给圆盘挑的颜色', 'a'), ('机器人，可以挑一个想练的位置继续踢', 't')], 'LOOK BOTS PLAY'),
        ('一次队伍配合或个人回放', '回想打得开心的一场，你先和人说那次传球配合，还是打开已存的个人回放片段？',
         [('先说配合，最记得两个队友正好都想到了那里', 'o'), ('找回放，想留住自己那一轮看到的东西', 'game_recording')], 'PC REPLAY'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'B3DS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'B3D_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=opt, signal=SIGNALS.get(sig, sig))
                     for i, (opt, sig) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='按本人玩过的 Windows Steam 正式版、单人入口或以前进入过的多人房回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='ball3dsteam', title='足球在线：球3D', game_ids=['steam-485610'],
    scope='Windows Steam 的教程、机器人、球员外观和回放；已经体验的玩家房间、球场和变种体育。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        'Steam 正式简中《足球在线：球3D》，常见 Ball 3D: Soccer Online 与 Soccer Online: Ball 3D 同一 App。',
        '训练和 Vs Bots 是个人入口。开发者确认多人房不能补机器人，机器人不换红蓝队；球场、季节和其它体育项目按既往可玩的网络房间。',
        '线上体验以当时的地区、连接和房间权限为准，不需要今天有人开房。自动录回放来自 4.23，队服只采用默认或已有物品。',
    ],
    modes=[dict(id='default', label='足球在线：球3D · Steam Windows', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
