"""Original 911 Operator desktop base-game questions grounded in the game UI."""

from question_authoring import SIGNALS


STEAM_MEDIA = 'https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/503560/'


def evidence(key, title, url, kind, supports, limits):
    return {'id': 'OP911_' + key, 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    evidence('STORE', 'Steam · 911 Operator（App 503560）',
             'https://store.steampowered.com/app/503560/911_Operator/', 'official_store',
             ['Jutsu Games 的 911 Operator PC 本体身份', '生涯与自由游戏、角色能力、车辆和装备'],
             '区分 112 Operator 和额外内容。模式和游戏数值不是现实调度依据。'),
    evidence('PATCH', 'Jutsu Games · 911 Operator 开发者更新记录',
             'https://steamcommunity.com/app/503560/discussions/0/350543389013897259/', 'developer_changelog',
             ['班前部署可以保存位置', '班后报告、收入与载具开支', '界面有速度和暂停控制',
              '专家难度没有主动暂停', '可购买或出售车辆和装备', '生涯单城全程模式按已列效率推进'],
             '页面含不同历史版本的条目。只使用与正式 PC 本体界面相符的功能，不引用早期参数或具体快捷键。'),
    evidence('FINAL', 'Jutsu Games · 911 Operator Final Update',
             'https://steamcommunity.com/app/503560/allnews/', 'official_news',
             ['最后更新为本体增补预置城市图，城市包括成都、南京、悉尼、维也纳'],
             '题面以菜单已经显示为前提，不保证可在线下载其他城市。'),
    evidence('MAP', 'Steam · 本体地图和单位、事件列表截图',
             STEAM_MEDIA + 'ss_339eeeada1e77960f51bc37d990952aa7759bbfd.1920x1080.jpg', 'official_ui_capture',
             ['全城图、选中队伍行进线、单位状态栏、事件列表和时间字段'],
             '使用截图中的界面结构；不复用里面的街道、地址和事件内容。'),
    evidence('INFO', 'Steam · 本体事件信息页截图',
             STEAM_MEDIA + 'ss_61cf91a927908f98a5d668522e20cfa48d9add0a.1920x1080.jpg', 'official_ui_capture',
             ['信息页、图标、不同车辆状态及行进线、独立来电与新事件按钮'],
             '只使用操作入口及信息层次，不采用截图事件的经过或现实处置。'),
    evidence('CALL', 'Steam · 本体进线和对话标签截图',
             STEAM_MEDIA + 'ss_3d972cb7edaeee5d8e42af015200f3e7281b422f.1920x1080.jpg', 'official_ui_capture',
             ['已有对话文字、可点击的选择按钮、信息和对话标签', '对话中显示班次计时和游戏速度'],
             '仅确认界面与分支操作。题面不引用截图中的现实安全说明和对话文本。'),
    evidence('TEAM', 'Steam · 本体编组、库存和商店截图',
             STEAM_MEDIA + 'ss_9291d49632e20821f498d6ff2ad99b7475c5b9c3.1920x1080.jpg', 'official_ui_capture',
             ['人员、车辆、装备三类面板', '编组按部门筛选并有新队按钮', '队员各有装备格',
              '车辆资料列出速度、乘员和位置栏', '部署按钮在管理界面下方'],
             '不采用截图中的价格、数值或具体装备功能。所有方案以题面资金、人员与可用格满足为前提。'),
    evidence('ONSITE', 'Steam · 本体现场标签和游戏单位截图',
             STEAM_MEDIA + 'ss_ef7d1d17bedbe84a21609b7f7dc0fe6f761773c8.1920x1080.jpg', 'official_ui_capture',
             ['现场报告可列出已到游戏队伍及成员条目、地图还能显示附近队伍'],
             '只用现场状态作为资源信息。题面不提供现实现场判断或行动步骤。'),
    evidence('FREE', 'Steam · 本体自由游戏选图截图',
             STEAM_MEDIA + 'ss_1d7c073a4f751dfe4a2b10eac83f9012857ef505.1920x1080.jpg', 'official_ui_capture',
             ['城市列表、城市图预览、下载和开始按钮'],
             '以存档里已经加载的地图为准，不要求玩家新下载或提供真实地址。'),
    evidence('REPORT', 'Steam · 本体最近班次结算截图',
             STEAM_MEDIA + 'ss_d2f13a098fe1c25cd2fe096b6fd3b6bf2601f65c.1920x1080.jpg', 'official_ui_capture',
             ['报告列表显示结果和声望变动', '可展开个案记录', '班次汇总显示处理量、声望、收支、队员条目',
              '可切换最近一班与总体页'],
             '不采用截图中的医疗、案件和真实地址文字。汇总帮助回顾，不预测下班分数。'),
    evidence('AWARDS', 'Steam · 本体成就页面截图',
             STEAM_MEDIA + 'ss_ab719cb3e70e75fb067c7bf30f85999441b12461.1920x1080.jpg', 'official_ui_capture',
             ['成就页列出训练、累计班次、声望和生涯相关目标'],
             '只在题面使用玩家已打开的项目，不采用早期截图上的固定数值或授予规则。'),
]


def scene(name, text, choices, sources, limits):
    return (name, text, choices, sources.split(), limits)


GROUPS = [
    ('开班部署', '根据画面里的队伍数量与地图形状安排出发点。', [
        scene('河两边都空着一块',
              '开始部署前，你看见两支同类车队都在河东。河西有路，中间只有一座桥。你怎么摆？', [
                  ('把一支调到河西，两岸各留一支车队', 'systems_builder'),
                  ('两支先留在河东，一支放到桥头方便过河', 'available_operation_trial'),
                  ('放大地图，先比两边可走的路再安排', 'navigation_information_review'),
              ], 'PATCH MAP', '桥、道路和两支队伍均来自题面游戏地图。只问游戏部署与观察。'),
        scene('沿海地图拉得很长',
              '自由游戏开班。地图沿海岸拉得很长，现有的车够摆两处。你想从哪里开局？', [
                  ('往两端各放一支，看看首轮两边能否都接上', 'systems_builder'),
                  ('摆在相邻的两个中段路口，试试中部出发会怎样', 'available_operation_trial'),
              ], 'STORE FREE MAP PATCH', '两个位置都有合法道路，且车队可部署。题面不按真实城市资源布点。'),
        scene('上次的布点还在',
              '你接着玩同一张图，班前部署保留了上回的位置。上次东侧的标记总离得很远。你改哪里？', [
                  ('只把一支挪向东边，方便下班后对照这一处变化', 'p'),
                  ('从头重排几支车的出发点，让中间和两端互相接上', 'systems_builder'),
              ], 'PATCH MAP REPORT', '题面是一份游戏中已有布点的存档。比较不同班次不能排除事件变化。'),
    ]),
    ('班前花钱', '同一笔游戏预算在车辆、装备和储备之间怎样分。', [
        scene('预算只够做一次升级',
              '商店里，一辆新车和两件现有车队能用的装备都买得起，预算只够选一边。你把钱花在哪？', [
                  ('配一辆新车，补出一支独立的小队', 'systems_builder'),
                  ('买装备，把现有的两个空格装上', 'purchase_available_upgrade'),
                  ('先不结账，把两边的价格和人手需求对一遍', 'compare_management_options'),
              ], 'STORE TEAM PATCH', '题面已有人手可编入新车，装备也有空格。购买只涉及游戏库存和预算。'),
        scene('旧车卖了才够添新车',
              '一辆闲置的旧车可以卖掉，所得刚好够换一辆更快的车。你也可以留下旧车备用。你怎么选？', [
                  ('卖掉旧车，用这笔钱购入更快的车', 'purchase_available_upgrade'),
                  ('先留着旧车，下个班次需要扩编还有车可用', 'systems_builder'),
              ], 'TEAM PATCH', '题面里的旧车可出售，且新车当前可买。不保证余额或效率达到任何固定数值。'),
        scene('结算赚到一笔小钱',
              '班次刚结算。赚到的钱够买一件商店装备，但距离增一辆车也只差一点。你选哪边？', [
                  ('现在买装备，下一班就用得上', 'purchase_available_upgrade'),
                  ('先把钱攒下来，等够买车时扩一队', 'self_selected_goal_progress'),
              ], 'TEAM REPORT PATCH', '装备适配且当前可买。继续攒钱是游戏内预算目标，不保证下一班盈利。'),
    ]),
    ('人员与装备编组', '同样的团队人数下，试验编法或稳定分工。', [
        scene('两队都需要老手',
              '两支同部门小队都能开班。你有两名老队员和两名新人，四个人可以重新编组。怎么分？', [
                  ('两队各放一老一新，让两边都有人补位', 'systems_builder'),
                  ('把两位老手放一队，另一队试试新人搭档', 'available_operation_trial'),
              ], 'STORE TEAM', '四名同部门成员可调，车辆座位足够。题面不假设游戏有搭档加成。'),
        scene('空着的装备槽',
              '库存只剩一件装备，两名同部门队员都装得上。一个你经常用，另一个在另一支队。装给谁？', [
                  ('给常用队员，先看看他装上后有什么变化', 'available_operation_trial'),
                  ('给另一支队，把同类装备分到两辆车上', 'systems_builder'),
              ], 'STORE TEAM', '题面的装备符合部门和队员空槽。只判断游戏编组，不设具体装备效果。'),
        scene('新车有名额但人员有限',
              '你刚添了一辆车，车库里有人能把它开出去。也可以让这人补进常用车的空位。怎么排？', [
                  ('让他上新车，下一班多一个地图上的单位', 'systems_builder'),
                  ('先补常用车，让原来的小队多一个成员', 'available_operation_trial'),
                  ('先用部门筛选，对照两辆车的空位和可用队员', 'management_status_review'),
              ], 'TEAM STORE', '新车已达到可部署条件，常用车也有座位。选项只调整开班阵容。'),
    ]),
    ('地图与游戏标记', '从地图、单位和事件三个入口挑最想处理的事。', [
        scene('两处新标记都要同类车',
              '地图同时出现两个要同部门车辆的标记，两处旁边各有一支空闲队伍。你先点哪里？', [
                  ('先派近处那支接眼前标记，再处理另一个', 'available_operation_trial'),
                  ('先安排远点和它旁边的车，把两边的路线分开', 'systems_builder'),
                  ('打开事件列表，核对两条的计时和信息', 'management_status_review'),
              ], 'MAP INFO STORE', '两个虚构标记均已确认部门与队伍可用，没有以现实事件作为判断依据。'),
        scene('地图图标挤成一团',
              '地图上几辆车叠着，单位列表又能看出哪支写着巡逻。你想找到刚空下来的那支。先用哪个入口？', [
                  ('从单位列表找出巡逻的那支，核对它的位置', 'management_status_review'),
                  ('放大挤在一起的路口，沿车的行进线找', 'navigation_information_review'),
              ], 'MAP PATCH', '有重叠的是地图朝向下的图标，不表示队伍真的占同一格。'),
        scene('详情和地图都能看',
              '新事件侧栏已经打开，地图也有它的图钉。还没给它派车。你习惯先做什么？', [
                  ('对照它离哪个空队更近，从地图上选车', 'navigation_information_review'),
                  ('先读侧栏显示的部门标签，再回单位栏找队', 'management_status_review'),
              ], 'MAP INFO', '只用游戏中已出现的标签与可见单位。题面不使用真实类别或地址。'),
    ]),
    ('接线窗口', '处理界面上的已读信息、还没确认的分支和并发提示。', [
        scene('对话里错过一句',
              '游戏来电还没结束，右边的对话框留着前几句。你漏看了一句，下面还能选下一条。你先做什么？', [
                  ('往回翻一眼，把漏掉的那句补上', 'management_status_review'),
                  ('试一条还亮着的选项，看这段对话接到哪里', 'available_operation_trial'),
              ], 'CALL PATCH', '按游戏对话文本和可用按钮回答，不涉及现实通话指令或急救。'),
        scene('来电和新事件同屏',
              '地图底部同时亮起一个新来电和一个新事件，两个入口都还没开。你先点哪个？', [
                  ('选来电，先听完开头再切回地图', 'available_operation_trial'),
                  ('开新事件信息，看地图上哪一侧多了个标记', 'management_status_review'),
              ], 'INFO CALL', '底部是两个游戏界面入口。先点哪个只反映游戏里的操作顺序。'),
        scene('已经接过这段来电',
              '自由游戏里又遇到一段熟悉的来电，下面有两条你都能选的对白。你这回怎么点？', [
                  ('选上次没点的那条，看看游戏会接到什么对白', 'play_inventor'),
                  ('先按熟悉的分支走，把地图上那几辆车接着管好', 'available_operation_trial'),
              ], 'CALL STORE', '题面假定玩家遇到过同一段游戏对白；只问点击不同分支的兴趣。'),
    ]),
    ('时间控制', '版本、难度和时间按钮都按题面可用。', [
        scene('安静的时候想提速',
              '地图暂时没有新提示，几支车还在路上。你现在能调速度，接下来怎么等？', [
                  ('提速走一小段，直到出现新提示', 'available_operation_trial'),
                  ('保持原速，顺便把两处行进线对照一下', 'navigation_information_review'),
              ], 'PATCH MAP', '游戏速度可调，只有题面这段可用才答。提速不承诺自动暂停。'),
        scene('暂停还是继续看变化',
              '你在能主动暂停的难度。一条路线刚改好，另一个标记还没看。你先怎么用时间按钮？', [
                  ('先暂停，浏览没点开的标记和队伍位置', 'management_status_review'),
                  ('保留原速，先看新路线走过一个路口再决定', 'navigation_information_review'),
              ], 'PATCH MAP INFO', '只在支持主动暂停的难度，把暂停当阅读时间。'),
        scene('这一班有点忙',
              '本班能调速。刚才一提速就漏看了两个小图标，时间还够。下一段你怎么设？', [
                  ('改回慢速，把事件列表上的新条目逐条点开', 'available_operation_trial'),
                  ('维持常速，只把单位栏打开，试试少开一个窗口', 'play_inventor'),
              ], 'PATCH MAP INFO', '题面让玩家选择可用的速度和窗口。一个设定不能替玩家处理事件。'),
    ]),
    ('已有派遣如何接下去', '在可用车明确时，选择续接下一处或留住机动。', [
        scene('刚空下来的那支车',
              '左侧单位栏里，一支车完成任务回到巡逻。附近已有一个待办标记，地图另一侧暂时没车。你动哪支？', [
                  ('让这支车先接附近的游戏标记', 'available_operation_trial'),
                  ('这支先补到空出来的一侧，让另一支空车去接标记', 'systems_builder'),
              ], 'MAP INFO', '另一支同类空车可达且能完成游戏标记所示派遣。只涉及界面已知状态。'),
        scene('途中那支有行进线',
              '一支车已经接了任务，地图上还画着它的行进线。你想弄清进度。先查哪里？', [
                  ('打开目标的信息页，看游戏列出的要求有没有变', 'management_status_review'),
                  ('把画面移到行进线附近，看那支车走到哪儿', 'navigation_information_review'),
              ], 'MAP INFO', '地图行进线和事件详情都已显示。选项不要求预知到达结果。'),
        scene('同一地点提示变了',
              '有车已经到游戏标记处，右边的现场页又多了一条队伍提示。你还留着一支机动队。先动哪一步？', [
                  ('打开现场页，看看已有队伍的状态再决定', 'management_status_review'),
                  ('按游戏已显示的同部门追加标记，让空队过去', 'available_operation_trial'),
              ], 'ONSITE MAP INFO', '两个选项只处理游戏显示的状态和追加标记。没有现实分级或现场动作。'),
    ]),
    ('结算之后的一次调整', '用报告中的具体结果决定下班试一件什么事。', [
        scene('错过的都在一个方向',
              '结算报告里，你发现没赶上的几条都在地图同一侧。下一班同一张图，你先改什么？', [
                  ('把一支车的起点往那一侧挪，再对照结果', 'p'),
                  ('先点开那几条报告，核对是哪些步骤没接上', 'management_status_review'),
              ], 'REPORT PATCH', '题面以玩家已从报告认出的位置为前提；末班报告不提供任意热力图功能。'),
        scene('收支比预想的小',
              '这班办完不少事，结算的钱却比你预想少。管理页还能购买或部署。你先做什么？', [
                  ('先看右侧开支和收入，查差额是从哪项来的', 'p'),
                  ('先按手上的预算排好下一班，留着钱等下次再买', 'systems_builder'),
              ], 'REPORT TEAM PATCH', '以结算已列项目作答。不承诺收入与处理量线性对应。'),
        scene('处理量和声望走了反方向',
              '这班处理条数比上一班多，声望却涨得少。你只打算复盘一个地方。先看哪儿？', [
                  ('展开一条有扣分标记的报告，找出结算差在哪', 'p'),
                  ('先记下本班摆法和队伍数，下次改一个地方再比', 'management_process_recording'),
              ], 'REPORT TEAM', '只参照游戏列表和可展开的结算。题面不假设每条报告都有全套日志。'),
    ]),
    ('生涯继续的理由', '回想同城重复和生涯换图各自留下的乐趣。', [
        scene('生涯去了下一座城',
              '回想从前一张生涯地图进到下一座城市的时候。哪件事最让你愿意多玩一班？', [
                  ('想看看新城市会带来什么没见过的事件', 'w'),
                  ('想继续听这座城的来电，把整段生涯串起来', 's'),
                  ('想拿前一城练熟的摆法试试新图', 'available_operation_trial'),
              ], 'STORE MAP', '题面要玩家已有生涯换图经历。不采用任何固定剧情、真实地点或新图解锁条件。'),
        scene('只在一座城打完几章',
              '想起一次单城全程的存档。好几章下来，你最想接着做什么？', [
                  ('为了过下一章，照游戏列出的效率目标再打一班', 'stated_objective_progress'),
                  ('留在这张熟悉的图上，再按自己熟悉的节奏玩一班', 'h'),
                  ('把前几班花钱和布队的变化记下来，看看怎么走到这的', 'management_process_recording'),
              ], 'PATCH REPORT', '单城玩法由开发者更新记录确认。答题以游戏所列效率和玩家已有经历为准。'),
        scene('相同的图出现了不同事件',
              '想一想你连玩同一张城市图的那几班。哪个细节最让你愿意接着玩？', [
                  ('新来电和上次的味道不一样，我想把这座城的经历听下去', 's'),
                  ('熟悉的路还是那些路，班前摆队越来越顺手', 'h'),
                  ('不同事件逼我改以前那套车队摆法，我想试明白哪处要改', 'p'),
              ], 'STORE PATCH MAP', '以自己经历过的班次作答；题面不要求某个事件一定出现。'),
    ]),
    ('自由游戏的选图偏好', '回忆实际启动过的地图，从识路、发现和尝试各选其一。', [
        scene('自由游戏自带的城市',
              '想想你在自由游戏里选过的城市。下一次看到列表时，什么最容易让你点进去？', [
                  ('选一张认不出的路网，进去看看是什么样', 'w'),
                  ('选早就熟悉的那张图，接着按平常的节奏玩', 'h'),
                  ('选与上次差别很大的路网，试试旧摆法哪里会先卡住', 'p'),
              ], 'FREE STORE FINAL', '只考虑列表可开始的城市图。不要求真实居住地、地址或在线下载。'),
        scene('第一次看到城图预览',
              '想起第一次在自由游戏列表里看地图预览。你当时最愿意先做什么？', [
                  ('看看河道和主路把图分成几块，再决定从哪起步', 'navigation_information_review'),
                  ('先去一张没见过的图，在游戏里慢慢认路', 'w'),
                  ('找一张看着顺眼的图，先排一套自己想试的布局', 'play_inventor'),
              ], 'FREE MAP PATCH', '预览只用于选游戏地图和看线路，不作为现实导航或部署资料。'),
        scene('已经玩过两张路网不同的图',
              '想想你玩过的城市图。有的路线很多，有的车总绕回同一个桥口。下回你更想玩哪种？', [
                  ('回桥口那张，我想弄明白几支车怎么错开', 'p'),
                  ('回路线多的那张，我还能找几种没试过的走法', 'w'),
                  ('选自己最熟的一张，按原来的开局接一班', 'h'),
              ], 'STORE MAP PATCH', '按玩家记得的游戏路网回答，生涯和自由游戏地图都可以。题面不保证具体路线。'),
    ]),
    ('翻最近一班', '回顾游戏自带的结算，而不是请玩家作现实复盘。', [
        scene('已经办结的一条来电',
              '结算里有一条你记得的来电，点开还能看到对话。回想你点开它那次，最想看什么？', [
                  ('看看说过的几句怎么接到最后，想把那段游戏故事听完整', 's'),
                  ('对照最后的声望变动和对话分支，弄明白分数怎么来的', 'p'),
                  ('点开后把自己选过的对白和结算结果记下来', 'management_process_recording'),
              ], 'REPORT CALL', '题面假定该条游戏报告有对话可展开；不引用或评估现实处置。'),
        scene('只看一屏结算',
              '想想你刚打完的一班。左边是每条报告，右边是班次总账。你通常会在哪一边多停一会儿？', [
                  ('翻报告里自己记得的那几条，看看它们后来办到哪一步', 'management_status_review'),
                  ('看总账的收入和支出，给下班留出买车或添人的预算', 'systems_builder'),
              ], 'REPORT TEAM', '左、右两区来自本体结算界面。预算方案只有玩家自己决定。'),
        scene('最近一班与总体',
              '报告页能切最近一班和总体。想想你打过好几班的存档。你回看时更在意哪一页？', [
                  ('先看最近一班，记一下这一轮的队伍开支和收入', 'management_process_recording'),
                  ('先看总体，想知道自己定的累计目标还差多少', 'quest_progress_review'),
              ], 'REPORT PATCH', '最近与总体对应游戏已有页面，不假设可以逐班调出任意历史。'),
    ]),
    ('什么会让你再开一班', '用已解锁的目标、奖章和可用设置问真实投入。', [
        scene('打开过成就页',
              '你有一次打完后点开成就页，看到一枚还没拿到的班次奖章。之后更可能做哪件？', [
                  ('照上面列的条件再开一班，把这一枚作为下一次的目标', 'stated_objective_progress'),
                  ('先看已拿到的奖章，补记自己是在哪一段拿到的', 'game_recording'),
                  ('接着玩眼下的存档，照自己的节奏多玩几班', 'h'),
              ], 'AWARDS STORE REPORT', '不要求按某个已过时的成就阈值行动；只看玩家在当前游戏里能见到的条件。'),
        scene('想试试另一档难度',
              '想起那次换难度、准备在同一座城开班时。你当时最想试什么？', [
                  ('想把相同的班前排法再跑一遍，看哪些位置先出现问题', 'p'),
                  ('想看看少用一次暂停会是什么手感，试一班以后再决定', 'available_operation_trial'),
                  ('想达成自己定的这档声望目标，实际试一班看能到哪', 'score_goal_attempt'),
              ], 'PATCH MAP REPORT', '难度选择在题面游戏菜单可用。不同难度下主动暂停能力不同，题目不要求具体专家操作。'),
        scene('同一套布置玩熟之后',
              '回想那张你已经连续玩了几班的地图。开下一班之前，什么更容易让你又点一次部署？', [
                  ('想把两支车的起点换一下，看看会不会跑出新的搭配', 'play_inventor'),
                  ('想守着原来的布置再玩一班，刚好喜欢这种熟练的节奏', 'h'),
                  ('想推进自己定的目标，实际试着把处理条数再抬一点', 'score_goal_attempt'),
              ], 'PATCH MAP REPORT', '游戏地图仍可部署。处理条数是玩家的游戏目标，不保证更换布置会提升。'),
    ]),
]


def make_slot(number, group):
    theme, purpose, scenes = group
    slot_id = f'OP911PC{number:02d}'
    variants = []
    for index, (suffix, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        name, text, choices, sources, limits = entry
        offset = (number + index - 1) % len(choices)
        options = choices[offset:] + choices[:offset]
        variants.append({
            'id': f'{slot_id}.{suffix}', 'scene': name, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['OP911_' + source for source in sources], 'modes': [],
            'options': [
                {'id': chr(65 + option), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for option, (label, signal) in enumerate(options)
            ],
            'design_purpose': purpose, 'interpretation_boundary': limits,
        })
    return {'id': slot_id, 'number': number, 'scene': theme, 'variants': variants}


PACKS = [{
    'id': 'op911pc', 'title': '911 Operator（爱好与工作模拟）', 'game_ids': ['steam-503560'],
    'scope': 'Steam App 503560《911 Operator》PC 本体的生涯和自由游戏，采用游戏内调度界面、车队管理与班次报告。',
    'author_review': 'edition_verified_official_mechanics_checked_and_copy_reviewed',
    'player_trial': 'not_performed', 'status': 'released_exploratory',
    'editorial_notes': [
        '以已玩的 PC 本体模式作答。两种模式共用一份题包，未玩过可换到同一题位的已核实情境。',
        '每题按已经显示的地图、车辆状态、对话按钮或报告作答。场景和选项为原创，只对应游戏内操作。',
        '12 道专属主问题，每道有两种替换情境。另有 4 道跨游戏题，最多补问 2 道。',
    ],
    'modes': [{'id': 'default', 'label': 'PC 本体 · 生涯与自由游戏', 'initial_variants': {}}],
    'slots': [make_slot(number, group) for number, group in enumerate(GROUPS, 1)],
}]
