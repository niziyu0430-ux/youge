from question_authoring import SIGNALS, pack


PREFIX = 'PF718850'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('SITE', 'Paradox 的 Planetfall 商品与玩法', 'https://www.paradoxinteractive.com/games/age-of-wonders-planetfall/about', 'developer', '六种本体阵营、星联故事、战役和免费更新。', '本体策略地图范围。'),
    reference('BUILD', 'Windows 公开构建 6792988', 'https://steamdb.info/app/718850/depots/', 'store_build_history', 'Steam 本体公开分支 2021-06-03。', '不混早期规则与测试版。'),
    reference('FREE', 'Triumph 本体正式更新记录', 'https://steamcommunity.com/app/718850/announcements/', 'developer', '免费银河帝国模式、住宅分区、工具提示和扩展范围。', '只使用无需扩展的帝国特性。'),
    reference('TERRAIN', '本体 Tyrannosaurus 正式更新', 'https://steamcommunity.com/app/718850/discussions/0/3563973712301472484/', 'developer', '地形直接给分区加成、自动探索、练习世界、亚马逊和 NPC 设置。', '排除发售前设定。'),
    reference('ECO', 'Prima PC 实玩：殖民地分区和科技', 'https://primagames.com/gaming/age-of-wonders-planetfall-guide-the-basics-colonies-expansion-and-techs', 'firsthand_gameplay', '能源、生产、知识、食物、殖民地扩展和影响力。', '数值按后续本体更新。'),
    reference('SECTOR', '2021 PC 终期实玩分区核对', 'https://gamepretty.com/age-of-wonders-planetfall-sectors-and-exploitation-guide-2021/', 'firsthand_gameplay', '地标、住宅分区、开拓与生产、分区建设。', '不沿用实时不可用的玩法。'),
    reference('CAM', 'PC 实玩本体战役地图和分线', 'https://www.gamepressure.com/age-of-wonders-planetfall/campaign/z2c83d', 'firsthand_gameplay', 'Leave-6、Arcadia Caeleste、Chimera Glacialis、Sorinus Alpha 和后续战役。', '只取地图、人物和任务选页。'),
    reference('KIR', 'Arcadia Caeleste 正式 PC 实况', 'https://www.youtube.com/watch?v=IvE4vfSp0p4', 'firsthand_gameplay', '奇尔寇、妮可、天界档案、接触灵能鱼等可选任务。', '不用战斗步骤。'),
    reference('COL', 'Neoseeker PC 殖民地实际操作', 'https://www.neoseeker.com/age-of-wonders-planetfall/guide/Colony_Management', 'firsthand_gameplay', '人口槽、生产短缺、科斯米特裂隙和食物安排。', '不使用固定收益值。'),
    reference('CN', '新浪 PC 发售版实玩评测', 'https://games.sina.cn/wm/2019-08-16/detail-ihytcitm9676926.d.html', 'firsthand_gameplay', '六派系、星联休眠开场、社会科技及简中称谓。', '根据更新后的规则应用。'),
]


SLOTS = [
    ('先把殖民地放哪', '看玩家看重地形收益、资源和未来布局的差异。', [
        ('新殖民地可放肥沃平原，也能靠一处科斯米特裂隙。你选哪边？', 'ECO SECTOR COL',
         [('选平原，想看新城人口早点长起来', 'g'), ('选裂隙，想让后面安排稀有资源更轻松', 'y')]),
        ('另一片可用土地要么贴森林，要么靠海。你先标哪块作新殖民地？', 'SECTOR TERRAIN ECO',
         [('标森林，想先排适合这里的食物或生产区', 'y'), ('标海边，想试试别处没有的海岸布局', 'w')]),
        ('同一区域可以并给旧城，也能另建殖民地。条件都满足时，你想怎么铺？', 'ECO SECTOR',
         [('并给旧城，先把有现成人手的位置做大', 'g'), ('另建新城，想让它有自己的产业和领地', 'i')]),
    ]),
    ('并入以后怎么专门化', '看玩家如何使用森林、住宅和资源分区。', [
        ('刚并入森林区，生产和食物都有地形加成。你先定哪种用途？', 'TERRAIN ECO SECTOR',
         [('定生产，我手头有几个建筑还在排着', 'q'), ('定食物，想让人口先长起来再接下一片', 'g')]),
        ('边上一片地能做住宅区，也能做知识区。你给这颗星怎么安排？', 'FREE SECTOR COL',
         [('做住宅，想把稍远一点的区也纳进来', 'y'), ('做知识，想让现在卡着的研究早点完成', 'q')]),
        ('两片新分区都能开发。你想一边能源一边生产，还是先把两片都偏同一种资源？', 'ECO SECTOR TERRAIN',
         [('分开做，想让几种常用资源都有进账', 'y'), ('先集中，想把现在最吃紧的一项拉起来', 'b')]),
    ]),
    ('殖民者安排在哪', '看玩家比较城市人口槽、当轮进度和长期供给。', [
        ('人口面板多了一人。新设施差些生产，下一轮科技也差知识。你把人放哪格？', 'COL ECO',
         [('放生产，想先把当前建造做完', 'q'), ('放知识，想看看研究刚好能快多少', 'f')]),
        ('老殖民地食物富余，新城才刚建。你现在开食物共享，还是让新城先长自己的食物区？', 'COL ECO SECTOR',
         [('开共享，想让两座城一开始就互相帮忙', 'y'), ('让新城先做，想看它按自己的地形能长成怎样', 'b')]),
        ('这一轮人口岗位可以临时挪一下。眼前有能源缺口，也有快建完的项目。你补哪项？', 'COL ECO',
         [('补能源，想先把连续几回合的开销稳住', 'y'), ('补生产，这轮先把那个楼造完', 'q')]),
    ]),
    ('正在点哪类研究', '看玩家开社会科技、派系机制或新地形能力的先后。', [
        ('你能开出殖民者研究，也能先点一项生产升级。还没有第二座城，你选哪个？', 'ECO COL SITE',
         [('先开殖民者，想去另一侧找个不同的落点', 'w'), ('先升生产，想让第一座城已有的项目跑顺', 'y')]),
        ('社会科技同时有住宅升级和新的资源区升级。你把下一轮知识投哪？', 'FREE SECTOR COL',
         [('投住宅，想把以后能接过来的地块变多', 'y'), ('投资源区，先把现在一直缺的产量做起来', 'g')]),
        ('用亚马逊时，已能研究森林相关能力，通用殖民设施也能点。你先学谁？', 'TERRAIN CN SITE',
         [('学森林能力，想看看这支派系能把地图变成什么样', 'i'), ('开通用设施，想把几座现成城市的需求尽快补上', 'q')]),
    ]),
    ('影响力先花哪里', '看玩家是先做 NPC 请求、积累关系还是兑换已经开放的奖励。', [
        ('NPC 派系有一项可做的委托，也能用影响力买东西。你现在先选哪边？', 'TERRAIN ECO',
         [('先办委托，想看这群人后面还会给哪些请求', 'o'), ('先兑换，眼前看到的那项正合我这局的方向', 'b')]),
        ('影响力攒了一些。你想留给准备发展关系的派系，还是换当前已开放的东西？', 'ECO SITE TERRAIN',
         [('留给后面，等能和想认识的那支势力说上话', 'o'), ('现在换，把刚解锁的选项用进这一轮', 'q')]),
        ('两家 NPC 都发来请求，回合里只能认真处理一家。你选熟悉的，还是刚接触的？', 'TERRAIN ECO SITE',
         [('接熟悉的，想看看关系再往上能走到什么程度', 'g'), ('接新的一家，想先看看它会开什么交换项目', 'w')]),
    ]),
    ('地图上正好有事', '看玩家使用自动探索、地面拾取和探索点的顺序。', [
        ('这一侧有地图资源可拾，也有能进的探索点。你先看哪个？', 'TERRAIN ECO FREE',
         [('先拿资源，眼下能解正在排的殖民地项目', 'q'), ('去探索点，想看看它给哪一类长期奖励', 'w')]),
        ('自动探索停下来提示没目标。你先手动拖图找缺口，还是回殖民地看新分区？', 'TERRAIN ECO',
         [('手动找，想知道地图上还有哪儿没看过', 'w'), ('回殖民地，研究一下已找到的区域怎么用', 'y')]),
        ('正在看星球地图，一个方向有可查的古老地标，另一个能并入现有城市。你先往哪？', 'SITE SECTOR TERRAIN',
         [('去地标，想看看旧星联留下了什么', 's'), ('往能并入的分区去，这城正在等下一块地', 'g')]),
    ]),
    ('挑本篇哪段战役', '看玩家在官方关卡与角色线间做选择。', [
        ('Leave-6 已结束。你想跟先锋去 Sorinus Alpha，还是先开奇尔寇的第一章？', 'CAM TERRAIN CN',
         [('继续先锋，想看从休眠醒来的几个人下一步做什么', 's'), ('开奇尔寇，想从另一支派系看看同一片世界', 'r')]),
        ('Arcadia Caeleste 同时有接触妮可的事和灵能鱼旁支。你先看哪个任务？', 'KIR CAM FREE',
         [('先看妮可，想跟另一支队伍说上话', 'o'), ('看灵能鱼，想探一条和主线不同的事', 'w')]),
        ('先锋和矮人的初始任务都能选。你想去哪一章看看新的星联遗址？', 'CAM SITE CN',
         [('去 Leave-6，想接着看先锋苏醒以后怎样找人', 's'), ('去 Chimera Glacialis，想看矮人从另一处出发', 'r')]),
    ]),
    ('银河帝国从哪里继续', '看玩家用星球特征、长期进度和玩法选项挑对局。', [
        ('银河帝国有两个可开的星球。一个带没遇到的特征，另一个能拿想要的遗物。你先玩哪个？', 'FREE SITE',
         [('试新特征，想看看它一开局会改哪条规则', 'i'), ('去拿遗物，想把帝国里一直缺的那件补齐', 'c')]),
        ('银河帝国星图上，一个星球有陌生居民，另一颗有喜欢的地形。你先落在哪？', 'FREE SITE',
         [('选陌生居民，想跟没见过的势力接触', 'o'), ('选好地形，想在那里把一座城按自己想法铺起来', 'y')]),
        ('沙盒建图能选无殖民者，也能留普通规则。你想开哪种？', 'TERRAIN SITE BUILD',
         [('开无殖民者，想看地图上的现成据点怎么用', 'i'), ('留普通规则，想亲手挑下一座新城的位置', 'y')]),
    ]),
    ('记得哪群居民', '回顾玩家因势力身份、地图环境和人物而保持兴趣。', [
        ('回想亚马逊，你更记得骑着巨兽的人，还是她们用森林改变城市的方式？', 'SITE TERRAIN CN',
         [('记得骑巨兽的样子，第一次见就觉得这派很好认', 'a'), ('记得森林，喜欢同一块地在不同派系手里不一样', 'b')]),
        ('奇尔寇第一章过后，你更想重看妮可这条支线，还是先看天界档案的故事？', 'CAM KIR',
         [('看妮可，想听两个派系见面时各说了什么', 'o'), ('看档案，想把奇尔寇所知道的旧事串起来', 's')]),
        ('先锋和半机械人都玩过。你更想回去听旧星联的故事，还是从另一种科技树再开？', 'SITE CAM CN',
         [('回头听故事，想弄明白星联是怎么散的', 's'), ('换科技树，想看看熟悉地图还能怎么长', 'i')]),
    ]),
    ('回看城从哪长的', '回顾布局、人口和科技成果的不同记忆。', [
        ('看一座殖民地后来连出几片住宅区，你先记得地界长远了，还是居民各在哪一槽工作？', 'FREE SECTOR COL',
         [('记地界，想知道最后哪一块是后来才接上的', 'w'), ('记岗位，几次挪人以后产量才跑顺', 'y')]),
        ('旧存档的两座城已经共享食物。你更想看人口变了多少，还是回地图看两城之间怎么连？', 'COL ECO SECTOR',
         [('看人口，想知道新城什么时候真能撑起自己', 'f'), ('回地图，喜欢从各自一小片慢慢在地面接起来', 'a')]),
        ('第一颗星上做成了一块森林分区。你记得当时选生产或食物，还是记得森林里的样子？', 'TERRAIN ECO SITE',
         [('记得分区，当时第一次看清同地形能有不同用途', 'p'), ('记得森林，那里的地块很容易一眼认出来', 'a')]),
    ]),
    ('还想补哪条路', '回顾玩家偏好的战役章节、资源试验或边线记录。', [
        ('开过矮人的一章之后，你更想看同一派系的后续，还是先去补曾经绕过去的先锋章节？', 'CAM CN',
         [('接矮人，想追这个视角看到旧星联余下的事', 's'), ('补先锋，想看看两个视角原来在哪里接得上', 'w')]),
        ('科斯米特第一次够用后，你更记得发现裂隙，还是后来用它把想要的项目点出来？', 'COL ECO SECTOR',
         [('记得发现裂隙，当时才注意到那一带还有资源', 'w'), ('记得用出去了，追了几轮终于有实质变化', 'g')]),
        ('沙盒里帮过一个 NPC 派系。重玩时，你更想把它的请求做完，还是认识没接触的那家？', 'TERRAIN ECO SITE',
         [('做完，想把中间看过一半的关系变化接上', 'q'), ('认识另一家，想看它们会不会提出不一样的事', 'o')]),
    ]),
    ('下一颗星的期待', '回顾玩家更想收集、统筹或再次看星图。', [
        ('银河帝国存档扩过几个星球。你最想回看保留的英雄，还是去挑下一颗带新特征的星？', 'FREE SITE',
         [('看英雄，一路跟过来的几个人比地图还好认', 'r'), ('挑下一颗，想让新特征改变这次的开局', 'i')]),
        ('再看遗物清单，你更想补一件漏掉的，还是用已经拿到的遗物试另一个地图？', 'FREE SITE BUILD',
         [('补漏，想把看到过但没拿到的记录留全', 'c'), ('带去新图，想看看已解锁的东西还能怎样搭', 'b')]),
        ('想起无殖民者的地图，你还想换一颗不同的星试同规则，还是回标准图重做第一座城？', 'TERRAIN SITE',
         [('换地方试规则，想看看限制遇到新地形会怎样', 'i'), ('回标准自己建城，想把上次开头弄得更顺', 't')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()], 'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《奇迹时代：星陨》本体已开放的模式、区域和任务作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.age-of-wonders-planetfall', '奇迹时代：星陨', ['steam-718850'],
    'Steam Windows 正式本体与免费更新（public 6792988）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 718850，基于 Windows 正式公开构建 6792988（2021-06-03）。',
           '含免费银河帝国和终期殖民地规则，取六个基本派系与本篇战役。',
           '不采用 Revelations、Invasions、Star Kings 的新增职业、派系及任务。'),
)]
