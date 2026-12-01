"""Original questionnaire for the Windows Steam release of 维修物语."""

from question_authoring import SIGNALS


STORE = 'https://store.steampowered.com/app/3812600/ReStory_Chill_Electronic_Repairs/?l=schinese'


def announcement(gid):
    return f'https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/{gid}'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'REST_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中正式版 · 维修物语', STORE,
           'App 3812600 是 Mandragora / tinyBuild 的 2026-08-06 PC 单人正式版；原名 ReStory: Chill Electronics Repairs，官方简中名维修物语。',
           '限定 Windows 本体公开版本；排除同名、试玩、手机移植与未发售的 Commodore 扩展。', 'official_store'),
    source('AKIBA', 'tinyBuild 定档 · 秋叶原小店', 'https://www.youtube.com/watch?v=Z1DZFTSEROI',
           '背景是 2000 年代中期的东京 Akiba；玩家经营小店并给虚拟旧设备定制外观。',
           '只用游戏中的秋叶原及工作室。', 'publisher_press'),
    source('SHOP', 'Steam 官方原版介绍 · 柜台、店内网络与故事', STORE,
           '可接店内和游戏仿网页订单，找虚拟零件、看财务；顾客对话有分支与多结局，有学生表白剧情。',
           '网页为虚拟软件；不涉及现实买卖、访问他人设备、案件与隐私。', 'official_store'),
    source('GEAR', 'Steam 官方原版介绍 · Y2K 日常电子产品', STORE,
           '本体有家用游戏机、掌机、手机、相机、播放器和家电，含获许可的 Atari 产品。',
           '只问游戏物件、任务选择和外观，不给真实电子维修技法。', 'official_store'),
    source('BUTTON', '1.0.011r · 一次收齐零件', announcement('1841579228663460'),
           '虚拟维修台有一键收入背包按钮；调色界面可用；Atari Lynx 是本体游戏内竞赛设备之一。',
           '只问虚拟道具整理和可见界面。'),
    source('SAVE', '1.0.013r · 五个存档与虚拟市场', announcement('1841579228668923'),
           '正式版增加五存档位，更新市场平衡和手柄提示，修复了对话选择器。',
           '新旧存档可以并列选择，不承诺中途有回滚旧剧情的按钮。'),
    source('NOTE', 'Fuzzby 正式更新 · 手记与报告', announcement('1847286114049870'),
           '手记能显示升级及水滴标记、备件店可按装配顺序排序；新邮件在顶、可筛库存。',
           '只问记录和虚拟物件，不说明液体、真实电子设备或实操顺序。'),
    source('MARKET', 'Fuzzby 正式更新 · 跳蚤市场、装饰和转售界面', announcement('1847286114049870'),
           '本体有跳蚤市场、装饰店和备件店；翻新或定制影响虚拟转售价格；设备可有其他颜色。',
           '只用游戏内预算与外观。'),
    source('DEVICE', 'Fuzzby 正式更新 · 本体新增两件设备', announcement('1847286114049870'),
           'Fuzzby 和 Nony PlayMachine 手柄已加入；Robby 机器狗和 Nerdio 表均有可用外观装饰。',
           '问题以前提为本人已获得设备；不采未来联动或 DLC。'),
    source('MEDAL', 'Fuzzby 正式更新 · 竞赛记录与奖杯', announcement('1847286114049870'),
           '竞赛软件给创纪录设备显示奖牌，Akiba Cup 奖杯给店内舒适度；竞赛设备和日常设备可分别选择。',
           '只问游戏记录、奖牌和订单时间，不提竞赛最优解。'),
    source('RADIO', '1.0.035 · 收音机、涂装和动画', announcement('1849192144183697'),
           '店内能换默认或自行设置的音乐；Robby 完成动画与 Fuzzby 声音，Nony 手柄适用喷涂和贴纸界面。',
           '不提供外部音乐或文件路径，问已使用过的游戏设置即可。'),
]


GROUPS = [
    ('柜台来单和仿网页订单', '在同一间秋叶原修理店给明确的先后选择。', [
        ('实店来客或游戏里的网上单', '柜台有位带着掌机的顾客，电脑也到了新订单。你先去哪里？',
         [('去柜台，想听顾客为什么带着它来', 'a'), ('看网上单，想把今天接哪几单先排好', 'y')], 'STORE SHOP GEAR'),
        ('回来的顾客或新设备', '熟客来取已修好的相机，工作台还有第一次见的旧播放器。你先做哪件？',
         [('先交相机，想看看顾客拿到后的反应', 's'), ('先去认播放器，想看看没修过的设备', 'i')], 'SHOP GEAR'),
        ('电脑新邮件与未做完旧单', '店内电脑的邮件顶上多了一封。你会先点新邮件，还是把手里的旧单做完？',
         [('先看邮件，想知道又有什么事找上门', 'i'), ('做完旧单，免得桌上这台一直悬着', 'f')], 'SHOP NOTE'),
    ]),
    ('先把游戏工作台理顺', '以真实点选、收纳和手记为主。', [
        ('一键收纳或留桌面查看', '修完掌机，桌面还有一堆虚拟零件。你会一键全收，还是先把想看的几件留在桌上？',
         [('一键收，现在正好给后面的单子空台面', 'y'), ('留几件，想再看看刚才是哪些东西', 'navigation_information_review')], 'GEAR BUTTON'),
        ('备件页面是否按装配顺序', '打开备件店，能按游戏的装配顺序排序。你会先排好再找，还是直接翻自己认识的部件？',
         [('先排序，想让手上的新单更好看懂', 'y'), ('先翻认识的，想沿熟悉的物件认这台设备', 'p')], 'NOTE'),
        ('认手记里的水滴或先回台面', '手记上一个游戏部件刚多了水滴标记。你会先弄清标记对应哪个零件，还是回工作台接着处理这笔单？',
         [('先找标记，想明白界面把东西记在哪儿', 'navigation_information_review'), ('回工作台，想先把顾客的一单做完', 'f')], 'NOTE BUTTON SHOP'),
    ]),
    ('游戏外观选原样或自己换一套', '围绕已实装的虚拟设备、喷涂与贴纸。', [
        ('Nony 手柄原样或变色', '手上的 Nony 手柄已修完，外观还能改。你会保留它原样，还是试一个自己的配色？',
         [('保留原样，喜欢这台老设备有原来的味道', 'a'), ('试配色，想让这台看起来像我做过的', 'creative_edit_trial')], 'DEVICE RADIO AKIBA'),
        ('在手电筒上留虚拟贴纸', '游戏手电筒现在能贴贴纸。你会保持干净的外壳，还是从现有贴纸里挑一张？',
         [('留干净外壳，想看清这台自己原来的设计', 'a'), ('挑贴纸，想给这件普通东西一点自己的样子', 'creative_edit_trial')], 'DEVICE MARKET RADIO'),
        ('Nerdio 表先看表体或表带', '给 Nerdio 表换样子时，表体和表带都能放贴纸。你会先看哪一处？',
         [('看表体，想让最先看到的那一块有区别', 'creative_edit_trial'), ('看表带，喜欢把细节留在不起眼的地方', 'a')], 'DEVICE RADIO'),
    ]),
    ('跳蚤市场怎么挑下一台', '让用户在本体虚拟配件、转售与柜台计划之间选择。', [
        ('备件店和装饰店两个投入', '店里这段虚拟预算只够做一件事。你先补当前订单的备件，还是添件喜欢的店饰？',
         [('补备件，想让已经接的单子继续做下去', 'f'), ('添店饰，今天更想把这个地方弄得顺眼', 'creative_edit_trial')], 'SHOP MARKET'),
        ('已经能出售或继续改外观', '跳蚤市场收来的设备已经可转售。你会走游戏出售，还是多留一会儿试点外观？',
         [('先售出，想让一整单有个收尾', 'f'), ('再试外观，想看看自己能给它做成什么样', 'creative_edit_trial')], 'MARKET'),
        ('过时颜色或没遇过的款', '跳蚤市场同款里有熟悉的经典色，也有没用过的颜色。你想先挑哪台？',
         [('经典色，看到它会想起最早认识这类设备', 'a'), ('陌生颜色，想看看它在店里的效果', 'i')], 'MARKET AKIBA'),
    ]),
    ('听顾客说完或先看看旧物', '只写已证实的对话与分支，不读取隐私。', [
        ('学生表白故事是否继续问', '来店的学生说起喜欢的人。你会接着问他的打算，还是先把话题放回手边的订单？',
         [('接着问，想听他自己现在最在意什么', 's'), ('聊订单，让他按自己的步调决定要不要再说', 'pace_flexible')], 'SHOP'),
        ('人讲到设备来历时选哪头', '顾客说这台旧机跟着自己很久了。你会先听他讲旧事，还是先把这次想修的东西问清？',
         [('先听旧事，想知道他为什么舍不得换掉', 'a'), ('先问这单要做什么，方便给当前问题收个尾', 'f')], 'AKIBA SHOP'),
        ('用另一个存档换回应', '旧档已经走完一条顾客故事。你会开另一个存档试别的回应，还是继续留在旧店做日常单？',
         [('另开档，想知道同一段对话还能到哪儿', 'i'), ('留旧档，住惯了这家小店还想慢慢玩', 'p')], 'SAVE SHOP'),
    ]),
    ('有一笔设备竞赛要不要拿出来做', '用已确认的 Akiba Cup、竞赛软件、日常设备。', [
        ('竞赛 Atari 或日常同款', '竞赛软件里能选 Atari Lynx，日常又收过一台。你会先开竞赛，还是把手里的日常单做完？',
         [('开竞赛，想和游戏里已有的记录对一对', 't'), ('做日常单，想让这位虚拟顾客先拿到东西', 'f')], 'BUTTON MEDAL SHOP'),
        ('标了奖牌的记录还是另一台', '竞赛软件给上回那台打了奖牌。你会再选它比一次，还是选另一台还没做过的？',
         [('再选同一台，想看看已有记录还能不能变化', 't'), ('换一台，想认一认别的旧设备', 'i')], 'MEDAL'),
        ('看店里奖杯或软件记录', '你已经拿到 Akiba Cup 奖杯。回到店里，你先看奖杯摆出来的样子，还是先看竞赛软件里的记录？',
         [('看摆放，想把这段经历摆进店里', 'game_recording'), ('看记录，想弄清当时是哪台设备做到的', 'management_status_review')], 'MEDAL MARKET'),
    ]),
    ('结束一单后先听还是先看', '用上线的工作室收音机、Fuzzby 和 Robby 作为选项所指。', [
        ('Robby 完成动画和下一笔', 'Robby 修完有一段反应动画。你会先把这段看完，还是去做待办里的下一单？',
         [('看反应，想知道这只机器狗会给我什么回应', 'a'), ('做下一单，今天想多交几件修好的东西', 'f')], 'RADIO DEVICE SHOP'),
        ('用原声或开自己的音乐', '更新后的店里收音机可以换成自己的音乐。今晚想听原声，还是换成自己已经准备好的曲子？',
         [('原声，喜欢这间秋叶原小店本来的声音', 'a'), ('换曲子，想让这一晚的维修有自己的节奏', 'creative_edit_trial')], 'RADIO AKIBA'),
        ('看 Fuzzby 或去手记标记进度', 'Fuzzby 已经在台上了，另一个订单还有手记没看。你先听听它的声音，还是先查订单的记录？',
         [('先看看 Fuzzby，好奇它碰到我会怎么叫', 'i'), ('先查手记，想把上一单办到哪写清楚', 'management_status_review')], 'DEVICE RADIO NOTE SHOP'),
    ]),
    ('关店前给下一次留什么', '实际存在的库存、保存和店内信息。', [
        ('整理库存或继续顾客结尾', '快关游戏了，背包里有刚收的零件，顾客故事也到一个节点。你先整理，还是再聊一段？',
         [('整理背包，下次进来能马上知道自己有哪些', 'y'), ('再聊一段，想记住这个人最后怎么说', 'a')], 'SHOP NOTE BUTTON'),
        ('换店铺音乐或看手记状态', '店铺已经接完今日最后一单。你会给下次调好收音机，还是先看手记里保存了什么升级？',
         [('调音乐，想留住以后开店的气氛', 'creative_edit_trial'), ('看手记，想知道这单最后做了哪些变化', 'management_status_review')], 'RADIO NOTE'),
        ('留旧结局或再开另一档', '第一次结局走完，存档页还有空位。你会立刻开另一条路，还是先留在这个老档接日常订单？',
         [('开新档，想知道别的选择会变出什么结局', 'i'), ('续老档，想在熟悉的小店再待几天', 'p')], 'SAVE SHOP'),
    ]),
    ('哪种老设备一想就记得', '从本人已使用的实际 PC 本体物件回顾。', [
        ('Atari Lynx 或旧音乐播放器', '做过 Atari Lynx，也修过旧播放器。回想秋叶原店里的旧物，你先想起来哪台？',
         [('Atari Lynx，第一次认出老掌机时很有意思', 'i'), ('播放器，印象最深的是它放在台面的样子', 'a')], 'GEAR BUTTON AKIBA'),
        ('第一部相机或后来手柄', '相机和 Nony 手柄都做过。哪样让你有“这就是游戏里自己的店”的感觉？',
         [('相机，第一次收到它时还记得顾客讲什么', 'a'), ('手柄，记得自己挑了特别的样子', 'creative_edit_trial')], 'GEAR DEVICE RADIO SHOP'),
        ('Fuzzby 或 Robby 的完成画面', '你都做过 Fuzzby 和 Robby。最想重看的是 Fuzzby 的反应，还是 Robby 修好的那段动画？',
         [('Fuzzby，没想到这种物件也能有自己的声音', 'i'), ('Robby，做完以后的小反应一直记得住', 'a')], 'DEVICE RADIO'),
    ]),
    ('哪一下最像开了自己一家店', '回顾店内陈列、外观、竞赛奖杯的不同动机。', [
        ('第一次添店饰或第一次给旧物换壳色', '店里摆过自己选的装饰，也给设备改过颜色。哪一次更愿意留一张游戏截图？',
         [('店饰，能看见整间店慢慢变成自己的', 'creative_edit_trial'), ('设备，想留下这一个自己做完的样子', 'game_recording')], 'AKIBA MARKET RADIO'),
        ('Akiba Cup 奖杯或第一笔网页单', '你见过 Akiba Cup 奖杯，也办过第一笔电脑订单。哪个更容易记起自己为什么喜欢这家店？',
         [('奖杯，看到它就知道当时做到了哪一步', 'f'), ('电脑单，第一次发现小店还能接到这些设备', 'i')], 'MEDAL SHOP'),
        ('喜欢原声还是自己选的店内声音', '用过默认收音机，也试过替换成自己的曲子。现在想到这家店，你会先想起哪一晚？',
         [('默认那晚，音乐很像这个街区本来就会有的', 'a'), ('换过歌的晚上，自己可以定这家店的气氛', 'creative_edit_trial')], 'RADIO AKIBA'),
    ]),
    ('记得顾客故事还是记得把单交掉', '回顾可分支叙事、衣钵旧物和交付时刻。', [
        ('游戏学生后来选择和旧物完成', '学生那段故事玩完后，你回头想起来最在意的是他后来做了什么，还是你刚还回去的那件设备？',
         [('他后来怎样，聊天的时候会想这个选择的后续', 'a'), ('交还设备，事情真正办完的时刻更记得住', 'f')], 'SHOP'),
        ('排好的柜台单和网上没见过的物件', '你有一天把柜台单全交了，也有一天在仿网页看到了陌生设备。哪次更能想起当时玩得开心？',
         [('柜台单都交了，做完一屋东西的时候很有感觉', 'f'), ('看到陌生设备，原来这个游戏还做了这种东西', 'i')], 'SHOP GEAR'),
        ('旧档结局或者不同存档试新路', '你既走过初次结局，也另开过档选了不同对话。哪一段更能代表自己的游玩？',
         [('初次结局，那些角色第一次怎么变最有印象', 'a'), ('不同对话，想弄懂当时另一种选法会怎样', 'i')], 'SHOP SAVE'),
    ]),
    ('当时最常打开哪个小界面', '回顾可用的菜单和收纳习惯。', [
        ('手记和画出成品的外观页', '你懂得查游戏手记，也用过外观页。回想后来愿意多花时间慢慢玩的原因，哪个界面更重要？',
         [('手记，一条条看清这台还有哪里没弄明白', 'navigation_information_review'), ('外观页，常常是改到喜欢才舍得交出去', 'creative_edit_trial')], 'NOTE RADIO'),
        ('一键整理或面对台面细看', '你试过一键收起来，也留几件虚拟零件在台面慢慢看。回想平常习惯，比较想用哪个？',
         [('一键收，接着开下一单时很省心', 'pace_flexible'), ('留几件，重新看到它们就记得这台什么样', 'game_recording')], 'BUTTON NOTE'),
        ('竞赛记录与跳蚤市场', '你当时经常打开竞赛软件，也会翻跳蚤市场。哪一页更让你想进店之后再多玩一会儿？',
         [('竞赛记录，想再试一次之前记住的那台', 't'), ('跳蚤市场，期待刷新后能看见不同的旧物', 'i')], 'MEDAL MARKET'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RESTPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'REST_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='只用本人在《维修物语》Windows 正式 PC 本体中操作过的虚拟功能、道具与剧情。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='restorypc', title='维修物语', game_ids=['steam-3812600'],
              scope='Windows Steam 正式本体与已发布补丁，限秋叶原维修小店、虚拟订单、角色对话、外观、收藏和比赛界面。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 原名 ReStory: Chill Electronics Repairs，简中名《维修物语》。采用 3812600 Windows 原版，不含手机、试玩、测试分支或未来 Commodore 扩展。',
                               '工作台和订单都是游戏模拟，只问道具整理、外观、店铺经营和剧情，不写电器维修步骤或任何设备的访问绕过。',
                               '正式补丁核过 Fuzzby/Nony、Robby 完成动画、竞赛奖牌、存档、内部仿网页及收音机。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='维修物语 · Windows 正式本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
