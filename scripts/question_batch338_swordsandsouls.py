"""Original PC questionnaire for Swords & Souls: Neverseen."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/679900/Swords__Souls_Neverseen/?l=schinese'
PRESS = 'https://presskits.armorgames.com/game/Sword-And-Souls---Neverseen/'
SOULPEDIA = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2525862628'
GUIDE = 'https://steamcommunity.com/sharedfiles/filedetails/?id=1819614370'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/679900'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'NEVERSEEN_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 正式独立 PC 本体', STEAM,
           'SoulGame Studio 的单人正式版，Steam 于 2019-07-22 发售，支持简体中文界面及字幕。简体中文评测已超过 50。',
           '本题库仅用 Steam 上独立的 Neverseen；不同于最早网页游戏和 Legacy Collection。', 'official_store'),
    source('CN', '中文实机 · 剑与魂：未见', 'https://www.bilibili.com/video/BV1rt411A72A/',
           '中文实机使用“剑与魂：未见”，并以 Swords & Souls: Neverseen 作英文身份对照。',
           '中文名为玩家通称，正式 Steam 标题保留英文。', 'firsthand'),
    source('HAVEN', 'Armor Games Studios · Haven 镇和岛屿', PRESS,
           '开发商新闻资料说明主角漂流到 Neverseen；Haven 有钓鱼、房屋、训练场、宠物、同伴和博物馆。',
           '按玩家已经走到的章节；游戏设施不承载现实建筑或训练方法。', 'publisher_press'),
    source('TRAIN', 'Steam PC 实录 · 五类训练小关', 'https://www.youtube.com/watch?v=AR2ixPEPS3Y',
           '正式 PC 录像展示训练技能提升属性；游戏内的五类是近战、远程、灵术、防御、敏捷。',
           '这些是屏幕上的训练小游戏，题面不用现实器材或操作。', 'firsthand'),
    source('MEDAL', 'PC 玩家实录资料 · 训练等级和奖牌', SOULPEDIA,
           '章节 2 记录五类训练、Combo、Star Combo、任务奖牌，等级含木、银、金和 Soul Master。',
           '题面使用结算目标和取舍，不用具体连段门槛或写唯一最佳策略。', 'firsthand'),
    source('BUILD', 'PC 调查实录 · 房屋、铁匠和训练营', SOULPEDIA,
           '章节 1.2 至 1.5 记录用岛内资源升级训练营、住宅和铁匠处的装备；家和训练营的升级影响成长。',
           '只问游戏支出优先级，所有金额和现实付款均在范围外。', 'firsthand'),
    source('TAVERN', 'PC 游戏对白与同伴 · Ritz、Jinn、Kaath', SOULPEDIA,
           '章节 5.2 抄录酒馆信息与雇用对白；Ritz、Jinn、Kaath 随同行更新关系和对白。',
           '选项仅适用于本人存档已见的人，不假定人物一开始全可雇。', 'firsthand'),
    source('PET', 'PC 成就实录 · 市场的笛子及宠物', GUIDE,
           '市场可取得游戏笛子；冒险能驯服小鼹鼠、Moskito 等，回镇查看并选择宠物；乐谱收在资料里。',
           '游戏角色和小宠物，不提供现实控制动物的方法；不列实际过关音符序列。', 'firsthand'),
    source('FISH', 'PC 成就实录 · 鱼点和博物馆水族缸', GUIDE,
           '地图有鱼标记，钓鱼有 Perfect，钓到特定鱼可填馆中水族展览。',
           '题面只涉及游戏选项和按钮时机感，不涉及现实施钓。', 'firsthand'),
    source('MUSEUM', 'Steam 成就和 PC 实录 · 博物馆与孩子', ACHIEVEMENTS,
           '成就可见博物馆完成度、钓鱼种类、寻回失散孩子；实录指南另有馆内水族、藏品、怪物和训练成果。',
           '按已经开放的馆内列表和地图找东西，无精确隐藏位置。', 'official_store'),
    source('GUIDE', 'Windows 实录资料 · 博物馆里遇到过的生物', GUIDE,
           'Taming、Fishing 和 Museum Completion 段确认馆内有已登记生物、鱼和其他收藏。',
           '只问本人已经开放的展示和游玩顺序，不用攻略的完成条件。', 'firsthand'),
    source('WORLD', 'PC 实录资料 · 岛上六章和地点', SOULPEDIA,
           '第六部分记录第一章闪亮石头、第二章 Pupsy、第四章海盗、第五章女巫及关卡地图。',
           '只问剧情回想与游玩路线；译名用描述词，保留原版人物名。', 'firsthand'),
    source('ENDLESS', 'SoulGame 公告 · 无尽和正式更新', 'https://steamcommunity.com/app/679900/allnews/?l=english',
           'Steam 正式版有通关后无尽与轮次记录；后续提供屏幕震动和闪光开关，修正训练和钓鱼界面。',
           '以个人玩过的本体版本内容为准，题目不依赖线上排行榜。'),
]


GROUPS = [
    ('下一轮练什么', '用真实的训练场菜单和目标选择下一种小游戏。', [
        ('远程靶和敏捷', '靶场刚打完一轮，敏捷训练也开了。你会再打一轮靶，还是去换换手？',
         [('再打靶，刚有点准头，想把这轮手感接住', 't'), ('换敏捷，想试试完全不同的节奏', 'i')], 'TRAIN MEDAL'),
        ('灵术还是防御', '还够练一轮。你会先练刚开的灵术，还是把卡在银牌的防御再练一次？',
         [('先练灵术，想看看刚解锁的小关怎么判定', 'i'), ('练防御，想把前几次总丢的连段补上', 'f')], 'TRAIN MEDAL'),
        ('近战训练目标', '近战训练的连段和任务都有进度。下一轮你会盯连段，还是照着任务板打？',
         [('盯连段，想看看这一回自己能接多长', 't'), ('照任务板，看看还能补上哪一项空着的', 'y')], 'TRAIN MEDAL'),
    ]),
    ('镇上钱怎么花', '在训练收益、住宅和铁匠之间给出一笔资源的真实取舍。', [
        ('房子与训练营先升谁', '手头的钱只够一个升级。你先给 Haven 的家升一级，还是投到训练营？',
         [('先升级家，想看常回去的地方会变成什么样', 'a'), ('升训练营，接下来去练时想多攒一点进度', 'y')], 'HAVEN BUILD'),
        ('铁匠或新训练小关', '铁匠解锁了一档装备，训练营也能开新项目。钱只够一边，你去哪里？',
         [('去铁匠，想拿个新样式到地图上看看', 'creative_edit_trial'), ('开新训练，想先玩一轮不熟的小游戏', 'i')], 'BUILD TRAIN'),
        ('博物馆还是住宅', '小镇里可以给博物馆投资，也能修自己的屋子。剩下的钱你想先花在哪？',
         [('投博物馆，想让路上找到的东西有去处', 'r'), ('修屋子，想把每次回镇见到的地方做出来', 'creative_edit_trial')], 'BUILD HAVEN MUSEUM'),
    ]),
    ('下一段要不要带同伴', '围绕已雇过的本体人物和他们的陪伴作选择。', [
        ('Ritz 与 Jinn', 'Ritz 和 Jinn 都在酒馆。下一张图你想叫熟悉的 Ritz，还是带 Jinn 看看？',
         [('叫 Ritz，已经知道她路上会接什么话', 'p'), ('带 Jinn，想听听他对下一段有什么反应', 'i')], 'TAVERN'),
        ('继续和 Kaath 搭档或单走', '听过 Kaath 在酒馆讲家乡。下趟你还会找他同行，还是想自己打完一段？',
         [('接着带他，想听听后来他又聊了什么', 'r'), ('自己走一段，想试试练过的角色能走到哪', 't')], 'TAVERN HAVEN'),
        ('招一个新同伴或继续熟识', '酒馆刚多了一个你没请过的人。你会换过去试一趟，还是找已经熟识的人继续？',
         [('换新人，想听听他头一回出门会说什么', 'i'), ('继续熟人，想看看结伴久了会不会聊别的', 'r')], 'TAVERN HAVEN'),
    ]),
    ('笛子和宠物怎么安排', '在宠物外出、资料和收集之间给三种独立决定。', [
        ('小鼹鼠或 Moskito 做同行', '小鼹鼠和 Moskito 都在宠物园了。出发时你想带熟悉的鼹鼠，还是换 Moskito？',
         [('带鼹鼠，认得它每次跟过来的样子', 'a'), ('换 Moskito，想看看换宠物后一趟会有何不同', 'i')], 'PET GUIDE'),
        ('先翻乐谱或去地图', '市场的笛子已经买了。你会先去看收藏的乐谱，还是先到地图上认认宠物出现在哪？',
         [('先看乐谱，想从曲名判断哪首是给它的', 'navigation_information_review'), ('先去地图，想看自己记的地方准不准', 'i')], 'PET HAVEN'),
        ('认识一种新宠物或去下一章', '宠物园还有空位，地图也开了下一章。时间只够一边，你现在先去哪里？',
         [('去找新宠物，想把原来只见过的那只带回来', 'f'), ('去下一章，想早点知道岛上另一个地方什么样', 'i')], 'PET WORLD'),
    ]),
    ('鱼标记和水族缸', '根据已知鱼点、判定和馆内空位作选择。', [
        ('新鱼点与熟鱼点', '地图多了一个鱼标记。你先去新鱼点看看，还是回老地方补还没钓到的那条？',
         [('去新鱼点，想知道新水域会出什么', 'i'), ('回老地方，想把前几次没补全的那格填上', 'f')], 'FISH MUSEUM'),
        ('Perfect 判定或先填鱼缸', '刚钓到一种新鱼，还差一回 Perfect 才接上连着的纪录。现在想再钓一轮，还是先回馆看鱼？',
         [('再钓一轮，想把连续那几次咬钩跟住', 't'), ('先回馆，想看看新鱼摆进缸里是什么样', 'a')], 'FISH MUSEUM'),
        ('鱼竿和另一轮训练', '第一次在市场看见想换的鱼竿。你会现在买，还是把钱留给训练营？',
         [('先买鱼竿，想去已有的鱼点看能不能钓出新鱼', 'i'), ('留给训练营，想先把角色的一类属性练起来', 'y')], 'FISH BUILD'),
    ]),
    ('收藏册还少哪一块', '博物馆、岛上的失散孩子和支线目标来自本体。', [
        ('先看水族缸还是藏品进度', '刚从岛上回来，鱼和藏品都有新进度。进博物馆你先走去哪边？',
         [('去看鱼缸，想认出哪条是刚从水边带回来的', 'a'), ('去翻藏品，想知道整本还有哪种没见过', 'management_status_review')], 'FISH GUIDE MUSEUM'),
        ('找失散孩子或补训练勋章', '知道还有孩子没找到，训练那边也差一枚想要的章。今晚先做哪件？',
         [('在岛上找孩子，想回到之前走太快的一带看看', 'r'), ('先补勋章，上次差一点，想把那轮接好', 't')], 'MUSEUM MEDAL WORLD'),
        ('查怪物展示或继续开图', '馆里能看见已经遇到过的岛上生物。刚见到一种新的，你先回馆认一眼，还是接着往前走？',
         [('回馆看一眼，想和以前见过的对照', 'navigation_information_review'), ('继续开图，想趁这张图还没熟再逛逛', 'i')], 'GUIDE HAVEN'),
    ]),
    ('章节里的下一步', '让岛上原版故事推进与短期可做的支线并列。', [
        ('第一章的石头与训练', '第一章的发亮石头已经见过，地图也开了新的点。你先开新点，还是回训练场练一轮？',
         [('开新点，想知道这块石头会牵出什么', 'a'), ('回训练场，想把还老失误的小游戏练顺', 't')], 'WORLD MEDAL'),
        ('海盗时顺路看鱼或接剧情', '玩到海盗那章，鱼点早就开了。要在岛上再待十分钟，你继续剧情还是先去鱼点？',
         [('继续剧情，想知道海盗这段最后怎么收', 'f'), ('去鱼点，想用今天余下几分钟安静钓会儿', 'pace_flexible')], 'WORLD FISH'),
        ('女巫段前酒馆或按原安排走', '女巫那章开了，镇里的同伴也能雇。你还想回酒馆请个人，还是先照自己原来的安排走？',
         [('回酒馆，想带熟悉的人一起看看这段', 'r'), ('照原安排走，想把这段剧情按自己的节奏玩完', 'f')], 'WORLD TAVERN'),
    ]),
    ('通关以后从哪个目标继续', '只用已开放的无尽、馆藏、训练和外观设置。', [
        ('无尽一轮或回馆清空位', '主线通了，无尽也开了。下一次进游戏，你先来一轮无尽，还是回馆查还差哪些藏品？',
         [('先开无尽，想看看新一轮会给我配什么', 'i'), ('查馆藏，想给自己找一个明确能补的空位', 'management_status_review')], 'ENDLESS MUSEUM'),
        ('无尽后改开关或训练', '玩无尽被屏幕闪光分过神。下一把你先调显示开关，还是先回熟训练找回节奏？',
         [('先调开关，再看看画面少点干扰会怎样', 'creative_edit_trial'), ('回熟训练，先把屏幕动起来时的节奏找回来', 't')], 'ENDLESS MEDAL'),
        ('无尽轮数或灵术金牌', '无尽还有自己定的轮数目标，灵术也快拿金牌。只够一轮，你会先去哪？',
         [('打无尽，想看看这次能不能比上回多过一轮', 'game_recording'), ('练灵术，想把那块已经快要拿到的牌补起来', 'f')], 'ENDLESS MEDAL'),
    ]),
    ('练成以后最记得哪一下', '用训练成绩、动作和游戏反馈回顾兴趣。', [
        ('远程靶的连段或五类进度', '回想第一次把靶场连段打顺，和第一次把五类训练都试过，哪一件更让你有印象？',
         [('靶场，连续几下都接上时手比眼睛还快', 't'), ('五类都试过，记得每换一项都得重新找节奏', 'i')], 'TRAIN MEDAL'),
        ('防御金牌和敏捷那局', '防御拿金牌那局，还有敏捷突然连得很顺那局，你更想再玩一遍哪种感觉？',
         [('防御金牌，想重来一次自己好不容易稳下来的手感', 't'), ('敏捷，喜欢突然发现原来能在那么多变化里跟上', 'i')], 'TRAIN MEDAL'),
        ('训练灯闪或奖牌一排', '回想在训练营待得最久的那阵，你先想到屏幕动作跟上时的反馈，还是后来攒出的一排牌？',
         [('屏幕反馈，喜欢陷进去以后几乎不用再想手怎么按', 'a'), ('那排牌，每一块都记得是在哪项训练打出来的', 'game_recording')], 'TRAIN MEDAL'),
    ]),
    ('回岛上哪件小事留得久', '回看岛上具体场景和实际成长痕迹。', [
        ('第一眼海滩或修好的屋子', '想起初到 Neverseen 的海滩和后来修好的屋子，你通常先想起哪一幕？',
         [('海滩，那时还不知道岛上会遇到谁', 'i'), ('屋子，从一开始几乎空着变成了我认识的地方', 'a')], 'HAVEN WORLD BUILD'),
        ('几次完美钓鱼或馆里终于补上新鱼', '连续几次 Perfect，和最后把一条想钓的鱼补进馆里，哪一件更值得你讲给别人听？',
         [('连续 Perfect，最记得那几下刚好对上', 't'), ('补进馆里，那格空着的时候我就一直惦记', 'f')], 'FISH MUSEUM'),
        ('第一只宠物或第一次见同伴变熟', '后来回想这个岛，你更容易想起第一只带回镇的宠物，还是第一次听熟同伴说和初见不同的话？',
         [('第一只宠物，想起它从地图出现在镇上的样子', 'a'), ('同伴改口，喜欢看到关系随着一趟趟出门变了', 'r')], 'PET TAVERN'),
    ]),
    ('人和剧情里哪个细节最记得', '选择记得的过场与同伴原生对白。', [
        ('Pupsy 或海盗', '和朋友讲岛上发生过的事时，你会从 Pupsy 那一章讲起，还是从第四章的海盗讲起？',
         [('从 Pupsy 讲起，记得最先在岛上惦记的是谁', 'a'), ('从海盗讲起，喜欢那段突然换了事情做的感觉', 'i')], 'WORLD'),
        ('Jinn 坦白或 Ritz 熟悉后的态度', 'Jinn 后来谈起师父，Ritz 也和刚见时不一样。印象留得更深的是谁？',
         [('Jinn，知道他以前为什么那么没底以后我还想接着听', 'a'), ('Ritz，喜欢一路同行以后她说话的变化', 'r')], 'TAVERN'),
        ('酒馆重逢或是在地图头一次见女巫', '酒馆里的熟人和第一次遇见女巫，你更记得哪一种感觉？',
         [('酒馆熟人，喜欢每次回去都有认识的人可聊', 'r'), ('见女巫，喜欢那时终于知道岛上在发生什么', 'a')], 'TAVERN HAVEN WORLD'),
    ]),
    ('隔一阵还想玩哪一块', '复玩时参考过往真实存档的出发点和下一个目标。', [
        ('训练营和博物馆', '隔了几天回这个存档，你最想先打开训练营，还是先进博物馆看一圈？',
         [('训练营，有个小关已经练得很熟，想再接上它', 'p'), ('博物馆，想看那段时间出去都带回了什么', 'game_recording')], 'TRAIN MUSEUM'),
        ('出发点的氛围或无尽新轮次', '首章那片你已经认得路了，无尽也打过。想复玩时，你想回开头看看，还是开一轮无尽？',
         [('回开头，想找找第一次刚上岛的感觉', 'a'), ('开无尽，想进一轮还猜不到会遇见谁的图', 'i')], 'WORLD ENDLESS'),
        ('鱼点收藏或接着认识同伴', '还剩几种鱼没进馆，酒馆也有位同伴只同行过一次。你下次更想接着做哪件事？',
         [('补那几种鱼，想让看起来空着的格子终于有东西', 'f'), ('多带同伴走几回，想知道他后来还会聊什么', 'r')], 'FISH MUSEUM TAVERN'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'NEVERSEENPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'NEVERSEEN_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在原生 PC Steam 本体已玩过的章节和选项回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='swordsandsoulsneverseenpc', title='剑与魂：未见（Swords & Souls: Neverseen）',
              game_ids=['steam-679900'],
              scope='Steam 正式 PC 本体，五类训练、Haven 镇、宠物和酒馆、博物馆、钓鱼、岛上故事与通关后无尽。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['本体正式 Steam 名为 Swords & Souls: Neverseen；“剑与魂：未见”是经中文实录确认的玩家通称。',
                               '尊重进度，只写玩家已开放的关卡与同伴。不混入网页前作、合集、真实训练或外部服务。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='剑与魂：未见 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
