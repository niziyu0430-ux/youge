"""Original questions for the Windows standard edition of F1 Manager 2024."""

from question_authoring import SIGNALS

STORE = 'https://store.steampowered.com/app/2591280/?l=schinese'
NEWS = 'https://steamcommunity.com/app/2591280/allnews/'
F1 = 'https://corp.formula1.com/f1-manager-2024-out-now-with-new-create-a-team-mode/'
HANDS_ON = 'https://www.overtake.gg/news/f1-manager-2024-create-a-team-mechanical-failures-our-first-impressions.2105/'


def source(key, title, url, facts, limit, kind='developer'):
    return dict(id=f'F1M24_{key}', title=title, url=url, supports=facts, limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('PC', 'Steam 简中商店 · 正式 Windows 单人版', STORE,
           ['App 2591280 由 Frontier 开发，是经理系列 2024 独立作品', '支持简中界面、语音和字幕'],
           '使用正式本体与免费游戏更新，不使用附加涂装包、豪华版挑战或第三方工具。', 'official_store'),
    source('ORIGIN', 'Frontier 官方实机 · 自建车队和开局出身',
           'https://www.youtube.com/watch?v=gCxcL7arqoQ',
           ['自建第 11 支车队', '可选开局背景、车手、设施、车辆水平和游戏预算'],
           '只取实际可用的 Team Origins 开局选项。'),
    source('BRAND', 'F1 发行公告 · 自建车队外观和本体边界', F1,
           ['车队可自定义标志和涂装', '本体含 Create A Team、车手和职员心态、附属车手'],
           '公告分列豪华版的额外涂装和虚构重演，题目只使用本体。', 'official_product'),
    source('EDIT', 'Frontier 1.11 免费版 · 自建赛季、编辑车手和选执教队', NEWS,
           ['开新建队存档时可改十支对手的阵容和起始设施等', '可创建带名字、照片、国籍的新车手或职员',
            '配置完整赛季后，能选自建队或队列中的官方车队接管'],
           '只取 1.11 已实装的正篇；开局前编辑，不把任何第三方工具写成必要步骤。'),
    source('CAL', 'Frontier 1.11 免费版 · 赛历、冲刺和赛季预设', NEWS,
           ['新建自定义赛历可移动或移除站点、选哪些周末有冲刺；最低八站', '设好后可以保存赛季预设',
            '赛季末可保留当前赛历，也可选择部分或全随机'],
           '开局与休赛期界面的改动分开。'),
    source('AFF', 'F1 官方公告 · F2/F3 附属计划', F1,
           ['可签附属车手，在其他级别继续比赛同时由玩家车队培养'],
           '按游戏名单与可用岗位，不承诺自动晋升。', 'official_product'),
    source('FOCUS', 'Frontier 1.9 更新 · 车手培养重心和球探', NEWS,
           ['在本体车手、附属车手上可选自身培养、赛车研发或商业活动', '球探完成后有动态 Team Suitability 评分和理由',
            '合同传闻邮件会附已关注候选的球探信息'],
           '只讨论虚拟发展界面，不给现实赛车或招募操作。'),
    source('MENTAL', 'Frontier 官方实机 · 心态看板与原因',
           'https://www.youtube.com/watch?v=6E4_cCbfWw0',
           ['心态系统针对车手和职员，提供各自的倾向与反馈'],
           '只按本地游戏表格实际显示的原因解释，不预设关系或结果。'),
    source('SPONSOR', '受邀实机 · 赞助组合、任务和可摆放标志', HANDS_ON,
           ['主赞助加可选赞助；可比较活动和目标；赞助标志可调整位置与颜色', '活动影响游戏内车手或职员心态'],
           '正式版界面由 F1 公告及 Frontier 后续更新交叉核对，不涉及现实金额。', 'firsthand_gameplay'),
    source('CREW', '受邀实机 · 维修组训练与游戏心态变化', HANDS_ON,
           ['训练安排有车组疲劳取舍', '成绩、工作量等影响人员反馈'],
           '只问本体日程、人员状态与界面。', 'firsthand_gameplay'),
    source('SCREEN', 'Frontier PC 更新 · 车手面板和全屏赛道图', NEWS,
           ['全屏地图、赛中车手面板', '车辆部件状态及比赛准备界面', '练习赛中附属车手可显示计时名次'],
           '只看单机经理界面和当前比赛状态。'),
    source('CAM', 'F1 发行公告 · 四类可切换机位', F1,
           ['可看直升机、面罩、车载和赛道边机位'],
           '用于观看游戏比赛，不使用现实驾驶或车辆参数。', 'official_product'),
    source('REPLAY', 'Frontier PC 更新 · 历史发车阵与比赛时刻', NEWS,
           ['比赛重演含 Starting Grid 与 Race Moment', 'Las Vegas 有本体发车阵，难度与任务说明可以查看'],
           '题设为标准版已见到的 2024 项目，不使用另售五道幻想题。'),
    source('SIM', 'Frontier 发售公告留档 · 全周末模拟',
           'https://steamdb.info/patchnotes/13989573/',
           ['本体支持全赛事周末模拟、2024 冲刺规则和强化教程', '列出本体标准版玩法'],
           '使用开发者原始公告留档作为证据，模拟方式以游戏当前可见为准。'),
    source('FACILITY', 'Frontier 1.9 / 1.10 正式更新 · 研发设施与合同', NEWS,
           ['设施页、设计中心升级邮件、部件研发和合约提案的现合同面板'],
           '场景限游戏里的排期、选项与虚拟资源。'),
]


def scene(name, prompt, choices, sources, limit):
    return name, prompt, choices, sources.split(), limit


GROUPS = [
    ('新车队打算怎么起步', '内置车队出身、设施与车手开局取舍。', [
        scene('从零搭第十一队', '自建车队能从新人队开局，也能用条件更好的背景。第一档你会从哪头开始？',
              [('新人队，想看一支小队怎么一年年变好', 'g'), ('条件好些，想第一年就争靠前的位置', 'k')],
              'ORIGIN BRAND', '仅比较本体 Create A Team 的已提供开局。'),
        scene('预设还是自己填资源', '自建队开局可以用现成背景，也能自己设预算和设施。你这次想怎么开？',
              [('用现成背景，想照它给的处境开第一年', 'route_choice'), ('自己设，想配一个刚好合适的开局', 'systems_builder')],
              'ORIGIN BRAND EDIT', '用官方内置背景及其可选游戏参数。'),
        scene('设好了队伍但还没选接管对象', '自定义赛季已经摆好第 11 支队。你会管理它，还是到威廉姆斯试试和它比？',
              [('自己带第 11 支队，看我刚做的阵容会走到哪', 'g'), ('去威廉姆斯，从另一边看那支新队有什么表现', 'i')],
              'BRAND EDIT', '须使用 1.11 或之后的内置自定义赛季入口。'),
    ]),
    ('外观做到哪一步', '使用内置车队标志、涂装及赛事展示前的真实选择。', [
        scene('车队先出名字还是外观', '第 11 支队刚建好。你想先定车标，还是先挑一套车身配色？',
              [('先定车标，想让自己一眼认出这支队', 'a'), ('先配车身，想先看它上赛道会是什么样', 'creative_option_review')],
              'ORIGIN BRAND', '使用当前本体可用的队标与涂装工具。'),
        scene('车标刚被盖住一块', '涂装上有一块位置同时想放队徽和赞助标志。你会把哪一个摆在更显眼处？',
              [('放自己队徽，想先让人认出车队', 'a'), ('放赞助标志，想把内置赞助涂装做完整', 'creative_workflow_plan')],
              'BRAND SPONSOR EDIT', '以当前贴花编辑器能放置的部位为准。'),
        scene('先看设计还是继续赛季', '内置涂装预览已经能看见自己配好的车。你会再改一轮图案，还是先进第一个比赛周末？',
              [('再改一轮，前后看起来还没对上', 'creative_option_review'), ('进比赛周末，想看设计好的车终于上场', 'available_operation_trial')],
              'ORIGIN BRAND', '涂装当前已可保存和装备。'),
    ]),
    ('怎么排下一个赛季', '测试已经交付的赛历、预设和年度切换功能。', [
        scene('自定义赛历还排得下摩纳哥', '新开自定义赛历。你想把摩纳哥移到更前面，还是留下它在原来的位置？',
              [('提前，想早点碰到今年最想看的那场', 'self_selected_goal_progress'), ('留原位，想沿熟悉的顺序慢慢走过去', 'g')],
              'CAL SCREEN', '使用 1.11 的开档赛历编辑；摩纳哥是本体站点。'),
        scene('上海周末要不要冲刺', '编辑赛历时，上海这一站可以设成冲刺周末。你会留冲刺，还是给它设普通周末？',
              [('留冲刺，想多看一场短比赛', 'k'), ('改普通，想把注意力留给这站的正赛', 'pace_flexible')],
              'CAL SCREEN SIM', '仅在 1.11 已开放的编辑赛历中设置。'),
        scene('赛季末日历选项', '这季结束了。新赛历能保留、部分打乱或全打乱。你想点哪个？',
              [('保留，想在相同顺序下比两季变化', 'compare_available_setup'), ('部分打乱，想留住大半又有几个意外', 'pace_flexible'),
               ('全打乱，想翻开一份顺序全新的日历', 'w')],
              'CAL', '沿用 1.11 的内置赛季末三个选项。'),
    ]),
    ('谁来加入球队', '依据真实的两套招募路径和球探页面安排选人。', [
        scene('F2 已有心仪新人', 'F2 有一个喜欢的新人。你会现在签附属合约继续培养，还是留个名额等看过别的人？',
              [('先签，让他继续跑 F2，我在游戏里跟着看成长', 'g'), ('再看，想比较过几个候选再用这个名额', 'management_status_review')],
              'AFF FOCUS', '当前存档允许谈附属合约，未来升迁无保证。'),
        scene('合同传闻到了邮箱', '邮箱说有个关注的车手正和别队谈。球探报告也到了，你会先读报告，还是打开他现在的合约？',
              [('读报告，想知道他和自己车队合不合', 'management_status_review'), ('看合约，想先弄清眼下还能不能谈', 'objective_requirement_review')],
              'FOCUS FACILITY', '使用 1.9 邮件与本体已可见合同。'),
        scene('自己建一个新车手', '新建赛季时还能加一名车手。你会用游戏名单里的人，还是建一个自己的新人？',
              [('用现实名单，想看看已经认识的人换队会怎样', 'r'), ('建新人，想给这季留一个自己设定的人物', 'creative_edit_trial')],
              'EDIT BRAND', '在 1.11 新档创建中选择，本体无外部编辑器依赖。'),
    ]),
    ('心态看完怎么安排', '从职员状态、附属培养和虚拟队伍日程表达选择。', [
        scene('车手和职员意见不同', '心态看板里，一名车手满意，另一组职员有意见。你先看哪个人的细项？',
              [('看有意见的那组，想知道哪里安排得不顺', 'management_status_review'),
               ('看满意的车手，想弄清什么让他乐意待在队里', 'o')],
              'MENTAL SPONSOR', '两条游戏反馈当前确实可观察。'),
        scene('附属车手的重心', '一位 F2 附属车手可以继续练自己，也能分时间协助游戏里的赛车研发。你会怎么排？',
              [('继续培养他自己，想给以后留一个成熟的车手', 'g'),
               ('安排协助，想在这季让更多人参与同一个项目', 'systems_builder')],
              'AFF FOCUS', '按 1.9 开放的游戏培养重心，未提供研发参数。'),
        scene('维修组训练表不想排满', '维修组最近训练多，游戏面板显示有些累。下周你会留一天休息，还是维持目前日程？',
              [('留休息，想看看队伍状态能不能恢复一点', 'management_status_review'),
               ('维持目前日程，想把这一轮训练计划先跑完', 'stated_objective_progress')],
              'CREW MENTAL', '只调整游戏训练日历，无真实人员或维修操作。'),
    ]),
    ('赞助商和研发谁先看', '用本体经营的面板和可执行安排比较先后。', [
        scene('赞助方案里的两个关注点', '两套赞助方案都能选。你会先看游戏给的奖励，还是先看要车队参加哪些活动？',
              [('先看奖励，想知道能多开哪个项目', 'management_status_review'),
               ('先看活动，想知道接下来会占团队多少时间', 'work_task_preparation_plan')],
              'BRAND SPONSOR', '只比较当前游戏方案。'),
        scene('已经收到资金准备投入', '收到游戏里的赞助款。设施还有一项能升，赛车也可以开新研发。你会先安排哪边？',
              [('先升设施，想让同一支队后面几季用得上', 'systems_builder'), ('先开研发，想这季就看到新项目的结果', 'stated_objective_progress')],
              'SPONSOR FACILITY', '两项游戏项目均可操作，预算无现实含义。'),
        scene('车手可帮忙完成赞助目标', '一位车手本月还在提升个人能力。赞助目标快到期，你会让他转去帮商业活动吗？',
              [('让他帮忙，想把本期赞助目标收尾', 'stated_objective_progress'), ('保持原计划，想把他的培养继续做下去', 'g')],
              'FOCUS SPONSOR', '采用游戏培养重心和现有赞助目标，不保证结果。'),
    ]),
    ('比赛车库里先看哪边', '从周末模拟、比赛画面与本地面板选择重点。', [
        scene('只剩十分钟看巴林', '巴林比赛周末已经打开。今天时间不多，你要模拟完，还是自己管着看一段？',
              [('模拟，今天想先知道最后的结果', 'pace_flexible'), ('自己看一段，想把这场的过程一起看下去', 'f')],
              'SIM SCREEN BRAND', '本体比赛周末模拟与手动观看均可选。'),
        scene('铃鹿比赛信息看哪块', '铃鹿正赛在跑。你先打开全屏图看两台车的位置，还是看一个车手的面板？',
              [('看全屏图，想了解两辆车各在哪儿', 'navigation_information_review'), ('看车手面板，想知道刚才哪项状态变了', 'device_status_review')],
              'SCREEN CAM', '只看本体游戏地图和面板。'),
        scene('比赛画面切到哪里', '比赛刚起步。你比较想看直升机机位，还是选一辆自己的车看车载？',
              [('看直升机，想先看清整串车的位置', 'navigation_information_review'),
               ('看车载，想知道这个车手从座位上看见什么', 'f')],
              'CAM SCREEN', '只切换现有转播镜头。'),
    ]),
    ('比赛重演想看哪一场', '只采用 2024 本体历史重演及明确可用的两类入口。', [
        scene('发车阵与单个时刻', '打开比赛重演。你想从完整发车阵开始，还是点一个有现成目标的比赛时刻？',
              [('从发车阵开始，想接着看整场会怎么走', 's'), ('点短情境，想直接完成屏幕上那条任务', 'objective_requirement_review')],
              'REPLAY BRAND', '使用正篇 Starting Grid 和 Race Moment。'),
        scene('拉斯维加斯之前看什么', '拉斯维加斯的发车阵已选中。你会先看游戏预设的名单，还是先选想管理的队再进去？',
              [('先看发车阵，想知道这一局从哪个位置起', 'navigation_information_review'),
               ('先选队，想从自己关注的车手视角看这一场', 'r')],
              'REPLAY EDIT SCREEN', '只用本体发车阵允许选择的车队。'),
        scene('比赛时刻也有难度提示', '两个原版比赛时刻都能开。你会挑目标看着有意思的，还是照难度找一场合适的？',
              [('看目标，先选我想改写结果的那场', 'self_selected_goal_progress'),
               ('看难度，想知道大概会占用多少时间', 'objective_requirement_review')],
              'REPLAY BRAND', '只使用本体自带且当前已可见的挑战。'),
    ]),
    ('养队时哪个变化记得久', '回顾心态、附属车手与以往游戏队伍。', [
        scene('附属名单第一次有人留下', '想起第一位 F2 附属车手。你先记得在心态面板看到他的变化，还是他继续比赛的那段时间？',
              [('看板变化，想知道自己做的事有没有帮上他', 'management_status_review'), ('他还在比赛的那段，像是慢慢等他长成', 'g')],
              'AFF MENTAL FOCUS', '仅回顾用自己的档案实际签过的人。'),
        scene('收到第一笔赞助之后', '自建队第一次选赞助时，更有印象的是商谈页面，还是车身出现那个新标志？',
              [('商谈页面，当时得想想车队能抽多少空配合', 'work_task_preparation_plan'),
               ('车身上的标志，看到时才觉得像一支正式车队', 'a')],
              'SPONSOR BRAND', '只回顾虚拟赞助及内置贴花。'),
        scene('收到第一条合同传闻', '你见过球探邮件里那个熟悉名字。最记得的是传闻本身，还是点进去看见他和自己队的匹配理由？',
              [('传闻本身，突然想知道他最后会去哪', 'i'), ('匹配理由，想看看为什么游戏说他适合或不适合', 'management_status_review')],
              'FOCUS MENTAL', '回顾实际见过的既有游戏邮件。'),
    ]),
    ('最想重看哪个比赛画面', '从本体镜头、地图和历史赛事回顾体验。', [
        scene('上海冲刺周末留下的一幕', '玩过上海的冲刺周末。你最容易想起全屏图上两台车的位置，还是镜头扫过车群？',
              [('图上的位置，想起当时两台车在哪儿', 'navigation_information_review'), ('镜头扫过车群，那画面一下又回来了', 'f')],
              'CAL CAM SCREEN', '只回顾实际玩过的本地冲刺周末。'),
        scene('历史重演结束时', '玩过一次历史发车阵。你更愿意记住最后名次，还是从原阵容跑出另一种结果的过程？',
              [('名次，想再开一次和那个数字比', 'k'), ('过程，同一批人也能跑出另一段事', 's')],
              'REPLAY BRAND', '回顾本体历史重演，了解现实成绩没有改变。'),
        scene('看板之外的比赛感', '看过自建队初次发车。你先会想起直升机拍到的车队全景，还是车载里看到自己配的车色？',
              [('全景，记得那是自己的车混在其他队中', 'f'), ('车载，第一次在比赛里近距离看自己的配色', 'a')],
              'CAM BRAND ORIGIN', '回顾游戏内实际可见的本体场面。'),
    ]),
    ('自建赛季最想留什么', '赛季预设、起跑环境、模拟顺序的长期偏好。', [
        scene('换过一张自己的赛历', '回想 1.11 自己排过的赛历，你最想把这张存为预设，还是下次重新排？',
              [('存预设，想留住几站连起来的感觉', 'creative_save_local'), ('重排，想让下个档有不同的前几站', 'w')],
              'CAL EDIT', '本体允许保存自定义赛季的配置。'),
        scene('调过别队开局强度', '曾经自己改过对手的开局条件。想起来你更喜欢看自己追上它，还是看看不管它也会怎么发展？',
              [('看自己追上去，喜欢这个清楚的目标', 'k'), ('看它自己发展，想知道这份名单会跑出什么', 'simulation_process_observation')],
              'EDIT CAL', '只回顾已玩过的自定义单机档。'),
        scene('本季末的抽签式换顺序', '你用过赛季末的随机赛历。最先记住的是哪站突然被提前，还是整季的节奏变了？',
              [('那一站，看到它挪到前面我立刻想去看看', 'w'), ('整季节奏，原来用惯的安排得重想一遍', 'systems_builder')],
              'CAL', '曾在本体赛季末体验随机改排。'),
    ]),
    ('团队里最难忘的一步', '依实际游戏的研发、培养和赛事取舍回顾投入。', [
        scene('设计中心邮件第一次到', '车队第一次升级设计中心。最有印象的是收到设施邮件，还是终于可接着安排自己的研发？',
              [('那封邮件，知道自己这段建设有了结果', 'g'), ('接上研发，能看原计划开始下一步', 'stated_objective_progress')],
              'FACILITY FOCUS', '回顾实际在本地完成过的设施升级。'),
        scene('训练习惯变过以后', '你改过一期维修组训练表。回想起来，更记得人员状态有变化，还是这次排出的日历用着顺？',
              [('人员状态，看到训练后的反馈我才觉得有意思', 'management_status_review'),
               ('日历用着顺，后来常照这种节奏开新的周末', 'systems_builder')],
              'CREW MENTAL', '只回顾本体维修组安排。'),
        scene('模拟过几场比赛', '模拟过几个周末后，你会更想回看积分表，还是下一次亲自管一整场？',
              [('看积分表，想知道模拟把车队带到了哪儿', 'management_status_review'), ('亲自管一场，想看看游戏里从头到尾发生了什么', 'f')],
              'SIM SCREEN CAM', '比较已经解锁的经理操作和本地赛后信息。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'F1M24PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, text, options, sources, limit = row
        offset = (number + index - 1) % len(options)
        ordered = options[offset:] + options[:offset]
        variants.append(dict(id=f'{slot_id}.{key}', scene=title, text=text,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'F1M24_{key}' for key in sources], modes=[],
                             options=[dict(id=chr(65 + i), label=label, signal=SIGNALS.get(signal, signal))
                                      for i, (label, signal) in enumerate(ordered)],
                             design_purpose=purpose, interpretation_boundary=limit))
    return dict(id=slot_id, number=number, scene=name, variants=variants)


PACKS = [dict(id='f1manager2024pc', title='F1 Manager 2024', game_ids=['steam-2591280'],
              scope='Steam Windows 标准版与免费更新的本地经理生涯、自建车队、自定义赛季和 2024 历史重演。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed', player_trial='not_performed',
              status='released_exploratory',
              editorial_notes=['包括 1.9 和 1.11 发布的标准内容，专属涂装和豪华版幻想挑战不在案例中。',
                               '12 道专属、4 道跨游戏题，最多补问 2 道，每道专属题有两道替换。'],
              modes=[dict(id='default', label='F1 Manager 2024 · PC 正篇经理模式', initial_variants={})],
              slots=[make_slot(number, group) for number, group in enumerate(GROUPS, 1)])]
