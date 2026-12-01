"""Heroes of the Storm (Battle.net PC, heroes-of-the-storm)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, support, scope):
    return {**source('HS349_' + key, title, url, kind, support, scope), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Blizzard PC 游戏主页：Heroes of the Storm', 'https://heroesofthestorm.blizzard.com/en-us/',
            'official_product', 'Battle.net PC 免费本体、跨暴雪游戏宇宙角色、天赋、坐骑和新英雄萨拉塔斯', '以正常运营的国际服和共同机制为范围。'),
    _source('CN', 'Activision Blizzard：大陆地区服务公告',
            'https://investor.activision.com/news-releases/news-release-details/blizzard-entertainment-and-netease-suspending-game-services',
            'official_product', '大陆旧服属于 2023 年暂停服务范围', '与网易新授权总公告及当前国际服开放公告一并核查。'),
    _source('RENEW', '网易与暴雪：授权续约公告', 'https://ir.netease.com/node/14401/pdf#page=1',
            'official_product', '暴雪旗下作品分批回归中国大陆的授权公告', '未确认《风暴英雄》国服重新开放的日期。'),
    _source('GAME', 'Blizzard：职业、匹配模式与战场', 'https://heroesofthestorm.blizzard.com/en-us/game/',
            'official_product', '快速比赛、自定义、人机、三选一单路乱斗、风暴联赛与巨龙镇/诅咒谷', '不绑定排位赛季轮换或玩家排队时长。'),
    _source('MAP', 'Blizzard：战场机制', 'https://heroes-site-production-eks-prod-euw1-01.heroesofthestorm.blizzard.com/en-gb/battlegrounds/',
            'official_product', '天空殿、蛛后墓、炼狱圣坛、布莱克西斯禁区和永恒战场等地图机制', '只有已经匹配到该图才适用，不把所有图写成各模式常驻。'),
    _source('TW', 'Blizzard 繁中：戰場資料', 'https://heroes-site-production-eks-prod-use1-01.heroesofthestorm.blizzard.com/zh-tw/battlegrounds/',
            'official_product', '繁中战场机制和地图名称；旧中文玩家可识别的地标', '问卷采用简中常用名，繁中地区不等于大陆旧服。'),
    _source('DOOM', 'Blizzard：Towers of Doom 战场', 'https://heroes-site-production-eks-prod-use1-01.heroesofthestorm.blizzard.com/en-us/battlegrounds/towers-of-doom/',
            'official_product', '占祭坛与控制钟塔，通过地图机制影响核心', '不延伸到现实行为。'),
    _source('EXP', 'Blizzard 设计说明：共享经验与经验球', 'https://news.blizzard.com/en-us/article/23227977/introducing-experience-globes-the-first-seasonal-nexus-anomaly',
            'official_product', '小兵经验球、拾取加入全队经验和多人同步成长', '是否继续使用由后续常驻公告核对。'),
    _source('KEEP', 'Blizzard：经验球成为常驻机制', 'https://news.blizzard.com/en-us/article/23391375/the-new-nexus-anomaly-teaches-towers-and-cores-to-be-better-teammates',
            'official_product', '经验球不是仅在测试服的限定玩法', '不使用过期防御塔数值。'),
    _source('HERO', 'Blizzard 官方英雄列表', 'https://heroesofthestorm.blizzard.com/en-us/heroes',
            'official_product', '英雄所属定位、代表人物与技能入口', '赛季数值只引用正式补丁或描述功能。'),
    _source('BW', 'Blizzard：光明之翼', 'https://heroes-site-production-eks-prod-use1-01.heroesofthestorm.blizzard.com/en-gb/heroes/brightwing/',
            'official_product', '友方传送、附近队友回复、闪现治疗与翡翠之风', '只讨论游戏内支援。'),
    _source('FLY', 'Blizzard：弗斯塔德', 'https://heroes-site-production-eks-prod-use1-01.heroesofthestorm.blizzard.com/en-us/heroes/falstad/',
            'official_product', '无需坐骑、飞行能在地图两路间转移', '只问共享经验和地图上的职责。'),
    _source('RAG', 'Blizzard：拉格纳罗斯', 'https://heroes-site-production-eks-prod-euw1-01.heroesofthestorm.blizzard.com/en-gb/heroes/ragnaros/',
            'official_product', '熔火核心和沿单一路线出的熔岩波', '假定当前技能已选择且能用。'),
    _source('LIVE', 'Blizzard：2026 年 11 月 23 日正式补丁', 'https://news.blizzard.com/en-us/article/24315644/heroes-of-the-storm-live-patch-notes-november-23-2026',
            'official_product', '麦迪文传送门、美的两类终极技能、英雄外观、主页启动音乐和萨拉塔斯正式服', '旧服未接触此批内容可换题。'),
    _source('XAL', 'Blizzard：萨拉塔斯正式上线补丁', 'https://news.blizzard.com/en-us/article/24303007/heroes-of-the-storm-live-patch-notes-september-28-2026',
            'official_product', '虚空球、虚空传送门、战场目标与治疗泉水提示', '依据 2026 正式服，不用测试服数值。'),
    _source('TRY', 'Blizzard：试用、英雄配置和表情', 'https://news.blizzard.com/en-gb/article/20638783/heroes-of-the-storm-2-0-open-beta-notes-march-29-2017',
            'official_product', '试用模式、个人生涯、英雄皮肤/坐骑配置、喷漆/舞蹈表情', '只采用后续一直保留的本体界面。'),
    _source('REP', 'Blizzard：本体录像和天赋界面', 'https://news.blizzard.com/en-us/article/19982667/new-replay-and-observer-interface',
            'official_product', '录像可复盘，使用统计或英雄天赋和地图目标信息', '不要求装额外工具。'),
    _source('VIEW', 'Blizzard：录像回放与自定义观战操作', 'https://news.blizzard.com/en-gb/article/16218929/coming-soon-custom-games-observer-mode-and-replays',
            'official_product', '时间轴与播放控制、队伍视角、地图目标、全局观察', '史料与后续录像界面公告交叉核实。'),
]


def _slot(number, scene, purpose, cases):
    variants = []
    for index, (title, prompt, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index], 'scene': title, 'text': prompt,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['HS349_' + key for key in references.split()], 'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按曾玩过的 PC《风暴英雄》规则作答，未接触的地图、英雄或模式可以换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'heroesofthestormpc349', '风暴英雄', ['heroes-of-the-storm'],
    '暴雪 Battle.net PC 本体，按国际正式服和旧国服玩家熟悉的共通玩法。2026 年 11 月国际服仍更新，未查到中国大陆旧服重新开放公告。',
    [
        _slot(1, '这一局从哪个队列开', '比较排队、选英雄和练习。', [
            ('快速模式和单路乱斗正式队列均可开始', '今天就想在时空枢纽打一局。你会带自己最顺手的英雄排快速比赛，还是去单路乱斗三选一？', 'PC GAME CN RENEW',
             [('自选英雄排快速，我就想玩刚想到的那个人', 't'), ('去乱斗，看今天会给我哪三个英雄', 'i')]),
            ('英雄收藏可单人试用并且人机能用已拥有英雄', '拿到一个没玩过的英雄。你会先进试用看天赋，还是去打一场人机看看跟队友配起来怎样？', 'TRY GAME HERO',
             [('去试用，把几层天赋挨着点一遍', 't'), ('去打人机，和队伍一起用才知道顺不顺', 'o')]),
            ('满足排位条件后与同服的好友可排风暴联赛或建自定义', '几位同区好友都在线，也都能排风暴联赛。你会邀他们打排位，还是开自定义挑一张大家想玩的图？', 'GAME VIEW',
             [('打风暴联赛，想看看这支队伍现在是什么水平', 'k'), ('开自定义，选张大家都愿意再玩的图', 'o')]),
        ]),
        _slot(2, '队伍缺的位置怎么补', '比较角色、队内分工和进等候页前的选择。', [
            ('单路乱斗给出己方唯一治疗与喜欢的输出二者', '单路乱斗三选一，给了你治疗和最顺手的输出，队里还没人选治疗。你会怎么选？', 'GAME HERO',
             [('选治疗，队里有人能把大家托住会更好打', 'o'), ('选顺手的输出，想用熟悉的人打出作用', 't')]),
            ('选位前同场能拥有快速比赛的两名不同角色', '和好友排快速，他选了吉安娜。你会拿穆拉丁帮他站前面，还是拿光明之翼，把治疗补上？', 'GAME HERO BW',
             [('用穆拉丁，把前面的位置顶起来', 'o'), ('用光明之翼，更想照顾队里几个来回跑的人', 'y')]),
            ('风暴联赛选人尚有时间可先亮意向或等队友英雄', '联赛还没轮到你锁人，两个熟练的英雄都在。你会先亮出自己更想玩的，还是等队友选完再补？', 'GAME TRY',
             [('先亮出来，让队友早一点知道我想玩什么', 'o'), ('等一等，看阵容最后留下哪个位置', 'b')]),
        ]),
        _slot(3, '经验快够了还要先去哪里', '比较团队与个人位置、共享经验和地图目标。', [
            ('诅咒谷前三级目标刷新与差一点升十且另一人可暂候', '诅咒谷开贡品时，队伍还差一波兵到十级。你会先把经验吃到，还是立刻过去跟队友集合？', 'GAME MAP EXP KEEP',
             [('先吃兵线经验，全队能早点点出大招', 'g'), ('先集合，这波贡品要是没人跟可能就丢了', 'o')]),
            ('天空殿两路同时有小兵经验球时可以取较近或无人一线', '天空殿两条路都掉了经验球。最近这路有队友快到了，另一条还空着。你会先去哪边？', 'MAP TW EXP',
             [('顺手收最近的，把能马上拿到的经验拿了', 'q'), ('去空着那路，近的一路有队友能收', 'y')]),
            ('弗斯塔德飞行可去收另一波共享经验或去友人旁', '弗斯塔德的飞行好了。小地图上一路没人收兵，另一路有队友等你。你会先飞哪边？', 'FLY EXP HERO',
             [('先去空线，把全队经验补上', 'y'), ('飞过去跟队友碰头，想先把人凑齐', 'o')]),
        ]),
        _slot(4, '战场开始变了，先顾哪件事', '比较真实地图目标、控图和资源。', [
            ('巨龙镇双祭坛齐控与中路进入龙骑士的机会', '巨龙镇两座祭坛都亮成己方了。你会赶去中路接龙骑士，还是留在刚点亮的祭坛等队友接？', 'GAME MAP TW',
             [('去中路接龙，机会出现了就想把它用上', 'q'), ('留在祭坛，让位置更近的队友去接龙', 'y')]),
            ('蛛后墓队伍已经够交，最近交币点有队友也可以先再收一波', '蛛后墓的宝石已经够交了。你会先跟队友去祭坛，还是在附近把刚到的一波兵清完再去？', 'MAP TW EXP',
             [('先去祭坛，把大家攒到的宝石交上去', 'q'), ('清完这一波再去，想把眼前的线也照顾到', 'y')]),
            ('末日塔祭坛开放又有附近的钟塔已经变成双方争议点', '末日塔报下一个祭坛要起，边上的钟塔也还能拿。你会先到祭坛等，还是跟队友把钟塔先变成己方的？', 'DOOM MAP',
             [('先到祭坛，出现了就能马上顾到', 'q'), ('先拿钟塔，等会儿祭坛结算会更值', 'b')]),
        ]),
        _slot(5, '到了十级怎么帮这一队', '比较不同英雄真实存在的二选一天赋。', [
            ('光明之翼十级可选闪现治疗或翡翠之风', '光明之翼升十了。队友一会儿散开、一会儿又挤在一起，你会点闪现治疗，还是翡翠之风？', 'BW GAME',
             [('闪现治疗，几个人分开时我也能照顾到', 'o'), ('翡翠之风，想给贴在一块的队友腾点地方', 'b')]),
            ('美十级选择雪球或冰墙，作为游戏画面控制偏好', '美到十级后，你更愿意点能推出大雪球的技能，还是能横在路上的冰墙？', 'LIVE HERO',
             [('点雪球，想试试它沿路滚过去的手感', 'i'), ('点冰墙，想在队友需要时给他们留点空间', 'b')]),
            ('萨拉塔斯当前两个虚空技能选一', '玩萨拉塔斯升到十级，你会选能蓄大的虚空球，还是持续冒出虚空仆从的传送门？', 'XAL LIVE',
             [('选虚空球，想练好把它放出去的时机', 't'), ('选传送门，喜欢它出现后还会持续起作用', 'b')]),
        ]),
        _slot(6, '地图两头要怎样互相顾到', '比较真实幻想技能与同伴/地图关系。', [
            ('选过熔岩波且两路都有兵时可沿一路使用或先保留', '拉格纳罗斯点了熔岩波。一路兵线已到家门附近，另一路还只是屯了一大波。你会用在哪路？', 'RAG EXP',
             [('用在家门前，刚好能帮队里把眼前的线稳住', 'y'), ('用在另一波，想把囤起来的经验一起收回来', 'g')]),
            ('麦迪文当前传送门可用时给队友一个口头或标记提示或暂留', '麦迪文的传送门现在能开，队友还没到同一边。你会先开门给他们选，还是等人到齐再放？', 'LIVE HERO',
             [('现在开，先告诉他们这里能过', 'o'), ('先等等，大家都到场时更好用', 'y')]),
            ('光明之翼有两位不同位置的友方目标，传送可二选', '光明之翼能传送了。一个队友在边路需要治疗，另一个在地图目标旁等你。你会落到哪边？', 'BW MAP',
             [('到边路，想先照顾眼下掉血的队友', 'o'), ('去目标边，先给小队想做的事搭把手', 'q')]),
        ]),
        _slot(7, '还有一点时间用在哪儿', '比较已开放的目标与幻想地图上的并行职责。', [
            ('炼狱圣坛己方惩罚者已随大部队走，可保持同行或顾另一条线', '炼狱圣坛刚赢下惩罚者，队友都跟它走了。你会一起跟过去，还是去补没人顾的那一路？', 'MAP TW EXP',
             [('跟上惩罚者，想跟队友把这个目标用足', 'o'), ('去补空线，队伍有人照顾另一边更踏实', 'y')]),
            ('永恒战场双方不朽者可帮助己方或给队里人提示需要帮忙', '永恒战场换了不朽者站位。你会先帮自家不朽者守一会儿，还是去跟正在打对面不朽者的队友汇合？', 'MAP TW',
             [('留在自家不朽者身边，把队伍少的人补上', 'y'), ('去跟队友汇合，先一起把目标的进度做出来', 'o')]),
            ('布莱克西斯禁区摇旗升度时双点工作可选', '布莱克西斯禁区开了两个信标，队友已经占了一边。你会去陪他守着，还是跑去看看另一个点？', 'MAP TW GAME',
             [('去他那边，先把已经拿到的点守稳', 'o'), ('去另一个，想知道这波能不能同时拿下两边', 'q')]),
        ]),
        _slot(8, '这局前后怎么用界面', '比较外观、录像选择和本体信号。', [
            ('英雄配置在上场前可选已拥有同角色两种视觉搭配', '快速比赛锁定英雄前，你会给他装熟悉的坐骑，还是换上刚拿到、能跟皮肤配色的新坐骑？', 'PC TRY',
             [('留熟悉的，看见它就知道是我常玩的那套', 'a'), ('换新的，进图想看看全套颜色搭在一起', 'c')]),
            ('录像列表可开诅咒谷的目标时刻或聚焦天赋面板', '输了诅咒谷后开了录像。你会先跳到最后一轮贡品，还是先翻那局的天赋面板？', 'REP VIEW MAP',
             [('跳到贡品那段，想知道队友从哪边来的', 'o'), ('先看天赋，想知道自己哪里还能换一种选法', 'b')]),
            ('当局泉水冷却可标记或用正常队伍交流', '这版能把治疗泉水冷却发给队友。小队刚在旁边会合，你会先标一下，还是直接问大家想等还是走？', 'XAL TRY',
             [('标一下，大家看见还要等多久就好商量', 'y'), ('先问队友，想知道他们接下来要去哪儿', 'o')]),
        ]),
        _slot(9, '从地图认出《风暴英雄》', '回顾不同战场的标志性反馈。', [
            ('诅咒谷三份贡品后乌鸦领主的诅咒变换整张地图', '诅咒谷凑齐第三份贡品时，你更记得乌鸦领主出声，还是原本难推的兵线一下变了？', 'GAME MAP TW',
             [('是乌鸦领主，那声音一响我就知道发生了什么', 'a'), ('是兵线的变化，几个人攒的东西总算有了用', 'f')]),
            ('天空殿机关激光及守护者作为两类体验', '天空殿刚占下神殿时，你更记得光束开始打建筑，还是队友留在神殿里对付守护者？', 'GAME MAP TW',
             [('光束开始动起来，地图一下子有了声势', 'a'), ('队友还在旁边，记得是一起把进度撑住的', 'o')]),
            ('永恒战场两不朽者分别对峙与后续沿线前进', '永恒战场那局，你更记得两个不朽者在中央对上，还是赢下来的那个跟队伍一起沿兵线走？', 'MAP TW',
             [('记得中央两个大家伙对上，从远处就认得这张图', 'a'), ('记得一起走，争过的目标终于成了队伍的帮手', 'g')]),
        ]),
        _slot(10, '哪件事让你觉得队里真的一起玩了', '回顾共享队伍反馈、合作和看地图的手感。', [
            ('团队共同升十可同时选不同英雄终极技能', '第一次看见五个人一起到十级，你更觉得有意思的是一起变强，还是每个人突然多了不同的大招？', 'GAME EXP KEEP',
             [('一起变强，前面不同线路的人都帮到了这一下', 'o'), ('不同的大招，可以开始想这几个人怎么配起来', 'b')]),
            ('伏斯凯亚为支援可以共同乘坐保护者并分开操纵', '如果坐过伏斯凯亚的双人机甲，你更记得自己那部分怎么操作，还是另一个人跟你配合的感觉？', 'MAP TW',
             [('记得自己的手感，一台机甲还真得分开操纵', 't'), ('记得两个人配起来那会儿，彼此都知道对方在做什么', 'o')]),
            ('炼狱目标达成后出现惩罚者的效果及队友反应', '炼狱圣坛刷出惩罚者时，你更记得大家好不容易把圣坛进度做完，还是突然又有个大家伙跟上来？', 'MAP GAME',
             [('记得进度做完，大家磨了挺久才拿下', 'g'), ('记得大家伙跟上来，那段画面比数字更鲜明', 'a')]),
        ]),
        _slot(11, '回到大厅还会聊起谁', '回顾角色组合、队伍风格与跨作观看印象。', [
            ('吉安娜与凯瑞甘为不同暴雪游戏英雄同场', '同场见到吉安娜和凯瑞甘时，你更容易记住来自两款游戏的人一起出现，还是她们各自在队里做的事？', 'PC HERO',
             [('记得两个人同场，喜欢原本分开的故事碰到一起', 's'), ('记得她们在场上干什么，关注两人的技能能不能接上', 'b')]),
            ('快捷表情轮有喷漆和可选的跳舞动作', '一局里大家等开门时乱用表情，你更记得有人做的舞，还是地上那一排临时摆出来的喷漆？', 'TRY PC',
             [('记得那段舞，原来这个英雄还能这样动', 'o'), ('记得喷漆，半天才发现几个人凑出同一排图', 'a')]),
            ('更新首页会更换启动音乐，收藏同时增添新造型', '新版本的时空枢纽，你更容易记住换过的启动音乐，还是收藏里添的英雄新造型？', 'PC LIVE',
             [('记得音乐，以前回来一开游戏就会听它', 'a'), ('记得造型，正好会翻下这个英雄又有了什么外观', 'c')]),
        ]),
        _slot(12, '玩过一局最想把什么记下来', '回顾排队排名、单路偶遇与录像价值。', [
            ('风暴联赛被允许根据自己排名和不同英雄表现思考成长', '风暴联赛打一阵回来，你更记得排名跨过一档，还是终于把两个以前拿不出手的英雄练熟？', 'GAME HERO TRY',
             [('记得排名那一下，有个明确的结果能看', 'k'), ('记得英雄练熟，现在选择多了会更自在', 't')]),
            ('单路三选一容易抽到不熟角色与不同队友搭法', '单路乱斗给你一个不常用的英雄，那局过后你更记得自己意外玩顺了，还是队友跟你搭出一套新花样？', 'GAME HERO',
             [('我居然能玩顺，下一次抽到他还想再选', 't'), ('记得队友的搭配，没想到选到一起也能配合', 'o')]),
            ('录像图层可以看不同队伍视野，也有回放时间轴', '用录像再看一次同一波时，你更喜欢看队友那边原来发生了什么，还是盯自己第一次走错的地方？', 'VIEW REP',
             [('看队友那边，打的时候好多事没看见', 'o'), ('盯自己那一段，下回想把这个失误改掉', 't')]),
        ]),
    ],
    SOURCES,
)]
