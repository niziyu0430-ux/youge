"""New World: Aeternum, PC experiences from the base and final Nighthaven period."""
from question_authoring import pack, question, source


TRADES = 'NW254_TRADES'
GUIDE = 'NW254_GUIDE'
RETURN = 'NW254_RETURN'
SEASON = 'NW254_NIGHTHAVEN'
ACCESS = 'NW254_ACCESS'
HOUSING = 'NW254_HOUSING'
SOURCES = [
    source(TRADES, 'Amazon Games：New World 角色发展',
           'https://www.newworld.com/en-gb/news/articles/character-progression', 'developer_manual',
           '采矿、伐木、采收和钓鱼为空间不同的技能|矿石可熔炼，纤维可织成布|烹饪、家具和房屋储物各有用途',
           '初期官方说明仅用于跨版本保留的基础玩法，不用旧数值、旧技能总数或固定升级速度。'),
    source(GUIDE, 'Amazon Games：Aeternum 新玩家与回归指南',
           'https://www.newworld.com/en-us/news/articles/tips-from-aeternum-new-and-returning-player-guide',
           'developer_guide', '主线、支线与可选单人推进|设旅店、家园回城、发现传送点|公会和探险队伍查找器|采集、精炼、演奏与交易',
           '题面注明已经开启的节点或当时可用的功能，不用旧冷却、费用和限时活动规则。'),
    source(RETURN, 'Amazon Games：愤怒大地新玩家与回归指南',
           'https://www.newworld.com/en-us/news/articles/rise-of-the-angry-earth-new-and-returning-player-guide?language-picker=true',
           'developer_guide', '材料自行采集或通过交易站交换|采集、烹饪、乐器的成长分开|聊天、公会和组队促进不同体验',
           '不采用暂时性市场价格，不把公会、坐骑或团本当作所有经历的前置。'),
    source(SEASON, 'Amazon Games：Nighthaven 正式更新',
           'https://www.newworld.com/en-gb/game/releases/nighthaven', 'official_patch_notes',
           '最终赛季及新区域|套装件数触发效果|装备套组保存属性|新版影币可以升级合资格装备|护符孔位与终局地下墓穴',
           '终局仅作为有对应体验者的替代情境。题干不采用每周上限、装备数值或活动掉率。'),
    source(ACCESS, 'Amazon Games：New World 运营安排',
           'https://www.newworld.com/en-us/news/articles/the-future-of-new-world-aeternum-what-to-expect',
           'official_service_notice', '已持有 PC 玩家可回忆最后版本|2026 年 1 月下架，计划 2027 年 1 月 31 日关服',
           '这是一份游玩经历问卷；不要求购买、重新安装、当前联机或提供账号。'),
    source(HOUSING, 'Amazon Games：Aeternum 的家园系统',
           'https://www.newworld.com/en-gb/news/articles/making-your-mark-on-aeternum-player-housing',
           'developer_mechanics', '各聚落购买房屋|家具与装饰可以自由布置|放置奖杯获得不同活动加成',
           '房屋声望和价格不采用旧版数值；选项以题中已经能购买或制作的物件为准。'),
]
for record in SOURCES:
    record['checked_at'] = '2026-12-01'


def slot(number, scene, purpose, first, second, third):
    text, labels, signals, reference = first
    alt_text, alt_labels, alt_signals, alt_reference = second
    last_text, last_labels, last_signals, last_reference = third
    alt = (alt_text, alt_labels, alt_signals)
    row = question(number, scene, text, labels, signals, purpose, reference, alt)
    row['variants'][1]['source_ids'] = alt_reference.split()
    last = question(number, scene, last_text, last_labels, last_signals, purpose,
                    last_reference, alt)['variants'][0]
    last.update(key='ALT2', scene=scene+'的第三个场景')
    row['variants'].append(last)
    return row


QUESTIONS = [
    slot(1, '先走主线还是绕路', '看玩家如何决定一次离镇的目的。',
        ('刚出君主崖（Monarch’s Bluffs）。主线在前面，路边的矿也能采。先做哪件？',
         '跟主线标记走，先见下一个任务人物|挖路边的矿，带回镇里熔一点|绕进没去过的路口，看看有什么', 'stated_objective_progress known_gathering_site_action w', GUIDE+' '+TRADES),
        ('下一站路上还没开传送点，背包里也带了一些材料。你先去哪？',
         '先跑到传送点，留好下次来的路|回离得近的镇，把东西放好再走', 'navigation_information_review material_stock_review', GUIDE+' '+TRADES),
        ('手上主线和支线都指向邻近地区。你想怎么开这段路？',
         '按主线直接去目的地，先把这段故事接上|把附近支线一起带上，路上顺便做完|先探地图边缘，看看有没有没见过的地方', 'story_keeper mission_preparation_plan w', GUIDE)),
    slot(2, '回镇先把材料用在哪', '比较自己制作、存材料和用市场换资源。',
        ('回镇时包里都是矿石，熔炉和交易站都开着。你先处理哪边？',
         '把矿熔成锭，往自己要做的配方走|留一部分挂单，腾包也换点金币', 'self_selected_goal_progress management_status_review', TRADES+' '+RETURN),
        ('刚采了几捆纤维。织布台能用，库里也有其他材料没清。进镇先干什么？',
         '先把纤维织成布，看看够不够做装备|先整理仓库，把这一批留给以后做的配方', 'crafting_action_sequence material_stock_review', TRADES),
        ('想做的料理还差一种食材。你知道哪里能采，交易站也可以查。你打算怎么凑？',
         '出镇去采，路上再顺手找别的食材|先从交易站查能不能买齐，今天就在镇里做', 'known_gathering_site_action self_selected_goal_progress', TRADES+' '+RETURN)),
    slot(3, '传送点和回城怎么安排', '看移动路线的目标是开图、少折返还是随路探索。',
        ('到一座新城，可以设这儿的旅店作回城点，旧旅店离常采的地方近。你怎么选？',
         '先设在新城，这两天就从这里跑任务|保留旧旅店，采完材料还能回到熟悉的镇', 'self_selected_goal_progress navigation_information_review', GUIDE),
        ('看见一座没解锁的传送神龛。路能绕过去，但你的支线就在眼前。先去哪？',
         '绕过去解锁神龛，让以后回来省一段|先去交眼前的支线，下次再来开神龛', 'navigation_information_review stated_objective_progress', GUIDE),
        ('要回常去的区域。旅店回城和回自己房子这两项都可用。你怎么定？',
         '选离下一段任务近的地点|先回房子，顺路布置一下再出门', 'mission_preparation_plan cozy_resident', GUIDE)),
    slot(4, '一个晚上只够练一样', '区分经营、看成长和偏爱的闲逛方式。',
        ('这一趟你带了新鱼竿，村外也有一片能伐的树。想先把一项技能往上练。你选哪样？',
         '去水边多钓几次，看看会遇到什么鱼|跑一圈伐木，攒下一批能进木工台的料', 'w material_stock_review', TRADES),
        ('厨房的食材够了，交易技能里乐器也还能继续练。进镇后你先安排哪边？',
         '进厨房做几道以后自己会用的菜|找地方弹一首，练到能跟上那段节拍', 'self_selected_goal_progress practice_seeker', TRADES+' '+GUIDE),
        ('采矿技能刚能处理新的矿石，仓库里还有一大堆旧矿。今天先做什么？',
         '去找新解锁的矿点，看看哪里能采到|先把旧矿精炼完，把已有材料用起来', 'w crafting_action_sequence', TRADES)),
    slot(5, '房子先布置什么', '把房屋的用途拆成视觉、收纳和个人目标。',
        ('刚买到镇里的房子。第一批家具能先补一个方向。你优先放什么？',
         '先添储物家具，给常带回来的材料留位|先把门口布置成我喜欢的样子', 'systems_builder style_director', TRADES+' '+HOUSING),
        ('家具技能能做一个你已经解锁的奖杯，也能做正缺的装饰。先用材料做哪件？',
         '做奖杯，配合自己常做的那类事|做装饰，先把想布置的角落摆出来', 'self_selected_goal_progress style_director', TRADES+' '+HOUSING),
        ('两座城都有你能买的房。一座离常去的任务近，另一座更喜欢待着。你想买哪边？',
         '买任务附近的，把回家当移动路线的一段|买喜欢的城，以后回城就想在这里落脚', 'navigation_information_review cozy_resident', GUIDE+' '+HOUSING)),
    slot(6, '第一次遇到队伍入口', '区分先认识人、独自推进和通过队伍入口做事。',
        ('主线给了单人走法，你也看到了探险的组队入口。那次你先选哪边？',
         '跟单人走法，把眼前故事接上|打开队伍查找器，约一队一起去', 'story_keeper social_spark', GUIDE),
        ('回归那天，你面对的两个入口是公会招募和探险查找器。你先点哪个？',
         '看公会招募，找一群人以后一起玩|用查找器，先找一队完成今天这趟探险', 'social_spark stated_objective_progress', GUIDE+' '+RETURN),
        ('不熟悉一个地区，但地图上能找路，游戏求助频道也有人。你想怎样开始？',
         '自己沿路标走，遇到岔路再探|先在频道问问走过的人，照着他的建议试一段', 'w social_spark', GUIDE+' '+RETURN)),
    slot(7, '装备留下哪一件', '把选择放在最终赛季的真实装备界面或早期可答的背包管理里。',
        ('你已经穿了几件同套装备。新拿到的散件合用，换上却会少一档套装效果。怎么选？',
         '留现有套装，保住已经习惯的效果|换散件，自己试出一套新搭配', 'compare_available_setup build_alchemist', SEASON),
        ('最终赛季能用影币升级两件现有装备。材料只够先升一件。你先给谁？',
         '给每天穿的那件，先把常用配置升好|给一直想试的新搭配，先把缺口补齐', 'stated_objective_progress build_alchemist', SEASON),
        ('背包里有一件看得顺眼但暂时不用的旧装备，仓库也还放得下。你怎么处理？',
         '留一套我以后想试的搭配，再腾其他格|整理出常用的，先把眼前这趟要带的排好', 'build_alchemist material_stock_review', GUIDE+' '+TRADES)),
    slot(8, '出发前给今晚定一件事', '看玩家是冲一个目标、做准备还是随朋友一起玩。',
        ('进新区域前，主要任务还没到那边，但你已经能过去看看。你打算怎么走？',
         '先跟着任务做，知道为什么去再出发|直接去看看城堡和路，回头再接任务', 'story_keeper w', GUIDE+' '+SEASON),
        ('镇里今天还能交任务，仓库里也有一批想处理的材料。只留半小时，先做哪件？',
         '先把镇里的任务交掉，让这一段有个收尾|在工作台把材料变成我下一次要用的成品', 'stated_objective_progress crafting_action_sequence', GUIDE+' '+TRADES),
        ('你本来要出城采集。公会有人要找同伴，还来得及换计划。你想怎么做？',
         '先问他们缺什么，能一起就跟一趟|照原路线出门，把要的材料采完', 'social_spark known_gathering_site_action', RETURN+' '+GUIDE)),
    slot(9, '哪段跑图记得最久', '回顾先看地图标记、欣赏路边还是为了能重访。',
        ('回想跑到君主崖外时，哪一样让你多停了一会？',
         '发现路边那一段和镇里完全不同的景色|记住适合下次回来采东西的小路', 'w known_gathering_site_action', GUIDE+' '+TRADES),
        ('想到第一次开出一串传送点，什么最让你想接着跑？',
         '每开一个点，地图上就多一条好走的路线|还可以从那条线上转去没见过的风景', 'navigation_information_review w', GUIDE),
        ('如果去过永夜港，你最愿意再看哪边？',
         '绕几步去看树林和旧城堡的入口|跟任务重走一段，补人物之间的故事', 'scene_inspection story_keeper', SEASON)),
    slot(10, '为什么还会回工作台', '回顾配方、囤料和用游戏内交易服务各自的乐趣。',
        ('想起第一次自己做出想用的东西。最有意思的是哪段？',
         '把好几类材料从原料一路变成成品|发现我能用新学到的配方继续做别的', 'crafting_action_sequence growth_keeper', TRADES),
        ('回想做完一轮钓鱼和采集后，你更愿意留下哪部分？',
         '留当时钓鱼那一段，在水边多待会儿|留一张材料清单，回去看看这次能做什么', 'cozy_resident material_stock_review', TRADES+' '+RETURN),
        ('以前常往来交易站时，最让你愿意再打开它的是哪件事？',
         '把闲置的东西挂出去，留空间给下一趟|从交易站补最后一份材料，接着做自己的东西', 'management_status_review self_selected_goal_progress', RETURN+' '+TRADES)),
    slot(11, '最想留住的一段镇里生活', '用房屋、队伍和乐器的具体记忆理解游玩偏好。',
        ('想到自己买过的房子，哪个瞬间最值得留？',
         '第一次回来就看见自己摆的家具|陆续找到有用的储物家具，家里终于收得下', 'style_director systems_builder', TRADES+' '+GUIDE),
        ('回想那次身边有人一起弹，或者你在镇里自己练一首。哪种画面最喜欢？',
         '自己越弹越顺，开始跟得上节拍|边弹边等同伴接上，大家正好在同一处', 'practice_seeker social_spark', GUIDE+' '+RETURN),
        ('想起跟公会的人一起出门，哪段让你觉得今天没白上线？',
         '说话和认识人，本来没计划也能玩一会|大家把这次说好要做的事顺利做完', 'social_spark stated_objective_progress', GUIDE+' '+RETURN)),
    slot(12, '再回忆当时会怎样开一趟', '让玩家回顾最想续上的旧目标，同时不要求重新登录游戏。',
        ('回想你在 Aeternum 最常待的那座城，想到它你会先记起什么？',
         '从镇门出去常走的那条采集路线|在交易站到工作台之间跑的那一小圈|回旅店或房子后放松下来的感觉', 'known_gathering_site_action crafting_action_sequence cozy_resident', GUIDE+' '+TRADES+' '+RETURN),
        ('你还记得一条只走到一半的任务。回想那段，你最想留住哪部分？',
         '一路遇到的人，后来他们的事接到了哪|没来得及看的一条岔路，那里也许有个新地方', 'story_keeper w', GUIDE),
        ('如果你搭过最终赛季的装备组，最想重看的是哪部分？',
         '原来的套装和新散件能不能换一种组合|装备组和属性一起保存后，两套常用配置怎么切', 'build_alchemist systems_builder', SEASON)),
]

PACKS = [pack('newworld254', '新世界：永恒', ['steam-1063730'],
              'PC 已游玩经历 · 永恒岛与永夜港', QUESTIONS,
              ['核心情境来自 PC 常规玩法，终局赛季和多人体验提供其他场景供换题。',
               '这是对自己曾玩过的经历作答，运营时间使用 Amazon Games 公告。'])]
