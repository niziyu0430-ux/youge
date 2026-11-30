"""PlateUp!, core PC restaurant runs and franchises."""
from question_authoring import pack, question, source


STORE = 'PLATE257_STORE'
DAY = 'PLATE257_DAY'
RESEARCH = 'PLATE257_RESEARCH'
SHOP = 'PLATE257_SHOP'
AUTO = 'PLATE257_AUTO'
HQ = 'PLATE257_HQ'
SOURCES = [
    source(STORE, 'Yogscast Games：PlateUp! 的 Steam 商店介绍',
           'https://store.steampowered.com/app/1599600/PlateUp/?l=schinese', 'official_store',
           '单人及多人同玩|餐厅布局、菜品和顾客服务|升级器具和后续特许经营'),
    source(DAY, 'PlateUp! 游戏资料站：每日营业', 'https://wiki.plateupgame.com/gameplay/DailyOperations',
           'gameplay_documentation', '准备期重新摆放并买设备|练习模式招待猫|预订台让下一组提前|长期卡、装饰、加时与特许经营',
           '常规餐厅生涯。避免固定到客时间、价格和精确条件，题中已出现的卡和设备可选。'),
    source(RESEARCH, 'PlateUp! 游戏资料站：研究', 'https://wiki.plateupgame.com/gameplay/Research',
           'gameplay_documentation', '蓝图入柜|营业时研究、复制与折扣|可保存升级过的蓝图至次日|同一房间限制'),
    source(SHOP, 'PlateUp! 游戏资料站：蓝图商店', 'https://wiki.plateupgame.com/gameplay/Blueprints',
           'gameplay_documentation', '准备期可购买、保存或刷新蓝图|地上蓝图会收走|蓝图台锁定可供次日购买的蓝图'),
    source(AUTO, 'PlateUp! 游戏资料站：店内自动化', 'https://wiki.plateupgame.com/Automation',
           'gameplay_documentation', '传送带、抓取器与智能抓取器|食物或脏盘搬运|可以在练习局测试抓取与摆位'),
    source(HQ, 'PlateUp! 游戏资料站：总部与特许经营', 'https://wiki.plateupgame.com/en/gameplay/Headquarters',
           'gameplay_documentation', '总部选菜单、平面图和既有特许经营|可查看已继承的卡、开新店或分解换经验|总部厨房可练所选菜式'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'


def slot(number, description, purpose, first, second, third):
    text, labels, signals, reference = first
    alt_text, alt_labels, alt_signals, alt_source = second
    last_text, last_labels, last_signals, last_source = third
    alt = (alt_text, alt_labels, alt_signals)
    entry = question(number, description, text, labels, signals, purpose, reference, alt)
    entry['variants'][1]['source_ids'] = alt_source.split()
    last = question(number, description, last_text, last_labels, last_signals, purpose,
                    last_source, alt)['variants'][0]
    last.update(key='ALT2', scene=description+'的第三个场景')
    entry['variants'].append(last)
    return entry


QUESTIONS = [
    slot(1, '开门前先移什么', '比较动线、回收和上菜位置，不预设唯一最佳布局。',
        ('准备期还没结束。水槽离脏盘远，炉子又离上菜口远。你先挪哪边？',
         '把水槽挪近回收的地方|先把炉子和出餐台摆到一块', 'systems_builder crafting_action_sequence', STORE+' '+DAY),
        ('今天加了一张餐桌，门口就剩一条路了。你打算怎么摆？',
         '换个方向摆餐桌，把门口让开|留桌的位置，挪走旁边挡路的设备', 'route_variant construction_action_plan', STORE+' '+DAY),
        ('披萨店马上开门。备料台和出餐口之间有一个空格。先把它留给谁？',
         '给备料台一个位置，做下一份时手边能放东西|留在出餐口，专门放要端走的盘子', 'crafting_action_sequence production_state_review', STORE+' '+DAY)),
    slot(2, '营业中只来得及做一件', '比较游戏里顾客等待、回收盘子和下一单准备。',
        ('一桌菜做完了，另一桌留下的脏盘也占着位。你这一步先干什么？',
         '把现成的菜端给正在等的人|收掉脏盘，空出一桌给下一批人', 'stated_objective_progress production_state_review', STORE+' '+DAY),
        ('两张单子都接了。桌上的菜对一边，另一边还没开始做。你先管哪张？',
         '先送已经做好的这张|先把另一单放上机器，再回头送菜', 'stated_objective_progress work_task_preparation_plan', STORE+' '+DAY),
        ('可用的盘子快没了，灶台上也有刚出锅的菜。你先接哪边？',
         '先洗一摞盘子，让后面还能接单|把手边最后一个空盘拿来出这份菜', 'systems_builder stated_objective_progress', STORE+' '+DAY)),
    slot(3, '预订台提前叫不叫', '用游戏内到客节奏检验提前推进与保留操作空间。',
        ('第一桌刚走，第二组还没来。预订台能让下一组提前。现在要按吗？',
         '叫他们早点来，趁现在手上空|多留一点时间，把桌面和盘子收完', 'optional_objective work_task_preparation_plan', DAY),
        ('已经有一组在吃，门口暂时没人等。你在预订台旁边。下一步做什么？',
         '先叫来下一组，接得上就接|先预备菜，等他们按原来的节奏进来', 'try_available_setup work_task_preparation_plan', DAY+' '+STORE),
        ('打到加时，菜和盘子都有一份备用，但今天刚换了摆法。你想怎么开头？',
         '保留正常来客节奏，先跑顺这套摆法|先叫一组进门，从第一单开始试这套', 'pace_flexible try_available_setup', DAY)),
    slot(4, '买现成的还是留蓝图', '让购买、保存和刷新各有成立的营业目标。',
        ('准备期拿到传送带蓝图。今天买得起，旁边也有空柜和研究台。你想怎么用？',
         '直接买传送带，今天就让厨房少走几步|把蓝图放柜里，营业时研究下一版', 'stated_objective_progress self_selected_goal_progress', SHOP+' '+RESEARCH+' '+AUTO),
        ('地上的蓝图没你等的设备。一张蓝图还算有用，也能花金币刷新。你选哪边？',
         '把还能用的收进柜，先留一个后手|刷新一轮，看看能不能遇到自己缺的', 'material_stock_review optional_objective', SHOP),
        ('柜里只有一个空格。你拿着水槽蓝图，地上还有想留的桌子图。先收哪张？',
         '收水槽，想把洗盘这块先做顺|收桌子，给客人进来后多留一个位子', 'systems_builder compare_available_setup', SHOP+' '+DAY)),
    slot(5, '营业时先做哪张图', '区分少花成本、复制现有方案和升级设备。',
        ('柜里是一张抓取器蓝图，旁边的复制台和折扣台都能用。只抽得出一次操作。先做哪个？',
         '用复制台，明天有两份可用|用折扣台，先让第一台买得起', 'systems_builder management_status_review', RESEARCH+' '+AUTO),
        ('昨天留在柜里的蓝图已经升级。今天可以拿出来买，也可以接着研究。你怎么用？',
         '现在就买进来，先解决今天卡住的事|留在柜里再升一次，看能不能做到想要的设备', 'stated_objective_progress growth_keeper', RESEARCH+' '+DAY),
        ('营业中蓝图台滚到了你会用的设备，但还没到最想要的那件。现在选吗？',
         '先锁住它，明天至少有一件能买|再等下一项，想赌一张正好缺的图', 'stated_objective_progress optional_objective', SHOP)),
    slot(6, '用练习模式先试什么', '让练习验证器具、走位或菜单，而非重复同一句。',
        ('今天刚改了整个出餐口。你可以先开练习局招待猫。最先想试哪件？',
         '试从厨房把一份菜送到最远的桌|试收完脏盘、洗干净，再把盘子摆回去', 'route_variant crafting_action_sequence', DAY),
        ('你换上一个智能抓取器。练习局还没开。今天第一步想做什么？',
         '先进练习，确认它只抓我想拿的东西|先把其他餐台摆妥，再开店看这条线能不能一起跑', 'try_available_setup construction_action_plan', DAY+' '+AUTO),
        ('总部已经选好以前没开过的主菜，旁边就是练菜的厨房。现在你去哪？',
         '先进厨房做一份，看到猫吃完再开局|先去选店面，正式开店时边做边熟悉', 'practice_seeker w', HQ+' '+DAY)),
    slot(7, '自动化第一段接哪里', '比较备料、回盘和分工，选项基于现成设备。',
        ('第一台抓取器到手。后厨和水槽边都预留了一格。你先接哪里？',
         '接备料区，让常用的东西自己往工作台送|接收盘台，让脏盘先往清洗区走', 'crafting_action_sequence systems_builder', AUTO),
        ('新抓取器只能先送一种东西。出餐口和回收口都想用。你先给它哪项？',
         '设成拿需要反复补的食材|设成拿常堆在回收口的脏盘', 'work_task_preparation_plan production_state_review', AUTO),
        ('两段传送已经接一半。开店前还剩一会。你会怎么验？',
         '只试已经接好的这一小段，看看它能不能稳跑|把两段尽量接起来，用练习模式看整条线', 'try_action_variant systems_builder', AUTO+' '+DAY)),
    slot(8, '新卡改变店的做法', '把选卡当成菜单和服务约束的取舍。',
        ('收店后两张卡都可选。一张会加一道菜，另一张会改变客人进店的节奏。你挑哪张？',
         '加新菜，想给厨房再添一条出餐线|不改菜单，靠重新摆桌来适应客人', 'build_alchemist systems_builder', DAY),
        ('今天选到了新主菜的卡，也能选一张只改服务的卡。你还打算保留正在用的设备。选哪个？',
         '试新菜，看看原来的设备能接上多少|保留菜式，只处理服务规则的变化', 'try_action_variant compare_available_setup', DAY+' '+STORE),
        ('到装饰日了。你可用的两种装饰都摆得下。想先添哪种？',
         '挑一件能接上现在主题进度的|挑自己一眼就喜欢、最想放在门口的', 'quest_progress_review style_director', DAY+' '+STORE)),
    slot(9, '哪段分工最让你继续玩', '包含可换成单人经验的实际操作和合作经历。',
        ('和朋友一起开店时，哪一段让你觉得配合最顺？',
         '一个人递菜、另一个人接盘，厨房能一直转|两个人临场换到对方的位置，及时把卡住的一单接完', 'systems_builder social_spark', STORE+' '+DAY),
        ('单人店里，一次开门从备料到打烊都顺利。你最记得哪一段？',
         '重新摆过的台面终于用起来不绕路|一桌又一桌都接住了，最后打烊结算', 'systems_builder stated_objective_progress', STORE+' '+DAY),
        ('练习局里终于让猫吃完了新菜。最好玩的地方是哪儿？',
         '我原来手忙脚乱的做法终于练熟了|新摆法接上那一刻，送餐不用一直走回头路', 'practice_seeker systems_builder', DAY+' '+HQ)),
    slot(10, '打到加时还想改什么', '记录玩家对持续挑战、修设备和保留成品的不同偏好。',
        ('店打进加时。想到下一天，你还想把时间留在哪个地方？',
         '给自动化再多接一小段，看看这家店能变成什么样|尽量沿用目前布局，试还能撑到第几天', 'build_alchemist rank_worker', DAY+' '+AUTO),
        ('那张订单卡让店里突然忙起来。回想那一轮，你想重做的是哪一块？',
         '重摆备料台，把多出的菜做顺|换更适合来客节奏的桌位安排', 'crafting_action_sequence systems_builder', DAY+' '+STORE),
        ('快失手的一天你最后撑过去了。最痛快的是哪个瞬间？',
         '自己连着把几个单接完，店里从乱到顺|发现新设备能接走原来我得捧着跑的东西', 'feedback_engine systems_builder', DAY+' '+AUTO)),
    slot(11, '要不要留下这次特许经营', '回顾继承规则或转为经验时保留的体验。',
        ('这家店撑过第 15 天，结算时可以存为特许经营。你更愿意怎么处理？',
         '留下店名和那几张卡，以后换个店面继续开|把卡换成经验，下一家重新开始', 'story_keeper growth_keeper', DAY+' '+HQ),
        ('总部里能打开过去的特许经营。你下次最想留意什么？',
         '先看带的是哪几张卡，再想新布局|直接开出来，看看旧菜单到了另一张图怎么做', 'quest_progress_review w', HQ),
        ('一家店以特许经营重新出发。你记得第二次什么变化最有意思？',
         '以前选的卡一开门就生效了|同样的菜，换个店面后动线全不一样', 'systems_builder try_action_variant', HQ+' '+DAY)),
    slot(12, '下一家店会怎么选', '回顾曾玩过的角色、菜单或地图时的复玩意图。',
        ('回到总部，想再做一轮。你会先从哪项开始改？',
         '换个主菜，去练习厨房看看做起来怎样|主菜照旧，换个店面，换一条走法', 'try_action_variant w', HQ+' '+STORE),
        ('回想上次店倒了的那一轮。要是原样再开，最想换哪个决定？',
         '早点用研究台，把缺的设备留出来|先练怎么从上菜到收盘，减少打结', 'work_task_preparation_plan practice_seeker', DAY+' '+RESEARCH),
        ('下一局选什么店时，哪种旧经历最会影响你？',
         '曾经有一张图特别适合摆我喜欢的厨房|有一道菜我还没练顺，想回去再开一轮', 'style_director practice_seeker', HQ+' '+DAY)),
]

PACKS = [pack('plateup257', '速速上菜！', ['steam-1599600'],
              'PC 常规餐厅 · 可按单人或合作经历作答', QUESTIONS,
              ['题面从准备、营业、研究、练习、自动化到总部，均按常规餐厅活动。',
               '合作或后期情境均有不依赖该经历的替代题。'])]
