from question_authoring import SIGNALS, pack


PREFIX = 'WSP'
NEWS = 'https://steamcommunity.com/app/2679100/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Envar Steam 简中《巫塔战记》正式商品', 'https://store.steampowered.com/app/2679100/?l=schinese', 'official_store', '本体 Windows 抢先体验、单人、巫团灵光能、星界投射、魔宠制作分工。', '只用 Steam 2679100 本体。'),
    reference('BUILD', 'Windows public 构建 26560910', 'https://steamdb.info/app/2679100/depots/', 'platform_metadata', '当前公开 Windows 分支 26560910，2026-11-10 更新。', '未公布该条构建的新游戏版本号。'),
    reference('LAUNCH', 'Envar 抢先体验上线公告', 'https://storage.mfn.se/f28d80e4-7fdb-473d-8a0c-dc94a426a8e4/envar-games-is-today-releasing-the-internally-developed-game-witchspire.pdf', 'publisher', '2026-06-10 Steam PC 可游玩，公开抢先体验。', '证件和版本依据。'),
    reference('WORLD', 'Envar 巫塔官网', 'https://www.playwitchspire.com/', 'developer', '巫术家园、飞行、魔宠联结和巫团故事。', '详情需与公开版机制交叉。'),
    reference('HAUNT', 'Envar 闹鬼魔法正式版本公告', 'https://steamcommunity.com/app/2679100/announcements/?l=japanese', 'developer', '哥特套组、Pumpaling、Enmire、新头型、新装饰与背包箱子排序，地牢入口故事。', '只用实际发布的 0.2 内容。'),
    reference('DORMANT', 'Envar 沉睡之力 0.3.0 正式更新', NEWS, 'developer', 'Scrappy、六种元素、魔宠轮盘、动作与抚摸、分解台、灵光能、宝石及魔符面板。', '只限 10 月已上线的系统，未用冻原与图鉴。'),
    reference('DVIDEO', 'Envar 官方沉睡之力实机演示', 'https://www.youtube.com/watch?v=TE8qfU2Exxc', 'developer', '分解标记、编组魔宠、Scrappy、魔法面板和新角色总览。', '基于已实装功能。'),
    reference('CLOUD', 'Envar 穿云巫团介绍', 'https://www.youtube.com/watch?v=umE92YHZeLI', 'developer', 'Thornveil Academy 和 Cloudpiercers 学院巫团故事。', '只采用发行后仍在的角色背景，不引用旧起始装备。'),
    reference('QUEST', '公开 Windows 主线实录与任务记录', 'https://witchspire.games/guides/witchspire-main-quest-walkthrough', 'firsthand_gameplay', '回家主线、第一钥匙、飞行柱、巫塔、符阵题、路线与已可走区域。', '只用公开第一、二幕；冻原不采。'),
    reference('RUN', '公开 Windows 抢先体验飞行与插入首把钥匙实机', 'https://www.youtube.com/watch?v=TBCq8RQIx3E', 'firsthand_gameplay', '飞行柱、扫帚、巫塔第一把钥匙与新的伙伴任务。', '只用固定的剧情和实际 UI。'),
    reference('HOME', 'Windows 公测实机：星界搭建、吸附和魔宠照看制作站', 'https://www.pcgamer.com/games/survival-crafting/witchspire-is-a-charming-palworld-esque-survival-crafting-game-that-replaces-the-unpaid-monster-labour-with-magic-and-whimsy/', 'firsthand_gameplay', '工作台、自由摆件、吸附、灵光能、小宝箱、小谜题。', '游戏房屋不等同实际建造。'),
    reference('PETS', '公开 Windows 魔宠管理与初选实录', 'https://www.youtube.com/watch?v=Hvj99OEf_sQ', 'firsthand_gameplay', '初选魔宠、外观稀有度、单人找伙伴的实际画面。', '用现有魔宠，不引用旧概率与稀有数量。'),
    reference('LORE', '公开版已可取得的地图标记及世界记录', 'https://witchspire.th.gl/', 'firsthand_gameplay', '飞行柱、宝箱、地点，日记、远征、传说和巫团故事。', '仅玩家已看到的记录；排除实验分支。'),
    reference('ART', 'Envar 制作团队美术与世界访谈', 'https://www.creativebloq.com/3d/video-game-design/witchspires-spellbinding-artistry', 'developer', '巫团、基地手绘和色彩，游戏角色与环境。', '只用已发行游戏的表现。'),
]


SLOTS = [
    ('巫团开局先做什么', '人物设定、早期任务和灵光能应用各有选择。', [
        ('第一次选巫团时，你会挑最喜欢的背景，还是挑更想体验的开局玩法？', 'PC CLOUD WORLD',
         [('看背景，想选一个自己愿意一直扮下去的巫师', 'r'), ('看玩法，想从第一趟就试某种法术风格', 'i')]),
        ('主线叫你寻找同学，你也能先把家园的炉心立起来。头一趟你会先去找谁，还是先安家？', 'PC QUEST HOME',
         [('先找同学，想知道大家怎么到了这里', 's'), ('先立炉心，想有个以后回来整理的地方', 'h')]),
        ('开局学会了在灵光能里解锁东西。你先开炉心的后续制作，还是先看为扫帚准备的那一支？', 'PC QUEST RUN',
         [('先开制作，这样手头的家园能一点点成形', 'y'), ('先看扫帚，想早点飞着找到没去过的地方', 'w')]),
    ]),
    ('有扫帚以后去哪儿', '飞行柱、第一把钥匙和在路上发现景点，避免指定精确路线。', [
        ('第一处飞行柱已经激活。你会直接飞向巫塔，还是顺路看看从地面没见到的地方？', 'QUEST RUN LORE',
         [('先飞巫塔，想把第一把钥匙的故事接上', 's'), ('先在附近看看，刚能飞起来想多认几个地标', 'w')]),
        ('拿到了第一把巫塔钥匙，也还有附近的宝箱没翻。你会先交钥匙，还是把这一小片逛完？', 'QUEST RUN HOME',
         [('交钥匙，想看看交完后故事接到哪里', 'q'), ('先翻完这一片，已经找出来的箱子不想漏', 'c')]),
        ('从扫帚上看到远处有亮点，你的目标已经标在地图上。你会顺路降下看看，还是先飞到目的地？', 'PC RUN LORE',
         [('先落下看看，路上亮一下最想知道是什么', 'w'), ('先到目的地，回来的时候还能另走一条路', 'q')]),
    ]),
    ('这次先做哪一块家园', '星界投射、哥特建筑、制作站的房间安排切开体验。', [
        ('星界投射已经打开。你会先飘到高处看整个屋顶，还是留在近处把眼前的房间摆好？', 'PC HOME ART',
         [('先从高处看，想把屋顶和周围地形搭在一起', 'a'), ('先摆眼前这一间，能用起来再扩', 'y')]),
        ('解锁哥特组件后，你会改现有家园的一间房，还是另外起一处做成全新的风格？', 'HAUNT PC',
         [('改一间，想把新窗和熟悉的屋子搭在一起', 'h'), ('另起一处，想从外形到房间都按新想法来', 'a')]),
        ('炉心旁只方便多放一个制作站。你会先把常用台挪过来，还是在这里增一个新台？', 'PC HOME DORMANT',
         [('先挪常用台，想把每次回家都要做的事放近一些', 'y'), ('先添新台，想让这里能做以前做不了的东西', 'g')]),
    ]),
    ('魔宠放在哪个位置', '现版可跟随、分配制作或使用动作轮盘。', [
        ('熟悉的魔宠能跟你出门，也能在工作台帮忙。这一趟你会让它跟着，还是留在家？', 'PC HOME DORMANT',
         [('带它出门，一路有熟悉的伙伴才觉得好玩', 'o'), ('留在工作台，想让回来的时候家里也有进展', 'y')]),
        ('魔宠轮盘能切换伙伴。正准备探索时，你会继续带一直用的那只，还是换刚联结的？', 'DORMANT DVIDEO PETS',
         [('继续带熟悉的，走到哪儿都像以前一起出门', 'h'), ('换新的，想知道它和我原来的搭配有啥不同', 'i')]),
        ('走回炉心时，伙伴就在眼前。你会先用动作摸摸它，还是直接把它安排到制作站？', 'DORMANT PC HOME',
         [('先摸摸它，想看看这次它会怎么回应', 'o'), ('直接安排，先让下一批物品做起来', 'y')]),
    ]),
    ('分解台开出来后怎么用', '可分解标记、材料归处和背包整理分开。', [
        ('一顶不常用的帽子带着可分解标记。你会拆掉攒材料，还是给家里的旧衣物留个位置？', 'DORMANT DVIDEO',
         [('拆掉，想让下一件要做的东西尽快用上材料', 'y'), ('留着，每件旧帽子都让我想起是怎么领到的', 'c')]),
        ('分解出的材料够推进一个项目。你先做第一只 Scrappy，还是先升级手上常用的法术宝石？', 'DORMANT DVIDEO',
         [('先做 Scrappy，好奇造出来会是怎样的伙伴', 'o'), ('先升宝石，想把已经常用的能力再往上提', 'g')]),
        ('回家后背包几乎满了。你会先用箱子的排序看哪些旧物还留着，还是直接查这次带回的分解标记？', 'HAUNT DORMANT',
         [('先理箱子，弄清同类东西在家里已经有多少', 'y'), ('先看这次能分解的，想尽快把几格背包腾出来', 'q')]),
    ]),
    ('Scrappy 造出来马上怎么安排', '用官方六种元素和随机稀有度构成不同取舍。', [
        ('第一次能选 Scrappy 的元素。你会选外观最喜欢的那只，还是补队伍里没用过的元素？', 'DORMANT DVIDEO',
         [('挑外观，这只是我想一直带在身边的', 'a'), ('补新元素，想给原来的搭配添个新能力', 'i')]),
        ('第一只 Scrappy 的样子正合喜欢，稀有度却普通。你会先带它走，还是有余料时再做一只同元素？', 'DORMANT DVIDEO',
         [('就带这只，第一只的样子和来历已经对味了', 'h'), ('再做一只，想把同元素能出什么稀有度看全', 'c')]),
        ('熟悉的魔宠正跟着你，新造的 Scrappy 也能加入。你先练新伙伴，还是再让旧伙伴学一项技能？', 'PC DORMANT PETS',
         [('练新伙伴，想知道它后来能给队伍带来什么', 'i'), ('先养旧伙伴，最近一直想看到它的下一个能力', 'g')]),
    ]),
    ('只动一个法术格', '新制法杖、宝石稀有度与魔符菜单各自考查。', [
        ('新法杖空着宝石格。你会装熟悉的法术，还是装刚找到、没试过的那颗？', 'PC DORMANT DVIDEO',
         [('装熟悉的，想把新法杖哪里不一样看得更清', 'f'), ('装新的，刚做出来就想试个不同的组合', 'i')]),
        ('两颗法术宝石都能用。你要留一颗常用的，还是带魔符空槽更多的那颗去试新搭配？', 'DORMANT DVIDEO PC',
         [('留常用那颗，这段旅程想沿用自己的手感', 't'), ('留空槽多的，有余地慢慢试不同魔符', 'b')]),
        ('角色总览有每个装备格。试新组合时，你会先换一格看数值变化，还是直接把整套换好？', 'DORMANT DVIDEO',
         [('只换一格，想看变化究竟来自哪一件', 'f'), ('整套一起换，看看这套能不能形成新打法', 'b')]),
    ]),
    ('新的灵光能留给谁', '灵光能解锁、旧档兼容和翻看路边故事都是已可做的选择。', [
        ('灵光能点数只够开一支。你先开分解台，还是先让家里的建筑选择多一点？', 'DORMANT HAUNT PC',
         [('开分解台，想让背包里一堆闲东西回到制作里', 'y'), ('先开建筑，想把原来没办法做的屋子搭出来', 'a')]),
        ('更新后进旧档，原来的家还在，旧法杖进不了新强化台。你会留世界去找新法杖，还是重开一份？', 'DORMANT PC',
         [('留旧世界，想在熟悉的家附近试新法术', 'h'), ('重开，想按现在的系统把成长一路做过来', 'i')]),
        ('地牢入口现在能看到一段背景介绍。你会停下来读清楚，还是先沿任务走，出来再看？', 'HAUNT LORE QUEST',
         [('读清楚，想知道这地方在故事里发生过什么', 's'), ('先去完成这条任务，出来再把那段补上', 'q')]),
    ]),
    ('还想回到家园哪里', '用星界投射、哥特外观和魔宠工作台分别回想。', [
        ('第一次从空中看见自己搭好的屋子，你更记得整体样子，还是终于能把房间一起规划？', 'PC HOME ART',
         [('整体样子，从上面看才发现屋顶很好看', 'a'), ('房间有了安排，回来用时顺手了很多', 'y')]),
        ('哥特组件刚放进家园那会儿，你最喜欢的是新窗新顶变了风格，还是旧房子又有了点新用法？', 'HAUNT PC HOME',
         [('风格，门窗放好后就想绕房子看一圈', 'a'), ('新用法，旧屋在熟悉的地方还能继续住', 'h')]),
        ('看到魔宠在工作台等你时，更记得东西慢慢做出来，还是每趟回家时总能看见它？', 'PC HOME DVIDEO',
         [('东西做出来，家园慢慢能分担原来要手动做的事', 'y'), ('看见它，回来时最先绕过去看伙伴在不在', 'o')]),
    ]),
    ('最记得哪次魔宠联结', '野外外观、互动回应和魔宠成长可分别回顾。', [
        ('碰到过南瓜模样的 Pumpaling 后，你最记得它长什么样，还是支起精神去找新魔宠的那一趟？', 'HAUNT PETS',
         [('模样，小南瓜的外形让我一下就记住了', 'a'), ('那趟找伙伴，走过的地方比预想的多', 'w')]),
        ('魔宠有时会回应抚摸。你更记得这下互动，还是后来把新伙伴一点点养出了能力？', 'DORMANT DVIDEO PC',
         [('记得它的动作，像真的在回应我', 'o'), ('记得它学会能帮忙，养成的进度一下看得见', 'g')]),
        ('第一次给 Scrappy 选元素时，你更想再看不同造型，还是同一只陪你试过的一堆组合？', 'DORMANT DVIDEO',
         [('造型，想把其他元素的样子也看全', 'c'), ('搭配，围着一只伙伴也能试好几套法术', 'b')]),
    ]),
    ('第一次到巫塔的记忆', '回忆飞行、插钥匙和第一段新同学故事。', [
        ('第一次骑扫帚看到巫塔，你更记得远处的塔终于靠近，还是自己第一次能自由选飞过去的路？', 'RUN QUEST ART',
         [('那座塔，从地面看和飞到旁边完全不一样', 'a'), ('自由飞，原来地图上还能这样选一个方向', 'w')]),
        ('把第一把钥匙放上巫塔时，你最记得终于解开这一步，还是找到回家办法的故事向前了？', 'RUN QUEST PC',
         [('解开了，这一段最后总算做成了一件事', 'g'), ('回家的故事，等着看大家后来怎么出去', 's')]),
        ('沿路读过一篇日记或巫团记录。你更记得里面那个人说了什么，还是自己在哪里绕路找到它？', 'LORE ART QUEST',
         [('人物说的话，读完才觉得这地方有人来过', 's'), ('找到的那段路，本来没计划去却看到了东西', 'w')]),
    ]),
    ('这趟成长哪里最明白', '看实装的灵光能、魔符与分类整理的体验。', [
        ('灵光能点下第一项让你能继续探索的能力后，你更记得能到新地方，还是先前故意留点终于有了用？', 'PC QUEST HOME',
         [('能去新地方，一下多了几块很想自己去看的地方', 'w'), ('留点派上用场，想到下一步就知道先开哪个', 'y')]),
        ('第一次装上魔符、看见同一个法术变了，你是更关注可见的效果，还是想接着试另一种组合？', 'DORMANT DVIDEO PC',
         [('效果，看到画面变化才真的懂自己装了什么', 'f'), ('想接着试，觉得其他空格也有很多搭法', 'b')]),
        ('给几口箱子做过排序以后，让你最满意的是找东西快了，还是收来的那些东西一眼就能看全？', 'HAUNT HOME',
         [('找得快，这样回家准备下一趟不会来回翻', 'y'), ('能看全，原来已经带回了这么多不同东西', 'c')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按《巫塔战记》Steam Windows 公开抢先体验的真实游戏内经历选择。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.witchspire', '巫塔战记', ['steam-2679100'],
    'Envar Games Steam Windows 公开抢先体验（沉睡之力后，public 26560910）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('覆盖基础故事、飞行、基地、魔宠、闹鬼魔法和沉睡之力已实装的本体内容。',
           '未开放的冬季地图、第五把钥匙、图鉴、宠物展示位和实验分支均不设题。',
           '选择适用的单人场景；旧档题按官方说明区分旧装备与新工作台。'),
)]
