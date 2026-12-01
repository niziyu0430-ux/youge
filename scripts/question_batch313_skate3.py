"""Original Skate 3 questions for the 2010 console base game."""

from question_authoring import SIGNALS


MANUAL = 'https://www.gamesdatabase.org/Media/SYSTEM/Microsoft_Xbox_360/Manual/formated/Skate_3_-_2010_-_Electronic_Arts.pdf'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'SKATE3_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('RELEASE', 'EA 2010 发行稿 · PS3／Xbox 360 与本体',
           'https://news.ea.com/press-releases/press-releases-details/2010/Team-up-and-Throw-Down-in-SKATE-3-on-May-11th/default.aspx',
           'EA Black Box 2010 年在 PS3 和 Xbox 360 发布正篇，含 Port Carverton、Frank、Skate.Park 和 Object Dropper。',
           '仅指 2010 第三代主机本体，排除模拟器、重编译、DLC 和之后的 skate.。'),
    source('XBOX', '微软现行 Xbox 商品页 · 正式向下兼容',
           'https://www.xbox.com/en-us/games/store/Skate-3/BNKDKQXMXRR2',
           'Xbox One 和 Xbox Series X|S 可玩这套旧主机游戏。',
           '以正版主机本体为问卷范围，不讨论云传输或非官方 PC 移植。', 'official_store'),
    source('NAME', '游民星空 · 中文条目与主机同名核对',
           'https://ku.gamersky.com/2010/Skate-3/',
           '中文通称《滑板3》，与 PS3/Xbox 360 的 2010 Skate 3 对应。',
           '只作译名证据，不据此认为原版有简中。', 'publisher_press'),
    source('SCHOOL', '开发者录像 · Coach Frank 的 Skate.School',
           'https://www.youtube.com/watch?v=NvgCeMbM0ZA',
           '原版课程由 Coach Frank 引导，既有基础也有后续课。',
           '仅讨论游戏课目、画面及选择，不复述现实动作。'),
    source('DISTRICT', 'EA 开发录像 · 市中心',
           'https://www.youtube.com/watch?v=AZFB3dTDPEc',
           '制作组现场展示 Port Carverton 的 Downtown 区。',
           '不把桌面第三方版、现实地点或游戏外教程放进题面。'),
    source('UNIVERSITY', 'EA 早期演示 · 大学区与本体功能',
           'https://news.ea.com/press-releases/press-releases-details/2010/SKATE-3-Demo-Drops-in-on-Xbox-Live-Marketplace-and-PlayStation-Network/default.aspx',
           'Port Carverton University District、Skate.School、Own the Lot、物件投放与回放纳入公开玩法。',
           '结合原版手册和本体证据，不引用试玩独有内容。'),
    source('UI', 'EA 原版手册扫描 · 本地生涯、镜头、音乐和教学页', MANUAL + '#page=3',
           '镜头、字幕、音乐播放列表可调；可自建角色，关卡后自动保存；游戏有暂停菜单和技术动作提示。',
           '只描述屏幕可选信息，不教现实滑板动作。', 'official_product'),
    source('CHALLENGE', 'EA 原版手册扫描 · Own/Kill、地图与挑战差别', MANUAL + '#page=4',
           '挑战可由地图或现场开启，结算显示完成、解锁和销量；部分可重做达成 Kill；Own the Lot 可分段完成，另有 Photo、Film、跟随 Reda 和单机自由玩。',
           '只用本体离线项目，不用摔倒伤害、速度赛或危险动作。', 'official_product'),
    source('CAREER', 'EA 原版手册扫描 · 本地队员、地图传送与商标', MANUAL + '#page=5',
           'My Career Team 招募离线队员，部分照片和影片及 Free Play 可换队员；项目解锁后从挑战地图传送，可选预设队标。',
           '不引用网络团队、在线图案工具或跨主机存档。', 'official_product'),
    source('PARK', 'EA 原版手册扫描 · Skate.Park 与物体编辑', MANUAL + '#page=6',
           'Skate.Park 经生涯解锁；可添加、复制、删除、移动和转向虚拟物体。Own the Spot 解锁部分公园部件。',
           '限本地虚拟编辑、测试与保存，不使用 DLC 或线上发布。', 'official_product'),
    source('REPLAY', 'EA 原版手册扫描 · 近 90 秒和本机保存', MANUAL + '#page=6',
           'Replay Editor 显示最近至多 90 秒，可改镜头、照片、剪起止、暂停、保存个人回放并重编。',
           '仅在本机存档与个人回放时成立，不承诺服务端 Skate.Reel。', 'official_product'),
    source('NAMED', 'TrueAchievements · 原版单机挑战实际清单',
           'https://www.trueachievements.com/game/Skate-3/walkthrough/3',
           '360 玩家记录原版大学/市中心/工业区，包含 The Art of Rail 影片、Over the Rainbow 照片及 Marraffa’s Skatepark 任务。',
           '只用描述的已核原版关目，不依据攻略转述操作。', 'firsthand'),
    source('SERVICE', 'EA 官方平台服务迁移',
           'https://forums.ea.com/blog/skate-game-info-hub-en/skate-3-maintenance---may-6-2025/12155671',
           '官方曾为 PS3、Xbox 360 和向下兼容主机做老服务迁移，平台状态分开。',
           '问卷只调用个人本地流程，无在线状态承诺。', 'official_support'),
]


GROUPS = [
    ('先回学校还是去城区', '围绕 Frank 的本体课和离线地图选择当下入口。', [
        ('Frank 的基础或自由玩', 'Coach Frank 的基础课还有一项没做。今晚只玩一小会儿，你会回学校，还是去大学区自由玩？',
         [('回学校，想把那项任务补完', 'f'), ('去大学区，想自己看看熟悉的画面', 'i')], 'SCHOOL UNIVERSITY CHALLENGE'),
        ('先看动作指南或先看游戏输入图', '你遇到一个不太懂的游戏动作。暂停页能看三维示范，也能打开分析器看自己的手柄输入。先看哪个？',
         [('看示范，先知道游戏希望呈现什么', 'navigation_information_review'), ('看输入，想和自己刚才的结果对照', 't')], 'UI SCHOOL CHALLENGE'),
        ('用进阶课程选择这一晚', 'Skate.School 已有一门进阶课，挑战图也亮了一处没去过的点。你先找 Frank，还是先去地图上看看？',
         [('先找 Frank，想把上次看到的课程接下去', 'y'), ('先去地图，新记号已经让我好奇了', 'i')], 'SCHOOL CAREER CHALLENGE'),
    ]),
    ('先逛一段还是跳进任务', '把虚构城区、挑战入口和跳转分别用于取舍。', [
        ('市中心地图与现场', 'Downtown 的挑战地图里有一个新标记。你会直接传到任务入口，还是先自由逛一会儿再找它？',
         [('直接传，今天很想做完这一个目标', 'f'), ('先逛，想看看没按标记走会碰到什么', 'i')], 'DISTRICT CHALLENGE CAREER'),
        ('工业区和大学区', '工业区还有没去过的点，大学区旁边也亮着熟悉的挑战。余下时间先留给哪里？',
         [('工业区，想看看与大学区不一样的地方', 'i'), ('大学区，想把熟悉的几个挑战接着做', 'y')], 'UNIVERSITY NAMED CAREER'),
        ('跟着 Reda 或自己挑目标', 'Reda 的跟随任务可开，你也能在挑战图自由挑。第一次到新一片地区，你想跟他看看，还是自己找一个任务？',
         [('跟 Reda，想知道他会挑哪些地方', 's'), ('自己找，比较想决定先从哪开始', 'i')], 'CHALLENGE CAREER'),
    ]),
    ('挑战算过关就走吗', '在 Own、可选 Kill、分项完成和新解锁间取舍。', [
        ('Owned 后可追更高评价', '挑战已经亮出 Owned，列表也标明可以继续拿 Kill。你会重做拿更高评价，还是趁现在去下一个点？',
         [('重做，想试试看同一项目还能做成什么样', 't'), ('去下一点，这个已经能告一段落', 'f')], 'CHALLENGE CAREER'),
        ('Marraffa 公园的下一项目', 'Marraffa’s Skatepark 的 Own the Lot 已记下一部分目标。你会趁现在做下一项，还是去找一处新点，下次再回来？',
         [('继续做，刚记住这一片有哪几项', 'f'), ('去新点，反正这边的完成项留得住', 'pace_flexible')], 'CHALLENGE NAMED'),
        ('新地形部件的用处', '刚完成一个 Own the Spot，结算解锁了公园部件。你会先去编辑器看看新部件，还是在挑战图找下一个点？',
         [('看新部件，想知道它会怎么改我那张图', 'creative_edit_trial'), ('找下一个点，想把连续发现的感觉留住', 'i')], 'CHALLENGE PARK'),
    ]),
    ('职业队里的这一晚', '围绕离线队、游戏角色和品牌的真实成长。', [
        ('招来的队友和原来主角', '销量里程碑刚解锁新队友。这回自由玩，你会先用新队友看看，还是照常用自己的角色？',
         [('先用新队友，想看这人出场是什么感觉', 'i'), ('用自己角色，我想让这一段有个连续的样子', 'a')], 'UI CAREER CHALLENGE'),
        ('队标和挑战结算', 'My Career Team 可以看现成队标，地图上也有一项已开挑战。你会先给队伍选形象，还是先做挑战看看销量？',
         [('选队标，认得出这是谁的队才想往下玩', 'a'), ('做挑战，今天更想看到进度往前一点', 'f')], 'CAREER CHALLENGE'),
        ('自由玩喊一位已解锁滑手', '你已经解锁了可以召来的滑手。没有任务卡时，是叫一位来同场，还是自己继续在街区看新地方？',
         [('叫一位，想让这次游戏有个同场的人', 'g'), ('自己探索，想去哪再临时决定', 'i')], 'CHALLENGE CAREER DISTRICT'),
    ]),
    ('拍照和拍片给谁先上', '对比可证的两种挑战、时间与虚拟拍摄。', [
        ('Over the Rainbow 或 The Art of Rail', '照片挑战 Over the Rainbow 亮着，影片 The Art of Rail 也已开。今晚你想先完成哪一个？',
         [('照片，想留一张一眼认得出的画面', 'a'), ('影片，喜欢在时限里把几项目标接起来', 'y')], 'CHALLENGE NAMED'),
        ('影片超时后直接换任务吗', '一项 Film 挑战刚超时，照片任务也能开。下一次会继续和时限较劲，还是先做照片换种方式？',
         [('重试影片，想确认上一局缺的那一步', 't'), ('换照片，想留一份更容易选画面的结果', 'a')], 'CHALLENGE REPLAY'),
        ('换队友出镜的照片项目', '一项照片挑战允许换已解锁的队员。你会用刚招来的人，还是留自己熟悉的角色完成照片？',
         [('让新人来，以后能认得这是谁第一次出场', 'i'), ('留熟悉角色，想让这一组照片看起来像同一人', 'a')], 'CAREER CHALLENGE'),
    ]),
    ('编辑自己的场地先做什么', '围绕原版 Skate.Park 真实的游戏编辑器界面。', [
        ('复制部件还是挪旧物件', 'Skate.Park 里刚摆好一个部件。你会先复制一份试不同摆法，还是直接挪这一个，把整体看顺？',
         [('先复制，想同时看看两种样子', 'creative_edit_trial'), ('挪这一个，先把场地的布局理顺', 'y')], 'PARK RELEASE'),
        ('试地形或继续补布置', '通过生涯解锁了 Plaza 地形。今晚你想先用已有东西试逛一下，还是多加几个游戏物件再进去看看？',
         [('先试逛，想知道现在这张图哪里最顺眼', 't'), ('多放几个，想先把脑子里的样子摆出来', 'creative_edit_trial')], 'PARK CHALLENGE'),
        ('编辑器教程或新的道具', '公园里有个本来想挪开的长椅。你会回编辑器交互教程看看菜单，还是从道具栏先试一件别的？',
         [('看菜单，想弄清哪些设定还可以改', 'navigation_information_review'), ('换道具，看看另一件放进去会怎样', 'creative_edit_trial')], 'PARK'),
    ]),
    ('回放编辑先看哪里', '围绕剪辑范围、镜头和本机记录分配注意。', [
        ('九十秒剪哪一段', '回放编辑器刚带进了最近一段游戏。你会先剪出最想留的几秒，还是先换镜头看看原片？',
         [('先剪短，想把真正记得的一段留下来', 'game_recording'), ('先换镜头，看看原片还有没有意外画面', 'i')], 'REPLAY'),
        ('同一张图照片和短片', '大学区的个人回放停在喜欢的一帧。你会先留照片，还是保存一段能看出整个过程的视频？',
         [('留照片，觉得那一帧已经够了', 'a'), ('存视频，前后发生的事也值得留着', 'game_recording')], 'REPLAY UNIVERSITY'),
        ('旧回放重剪或另录', '个人回放里一段市中心画面还能重新编辑。你会重剪那段，还是回游戏记录今晚这一局？',
         [('重剪，想把上次没弄好的镜头补回来', 'creative_edit_trial'), ('录今晚，有一段新的体验更想留下', 'game_recording')], 'REPLAY DISTRICT'),
    ]),
    ('暂停菜单还有哪件事想做', '比较实际的本地菜单、关卡存档与界面选择。', [
        ('保存的关卡与下一批地点', '上一项挑战已自动保存。你会在最后一点时间里翻解锁结果，还是先传到明天想打的标记看看？',
         [('看解锁，想弄清这局已经给了哪些进度', 'management_status_review'), ('去标记看看，想给下次找个感兴趣的起点', 'i')], 'UI CHALLENGE CAREER'),
        ('自由玩改背景数量', 'Free Play 可以调游戏里的行人数量。你会留原设置接着逛，还是调少一点给自己留一段更干净的录制画面？',
         [('留原设置，喜欢场景里一直有东西变化', 'a'), ('少一点，想让回放里更容易认出画面主角', 'game_recording')], 'CHALLENGE REPLAY'),
        ('改播放列表或直接玩', '暂停菜单的 Music Player 能自己选歌。剩下几分钟，你会留默认直接打挑战，还是先把今晚想听的曲目挑出来？',
         [('直接打，想留时间给刚打开的挑战', 'pace_flexible'), ('先选歌，之后回想这次也会记得这首', 'a')], 'UI CHALLENGE'),
    ]),
    ('哪片区域和哪项挑战记得清', '从自己打开过的原版地图、任务与结果回顾。', [
        ('大学区与市中心', '大学区和市中心都自由玩过。现在更想回的，是记得任务怎么接的地方，还是印象里最好看的那个角落？',
         [('回任务清楚的地方，想找到上回停下的位置', 'y'), ('回那个角落，光想到画面就想再去看', 'a')], 'UNIVERSITY DISTRICT CHALLENGE'),
        ('工业区的未完成记忆', '你逛过工业区，也在那里完成过一项任务。最想和朋友提的是先找到的地点，还是那项任务结算？',
         [('先找到的地点，那处和原来想的不一样', 'i'), ('任务结算，把这一片玩出一个清楚的结果', 'f')], 'NAMED CHALLENGE'),
        ('对 Reda 的印象', '你跟过 Reda，也独自逛过同一区域。哪一次更让你记住了那个地方？',
         [('跟 Reda，记得他把我带去了哪里', 's'), ('自己逛，认得哪些地方是我自己选的', 'i')], 'CHALLENGE CAREER'),
    ]),
    ('队伍进度留下哪件事', '根据生涯离线队成长的已体验节点回顾。', [
        ('第一个队友与第一个队标', '招到第一位队友，也给队伍换过一次标志。现在想到刚建队那天，哪件事更记得清？',
         [('队友，队伍从一个人变成有同伴之后才有感觉', 's'), ('队标，第一次在游戏里认得出自己的队', 'a')], 'CAREER CHALLENGE UI'),
        ('销量和挑战里的进度', '追过虚拟板销量，也打过能分次完成的 Own the Lot。回想最想继续的一段，是销量里程碑，还是一点一点做完地图目标？',
         [('销量里程碑，每做一次就能看总数变化', 'f'), ('做地图目标，想把那片区域完整玩一遍', 'y')], 'UI CHALLENGE CAREER'),
        ('队员照片与自由玩', '你用队友拍过本地照片，也从菜单让他一起出现在自由玩。哪个画面现在想起来更像这支队伍？',
         [('照片，能认得出这是谁的造型', 'a'), ('自由玩，跟自己的角色在一处更像同队', 'g')], 'CHALLENGE CAREER'),
    ]),
    ('自己创造的东西值不值得找回来', '只回想现有本地公园、记录以及制作过程。', [
        ('公园部件和整张布局', '你通过 Own the Spot 拿过新的部件。现在要选一个记住，会记住刚解锁那一件，还是看到它和原布局放在一起？',
         [('新部件，想到它就记起那项挑战', 'f'), ('放一起，才觉得这块场地开始变成自己的', 'creative_edit_trial')], 'PARK CHALLENGE'),
        ('保存照片还是保留片段', '你在本机回放里做过短片，也留过一张照片。现在只打开一个，更想看什么？',
         [('照片，一眼就能记起当时觉得好看的地方', 'a'), ('短片，想把那段过程从头到尾接上', 'game_recording')], 'REPLAY'),
        ('剪完后想复用说明还是镜头', '你在 Replay Editor 试过起止点，也试过换镜头。后来最常用的是更容易找片段的剪辑，还是更喜欢的取景？',
         [('剪辑，用它留下想找的那几秒', 'game_recording'), ('取景，换画面之后好像看到另一局', 'creative_edit_trial')], 'REPLAY'),
    ]),
    ('重回这款留下哪种玩法', '用可辨识的本地游戏流程回顾体验。', [
        ('看过 Frank 和游戏分析器', 'Frank 的课和游戏动作分析器都看过。后来玩到不懂的项目，你第一反应更像回学校，还是先看屏幕上的分析？',
         [('回学校，习惯先有人带我从头试一次', 's'), ('看分析，想先看看我刚才实际按出了什么', 'navigation_information_review')], 'SCHOOL UI'),
        ('再玩曾经 Owned 的项目', '有个挑战以前已经拿过 Owned。现在回去，是想追自己曾经差一点的结果，还是只想重温那个场地？',
         [('再追结果，想看看差的那一点还在不在', 't'), ('重温场地，想在喜欢的地方玩一会儿', 'a')], 'CHALLENGE DISTRICT UNIVERSITY'),
        ('换了镜头后更喜欢哪一局', '主机上换过较高和较低的镜头。现在想起玩的最顺的一晚，会先想到看的角度，还是当时完成的挑战？',
         [('看的角度，挑到顺眼的画面之后愿意多待一会儿', 'a'), ('完成的挑战，记得一项一项进度怎么做下来的', 'f')], 'UI CHALLENGE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SKATE3CON{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'SKATE3_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='仅用玩家主机本体中已解锁或已保存的单机情境。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='skate3console', title='滑板3', game_ids=['skate-3'],
              scope='2010 Xbox 360 与 PS3 原版，及同本体在 Xbox One／Series 的官方向下兼容版本。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['《滑板3》为中文通称，Skate 3 为官方名。知名主机作品特例，无官方 PC 原版。',
                               '只涉及离线生涯、地图、学校、单机挑战、场地编辑器及本地回放。排除模拟器、第三方重编译、在线服务、额外内容与后来的 skate.。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='滑板3 · 主机原版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
