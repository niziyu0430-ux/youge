"""Mario Golf: Super Rush, the original Nintendo Switch game."""

from question_authoring import SIGNALS


GUIDE = 'https://www.guiasnintendo.com/2c-switch/mario-golf-super-rush/guia-mario-golf-super-rush'
UPDATE = 'https://en-americas-support.nintendo.com/app/answers/detail/a_id/55654/'


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'MGSR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('CN', '任天堂香港简中 · 正式发行名',
           'https://www.nintendo.com/hk/topics/article/a_210518_01_sc.html',
           '简中正式名《马力欧高尔夫 超级冲冲冲》，支持体感和快速高尔夫。',
           '简中用名来自任天堂香港。', 'publisher_press'),
    source('HK', '任天堂香港 eShop · Switch 游戏与繁中名',
           'https://ec.nintendo.com/HK/zh/titles/70010000038625',
           '2021 年发行的 Nintendo Switch 原生游戏，香港繁中《瑪利歐高爾夫 超級衝衝衝》。',
           '题库按本体及正式补丁编写。'),
    source('LOCAL', '任天堂支援 · 同机轮流、同时游玩及体感',
           'https://en-americas-support.nintendo.com/app/answers/detail/a_id/55653/p/897/c/950',
           '标准高尔夫同机轮流最多四人可共享控制器；同机同时模式最多两名人类玩家。选好按键或体感后可设规则、角色和球场。',
           '体感必须配独立连接的 Joy-Con。本地同机不依赖 NSO。', 'official_support'),
    source('MODES', '任天堂香港 · 快速高尔夫体力、冲刺及球洞争夺赛',
           'https://www.nintendo.com/hk/switch/at9ha/mode/index.html',
           '快速高尔夫击球后跑向落点，冲刺耗体力；球洞争夺赛有九洞、香蕉、汪汪和咚咚。',
           '只描述游戏角色、道具和体力。'),
    source('SPEED', '任天堂西班牙 · 快速赛的积分、总用时与手柄',
           f'{GUIDE}/golf-rapido.html',
           '每洞名次换积分或比较总用时可以在快速赛选定；可调人类与电脑人数、球洞数。有虚拟体力与角色动作。',
           '在个人单机或同机支持的设置下作答。', 'official_support'),
    source('BATTLE', '任天堂西班牙 · 球洞消失与球场布局',
           f'{GUIDE}/batalla-golf.html',
           '九洞中先占三洞获胜；先有人进洞它才消失。同机最多两人，对局可加电脑；有标准和技术布局与特别事件开关。',
           '同一未占洞可以多人同时争夺。', 'official_support'),
    source('MII', '任天堂日本 · 自建 Mii 与冒险成长',
           'https://www.nintendo.com/jp/switch/at9ha/adventure/index.html',
           'Mii 做练习、比赛得经验，可自由分配点数，和居民互动并将培养后的 Mii 带到普通对局。',
           '涉及的剧情以自己走到的节点为准。'),
    source('WATCH', '任天堂西班牙 · 会所与智能手表',
           f'{GUIDE}/paso1-mi-reloj-inteligente.html',
           '从宿舍前往会所的途中可以与居民交谈；会长给的手表收纳徽章和成绩。升级可选体力、控制、速度等属性。',
           '对话和检查手表按对应剧情已经开放。', 'official_support'),
    source('XC', '任天堂西班牙 · 岩湖冒险练习、三洞和六洞',
           f'{GUIDE}/paso7-a-lomos-viento.html',
           '岩湖会所可继续练习或报名；打过三洞后有六洞 XC 赛，六洞可任意排序。',
           '六洞布局假设已走到这一冒险节点，避免使用改过的杆数上限。', 'official_support'),
    source('FOREST', '任天堂西班牙 · 林中会所的居民、雨和练习',
           f'{GUIDE}/paso14-un-club-en-el-bosque.html',
           '到林中会所时两位绿色奇诺比奥接待；用银徽章通过并可参加三洞练习。林地有雨和大风。',
           '中文球场的地点描述用于指认，游戏英文 Wildweather Woods。', 'official_support'),
    source('ENDING', '任天堂西班牙 · 雪之王和解冻结尾',
           f'{GUIDE}/paso24-frente-al-rey-de-las-nieves.html',
           '冒险终盘由 Mii 在圆形场地面对雪之王，胜利后有冰冻地区融化的结尾情节。',
           '情节回顾不提供任何实际动作流程。', 'official_support'),
    source('COURSES', '任天堂 · 标准本体球场、角色及常驻新增场地',
           'https://mariogolf.nintendo.com/characters-courses/',
           'Bonny Greens 起伏丘陵、Ridgerock Lake 风口岩壁、Balmy Dunes 沙丘、Wildweather Woods 林中雨地、New Donk City 城市街区。',
           '自由选场基于已经解锁的球场。'),
    source('YOSHI', '任天堂东南亚 · 乡村俱乐部、耀西大蛋冲刺',
           'https://www.nintendo.com/sg/switch/at9h/index.html',
           '冒险从 Bonny Greens 乡村俱乐部起步；耀西的特殊冲刺使用大蛋，供综观快速赛动作。',
           '只问本体虚构动画。'),
    source('MATCH', '任天堂西班牙 · 可选洞数、起点及成绩',
           f'{GUIDE}/recorridos.html',
           '标准球场可选三、六、九或十八洞及起点，在单人或自由赛达到相应条件后开放更多基础场地。',
           '提及场地时默认已开放；缩短洞数不等于修改过往纪录。', 'official_support'),
    source('STATS', '任天堂西班牙 · 统计中按角色、场地和挑战看纪录',
           f'{GUIDE}/estadisticas.html',
           '主页统计按角色、个人计时、个人计分和球场组织；出过场才有数据，可看已玩 Mii。',
           '和 4.0 加入的 Medals 奖牌菜单是两个入口。', 'official_support'),
    source('SOLO', '任天堂 · 单人计分、计时和三种多人玩法',
           'https://mariogolf.nintendo.com/how-to-play/',
           '单人挑战含 Score Attack 和 Time Attack；讲解标准、快速和球洞争夺模式。',
           '都以游戏内纪录和方式为准，未要求实物动作。'),
    source('PATCH', '任天堂支援 · 1.1、2.0 与 3.0 的家用更新', UPDATE,
           '1.1 增加球洞争夺赛事件开关及火焰兄弟练习。2.0 增加暂停退出回选人/选场及球杆套组进度显示。3.0 可选电脑难度。',
           '仅采用已安装的常驻功能。暂停回选场或选人会退出当前比赛。', 'official_support'),
    source('TARGET', '任天堂支援 · 4.0 的打靶、两杆入洞与奖牌', UPDATE,
           '五球轮流的打靶比赛中，得分区域在重置前不能再得分；单人目标是三次打空以前累计分数。两杆入洞要求先上果岭再进洞。主页有挑战奖牌。',
           'Target、One-On One-Putt 和奖牌属于 4.0 常驻功能。', 'official_support'),
    source('NEW', '任天堂支援 · 新增球场的实装布局与可选人物', UPDATE,
           '高楼市、Shelltop Sanctuary 两套布局；后者有游过的泡泡鱼，单人两杆入洞另有指定球杆的 Special。All-Star Summit 有人物图案与云朵。害羞家伙、花毛毛亦已实装。',
           '只描述 2.0、4.0 已安装的球场或人物，不取限时配色。', 'official_support'),
]


GROUPS = [
    ('先会见谁、先检查什么', '冒险开局的找路、登记与练习。', [
        ('会所红箭头与路边居民', 'Mii 刚出宿舍，红箭头指向会所。你先去登记，还是和路边的人聊聊？',
         [('先去会所，想早点知道第一场是什么', 'f'), ('先聊两句，想知道这里住着谁', 's')], 'MII WATCH'),
        ('领到手表要不要翻一下', '会长刚给你智能手表。你先翻一眼成绩那页，还是出门去练习场？',
         [('开手表，先认认以后到哪看成绩', 'navigation_information_review'), ('去练习场，打上一球更容易知道哪里不懂', 't')], 'WATCH MII'),
        ('教练的两种练习', '练习场的火焰兄弟能开练习。你先选开球挑战，还是推杆挑战？',
         [('开球，想看看刚会玩的第一下能到哪', 'i'), ('推杆，先把到洞口那几下弄熟', 't')], 'PATCH MII'),
    ]),
    ('自己培养还是用现成角色', '角色进度、自己的 Mii 和已有套杆。', [
        ('升级分给体力或控制', '冒险的 Mii 升级了。你把手里的点数先加体力，还是加控制？',
         [('体力，追球时想多一点余地', 'pace_flexible'), ('控制，想把已经会的打法打得更稳', 't')], 'WATCH MII MODES'),
        ('自己的 Mii 和耀西', '想开本地快速赛。你用冒险养出来的 Mii，还是换会上大蛋的耀西？',
         [('用 Mii，想看自己一路加点的结果', 'p'), ('选耀西，看他顶着大蛋跑一圈', 'a')], 'MII YOSHI LOCAL'),
        ('试新套手感还是留标准杆', '选人时，你常用的角色刚解锁星级球杆。下场试新套，还是先留原来的？',
         [('试星级套装，想知道同一角色会有什么变化', 'i'), ('留原套装，下一局想按已经熟悉的手感来', 't')], 'PATCH SPEED'),
    ]),
    ('本地这一场怎么开', '人数、时长、体感或按键的实际选择。', [
        ('同机轮流与同时开球', '两个人用同一台 Switch、两个手柄。标准模式选轮流打，还是同时打？',
         [('轮流，能腾出空看对方刚才那球', 'b'), ('同时，想边打自己的边看比分追上来', 'o')], 'LOCAL SOLO'),
        ('丘陵三洞和九洞', 'Bonny Greens 已经开放。今晚想先打丘陵三洞，还是留时间打九洞？',
         [('三洞，轻轻松松打完正好', 'pace_flexible'), ('九洞，想多走一段再看总成绩', 'f')], 'MATCH COURSES'),
        ('准备好 Joy-Con 后选哪种控制', 'Joy-Con 装备齐了。这场标准赛改用体感，还是留按键？',
         [('试体感，想知道和按键玩起来差多少', 'i'), ('用按键，把注意力留在球场里', 't')], 'CN LOCAL SPEED'),
    ]),
    ('快速赛怎么分配注意力', '计分目标、回体力道具和同屏节奏。', [
        ('按名次计分和累计用时', '快速高尔夫能按每洞名次计分，也能比总用时。你们今晚怎么比？',
         [('按名次，每到一个洞都想重新比一轮', 'o'), ('比总用时，想看整场积下来快了多少', 'game_recording')], 'SPEED'),
        ('低体力时绕心形道具', '快速赛跑到一半，球在前面，心形道具在旁边。你顺路绕过去吗？',
         [('绕去拿，想给后面的跑动留点体力', 'management_status_review'), ('先去球边，想一口气接上下一杆', 't')], 'MODES PATCH SPEED'),
        ('体力剩一点的时候', '快速赛还剩一点体力，球落在不远处。你用掉这段冲刺，还是正常跑过去？',
         [('现在冲，想看看能不能赶在对手前面到', 'o'), ('正常跑，想留体力应付下一段', 'management_status_review')], 'MODES SPEED'),
    ]),
    ('一座场馆先占三洞', '九洞占领、比赛事件与同模式的两个布局。', [
        ('两个未占洞', '争夺赛里，近洞还没被占，但有人也奔它去。你跟过去，还是去另一洞？',
         [('去近洞，想体验两个人抢同一洞的紧张', 'o'), ('换一洞，先走一条没人挤的路线', 'r')], 'BATTLE'),
        ('争夺赛事件开或关', '球洞争夺赛开打前，朋友问要不要开定时事件。你选哪边？',
         [('打开，想看看这轮会突然变出什么', 'i'), ('关掉，想比较谁更熟这张场馆', 't')], 'BATTLE PATCH'),
        ('两种争夺球场布局', '换场地时，两种争夺赛布局都能选。继续较简单的，还是试技术布局？',
         [('留简单布局，想赶快和大家把下一局接上', 'b'), ('试技术布局，想看球洞换了位置之后怎么跑', 'w')], 'BATTLE'),
    ]),
    ('一个人留成绩', '4.0 的打靶和两杆入洞用同一套可替换题。', [
        ('打靶得分圈已经被占', '打靶赛里，朋友拿了内圈分。你试另一个空圈，还是瞄新出现的高分目标？',
         [('打空圈，先把眼前还能拿的分收下', 'management_status_review'), ('试新目标，想看看它能不能改写这轮比分', 'i')], 'TARGET'),
        ('单人打靶复赛或两杆入洞', '单人打靶第三次落空，结束了。你重开再攒分，还是换两杆入洞？',
         [('再开一轮，想把刚才漏的几分找回来', 'game_recording'), ('换两杆入洞，想换个明确的小目标', 'pace_flexible')], 'TARGET'),
        ('Shelltop 普通与指定杆', 'Shelltop 的两杆入洞，能选普通布局或指定球杆的特别级。你先试哪边？',
         [('先打普通布局，想熟悉这一片短洞', 't'), ('选特别级，想看游戏指定的杆玩起来什么样', 'i')], 'TARGET NEW'),
    ]),
    ('冒险走到下个活动', '把地形、自由洞序和原生课题选到前台。', [
        ('岩湖三洞后回会所', '岩湖三洞过了。回到会所，你先报正式 XC，还是选练习轮多走一遍？',
         [('报名，想接着看看正式赛会多出什么', 'i'), ('先练习，还有一段地形想跑熟再走', 't')], 'XC'),
        ('六洞比赛选择首洞', '岩湖六洞赛开场，球洞能自己排。你从近处打起，还是先去想试的高处？',
         [('先打近洞，走完一段再看离哪个更近', 'management_status_review'), ('先去高处，想试试从那边开始会怎么看整片岩湖', 'w')], 'XC COURSES'),
        ('带银徽章刚进林中会所', '银徽章让你进了林中会所。你先走进报名处，还是在喷泉边看一圈？',
         [('先报名，想早点试试雨里打的三洞', 't'), ('先看看，刚见到的绿衣奇诺比奥让我想多逛一下', 'w')], 'FOREST'),
    ]),
    ('暂停和主菜单下一页', '区分换人、换场、电脑难度与主页进度。', [
        ('暂停退出回选人或选场', '试打时你决定重开。暂停页能退回选人或选场，你先换哪一个？',
         [('换人，想留同一个球场换个角色对照', 'i'), ('换场，想用同一个人多认一张地图', 'w')], 'PATCH'),
        ('电脑对手低档或最高档', '本地开标准赛，你想先和初级电脑同场，还是直接选最高档？',
         [('初级，想慢一点看懂这一串画面', 'pace_flexible'), ('最高档，想知道这局比分能追到哪里', 'o')], 'LOCAL PATCH'),
        ('主菜单查奖牌或按球场的成绩', '刚打完一轮，回到主菜单。你先看奖牌解了哪些，还是看球场统计？',
         [('奖牌，想知道还有哪些挑战没碰过', 'c'), ('球场统计，想把这轮和以前的成绩比一下', 'game_recording')], 'STATS TARGET'),
    ]),
    ('Mii 的冒险留住了什么', '会所开场、森林接待和终盘剧情画面。', [
        ('新手会所和暴雨森林', '想到 Mii 的冒险，你先记得第一次走进乡村会所，还是森林那场雨？',
         [('乡村会所，像看着自己的人物头一回报到', 's'), ('森林的雨，特别记得路和球场突然变了样', 'a')], 'YOSHI MII FOREST'),
        ('智能手表与银徽章的两个时刻', '哪一刻更像 Mii 真正出师了？拿到成绩手表，还是戴银徽章进新球场？',
         [('戴银徽章，终于能进前面一直走不到的地方', 'w'), ('拿到手表，从那次起觉得这些成绩都记在我的名字下', 'p')], 'WATCH FOREST'),
        ('雪之王场地和解冻', '通关后提起雪之王，你更记得他所在的圆形场地，还是冰开始化的结尾？',
         [('圆形场地，最记得那片雪出现在眼前', 'a'), ('解冻，那时才觉得这一段冒险真的走完了', 's')], 'ENDING'),
    ]),
    ('球场更像哪张明信片', '原版景物和更新景物的视觉记忆。', [
        ('岩湖与沙丘', '只留一张球场画面，你留岩湖的陡崖，还是 Balmy Dunes 的沙丘？',
         [('岩湖，喜欢站在高处一眼看见好几层地形', 'w'), ('沙丘，记得整座球场铺开的颜色', 'a')], 'COURSES XC'),
        ('林地到城市街区', '哪张球场让你第一眼就觉得和前面不一样？有大雨的森林，还是高楼市？',
         [('森林，雨一落下来，熟悉的比赛就换了一种气氛', 'a'), ('高楼市，想不到这些熟悉的街道还能摆球洞', 'i')], 'COURSES FOREST NEW'),
        ('鱼群还是云朵与方砖', '玩过两张更新球场，你先想起 Shelltop 的泡泡鱼，还是 All-Star Summit 的云？',
         [('泡泡鱼，看它们穿过短洞的画面最有印象', 'a'), ('星峰的云，最先想知道踩上去会到哪边', 'w')], 'NEW'),
    ]),
    ('一块屏幕上什么最有意思', '回顾同机交流、对手动向与达成赛果。', [
        ('轮流传手柄与同时打', '本地玩过两种节奏。你更记得轮流递手柄，还是两人分屏一起看球落地？',
         [('递手柄，大家有空聊刚才每个人打出来的球', 'b'), ('同时打，最记得一抬眼发现对面比我先走', 'o')], 'LOCAL'),
        ('同一洞争到最后与整个赛况', '一起打争夺赛，哪一幕你们赛后还在聊？同一个球洞的那几下，还是先占第三洞时？',
         [('同一个洞，那个时候谁都看着同一处', 'b'), ('第三洞，记得是谁最后从后面追上来的', 'o')], 'BATTLE'),
        ('普通角色动画与更新角色动画', '快速赛里哪个画面让你们更想再看一回？耀西的大蛋，还是害羞家伙被飞行伙伴带起来？',
         [('耀西，突然冒出一颗大蛋有点好笑', 'a'), ('害羞家伙，当时大家都没想到会这样飞起来', 'i')], 'YOSHI NEW'),
    ]),
    ('哪份成绩愿意多看一次', '回顾自己进步、套装里程碑与模式差异。', [
        ('短洞两杆与打靶落点', '单人挑战里哪次玩得更痛快？有一洞真用两杆打完，还是打靶终于中了高分区？',
         [('两杆打完，平常断在第二杆，这次接上了', 't'), ('中了高分区，那回差一点就空了，结果分数跳得很高', 'i')], 'TARGET'),
        ('选人进度与自己的成绩', '回想常用角色练熟那阵，你更记得星级杆的进度满了，还是统计页里时间变短了？',
         [('星级球杆，对选人页一点点增加的数字有印象', 'c'), ('用时缩短，喜欢清楚看出同一球场快了多久', 'game_recording')], 'PATCH SPEED STATS'),
        ('得分挑战和计时挑战', '单人打同一座场地，哪种纪录刷新更有满足感？计分变好，还是计时变快？',
         [('计分，想记住哪一个洞终于没有多出那一杆', 't'), ('计时，想看这一圈怎样顺成一个更快的总成绩', 'game_recording')], 'SOLO STATS'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MGSRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'MGSR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary='以本人玩过的 Switch 本体、在同一主机上的本地设定及已装版本为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='mariogolfsuperrushswitch', title='马力欧高尔夫 超级冲冲冲',
    game_ids=['mario-golf-super-rush'],
    scope='2021 Nintendo Switch 本体的 Mii 冒险、本地标准/快速/争夺赛、常驻新增球场和单人挑战。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        '简中正式名《马力欧高尔夫 超级冲冲冲》，香港繁中《瑪利歐高爾夫 超級衝衝衝》，英文 Mario Golf: Super Rush。',
        '本地题取同机或本人单人模式。体感需外接 Joy-Con，标准轮流和同时游玩的支持人数不同；不采用在线段位和限时配色。',
        '打靶、两杆入洞、奖牌和部分球场注明以本人安装的 4.0 等正式更新为准；以剧情实际体验换题。',
        '每次 12 道专属、每道两道替换，另有 4 道通用及最多 2 道补问。',
    ],
    modes=[dict(id='default', label='马力欧高尔夫 超级冲冲冲 · Nintendo Switch', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
