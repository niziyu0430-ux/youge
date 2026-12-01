"""Original Planet Zoo 2 Windows base-game questionnaire."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/3219030/Planet_Zoo_2/?l=schinese'
MANAGEMENT = 'https://store.steampowered.com/news/posts/?enddate=1790179313&feed=steam_community_announcements'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/3219030'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'PZ2_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中本体 · 动物园之星 2', STEAM,
           '2026-10-13 正式推出 PC 版，支持简体中文界面、音频和字幕。生涯、品牌事业和沙盒均为本体玩法。',
           '正式 Windows 标准版；排除初代、豪华版六种动物及付费装饰。', 'official_store'),
    source('OPEN', 'Frontier 指南 · 开设第一座动物园', 'https://www.youtube.com/watch?v=Sj11G_B-CrU',
           '00:57 游客道路，01:18 商铺，01:57 员工/动物设施，02:41 招聘，03:07 领养，03:32 栖地，04:10 展示箱，04:37 开园。',
           '这些是游戏建设和管理界面；题目中的施工顺序是玩家偏好，不是前置硬条件。'),
    source('MANAGE', 'Frontier 官方 Steam · 动物园日常管理', MANAGEMENT,
           '可在同一模式的 Planet Hub 查看和前往地点、管理动物交易、存储和研究；可雇教育员讲解，布科普牌，设置工作区，查看园区评分。',
           '管理读取或选择游戏内置项目，不涉及现实雇佣、设施施工、动物治疗或网络交易。'),
    source('WELFARE', 'Frontier 官方 Steam · 栖地、繁盛状态及研究', MANAGEMENT,
           '不同动物的栖地需求分别显示；研究可解锁新物件，并可向 Thriving 状态及放归条件推进。',
           '仅处理动物数据面板和已开放的游戏物件，无现实保育要求或疾病细节。'),
    source('AVIARY', 'Frontier 演示 · 鸟舍和共栖', 'https://www.youtube.com/watch?v=ak4Kf8qvakc',
           '鸟舍可设立柱和网罩、配置景物，适宜的鸟舍可让游客走入；开发者演示蛇鹫、长耳鸮、大犀鸟与马来貘共栖。',
           '不假定所有鸟舍能走入或物种能混养；以当时已体验的原版可用选项为准。'),
    source('AVIARYPRESS', 'Frontier 鸟舍新闻稿 · 长耳鸮与可通行鸟舍',
           'https://www.gamespress.com/SOAR-INTO-PLANET-ZOO-2S-NEXT-FEATURE-FOCUS-WITH-THESE-FREQUENT-FLYERS',
           '官方同期开列长耳鸮求偶及筑巢、大犀鸟与马来貘，以及通过支撑立柱生成鸟舍覆盖。',
           '题面以鸟舍内置建造工具和观察记忆为准，不将鸟类行为写成必触发。', 'publisher_press'),
    source('AQUA', 'Frontier 演示 · 水族箱与乌翅真鲨', 'https://www.youtube.com/watch?v=jsLHNtDAm8s',
           '本体有水族箱、乌翅真鲨、蓑鲉等纯水生物种，可做水下游客通道和水族箱景观。',
           '不提供水质、过滤参数或配养操作。正式 Steam 另确认玳瑁、淡水和海水水族箱。'),
    source('BUILD', 'Frontier · 扩展建造工具',
           'https://www.publicnow.com/view/BF0E00954A4DCFE5E970DAD4FCA466C9B722E111',
           '官方介绍含地形笔刷、地形印章、植被笔刷和开发者蓝图；缩放、配色、逐件拼装在 Steam 本体页确认实装。',
           '只问本地自建或内置蓝图，不要求下载工作坊物件。'),
    source('RESERVES', 'Frontier 演示 · 苏门答腊野生动物保护区',
           'https://www.youtube.com/watch?v=3eiIe379Cf4',
           '本体在园区之外可建设保护区、恢复不同区域、观察和放归；演示苏门答腊的雨林保护区。',
           '只问游戏区域、项目和观察，题面不复述现实放归做法或强制任务步骤。'),
    source('SUMATRA', 'Frontier 新闻稿 · 苏门答腊的马来貘',
           'https://www.gamespress.com/es/PLANET-ZOO-2-SHOWCASES-WILDLIFE-RESERVE-RESTORATION-REWILDING-AND-RESE',
           '演示里的马来貘 Dilla 和同伴出现在苏门答腊保护区，保护区内含多种可恢复的生态区域。',
           'Dilla 是演示中观测个体，不保证每个玩家都是同名动物。', 'publisher_press'),
    source('VEHICLE', 'Frontier 实机演示 · 保护区研究车', 'https://www.youtube.com/watch?v=zITne3I408k',
           '研究车可在保护区内切换到车上观察游戏环境与动物。',
           '只用车上视角与游戏照片对比，不问现实驾驶。'),
    source('CAMERA', 'Frontier · 游戏照片模式',
           'https://ebs.publicnow.com/view/C93AD575FEA1D53C0C3F0C4BF785CB93B8FC6DAB',
           '动物园和保护区的相机选项均有照片模式和变焦，可拍广景、特写及动物的动作。',
           '只问游戏内相机与个人回忆，不要求已结束的线上征集。', 'publisher_press'),
    source('ACHIEVEMENTS', 'Steam 正式版 · 领养、研究及各园体验成就', ACHIEVEMENTS,
           '游戏成就确认有领养、研究、不同生态区域、放归组、教育游览、翻车鱼福利条及可进入的展示箱。',
           '不用成就的固定数字设门槛；按已玩内容回答。', 'official_store'),
    source('CAREER', 'Frontier · 生涯与品牌事业模式', STEAM,
           '简体商店列出 FEN 生涯、品牌事业与沙盒。Planet Hub 可在每个模式内返回此前地点，生涯包含保育和动物园任务。',
           '品牌事业涉及联网的部分仅指本人过往体验，不保证服务状态。'),
]


GROUPS = [
    ('开园前先做哪块', '经营刚起步，让玩家在两项能独立完成的准备中选顺序。', [
        ('通往鸟舍的路还是鸟舍', '第一座鸟舍就留在入口旁。你想先把路画出来，还是先围出鸟舍的形状？',
         [('先画路，从进门的方向推一遍游园路线', 'y'), ('先围鸟舍，围好再看怎么把路接过去', 'creative_edit_trial')], 'OPEN AVIARY'),
        ('开园商铺或展示箱', '园区已经能开门。最后一段时间，你打算摆一个展示箱，还是给入口加个小店？',
         [('先摆展示箱，想让进门就有东西可看', 'a'), ('先开小店，让入口一带先像个营业的园区', 'b')], 'OPEN MANAGE'),
        ('员工设施或游客休息区', '入口到第一个栖地已经通了。你准备先补员工区，还是先给游客留休息点？',
         [('补员工区，后面扩建时不用再给后台腾地', 'y'), ('先留休息点，想看看游客会在哪儿停下', 'r')], 'OPEN MANAGE'),
    ]),
    ('鸟舍扩展', '使用续作支柱、通道与共栖设计，给出不同的具体建造动作。', [
        ('蛇鹫鸟舍的轮廓', '准备给蛇鹫做鸟舍。立柱已经选好了，你想先定网罩轮廓，还是先摆地面景物？',
         [('先定网罩，想先看轮廓罩住多大一片', 'y'), ('先摆景，想从地面往外长出整个鸟舍', 'creative_edit_trial')], 'AVIARY AVIARYPRESS'),
        ('鸟舍经过里面还是留在外面', '这座鸟舍可以让游客进去。你会把小路穿过去，还是让大家沿外面看？',
         [('穿过去，想让游园路线从鸟舍里面经过', 'i'), ('留外面，想把鸟舍里的一整片景看清楚', 'a')], 'AVIARY AVIARYPRESS MANAGE'),
        ('大犀鸟与马来貘共栖的观察角度', '大犀鸟和马来貘已经住在同一片。调整观景处时，你想先把视线留给谁？',
         [('先看大犀鸟，想找个能看清上半层轮廓的角度', 'a'), ('先看马来貘，想看它们在地面上怎么来回走', 'i')], 'AVIARY AVIARYPRESS'),
    ]),
    ('让水族箱里的看点出现', '用水族通道和实际动物、图鉴与装修产生两个真实选法。', [
        ('乌翅真鲨通道或整片玻璃', '乌翅真鲨的水族箱留得够大。你想先做水下通道，还是先留一整面外侧观景窗？',
         [('做通道，想从水箱里面往上看鲨鱼', 'i'), ('留观景窗，想在一个位置把整片水面看全', 'a')], 'AQUA STEAM'),
        ('淡水和海水两处扩展', '水族区已经有客流。下一个水箱留给淡水鱼，还是做成养玳瑁的海水箱？',
         [('做淡水，想让下一段跟现在的展区有点变化', 'i'), ('做玳瑁的海水箱，想把海水区继续连下去', 'p')], 'AQUA STEAM'),
        ('翻车鱼先看数据还是先找景观', '翻车鱼刚住进新水族箱。接下来你先看福利栏，还是先找它游过玻璃的角度？',
         [('看福利栏，想知道之前留的空间用起来怎样', 'management_status_review'), ('找角度，想先亲眼看看它在新箱里游的样子', 'a')], 'AQUA ACHIEVEMENTS'),
    ]),
    ('研究或调整运营的顺序', '围绕园区既有面板与工作区，避免默认某个配置总是最优。', [
        ('饲养工作区或继续招人', '澳洲和雨林两块栖地都开了。打理不过来时，你先划饲养员工作区，还是先添人？',
         [('先划区，想分清大家每天都在哪一带忙', 'y'), ('先添人，愿意再看两块区域哪里更需要人手', 'r')], 'MANAGE'),
        ('先安排研究还是布置已有道具', '西非黑猩猩已经住稳。下一段时间，你先继续研究，还是拿解锁过的物件布置栖地？',
         [('继续研究，想看下一步还能多出什么选择', 'i'), ('先布置，想看看它会不会用刚摆进去的东西', 'creative_edit_trial')], 'WELFARE STEAM'),
        ('评分里先点哪一栏', '园区刚涨了一星。翻开评分时，你先点游客教育，还是先看可持续性？',
         [('看游客教育，想知道讲解布置起了多大作用', 'r'), ('看可持续性，想从全园角度找下一处能改的地方', 'management_status_review')], 'MANAGE'),
    ]),
    ('把园区地形和风格做出来', '用本体新增笔刷、可缩放部件和官方蓝图区分建造方式。', [
        ('入口建筑用蓝图或拼装', '沙盒里想搭一座入口门楼。你先套个本体蓝图看效果，还是直接从柱子拼起？',
         [('套蓝图，想看看它放在这张图里是什么比例', 'p'), ('从柱子拼，想把自己想到的轮廓搭起来', 'creative_edit_trial')], 'BUILD STEAM'),
        ('坡上先塑地形或刷植物', '新展区留了一块斜坡。你会先用地形笔刷修出走势，还是先刷一片植物看看？',
         [('先修坡，想让远处看过去的高低变化合意', 'y'), ('先刷植物，让颜色和疏密带着地形往下改', 'creative_edit_trial')], 'BUILD STEAM'),
        ('重复摆饰还是套不同尺寸', '围栏边已有喜欢的装饰件。下一截你会照旧排一遍，还是试着把一两件缩放出层次？',
         [('照旧排，希望远看能认出是同一段园路', 'p'), ('试着缩放，想让同样的物件摆出前后变化', 'creative_edit_trial')], 'BUILD STEAM'),
    ]),
    ('从同一个模式去哪个地点', '用 Planet Hub 和真实游戏模式做进度选择，避免线上依赖。', [
        ('生涯先回旧目标或开新地点', 'FEN 生涯里已经开了新地点。你会立刻过去，还是回上个园区补漏掉的目标？',
         [('去新地点，喜欢一上来先看这次要接什么活', 'i'), ('回上个园区，想把已经做了一半的事情收好', 'f')], 'CAREER MANAGE'),
        ('总览里看研究或回园区', '刚打开 Planet Hub，库里的研究还在走。你待在总览核研究，还是切回刚才的园区？',
         [('看研究进度，想顺手记住下次可以做哪项', 'management_status_review'), ('切回园区，想趁记得刚才做到哪接着建', 'f')], 'MANAGE'),
        ('品牌事业扩新园或补现有园', '在玩过的品牌事业存档里，新园区可以开了。你会加一个点，还是接着做现有园区？',
         [('新开一处，想换个地方试自己还没做过的园区', 'i'), ('做眼下这个，想把原来分开的几块连起来', 'f')], 'CAREER MANAGE'),
    ]),
    ('在保护区挑一件先做', '区分当前保护项目、放归组和研究车，用真实场景改变决策。', [
        ('苏门答腊先看项目或现场', '头一次到苏门答腊保护区。你会先看保育项目面板，还是先用研究车看一遍周围？',
         [('先看面板，想知道这张地图要恢复哪几处', 'navigation_information_review'), ('先看现场，想凭眼睛认出每一段地形再说', 'i')], 'RESERVES SUMATRA VEHICLE'),
        ('已完成放归后留在保护区或回园', '放归组刚在保护区落地。是留下来看它们往哪边走，还是回园区继续下一项？',
         [('留一会儿，想看刚来的动物怎么散开', 'a'), ('回园区，想趁下个项目清楚时把准备续上', 'f')], 'RESERVES ACHIEVEMENTS MANAGE'),
        ('继续修一片或观察已恢复区', '保护区里一片已经修好，附近还有另一处任务。你想先去办新的，还是用相机回看已修好的那片？',
         [('去新的一处，趁熟悉这张图把项目接着做', 'f'), ('回去看，想留住变化最明显的地方', 'game_recording')], 'RESERVES CAMERA'),
    ]),
    ('游客到达展区以后', '把科普、休息和观看空间做成同一经营时段里的独立行动。', [
        ('水族区讲解或看点', '水族区开始有人停留了。只够添一项时，你想布科普牌，还是再修一个能看清水箱的位置？',
         [('加科普牌，想让路过的人知道刚看见了什么', 'r'), ('修个看点，想让游客多看见水下的那部分', 'creative_edit_trial')], 'AQUA MANAGE'),
        ('讲解员还是导览路线', '准备做一点园内科普。你想先让一个展区有动物讲解，还是先把教育导览的站点串起来？',
         [('先开单场讲解，想把一个动物讲清楚', 'f'), ('先串导览，想把游客在几处看到的东西连起来', 'y')], 'MANAGE ACHIEVEMENTS'),
        ('黑猩猩展区分景或游客歇脚', '黑猩猩附近是游客常停的一段。你想先调整栖地的遮挡，还是先在外侧路上摆座椅？',
         [('改遮挡，想让它们也能离开游客视线', 'b'), ('摆座椅，想看看游客愿不愿意在这里多待一会儿', 'r')], 'STEAM MANAGE WELFARE'),
    ]),
    ('最愿意停下来看的动物', '回想续作真实物种与画面，区分环境、细节和可看性。', [
        ('巨嘴鸟和蛇鹫', '巨嘴鸟的鸟舍和蛇鹫的鸟舍都建过。你更常拉近镜头看哪一处？',
         [('巨嘴鸟，记得羽色在树枝边特别显眼', 'a'), ('蛇鹫，想看它在地面活动和开始飞时的反差', 'i')], 'AVIARY STEAM'),
        ('长耳鸮筑巢和展区动线', '有段时间你常去看长耳鸮。回想那座鸟舍，最先记起它筑巢的角落，还是游客走进去的路？',
         [('筑巢的角落，喜欢等到鸟自己做点什么', 'a'), ('进去的路，记得最初怎么把那段景露出来', 'creative_edit_trial')], 'AVIARY AVIARYPRESS'),
        ('玳瑁或翻车鱼', '玳瑁和翻车鱼都在自己的园里看过。你想给朋友看一眼时，更愿意先带他看谁？',
         [('玳瑁，想让他看看它游过我布的那片景是什么样', 'creative_edit_trial'), ('翻车鱼，想看他第一次发现这种游姿时的反应', 'r')], 'STEAM ACHIEVEMENTS'),
    ]),
    ('哪张照片还留得住', '问游戏相机视角和照片偏好，不绑定征集活动。', [
        ('马来貘全景和近照', '在苏门答腊保护区拍过马来貘。回想最想留下的一张，你想留远景还是近照？',
         [('留远景，能看出那时我把它放回了哪里', 'game_recording'), ('留近照，记得最清楚的是动物自己的样子', 'a')], 'SUMATRA RESERVES CAMERA'),
        ('车上第一眼或等到一张照片', '在保护区里用过研究车和相机。你更容易想起坐在车上看见的第一眼，还是后来等到的那一张？',
         [('车上第一眼，喜欢还没想好会遇到什么时的感觉', 'i'), ('等到的照片，最清楚记得那一刻的动作', 'game_recording')], 'VEHICLE CAMERA'),
        ('水下广景或动物鳍纹', '水族区里用过照片模式。再回看时，你更中意整片箱子的颜色，还是一只鱼的纹路？',
         [('箱子颜色，能看出来那一馆为什么这样布置', 'creative_edit_trial'), ('鱼的纹路，照片拉近了才留意到', 'a')], 'AQUA CAMERA'),
    ]),
    ('生涯里做完哪件更满足', '用既有成果区分养成、探索与建设的兴趣。', [
        ('新地点或熟悉园区更进一步', '玩 FEN 生涯时，第一次打开新保护区和把旧园区慢慢养起来，哪件事更让你记得那个存档？',
         [('打开新保护区，当时就想去看看地形跟想象差多少', 'i'), ('养起旧园区，喜欢看最初的小园一点点变完整', 'f')], 'CAREER RESERVES OPEN'),
        ('动物扎根保护区或研究完成', '想到自己在保护区做过的事，你先想起成功放归的一组动物，还是为了它们逐项完成的研究？',
         [('放归那一组，第一次在另一个地方看见它们特别具体', 'a'), ('做完研究，喜欢看本来做不了的事情开始能做', 'management_status_review')], 'WELFARE RESERVES ACHIEVEMENTS'),
        ('有了讲解和有了第一只幼崽', '同一个园里既开过动物讲解，也等来过第一只幼崽。你后来更爱提起哪一件？',
         [('讲解，喜欢看一群人停下来听同一种动物的故事', 'r'), ('幼崽，记得第一次看它在栖地里走动的样子', 'a')], 'MANAGE ACHIEVEMENTS'),
    ]),
    ('隔几天回来会想接着做什么', '用不同模式和已选园区的具体选择回顾复玩的原因。', [
        ('沙盒画地形或接品牌事业园', '隔几天想再玩一会。你更愿意回沙盒画水族区的地形，还是接品牌事业原来那座园？',
         [('回沙盒，想把当时只画出半边的水族区做出来', 'creative_edit_trial'), ('接品牌事业，想看原来几处点位最后怎么连起来', 'f')], 'CAREER BUILD AQUA'),
        ('陆地建造或等游客通过鸟舍', '在自己做过的园里，哪件事更容易让你重新载入存档？',
         [('把旧的陆生栖地接到还空着的地块上', 'y'), ('看看自己做的可通行鸟舍里游客都在哪儿停', 'r')], 'BUILD AVIARY MANAGE'),
        ('继续研究还是到放归区回访', '上次存档里既有还没研究完的动物，也有已经放归的动物。回来你更想先接哪头？',
         [('接研究，想看看已经花的时间最后能换来什么', 'f'), ('去保护区看看，想知道上次那组动物怎么样了', 'a')], 'WELFARE RESERVES MANAGE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'PLANETZOO2PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'PZ2_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 Windows 正式本体玩过的场景与解锁内容回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='planetzoo2pc', title='动物园之星 2（Planet Zoo 2）', game_ids=['steam-3219030'],
              scope='2026-10-13 Windows Steam 正式本体：鸟舍、水族箱、生涯、沙盒和已玩过的品牌事业、野生动物保护区与照片模式。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 官方简中名“动物园之星 2”，英文 Planet Zoo 2。身份与初代叠名隔离。',
                               '只用现有 PC 本体动物、项目与建造功能。品牌事业按已体验场景，题面无指定区域服务或外部工作坊依赖。',
                               '动物题仅处理游戏画面与面板、资源和玩家选择。没有现实动物操作。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='动物园之星 2 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
