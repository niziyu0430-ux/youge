"""Football Manager 2023 PC/Mac career questionnaire, sourced from Sports Interactive."""

from question_authoring import SIGNALS


MANUAL = 'https://community.sports-interactive.com/sigames-manual/football-manager-2023/'
FEATURES = 'https://www.footballmanager.com/features/'


def evidence(key, title, url, kind, supports, limits):
    return {
        'id': 'FM23_' + key,
        'title': title,
        'url': url,
        'kind': kind,
        'checked_at': '2026-11-30',
        'supports': supports,
        'limits': limits,
    }


SOURCES = [
    evidence('STEAM', 'Steam：Football Manager 2023（App 1904540）',
             'https://store.steampowered.com/app/1904540/Football_Manager_2023/', 'official_store',
             ['开发商 Sports Interactive、发行商 SEGA', '桌面单人游戏、有简体中文界面'],
             '仅用于证明版本身份和所列功能，不采用商店发售状态和评测数。'),
    evidence('RELEASE', 'Sports Interactive：FM23 正式发行公告',
             'https://www.footballmanager.com/news/football-manager-2023-out-now', 'official_news',
             ['PC/Mac 完整版及 Steam、Epic、Microsoft Store 发行身份'],
             '用于确认 2022 年发行版本。发行公告不能证明商店今天仍在售。'),
    evidence('RECRUIT', 'Sports Interactive：FM23 Recruitment Revamp',
             FEATURES + 'recruitment-revamp', 'official_feature',
             ['阵容规划可手动排序、加入候选并查看未来赛季', '经验矩阵按发展阶段展示阵容',
              '招募重点可设位置、角色、年龄和交易类型', '招募会议到期合同和球员状态'],
             '阵容规划名单是私下模拟。规划中的调整不会提交首发或签下球员。'),
    evidence('TRANSFERS', 'Sports Interactive：FM23 转会、招募与球探手册',
             MANUAL + 'transfers-recruitment-and-scouting-r4732/', 'official_manual',
             ['追加考察会补充报告', '转会报价可用分期或附加款', '租借报价可设工资比例及未来买断费',
              '通过转会或租借名单处理离队'],
             '不采用固定的报告等待时间或成交概率。可用条款、注册资格及预算按存档。'),
    evidence('TRAIN', 'Sports Interactive：FM23 训练手册',
             MANUAL + 'training-r4731/', 'official_manual',
             ['训练日历按赛程安排，菜单显示训练强度', '个人训练可安排新位置、角色与额外重点',
              '青年及预备队员可加入训练组', '指导小组至少三人'],
             '按玩家管理训练的存档出题。训练效果、适应进度和伤病不作保证。'),
    evidence('TACTICS', 'Sports Interactive：FM23 战术手册',
             MANUAL + 'tactics-r4730/', 'official_manual',
             ['可调丢球后反抢或回撤，夺回球权后反击或保持阵型', '逼抢线、逼抢陷阱和控球队伍指令',
              '定位球可设置落点、分配跑位并保存方案', '可选点球手和队长'],
             '只使用 FM23 现有战术操作。阵型变化和指令不保证比赛结果。'),
    evidence('MATCH', 'Sports Interactive：FM23 比赛手册',
             MANUAL + 'playing-a-match-r4736/', 'official_manual',
             ['赛前可看对手预测阵容与助教战术建议', '比赛中可调整球员位置、角色和指令或换人',
              '可调比赛集锦范围并查看回放', '半场可向球员讲话或交给助教'],
             '换人名额、赛况和可用措辞均按题面已知条件。球员反应未被预设。'),
    evidence('DATA', 'Sports Interactive：FM23 Gameplay Upgrades',
             FEATURES + 'gameplay-upgrades', 'official_feature',
             ['数据中心加入运动战预期助攻（xA）和 PPDA', '可收藏分析图',
              '比赛平板可看传球图与比赛势头图', '数据中心可看同一场中两队传球图对比'],
             '统计图用于查看已呈现的走势。单项指标不证明技术、发挥或战术调整的因果。'),
    evidence('PLAYERS', 'Sports Interactive：FM23 球员手册',
             MANUAL + 'players-r4728/', 'official_manual',
             ['球员角色对应的预期出场时间', '位置熟练度和角色关键属性', '可看球员资料和有限球探信息'],
             '出场预期是存档信息；题面只问可做的排兵和培养，不假设球员必然开心。'),
    evidence('FANS', 'Sports Interactive：FM23 Supporter Confidence',
             FEATURES + 'supporter-confidence', 'official_feature',
             ['俱乐部愿景里并列显示董事会和球迷信心', '球迷反馈可按比赛、转会、战术和阵容阅读'],
             '假定面板已经出现所述反馈，不将球迷意见和董事会要求混为同一项。'),
    evidence('CLUB', 'Sports Interactive：FM23 俱乐部与董事会手册',
             MANUAL + 'club-details-and-board-performance-r4733/', 'official_manual',
             ['俱乐部历史和董事会表现可查询', '俱乐部可提出适用的董事会请求'],
             '只用存档中实际显示的目标和面板；不假定董事会批准。'),
    evidence('FINANCE', 'Sports Interactive：FM23 财务手册',
             MANUAL + 'finances-r4734/', 'official_manual',
             ['可查看转会与工资预算、收支及财务走势'],
             '分期、工资与剩余预算的影响按报价界面与财务页所示，不假定自动获批。'),
    evidence('TIMELINE', 'Sports Interactive：FM23 Dynamic Manager Timeline',
             FEATURES + 'dynamic-manager-timeline', 'official_feature',
             ['生涯时间线按时间排列已发生的里程碑，含高光与挫折'],
             '事件由游戏记录。玩家不能指定哪条经历必定出现在时间线上。'),
]


def scene(title, text, choices, sources, boundary):
    return {'scene': title, 'text': text, 'choices': choices, 'source_ids': sources.split(),
            'interpretation_boundary': boundary}


GROUPS = [
    ('阵容规划', '本季深度、下赛季接班与规划中的候选试排。', [
        scene('下赛季少一个左后卫',
              '阵容规划里，主力左后卫下季合同到期，队里还有个能踢左路的小将。你先做什么？', [
                  ('把小将排进接班名单，这赛季先给他几场试用', 'g'),
                  ('让球探找能直接顶上来的左后卫', 'self_selected_goal_progress'),
                  ('先把两人排进下季阵容，看看各自缺掉时谁能补位', 'systems_builder'),
              ], 'RECRUIT PLAYERS', '排序只改规划，不续约、不调整比赛名单。试用场次由经理另行决定。'),
        scene('一人能补两个位置',
              '阵容规划里，同一名球员在中卫和后腰都靠前。联赛和杯赛挨得很近。你先排哪一版？', [
                  ('让他当杯赛后腰，把联赛中卫的位置空出来，单独比较替补', 'systems_builder'),
                  ('先把他排到最熟的中卫，拿这版轮换方案去试', 'available_operation_trial'),
                  ('把年轻后腰列为杯赛人选，给他留一个能连续上场的安排', 'g'),
              ], 'RECRUIT MATCH PLAYERS', '两套首发均由具备位置资格的队员组成。调整规划不等于提交首发。'),
        scene('经验矩阵偏老',
              '经验矩阵里，常用中场大多已是老将。你只能先跟进一件事。先做哪件？', [
                  ('翻看未来两季中场深度，把每位老将的接班人先排出来', 'systems_builder'),
                  ('创建面向年轻中场的招募重点，看看球探会带回谁', 'self_selected_goal_progress'),
                  ('挑一个青训中场带进一线训练，持续看他跟不跟得上', 'g'),
              ], 'RECRUIT TRAIN', '矩阵展示生涯阶段。邀请青年队员训练不保证发展，球探也不保证找到合适人选。'),
    ]),
    ('球探与招募', '权衡报告完备度、窗口时机和待填的位置。', [
        scene('截止前还差一份报告',
              '转会窗快关了。候选前锋的球探报告还没看全，但俱乐部开价在预算内。你先怎么办？', [
                  ('先报价，争取赶在关窗前谈完', 'self_selected_goal_progress'),
                  ('先让球探补看一场，把报告缺的地方补齐', 'objective_requirement_review'),
                  ('用已有报告比一遍两名前锋的弱点，再定要不要出价', 'p'),
              ], 'TRANSFERS PLAYERS', '已知当前能提交报价且可追加考察。报告回来的时间和成交结果均未知。'),
        scene('租来的替补快到期',
              '招募会上，你发现租来的边锋只能留到赛季末。球探这周只能优先找一类人。你会怎么设？', [
                  ('搜可以再租一季、马上能轮换的边锋', 'self_selected_goal_progress'),
                  ('搜能买断的年轻边锋，留出时间慢慢练', 'g'),
                  ('先按现在的角色试搜，再改角色看候选会差多少', 'p'),
              ], 'RECRUIT TRANSFERS', '招募重点可选交易类型、年龄及角色；题面不要求原租借球员可以续租。'),
        scene('先扩范围还是再跟一个人',
              '主力门将准备离队。球探已经送来一份不完整的报告，你也能把招募重点扩大到另一个联赛。先做哪件？', [
                  ('加派一次专项考察，把这位门将的空白信息补齐', 'self_selected_goal_progress'),
                  ('扩大搜索范围，多看看其他联赛的门将', 'w'),
                  ('先把候选放进下季规划，看看他到队后谁要腾位置', 'systems_builder'),
              ], 'RECRUIT TRANSFERS', '题面假定该联赛在可分配的考察范围内，且当前可追加考察。额外考察不必一次补齐。'),
    ]),
    ('训练安排', '让恢复、赛前合练和培养各有可取之处。', [
        scene('双赛之间的训练格',
              '周中刚踢完杯赛，周末还有联赛。周四还有一格能改，主力有些累，新阵型也没练熟。你填什么？', [
                  ('排恢复，让主力先缓一缓', 'available_operation_trial'),
                  ('留给战术合练，周末要用这套阵型', 'self_selected_goal_progress'),
              ], 'TRAIN', '按存档菜单有恢复和战术训练可选作答。没有固定熟练度增益或疲劳消除。'),
        scene('个人训练重点',
              '你想多用一名年轻边锋。个人训练里，既能让他练另一边，也能补传中。你先安排哪项？', [
                  ('先练另一边，以后能和主力互换位置', 'systems_builder'),
                  ('先补传中，隔一段时间回来看他有没有长进', 'g'),
              ], 'TRAIN PLAYERS', '题面假定新位置和传中重点均可选择，不保证练到某等级。'),
        scene('刚升上来的一名中卫',
              '年轻中卫刚跟一线队训练。你可以安排他随防守组练，也有合规的指导小组。你先把精力放在哪？', [
                  ('先让他跟防守组适应一线队的训练内容', 'available_operation_trial'),
                  ('让他进有资深中卫的指导小组，过段时间再看变化', 'g'),
              ], 'TRAIN', '训练组和指导小组可并存，此处只问先后。题面的小组人数满足至少三人。'),
    ]),
    ('无球与转换', '在真实比赛局面中选择一项具体指令。', [
        scene('反抢没赶上出球',
              '你领先一球。刚丢球，对手已几次从反抢里传出去。暂停后，你先改什么？', [
                  ('切回撤，让球员丢球后先回到位置', 'available_operation_trial'),
                  ('保留反抢，把逼抢线降一档，看看两条线能否靠近', 'systems_builder'),
              ], 'TACTICS MATCH', '修改球队指令与逼抢线是手段。题面不预测后续丢球或球员自动站位。'),
        scene('边路推进卡住了',
              '夺回球权后，你的球队想马上打反击，但边路接应常跟不上。比赛还平着。你怎么调？', [
                  ('让球队先保持阵型，把球留在脚下等队友跟上', 'available_operation_trial'),
                  ('保留反击，只改一侧边路职责，看看是不是接应的问题', 'p'),
              ], 'TACTICS MATCH', '保持阵型和反击是赢回球权后的指令，位置职责可赛中调整。两者均不保证跑位结果。'),
        scene('对手一直从中路出球',
              '对手后腰接球很顺，两侧边后卫的出球却一般。无球指令里能选逼抢陷阱。你先试什么？', [
                  ('试着把球赶向边线，再看对手如何往前传', 'available_operation_trial'),
                  ('不动陷阱，单独对后腰加逼抢，看看问题是不是真在这一点', 'p'),
              ], 'TACTICS MATCH', '引向边路和针对一名球员的逼抢分别是球队与对手指令，不保证封住传球。'),
    ]),
    ('定位球', '落点、跑位和主罚人选择带来不同取舍。', [
        scene('角球第二套',
              '主力中卫一直抢前点，对手最近守得很紧。你要加一套进攻角球。怎么布置？', [
                  ('改打后点，安排另一名头球好的队员去抢', 'available_operation_trial'),
                  ('做一个短角球，让边锋接一下再组织', 'i'),
                  ('保留现有落点，只换抢点人，好看出是不是人选的问题', 'p'),
              ], 'TACTICS PLAYERS', '用 PC 版定位球编辑里的可用送球方式和跑位。不会保证形成射门。'),
        scene('主罚前锋准备休息',
              '常踢点球的前锋今晚坐替补。首发里，一个人罚点球属性更高，另一个是镇定的老队长。你把谁排前面？', [
                  ('先排点球属性更高的队员', 'compare_available_setup'),
                  ('先排老队长，这场我更信他的镇定', 'management_status_review'),
              ], 'TACTICS PLAYERS', '两人均已选入首发且可排点球顺序。只问偏好，不判定哪次一定能罚进。'),
        scene('防角球还要留反击点',
              '下个对手角球多。你在设防守角球，速度最快的边锋既能回来防，也能留在前面。你把他放哪？', [
                  ('把他撤回来，到禁区外接可能被顶出的球', 'available_operation_trial'),
                  ('留一个人在前场，让他等队友断球后往前找他', 'systems_builder'),
              ], 'TACTICS', '按防守角球编辑器实际可用站位指派。同一球员不可同时占两个点。'),
    ]),
    ('临场换人', '同一比分与人手下，先处置眼前哪个问题。', [
        scene('平局，最后一次换人',
              '还剩十五分钟，比分打平。你只剩一次换人机会，替补席有边锋和前锋。你怎么调整？', [
                  ('换上体力足的边锋，继续从那一侧攻', 'available_operation_trial'),
                  ('用前锋换下边锋，试试双前锋能不能打出新配合', 'i'),
              ], 'MATCH TACTICS', '两名替补都可上场且当前阵容能调整。剩余名额按本场，不套用某联赛固定规则。'),
        scene('中卫有牌，右路也漏人',
              '领先一球。中卫背着黄牌，右边锋也快没体力了。你还有一换，替补能补两个位置。先换谁？', [
                  ('换掉背着黄牌的中卫', 'management_status_review'),
                  ('换右边锋，把那一侧先稳住', 'stated_objective_progress'),
                  ('先不换，把中卫的抢断指令调稳一点', 'available_operation_trial'),
              ], 'MATCH TACTICS', '题面假定中卫的个人指令有可调项。更换指令并不能免除犯规或罚牌。'),
        scene('补时前的小将',
              '你领先两球，还有一个换人名额。替补席有一名等首秀的青训边锋，也有熟悉这套战术的老将。你派谁？', [
                  ('让小将上，接下来找机会再给他一点时间', 'g'),
                  ('换上老将，照现在的打法把最后几分钟踢完', 'available_operation_trial'),
              ], 'MATCH PLAYERS', '本场有换人名额，两名替补均可出场。不会保证比分或小将之后的位置。'),
    ]),
    ('报价与续约', '预算、保障与灵活性之间的经营取舍。', [
        scene('一次付清还是分期',
              '引援报价里，首付款付得起，分期也能提交。你还想留钱补一个位置。你会先报哪种？', [
                  ('报一口价，接受这次占掉更多本季预算', 'self_selected_goal_progress'),
                  ('提交分期方案，把现在的钱留出一部分补另一位', 'systems_builder'),
                  ('先对照两种报价在界面显示的预算影响，再决定怎么报', 'compare_management_options'),
              ], 'TRANSFERS FINANCE', '题面两种报价均可提交。预算差异以界面显示为准，对方未承诺接受任一种。'),
        scene('租借报价要不要写买断',
              '你想租一名中场顶半年。报价界面允许加可选买断。这个条款你会怎么用？', [
                  ('加上可选买断，给下赛季的阵容留条路', 'systems_builder'),
                  ('先谈纯租借，把需要填的半赛季空缺补上', 'self_selected_goal_progress'),
              ], 'TRANSFERS', '可选买断不会自动签合同。租借时长、费用和条款以存档允许为准。'),
        scene('续约还是先查替代人',
              '轮换球员的合同快到期了。续约和替代人选都谈到报价了。你先做什么？', [
                  ('约他谈续约，争取让熟悉阵容的人留下', 'self_selected_goal_progress'),
                  ('把两人的工资和报价放一起算，看看哪份方案能落地', 'compare_management_options'),
                  ('先把青训接班人放进下季规划，给他安排几场锻炼机会', 'g'),
              ], 'RECRUIT TRANSFERS FINANCE', '愿意谈约不等于接受报价。最后一项是阵容规划，不承诺合同或未来出场。'),
    ]),
    ('数据中心', '使用 FM23 的分析图决定下一次调整。', [
        scene('助攻少，xA 不低',
              '边锋几轮没有助攻，数据中心的运动战预期助攻却不低。下场要定他的用法。你先做什么？', [
                  ('回看他传出的几个机会，判断是传球还是接应出了问题', 'p'),
                  ('先把 xA 和实际助攻的对照图加到常看列表', 'available_operation_trial'),
                  ('不改边锋，先给他换个类型不同的首发前锋试一场', 'i'),
              ], 'DATA MATCH', 'xA 是机会质量线索，不凭单项统计把少助攻归因于队友。题面假定已有可看的片段。'),
        scene('压迫数字变了',
              '数据中心的 PPDA 显示，你最近让对手传了更多脚才有一次防守动作。你先做什么？', [
                  ('回看对手从哪儿越过第一道逼抢，弄清问题在哪', 'p'),
                  ('只改逼抢线，下轮再看这项数据', 'try_action_variant'),
                  ('先补记这几场的阵型和对手，继续按原打法踢一轮', 'management_process_recording'),
              ], 'DATA TACTICS MATCH', '题面是在描述 PPDA 变化。这个指标受区域、比赛等因素影响，不能单独证明谁不努力。'),
        scene('传球图上的空边',
              '半场平局。平板传球图里左路很热，右后卫却很少接球。你想先怎么处理？', [
                  ('先把右边锋改成更靠边的角色，继续看这一侧怎么接球', 'available_operation_trial'),
                  ('下半场看更完整的集锦，找出右路是没人要球还是传不过去', 'p'),
              ], 'DATA MATCH TACTICS', '传球图记录已发生的传递。角色改变后有没有带来更多接应由实况决定。'),
    ]),
    ('球迷和董事会', '回想哪些反馈让人愿意继续经营这个存档。', [
        scene('一场没人满意的德比',
              '想起一次董事会认可赛季成绩、球迷却对德比表现不满的存档。那条反馈让你更想做什么？', [
                  ('继续留在这家俱乐部，看看下一场德比怎么接上这段故事', 's'),
                  ('把赢下一场德比写成自己的目标，提前按主要对手备战', 'self_selected_goal_progress'),
                  ('翻回比赛录像，找出当时是哪一侧出了问题', 'p'),
              ], 'FANS MATCH', '关注实际收到的球迷比赛反馈；没有德比经验可换题。没有要求改变游戏目标。'),
        scene('球迷惦记卖掉的队长',
              '有次卖掉老队长，俱乐部账上好看了，球迷的转会评价却下去了。后来你最愿意回顾哪部分？', [
                  ('看看这个老队长离开后，队里还有谁能接住他的故事', 's'),
                  ('回头对照卖人后的工资和支出，把这笔账捋清', 'management_process_recording'),
                  ('看看接班人从进队到站稳主力，那段经历最有意思', 'g'),
              ], 'FANS CLUB FINANCE PLAYERS', '题面假定存档已显示这笔交易的球迷反馈。接班与财务变化不能只归因于一人离队。'),
        scene('董事会的计划和自己的计划',
              '回想你接手过的一家俱乐部。愿景页有一项你确实考虑过的目标，你当时更容易被什么带着走？', [
                  ('照着愿景里的明确要求，实际去补那一项', 'stated_objective_progress'),
                  ('坚持自己给这家队定下的打法，哪怕要多等一季', 'r'),
                  ('边踢边看球迷最在意什么，再重新挑目标', 'management_status_review'),
              ], 'CLUB FANS TACTICS', '愿景因俱乐部而异。只有存档里实际参与过的目标值得回想。'),
    ]),
    ('更衣室感受', '从实际排兵和谈话经历辨认玩家重视的东西。', [
        scene('轮换开始有人不满',
              '想起一名球员因为没达到预期出场时间而不满。那次什么最让你想继续处理？', [
                  ('给他连续几次轮换机会，看看他能不能踢出状态', 'g'),
                  ('把联赛和杯赛的轮换一起重排，让队里每个位置都有合适的人选', 'systems_builder'),
                  ('先翻他的预期出场时间和最近出场记录，核对差在哪', 'management_status_review'),
              ], 'PLAYERS MATCH', '出场时间按球员角色和存档判断；出场变化不保证解除不满。'),
        scene('印象最深的半场讲话',
              '想一场你记得半场讲话的比赛。后来回想起来，你更在意当时的什么？', [
                  ('我当时想扮演怎样的教练，所以选了那样一种口气', 'r'),
                  ('球员们的反应，我之后想弄明白他们为什么有人听进去了', 'p'),
                  ('我想记下那次是自己讲还是交给助教，看看后来怎么分工', 'management_process_recording'),
              ], 'MATCH', '支持教练自行讲话或委派助教。题面不坚持玩家必须自己讲，也不评价话术对错。'),
        scene('带过一个后来成主力的小将',
              '回想一名你带进一线训练、后来常上场的球员。里面哪件事最让你舍不得离开那个档？', [
                  ('隔一段就看他的训练和出场，终于等到他站住位置', 'g'),
                  ('从他第一次进名单到成了熟人，那段队内故事我还记得', 's'),
              ], 'TRAIN PLAYERS MATCH', '假定玩家实际带过这样一名球员。成长结果不单由训练或某次上场造成。'),
    ]),
    ('生涯时间线', '从 FM23 实际记录的高光与挫折回想玩家看重的经历。', [
        scene('隔很久打开旧档',
              '隔了很久再开 FM23 的旧档，生涯时间线里还有原来那支球队的记录。你最想先找哪一段？', [
                  ('看看当年从保级到站稳的几件事，是怎么一步步发生的', 's'),
                  ('找出自己当时卡住的那一季，再接着冲原来定的目标', 'self_selected_goal_progress'),
                  ('回看自己在那支队伍给教练和球员定下的做法', 'r'),
              ], 'TIMELINE CLUB', '只看实际已有的时间线和存档状态。具体事件未必在每个存档出现。'),
        scene('记得拿杯，也记得没拿到的那年',
              '想想你那份打了不止一季、时间线上有杯赛记录的存档。回看时，哪部分更让你愿意多停一会儿？', [
                  ('前几年在同一个地方出局，后来那支队终于翻过这一关', 's'),
                  ('夺冠后的下一季，我还想看看同一批人能不能再来一次', 'self_selected_goal_progress'),
                  ('那几个从替补慢慢练到能踢杯赛的球员', 'g'),
              ], 'TIMELINE MATCH TRAIN', '回顾按已发生的记录回答。问题不要求冠军或出局记录一定都在时间线上。'),
        scene('准备换队时回看成绩',
              '想起一次你准备离开执教了很久的俱乐部。点开时间线后，你最愿意记下什么？', [
                  ('把那些一路留下来的助教和球员串成这个档的故事', 's'),
                  ('找出带队的最好名次，换队后就朝更高的名次冲', 'self_selected_goal_progress'),
                  ('把几次改变阵容或引援方向的决定记下来', 'management_process_recording'),
              ], 'TIMELINE CLUB', '时间线已有事件可作回忆入口。记录是玩家自己做的，不假定能编辑游戏里的里程碑。'),
    ]),
    ('比赛复盘习惯', '区分喜欢看比赛、研究问题和试打法的经历。', [
        scene('有一场很想重看',
              '想起一场打完还愿意回看的 FM23 比赛。你通常会挑哪一段多看一遍？', [
                  ('选几次出球被断的镜头，追到是哪一步开始卡住', 'p'),
                  ('选换阵后几次推进，看看自己新布置的两人有没有连上', 'i'),
                  ('选最有戏剧性的转折，那一段能让我想起整场的来龙去脉', 's'),
              ], 'MATCH TACTICS', '录像和集锦以该场实际可查看的内容为准。不用最终比分推断个人能力。'),
        scene('刚改完一条指令',
              '回想一次你在比赛里只改了一条球队指令。改完之后，是什么让你继续盯着那场球？', [
                  ('想看别的条件差不多时，这一条指令有没有造成变化', 'p'),
                  ('想看看自己临时想的踢法，会跑出什么没见过的配合', 'i'),
                  ('想完整看一段比赛，再决定是不是还要动别的指令', 'available_operation_trial'),
              ], 'TACTICS MATCH DATA', '观察调整前后供玩家自行判断，不能证明单条指令决定后续结果。'),
        scene('赛后第一封分析邮件',
              '有一场比赛结束后，分析师的报告进了收件箱。回想那次复盘，你更愿意把时间花在哪？', [
                  ('找数据和场上画面说法不一样的地方，再翻集锦', 'p'),
                  ('把最有用的一张图收藏起来，方便之后继续对照', 'available_operation_trial'),
                  ('记下那场用过的阵容和换人顺序，留着下次排赛程时看', 'management_process_recording'),
              ], 'DATA MATCH TACTICS', '收藏在数据中心对可收藏的图操作；换人记录可由玩家自己记，不暗示自动笔记功能。'),
    ]),
]


def make_slot(number, group):
    topic, purpose, scenes = group
    slot_id = f'FM23PC{number:02d}'
    variants = []
    for index, (suffix, entry) in enumerate(zip(('V1', 'ALT1', 'ALT2'), scenes)):
        choices = entry['choices']
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'id': f'{slot_id}.{suffix}',
            'scene': entry['scene'],
            'text': entry['text'],
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['FM23_' + key for key in entry['source_ids']],
            'modes': [],
            'options': [
                {'id': chr(65 + choice_index), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for choice_index, (label, signal) in enumerate(ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': entry['interpretation_boundary'],
        })
    return {'id': slot_id, 'number': number, 'scene': topic, 'variants': variants}


PACKS = [{
    'id': 'fm23pc',
    'title': '足球经理2023',
    'game_ids': ['steam-1904540'],
    'scope': 'Steam App 1904540《足球经理2023》PC/Mac 完整版，单人俱乐部生涯，一线队经理能亲自管理题面中的事项。',
    'author_review': 'edition_verified_official_mechanics_checked_and_copy_reviewed',
    'player_trial': 'not_performed',
    'status': 'released_exploratory',
    'editorial_notes': [
        '题面采用 FM23 阵容规划、经验矩阵、招募重点、球迷信心、数据中心和生涯时间线，另含训练、转会、定位球及临场调整。',
        '8 道行动取舍和 4 道经历回顾，每道含两次专属换题；另有 4 道跨游戏题，最多补问 2 道。',
        '按有对应权限和实际存档经历的经理回答。题面情境和全部选项均为原创，机制来源逐题标注。',
        'FM23 完整版适用；主机版、Touch、手游、在线对战或迁移到其他年度后的存档可体验的机制另行核对。',
    ],
    'modes': [{'id': 'default', 'label': 'PC/Mac 完整版 · 俱乐部生涯', 'initial_variants': {}}],
    'slots': [make_slot(number, group) for number, group in enumerate(GROUPS, 1)],
}]
