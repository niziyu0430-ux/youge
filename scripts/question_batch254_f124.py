"""Original, source-reviewed F1 24 PC base edition questions."""

from question_authoring import SIGNALS


def evidence(key, title, url, kind, supports, limits):
    return {'id': 'F124_' + key, 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    evidence('STORE', 'EA / Codemasters · Steam F1 24（App 2488620）',
             'https://store.steampowered.com/app/2488620/F1_24/', 'official_store',
             ['2024 年度 Windows PC 游戏身份', '标准本体的生涯及单人和线上模式'],
             '不使用其他年份、Champions Edition 专属内容、付费道具或真实赛车操作。'),
    evidence('DEEP', 'EA / Codemasters · F1 24 生涯模式详细介绍',
             'https://store.steampowered.com/news/app/2488620/view/4186734796818366489', 'official_news',
             ['车手识别度、合同目标、秘密会面和车手成就', '研发资源取舍', '双人生涯和挑战生涯'],
             '按题面已解锁和确实显示的会面、模式与目标。不会保证活动或奖励仍在线。'),
    evidence('CAREER', 'EA · F1 24 首发玩法官方介绍',
             'https://forums.ea.com/discussions/f1-24-general-discussion-en/be-one-of-the-20-in-ea-sports%E2%84%A2-f1%C2%AE-24/8357045',
             'official_news', ['可选现役车手和 F2', '认识度影响研发和合同机会', '集中研发或分配多个项目', '长短期目标'],
             '只用本体可选人员和界面。不将游戏评分和现实车手能力混为一谈。'),
    evidence('RELEASE', 'EA · F1 24 正式发行与赛道介绍',
             'https://news.ea.com/press-releases/press-releases-details/2024/Be-One-of-the-20-in-F1-24---Launches-Worldwide-Today/default.aspx',
             'official_news', ['双人生涯可合作也可竞争', '挑战生涯短场景', '2024 游戏内银石和斯帕等赛道'],
             '只用已玩的游戏赛道和模式，不承诺在线连接情况。'),
    evidence('ACCESS', 'EA · F1 24 官方辅助功能与界面',
             'https://www.ea.com/able/resources/f1-24?isLocalized=true', 'official_manual',
             ['比赛助手与预设难度', 'AI 难度和部分模式自适应 AI', '画面目标栏、全图和小地图',
              '字幕、镜头、声音与映射设置', '部分单人模式可闪回或中途保存'],
             '仅问已经可用的游戏选项。不描述现实驾驶技术，也不假定多人或所有比赛都能暂停、存档和闪回。'),
    evidence('MYTEAM', 'EA · F1 24 车手评分和 My Team 功能',
             'https://www.ea.com/ea-play/news/f1-24-drivers-ratings', 'official_news',
             ['My Team 可雇队友、管理车队和研发', '游戏用多项分类呈现车手与综合评分'],
             '只比较题面已有的候选、价格或游戏数据，不使用固定真人评分。'),
    evidence('GOALS', 'EA · F1 24 玩法目标与成就',
             'https://www.ea.com/security/news/f124-achievements-and-trophy-list', 'official_news',
             ['车手生涯专家关系与特权、赛周专家目标、长期成就、合同与对手关系',
              'My Team 多部门研发、F1 World 装备目标', '双人生涯存在共同成绩目标'],
             '不把成就数量、限时活动或在线功能当作作答条件。'),
    evidence('PATCH', 'EA · F1 24 的 V1.5 官方补丁',
             'https://forums.ea.com/blog/f1-games-game-info-hub-en/f1%C2%AE-24-patch-notes-v1-5/8404942', 'official_patch',
             ['双人练习项目计时', '特定场景可用快速练习', 'My Team 车手市场', '季末车队认识度比较'],
             '只采用已发布功能，不用旧版本故障、固定数值或临时奖励。'),
    evidence('TIMES', 'EA · F1 24 的 V1.7 官方补丁',
             'https://forums.ea.com/blog/f1-games-game-info-hub-en/f1%C2%AE-24-patch-notes-v1-7/8404956', 'official_patch',
             ['计时赛排行榜、个人定位 Find Me', '榜单可以随版本变化'],
             '仅按玩家已看到的单圈记录或榜单作答，不承诺历史成绩一直保留。'),
    evidence('OSD', 'EA · F1 24 的 V1.3 官方补丁',
             'https://www.ea.com/security/news/f1-24-patch-notes-v13', 'official_patch',
             ['赛中有动态目标并可在多功能显示中查看', '车手生涯专家与双人生涯'],
             '只用已显示的游戏目标，未出现时可换题。'),
]


def scene(title, prompt, choices, sources, limit):
    return title, prompt, choices, sources.split(), limit


GROUPS = [
    ('开哪份生涯', '在现役车手、自建角色和短场景之间选择游戏开局。', [
        scene('现役还是自建',
              '车手生涯的开档菜单里，能选现役车手，也能自建车手。第一份档开哪个？', [
                  ('选现役车手，想扮成他跑出一条自己的赛季线', 'r'),
                  ('建一个新车手，想从这份起点评价一路养上去', 'g'),
              ], 'STORE DEEP CAREER MYTEAM', '仅用本体现役车手和自建角色。游戏结果并非现实复刻。'),
        scene('每周只有一小段时间',
              '你只有时间玩几个短场景，菜单里却有一份想长玩的车手生涯。先开哪边？', [
                  ('挑一项已经能进的挑战生涯，今天先完成它', 'stated_objective_progress'),
                  ('开长档，先跑第一站，以后继续看这名车手怎么走', 's'),
              ], 'DEEP RELEASE', '挑战项目以游戏当时能进入为前提，长档可以分次玩。'),
        scene('从低级别开还是直接去熟悉的队',
              '建档时有 F2 起点，也有你常用的 F1 车队。你准备从哪边开始？', [
                  ('先跑 F2，想看车手这一路怎么成长', 'g'),
                  ('直接进熟悉的 F1 车队，按自己想扮演的角色开赛季', 'r'),
              ], 'DEEP CAREER STORE', '可选起点按当前建档菜单。没有预设晋升或签约结果。'),
    ]),
    ('合同目标与认识度', '选择盯一站的任务还是一整季的车手进展。', [
        scene('动态目标滑出来',
              '车手生涯正赛里，游戏弹出一个动态目标。你自己还想守住赛季积分计划。这一站先盯哪件？', [
                  ('先看动态目标的条件，按面板要求试着做完', 'stated_objective_progress'),
                  ('先完成自己打算拿到的这一站成绩，再回来看任务', 'score_goal_attempt'),
              ], 'OSD ACCESS DEEP', '只采用本局出现的界面目标。题面不讨论赛道动作。'),
        scene('给赛季定哪个总体评分',
              '合约界面能定车手评分目标。一个离现在很近，另一个更高。你想把哪项写进这季计划？', [
                  ('先定近一点的，想看这名车手能不能稳定往上走', 'g'),
                  ('选更高的目标，实际试一次自己能追到哪里', 'score_goal_attempt'),
              ], 'GOALS CAREER DEEP', '两档目标均为题面可选项。分差和值不要求固定。'),
        scene('赛后两处数字都更新了',
              '一站结束，车手评分和车队认识度都变了。你打算先翻哪一块？', [
                  ('看评分分项，弄清这次主要是哪一项变了', 'p'),
                  ('看车队认识度和下个目标，核对这份合同做到哪一步', 'quest_progress_review'),
              ], 'MYTEAM CAREER DEEP', '只比较结算后的游戏内容，不预设变化原因。'),
    ]),
    ('秘密会面与续约', '权衡现有关系、换队机会和比较条款。', [
        scene('经纪人送来会面通知',
              '赛季还没结束，经纪人带来一次秘密会面邀请。你在现队也还有目标在做。你怎么选？', [
                  ('去会面，看看另一队会给什么样的下一季', 'w'),
                  ('先不去，继续做这份档里留下的车队目标', 'self_selected_goal_progress'),
              ], 'DEEP CAREER GOALS', '只问明确已有邀请的车手生涯。不保证后面得到另一份合同。'),
        scene('两个合约摆在一起',
              '季末有两份可签的合同。一份来自熟悉的队，另一份是新队。你怎么定下一季？', [
                  ('先对照条款和认识度预期，再决定签哪一份', 'management_status_review'),
                  ('选新队，想看这个车手换个环境会发生什么', 's'),
                  ('留队，把自己已经在做的车手计划接下去', 'g'),
              ], 'DEEP PATCH CAREER', '系统已显示两份可签合同。没有固定认识度变化。'),
        scene('续一年还是多留几年',
              '车手生涯里，同一支车队给了你可选的合约年限。短签或长签，你倾向哪一项？', [
                  ('短签，把下一季当成看看其他机会的一年', 'w'),
                  ('长签，想在这一队慢慢做完车手成长计划', 'g'),
              ], 'GOALS DEEP CAREER', '只适用界面已提供这两种年限的存档。'),
    ]),
    ('研发先点哪里', '把资源投入一个方向、多个部门或等待可选项目。', [
        scene('新资源只够先做一件事',
              '车手生涯的研发页刚到账一笔点数。集中投一个部门和先补两个入门项目都够。你怎么花？', [
                  ('集中到一个想试的方向，看看那条研发线能做到什么样', 'build_alchemist'),
                  ('先补两个部门，给接下来几站留两条可继续的路', 'systems_builder'),
              ], 'DEEP CAREER', '两个投入方案均已显示可开。没有固定研发成功率或圈速收益。'),
        scene('现有项目还是留点数',
              '研发页有一个买得起的小项目，也有一个你惦记很久、现在还差点数的项目。先做哪个？', [
                  ('开能买的小项，把眼下已经开放的提升用起来', 'purchase_available_upgrade'),
                  ('先存点数，想把那条自己挑的研发方向做出来', 'self_selected_goal_progress'),
              ], 'DEEP CAREER MYTEAM', '资源只在游戏内使用。不预设之后拿到多少点数。'),
        scene('两个升级都能开始',
              '研发树里，已经开放的两个项目都买得起。你只想先排一个。你怎么选？', [
                  ('先对比说明、点数和预计完成时间，再决定', 'management_status_review'),
                  ('选和这辆游戏赛车现有配置搭得上的项目，围绕一套做', 'build_alchemist'),
              ], 'DEEP CAREER MYTEAM', '以存档已显示的项目和信息为准，不提供赛车实际调校。'),
    ]),
    ('专家目标和特权', '在已有专家关系、赛周任务和普通目标间分配游戏投入。', [
        scene('同周两个专家目标',
              '车手生涯同一周末，两个专家目标都能做，你只想专门追一个。怎么挑？', [
                  ('选经常合作的专家那项，想把关系继续往上做', 'g'),
                  ('选离完成更近的那个，先处理掉一项眼前的目标', 'stated_objective_progress'),
              ], 'GOALS DEEP OSD', '两个专家目标都是该存档实际显示的项目。'),
        scene('刚看到专家给的特权',
              '赛周结束后，专家页出现一项新特权。你先试这项，还是先去看其他专家的目标？', [
                  ('先看新特权的内容，再决定下周是否要用它', 'game_reference_first'),
                  ('先去另一位专家那边，看看还有什么没接触过的目标', 'w'),
              ], 'GOALS DEEP', '只确认查看菜单，不保证特权可与哪些目标组合。'),
        scene('不看专家页也能选的任务',
              '生涯主界面上，下一站有一个短任务，赛季目标页也还有一项在做。你先给哪个留时间？', [
                  ('先处理下一站写明的小任务', 'stated_objective_progress'),
                  ('先翻长线目标，照原来想完成的一整季计划走', 'self_selected_goal_progress'),
              ], 'CAREER DEEP ACCESS', '这道替换只需要玩过本体生涯目标，不依赖专家关系进度。'),
    ]),
    ('练习周末怎么用', '在练习清单、快速练习和个人重复尝试之间选择。', [
        scene('练习页开哪个入口',
              '比赛周末的练习页能进完整练习，也能用快速练习。你今天只想占用一个练习段。选哪个？', [
                  ('进完整练习，亲自试一个界面已列的项目', 'available_operation_trial'),
                  ('用快速练习，早点推进到后面的场次', 'self_selected_goal_progress'),
              ], 'PATCH GOALS ACCESS', '题面只取同时有两个入口的游戏场景。'),
        scene('一个做过，一个还没碰',
              '练习计划里，有一项上回只做了一次，还有一项从没试过。你先开哪项？', [
                  ('回第一项，把同一个游戏练习反复跑熟', 'practice_seeker'),
                  ('先试没碰过的项目，看看游戏会给什么目标', 'w'),
              ], 'PATCH ACCESS DEEP', '两项均显示可选择，不提供真实比赛驾车方法。'),
        scene('没人催你开下一节',
              '练习项目结算出来了，还能再进一节。你是先回看，还是立刻再试？', [
                  ('先翻项目反馈，弄清自己在哪一项没做完', 'quest_progress_review'),
                  ('直接重复同一个项目，想比较练习几回后的变化', 'practice_seeker'),
              ], 'PATCH ACCESS GOALS', '题面假定同一项目仍有重试入口。'),
    ]),
    ('比赛界面设置', '调整 HUD、游戏难度或声音时选择先处理的一项。', [
        scene('目标栏和全图只能先改一项',
              '比赛界面上，目标栏有时不在眼前，小地图也看不全。设置能调。你先改什么？', [
                  ('让目标栏一直显示，下次能随时看任务', 'available_operation_trial'),
                  ('把小地图改成全赛道图，想多看点全局位置', 'available_operation_trial'),
              ], 'ACCESS OSD', '两个选项均为游戏设置，不推导真实比赛策略。'),
        scene('先改对手还是改自己的辅助',
              '下一场单人比赛开赛前，AI 难度和辅助预设都能改。你想先动哪一项？', [
                  ('只改 AI，看看同样的游戏设定下差距会怎样', 'p'),
                  ('先换辅助预设，亲自试一下另一套游戏操作感', 'try_available_setup'),
              ], 'ACCESS', '只用该场游戏模式允许设置的范围。题面不规定要改到哪个档。'),
        scene('耳边的声音挤在一起',
              '比赛时你想听清游戏里工程师讲话。音频页能改独立音量，也能开启工程师讲话时压低其他声音。先试哪种？', [
                  ('先调语音和其他声音的相对音量', 'available_operation_trial'),
                  ('开启自动压低其他声音，看看讲话时清不清楚', 'available_operation_trial'),
              ], 'ACCESS', '只使用音量菜单。效果包含个人设备与感受差异。'),
    ]),
    ('闪回、存档与继续', '用本体已有的回退和保存功能决定这一次怎么接。', [
        scene('回放里有刚才那段',
              '这一局单人允许闪回。你在回放里看到了刚才那段，成绩已经受影响。现在怎么选？', [
                  ('用闪回重试那一段，看看能不能做得更顺', 'available_operation_trial'),
                  ('接受现在的进度，把这段结果当成这站经历的一部分', 'accept_story_outcome'),
              ], 'ACCESS OSD', '仅限题面允许由回放回到某一点的游戏模式。'),
        scene('这一站要先停一会',
              '单人生涯玩到中间，你暂时得走。这场能中途保存。下回你从哪儿接？', [
                  ('存下来，下次从现在的位置接着跑完这站', 'self_selected_goal_progress'),
                  ('下次从场次入口另开，想把整个过程再练一遍', 'practice_seeker'),
              ], 'ACCESS STORE', '只在支持中途保存的场次回答。另开取决于菜单，不要求删除存档。'),
        scene('回放能继续看或直接回比赛',
              '游戏的即时回放停在刚才那一段，能继续看，也能回到原来的比赛。你先做什么？', [
                  ('再看一遍画面，想弄清成绩是从哪里掉的', 'p'),
                  ('回到比赛接着玩，这次更想把这一站收尾', 'self_selected_goal_progress'),
              ], 'ACCESS', '这道替换不要求使用闪回，只用题面已打开的回放。'),
    ]),
    ('赛道与计时赛', '从银石、斯帕和任一已玩赛道回顾计时目标。', [
        scene('银石的个人一圈',
              '回想你刷过的银石计时赛。结束时已经有一圈有效时间。什么最容易让你再开？', [
                  ('想超过自己的纪录，实际再跑几圈试一次', 'score_goal_attempt'),
                  ('想重复同一个游戏练习，把整圈玩得更连贯', 'practice_seeker'),
                  ('想试同一赛道另一套游戏设置，看看两次差在哪', 'p'),
              ], 'RELEASE TIMES ACCESS', '按自己看过的有效成绩和可用设置，不要求线上榜单。'),
        scene('从斯帕换到别的场地',
              '想起在斯帕留下成绩以后。下次打开计时赛，你更被哪个想法拉住？', [
                  ('留在斯帕，想把那圈的个人目标实际追一追', 'score_goal_attempt'),
                  ('换到自己没跑熟的赛道，想看看关卡是什么样', 'w'),
              ], 'RELEASE TIMES STORE', '这道题可以按已记录的游戏体验回答，不涉及现实赛道操作。'),
        scene('看到了本人的圈速',
              '回想你看到自己圈速的那次，计时赛榜单或排位结算都行。看到数字之后，你最愿意做什么？', [
                  ('给自己挑一个相邻的时间作目标，再试几圈', 'score_goal_attempt'),
                  ('先记下当时这条赛道和自己的有效圈时间，留份记录', 'game_recording'),
              ], 'TIMES STORE MYTEAM', '计时赛与排位均按玩家确实看到的圈速作答，不假设排行榜始终在线。'),
    ]),
    ('我的车队', '回顾本体 My Team 的队友、研发和经营投入。', [
        scene('车手市场有两个合适人选',
              '回想你在我的车队里挑队友。市场有两名报价都付得起的人。你当时最在意哪一项？', [
                  ('想挑能和队里原有计划配合的车手，一起建长期阵容', 'systems_builder'),
                  ('想签一个自己愿意养几季的年轻人，后面看成长', 'g'),
                  ('先比较两人的游戏评分分项和报价，再做决定', 'compare_management_options'),
              ], 'MYTEAM PATCH', '模式为 F1 24 我的车队。候选和资金以当时菜单为准。'),
        scene('自己建队第一笔研发',
              '想起自己建车队后第一次在研发页分点数。比起跑完一站，哪件事更让你想接着进这个档？', [
                  ('想把部门间的研发安排接起来，看看一季后车队怎样', 'systems_builder'),
                  ('想把眼下这辆赛车配成一套自己喜欢的游戏配置', 'build_alchemist'),
              ], 'MYTEAM GOALS DEEP', '只回想游戏研发与管理安排，不提供真实赛车配置。'),
        scene('只玩车手也有进展',
              '想想一份你玩过的普通车手生涯。一站结束后，是成绩还是角色的下一季更让你挂念？', [
                  ('成绩，想在下一站再实际试一个自己定的目标', 'score_goal_attempt'),
                  ('下一季，想看看这个车手在队里接下来会怎样', 's'),
              ], 'DEEP CAREER', '未玩过我的车队时可换到这题，只需普通车手生涯。'),
    ]),
    ('和朋友跑一份生涯', '回想合作或对照两份成绩，再给单人体验留替换。', [
        scene('双人生涯同队或分开',
              '你和朋友以前开过双人生涯。如果再开一份，你更想同队还是分开？', [
                  ('同队，想跟朋友一起商量要追的车队成绩', 'social_spark'),
                  ('分开，想和朋友在不同队比一季的成绩', 'rank_worker'),
              ], 'DEEP RELEASE GOALS', '只采已有双人生涯体验。不要求加好友、开语音或当前联网。'),
        scene('联机周末回到下一站',
              '回想跟朋友跑完的一个双人生涯周末。开下一站前，哪件事你更想做？', [
                  ('跟朋友聊聊上一站的配合，先约好这站怎么玩', 'social_spark'),
                  ('把自己两站间的游戏目标记下来，接着做一次对照', 'management_process_recording'),
              ], 'DEEP RELEASE PATCH', '只讨论游戏内共同体验。题面记录可以自行保存。'),
        scene('自己开过的短挑战',
              '想起你玩过的生涯短场景。没有搭档时，哪件事也会让你想再开一次？', [
                  ('想把场景给定的任务再完成一遍', 'stated_objective_progress'),
                  ('想超过上次成绩，自己再追一局', 'score_goal_attempt'),
                  ('想回到那段自己喜欢的游戏节奏，照熟悉的设定玩', 'h'),
              ], 'DEEP RELEASE ACCESS', '可用普通单人生涯里的短场次作答，不要求限时挑战仍开放。'),
    ]),
    ('整个赛季留下什么', '回顾车手成就、对手关系和已有的游戏目标。', [
        scene('刚拿到一项车手成就',
              '想起车手生涯拿到一项成就的时候。出了结算页，你最想接着做什么？', [
                  ('打开成就清单，挑另一个还没完成的目标', 'quest_board'),
                  ('继续看看这名车手留在这支队之后的故事', 's'),
                  ('把这项成就和在哪一站拿到的记下来', 'game_recording'),
              ], 'GOALS CAREER DEEP', '按实际已结算的成就答，不采用固定数量或阈值。'),
        scene('对手关系又升了一档',
              '回想一个生涯里总遇到的对手。游戏提示你们的对手关系有变化，你主要想接着看什么？', [
                  ('想看两个人下一站又遇到时，生涯会怎么写下去', 's'),
                  ('想在后面几站亲自跟他比，追一个自己定的排名', 'rank_worker'),
              ], 'GOALS DEEP CAREER', '只用已有游戏对手关系，不预设现实关系或结果。'),
        scene('不是最快也愿意重跑',
              '想起一站你没有拿到最快圈，但后来还愿意再开一遍。为什么？', [
                  ('想照当时那段节奏再玩一回，舒服就够了', 'h'),
                  ('想重练自己记得不连贯的游戏片段，把整站玩熟', 'practice_seeker'),
                  ('想把以前没试过的界面或游戏设置带进去跑一回', 'play_inventor'),
              ], 'ACCESS RELEASE DEEP', '只回想游戏体验和可用设置。不用真实比赛驾驶指导。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'F124PC{number:02d}'
    variants = []
    for index, (key, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, choices, sources, limit = entry
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'id': f'{slot_id}.{key}', 'scene': title, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['F124_' + source for source in sources], 'modes': [],
            'options': [
                {'id': chr(65 + choice), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for choice, (label, signal) in enumerate(ordered)
            ],
            'design_purpose': purpose, 'interpretation_boundary': limit,
        })
    return {'id': slot_id, 'number': number, 'scene': name, 'variants': variants}


PACKS = [{
    'id': 'f124pc', 'title': 'F1 24（体育）', 'game_ids': ['steam-2488620'],
    'scope': 'Steam App 2488620《F1 24》PC 标准本体，车手生涯、我的车队、练习和计时，双人生涯按实际体验作答。',
    'author_review': 'edition_verified_official_mechanics_checked_and_copy_reviewed',
    'player_trial': 'not_performed', 'status': 'released_exploratory',
    'editorial_notes': [
        '重点涵盖 F1 24 的认识度、经纪人会面、专家关系、动态目标、研发和可用辅助。游戏内选项均按题面已出现为前提。',
        '个人和双人无需拆成两条问卷。没体验合作、我的车队和特定生涯功能时，可换到已核实的其他本体情境。',
        '12 道专属主问题，每道有两次换题。4 道跨游戏题，最多补问 2 道。',
    ],
    'modes': [{'id': 'default', 'label': 'PC 标准本体 · 生涯与赛道体验', 'initial_variants': {}}],
    'slots': [make_slot(number, group) for number, group in enumerate(GROUPS, 1)],
}]
