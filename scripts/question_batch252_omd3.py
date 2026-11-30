"""Reviewed Orcs Must Die! 3 original PC base-game questions."""

from question_authoring import SIGNALS


def evidence(key, title, url, kind, supports, limits):
    return {'id': 'OMD3_' + key, 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    evidence('STEAM', 'Steam · Orcs Must Die! 3（App 1522820）',
             'https://store.steampowered.com/app/1522820/Orcs_Must_Die_3/?l=schinese', 'official_store',
             ['PC 本体身份', '单人和线上合作', '武器、魔法陷阱、战场与额外玩法'],
             '仅采本体机制和题面已开放的关卡。不使用其他续作、模组和 DLC。'),
    evidence('GAME', 'Robot Entertainment · Orcs Must Die! 3 官方玩法页',
             'https://robotentertainment.com/omd3', 'official_game',
             ['战场外至城内的防守', '裂隙、武器和陷阱', '每周挑战、无尽与乱斗模式'],
             '不用宣传中的怪物数量和具体倍率。每周挑战以玩家游戏内能打开的条目为准。'),
    evidence('PC', 'Robot Entertainment · Steam 版发布公告',
             'https://robotentertainment.com/news-archive/2021/6/13/orcs-must-die-3-platform-release', 'official_news',
             ['PC 版战争场景专用的大型机关和布置区域', '巨型弹板与可操作的大型战争机器'],
             '只用可放置区域、角色和本体机关。不给出真实设施或攻击操作。'),
    evidence('SCRAMBLE', 'Robot Entertainment · 乱斗模式机制介绍',
             'https://robotentertainment.com/news-archive/omd3/scramblemode', 'official_news',
             ['一轮乱斗共享裂隙点', '选地图时附带负面词条', '过关后选择增益', '可重抽负面词条'],
             '题面以该次实际出现的词条和仍可用的重抽为准。不依赖固定倍率或能精确抽回的效果。'),
    evidence('PATCH', 'Robot Entertainment · 2021 年 Steam 补丁',
             'https://robotentertainment.com/news-archive/2021/8/11/orcs-must-die-3-august-2021-patch-notes', 'developer_changelog',
             ['Steam 合作波次路线提示和倒计时', '出售陷阱、双格路障、焦油减速', '乱斗重抽和分数规则'],
             '历史补丁用于交叉确认概念。题面不承诺旧价格、固定波次阵容或补丁前操作。'),
    evidence('PLACE', 'Robot Entertainment · 布阵和波次补丁说明',
             'https://robotentertainment.com/news-archive/omd3/1-0-51483-5', 'developer_changelog',
             ['地图格和陷阱预览', '准备阶段可出售', '有些路障可占两格且在小地图显示',
              '每周挑战可限制角色和装备搭配'],
             '以 Steam 版后续补丁交叉核实。所有出售都以题面可卖为条件，避开版本敏感的时间窗口。'),
    evidence('DESIGN', 'Robot Entertainment 开发团队 · 游戏机制答疑',
             'https://www.reddit.com/r/OrcsMustDie/comments/g9qaa0/your_questions_answered_orcs_must_die_3/', 'developer_qa',
             ['骷髅可以投入普通及独特升级', '陷阱的花费、元素和效果取舍', '存在可切换的陷阱配置'],
             '早期答疑只用于和已发行功能交叉确认。不据此断言任何具体未列出的升级效果。'),
    evidence('COOP', 'Robot Entertainment 开发团队 · 合作与战争场景座谈',
             'https://www.reddit.com/r/Games/comments/hk1vzz/ama_robot_entertainment_makers_of_orcs_must_die_3/', 'developer_qa',
             ['《兽人必须死3》的第三人称塔防及裂隙目标', '单人、合作、无尽和每周挑战', '战争场景仍按多波次推进'],
             '只用已在 PC 商店或发行公告确认的内容。不推导人数缩放或联机匹配条件。'),
    evidence('TRAPS', 'Steam 社区 · 本体玩家实搭及配图的陷阱组合记录',
             'https://steamcommunity.com/app/1522820/discussions/0/5532118063936798839/', 'firsthand_gameplay',
             ['PC 版焦油、箭墙、尖刺和路障搭配', '弹板方向能改变游戏兽人的位移'],
             '只交叉确认玩家亲测并展示过的摆放、方向与组合。没有任何效果必然触发的保证。'),
    evidence('DOCK', 'PC 实机回放 · Hidden Dock 无尽配装与结算',
             'https://www.youtube.com/watch?v=cxd_gYVXNGM', 'firsthand_gameplay',
             ['Hidden Dock 可在无尽模式游玩', '焦油、箭墙和路障可用于本体关卡', '有结算骷髅与波次展示'],
             '录像为较早版本。仅采地图模式和基本器械，不沿用旧得分门槛、数值和路线。'),
    evidence('ITEMS', 'PC 实机素材 · 道具和地图菜单展示',
             'https://www.youtube.com/watch?v=YDJo45jcySs', 'firsthand_gameplay',
             ['North Wing、Hidden Dock、Split Stairs 地图及道具菜单', '箭墙、焦油、路障等本体陷阱'],
             '只采真实显示的本体界面项目，不采用玩家榜单结论。'),
    evidence('MAPS', 'Steam PC 玩家实测地图与走向记录',
             'https://steamcommunity.com/sharedfiles/filedetails/?id=2658386189', 'firsthand_gameplay',
             ['North Wing 的门到裂隙和靠墙格', 'Hidden Dock 的两边入口和桥段'],
             '只采作者实际玩过并画出的本体地图结构。不采用玩家的推荐布局或难度结论。'),
    evidence('MODES', 'Robot Entertainment · PC 联机列表、无尽和魔法书补丁',
             'https://robotentertainment.com/news-archive/2022/3/4/2czhac142aqynon93eq3mcaiirdaww', 'developer_changelog',
             ['本体战役、每周挑战、无尽有联机入口', '乱斗合作界面', '游戏中的魔法书、骷髅和战争机器'],
             '只确认菜单和游戏功能，以所在版本可见内容为准。'),
]


def scene(title, text, choices, sources, limit, mode=None):
    return (title, text, choices, sources.split(), limit, mode)


GROUPS = [
    ('地面和墙面怎么接', '比较先给怪物减速还是先扩陷阱覆盖。', [
        scene('箭墙边的一格地',
              '第一波还没开。路边有箭墙，脚下有格能放焦油，也能在前面再装一道箭墙。钱只够一项。先补什么？', [
                  ('把焦油铺在箭墙旁，让兽人经过这段时慢一点', 'systems_builder'),
                  ('先在前面再放一道箭墙，把覆盖往入口延伸', 'available_operation_trial'),
              ], 'GAME PATCH TRAPS', '两处都是本体地图的可放格，预算均够。焦油和箭墙的效果按游戏规则。'),
        scene('同一截路漏过小怪',
              '尖刺格触发后，下一只小怪从同一条路跑过去了。休整时你能再铺一格。你会放在哪？', [
                  ('把新格放在更靠裂隙的位置，给漏过去的再留一关', 'systems_builder'),
                  ('紧挨着原格放，看看前后两个地面格会怎样触发', 'p'),
              ], 'PLACE TRAPS GAME', '按游戏已有尖刺格和路线作答，两格都能放。没有固定冷却、触发或结果保证。'),
        scene('最靠前的位置有天花板',
              '路线上有段低顶，也有一段只剩侧墙。开波前还能装一个机关。你想先在哪段做文章？', [
                  ('先用低顶那一格，试试顶上机关能不能接住第一批', 'available_operation_trial'),
                  ('先补侧墙那段，给原先没覆盖的路加一关', 'systems_builder'),
              ], 'GAME PLACE ITEMS', '两处都可放置且对应陷阱已解锁，按实际可以摆的位置回答。'),
    ]),
    ('路障与虚构来路', '用路线预览检查路障改变了哪一段。', [
        scene('把兽人导过弯',
              '准备阶段有两处能摆路障。预览显示，外侧摆法让兽人绕一段，内侧摆法让它们先走过现有的箭墙。选哪一处？', [
                  ('选外侧，把路拉长，多一段可以边走边补位的空间', 'systems_builder'),
                  ('选内侧，先试试看怪物过箭墙时会不会排到一起', 'p'),
              ], 'PATCH PLACE TRAPS', '两种路线都通到裂隙，且以画面实际显示的虚构路线为准。不涉及真实阻路。'),
        scene('卖掉一段旧路障',
              '上波的兽人都从另一边走。休整时，旧路障还能卖，这回你先怎么调整？', [
                  ('卖掉一段，把路障搬到怪物经过的那边', 'available_operation_trial'),
                  ('先保留布置，看新路线和上一波是不是一样', 'p'),
              ], 'PATCH PLACE TRAPS', '题面明确允许出售，且有合法预览。没有默认任何一波固定从哪一侧来。'),
        scene('一个长格还是两个短格',
              '你已经解锁双格路障。面前能横放一条长的，也能用两段短的排出一个拐弯。你怎么布？', [
                  ('先排成长条，留一个明确的口让怪物通过', 'systems_builder'),
                  ('用两个短格拐一下，试试预览能不能多绕一个弯', 'play_inventor'),
              ], 'PATCH PLACE TRAPS', '两套预算都足够且能摆，预览留有通路。只包含游戏内两格升级。'),
    ]),
    ('这一包金币怎么花', '在可买的魔法工具和下一段花费之间取舍。', [
        scene('剩下的钱只够补一处',
              '准备金币只够补一处。入口陷阱多，裂隙前还有一片空格。你把第一笔钱放哪？', [
                  ('放在裂隙前，给冲过第一段的怪留个后手', 'systems_builder'),
                  ('补在入口，提前接住第一波', 'purchase_available_upgrade'),
              ], 'GAME PATCH PLACE', '两处各有可放格且持有可买的陷阱。不预设入口重开时间或比分。'),
        scene('眼下能装两个便宜格',
              '下一波前，金币买得起两个便宜格，也买得起一个占地更大的机关。两个入口都会开。你怎么花？', [
                  ('两个入口各补一格，把现有空处先填上', 'systems_builder'),
                  ('选一个入口集中放大机关，另一边先靠角色盯着', 'purchase_available_upgrade'),
              ], 'GAME PLACE PATCH', '两种配置当前都买得起，且角色能到两个入口。题目不假定效果大小。'),
        scene('剩一点钱才够梦中组合',
              '你差一点金币就能摆上想试的组合。开波前，眼下的钱也够先补一格。买不买？', [
                  ('先留金币，这波用角色接一接，攒够再放组合', 'self_selected_goal_progress'),
                  ('先补能买的那格，等看看缺口还在不在', 'purchase_available_upgrade'),
              ], 'GAME PATCH PLACE', '组合和单格均已解锁，现时只有单格可支付。未来的金币不保证到账。'),
    ]),
    ('开波后的走位', '平衡角色在哪里做补位与地图另一处的压力。', [
        scene('两路挨着出怪',
              '小地图上两个入口都在亮。一边的陷阱完整，另一边刚漏过一只。你先把角色带去哪？', [
                  ('去刚漏怪的一侧，先盯它最薄的一段', 'available_operation_trial'),
                  ('站在两路合流处，两边一过来都看得见', 'systems_builder'),
              ], 'GAME PATCH', '题面两条虚构路线均可到。角色选择不保证兽人将怎样走。'),
        scene('看见一处新来路',
              '下一波的路线光带出现了，有一条绕开上一波的布阵。开波前还有空。你先查哪里？', [
                  ('沿着新光带走一遍，看它在哪儿和旧路接上', 'navigation_information_review'),
                  ('站到旧路能看见新路的位置，试试一开波两边是否都能顾到', 'p'),
              ], 'PATCH PLACE GAME', '光带仅代表游戏路线提示。关卡中可走位置与当波实际提示为准。'),
        scene('最后一个拐角',
              '一只兽人绕过主阵，离裂隙只剩一个拐角。正面那群还在陷阱里。你先去哪？', [
                  ('转去拐角，接住那只已经漏过去的', 'available_operation_trial'),
                  ('站到裂隙边，把正面和绕过来的都收进视野', 'systems_builder'),
              ], 'GAME STEAM', '只用游戏内裂隙与明确画出的路径，角色可达两处。'),
    ]),
    ('开局带的那组道具', '按玩法找合适的装备搭配，不默认一套通用。', [
        scene('还有一个装备位',
              '开局选道具，最后一格能放减速陷阱，也能带一把自己常用的备用武器。你带哪个？', [
                  ('放减速陷阱，想把前面两种机关接成一套', 'build_alchemist'),
                  ('带常用的武器，遇到没覆盖的路就自己过去补', 'try_available_setup'),
              ], 'STEAM GAME ITEMS', '两个道具都是本体中已解锁、允许带进本关的装备。题面不依赖固定格数。'),
        scene('这张图有两种放法',
              '地图里的第一段有墙，第二段只有地面。你还能选一个陷阱。想先补哪段？', [
                  ('带地面陷阱，把两个不同的防守段连起来', 'build_alchemist'),
                  ('带另一种墙面机关，把第一段变成新的组合试一轮', 'play_inventor'),
              ], 'GAME PLACE ITEMS', '不同陷阱按可放表面摆放。新增装备都已解锁，位置没有脱离本体规则。'),
        scene('回去试一件少用的道具',
              '你重开一关熟图。备选道具里有一件几乎没用过，换上它就得收起一件老伙计。怎么带？', [
                  ('换上少用的，看看在熟图里能碰出什么新搭配', 'play_inventor'),
                  ('保留那件老道具，只换它在地图里的位置', 'try_available_setup'),
              ], 'STEAM GAME ITEMS', '换装发生在开局选择阶段，不允许随时替换。再布置时仍看格子可用。'),
    ]),
    ('魔法书里的骷髅', '选择先省对局造价还是先加强常用组合。', [
        scene('骷髅够升一项',
              '魔法书里，你常用的两个陷阱都有可点升级。骷髅只够一项。你先点什么？', [
                  ('先点能降低花费的那项，下一关试着多摆一格', 'purchase_available_upgrade'),
                  ('先加强几乎每一关都带的核心陷阱，让原有搭配更稳', 'build_alchemist'),
                  ('先对照两条升级说明，看看它适合你的哪套配装', 'compare_available_setup'),
              ], 'DESIGN STEAM ITEMS MODES', '两个升级都显示可选。具体成本与升级效果均按这份存档。'),
        scene('特殊升级有两个选择',
              '一个陷阱有两个已开放的特殊升级。一个和你常带的道具更搭，另一个可以换一种玩法。你先装哪个？', [
                  ('选能接入主力配装的升级，先让现在这套跑起来', 'build_alchemist'),
                  ('装没试过的那项，在一张熟图观察它会怎么改变布阵', 'play_inventor'),
              ], 'DESIGN STEAM GAME', '只问该陷阱实际出现且可装的升级。没有默认任何陷阱必有这两种选项。'),
        scene('拿到几枚新骷髅',
              '通关后多了几枚骷髅。买得起一个已开放的配装升级，也能存着等下一个。你怎么用？', [
                  ('先点买得起的升级，下一关试一下', 'purchase_available_upgrade'),
                  ('先留着，把自己想试的另一套配装凑齐', 'self_selected_goal_progress'),
              ], 'DESIGN ITEMS DOCK', '花费骷髅发生在对局外。没有固定奖励数量，也不假定可以退回购买。'),
    ]),
    ('大场景的内外两段', '按战场场景自己愿意先投入的那一段布置。', [
        scene('大机关放城外',
              '战争场景准备时，城外有格能放巨型弹板，门内也有能补的小格。金币只够先做一边。你选哪段？', [
                  ('先放城外的巨型弹板，试试大波过来时会怎样', 'available_operation_trial'),
                  ('先补城门内，把进门后的几段防守接起来', 'systems_builder'),
              ], 'PC GAME COOP', '题面是本体战争场景且巨型弹板已开放。没有保证能弹动所有类型的怪物。'),
        scene('城门没有马上失守',
              '战争场景开波了，城外大机关已经摆好。门内的普通机关也在跑。你把角色放在哪一段？', [
                  ('去城外操作已经架好的战争机器', 'available_operation_trial'),
                  ('先留门内，盯住从城外机关旁漏进来的兽人', 'systems_builder'),
              ], 'PC GAME COOP MODES', '题面已摆下可操作型号，室内位置可达。具体效果只按照游戏状态。'),
        scene('普通走廊的前后两段',
              '一张普通图没有城外大场地。门口有空格，裂隙旁还有一段窄廊。开波前你想先摆哪一截？', [
                  ('先摆门口，看看第一波会不会在这里慢下来', 'available_operation_trial'),
                  ('先在窄廊串两种小陷阱，把后面的路线接起来', 'systems_builder'),
              ], 'GAME PLACE TRAPS', '这一替换题是普通本体关，可用基础陷阱。可放地面和资金按题面。'),
    ]),
    ('下一张图和词条', '在已知规则、较陌生的玩法和既有配装间取舍。', [
        scene('乱斗的两张候选图',
              '乱斗给你两张图。熟图的负面词条正好限制主力配装，另一张没打熟。你选哪张？', [
                  ('进熟图，换一件不受词条影响的已解锁道具', 'build_alchemist'),
                  ('走那张陌生图，想边守边摸清它的路线', 'w'),
                  ('重抽熟图的负面词条，再决定走哪张', 'available_operation_trial'),
              ], 'SCRAMBLE PATCH MODES', '题面仍有重抽、可选地图与可换道具。不能保证抽到更轻的负面。'),
        scene('乱斗过关选增益',
              '刚过一张乱斗图，选增益的面板弹出来。你能让常用墙陷阱更强，也能选更适合自己走位的效果。你拿哪个？', [
                  ('加强墙面陷阱，下一关接着围绕这套布阵', 'build_alchemist'),
                  ('选适合自己走位的效果，换一种由角色补位的打法', 'try_available_setup'),
              ], 'SCRAMBLE GAME', '以当局已显示与可选的增益为准，不假设有固定倍率或下一张图必然适配。'),
        scene('战役选回自己玩过的图',
              '两张战役图都已经能重玩。一张上次漏了几只，另一张你还没看清最后一段。你先回哪张？', [
                  ('回漏过兽人的那张，想找出是哪一波走偏了', 'p'),
                  ('回路线还不熟的那张，把后半段亲自走清楚', 'w'),
              ], 'GAME STEAM PATCH', '替换题用正常战役重玩，不需要乱斗经验。两张都已开放。'),
    ]),
    ('单人节奏或搭档配合', '根据所选的实际玩法，回想是怎样分担照看的。', [
        scene('自己跑两条路',
              '单人打双路图时，想起一波你经常来回跑。后来你最想改哪件事？', [
                  ('把机关挪向合流处，让自己少往返一趟', 'systems_builder'),
                  ('反复练两路之间那段走位，想让补位越跑越熟', 'practice_seeker'),
                  ('换另一套好上手的道具，看看能不能少分神', 'try_available_setup'),
              ], 'STEAM GAME PLACE', '单人角色和已解锁配置可用。只回想游戏里自己经历过的来回补位。', 'solo'),
        scene('单人试过一条备用路线',
              '回想一次单人开波。第一套陷阱没跟上，你换到过另一截路挡怪。那次什么让你想接着试？', [
                  ('想弄清原先漏怪的是哪段，再只改那里', 'p'),
                  ('意外发现另一处布阵也能玩，想用它再排一版', 'play_inventor'),
              ], 'STEAM GAME PATCH', '布阵在题面可重新编辑的阶段进行。两项均以已有路径经历为前提。', 'solo'),
        scene('独自守熟的一波',
              '想起单人打过很多次的一关。再开时，哪件事最让你愿意重复那一波？', [
                  ('练熟出怪后的几次转身和补位，想比上次顺', 'practice_seeker'),
                  ('喜欢这个关卡安定的节奏，想照自己熟悉的样子再守一回', 'h'),
                  ('拿另一个已解锁的战法师试一波，看看自己的习惯会不会变', 'try_available_setup'),
              ], 'STEAM GAME ITEMS', '回顾本体存档已经解锁的角色和关卡。不假定角色一定有不同属性。', 'solo'),
        scene('联机时两个人一条路',
              '回想双人开波，有次你们都跑到同一条路，另一边暂时空着。下一次你最想怎么和对方配合？', [
                  ('先商量各照看一边，轮到需要时再叫对方过来', 'social_spark'),
                  ('把机关改到两路合流处，你们就能一起盯那一段', 'systems_builder'),
              ], 'STEAM COOP PATCH', '限双人线上已有合作体验。两种安排不要求语音或固定队友动作。', 'coop'),
        scene('搭档那段机关很奇特',
              '想起跟朋友联机。他放了一组你没见过的机关，你手里正好有一个能接上的。那次你想怎么做？', [
                  ('先问他想怎么玩，顺着他的主意合搭一段', 'social_spark'),
                  ('在旁边可放的位置加一格，想试出新连动', 'play_inventor'),
              ], 'STEAM COOP TRAPS', '两人都持有各自使用的道具和许可格，配合不涉及互相售卖或共享资金的假设。', 'coop'),
        scene('联机重打同一关',
              '你和搭档过了一关，最后有一路总靠临时补位。下回重打时，什么最让你想接着玩？', [
                  ('和搭档提前约好谁补哪一边，试出更合拍的分工', 'social_spark'),
                  ('保持分工，单改那一段陷阱，找出以前为什么漏', 'p'),
                  ('想试一组没配过的机关，把临时补位变成两人一起试的新玩法', 'play_inventor'),
              ], 'STEAM COOP GAME PATCH', '保留两名玩家已有的配合体验；优先选择不需要对方临时表现的场景细节。', 'coop'),
    ]),
    ('无尽与每周挑战', '辨别更喜欢长期改阵、理解额外限制，还是追自己的成绩。', [
        scene('无尽一波之后又一波',
              '回想打过的无尽局。一开始的布阵后来跟不上了，是什么让你想继续多守一波？', [
                  ('想换几处机关，把后半局的路线重新接顺', 'systems_builder'),
                  ('想过自己定的波次数，接着试到上次没到的那一波', 'score_goal_attempt'),
                  ('想留着这套阵看看，还能跑出什么没见过的配合', 'play_inventor'),
              ], 'GAME COOP DOCK', '题面已有继续推进的游戏机会。不设无限续玩或固定波次数门槛。'),
        scene('带限制的每周挑战',
              '想起你选过的一关每周挑战。那次界面写着限制，你最愿意先做哪件事？', [
                  ('照游戏列的配置试一局，完成眼前这项挑战', 'stated_objective_progress'),
                  ('想挨个看限制怎样卡住平时的打法，再试一项改动', 'p'),
                  ('试试用手头给的道具，拼一套平时不会带的机关', 'play_inventor'),
              ], 'GAME COOP STEAM PLACE MODES', '以玩家已经能看到并玩过的挑战为准，不要求今日活动或联网排行。'),
        scene('一张战役图的最后一波',
              '想起一张你一直能防住开头、最后一波才漏怪的普通图。什么最让你想再开？', [
                  ('想找出最后一波从哪儿绕出去，试着只补那个口', 'p'),
                  ('想把自己定的裂隙目标打出来，再跑一遍看看', 'score_goal_attempt'),
                  ('想不用原来的打法，挑另一套道具试完整一关', 'play_inventor'),
              ], 'STEAM GAME PLACE', '替换题面只需普通战役经验。裂隙目标是玩家自行选的游戏分数。'),
    ]),
    ('熟图重玩', '从本体地图里回顾熟悉感、探索和专门调整。', [
        scene('再回到 North Wing',
              '重回北翼（North Wing），从门口到裂隙的那段路你已经熟了。你最想怎么打这回？', [
                  ('照第一次守住的摆法再放一遍，喜欢开场就知道怎么跑', 'h'),
                  ('把同一套陷阱放进靠墙那段，对照以前摆在路中的差别', 'p'),
                  ('换成自己没配过的一组地面机关，看看会不会有新连动', 'play_inventor'),
              ], 'ITEMS GAME PLACE MAPS', '门到裂隙与靠墙路段来自本体地图。本题依照玩家解锁情况判断能否换装。'),
        scene('隐秘码头中熟悉的一截',
              '回想隐秘码头（Hidden Dock）那一局。两边都曾走过怪，再进去你最想看哪边？', [
                  ('回当时守住的桥段，照熟悉的节奏再排一次', 'h'),
                  ('去上回没顾上的另一侧，沿路看看能摆些什么', 'w'),
                  ('回当时差点漏的一边，弄清出问题的是桥前还是桥后', 'p'),
              ], 'ITEMS DOCK GAME MAPS', '桥段和两侧入口来自本体地图，可从战役或无尽回忆，不指定某一波路线。'),
        scene('换个版本的熟关开局',
              '有一张本体普通图你已经走熟。回去之前，你最愿意给下一局加什么？', [
                  ('安排几次同样的跑法，专门把补位磨熟', 'practice_seeker'),
                  ('挑一组从来没同时带过的道具，试一次新搭配', 'play_inventor'),
                  ('照老办法再玩一局，享受自己熟悉的节奏', 'h'),
              ], 'STEAM GAME ITEMS', '只选本体存档已经允许带入的道具。不给熟练程度或玩法高低排序。'),
    ]),
    ('结算后为什么再来', '区分想达到个人目标、记录自己搭配和理解变化。', [
        scene('少了一枚想拿的骷髅',
              '回想一次结算没到自己的骷髅目标。点再来一局之前，你更想先做哪件事？', [
                  ('想再冲那枚骷髅，实际重开同一关试一次', 'score_goal_attempt'),
                  ('先对照结果，回想哪一段可能让自己没到目标', 'p'),
              ], 'DOCK GAME STEAM', '骷髅数属于游戏内结算。不推断某分数必由单一条件导致。'),
        scene('最后剩下不少裂隙点',
              '回想一局结算时，裂隙还剩不少点，你对摆法也有印象。重看这一局更在意什么？', [
                  ('想记下这次实际的布阵顺序，下回开同图还能照着找', 'management_process_recording'),
                  ('想找出是哪组机关把两段路线连好了，下一图继续搭', 'systems_builder'),
                  ('想用这张图试一个更高的个人目标，实际重开看看', 'score_goal_attempt'),
              ], 'GAME SCRAMBLE DOCK', '记下属于玩家自记或记忆，不假定游戏提供布阵回放、统计项可比较或下一图可复刻。'),
        scene('记得一次怪物都挤到一块',
              '想一局让你印象很深的陷阱连动。重选道具时，你还想试什么？', [
                  ('把同一组机关换个位置，看看还能不能接上新的效果', 'play_inventor'),
                  ('先只换其中一个机关，想弄清少了它会怎样', 'p'),
                  ('先记下以前用过的路线和摆法，留做自己的关卡记录', 'management_process_recording'),
              ], 'GAME TRAPS ITEMS', '只问《兽人必须死3》现有虚构机关。记录不依赖游戏新增功能。'),
    ]),
]


def make_slot(number, group):
    topic, purpose, scenes = group
    slot_id = f'OMD3PC{number:02d}'
    variants = []
    for index, entry in enumerate(scenes):
        name, text, choices, sources, boundary, mode = entry
        suffix = ('V1', 'ALT1', 'ALT2')[index % 3]
        variant_id = f'{slot_id}.{mode.upper()}.{suffix}' if mode else f'{slot_id}.{suffix}'
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'id': variant_id, 'scene': name, 'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['OMD3_' + source for source in sources], 'modes': [mode] if mode else [],
            'options': [
                {'id': chr(65 + option), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for option, (label, signal) in enumerate(ordered)
            ],
            'design_purpose': purpose, 'interpretation_boundary': boundary,
        })
    return {'id': slot_id, 'number': number, 'scene': topic, 'variants': variants}


PACKS = [{
    'id': 'omd3pc', 'title': '兽人必须死3', 'game_ids': ['steam-1522820'],
    'scope': 'Steam App 1522820《兽人必须死3》PC 本体，单人和双人在线合作，以及本体支持的普通图、战争场景和额外模式。',
    'author_review': 'edition_verified_official_mechanics_checked_and_copy_reviewed',
    'player_trial': 'not_performed', 'status': 'released_exploratory',
    'editorial_notes': [
        '单人和双人合作各出 12 道专属题，每个题位有两次换题。合作题位另备三条原生合作情境。',
        '进度有差异时可在战争场景、乱斗与每周挑战题位换到本体普通关。其他条件按实际解锁内容作答。',
        '只核对游戏里的裂隙、怪物、魔法陷阱、路线、金币和骷髅，以及界面能完成的操作。',
        '主问题共 16 道，最多 2 道补问。版本范围不含付费扩展、其他续作和玩家模组。',
    ],
    'modes': [
        {'id': 'solo', 'label': '单人', 'initial_variants': {'OMD3PC09': 'OMD3PC09.SOLO.V1'}},
        {'id': 'coop', 'label': '双人在线合作', 'initial_variants': {'OMD3PC09': 'OMD3PC09.COOP.V1'}},
    ],
    'slots': [make_slot(number, group) for number, group in enumerate(GROUPS, 1)],
}]
