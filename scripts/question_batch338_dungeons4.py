from question_authoring import SIGNALS, pack


PREFIX = 'D41643310'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'Kalypso 官方简中 Windows 本体', 'https://store.steampowered.com/app/1643310/Dungeons_4/?l=schinese', 'developer', '中文名《地下城4》、达莉娅、简中界面和配音、正式地图编辑器及本体范围。', '排除豪华版附送地图、皮肤和付费 DLC。'),
    reference('BUILD', 'Steam Windows public 23118247', 'https://steamdb.info/app/1643310/depots/', 'store_build_history', '2026-06-08 Windows public 23118247、简中数据包。', '只用本体正式分支。'),
    reference('FAQ', 'Kalypso 本体常见问题', 'https://www.kalypsomedia.com/post/dungeons-4-faq-1', 'developer', '本体二十关、达莉娅三个关前技能位、咕咕鸡发薪技能、地下地图和地表。', '只用本体技能和关卡。'),
    reference('NEW', 'Kalypso 更新 1.11', 'https://www.kalypsomedia.com/post/dungeons-4-update-1-11-1', 'developer', 'Windows 1.11 本体更新。', '不借用公告中提到的付费地图。'),
    reference('EDITOR', 'Kalypso 正式更新 1.5', 'https://www.kalypsomedia.com/post/dungeons-4-update-1-5-1', 'developer', '地图编辑器正式开放，可附身鼻涕精并用第一视角看地下城。', '只用免费本体功能。'),
    reference('EDPLAY', 'PC 地图编辑器实录', 'https://www.youtube.com/watch?v=Yx9hcHZKCE8', 'firsthand_gameplay', '新图名称、地下城大小、测试设置和人物摆放。', '单人编辑，不用脚本、上传或改存档。'),
    reference('EDTOOL', 'Kalypso 编辑器实际界面教程', 'https://www.youtube.com/watch?list=PLlQXYwoUl2OdDpETh5QQXa4FleJP2h3wQ&v=dKhqcL1cFjk', 'developer', '地表和地下地块、画笔、测试与地图布局工具。', '只用免费版编辑和测试。'),
    reference('PERKPATCH', 'Kalypso 官方本体遭遇战新增技能公告', 'https://store.steampowered.com/news/posts/?enddate=1701695682&feed=steam_community_announcements', 'developer', '一批可在本体遭遇战解锁的达莉娅技能，以及各本体章节。', '只沿用已实现的奖励。'),
    reference('INTRO', 'Kalypso 本体发售实机和人物说明', 'https://www.youtube.com/watch?v=nXMc7NEnUfA', 'developer', 'Gorgu、达莉娅、旁白、地下城规模和三个可研究派系。', '只用本体过场。'),
    reference('PLAY', '本体二十关逐关 PC 实玩', 'https://gameslikefinder.com/article/dungeons-4-walkthrough/', 'firsthand_gameplay', '新手关、达莉娅暂缺、后续三族解锁以及 Gorgu 和塔诺斯的剧情。', '只用关名、地图变动、人物与管理。'),
    reference('ACH', 'Steam 本体成就与章节校对', 'https://steamcommunity.com/stats/1643310/achievements/', 'developer', '本体出生、地下城领主 Gorgu、The Rune Sockets of Finitude 第一部分三项派系研究等级。', '只用本体非战斗达成目标。'),
    reference('VISUAL', 'Kalypso 1.4 的 UI 和视觉设置更新', 'https://store.steampowered.com/news/posts/?enddate=1710767896&feed=steam_community_announcements', 'developer', '可以在设置里隐藏恐怖之手。', '仅以第一方已上线公告核实。'),
    reference('UI', '简中 PC 实玩：分配鼻涕精', 'https://www.3dmgame.com/gl/3915136_3.html', 'firsthand_gameplay', '鼻涕精可自主工作，也可由鼠标手工分配到建筑或工地。', '只问建筑和收集，避开其他操作。'),
    reference('CNRESEARCH', '简中 PC 实玩：地下城研究名称与房间', 'https://www.3dmgame.com/gl/3916284.html', 'firsthand_gameplay', '四研究页、咕咕鸡厂、窝点、金库、魔力、工坊、酿酒坊和亡灵舞池。', '只采用简中界面与生产用途。'),
    reference('TREASURY', '简中 PC 实玩：金库面板', 'https://www.3dmgame.com/gl/3916284_3.html', 'firsthand_gameplay', '金币存放、邻近金矿可提升开采的游戏设定。', '不用实玩数值。'),
    reference('FOOD', '简中 PC 实玩：咕咕鸡厂面板', 'https://www.3dmgame.com/gl/3916284_4.html', 'firsthand_gameplay', '咕咕鸡厂供食，可用研究扩张。', '只用虚构生产。'),
    reference('PARTY', '简中 PC 实玩：地下房间与旁白', 'https://www.3dmgame.com/score/3743111.html', 'firsthand_gameplay', '达莉娅、中文旁白、咕咕鸡、魔力浴场和亡灵舞池的日常画面。', '只问卡通式经营及剧情。'),
    reference('ROOMS', 'PC 本体实玩：建筑、派系和需求', 'https://www.gamescreed.com/reviews/dungeons-4-pc-review/', 'firsthand_gameplay', '金库、咕咕鸡厂、酒、部落休息、恶魔娱乐、亡灵舞池和资源。', '排除战术和特殊扩展。'),
    reference('COMPANIONS', 'Steam 本体地下城生产与需求实录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3573759522', 'firsthand_gameplay', '部落酿酒和竞技场，鼻涕精维护设施，效能和多个工作点。', '只用奇幻房间、暂停与图标。'),
    reference('TOOLS', 'Steam 本体实玩：工坊和三族房间', 'https://steamcommunity.com/app/1643310/discussions/1/4033600999068990540/', 'firsthand_gameplay', '巫毒工坊的药水研究、小鼻涕精造工具、不同派系设施的区别。', '只用虚构生产物，不混三代房间。'),
]


SLOTS = [
    ('先走战役还是单独建一局', '围绕本体选图、教学与非线性重玩决定。', [
        ('第一次开《地下城4》，你跟旁白玩战役前几关，还是先开一张单人遭遇战试造房间？', 'STEAM FAQ INTRO',
         [('跟战役，想先知道达莉娅怎么来的', 's'), ('开遭遇战，想把几个房间先挨个点一遍', 'i')]),
        ('第二关还只有部落。你先跟着把地下城基本房间都建一遍，还是满足本关要求后尽快往下走？', 'PLAY CNRESEARCH',
         [('多待一会儿，想把金库和窝点这些用途弄懂', 'g'), ('先往下走，想看看下一关会开放什么', 'f')]),
        ('本体更新加了遭遇战解锁的达莉娅技能。你先在可开的图里解锁一个，还是把故事往下一章推？', 'PERKPATCH FAQ',
         [('先解锁，想给她下一张图多一种搭法', 'b'), ('先推故事，正停在自己好奇的那一段', 's')]),
    ]),
    ('鼻涕精现在先去哪', '用手工安排、自主工作、研究和附身区分具体取舍。', [
        ('金库旁边等着挖，另一头新房间也缺人。你手动把空闲鼻涕精分到两处，还是让它们自己接任务？', 'UI TREASURY COMPANIONS',
         [('自己分，这两处我有想好的先后顺序', 'r'), ('让它们自己来，我想留时间先看其他房间', 'f')]),
        ('邪恶值只够一项研究。你先升鼻涕精，把杂活做快些，还是先开眼下缺的一种房间？', 'CNRESEARCH COMPANIONS FAQ',
         [('先升鼻涕精，好几个地方已经等它们做事', 'g'), ('先开房间，发展卡在这个功能上了', 'q')]),
        ('试解锁了附身鼻涕精的法术。它经过刚建好的地道时，你想跟进去看一眼，还是继续用俯视角安排新房间？', 'EDITOR UI',
         [('附身进去，想看看自己挖的路在里面有多高', 'w'), ('保持俯视，几间没标记的房还在等我', 'q')]),
    ]),
    ('这笔金币怎么用', '用本体金库、咕咕鸡和领薪资源做三种开支选择。', [
        ('旧金库快满了，附近又发现一片金矿。你先扩旧金库，还是在新矿边单独做一间？', 'TREASURY ROOMS UI',
         [('扩旧库，钱放在一起更好找', 't'), ('在新矿旁做一间，想让新区域也能自己运转', 'g')]),
        ('下次发金币工资快到了。你等大家领完再建工坊，还是现在先把金币花在最缺的房间格上？', 'FAQ ROOMS COMPANIONS',
         [('先预留工资，这次不想又看到欠薪提醒', 'y'), ('先开房间，眼下最想把工坊或窝点办好', 'f')]),
        ('已经装了咕咕鸡代替金币发薪的技能。你多扩咕咕鸡厂来供应日常，还是保留现在的规模先建其他房间？', 'FAQ FOOD COMPANIONS',
         [('扩咕咕鸡厂，吃饭和工资都得算进去', 'g'), ('先建别的，这块地早就给另一个房间留好了', 'b')]),
    ]),
    ('给手下先补哪间房', '用三派需求、存储和金币限定问具体房间投入。', [
        ('部落这边已经有几张床。你先多挖一块窝点，还是给开始要喝酒的成员把酿酒坊补上？', 'ROOMS CNRESEARCH COMPANIONS',
         [('多挖窝点，想让新来的有空床', 'o'), ('补酿酒坊，先照顾已经在这里待很久的成员', 't')]),
        ('开了恶魔页后，石壁外还只够挖一个房间。你先做能装魔力的奥法密室，还是先加一间恶魔娱乐室？', 'CNRESEARCH PARTY ROOMS',
         [('做奥法密室，想先把魔力收进来', 'q'), ('做娱乐室，想看看恶魔平时怎么休息', 'o')]),
        ('亡灵舞池已经塞得很满，附近的金库也快放不下。你先扩舞池，还是多留几格储存金币？', 'CNRESEARCH TREASURY PARTY',
         [('扩舞池，想让这群老住户有好一点的房间', 'o'), ('扩金库，后面还有几处等着金币', 'g')]),
    ]),
    ('邪恶值先投去哪一页', '从地下城总研究和三个本体派系的生产面板安排取舍。', [
        ('三派都能研究之后，邪恶值只够开一页新选项。你先沿用已经熟悉的部落，还是试亡灵那一栏？', 'STEAM FAQ CNRESEARCH',
         [('投部落，前几关认识的成员想继续用', 't'), ('试亡灵，想看它会带来哪些新房间', 'i')]),
        ('部落研究能开巫毒工坊的药水，也能继续开酿酒坊功能。你现在先补哪一项？', 'TOOLS CNRESEARCH COMPANIONS',
         [('先开药水，想看看鼻涕精会做出什么', 'w'), ('先补酿酒，眼下的成员已经开始要这一项', 'q')]),
        ('本体“符文插槽”第一部分可以把三派研究都做到十级。你补落后的一派，还是先把常用那派升满？', 'ACH PLAY CNRESEARCH',
         [('补落后那派，三个进度我想一起往前推', 'r'), ('先做满常用的，想先看到那一栏完成', 'f')]),
    ]),
    ('达莉娅的三个位置怎么留', '使用开关前技能位、本体技能效率与新关阶段。', [
        ('达莉娅进关前只能带三个技能。新拿到一个研究类技能，你拿它换掉旧的，还是带熟悉的一套试这张图？', 'FAQ PERKPATCH PLAY',
         [('换上新的，看这关开研究能不能更从容', 'i'), ('留原来那套，想先看看在新地图上用起来怎样', 't')]),
        ('要重玩一关本体地图。你给达莉娅装咕咕鸡发薪的技能，还是把这一格留给成长加成？', 'FAQ PLAY CNRESEARCH',
         [('带咕咕鸡发薪，想试试金库的压力会不会小点', 'b'), ('带成长加成，想看这一关她会升到哪', 'g')]),
        ('下一关已经到技能选择页。原先的三个技能都在，你先看关卡简报再定，还是照原配置直接进去？', 'FAQ PLAY',
         [('先看简报，想知道这关重点变了没有', 'p'), ('照原配置进去，上次挑的几个我还没玩够', 't')]),
    ]),
    ('地上地下怎么分注意力', '用真实双层地图视角和剧情时点问先后。', [
        ('达莉娅从地表回来时，地下几间房刚完工。你先看她那边的新目标，还是先确认地下房间用起来了？', 'STEAM FAQ PLAY',
         [('看新目标，想先摸清地面上新出现的事', 'w'), ('看房间，想确认这次终于能用上它们', 'g')]),
        ('第一次看到本体地表被邪恶染色。你停在地表看看边界变到哪，还是切回地下看看自己的房间？', 'FAQ INTRO STEAM',
         [('看地表，想把变化前后看清楚', 'w'), ('切回地下，想弄清家里几件事做到了哪', 'g')]),
        ('战役里 Gorgu 有了自己的目标。你先读这段剧情的提示，还是先回去确认达莉娅旁边的房间状态？', 'PLAY INTRO ACH',
         [('读提示，我想先弄明白 Gorgu 这回要做什么', 's'), ('看房间，处理好后再跟着这一段故事', 'q')]),
    ]),
    ('自己做的地图先修哪', '用已正式开放的地图编辑与本地试玩选项替换。', [
        ('新建地图可以先定地下城的大小。你从容易一次逛完的小图做起，还是直接留一大块空间？', 'EDITOR EDTOOL EDPLAY',
         [('先做小图，想尽快从头到尾试一遍', 'f'), ('留大空间，有几间不同的房已经想好要放', 'b')]),
        ('编辑器里地表地形和地下地块都能画。开工时你先做地表河岸，还是先画地下房间？', 'EDITOR EDTOOL EDPLAY',
         [('先做河岸，想让第一眼看到的地表先成形', 'w'), ('先画地下，想先对上三个房间之间的路线', 'r')]),
        ('自己做的地图已经放好达莉娅，测试能启动。你现在试走一次，还是等周围景物画完再跑？', 'EDITOR EDPLAY',
         [('现在试玩，想知道初入这张图是什么感觉', 'i'), ('先画完景物，想让第一次测试看到完整样子', 'c')]),
    ]),
    ('哪段人物和旁白留得住', '回顾原版两个角色、旁白及早期过场。', [
        ('原篇最先让你记住的是达莉娅说话的样子，还是中文旁白给第一关起的调子？', 'STEAM FAQ INTRO PARTY',
         [('达莉娅，她说话时的表情我还记得', 'o'), ('中文旁白，那种语气一下就把世界讲活了', 's')]),
        ('Gorgu 吃东西的那段和后来以地下城领主亮相那刻，你更想重看哪一幕？', 'INTRO ACH PLAY',
         [('重看吃东西的时候，那会儿他还完全是个小家伙', 'o'), ('重看当领主那刻，想再看看他后来长成什么样', 's')]),
        ('前几关曾经有一段没有达莉娅。你更记得空下来的队伍位置，还是她终于又出现在关卡上？', 'PLAY PERKPATCH STEAM',
         [('记得她离开后，几个房间突然得自己管起来', 'g'), ('记得她回来，之前的几段故事终于接上', 's')]),
    ]),
    ('地下这几间房还想重看', '通过食物、生产和免费附身回顾游戏里的居住感。', [
        ('第一次把咕咕鸡厂养起来后，你记得最清的是那群鸡到处跑，还是部落终于有东西吃了？', 'FOOD PARTY ROOMS',
         [('记得鸡满地跑，管理面板旁边突然热闹起来', 'w'), ('记得终于吃得上，之前一直在为这项留地方', 'g')]),
        ('第一次开酿酒坊，你更记得鼻涕精开始动工，还是第一桶酒出现在房里？', 'CNRESEARCH COMPANIONS PARTY',
         [('记得鼻涕精，开工后观察了一阵它们忙什么', 'o'), ('记得第一桶，看到实物才觉得这间房建成了', 'b')]),
        ('用过附身鼻涕精后，你想再去看自己地下城的地道，还是回俯视角比较整张布局？', 'EDITOR EDTOOL',
         [('看地道，和从地图上看是两种感觉', 'w'), ('看整图，亲自走过才发现有些房摆得真顺', 'r')]),
    ]),
    ('你会怎么记住三个派系', '回想三派专用房间、研究项目和不同服务。', [
        ('恶魔的娱乐室和亡灵的舞池里，你更想回看哪间的住户在做什么？', 'CNRESEARCH PARTY ROOMS',
         [('恶魔娱乐室，还是好奇它们平时怎么休息', 'i'), ('亡灵舞池，看到跳舞的样子就会想起这一档', 's')]),
        ('三派研究都开出来以后，你更记得部落第一瓶巫毒药水，还是恶魔奥法密室第一次存进魔力？', 'TOOLS CNRESEARCH PARTY',
         [('记得药水，第一次终于看到工坊产出', 'b'), ('记得魔力，点开面板就能知道做到了哪一步', 'q')]),
        ('有过专养一个派系的档，你更想再看看那个派系的专用建筑，还是对照三派研究树里还有哪些没点过？', 'CNRESEARCH FAQ ROOMS',
         [('看专用房，名字和里面住的人我还记得', 't'), ('看研究树，想把另外两边没看过的功能补上', 'i')]),
    ]),
    ('哪部分值得再跑一轮', '用本体章节、恐怖之手及编辑器本地草稿回顾。', [
        ('本体通关后，你更想重开早期只有部落的教学关，还是回到后期三派都开放的关卡？', 'PLAY FAQ CNRESEARCH',
         [('重开早期，现在能看懂当时手忙脚乱的地方了', 't'), ('回后期，三派一起管还有搭配想试', 'i')]),
        ('试过隐藏恐怖之手后，你想再打开它找找开局的感觉，还是保留更干净的画面？', 'VISUAL UI PARTY',
         [('打开它，看到手伸进房间才像自己在管这里', 't'), ('继续隐藏，很容易看见格子里已经摆了什么', 'p')]),
        ('自己画过一张图后，你最想再找回第一版那几个房间，还是再跑一遍后来加过河道和地表的版本？', 'EDITOR EDPLAY EDTOOL',
         [('回看第一版，想知道最初的几个房间长什么样', 'c'), ('再跑后来的版，地表那一块是我最喜欢的', 'b')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《地下城4》正式本体及免费更新的体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.dungeons-4', '地下城4', ['steam-1643310'],
    'Steam Windows 本体及正式免费功能（public 23118247）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1643310，简中界面、字幕与配音。使用原篇战役、三个派系、单人遭遇战、鼻涕精附身和正式编辑器。',
           '存档、成长、角色和虚拟房间均以已实装本体功能为依据。',
           '付费扩展战役、黑暗精灵新派系和豪华版地图不在题库范围。'),
)]
