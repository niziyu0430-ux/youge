"""Original rFactor 2 questions for the Windows single-player client."""

from question_authoring import SIGNALS


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'RF2_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam PC 原版', 'https://store.steampowered.com/app/365960/rFactor_2/?l=schinese',
           'PC 原生 rFactor 2，Steam 列单人和创意工坊，官方语言只有英语。',
           '只用正版基础单机与 Studio 397 已安装免费组件。', 'official_store'),
    source('CN', 'Steam PC 简中评测视图', 'https://store.steampowered.com/app/365960/rFactor_2/?curator_clanid=9174759&l=schinese',
           '简体中文视图显示 172 篇评测，rFactor 2 与 rF2 均为玩家可识别的名称。',
           '中文名称是玩法说明，评测数仅为已核页面快照。', 'official_store'),
    source('FREE', 'Steam Workshop · Studio 397 免费项目清单', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2025147552',
           'Studio 397 列出官方车辆 BMW M4 Class 1、Caterham Academy、Tatuus FT-50、USF-17 及 Toban RP 2016 等。',
           '只用作者明确为 Studio 397 的已安装内容，不采用同表出现的第三方涂装。', 'official_store'),
    source('TRACK', 'Studio 397 · 免费赛道更新', 'https://www.studio-397.com/2021/04/roadmap-update-april-2021/',
           '官方免费赛道包括 Portland International Raceway、Silverstone GP 和 Indianapolis Motor Speedway。',
           '本体安装时可以已有免费官方组件，避免暗示装机时全部自动下载。'),
    source('LIME', 'Studio 397 · Lime Rock Park 免费图', 'https://www.studio-397.com/category/news/page/14/',
           'Lime Rock Park 原版售后免费，更新了环境和游戏画面。',
           '只引用 Lime Rock，不采用同帖提到的付费 Sebring。'),
    source('LOCH', 'Studio 397 · Loch Drummond 双布局', 'https://steamcommunity.com/sharedfiles/filedetails/?id=2183562816',
           'Studio 397 官方虚构山谷场地，长短两种布局。',
           '题目只涉及已安装的虚拟场景。'),
    source('SERIES', 'Studio 397 支持 · All Cars & Tracks',
           'https://support.studio-397.com/hc/en-us/articles/4418241042575-I-can-t-find-any-cars-or-tracks-in-the-sim-How-do-I-fix-this',
           'Series 标签可切换到 All Cars & Tracks，查看本机已安装内容。',
           '不把 RaceEvents 称为含长期积分/生涯的模式。', 'official_support'),
    source('Q2', 'Studio 397 正式 Q2 · 单人 Quick Event 菜单',
           'https://support.studio-397.com/hc/en-us/articles/4785154268815-Q2-Content',
           '有圈数/时长结束条件、对手滤镜、难度配置、练习排位正赛和进入下一环节。',
           '只选游戏配置与情况，不使用技术性驾驶或危险场景。', 'official_support'),
    source('ROAD', 'Studio 397 · 游戏内 RealRoad 状态保存', 'https://docs.studio-397.com/pages/viewpage.action?pageId=37945741',
           'RealRoad 保存游戏道路状态；官方布局提供 Light、Medium、Heavy、Saturated 预设。',
           '题面采用已经显示的 Scripted 选项，只描述场景，避免驾驶操作。', 'official_support'),
    source('PHOTO', 'Studio 397 正式 Q1 · 回放内拍照模式',
           'https://support.studio-397.com/hc/en-us/articles/6443751455375-Q1-2023-Update-and-Content-Now-Available',
           '回放可打开 Photo Mode，焦点与曝光可独立改，加入组车追踪、选镜头等。',
           '仅用单人回放、已保存内容与虚拟摄影，无现实赛车操作。', 'official_support'),
    source('CAM', 'Studio 397 · 游戏回放转播镜头',
           'https://docs.studio-397.com/display/UG/Broadcast%2BCamera%2BControl%2BFeatures',
           '能在 TV 镜头模式更换跟随对象、缩放和保留背景，回放可比较单车及车群。',
           '仅在可用摄像机与现有回放中成立。', 'official_support'),
    source('SHOW', 'Studio 397 · Showroom 和 HUD 界面',
           'https://support.studio-397.com/hc/en-us/articles/4415118508943-21-05-2020',
           '加入展厅、HUD 选项、车库涂装预览、回放与离线 UI 识别。',
           '仅用官方本体展厅、现成涂装和一般显示，不要求定制第三方文件。', 'official_support'),
    source('PUBLIC', 'Studio 397 2026 年 11 月服务状态公告', 'https://www.studio-397.com/2026/11/rfactor-2-community-update/',
           '官方计划 12 月初移除本作 RaceControl，部分授权收费项目 12 月底下架。',
           '题面只用单人，不将官方排位或付费功能作为当前前提。'),
]


GROUPS = [
    ('在系列和全清单中找内容', '在已安装素材与明确范围之间取舍。', [
        ('全车全图选到波特兰', '已经装了官方免费的波特兰，当前 Series 里却看不到。你会切到全车全图，还是从这份系列里选眼前能玩的场地？',
         [('切全清单，今天本来就想去波特兰', 'f'), ('先选眼前的，想继续按这份系列玩', 'y')], 'SERIES TRACK'),
        ('Tatuus 两个基础型号', '全车清单里有两台装好的 Tatuus。有点想换成 FT-50，你会先选它，还是沿用之前玩过的 USF-17？',
         [('选 FT-50，想知道这个型号是什么样', 'i'), ('留 USF-17，先在自己熟悉的组合里玩', 't')], 'SERIES FREE'),
        ('查看当前系列还是跳出筛选', '单人系列筛选里全是同一类车。你会留着这一页先认识几台，还是切全车清单找装好的 Caterham？',
         [('留这一页，按同类挨个看更有条理', 'y'), ('找 Caterham，这次想换种感觉', 'i')], 'FREE SERIES Q2'),
    ]),
    ('Quick Event 何时算完成', '在单人结束条件、环节和空闲时间间选择。', [
        ('林石公园设时长或圈数', '林石公园只够开一场短赛。Quick Event 里，你会设置按时间结束，还是按圈数结束？',
         [('按时间，结束点好安排', 'pace_flexible'), ('按圈数，想知道完整玩了几圈', 'f')], 'LIME Q2'),
        ('波特兰先排位或直接开赛', '波特兰的 Quick Event 已选好。你想加一段排位看自己排在哪儿，还是把这会儿全留给短正赛？',
         [('加排位，想让成绩决定这次起点', 'k'), ('开短赛，今天主要想完成一次结算', 'f')], 'TRACK Q2'),
        ('练习结束后的下一步', 'Toban 的练习刚计时结束，界面已出现下一环节。你会接着去排位，还是回菜单留待明天？',
         [('去排位，想趁还有印象看看这次结果', 'k'), ('明天再开，这次留练习就够了', 'pace_flexible')], 'FREE Q2'),
    ]),
    ('AI 清单还是一人练', '用对手筛选和本机难度作周末取舍。', [
        ('Caterham 的同款对手', '已选 Caterham Academy。你会筛选同款 AI 比一场，还是从已安装车型多选几个来看看？',
         [('只留同款，想把最后的成绩放在一起看', 't'), ('多选几个，想看到平时遇不到的组合', 'i')], 'FREE Q2'),
        ('BMW 的 AI 配置', '上次用 BMW M4 Class 1 玩的一局特别接近。再开时，你会沿用存下来的难度配置，还是新存一份作对照？',
         [('沿用，想看看上次的接近是不是巧合', 't'), ('新存一份，希望下次也能选两种节奏', 'y')], 'FREE Q2'),
        ('Loch Drummond 的排位', 'Loch Drummond 短版刚装好。你会先把它开成单人练习，还是加上同组 AI 开个小排位？',
         [('独自练习，今天想先看看这张图', 'i'), ('小排位，想早点有个位置可对照', 'k')], 'LOCH Q2'),
    ]),
    ('老地方和新布局', '实装场地的选择围绕已安装免费地图。', [
        ('Loch Drummond 两个布局', 'Loch Drummond 的短布局已经很熟。这次你会换长布局看山谷另一段，还是留在短版开场正式赛？',
         [('换长版，想知道同一座山谷还能看到什么', 'i'), ('留短版，想把逛过的场地玩成一场赛', 'f')], 'LOCH Q2'),
        ('Toban 的虚构背景', '看到 Toban 2016 的园区画面后，你想开进去看一圈，还是回到熟悉的 Silverstone GP 做场小赛？',
         [('去 Toban，想亲眼看看游戏做出来的山坡', 'i'), ('去 Silverstone，想跟上次的感觉比一比', 't')], 'FREE TRACK Q2'),
        ('波特兰布局有没有减速弯', '波特兰列表里有常用布局和无减速弯布局。你会保留原图做对照，还是换成自己从没打开过的那张？',
         [('留原图，想看同一套条件的变化', 't'), ('换布局，想看同个地方一下变了哪段', 'i')], 'TRACK Q2'),
    ]),
    ('模拟路面按哪份开始', '选择已有场景状态、天气和屏幕显示。', [
        ('Scripted 两格预设', '波特兰已选 Scripted 天气，能选 RealRoad。你会留常用的 Light，还是换 Medium 看回放画面的区别？',
         [('留 Light，想让两场保留相同条件', 't'), ('换 Medium，想看看游戏把表面做成什么样', 'i')], 'TRACK ROAD Q2 PHOTO'),
        ('再开一局还是留环境', '林石公园刚玩完一场，菜单能把现在的路面状态存下来。你会留这份状态下次接着看，还是直接回到预设？',
         [('存下来，想记着这局过后画面变成什么样', 'game_recording'), ('回预设，想用每次都一样的起点', 't')], 'LIME ROAD Q2'),
        ('阴天预设或自定时段', 'Silverstone 单人设定有阴天预设，也能用 Scripted 自己排。你会选现成的，还是给这场排两种天气？',
         [('选阴天，今天留时间给比赛', 'pace_flexible'), ('自己排，想看到两种天气在同一份回放里', 'creative_edit_trial')], 'TRACK ROAD Q2'),
    ]),
    ('回放里想看什么', '围绕本机回放的镜头和摄影工具选一件事。', [
        ('波特兰 TV 或单车', '波特兰的回放打开了。你会用电视镜头看几台车一起过去，还是先切到自己那台车看一遍？',
         [('看一组，想知道旁观时是什么场面', 'i'), ('看自己那台，先把记得的那段找出来', 'game_recording')], 'TRACK CAM PHOTO'),
        ('洛赫山谷的合焦范围', 'Loch Drummond 的回放已经暂停。拍照时你会把焦点留在车上，还是先取景把后面的山谷留下？',
         [('焦点留在车上，这回想拍清楚那台车', 'a'), ('先找山谷的角度，远景也是这张的主角', 'creative_edit_trial')], 'LOCH PHOTO'),
        ('同一画面的亮度选择', '林石公园回放里有一帧想保存。你会先调曝光把背景看清楚，还是保留原亮度找另一个镜头？',
         [('调曝光，想试试看细节能显到什么程度', 'creative_edit_trial'), ('换镜头，想先找到自己喜欢的角度', 'i')], 'LIME PHOTO CAM'),
    ]),
    ('展厅和赛后怎么选', '把游戏展示和成绩场景有意识地分开。', [
        ('Caterham 展厅的两款外观', 'Caterham 原厂涂装选项里有两款喜欢的。你会先拿熟悉的颜色去玩，还是在展厅多试一套？',
         [('先玩，熟悉的颜色已经很顺眼', 'pace_flexible'), ('再试一套，想看看换颜色后认车的感觉', 'a')], 'FREE SHOW'),
        ('BMW 的展厅画面或正赛画面', '你在展厅看过 BMW M4 Class 1。现在只剩一会儿，会回展厅看看车身细节，还是去看装了这台车的回放？',
         [('回展厅，想把刚注意到的涂装看清楚', 'a'), ('看回放，想看车在场上是什么样', 'game_recording')], 'FREE SHOW PHOTO'),
        ('HUD 里还要不要留状态', '单机游戏给你看路面状态的文字。你会保留自己常用的 HUD，还是换用更少字的已装界面？',
         [('留常用的，想知道当时模拟的状态', 'navigation_information_review'), ('换简洁的，想把注意力留给游戏画面', 'a')], 'Q2 SHOW'),
    ]),
    ('单人一轮后再用什么菜单', '同一晚只能再做一件事，选择记录、整理或开新局。', [
        ('排位后换下一回合', 'Toban 的排位结束了，你更想看一次单人排位表，还是等下一环节开始再看自己表现？',
         [('先看排位，想把几台同款的成绩看清楚', 'management_status_review'), ('先进下一环节，今天想看看整场跑完会怎样', 'f')], 'FREE Q2'),
        ('保存游戏难度预设还是换地图', '刚在林石公园找到一种合适的 AI 难度。关游戏前你会先存一份游戏配置，还是趁有空再玩一张图？',
         [('保存配置，下次能直接用相同设置', 'y'), ('换张图，今晚还想看点新的', 'i')], 'Q2 LIME SERIES'),
        ('同系列筛选留不留', '刚玩完 Caterham 同款赛，Series 筛选还在。你会再用它选一场，还是回全清单看别的车型？',
         [('仍选这个系列，想再看一个同类结果', 't'), ('回全清单，今天想看看完全不同的车', 'i')], 'FREE SERIES Q2'),
    ]),
    ('最记得哪张图的理由', '回顾本人已玩的官方免费场地。', [
        ('Toban 和 Loch Drummond', 'Toban 和 Loch Drummond 都玩过。说起最有印象的一张图，你会提北加州题材的丘陵，还是山谷里的长短布局？',
         [('Toban 丘陵，记得第一次看到的风景', 'a'), ('山谷两布局，喜欢在同一场地找到新的部分', 'i')], 'FREE LOCH'),
        ('先想起林石哪个画面', '林石公园你已经开过几次。多年后最可能先记住的是比赛画面，还是傍晚留下的那张图？',
         [('比赛画面，当时最在意最后出现的结果', 'f'), ('傍晚那张图，喜欢一眼就认得出的光线', 'a')], 'LIME Q2 PHOTO'),
        ('波特兰和 Silverstone 各做过一场', '波特兰和 Silverstone 都比过。再想起那天，你觉得自己记得更清楚的是新见的场地，还是后来熟起来的那份比赛？',
         [('新见的场地，第一眼比成绩印象深', 'i'), ('熟起来的比赛，想起当时怎么对照结果', 't')], 'TRACK Q2'),
    ]),
    ('记住赛事的哪一段', '回顾已有比赛、非联网和无额外权益。', [
        ('单一车型或杂车组合', '混合车型和 Caterham 同款都玩过。最想以后再打开的是哪套？',
         [('同款，想继续看同类对手的结果', 't'), ('混合，喜欢看看之前没凑在一起的画面', 'i')], 'FREE Q2'),
        ('按时间与按圈数各做过', '自己安排过按时间结束和按圈数结束。现在再说最顺的一晚，最记得哪种设置帮到了你？',
         [('按时间，知道几点能收住这次游戏', 'pace_flexible'), ('按圈数，能完整记着自己做了多少', 'f')], 'Q2'),
        ('自由列表给了什么乐趣', '你从 Series 换回全车全图之后，第一次把不同车和赛道配在一起。最喜欢先挑车，还是先从场地决定这次怎么玩？',
         [('先挑车，选择能体现那晚想玩什么', 'creative_edit_trial'), ('先找场地，地图上不熟的总会先吸引我', 'i')], 'SERIES FREE TRACK'),
    ]),
    ('把回放当记录还是当照片', '从已经保存过的素材推断游戏偏好。', [
        ('看车群还是看一台车', '用电视镜头回看过一场短赛。印象最深的是几台车一起进入画面，还是后来一直跟着的那辆？',
         [('车群，那一刻很像真的在看一场直播', 'a'), ('跟着那辆，一路看下去才留住了故事', 'game_recording')], 'CAM PHOTO'),
        ('两张虚拟照片不会都保留', '你给 Toban 那场留过一张风景照、一张近车照。现在只挑一张留作这场的记号，会挑哪张？',
         [('风景照，认得出这场是在什么地方', 'a'), ('近车照，这个涂装才是当时最想留下的', 'game_recording')], 'FREE PHOTO'),
        ('用过路面预设后的画面差异', '换过 RealRoad 预设，也对比过截图。再打开游戏会先看那组图，还是用相同预设换台车再试？',
         [('画面前后，想看当时是不是猜对了', 'navigation_information_review'), ('拿去换车，想知道放到同一环境里的效果', 'creative_edit_trial')], 'ROAD PHOTO Q2'),
    ]),
    ('再回去先找哪次体验', '用本机游戏已完成的设置选择重温。', [
        ('从虚构赛道回到熟悉实景', '玩过 Loch Drummond 也玩过波特兰。下次只有一个短周末，你会先回自己熟的场地，还是继续把没走完的虚构布局看全？',
         [('熟场地，想看自己能不能复现那次结果', 't'), ('虚构布局，那里还有我没看清楚的地方', 'i')], 'LOCH TRACK Q2'),
        ('哪台 Tatuus 真正记下了', 'FT-50 和 USF-17 都选过。决定再试一次时，你会挑记得圈速的车，还是挑外形上一直印象更深的车？',
         [('挑记得圈速的，下次就能有对照', 't'), ('挑外形印象深的，开菜单时就知道想找它', 'a')], 'FREE Q2 SHOW'),
        ('演员是自己还是官方场景', '你曾为了照相而打开一场 Lime Rock 回放。再次点进它，更想重看自己比赛的那段，还是再当摄影师换个角度？',
         [('重看比赛，上一遍没把那一段看全', 'game_recording'), ('再换角度，上次还想试个新的构图', 'creative_edit_trial')], 'LIME PHOTO CAM'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'RF2PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'RF2_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='仅用本人已安装的官方免费项目、单人菜单或已留回放。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='rfactor2pc', title='rFactor 2（模拟赛车）', game_ids=['steam-365960'],
              scope='Windows PC 本体单人 Quick Event、已安装的官方免费车与赛道、RealRoad 和回放拍照。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['简中 Steam 可见 172 篇评测；展示采用原名加中文类型说明，搜索推荐 rF2。',
                               '各项以本人已有 Studio 397 免费内容为前提。2026 年 11 月官方宣布将移除 RaceControl，题包只用单人和回放。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='rFactor 2 · PC 本体单人', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
