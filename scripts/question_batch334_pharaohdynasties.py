from question_authoring import SIGNALS, pack


PREFIX = 'PD2951630'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', '世嘉官方简中 Windows 王朝版', 'https://store.steampowered.com/app/2951630/Total_War_PHARAOH_DYNASTIES/?l=schinese', 'developer', '王朝版中文名，爱琴海和美索不达米亚地图、主要派系、家族树、联姻和继承。', '需要持有原版，王朝版独立安装。'),
    reference('BUILD', 'Steam Windows public 25370504', 'https://steamdb.info/app/2951630/depots/', 'store_build_history', '2026-09-17 Windows 正式分支，简中界面。', '按正式分支，不取兼容更新前的缓存版本。'),
    reference('CROSS', 'Creative Assembly 2026 跨平台补丁公告', 'https://community.creative-assembly.com/total-war/total-war/forums/30-total-war/threads/15713-total-war-pharaoh-dynasties-total-war-rome-ii-total-war-attila-total-war-three-kingdoms', 'developer', '2026-09-17 王朝版发布 Steam 跨平台兼容补丁。', '本题包只用单人战役，兼容性不作为题面。'),
    reference('LAUNCH', 'Creative Assembly Steam 王朝版上线公告', 'https://store.steampowered.com/news/posts/?enddate=1721916278&feed=steam_community_announcements', 'developer', '独立安装、家族树、新派系和新地图。', '保留和新版发行有关的段落，跳过同一新闻流其他游戏。'),
    reference('OVERVIEW', 'Creative Assembly 王朝版概览实机', 'https://www.youtube.com/watch?v=6erHiCuh1tQ', 'developer', '新增区域地貌、爱琴海、美索不达米亚和扩充选角。', '只看虚拟地图、人物和界面。'),
    reference('CAMPAIGN', 'Creative Assembly 王朝版战役实机', 'https://www.youtube.com/watch?v=d9gOQytqYgs', 'developer', '王朝系统、家族树、各代交接和战役面板。', '只问政务、人物与回顾。'),
    reference('PATCH', 'Creative Assembly 王朝版 2.0.1 补丁记录', 'https://community.creative-assembly.com/total-war/total-war-warhammer/forums/21-patch-notes-announcements', 'developer', '家族树、继承、法典编辑、每年回合数、季节设置和照片模式。', '只采用标题为 PHARAOH DYNASTIES 的官方记录。'),
    reference('SETUP', 'PC 实玩设置项和逐项截图记录', 'https://totalwar.fandom.com/wiki/Campaign_Customisation_(Pharaoh)', 'firsthand_gameplay', '领袖长生、每年回合数、各遗产跨文化选用、季节效果和地图外观覆盖。', '用标有 Dynasties 的游戏设置，避免原版共用项。'),
    reference('DYNASTY', 'GamingTrend 王朝版 PC 实玩与家族树截图', 'https://gamingtrend.com/reviews/total-war-pharaoh-dynasties-review-a-beautiful-game-that-has-so-much-to-give/', 'firsthand_gameplay', '成为最高统治者或受收养、指定外家继承人、家内继任、次要派系可用宫廷。', '以实际可点到的角色关系为场景。'),
    reference('AGE', 'PC Gamer 王朝版 PC 实玩', 'https://www.pcgamer.com/games/strategy/total-war-pharaoh-dynasties-has-quietly-become-one-of-the-best-historical-total-war-games-ever/', 'firsthand_gameplay', '男性角色三维容貌会随年龄变化，新增两大片区及扩充阵营。', '避免把男性演出对象的特征套给所有角色。'),
    reference('MARRIAGE', 'Steam 王朝版玩家家谱联姻界面记录', 'https://steamcommunity.com/app/2951630/discussions/0/4521136490642980701/', 'firsthand_gameplay', '家族树能为适格成员安排派系内部婚姻，外交另可联姻。', '不推断特定角色或任意角色可选。'),
    reference('ROSTER', 'GameStar 王朝版 PC 实玩与截图', 'https://download.gamestar.de/public/122300/122379/09_2024_064.pdf#page=2', 'firsthand_gameplay', '普里阿摩斯、阿伽门农、新派系、巴比伦单城行省。', '仅地图和开局选择。'),
    reference('PRIAM', 'Steam 玩家记录的王朝版角色简介', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3534003668&l=english', 'firsthand_gameplay', '普里阿摩斯为特洛伊领袖，赫克托耳和帕里斯已纳入同一派系。', '仅采录注明来自王朝版的角色，不使用史料段落写玩法。'),
    reference('ITHACA', '伊塔卡王朝版选角和地图 PC 实机', 'https://www.youtube.com/watch?v=jd_oTIR50-s&t=223s', 'firsthand_gameplay', '次要派系伊塔卡、奥德修斯、海岛开局。', '不把《特洛伊》的伊塔卡独占玩法混入。'),
    reference('DOLPHINS', '王朝版伊塔卡开局资料', 'https://totalwar.fandom.com/wiki/Ithaca_(Pharaoh_faction)', 'firsthand_gameplay', '伊塔卡三海豚旗、奥德修斯、起始波塞冬。', '只用游戏里的具体图标及其在游戏中的关联。'),
    reference('BABYLON', '巴比伦王朝版地图和城镇 PC 实机', 'https://www.youtube.com/watch?v=CQAFGWFfU84', 'firsthand_gameplay', '城市建筑栏、王朝版双河流域、巴比伦开局实际资源。', '只看城市经营、人物和面板。'),
    reference('BABYLONNOTES', '王朝版巴比伦实玩记录', 'https://wiki.twcenter.net/index.php?title=Total_War%3A_Pharaoh_Babylon', 'firsthand_gameplay', '巴比伦单城行省、额外建筑格、食物和木材起始产地、汉谟拉比遗产。', '不引用交战攻略。'),
    reference('MYCENAE', '王朝版迈锡尼的建筑、目标和界面记录', 'https://totalwar.fandom.com/wiki/Mycenae_(Pharaoh_faction)', 'firsthand_gameplay', '王室工坊产青铜，达莫斯农业社区产食物，胜利目标分别列有地标和抱负。', '只用民用建筑说明、菜单和游戏目标类别。'),
    reference('TRADE', '王朝版物资与贸易实玩记录', 'https://totalwar.fandom.com/wiki/User_blog:Mondetactica/TWP_Managing_Resources', 'firsthand_gameplay', '以物换物、游戏内资源和本地产出。', '只用虚构菜单来安排。'),
    reference('LAWS', 'Steam 王朝版玩家记录的汉谟拉比法典', 'https://steamcommunity.com/app/2951630/discussions/0/4843147950367309281/?l=english', 'firsthand_gameplay', '民政法条、不同效果和起草时间、库杜鲁点数。', '不用玩家提供的数值组合或现实法律解释。'),
    reference('LEGACIES', '王朝版古代遗产和派系实玩手记', 'https://totalwar.fandom.com/wiki/Ancient_Legacies', 'firsthand_gameplay', '汉谟拉比组合效果和铭文点，珀耳修斯的抱负类型和王室书记。', '仅问虚拟加成与任务取舍。'),
    reference('DEITIES', '王朝版神祇面板与祭祀建筑', 'https://totalwar.fandom.com/wiki/Deities_(Total_War:_Pharaoh)', 'firsthand_gameplay', '马尔杜克的食物、阿佛洛狄忒的劳动力，爱琴海及双河神祇。', '只使用生产、建筑和界面。'),
    reference('SHRINES', '王朝版各神神龛建筑面板', 'https://totalwar.fandom.com/wiki/Building_(Pharaoh)/Outpost/Religious', 'firsthand_gameplay', '伊什塔尔神龛降低当地管理类建筑造价，马尔杜克神龛提高区域食物。', '不引用具体百分比。'),
    reference('TEMPLES', '王朝版各神神庙建筑面板', 'https://totalwar.fandom.com/wiki/Building_(Pharaoh)/Religion_Buildings/Temples', 'firsthand_gameplay', '伊什塔尔和马尔杜克的分级神庙，以及石材、木材、劳动力成本。', '仅问建设和神恩。'),
    reference('GOALS', 'Steam 王朝版实玩成就记录', 'https://steamcommunity.com/sharedfiles/filedetails/?id=3730715362&l=english', 'firsthand_gameplay', '伊塔卡、巴比伦、迈锡尼各自终极胜利、供奉两神、遗产目标。', '成就目标用于回顾游玩，不采用打法。'),
    reference('LANDMARKS', '王朝版新增地标公告摘录和 PC 实玩记录', 'https://steamcommunity.com/app/2951630/discussions/0/4521136890531342087/', 'firsthand_gameplay', '安努的白庙、乌尔大塔庙是地图地标，区别于整座城对应的建筑条目。', '只看虚拟地图上的可见景物。'),
]


SLOTS = [
    ('新地图第一档选谁', '从王朝版新派系与小派系选择三种不同开局。', [
        ('想试王朝版的爱琴海。你先开普里阿摩斯的特洛伊，还是阿伽门农的迈锡尼？', 'STEAM ROSTER PRIAM',
         [('特洛伊，想看普里阿摩斯和两个儿子怎么一起开局', 'o'), ('迈锡尼，想从阿伽门农那边看这些人物', 's')]),
        ('第一次开两河流域，你先经营巴比伦这座大城，还是从哈尼迦勒巴特的亚述开？', 'STEAM ROSTER BABYLONNOTES',
         [('巴比伦，想看看一座城能管出多少事', 'g'), ('亚述，想玩从没碰过的开场', 'i')]),
        ('在爱琴海开第二档。这次选奥德修斯的伊塔卡小派系，还是继续玩熟悉的大派系？', 'ITHACA STEAM DYNASTY',
         [('开伊塔卡，小岛开局比较新鲜', 'w'), ('留在大派系，想把上次没看完的专属内容补完', 't')]),
    ]),
    ('家族树多了一项选择', '用联姻、收养和族内外继承构成不同的家族抉择。', [
        ('家谱里的成年成员已经能安排婚事。你先看派系里合适的人，还是先看外交菜单里的联姻？', 'MARRIAGE STEAM CAMPAIGN',
         [('看派系里，这些人和家里谁熟我比较清楚', 'o'), ('看联姻名单，想知道家谱能接到哪个派系', 'i')]),
        ('巴比伦收到亚述王朝的收养邀请。你接受，还是继续留在自己的家族线上？', 'BABYLONNOTES DYNASTY CAMPAIGN',
         [('接受，想看看巴比伦进了他的家谱会怎样', 'i'), ('先留在自家，想知道自己这一支能走多远', 't')]),
        ('当上最高统治者后，你可指定自己家里的继承人，也能考虑已收养的外家。你先把谁定下来？', 'DYNASTY PATCH CAMPAIGN',
         [('自家这位，他的成长是我一路看下来的', 'o'), ('已收养的那位，想亲眼看到王位交给另一支', 'w')]),
    ]),
    ('新档的时间怎么走', '用王朝版专属开档设置为人物寿命和节奏提供不同取舍。', [
        ('想多看几代人，又舍不得开局选的领袖。自定义战役时，你开领袖长生，还是保留正常寿命？', 'SETUP CAMPAIGN STEAM',
         [('开长生，让当初选的人陪我把这档走到底', 't'), ('留正常寿命，想亲眼看他以后由谁接班', 's')]),
        ('上一档常来不及在一年里把事做完。新档你增加每年的回合数，还是让游戏年份走快些？', 'SETUP PATCH CAMPAIGN',
         [('增加回合，想慢慢把一个季节过好', 'g'), ('让年份走快点，想早点看到王朝下一代', 'f')]),
        ('新档可以允许选所有文化的古代遗产。你先试跨文化搭配，还是保留眼前派系原来的范围？', 'SETUP LEGACIES',
         [('放开，想试上次开不了的遗产', 'i'), ('留默认，想先把这个派系自己的路线玩透', 'p')]),
    ]),
    ('大城先修哪一格', '用单城行省的建筑格、开局交换和新增生产建筑做决定。', [
        ('巴比伦这一省只有一座城，空格倒比普通城多。你先修产出，还是先起一栋管理建筑？', 'BABYLON BABYLONNOTES ROSTER',
         [('先修产出，接下去几个建设都要花材料', 'q'), ('先修管理，我想先把这座大城的功能开出来', 'b')]),
        ('巴比伦开局有粮食和木材，手头还缺石头。你先用现成的东西交换，还是把建设顺序改一改？', 'BABYLONNOTES TRADE BABYLON',
         [('先换，想把已经看准的项目开起来', 'f'), ('改顺序，把本地手上够料的先做掉', 'r')]),
        ('迈锡尼这回只够修一处。你造产青铜的王室工坊，还是先添产粮的农业社区？', 'MYCENAE ROSTER',
         [('造工坊，有几项计划都在等青铜', 'q'), ('建农业社区，想先把每回合的粮食稳住', 'g')]),
    ]),
    ('新神祇带来的选择', '用王朝版爱琴海、两河神祇，落到游戏里的建设取舍。', [
        ('两河档只够修一座神龛。你选利于粮食的马尔杜克，还是能省部分管理建筑成本的伊什塔尔？', 'SHRINES DEITIES TEMPLES',
         [('马尔杜克，粮食的缺口已经摆在面板上了', 'q'), ('伊什塔尔，我想把一批管理建筑尽早修上', 'g')]),
        ('伊塔卡开局供奉波塞冬。发现阿佛洛狄忒后，你先试她的神龛，还是继续加深对波塞冬的供奉？', 'DOLPHINS DEITIES ITHACA',
         [('试阿佛洛狄忒，想看看省里人手会多多少', 'i'), ('继续供奉波塞冬，想把开局这位神的等级提起来', 't')]),
        ('石材只够做一项。你升级城里的伊什塔尔神庙，还是在另一区域修她的神龛？', 'TEMPLES SHRINES DEITIES',
         [('升级神庙，想让原有的祭祀中心更有成效', 'g'), ('建神龛，另一块地正好要修管理建筑', 'q')]),
    ]),
    ('新增遗产先改哪一栏', '用法典、遗产点数和珀耳修斯的抱负兑现做三种取舍。', [
        ('汉谟拉比法典里，一条民政效果很快能生效，另一条更强但要等。你想先录入哪条？', 'LAWS LEGACIES PATCH',
         [('先录快的，这几回合就能帮到城里', 'f'), ('录更强的，愿意为这个效果多等一阵', 'y')]),
        ('汉谟拉比档攒下了一些库杜鲁点数。你先解锁新法条效果，还是用它立刻完成一项王家研究？', 'LEGACIES LAWS BABYLONNOTES',
         [('开新效果，下一次能在法典里多选一项', 'i'), ('完成研究，这个解锁我已经等了好一阵', 'q')]),
        ('珀耳修斯的王室书记和新抱负可选不同类别。你接与书记同类的抱负，还是先接当回合就想做的事？', 'LEGACIES CAMPAIGN',
         [('接同类的，想把已经定好的书记奖励拿到', 'b'), ('选眼前想做的，奖励少一点也顺手', 'f')]),
    ]),
    ('王朝档这回合先看哪扇窗', '把家谱、条约和小派系的宫廷面板落实到不同动作。', [
        ('普里阿摩斯的档里，赫克托耳和帕里斯已经在同一派系。你先翻家谱看他们的位置，还是先看特洛伊的城市建筑栏？', 'PRIAM STEAM CAMPAIGN',
         [('看家谱，想先弄清这家人的关系', 'o'), ('看建筑栏，先弄明白家里这座城还能修什么', 'g')]),
        ('王朝外交里刚出现可谈联姻的派系，这回合还有一笔物资要谈。你先打开哪一项？', 'STEAM MARRIAGE TRADE',
         [('先谈联姻，想给这档留下新的家族关系', 's'), ('先谈物资，手头的工地还在等材料', 'q')]),
        ('伊塔卡的小派系也开了宫廷和古代遗产。你先弄清宫廷能做什么，还是挑这档想跟的遗产？', 'ITHACA DYNASTY CAMPAIGN',
         [('先看宫廷，想知道这个小派系在那里有谁', 'o'), ('先看遗产，想早点决定这一档主要做什么', 'b')]),
    ]),
    ('这张地图怎么接着逛', '使用王朝版季节、地图新增区域和画面选项。', [
        ('新档里可以保留季节效果，也可以关掉。你想让季节照常起作用，还是关掉后专心经营？', 'SETUP PATCH CAMPAIGN',
         [('留季节，想知道几个季节下来城市会怎么变', 'i'), ('关掉，想照自己的节奏安排建筑', 'g')]),
        ('在两河地图里闲逛时，你想先把镜头拉到安努的白庙，还是去看乌尔大塔庙？', 'LANDMARKS OVERVIEW STEAM',
         [('去白庙，想看看这处小地标怎么做的', 'i'), ('看乌尔大塔庙，想从近处看看它一层层的样子', 'w')]),
        ('遇上崩溃后地图变暗了。你用外观设置固定成繁荣时的颜色，还是让它继续随战役变化？', 'SETUP PATCH',
         [('固定繁荣，更容易看清我刚修好的地标', 'c'), ('照常变化，想留着这档走到哪一段的感觉', 's')]),
    ]),
    ('最记得哪段家族换人', '回看人物年龄、继位和联姻后的三种真实体验。', [
        ('玩过长档的话，更记得领袖慢慢变老，还是家谱里他的下一代第一次接手？', 'AGE CAMPAIGN DYNASTY',
         [('记得变老，越晚看角色越有那几年过去了的感觉', 's'), ('记得接手，本来不常留意的角色成了主角', 'o')]),
        ('收养过别家后，最留在你脑子里的，是对方名字进了家谱，还是当时盘算以后该由哪一家接班？', 'DYNASTY PATCH CAMPAIGN',
         [('记得家谱，两股人原来可以在一张图上看到', 'o'), ('记得继承，到了那时候才想清原先的选择', 'p')]),
        ('完成过一次跨派系联姻后，你更想回看家谱多出来的联系，还是看看两个派系在外交里后来相处得怎样？', 'MARRIAGE STEAM DYNASTY',
         [('回看家谱，想知道老档那两人后来排在什么位置', 's'), ('看外交，有些派系从那之后我就一直留意', 'o')]),
    ]),
    ('新地图上哪点最难忘', '回看伊塔卡旗、巴比伦城省和整张扩展地图。', [
        ('想起伊塔卡的开场，你先想到三只海豚的旗，还是镜头拉开时看到的小岛？', 'DOLPHINS ITHACA',
         [('想到旗，后来在地图上总能先认出它', 'c'), ('想到小岛，开局有种从边上走进大地图的感觉', 'w')]),
        ('在巴比伦那档里，你更记得沿河拉远看城，还是点开只有一座城的那一大排建筑格？', 'BABYLON BABYLONNOTES',
         [('记得河边的画面，拉近能看出和尼罗河很不一样', 'w'), ('记得那排建筑格，一座城里终于能同时管好多东西', 'g')]),
        ('第一次打开王朝版全图，更让你停下的是西侧一下多了群岛，还是东侧出现整片两河流域？', 'STEAM OVERVIEW AGE',
         [('西边，之前没想到能把视角拖过那么多岛', 'w'), ('东边，我想看看巴比伦那片地图怎么画的', 'p')]),
    ]),
    ('旧档最想回看哪页遗产', '从立法、抱负和供奉目标回看不同游戏内里程碑。', [
        ('想起第一次完成汉谟拉比法典的一条法，记得最清的是等它生效的回合，还是自己搭出来的几项效果？', 'LAWS LEGACIES PATCH',
         [('记得等它生效，等了好几轮才看到变化', 'y'), ('记得效果，很少有档能照自己的想法拼在一起', 'b')]),
        ('做完过珀耳修斯的抱负后，你想先看当时选的书记，还是那几个已经完成的抱负？', 'LEGACIES CAMPAIGN',
         [('看书记，我还记得为什么选那个人', 'o'), ('看抱负，想看看自己到底兑现了哪些项目', 'c')]),
        ('两位神都达到最高供奉等级那回，你更记得哪座庙见证了进度，还是点开面板时两栏都到了顶？', 'DEITIES TEMPLES GOALS',
         [('记得那座庙，想起当时把石材都花在哪儿了', 'b'), ('记得面板，两个目标终于一起完成', 'c')]),
    ]),
    ('哪个新增内容还想再跑一遍', '从特洛伊家人、小派系终极目标和迈锡尼目标分类做亲历回顾。', [
        ('玩过普里阿摩斯的一档，你最想重看特洛伊城的开场，还是同一家里赫克托耳和帕里斯的角色页？', 'PRIAM ROSTER STEAM',
         [('重看城市开场，还是想再从那个地方出发', 'w'), ('重看角色页，两人的关系放在同一档里更好看', 'o')]),
        ('在伊塔卡玩到过终极胜利后，你更想再挑战一次同一目标，还是把这项成就留在伊塔卡、另开陌生小派系？', 'ITHACA GOALS DYNASTY',
         [('再跑伊塔卡，想把上一档漏掉的事补回来', 't'), ('换没玩过的小派系，想知道另一张开场地图长什么样', 'i')]),
        ('看迈锡尼老档的胜利页，你更想回顾自己完成的抱负，还是当时在地图上攒下的地标？', 'MYCENAE GOALS',
         [('看抱负，几件原本没想做的事最后也做成了', 'c'), ('看地标，有几处只是看着就能想起那一档', 'b')]),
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
            'interpretation_boundary': '按 Steam Windows《全面战争：法老 王朝版》的单人战役体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.total-war-pharaoh-dynasties', '全面战争：法老 王朝版', ['steam-2951630'],
    'Steam Windows 独立王朝版（public 25370504）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 2951630，2024 年发布的免费独立王朝版，须拥有《全面战争：法老》。2026-09-17 Windows public 25370504。',
           '采用四个新主要派系、伊塔卡、家族树、新版古代遗产和王朝版专属设置。',
           '原版 Steam App 1937780 另有题包，付费 Blood & Sand 不作为必备体验。'),
)]
