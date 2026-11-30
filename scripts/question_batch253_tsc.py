"""Original Train Simulator Classic questions grounded in the PC game interface."""

from question_authoring import SIGNALS


GUIDE = ('https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/24010/manuals/'
         'afa045079fd5dc9de9733d65021fd97e09092981/TSC_2025_Short_User_Guide_EN.pdf')


def evidence(key, title, url, kind, supports, limits):
    return {'id': 'TSC_' + key, 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    evidence('STORE', 'Dovetail Games · Steam Train Simulator Classic（App 24010）',
             'https://store.steampowered.com/app/24010/', 'official_store',
             ['当前标准销售包的三条路线和兼容机车', '生涯场景、快速驾驶与自带编辑器'],
             '不同年份购买的标准包所含路线不同。不把现售包的内容当作历史用户自动获得。'),
    evidence('SCENARIOS', 'Dovetail Games · 2025 官方手册 §1.1–1.2 场景类型', GUIDE + '#page=4', 'official_manual',
             ['快速驾驶可选起终点、车、时间和天气', '生涯任务有评分和经验',
              '标准场景有任务但无生涯计分', '自由漫游用于探索', '档案可看进度和收藏'],
             '只采用已安装且当前菜单能选择的组合，不要求额外购买。'),
    evidence('ACADEMY', 'Dovetail Games · 2025 官方手册 §2.1 Academy', GUIDE + '#page=6', 'official_manual',
             ['学院课程分章', '选择课程会更新说明', '部分课程可先看提示或镜头演示'],
             '只用课程菜单、章节、时长和游戏内提示，不采用操作细节。'),
    evidence('CAMERA', 'Dovetail Games · 2025 官方手册 §2.3 游戏镜头', GUIDE + '#page=7', 'official_manual',
             ['驾驶室、外部与轨旁视角', '部分镜头可旋转、平移或缩放'],
             '按游戏已出现的镜头作答，只讨论画面。'),
    evidence('MAP', 'Dovetail Games · 2025 官方手册 §2.5–2.7 地图与任务面板', GUIDE + '#page=9', 'official_manual',
             ['二维地图可缩放和平移', '可对准任务标记或玩家位置', '有任务场景可查站点与任务列表', 'HUD 可读下个停靠点'],
             '只查看游戏图、任务文字和界面标签。'),
    evidence('SETTINGS', 'Dovetail Games · 2025 官方手册 §5.1–5.3 显示与音频', GUIDE + '#page=20', 'official_manual',
             ['视距、视野和画面设置', '环境音量可调整'],
             '只调整游戏显示和音量，不保证流畅性或加载变化。'),
    evidence('BUILD', 'Dovetail Games · 2025 官方手册 §4.1–4.2 建造页', GUIDE + '#page=14', 'official_manual',
             ['建造页分路线和场景', '本地已有地图可新建或克隆场景'],
             '仅涉及个人沙盒和副本，不要求编辑铁路设施、分享内容或接入创意工坊。'),
    evidence('SAVE', 'Dovetail Games · 场景保存和继续官方说明',
             'https://support.dovetailgames.com/hc/en-us/articles/28572757001490-How-do-I-save-and-resume-a-scenario-I-have-been-playing',
             'official_support', ['暂停页可存档', '场景清单选原项目后可继续'],
             '仅限实际显示保存或继续的场景。题面不要求覆盖已有档。'),
    evidence('LIBRARY', 'Dovetail Games · 模式、路线与已安装内容官方说明',
             'https://support.dovetailgames.com/hc/en-us/articles/28572737201682-How-to-Find-Missing-Content-in-Train-Simulator',
             'official_support', ['各路线的模式和兼容车不同', '生涯、标准、自由漫游和快速驾驶各有菜单'],
             '按已有可选列表为准，不采用额外路线依赖。'),
    evidence('CHATHAM', 'Dovetail Games · Chatham Main Line 随附场景表',
             'https://store.steampowered.com/app/1717657/', 'official_store',
             ['伦敦维多利亚至多佛和拉姆斯盖特', '经过法弗舍姆', '随路线附法弗舍姆观景场景'],
             '这条路线随当前标准包提供，只采用路线所附内容。'),
    evidence('KONSTANZ', 'Dovetail Games · Konstanz–Villingen 随附场景表',
             'https://store.steampowered.com/app/621922/', 'official_store',
             ['康斯坦茨至菲林根的上莱茵和黑森林路段', '随附客运和货运生涯场景'],
             '随当前标准包提供，只采用路线所附内容。'),
    evidence('SALUDA', 'High Iron Simulations / Dovetail Games · Saluda Grade 随附路线',
             'https://store.steampowered.com/app/2403288/', 'official_store',
             ['Saluda Grade 山间货运路线', '随附柴油机车和货运场景'],
             '随当前标准包提供，只用游戏场景与视觉体验，不引用技术参数或现实操作。'),
    evidence('PACKAGES', 'Dovetail Games · Train Simulator Classic 2024 官方问答',
             'https://support.dovetailgames.com/hc/en-us/articles/28572721978770-Train-Simulator-Classic-2024-FAQ',
             'official_support', ['本体更新与年度随附路线不同', '以往购买路线仍保留'],
             '仅用于确认版本差异。没有指定年份或订阅要求。'),
]


def scene(title, prompt, choices, sources, limit):
    return title, prompt, choices, sources.split(), limit


GROUPS = [
    ('先开哪种场景', '从驾驶菜单选择游戏目标和节奏。', [
        scene('任务单还是自己挑终点',
              '驾驶菜单里，同一条已装路线既有生涯任务，也能快速驾驶。你只开一局。选哪个？', [
                  ('开生涯，想照任务单玩完这一局', 'stated_objective_progress'),
                  ('开快速驾驶，自己挑起终点，看看没试过的一段', 'w'),
                  ('开快速驾驶，用原来的车跑一段熟路', 'h'),
              ], 'SCENARIOS LIBRARY', '路线明确支持两种模式，不假定任务项目相同。'),
        scene('有任务但不想看计分',
              '同一条路线有标准场景和生涯场景，两边都列了任务。你今天想点哪个？', [
                  ('开标准场景，照着任务走，按自己的节奏玩', 'h'),
                  ('开生涯，把自己定的分数目标再试一回', 'score_goal_attempt'),
              ], 'SCENARIOS LIBRARY', '题面有两类已安装场景，任务不需要完全一致。'),
        scene('自由漫游还是快速驾驶',
              '一条已装路线的自由漫游和快速驾驶都能进。你只有十几分钟。怎么选？', [
                  ('进自由漫游，看看附近还有哪些可选的车', 'w'),
                  ('进快速驾驶，挑菜单里一段短行程走完', 'self_selected_goal_progress'),
              ], 'SCENARIOS LIBRARY', '漫游场景确实有多辆可看的车。时间是玩家自己的空闲。'),
    ]),
    ('快速驾驶起终点', '按已显示的起终点和机车安排本次游戏。', [
        scene('同个起点有两个终点',
              '快速驾驶选好起点后，有两个可选终点。一个离得近，另一个能去没看过的小站。你选哪里？', [
                  ('先选近的，跑一段自己已经熟的路', 'h'),
                  ('把终点放远一点，去看看没到过的站', 'w'),
              ], 'SCENARIOS LIBRARY', '两个终点均为所选路线和车允许的菜单项。'),
        scene('换车还是换一段路',
              '快速驾驶里，你能换一列车，也能保留原来的车、换一个终点。你先改什么？', [
                  ('留原来的车，换终点看看没玩过的部分', 'w'),
                  ('终点不动，换车对比同一段的游戏视角和声音', 'p'),
              ], 'SCENARIOS LIBRARY CAMERA SETTINGS', '车辆和终点以题面实际选项为准。只对比游戏视听。'),
        scene('先挑车还是先挑路线',
              '快速驾驶里，你有一列特别想试的车，也有一条想跑的路线。两边都能选。你先定哪项？', [
                  ('先选想试的车，再从兼容路线里挑一段', 'try_available_setup'),
                  ('先定想跑的那段，再选一列已经能用的车', 'self_selected_goal_progress'),
              ], 'SCENARIOS LIBRARY', '两种开局使用已装内容，不要求新增车辆或线路。'),
    ]),
    ('标准包线路', '按实际拥有的官方路线选择场景，旧版可以换题。', [
        scene('Chatham 跑任务或看车',
              'Chatham Main Line 有多佛方向的生涯场景，也有法弗舍姆观景场景。你先点哪个？', [
                  ('开多佛方向的生涯场景，照任务单玩一趟', 'stated_objective_progress'),
                  ('选法弗舍姆观景场景，看几列游戏里的车经过', 'scene_inspection'),
              ], 'STORE CHATHAM SCENARIOS', '两项来自当前标准包所附路线。旧版可换到自己已有路线。'),
        scene('黑森林客运还是北美货运',
              '场景库里已装康斯坦茨—菲林根和 Saluda Grade。今晚只开一段。你选哪条？', [
                  ('开康斯坦茨—菲林根的客运，看看上莱茵和黑森林', 'w'),
                  ('开 Saluda Grade 的货运，照一份游戏任务单玩下去', 'stated_objective_progress'),
              ], 'STORE KONSTANZ SALUDA SCENARIOS', '两条是当前标准包随附路线，不假定车辆能交叉使用。'),
        scene('换回库里自己常玩的线路',
              '你手里有一条很熟的路线。场景列表有以前跑完的，也有一项从没开过。今晚先选哪个？', [
                  ('开玩过的那项，回到自己记得的画面和节奏', 'h'),
                  ('点没开过的场景，看看它从哪里开始', 'w'),
              ], 'STORE PACKAGES SCENARIOS LIBRARY', '任一版本已有路线均可答，两项都出现在玩家的菜单里。'),
    ]),
    ('学院挑哪一课', '按课程卡片和说明选择本次投入。', [
        scene('两个课程卡片',
              '学院里，一节课你上次做过，另一节刚翻到。你先点哪一课？', [
                  ('重做上次那课，把游戏流程再练熟一点', 'practice_seeker'),
                  ('打开没见过的课，看它给了什么新内容', 'w'),
                  ('先对照两条课程简介，再决定进哪课', 'game_reference_first'),
              ], 'ACADEMY SCENARIOS', '只采用课程菜单、进度和介绍。'),
        scene('时间只够短课',
              '学院有一节短课，还有一节你惦记很久的长课。时间只够做短的，或看看长课的说明。你怎么用？', [
                  ('先把短课开起来，试着完成这一项', 'stated_objective_progress'),
                  ('读长课的介绍，下次有时间再进去', 'game_reference_first'),
              ], 'ACADEMY', '按游戏课程列表和玩家空闲时间作答。'),
        scene('同一章还有下一课',
              '你刚在学院过完一课。同章还有下一节，菜单也能换车型。接下来你想点哪里？', [
                  ('沿着同一章再做一节，把这组课程接下去', 'stated_objective_progress'),
                  ('翻到另一种车型的课程，先换个体验', 'w'),
              ], 'ACADEMY SCENARIOS', '两类课程均已开放。车型是游戏课表项。'),
    ]),
    ('游戏镜头', '在当前场景选择自己想看的画面。', [
        scene('镜头切到车外',
              '游戏里的车停在站台。你能切到车外，也能留在驾驶室。先看哪里？', [
                  ('切车外，看整列车和站台放在同一画面里的样子', 'scene_inspection'),
                  ('留驾驶室，用自己熟悉的窗景看这一站', 'h'),
              ], 'CAMERA SCENARIOS', '车在题面中静止。只使用系统已有镜头。'),
        scene('跟车还是轨旁',
              '你想看一列车穿过眼前这段景色。车外跟随和轨旁镜头都能切。先用哪个？', [
                  ('用跟随镜头，看整列编组一路经过', 'available_operation_trial'),
                  ('用轨旁镜头，让环境先入画，再看车过来', 'a'),
              ], 'CAMERA', '只选择已出现的游戏镜头。'),
        scene('桥景的远近',
              '车外镜头停在你喜欢的桥景。视角还能拉近或拉远。你怎么取景？', [
                  ('拉近，让车身和栏杆细节占满画面', 'a'),
                  ('拉远，把两边景物和整列车都留住', 'a'),
              ], 'CAMERA', '以该镜头支持的缩放为限，两种构图没有高低。'),
    ]),
    ('二维地图和任务面板', '用游戏信息确认位置与目标。', [
        scene('下个任务找不到',
              '生涯场景里，你记不清下个目标在哪。任务清单和二维地图都能打开。先看哪儿？', [
                  ('先读任务清单的站名和目标', 'quest_progress_review'),
                  ('开二维地图，把视图对到任务标记上', 'navigation_information_review'),
              ], 'MAP SCENARIOS', '题面任务可在地图上定位，只看游戏图和目标。'),
        scene('车在地图视野外',
              '二维地图拖远后，你已看不到自己的车。画面还有任务标记。你先把地图对到哪里？', [
                  ('先对到自己的车，看刚玩到哪段', 'navigation_information_review'),
                  ('先对到任务点，看它在路线里的位置', 'navigation_information_review'),
              ], 'MAP', '题面有玩家位置与任务标记两个入口。'),
        scene('没有任务列表的场景',
              '自由漫游没有任务列表。只凭眼前景色，你还没认全这段路。接下来先看哪儿？', [
                  ('开地图，扫一眼周围几个游戏站点', 'navigation_information_review'),
                  ('留在场景里，先转镜头看眼前这一段', 'scene_inspection'),
              ], 'MAP SCENARIOS CAMERA', '漫游场景无任务单，标记来自电子游戏。'),
    ]),
    ('暂停和继续', '按可保存或继续的进度选择下一次怎样开。', [
        scene('中途就得离开',
              '一局玩到中段，你等会得离开，暂停页能保存。下回你想从哪里开始？', [
                  ('先存下来，下次从这个进度接着玩', 'self_selected_goal_progress'),
                  ('下次重开，想把这一段从头再玩一遍', 'practice_seeker'),
              ], 'SAVE SCENARIOS', '保存入口当前可用。重开不要求删除已有档。'),
        scene('有昨天的场景可继续',
              '场景列表里，昨天那项显示能继续，旁边也有一项没开过。今天先玩哪项？', [
                  ('继续昨天那局，接着做留在任务单上的目标', 'stated_objective_progress'),
                  ('先开旁边没玩过的场景，看看它怎么开场', 'w'),
              ], 'SAVE LIBRARY SCENARIOS', '两项均已装，只有昨天那项带题面所说的存档。'),
        scene('离开前的一分钟',
              '你准备退出这次游戏，暂停页能存档，任务清单也还能看。最后一分钟先做什么？', [
                  ('先存进度，让这段下回还能继续', 'self_selected_goal_progress'),
                  ('先看任务清单，记下下回最想接的目标', 'quest_progress_review'),
              ], 'SAVE MAP', '两个入口可用。记下来可由玩家自己做。'),
    ]),
    ('开局环境与显示', '在游戏里调整想看的景色和画面。', [
        scene('快速驾驶挑天气',
              '路线和车都选好了。同一段快速驾驶能用晴天或下雨开局。你怎么开？', [
                  ('先用晴天，看清上次略过的风景', 'scene_inspection'),
                  ('换成雨天，试试看同一处景物会变成什么样', 'available_operation_trial'),
              ], 'SCENARIOS STORE CAMERA', '采用菜单中可选天气，只讨论画面。'),
        scene('熟图换一下时段',
              '你以前都是白天玩这条线。快速驾驶还能换个时段。你想怎么设？', [
                  ('保留白天，照熟悉的感觉玩一段', 'h'),
                  ('换个没试过的时段，看看熟悉的站台是什么颜色', 'a'),
              ], 'SCENARIOS CAMERA', '时段是游戏菜单已显示的选项。'),
        scene('画面更宽还是看得更远',
              '你想多看看沿途景色，设置里同时有视野和视距。你先试哪一项？', [
                  ('先改视野，让眼前画面多放进一截站台', 'a'),
                  ('先改视距，看看远处景物会怎么出现', 'available_operation_trial'),
              ], 'SETTINGS CAMERA', '只调 PC 游戏显示，实际效果按当前机器。'),
    ]),
    ('生涯结算', '回顾任务完成、成绩目标与沿途体验。', [
        scene('没到自己的目标分',
              '想起一局生涯，任务做完了，分数却没到你想要的。那次什么最让你想重开？', [
                  ('想打到自己定的分，开原场景再试一回', 'score_goal_attempt'),
                  ('想找出哪一项目标拖了分，重开验证自己的猜想', 'p'),
                  ('想再看一眼忙任务时略过的那段路', 'w'),
              ], 'SCENARIOS STORE MAP', '回想确有游戏计分的那局，不由游戏分数评价现实技能。'),
        scene('结算超过了自己的目标',
              '有个生涯场景你终于打到了目标分。那一回，什么最值得你接着花时间？', [
                  ('记下来这次的成绩和场景，给自己留份记录', 'game_recording'),
                  ('给相邻场景也定个目标，再进去试一次', 'score_goal_attempt'),
                  ('翻任务单，回想哪项目标当时最让我投入', 'quest_progress_review'),
              ], 'SCENARIOS STORE MAP', '只用题面已有的个人游戏目标和任务。'),
        scene('开完没评分的那一局',
              '想想你做完的一局标准场景。没有生涯计分，那天哪件事让你觉得这趟值得？', [
                  ('照自己的节奏玩完，沿路听听车声就挺好', 'h'),
                  ('走完单子上的项目，还想下次再挑一项做', 'stated_objective_progress'),
                  ('看到没去过的一段，想换场景从另一个站再看一遍', 'w'),
              ], 'SCENARIOS LIBRARY', '可换到计分生涯情境，按实际玩过的场景作答。'),
    ]),
    ('个人档案', '回想游戏进展和车或路线收藏。', [
        scene('档案的进度和车辆',
              '想起打开个人档案时，两边分别能看进度和车辆收藏。你通常在哪一边多停一会儿？', [
                  ('看生涯进展，挑一个接下来想达到的游戏目标', 'quest_progress_review'),
                  ('翻已有车辆收藏，想把还没细看的几辆都过一遍', 'c'),
              ], 'SCENARIOS STORE', '只看档案已有记录，不需要添购车辆。'),
        scene('收藏里有一条熟路',
              '你从收藏里认出以前常玩的路线，也看到一条已装但没启动过的。先去哪条？', [
                  ('开熟的，想再遇到认识的站名和景色', 'h'),
                  ('开没启动过的，看看自己库里还有什么路', 'w'),
              ], 'SCENARIOS PACKAGES LIBRARY', '动作指返回驾驶选单启动已装内容。'),
        scene('回看已经完成的',
              '选场景时，列表里有自己玩过的项目。看到什么，你最容易又点进去？', [
                  ('看到一个目标还差一点，想进去完成它', 'quest_board'),
                  ('看到熟路线记起当时的体验，想再开那一段', 'h'),
                  ('看到自己的成绩，想定更高的数再试一回', 'score_goal_attempt'),
              ], 'SCENARIOS STORE', '可回想档案或游戏场景列表，只用实际进展。'),
    ]),
    ('留下沿途印象', '回想画面、声音和熟悉感。', [
        scene('山中那段还想再看',
              '想起 Saluda Grade 的货运。退出到菜单后，哪一点最可能让你再进一次？', [
                  ('想回去用车外镜头看看那段山景', 'scene_inspection'),
                  ('想听熟悉的柴油声，顺着山路慢慢玩一趟', 'h'),
                  ('想试这条线另一辆已经装好的机车', 'try_available_setup'),
              ], 'SALUDA STORE CAMERA SETTINGS', '只回想当前标准包已有体验。未安装可换其他题。'),
        scene('在站台多停了一会儿',
              '回想游戏里一个你舍不得马上离开的站台。什么让你在那里多待了一会儿？', [
                  ('想换几种镜头，看同一幕怎么构图', 'a'),
                  ('想听站台和车声混在一起，在熟悉的场景里待一会儿', 'h'),
                  ('想看站名和附近路线，下回找这条线的其他场景', 'w'),
              ], 'CAMERA MAP SETTINGS', '可用任一已玩过的本体场景，不需提供真实地点。'),
        scene('第一次给熟图换时段',
              '你以前在快速驾驶给熟图换过时段。想起那次，哪部分最有意思？', [
                  ('光线把同一列车照出了不一样的样子', 'a'),
                  ('还是认识原来的地标，玩起来很熟悉', 'h'),
                  ('想把时段和天气分开，一次只改一项对照看看', 'p'),
              ], 'SCENARIOS CAMERA SETTINGS', '回想游戏已经呈现的环境效果。'),
    ]),
    ('自己改场景或换现成的', '回顾本地创作、已有项目和直接开局的偏好。', [
        scene('建造页的场景副本',
              '想起你用建造页看过的一条已装路线。如果再打开场景列表，你更想做什么？', [
                  ('克隆一个熟悉场景，改一处开场设定试试', 'play_inventor'),
                  ('新建一份场景，先定开场位置，再挑想放进去的内容', 'creative_workflow_plan'),
                  ('先看已有场景的说明，弄清它们哪里不同', 'game_reference_first'),
              ], 'BUILD SCENARIOS', '只使用本地自带编辑器与已有路线。'),
        scene('旧的开场副本',
              '回想一份你自己改过的场景副本。重新打开它，你最想接着做哪一步？', [
                  ('换一套开场画面，看看自己会不会更喜欢', 'a'),
                  ('只改一个开场设置，进场对照前后差别', 'p'),
                  ('给自己记下那次改过的地方和最后的画面', 'scene_edit_process_recording'),
              ], 'BUILD CAMERA SCENARIOS', '只改本地可编辑副本，不要求发布或网络服务。'),
        scene('不用编辑器也能试一趟',
              '回想那条你玩过的快速驾驶路线。下一次在开局菜单，你会先换哪项？', [
                  ('换一辆已经能用的车，看看熟路换个视角怎样', 'try_available_setup'),
                  ('保留原车，只改时段，看同一段景色怎么变', 'a'),
                  ('先不改，照最熟的设定玩一回', 'h'),
              ], 'SCENARIOS CAMERA LIBRARY', '任一兼容路线即可回答，供没用过编辑器的玩家替换。'),
    ]),
]


def make_slot(number, group):
    name, purpose, scenes = group
    slot_id = f'TSCPC{number:02d}'
    variants = []
    for index, (key, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        title, prompt, choices, sources, limit = entry
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'id': f'{slot_id}.{key}', 'scene': title, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['TSC_' + source for source in sources], 'modes': [],
            'options': [
                {'id': chr(65 + choice), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for choice, (label, signal) in enumerate(ordered)
            ],
            'design_purpose': purpose, 'interpretation_boundary': limit,
        })
    return {'id': slot_id, 'number': number, 'scene': name, 'variants': variants}


PACKS = [{
    'id': 'tscpc', 'title': 'Train Simulator Classic（爱好与工作模拟）', 'game_ids': ['steam-24010'],
    'scope': 'Steam App 24010《Train Simulator Classic》Windows 桌面本体及已有路线自带场景。',
    'author_review': 'edition_verified_official_mechanics_checked_and_copy_reviewed',
    'player_trial': 'not_performed', 'status': 'released_exploratory',
    'editorial_notes': [
        '当前标准包随附 Chatham Main Line、Konstanz–Villingen 和 Saluda Grade。年度包路线不同，具名情境均有跨年份替换。',
        '题目关注模式、起终点菜单、学院、视角、游戏任务、存档、环境、档案和本地场景。',
        '12 道主问题，每道有两种替换。另有 4 道跨游戏题，最多补问 2 道。',
    ],
    'modes': [{'id': 'default', 'label': 'PC 本体 · 已有路线与场景', 'initial_variants': {}}],
    'slots': [make_slot(number, group) for number, group in enumerate(GROUPS, 1)],
}]
