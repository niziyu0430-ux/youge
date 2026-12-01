"""Original Windows SteamVR questions for Job Simulator: The 2050 Archives."""

from question_authoring import SIGNALS


GDC = 'https://media.gdcvault.com/gdc2017/Presentations/Schwartz_Job_Simulator.pdf'
TASKS = 'https://steamcommunity.com/sharedfiles/filedetails/?id=1424715695&l=english'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'JOBSIM_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中商品页 · Windows SteamVR 版',
           'https://store.steampowered.com/app/448280/Job_Simulator/?l=schinese',
           '2016 年 Windows SteamVR 单人正式原版，需要 VR；商品名 Job Simulator，商店列出不支持简体中文。',
           '中文说明与通称只辅助搜索及中文答题，不暗示 PC 版含中文或适用于其它独立头显版本。', 'official_store'),
    source('NAME', 'Owlchemy Labs 中文宣传 · 工作模拟器用语',
           'https://play.google.com/store/apps/details?hl=zh&id=com.owlchemylabs.jobsimulator',
           '开发商中文介绍将 Job Simulator 称为“工作模拟器”。',
           '只取开发商自用中文称呼，不采用该商店的兼容性、功能或版本推断。', 'official_product'),
    source('MUSEUM', 'Owlchemy Labs 官方 · 2050 年、博物馆与四种岗位',
           'https://jobsimulatorgame.com/',
           '2050 年机器人重现人类的工作，四岗位是办公室、厨房、便利店和修车铺。',
           '以 Windows SteamVR 原版正式岗位为准。'),
    source('DESK', '开发团队 GDC 正式版画面 · SRS Business 办公桌', GDC+'#page=64',
           '桌上有咖啡杯、甜甜圈、仙人掌、牛顿摆和电脑，电脑画面有 EMAIL、PHOTOS、WORDS、PAINT；开场有咖啡和甜甜圈。',
           '只取正式版道具和游戏电脑软件画面，不写系统账号或真实操作。'),
    source('OFFICE', 'SteamVR 实机任务表 · 办公室', TASKS,
           '办公关有咖啡、唤醒电脑、照片、Powerdot 演示和饮水机等任务。',
           '只问虚构办公室，避免将任务当现实工作要求。', 'firsthand'),
    source('CHEF', 'SteamVR 实机任务表 · 美食大厨', TASKS,
           '厨房关有早餐、果昔、英式下午茶、汤、三明治、披萨、生日会和厨艺节目等具体任务。',
           '仅使用该游戏界面中的食品道具，不用现实配方或温度。', 'firsthand'),
    source('KITCHEN', 'Owlchemy 的厨房试玩和 GDC 场景',
           'https://www.youtube.com/watch?v=dO429iymBdo',
           '能看到可交互的食品道具、接单台、机器人食客、传菜处与橱柜；厨房是可实验的虚拟空间。',
           '用已出现的场景和游戏反馈，不用看似真实的处理程序。'),
    source('MART', 'Owlchemy Labs GDC 正式关卡 · Slush-E Mart', GDC,
           '便利店有 Slush-E 招牌、商品货架、入口、冷柜和收银台；Human Instruction Board 有任务画面。',
           '不采用演示里的抢劫或任何现实不当行为。'),
    source('CLERK', 'SteamVR 实机任务表 · 便利店', TASKS,
           '店员任务包括开门营业、糖分任务、游戏货架整理、商品交付与清洁机器人。',
           '只问任务、虚拟道具和商店布景，无乐透、真实收费或购买指引。', 'firsthand'),
    source('GARAGE', 'Owlchemy Labs GDC 正式场景与修车铺展示', GDC,
           '修车铺画面有收据打印器、DECOR、LICENSE、GIFTS、TIRES 与待接待的机器人；外观道具和工单分开。',
           '只采用装饰、虚拟车牌、环境和游戏界面，不触及机械操作。'),
    source('AUTOS', 'SteamVR 实机任务表 · 修车铺', TASKS,
           '工单有 Car Show Showoff、Flower Power、Bots on Parade、Just Married 等特定主题。',
           '只问本体任务主题、装饰和游戏物件。', 'firsthand'),
    source('NIGHT', 'Steam 官方无限加班更新 · 每个岗位的夜班',
           'https://store.steampowered.com/news/posts/?appgroupname=Job+Simulator&appids=448280&enddate=1669140686&feed=steam_community_announcements',
           '完成某岗位全部任务后可在博物馆打开该岗位的无限加班；TempBot 接替，任务随机、有升职和装饰。',
           '题面提到夜班时视为该岗位已经完成并能开启夜班。'),
]


GROUPS = [
    ('去办公室先动哪样东西', '用办公桌物件和具体屏幕作选择。', [
        ('甜甜圈与咖啡开工', 'JobBot 刚让你开始做办公室任务。桌上有甜甜圈也有杯子，你先拿什么？',
         [('甜甜圈，想先看看机器人眼里的开工仪式', 'a'), ('杯子，游戏已经给了提示，先做任务', 'f')], 'DESK OFFICE'),
        ('SRS 电脑上先开照片或邮件', 'SRS 电脑刚打开。你会先点 PHOTOS，还是去 EMAIL 看办公室在发什么？',
         [('开照片，想看看电脑里藏了哪些怪图', 'i'), ('开邮件，想先弄清办公室这会儿在忙啥', 'navigation_information_review')], 'DESK OFFICE'),
        ('抬头看任务或摆一摆办公桌', '桌上的仙人掌和牛顿摆都碰得到。下一项指示刚出来，你先看看桌面小东西，还是先读任务？',
         [('先摆桌面，想知道这些熟悉物件在 VR 里会怎样', 'creative_edit_trial'), ('先读任务，想知道这轮要接着做什么', 'f')], 'DESK OFFICE'),
    ]),
    ('办公小任务要怎么过', '在明确的办公室事件中问照做、探索和重温。', [
        ('Powerdot 先看模板还是动手', '轮到 Powerdot 演示。你会先读机器人给的提示，还是先摆一页看看成品？',
         [('读提示，想知道这份演示需要什么', 'navigation_information_review'), ('试摆一页，想看看怪公司会给我做出什么', 'creative_edit_trial')], 'OFFICE DESK'),
        ('饮水机段落或回照片任务', '饮水机那段快结束了。你更想接下一项，还是回以前的照片任务再看几张？',
         [('接下一项，想趁着这一轮顺手做下去', 'f'), ('回照片，刚才几张怪图还有意思', 'i')], 'OFFICE'),
        ('通关办公室选 TempBot 或白班', '办公室白班已经过完，博物馆的夜班开关能用。是去见 TempBot，还是先重玩喜欢的白班任务？',
         [('见 TempBot，想看看随机派来的任务', 'i'), ('重玩白班，想再做一遍记得的段落', 'p')], 'NIGHT OFFICE MUSEUM'),
    ]),
    ('厨房接到一张新单', '用虚构菜单和物件问完成方式。', [
        ('三明治先交单或多搭一层', '机器人点了三明治，眼前这份已经能交。你会送上去，还是再搭一层自己喜欢的游戏配料？',
         [('送上去，想先把这位客人的单做完', 'f'), ('多搭一层，想看看它能叠成什么样', 'creative_edit_trial')], 'CHEF KITCHEN'),
        ('披萨想先拿熟悉配料或试怪搭配', '披萨那一关，台上几种游戏配料都能试。第一份你想做熟悉的搭配，还是随手挑个没试过的？',
         [('熟悉的，想先看客人对普通披萨怎么反应', 'p'), ('没试过的，想看看乱搭会做出什么', 'creative_edit_trial')], 'CHEF KITCHEN'),
        ('果昔观察机器人或进下一项', '果昔已经递给那位机器人。你会多等一下看看它怎么反应，还是接着去做后面的任务？',
         [('先看反应，客人反应有时候比做菜好玩', 'a'), ('接下一项，想知道厨房还会给什么单', 'f')], 'CHEF KITCHEN'),
    ]),
    ('做完厨房一段去哪里', '不同的真实厨房任务和模式各有吸引力。', [
        ('从正式食谱回去自由试玩', '做完下午茶，汤的任务也快到了。你会接着走，还是回三明治任务试一份没搭过的？',
         [('做汤，想看看接下来厨台变出什么', 'i'), ('再搭一次三明治，忽然有个搭法想试', 'creative_edit_trial')], 'CHEF KITCHEN'),
        ('回生日会或节目关', '生日会和厨艺节目都玩过。手上只够重开一项，你会回去看生日机器人，还是回厨艺节目？',
         [('生日会，想看看记得的客人笑话', 'a'), ('节目，想把那一单换个做法', 'creative_edit_trial')], 'CHEF'),
        ('完成白班转随机厨房', '厨房白班做完了。回博物馆后，你会开厨师夜班试随机订单，还是找回最喜欢的白班单？',
         [('开夜班，想看第一张是什么', 'i'), ('找白班单，想给同一张单做个自己的版本', 'creative_edit_trial')], 'CHEF NIGHT'),
    ]),
    ('便利店的收银台先忙哪一块', '店内具体任务板和道具，给安排优先级的真实取舍。', [
        ('店员开门后先看牌子或读任务', 'Slush-E Mart 刚开门。你会先看糖饮和冷柜都放在哪儿，还是先读柜台的任务板？',
         [('先认货架，下一位来点单时容易知道东西在哪', 'y'), ('先读任务板，想先把眼前这项做了', 'navigation_information_review')], 'MART CLERK'),
        ('高糖订单先拿熟悉道具或看新东西', '糖分那一单来了，柜台附近零食很多。你倾向先选自己看得懂的，还是先看看没见过的包装？',
         [('熟悉的，想照着界面先完成这一单', 'f'), ('看看新包装，想知道这家店还藏了什么笑话', 'i')], 'MART CLERK'),
        ('看到机器人的清洁任务', '任务板轮到清洁机器人。你会先看它出场，还是先从板上把接下来要做的读清楚？',
         [('看它，想知道这个小机器人在店里会做什么', 'i'), ('看板，先弄懂它在这一关要我帮什么', 'navigation_information_review')], 'MART CLERK'),
    ]),
    ('回 Slush-E Mart 先挑一段', '用游戏内的货架、交单和夜班作取舍。', [
        ('重放整理货架或商品交付', '柜台的整理任务和商品交付都做过。只回去玩一项，你会摆货架，还是接商品交付？',
         [('摆货架，想把柜台附近按自己习惯放好', 'y'), ('交付，喜欢看到游戏客人接过东西', 'a')], 'MART CLERK'),
        ('店员夜班看新客人或继续白班', '便利店夜班开了。你从展馆出发时，是去看看 TempBot 找来的第一位客人，还是重看白班开店？',
         [('去夜班，好奇随机来的客人会要什么', 'i'), ('回开店，想先玩想到就熟悉的柜台', 'p')], 'MART CLERK NIGHT'),
        ('用墙上的指示或先试台边的小物件', '零售任务板刚亮起来，旁边还放着可以碰的小物件。你会先试一个，还是接当前的柜台工作？',
         [('先试一个，想看看小机关会有什么动静', 'creative_edit_trial'), ('先接任务，把这位客人要的东西弄明白', 'f')], 'MART CLERK'),
    ]),
    ('修车铺先看哪一格展示', '只使用游戏车牌、外观和道具栏。', [
        ('车展主题先看装饰或车牌', 'Car Show Showoff 的车来了。你会先翻装饰那页，还是先看看能摆什么车牌？',
         [('翻装饰，想先确定这台车看起来什么风格', 'creative_edit_trial'), ('看车牌，想先找能让这位客人认出车的细节', 'a')], 'GARAGE AUTOS'),
        ('结婚工单的装饰和礼物', '工单写着 Just Married。你想先翻礼物格，还是先看车身附近能摆什么装饰？',
         [('看礼物，想给来取车的机器人留点东西', 'a'), ('看装饰，想让它一眼看起来像婚礼车', 'creative_edit_trial')], 'GARAGE AUTOS'),
        ('看提示或看收据', '修车铺一单刚结完，旁边有收据打印器，下一张工单也出了。你先看哪个？',
         [('看收据，想看看机器人怎么把这一单算完', 'management_status_review'), ('看下一单，想知道新的机器人把什么车带来了', 'i')], 'GARAGE AUTOS'),
    ]),
    ('修车铺的任务来时先做哪一件', '观察主题、复玩和博物馆夜班，不问机械细节。', [
        ('Flower Power 或后面的游行', '修车铺的 Flower Power 已经过了，后面的机器人游行也开过。现在只重玩一单，你挑哪张？',
         [('Flower Power，想试另一套装饰', 'creative_edit_trial'), ('机器人游行，想看看成车跟场面放一起', 'a')], 'GARAGE AUTOS'),
        ('先选已有外观或查看工单主题', '新车到了，你已想好一个配色和摆件。是先摆出来看看，还是先去读这一单的主题？',
         [('先试摆，想看看脑子里的搭配放上车怎样', 'creative_edit_trial'), ('先读主题，想知道这位客人喜欢什么', 'navigation_information_review')], 'GARAGE AUTOS'),
        ('修车铺完成白班进哪一个版本', '修车铺夜班已经打开。今晚回到博物馆，你会接 TempBot 的随机工单，还是找以前的车展车？',
         [('接随机工单，想看看这回舞台上进来什么', 'i'), ('找车展，那个装饰主题还想再试一次', 't')], 'NIGHT GARAGE AUTOS'),
    ]),
    ('办公室最想重温哪一段', '回顾已玩过的入职、软件与日常事件。', [
        ('咖啡甜甜圈或奇怪电脑界面', '回想办公室，你记得更清楚的是开工那杯咖啡，还是发现 SRS 电脑里能翻照片？',
         [('咖啡，一来就知道这些机器人怎么理解上班', 'a'), ('电脑，里面居然还有不在任务上的小东西', 'i')], 'DESK OFFICE'),
        ('演示和饮水机', 'Powerdot 演示和饮水机的小场面都见过。哪一段你更想再玩一次？',
         [('演示，想做一份和上次完全不同的', 'creative_edit_trial'), ('饮水机，想再听一次同事在那里聊什么', 'a')], 'OFFICE'),
        ('白班 JobBot 与夜班 TempBot', '你在办公室听过 JobBot 的介绍，也跟 TempBot 上过夜班。哪一位更容易让你想起这间办公室？',
         [('JobBot，第一班很多东西是跟着它认的', 'navigation_information_review'), ('TempBot，随机的新任务常让我笑出来', 'a')], 'MUSEUM NIGHT OFFICE'),
    ]),
    ('厨房里哪种作品更记得住', '从已做过的虚拟餐品和演出场景回顾。', [
        ('第一次三明治或生日会', '厨师关玩过三明治和生日机器人。你回想起来，是三明治堆出来的样子，还是那场生日会的气氛？',
         [('三明治，乱搭之后居然是那个样子', 'creative_edit_trial'), ('生日会，机器人把过生日演得很好笑', 'a')], 'KITCHEN CHEF'),
        ('完成早饭或试怪汤', '做过普通早餐，也试过乱搭的那锅游戏汤。哪一份完成后你更想多看一眼？',
         [('早餐，任务做完的桌面看着顺眼', 'f'), ('那锅汤，想看看临时想到的组合长什么样', 'creative_edit_trial')], 'KITCHEN CHEF'),
        ('夜班单或厨艺节目', '上过厨房夜班，也做过白班的厨艺节目。再想起做厨师的感觉，哪一段最有代表性？',
         [('夜班，订单没法提前猜，我总想看下一张', 'i'), ('节目，机器人把我做菜那几分钟变成表演了', 'a')], 'CHEF NIGHT'),
    ]),
    ('便利店哪里最像这家虚构店', '回顾实际店员任务和便利店招牌。', [
        ('大包装货架和任务板', '回想 Slush-E Mart，你更先想起那排带怪名字的货品，还是柜台上挂着的任务板？',
         [('货品，包装一眼看上去是熟东西又有点怪', 'a'), ('任务板，很快就能想起来那几单怎么接的', 'navigation_information_review')], 'MART CLERK'),
        ('整理完货架或清洁机器人登场', '货架整理完的那一刻和清洁机器人出场那一刻，你先记住的是哪一个？',
         [('货架，总算把台面看起来放顺了', 'y'), ('清洁机器人，柜台突然有段新场面', 'i')], 'MART CLERK'),
        ('正常白班或便利店夜班', '便利店两班都上过。你记住的是白班完整过完的那轮，还是夜班随机接的那些小任务？',
         [('完整白班，做过哪些客人单心里有数', 'f'), ('夜班小任务，每次出现的时候都能出乎预料', 'i')], 'NIGHT CLERK'),
    ]),
    ('修车铺最想留下哪张工单', '通过主题和虚拟物件回顾游戏体验。', [
        ('车展或婚车', '车展和婚车主题都遇到过。你更想重新看一眼当时摆出来的车展车，还是那辆婚车？',
         [('车展车，记得自己给那辆车试过什么风格', 'creative_edit_trial'), ('婚车，在场景里看起来就像一个小故事', 'a')], 'GARAGE AUTOS'),
        ('修车铺看物件或看完成收据', '用过修车铺的装饰栏，也看过打印收据。下次重玩，哪件东西更容易让你认出是这里？',
         [('装饰栏，东西的样子比任务数字更让我记得住', 'a'), ('收据，完成一次就能看见游戏结了哪一单', 'management_status_review')], 'GARAGE AUTOS'),
        ('第一次机器人到店或 TempBot 派工', '回看修车铺白班和夜班，你更记得第一位机器人开到门口，还是 TempBot 随机给你派单？',
         [('第一位客人，那时才发现这里是什么样的店', 'a'), ('随机派单，到下一张之前我总想等一下', 'i')], 'GARAGE AUTOS NIGHT'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'JOBSIMPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'JOBSIM_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='限亲身体验过的 Windows SteamVR 工作模拟器岗位和已解锁的游戏夜班。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='jobsimulatorpc', title='Job Simulator（工作模拟器）', game_ids=['steam-448280'],
              scope='Windows SteamVR 正式单人本体，覆盖博物馆四岗位、实际任务和已解锁的无限加班。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 正式名为 Job Simulator；《工作模拟器》见开发商另平台中文商品介绍，可作中文搜索名。',
                               'PC SteamVR 商店未列简中支持，中文题干中的岗位和任务中文只作易读说明。',
                               '以虚构岗位、软件物件和道具为主，无现实餐饮作业、车间维修、商品销售规程。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='Job Simulator · SteamVR 原版', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
