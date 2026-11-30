"""Individually sourced questions for the single-player Imperator: Rome base game."""

from question_authoring import SIGNALS, pack


PREFIX = 'IMP859580'
CHECKED = '2026-12-01'


def reference(key, title, url, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': 'publisher', 'checked_at': CHECKED, 'supports': supports,
        'limits': limits,
    }


SOURCES = [
    reference('VERSION', 'Paradox 公告：Augustus 2.0.5 正式发布',
              'https://steamcommunity.com/app/859580/allnews/',
              ['2025-04-24 正式发布而非此前同号 Open Beta', '省份叛乱、征召、讲和及界面修订'],
              '用于标定正式版本；本题库不涉及补丁的 Mod 接口。'),
    reference('WORLD', 'Paradox《Imperator: Rome》本体介绍',
              'https://www.paradoxinteractive.com/games/imperator-rome/about',
              ['共和国与君主国', '总督、家族角色及忠诚', '人口、贸易和建设'],
              '较早产品介绍；不采用改版前的具体数值。'),
    reference('START', 'Paradox 首发资料：罗马、迦太基与继业者开局',
              'https://www.paradoxinteractive.com/media/press-releases/paradox-interactive/carpe-diem-imperator-rome-available-now',
              ['罗马未统一意大利', '迦太基的海上势力与附属城邦', '亚历山大继业者分立'],
              '只用开局背景、国别及盘面，不沿用旧军制。'),
    reference('MARIUS', 'Paradox Marius 2.0 免费更新说明',
              'https://www.paradoxinteractive.com/media/press-releases/paradox-interactive/new-imperator-rome-content-pack-available-now',
              ['按整合人口征召', '常备军团、军团记录、工兵', '创新树与军事传统'],
              '仅依据免费更新部分，不要求 Heirs of Alexander。'),
    reference('PATCH', 'Paradox 原版 2.0 开发日志与发布说明（GOG 档案）',
              'https://www.gogdb.org/product/1198397489/releasenotes',
              ['发明树与创新点', '工兵、堡垒、区域整合人口', '省份自动贸易与城镇建筑'],
              '第三方归档的发行商原始说明；不引用会随热修更改的数值。'),
    reference('LAND', 'Paradox 开发日志 #58–59：城市、粮食与人口迁移',
              'https://store.steampowered.com/news/posts/?appids=859580&enddate=1566221901',
              ['领土分聚落、城市、大都会', '省级存粮、粮仓和粮食商品', '人口迁移与城市地图模型'],
              '具体建筑加成以 2.0 说明为准。'),
    reference('TRADE', 'Paradox 实机讲解：Marius 经济与贸易',
              'https://www.youtube.com/watch?v=y6n_daFe3Sg',
              ['财政、产品盈余、进出口管理', '各省份贸易位与进口物品'],
              '仅用于原版经济界面，不采用攻略的最优操作。'),
    reference('CULTURE', 'Paradox Menander 更新的文化整合和元老院说明',
              'https://www.paradoxinteractive.com/media/press-releases/press-release/politics-and-culture-changes-highlight-new-update-to-imperator-rome',
              ['公民权与文化整合', '省份叛乱', '共和国派系与表决'],
              '早于 Marius，和 2.0 说明共同核对保留的机制。'),
    reference('PANTHEON', 'Paradox Archimedes 免费更新：万神殿与圣地',
              'https://www.paradoxinteractive.com/media/press-releases/paradox-interactive/restore-the-faded-glory-of-greece-in-imperator-rome-magna-graecia',
              ['国家万神殿、当前神明与神谕', '免费更新的圣地与圣物'],
              '不涉及付费的统治者神化、额外神明和专属任务。'),
    reference('PORT', 'Paradox 开发日志 #111：Marius 港口改版',
              'https://store.steampowered.com/news/posts/?appgroupname=Imperator%3A+Rome&appids=859580&enddate=1613480753&feed=steam_community_announcements',
              ['领土可以新建或升级港口', '沿海领土并非只能使用开局港口'],
              '只用免费港口规则，不使用同页提到的付费任务树。'),
]


# Each row is one playable scene with the exact sources for its game mechanics.
# Options pair the player-facing action with the intended signal.
SLOTS = [
    ('开局目标', '区分经营核心、历史代入和另找地图起点。', [
        ('罗马刚开局，意大利还没统一。拉丁姆和邻邦都看得见。暂停时先点哪里？',
         'START WORLD LAND', [('看拉丁姆的存粮和各城人口', 'y'), ('点开邻邦，认一遍意大利的势力', 'w'), ('打开罗马的政府面板，看两位执政官', 'r')]),
        ('你开了迦太基，属国分散在海岸。还没让时间动起来，先看哪里？',
         'START WORLD', [('沿海岸找几处属国的位置', 'w'), ('点开迦太基本城，先看手里的货物', 'y')]),
        ('新档里，托勒密跟塞琉古都可选。你只打算开一个存档，想从哪边开始？',
         'START', [('从埃及开局，先认识尼罗河一带', 'w'), ('从塞琉古开局，接手幅员更广的王国', 'y')]),
    ]),
    ('征召与军团', '区分地区动员、持续建设和人物关注。', [
        ('打赢一仗后跟对手讲和了。征召兵还在，军团也能留下。先处理哪一边？',
         'MARIUS PATCH', [('解散征召兵，让各地回到平时', 'y'), ('先去军团页看看这仗有没有留下记录', 's')]),
        ('军事法已经允许组建军团。国库能养一支，你想怎么开始？',
         'MARIUS PATCH', [('先定军团编成，再找统帅', 'b'), ('先挑一位想提拔的统帅，再看编成', 'r'), ('暂缓建制，先保留征召的做法', 'h')]),
        ('战争已经开始，两个地区都能征兵。界面里一边人多，一边更近。先征哪边？',
         'MARIUS PATCH', [('征更近的那一批，先处理眼前目标', 'q'), ('征人多的那一批，按自己的整体安排走', 'y')]),
    ]),
    ('创新和传统', '区分路线构筑、反馈检查和新增行动。', [
        ('科技给了你一点创新。分支里一个能推进当下计划，另一个能打开后续路线。点哪个？',
         'MARIUS PATCH', [('点马上能用的那项', 'q'), ('先开后续分支，接着往下配', 'b'), ('先留着，展开节点看清前置', 'p')]),
        ('军事经验够点一项传统。两项都亮了，一个帮主力，一个照顾少用的兵种。先点哪个？',
         'MARIUS PATCH', [('继续补强已经用顺的主力', 't'), ('给少用的兵种加一点，试个新编成', 'b')]),
        ('新研究完成了，发明树上好几项都能点。你想先看什么？',
         'MARIUS PATCH', [('展开刚点亮的节点，找接下来能串起来的路线', 'p'), ('只看正在处理的财政或治理问题能不能改善', 'q')]),
    ]),
    ('省份进出口', '区分定向补货、地方放权和省际规划。', [
        ('拉丁姆还剩一格进口位。粮食在跌，另一种货能给首都凑盈余。你会订哪一种？',
         'LAND TRADE', [('先进口粮食，照顾省里的库存', 'y'), ('凑首都盈余，先拿自己想要的加成', 'b')]),
        ('有两个省空着贸易位。首都想补粮，外省没有指定货物。要怎么管？',
         'PATCH TRADE', [('先手动给首都找个粮食卖家', 'q'), ('先打开外省的自动进口，让它慢慢找货', 'y')]),
        ('一份出口请求会吃掉拉丁姆刚凑出的盈余。财政也用得上这笔收入。你怎么回？',
         'WORLD TRADE', [('拒绝，留着首都的盈余加成', 'b'), ('接受，先把盈余换成商业收入', 'y')]),
    ]),
    ('城镇与建造', '区分扩建、供给和沿海布局。', [
        ('拉丁姆每月还有余粮，但粮仓快装满了。钱只够开一笔工程。建什么？',
         'LAND PATCH', [('在城里添粮仓，让本省多存一点', 'y'), ('在城里建图书馆，先照顾研究', 'g')]),
        ('一处能建农庄的产粮聚落也可以升城。预算够其中一项。你会选哪种？',
         'LAND PATCH', [('留下聚落，在这里建农庄', 'y'), ('把它升成城市，从这块地长出城镇', 'g')]),
        ('沿海有一座旧港，邻近领土也允许新建港口。钱只够一个港口工程。落在哪？',
         'PORT PATCH', [('升级已经常用的老港', 'g'), ('在另一段海岸添一个新港口', 'w')]),
    ]),
    ('共和国与任命', '区分紧抓当前事务和先处理任职、党派或角色关系。', [
        ('罗马的元老院支持不足。你原本打算做件要表决的事。接下来先干什么？',
         'CULTURE PATCH', [('打开党派页，挑一件能做的议程', 'y'), ('先把表决搁下，回去做眼前的省务', 'q')]),
        ('一个官职空了。界面里两位都能上任，一位能力高，一位忠诚高。想选谁？',
         'WORLD PATCH', [('任命能力高的人，先把手头的事交给他', 'y'), ('任命忠诚的人，维持熟悉的班底', 'h')]),
        ('总督空缺，面板里一省忠诚在掉，候选人也都能任命。你先点哪个面板？',
         'WORLD CULTURE PATCH', [('先看那一省，找出忠诚在掉的原因', 'p'), ('先看候选人，给这个地区挑个总督', 'r')]),
    ]),
    ('文化与省份忠诚', '区分扩大公民权、地方政策和逐步同化。', [
        ('新省里同一种未整合文化占了大半。你既有公民权选项，也能改总督政策。先做什么？',
         'CULTURE PATCH', [('把公民权给当地文化，走整合路线', 'r'), ('先用省里的文化同化政策慢慢做', 'g'), ('先看人口和忠诚，把优先处理的城找出来', 'p')]),
        ('新城的文化和信仰都跟首都不同。大剧院和大神庙都能建，钱只够一座。先建哪个？',
         'CULTURE PATCH', [('大剧院，先让城里的文化慢慢同化', 'g'), ('大神庙，先照顾信仰转换', 'r')]),
        ('一个省忠诚持续下滑。还没叛乱，你能改治理政策，也能换掉已可撤职的总督。先改哪里？',
         'CULTURE WORLD PATCH', [('先换省份治理政策，看忠诚趋势怎么变', 'f'), ('先换总督，重做这个地区的任职安排', 'y')]),
    ]),
    ('国家万神殿', '区分直接调用神谕、利用圣地与照顾多元信仰。', [
        ('神谕能再启动，四位神明里有你这几年一直用的，也有这次想试的。你怎么选？',
         'PANTHEON', [('用熟悉的那位，这一轮照老办法来', 'h'), ('试另一位，看看这轮的加成有哪些变化', 'f')]),
        ('一位神明的圣地已经在你境内。万神殿有可换的位置，当地也信奉另一位可选神明。选谁？',
         'PANTHEON CULTURE', [('选圣地就在境内的神明', 'b'), ('选当地好些人口仍在信奉的神明', 'r')]),
        ('地图上两处圣地都在境内，也都看得到祭坛。手上有一件能放进去的圣物。你会先选哪处？',
         'PANTHEON PATCH', [('选加成更适合本省最近需求的那处', 'y'), ('选自己一直想经营的那处圣地', 'r')]),
    ]),
    ('建设回顾', '区分看得到的地图变化、经营反馈和积累。', [
        ('你把一处聚落升成过城市。那一段最想再看什么？',
         'LAND PATCH', [('地图上原来空着的地方长出城镇', 'a'), ('人口陆续迁进新城，省里慢慢变热闹', 'g'), ('看新城能安排哪些建筑', 'y')]),
        ('你给一省开过粮食进口，也盖过粮仓。回头看，哪个时刻更有意思？',
         'LAND TRADE', [('看到进口后，月度粮食从跌转涨', 'f'), ('看到粮仓装起来以后，本省能存下更多粮', 'g')]),
        ('你修过港口，也经营过海岸边的一座城。重开那个存档，第一眼想看什么？',
         'PORT LAND', [('沿着海岸看自己选的新港位置', 'a'), ('点开老城，看看港口和原有建筑现在怎么配', 'y')]),
    ]),
    ('军制回顾', '区分记住军团故事、配队反馈与长期发展。', [
        ('你已经有过一支留下历次战事记录的军团。再点开军团页，最想回看什么？',
         'MARIUS PATCH', [('军团从第一场仗到现在的经历', 's'), ('哪些分队留下来，组成了现在的编制', 'b')]),
        ('同一个档里，你先用过征召兵，后来才建军团。哪一步更让你想再玩一遍？',
         'MARIUS PATCH', [('发现各地征来的部队组成不一样', 'w'), ('看着军团从零凑成一套常备编制', 'g')]),
        ('你既点过军事传统，也换过军团编成。记得最清楚的是哪一刻？',
         'MARIUS PATCH', [('传统树的一项加成正好接上自己的编成', 'b'), ('换了分队后，回看军团表现和之前不同', 'f')]),
    ]),
    ('政务回顾', '区分角色连续性、政务反馈和解决盘面问题。', [
        ('罗马存档里已经换过几届执政官。回看那段时间，你记得的是哪件事？',
         'START WORLD CULTURE', [('一度在野的角色后来当上了执政官', 's'), ('元老院派系的票变了，终于能推进一件事', 'q')]),
        ('你在同一省处理过文化分歧，又等到忠诚回升。回想起来，哪一幕最值得留？',
         'CULTURE PATCH', [('新文化拿到公民权以后，自己还记得这省起初的样子', 'r'), ('几个省的忠诚趋势对照起来，能看清哪次调整起了作用', 'f')]),
        ('你已经用过省份页的领土列表和文化页。哪一种发现让你觉得这个档好玩？',
         'PATCH CULTURE LAND', [('同一省里的城市和聚落产着完全不同的货', 'w'), ('地图上挨着的几个城，人口文化却各有分布', 'r')]),
    ]),
    ('角色与地图回顾', '区分历史走向、熟悉地盘和改从另一侧观察。', [
        ('你玩过罗马和迦太基两个开局。想到西地中海，哪个视角更想再开一档？',
         'START WORLD', [('回罗马，看意大利这回会怎么连起来', 's'), ('回迦太基，从海港和属国那里看同一片海', 'w')]),
        ('你已经玩过一个共和国和一个继业者王国。这局最想再体验哪种政局？',
         'START WORLD CULTURE', [('回共和国，想看下次换届推上来谁', 'r'), ('回继业者王国，想在地图上试另一条发展方向', 'w')]),
        ('你玩到罗马版图跨出意大利，也在开局的拉丁姆建过不少东西。关游戏前习惯把地图停在哪？',
         'START LAND WORLD', [('镜头留在拉丁姆，看看老城和熟悉的边界', 'h'), ('缩远看地图，留一眼这局长出来的版图', 'a')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
    variants = []
    variants_with_keys = zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)
    for index, (variant_key, (text, refs, choices)) in enumerate(variants_with_keys):
        start = (number + index - 1) % len(choices)
        ordered = choices[start:] + choices[:start]
        variants.append({
            'key': variant_key,
            'text': text,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in refs.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': design_purpose,
            'interpretation_boundary': '只在自己的原版单人档中见过题面情境时作答；按偏好解释选择，不考查玩法水平。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.imperator-rome-pc',
    'Imperator: Rome（大战略及 4X）',
    ['steam-859580'],
    'PC 本体 2.0.5 Augustus · 单人',
    [authored_slot(i, *row) for i, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 859580，2025-04-24 发布的 Augustus 2.0.5 正式版，Steam public build 18128965。',
        '题目只使用能在原版单人档见到的机制，无须额外内容包或 Mod。',
        '动作确实可用、人物和地点已见过才作答。可用换题覆盖不同国家和发展阶段。',
    ),
)]
