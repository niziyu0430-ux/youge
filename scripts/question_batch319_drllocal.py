"""Original questions about previously played Windows Steam builds of DRL SIM."""

from question_authoring import SIGNALS


def announcement(gid):
    return f'https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/{gid}'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'DRLSIM_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 历史 PC 商品详情 · 原生单人与地图编辑',
           'https://store.steampowered.com/app/641780/The_Drone_Racing_League_Simulator/?l=schinese',
           '正式英文名 The Drone Racing League Simulator；Steam PC 版曾含单人竞速、地图编辑器、关卡和计时。',
           '商店功能介绍仅确认历史版本范围，当前服务未实测。', 'official_store'),
    source('SCOPE', 'Steam 官方支持 · Steam 641780 与单人模式',
           'https://help.steampowered.com/en/wizard/HelpWithGameTechnicalIssue?appid=641780',
           'Steam 支持明确这个 App ID 对应本体，曾标有单人和编辑器。',
           '当前登录、保存、回放、联网排行或下载入口不作承诺。', 'official_support'),
    source('FAVORITE', 'DRL SIM 3.8 · 收藏夹与 Boston Foundry', announcement('4048146376711978985'),
           '3.8 已加入收藏夹、Foundry Circuit、单人赛车的机器人选项。',
           '用旧版本中亲自使用过的收藏和单人场景；不宣称断联后仍能取得记录。'),
    source('CIRCUIT', 'DRL SIM 3.11 · 五条赛道的累计成绩', announcement('4224936849652634582'),
           '3.11 加入六组由五条赛道组成的赛道组；五条都结束才有累计用时，机器人对手有四档。',
           '只比较本来亲自经历的组赛，不假定中断后可接续或同一成绩仍能保存。'),
    source('CAMP', 'DRL SIM 3.9 · 营地和赛后数字', announcement('4093189984239959418'),
           'Campground 有湖、木屋、桥和铁路隧道，首次发布四条赛道；历史成绩面板有最快圈与最慢圈。',
           '只问游戏地图和当时所见数据，不给现实无人机操作建议。'),
    source('VIRTUAL', 'DRL SIM 3.7 · Virtual Season 选关卡片', announcement('3856733252022310012'),
           '单人和自由体验入口下的 Virtual Season 卡片提供 2020 赛季前九条游戏赛道；部分布景已加入编辑器。',
           '不要求周赛、真实赛事、联网对局或上传。'),
    source('COLORS', 'DRL SIM 3.12 · Allianz Eagle、配色与成就', announcement('4237325463673426431'),
           'Allianz Eagle 有动画门，也可用于编辑器；可换检查点与路线颜色；个人页列成就的已做或未做项目。',
           '只讨论软件画面编辑，避免当前进度读取的承诺。'),
    source('CITY', 'DRL SIM 4.0 · Mega City 的三难度与自由体验', announcement('4469272893507819099'),
           'Mega City 有 Basic、Medium、Hard 三条官方难度赛道和自由模式，布景含天际线、城市公园、单轨站与地铁。',
           '不描述现实地理、路线或飞行动作。'),
    source('TRAINING', 'DRL SIM 4.0 · Onboarding 三阶段', announcement('4469272893507819099'),
           'Onboarding 阶段有 Beginner、Intermediate 和 Pro；前两者有逐项任务，最后有三场按顺序进行的游戏赛事。',
           '只问菜单与练习进度，不引用控制量、参数或操作动作。'),
    source('REPLAY', 'DRL SIM 4.0 · Replay v2', announcement('4469272893507819099'),
           'Replay v2 支持更长的历史回放，和 3.12 旧版不向后兼容。',
           '题目只让玩家回忆自己当时打开过的回放，不让玩家用旧档迁移或寻找第三方补丁。'),
    source('SILICON', 'DRL SIM 4.1 · 硅谷足球场和竞速版本', announcement('5140340943305710496'),
           'Silicon Valley 足球场有 Race in the Cloud 及另四条不同难度赛道，可调历史回放观看时的轨迹宽度。',
           '仅游戏内赛道和观看界面，市区体验全为游戏模拟。'),
    source('EDITOR', 'DRL SIM 4.0 · 编辑器的 Geometric Layout', announcement('4469272893507819099'),
           '可批量放置游戏素材，按图案摆放或随机分布。',
           '只创作虚拟布景，不给真实场地设计规则。'),
]


GROUPS = [
    ('旧版单人菜单先去哪里', '还原当时真实单人入口和熟图、新图之选。', [
        ('收藏中的 Foundry 或 Virtual Season', '当时重开游戏，收藏里有 Boston Foundry。你会回这一条，还是从虚拟赛季挑一张没玩过的图？',
         [('回 Foundry，就想趁熟悉时再比一回用时', 't'), ('挑新图，想看看别的图布置成什么样', 'i')], 'FAVORITE VIRTUAL'),
        ('营地定线还是自由模式', '那时 Campground 刚开，湖和木屋已经能看见。你会先选一条正式赛道，还是先进自由模式？',
         [('选赛道，想走过一次完整的游戏关卡', 'f'), ('选自由模式，想自己找哪个位置最有意思', 'i')], 'CAMP CITY STORE'),
        ('硅谷 Race in the Cloud 或另一轨', '你当时刚玩过硅谷的 Race in the Cloud。只有一轮时间，会试另一条足球场赛道，还是重来原图？',
         [('试别的赛道，想看看同一场地还有哪些变化', 'i'), ('重来原图，想把刚才那一轮的表现再比一比', 't')], 'SILICON'),
    ]),
    ('以前入门页的练习顺序', '基于 Onboarding 的真实阶段和单人玩法。', [
        ('Beginner 任务或再看首场成绩', '当时在入门阶段第一次完成 Beginner 赛事。你会先去 Intermediate，还是记一下自己那一局？',
         [('进中级，想看看接着会有哪些新任务', 'i'), ('记一下，想留个自己第一次过关的记录', 'game_recording')], 'TRAINING'),
        ('中级解锁后的菜单选择', '那时中级阶段开了第一批任务，收藏里还有熟图。你会先做一项中级，还是先进熟图找回手感？',
         [('做中级，想看看这阶段和入门区别多大', 'i'), ('玩熟图，想从上回已经熟悉的节奏继续', 'p')], 'TRAINING FAVORITE'),
        ('Pro 三场或单人赛', '以前到 Pro 阶段，菜单里还有连续三场。只有一会儿，你会进 Pro 接着试，还是玩一局熟悉的单人赛？',
         [('进 Pro，想向阶段目标多做一点', 'f'), ('玩熟赛道，时间不多也能完整玩上一局', 'pace_flexible')], 'TRAINING STORE'),
    ]),
    ('累积时间与单条赛道', '单人赛与由五条赛道组成的游戏组赛有可识别差异。', [
        ('完整五条与单圈重测', '当时只空出半个晚上。你会选五条一组的 Circuits 看累计时间，还是只回一条喜欢的赛道？',
         [('玩完整一组，想把五条连着过完', 'f'), ('只选一条，想把这条在游戏里弄熟', 't')], 'CIRCUIT FAVORITE'),
        ('组赛前选四档对手', '当时组赛可以给机器人对手选四档。你会开和上回一样的档，还是换一档尝试？',
         [('照旧，想让两回的表现有个相近的对照', 'r'), ('换一档，想看看另一种比赛节奏', 'i')], 'CIRCUIT'),
        ('五条后先看累积数字或去喜欢的一站', '你当年刚打完一整组五条赛道。会先看累计时间，还是先把最喜欢的一条存进收藏？',
         [('先看累计时间，想知道完整一组花了多久', 'management_status_review'), ('先收藏，想下次能直接找到这一条', 'y')], 'CIRCUIT FAVORITE'),
    ]),
    ('赛后的两种数字', '只使用官方历史界面有的指标。', [
        ('当时营地最快圈或最慢圈', '那回营地路线的赛后页同时有最快圈和最慢圈。你会先看哪个数？',
         [('最快圈，想记住这关最好能到什么程度', 't'), ('最慢圈，想知道哪一圈跟其他圈差得远', 'r')], 'CAMP'),
        ('硅谷时长或回放', '以前跑完硅谷的 Race in the Cloud，有当场时间也有回放。你通常会先开哪个？',
         [('先看时间，想和以前的结果直接比', 'management_status_review'), ('先看回放，想确认自己当时看到哪一段', 'r')], 'SILICON REPLAY CAMP'),
        ('同组两次结束后想补哪头', '你当年两次跑完同一组。第二次累计时间短了，但仍有一条没认熟。你接下来会重开整组，还是只回那一条？',
         [('重开整组，想看整体还有没有进步', 't'), ('只回那一条，想先弄清是哪里总看不懂', 'r')], 'CIRCUIT STORE'),
    ]),
    ('拿到回放先怎么看', '用 4.0 和 4.1 历史浏览界面的真实选择。', [
        ('4.1 回放轨迹宽度', '你在 4.1 看过回放。轨迹线太宽时，你会调窄再看，还是保留当前画面继续回看？',
         [('调窄，想把轨迹外的场地也看清', 'navigation_information_review'), ('先留着，想看清原来走过的游戏路线', 'r')], 'SILICON REPLAY'),
        ('Mega City 的长回放或者短场', '当时城里有一段很长的回放，也有一条短赛道想复玩。那晚你会先看回放，还是亲手再体验一次短图？',
         [('看回放，想把漏看的城市布景看一遍', 'a'), ('重玩短图，想自己再确认刚才的节奏', 't')], 'CITY REPLAY'),
        ('回放第一次通关或表现最好', '当时有自己两场可看回放，第一次完整过关和用时更短的一次。你会先放哪段？',
         [('第一次完整过关，想看看刚弄明白时的样子', 'game_recording'), ('用时短的，想看看那轮哪里省下时间', 'r')], 'REPLAY CAMP STORE'),
    ]),
    ('辨认屏幕提示先改哪里', '只使用虚拟配色和游戏画面，不提供实际控制建议。', [
        ('调整检查点或路线颜色', '当时设置里能换检查点和路线颜色。你只会先调一样，改哪个？',
         [('改检查点，画面里想先看见下一个门', 'navigation_information_review'), ('改路线，想先认清场地上那条提示线', 'r')], 'COLORS'),
        ('Allianz Eagle 保留现成画面或调一色', '以前进 Allianz Eagle 时，动画门很醒目。你会保留这一关原来的配色，还是先试另一种路线颜色？',
         [('保留配色，喜欢门和周围画面原来的样子', 'a'), ('换路线颜色，想让路线和场地分得更清', 'creative_edit_trial')], 'COLORS'),
        ('成就页的已完成或剩余项目', '当年打开个人成就详情，你会先看自己已经完成哪几项，还是从剩下的选一个接着做？',
         [('先看完成项，想把这一段经历理清楚', 'management_status_review'), ('先挑没做的，想给今天留一个小目标', 'f')], 'COLORS'),
    ]),
    ('在城市或营地图里挑各自看点', '按实际虚拟地景和模式做一次短时取舍。', [
        ('Mega City 天际线或地铁布景', '当时进 Mega City 自由模式。想看路线以外的景，你更先留意天际线，还是地图里的地铁站？',
         [('天际线，想先看这一整座虚构城市的样子', 'a'), ('地铁站，想看游戏设定里的地下还有哪些层', 'i')], 'CITY'),
        ('Campground 木屋和轨道隧道', '你曾在 Campground 看过湖边木屋，也遇到过铁路隧道。只有一次重玩的时间，你会先去哪边看？',
         [('看木屋，觉得那一带最有这地图的味道', 'a'), ('看隧道，想看看另一头游戏场景怎么接的', 'i')], 'CAMP'),
        ('城市 Basic 与 Hard', '以前 Mega City 的 Basic 和 Hard 都打开过。时间有限，你会熟悉的 Basic 再跑一次，还是回 Hard 看一眼？',
         [('去 Basic，想完整地玩一轮熟路线', 'p'), ('去 Hard，想知道同一城市更难那条有什么变化', 'i')], 'CITY'),
    ]),
    ('编辑器做一个怎样的画面', '以已发布的游戏素材和摆放工具为选择。', [
        ('用 Allianz 动画门或从静态布景开始', '你当时进编辑器做一张图，素材里有 Allianz Eagle 的动画门。会先摆它，还是先把周围布景放出来？',
         [('先摆门，想让这张游戏图有一个显眼的中心', 'creative_edit_trial'), ('先摆布景，想先看整个地方的风格', 'y')], 'COLORS VIRTUAL EDITOR'),
        ('Geometric Layout 规则分布或随机', '以前用 Geometric Layout 放一组布景时，工具能按图案摆也能随机。你会先试哪项？',
         [('按图案，脑子里已经有排好的画面', 'y'), ('先随机，想看看工具能碰出什么有趣的样子', 'creative_edit_trial')], 'EDITOR'),
        ('虚拟赛季先体验或打开素材试摆', '当时想用虚拟赛季的素材做图。你会先挑一张现成赛季图看风格，还是进编辑器试摆一个地方？',
         [('先看赛季图，想知道这些物件原来怎么出现', 'navigation_information_review'), ('先试摆，想看看自己会做出什么样子', 'creative_edit_trial')], 'VIRTUAL EDITOR'),
    ]),
    ('过去记得哪个地图片段', '回顾已实际玩过的虚拟场景和游戏引导。', [
        ('硅谷看台和营地湖面', '当年玩过硅谷足球场和 Campground。现在想起这游戏，你脑里先出现球场看台，还是营地湖边？',
         [('看台，熟悉的足球场原来能做成这种图', 'i'), ('营地，湖边布景和那一轮节奏在一起', 'a')], 'SILICON CAMP'),
        ('Mega City 楼群和单轨站', '以前逛过 Mega City。你记得更清楚的是楼群从远处出现，还是发现了那一个单轨车站？',
         [('楼群，刚进图就记住了那一片轮廓', 'a'), ('单轨站，原来这个地图还有一处我没猜到', 'i')], 'CITY'),
        ('Foundry 旧图或虚拟赛季页面', '回想最常玩的那阵子，你更容易记住 Boston Foundry 的样子，还是挑虚拟赛季新图的感觉？',
         [('Foundry，重玩多了连一些布景都记得', 'p'), ('新图，列表里常有想进去看看的一张', 'i')], 'FAVORITE VIRTUAL'),
    ]),
    ('哪种成绩值得自己记下来', '回顾常用的累计用时、圈速和游戏目标。', [
        ('五关总成绩和单关最好一次', '你玩过一组五条路线，也刷过自己喜欢的一关。过了一阵想查成绩，哪种数字更值得留下？',
         [('五条累计，能记住当年一口气做完多少', 'f'), ('单关最好成绩，下一回很容易拿来对照', 't')], 'CIRCUIT CAMP STORE'),
        ('最快圈和最慢圈反映什么', '以前同场成绩列出最快圈和最慢圈。回想那时反复跑一条图，什么时刻最有变化？',
         [('最好的一圈再快一点，终于超过了自己', 't'), ('最慢的一圈也变快了，整场不太起伏了', 'r')], 'CAMP'),
        ('个人成就还是地图收藏', '当时你既积过成就，也存过地图收藏。想起那段玩过的时间，哪一页更容易让你回忆起来？',
         [('成就，能顺着做完的项目想起几次任务', 'f'), ('收藏，老地图名字一下子就能让我想起来', 'game_recording')], 'COLORS FAVORITE'),
    ]),
    ('自己更喜欢过去怎样练', '回顾模式差异与实际菜单体验。', [
        ('Onboarding 学会一段或先自由看图', '当时你既玩过 Onboarding，也来过 Mega City 自由模式。哪回让你觉得想接着玩？',
         [('做完入门的一组，下一步要做什么很清楚', 'f'), ('自由看图，能照自己想看的方向逛', 'i')], 'TRAINING CITY'),
        ('Pro 三场和硅谷的单人赛', '你尝试过 Pro 连续赛事，也玩过硅谷的单人赛道。哪种以前更容易让你一局接一局？',
         [('Pro，想把前一场的进度继续做完', 'f'), ('硅谷，熟地图里还能换几条不同路线', 'i')], 'TRAINING SILICON'),
        ('营地固定线和另一游戏布景', '那时营地的固定赛道和自由模式都玩过。回想最喜欢的时候，你觉得乐趣更在比上回快，还是逛到没见过的景？',
         [('比上回快，相同的图终于能看出自己有进展', 't'), ('看新景，没想到游戏地图背面还有别的东西', 'i')], 'CAMP STORE'),
    ]),
    ('哪一段旧记录更像自己的玩法', '从当时的回放、配色和编辑回忆侧重。', [
        ('回放画面或布景尝试', '以前看过自己在城市图里的回放，也在编辑器里摆过素材。哪一种画面更像你当年玩这个游戏的样子？',
         [('回放，从头看见自己经过的地方就想起来了', 'game_recording'), ('编辑器，能摆出一张只有我这么排的图', 'creative_edit_trial')], 'CITY REPLAY EDITOR'),
        ('修改提示色或调整回放线宽', '你当时试过改检查点颜色，也试过调回放轨迹宽度。哪一个更贴你那时的玩法？',
         [('检查点颜色，进图时我更想一眼看清提示', 'navigation_information_review'), ('回放线宽，结束后要看看哪里和想象不一样', 'r')], 'COLORS SILICON REPLAY'),
        ('编辑器动画门或原始足球场', '以前认得 Allianz Eagle 的动画门，也看过硅谷足球场。哪一处更会让你想起游戏地图可以怎么做？',
         [('动画门，喜欢小道具本身就能改变画面', 'creative_edit_trial'), ('足球场，整片场地的布景更有印象', 'a')], 'COLORS SILICON'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DRLSIMPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'DRLSIM_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='回答本人曾在 Steam PC 正式版经历的单人、回放或软件界面；按当时的选择回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='drlsimpc', title='The Drone Racing League Simulator（无人机竞速模拟）', game_ids=['steam-641780'],
              scope='曾玩过的 Steam 原生 PC 3.7 至 4.1 正式本体，题面均回顾当时能打开的单人和软件场景。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 原名 The Drone Racing League Simulator；DRL SIM 是开发者简称。中文括注是类型说明。',
                               '当时的本体事实可按官方补丁验证。当前是否能首次启动、取旧记录、保存、回放或联网均不作保证。',
                               '只问虚构赛道的视觉体验、菜单选择与旧成绩，没有现实无人机操作、地图或第三方规避流程。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='DRL SIM · Steam PC 曾玩版本', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
