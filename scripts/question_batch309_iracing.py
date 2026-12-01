"""Original iRacing questionnaire for regular Windows membership content."""

from question_authoring import SIGNALS


def source(key, title, url, fact, limit, kind='official_support'):
    return dict(id=f'IRACING_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 原版 iRacing PC 条目 · 简中用户证据',
           'https://store.steampowered.com/app/266410/iRacing/?curator_clanid=9174759&curator_listid=1506&l=schinese',
           'iRacing 是会员制 PC 客户端，简中 Steam 快照有 311 篇简中评测；商品名为 iRacing。',
           '商品页语言表没有反映之后启动器上线的简中选项；iRacing Arcade 属独立游戏。', 'official_store'),
    source('BASE', '官方会员基础车辆和赛道',
           'https://support.iracing.com/support/solutions/articles/31000168894-what-content-comes-with-iracing',
           '基础会员可玩已包含的车和场地，是否支持 AI 须另查项目。',
           '题面只用基础内容，不要额外订阅等级、外部平台或购买其它车辆。'),
    source('TRACKS', '官方赛道总表 · Included 筛选',
           'https://www.iracing.com/tracks/',
           '官方基础标记涵盖筑波、Lime Rock Park、Summit Point、Charlotte、Okayama、Oran Park。',
           '明确排除新版收费 Laguna Seca、付费扫描更新和已退役布局。', 'official_product'),
    source('CARS', '基础车辆清单 · Formula Vee Classic、Mazda、Ray FF1600',
           'https://www.iracing.com/cars/',
           '基本会员车表中包含 Global Mazda MX-5 Cup、Formula Vee Classic、Ray FF1600、Street Stock。',
           '车名以本体为准，不包含付费 Cutlass、Conqueror 或现行额外车包。', 'official_product'),
    source('AI', '官方 · AI Single Player 单场、赛季和重跑',
           'https://support.iracing.com/support/solutions/articles/31000153530-how-to-use-iracing-ai',
           '单人 AI 可跳环节、暂停，设圈数或时长、车手、赛历和时段；季表可用 Re-run Last Race。',
           '单人不影响 iRating 或安全评分，不涉及正式资格赛、线上对抗或地区时段。'),
    source('ROSTER', '官方 · AI 名单、号码、套装和颜色',
           'https://support.iracing.com/support/solutions/articles/31000153531-ai-rosters',
           '可使用默认名单或新建，每位可改虚拟姓名、号码、游戏涂装、头盔和套装。',
           '只是游戏虚拟角色，不需任何真人信息。'),
    source('AICONTENT', '官方 · 适用 AI 的铺装内容清单',
           'https://support.iracing.com/support/solutions/articles/31000159313-content-available-for-ai-asphalt',
           '可在所列筑波、Oran Park、Lime Rock、Summit Point、Okayama 等铺装布局及对应 Mazda、Vee、Ray 车类进行 AI 游戏。',
           '仅在玩家所选布局显示支持 AI 时使用。'),
    source('TEST', 'iRacing 官方新手指南 · Test Drive 和本地对照',
           'https://www.iracing.com/new-racer-guide/',
           'Test Drive 可选车、图、天气、时段；可对照当局最佳与个人最佳，测试后也可在 Laps 页查看。',
           '题面只问界面切换和虚拟目标，不给实际赛道驾驶建议。', 'official_product'),
    source('ATTACK', '官方 · 单人 Time Attack 的实际入口',
           'https://support.iracing.com/support/solutions/articles/31000175931-how-to-enter-a-time-attack-session',
           'Time Attack 从单人页打开已列出的车和赛道，点击当前可用条目开一局。',
           '条目轮换，测试只用已经可见且本人有基础权限的组合，不保证哪天哪时有特定组合。'),
    source('DELTA', '官方 · 一场内和历史分段时间显示',
           'https://support.iracing.com/support/solutions/articles/31000133605-clear-split-deltas-from-the-sim',
           'Splits 可查看本人整体或当局的最好圈及分段。',
           '只读时间表，不提供驾驶技巧。'),
    source('REPLAY', '官方 · 本机保存整场或分段回放',
           'https://support.iracing.com/support/solutions/articles/31000147317-how-to-cut-and-save-a-replay',
           '退出模拟前可留回放，使用游戏内工具截取片段，启动器有 Replays 入口。',
           '仅采用自己的本机回放，不要求上传。'),
    source('CAM', '官方 · 回放切镜头、看其它车、按圈查看',
           'https://support.iracing.com/a/solutions/articles/31000133517',
           '回放可更换镜头、查看下一台车、隐藏界面及切换上一圈或下一圈。',
           '仅限已完成的游戏回放。'),
    source('PAINT', '官方 · Paint Shop',
           'https://support.iracing.com/support/solutions/articles/31000133480-how-do-i-custom-paint-my-iracing-cars-',
           '游戏 Paint Shop 可选择预置图案、颜色、号码、赞助图标并保存。',
           '只用游戏内预置，不要求第三方涂装工具或文件。'),
    source('S3', '官方 2026 S3 · 启动器简中、新小地图、车身与赛道边界',
           'https://support.iracing.com/support/solutions/articles/31000179016-2026-season-3-initial-release-notes-2026-06-09-01-',
           '启动器正式支持简中、有新地图小组件，基础包含 Charlotte；Laguna Seca 已变收费，两款新 Vee 车壳额外付费。',
           '不把启动器有简中写成局内所有标注翻译。', 'developer'),
    source('S4', '官方 2026 S4 · 小组件固定与参考车显示',
           'https://support.iracing.com/support/solutions/articles/31000179517-2026-season-4-initial-release-notes-2026-09-09-01-',
           '已实装简单固定小组件和普通屏幕的 Reference Car UI，部分固定布局与 VR 功能有条件。',
           '只用游戏显示选择；不引用下一季路线图、正式区域时段或现实操作。', 'developer'),
    source('NET', '官方 · 启动联网与服务状态',
           'https://support.iracing.com/support/solutions/articles/31000133584-can-i-drive-the-sim-offline-',
           '官方支持说明模拟器启动和测试需要联网。',
           'AI Single Player 由启动器进入，不声明整套服务可完全断网启动。'),
]


GROUPS = [
    ('先独自开还是加 AI', '选择不同但确认可用的单人入口。', [
        ('筑波 Ray FF1600 的两种打开方式', '筑波 2000 已选 Ray FF1600。你会开 Test Drive 自己看看，还是直接开一局 AI 单场？',
         [('自己开，今天想随意换换游戏设置', 'pace_flexible'), ('开 AI 单场，想早点看到和同组一起的结算', 'k')], 'CARS TRACKS AICONTENT TEST AI'),
        ('Lime Rock 试车和限时挑战', 'Lime Rock 的 Vee Classic 已练过，Time Attack 也正好有这个组合。这次继续自己试车，还是留个挑战圈速？',
         [('继续试车，想把自己没看明白的部分再看一次', 't'), ('开挑战，想要一份这次的记录', 'f')], 'TRACKS CARS TEST ATTACK'),
        ('同一台 Mazda 跨两张基础图', '刚用 Mazda MX-5 玩完 Summit Point 的 AI。剩下十几分钟，要用原条件再开一场，还是试车去冈山看看？',
         [('同条件再来，想看看自己多久能做出相近结果', 't'), ('去冈山，想在不同地方试同一台车', 'i')], 'TRACKS CARS AICONTENT AI TEST'),
    ]),
    ('把 AI 一场排成什么节奏', '只通过游戏菜单选择环节、开始时间和终点。', [
        ('筑波练习或直进排位', '筑波 AI 单场时间有限，你会加短练习，还是直接开排位？',
         [('加练习，想先看看今天这个版本的筑波', 'i'), ('直接排位，想更快看到自己的位置', 'k')], 'TRACKS AICONTENT AI'),
        ('Oran Park 计时长短', 'Oran Park 的 AI 菜单可按圈数或按时间结束。今晚还要做别的事，你会选哪种？',
         [('按时间，有个明确的结束点', 'pace_flexible'), ('按圈数，想知道这一局完成了多少', 'f')], 'TRACKS AICONTENT AI'),
        ('Summit Point 先跑哪一个环节', 'Summit Point 的单人练习结束，界面可进排位，也能直接去正赛。你会留哪个环节？',
         [('排位，想先看看今天的对照成绩', 't'), ('直接正赛，今天主要想体验一场完整比拼', 'f')], 'TRACKS AICONTENT AI'),
    ]),
    ('AI 车手名单怎么用', '用 iRacing 独有的本机 AI 名单作选择。', [
        ('同款 Mazda 的两种名单', '给 Mazda MX-5 开 AI 单场。你会用默认车手名单就开，还是自己编一份几场都能沿用的名单？',
         [('用默认，今晚想快一点进入比赛', 'pace_flexible'), ('自己编，想让几场里的名字有点连续性', 'y')], 'CARS AI ROSTER'),
        ('Vee 名单先改名字还是车身', 'Vee Classic 的自订名单已建好。你只想先弄一项，会先改 AI 车手的虚拟姓名和号码，还是配他们的涂装？',
         [('先改姓名号码，结果出来以后能认出谁是谁', 'y'), ('先改涂装，想一眼认出同场的几台车', 'a')], 'CARS AI ROSTER'),
        ('下一站还留着旧名单', 'AI 赛季刚比完首站，下一站能沿用这批对手。你想继续用原名单，还是在下一站的设置里换一组？',
         [('沿用，想看看熟悉的名字后面怎么变化', 'y'), ('换一组，想让另一场看起来有点不同', 'i')], 'AI ROSTER'),
    ]),
    ('一季排好了先接哪件事', '围绕本体 AI Season 真正提供的单站独立选项。', [
        ('Mazda 的冈山和筑波赛序', '你给 MX-5 建了两站 AI 赛季。第一站想放熟悉的冈山，还是开场就放还不太熟的筑波？',
         [('冈山，用熟悉的图定下这一季的节奏', 'y'), ('筑波，想一开始就遇到新场景', 'i')], 'TRACKS CARS AICONTENT AI'),
        ('上一站再跑或继续前进', 'Summit Point 刚打完，赛季页可重跑上一站。你会再试一下，还是打开赛历去下一站？',
         [('重跑，想看相同条件下能不能不一样', 't'), ('去下一站，想看一季接下来是什么样', 'f')], 'TRACKS AI'),
        ('统一赛程或一站一套', 'AI 赛季的每站都能单独设时段。你会把两场都放在白天，还是给 Oran Park 那站换个时段？',
         [('都白天，想看地图不同带来的差别', 't'), ('换时段，想看这一站有自己的样子', 'a')], 'TRACKS AICONTENT AI'),
    ]),
    ('计时页给自己看什么', '参考车、分段与私人记录均只读游戏界面。', [
        ('筑波当轮与历史时间', '筑波试车刚完成几圈。计时页能看这次最好，也能看历史最好。你会先对照哪一个？',
         [('这次最好，想看今天的几圈变化', 't'), ('历史最好，想知道这次离旧记录多远', 'k')], 'TRACKS TEST DELTA'),
        ('参考车显示开关', '你已经在普通屏幕试车里选到自己的参考车。你会给它开提示面板，还是关掉提示先只看车？',
         [('开提示，想看这个新界面多了哪些信息', 'navigation_information_review'), ('关提示，今天喜欢画面干净一点', 'a')], 'TEST S4'),
        ('回放里翻哪份数字', 'Summit Point 的回放正开着。你会先看最好单圈，还是翻同一圈每段的时间？',
         [('看单圈，想先知道这份记录的总数', 'f'), ('看分段，想看看变化集中在哪一段', 't')], 'TRACKS TEST DELTA REPLAY'),
    ]),
    ('不同屏幕配置给谁用', '只问已经上线的 HUD 布局与启动器语言。', [
        ('小地图和计时显示', '筑波的参考时间和赛道小地图都开着。屏幕想腾点地方，你会先留地图还是先留计时？',
         [('留地图，更想知道画面现在在哪一段', 'navigation_information_review'), ('留计时，更想看到自己的记录怎么变', 't')], 'TRACKS TEST S3'),
        ('启动器语言选择', '新版启动器可以切简中。你会切过去看看单人菜单，还是留英文沿用熟的叫法？',
         [('切简中，想更快找到要用的菜单', 'navigation_information_review'), ('留英文，已经记得几个常用页面叫什么', 'pace_flexible')], 'S3 STORE'),
        ('回放只留固定的图层', '回放时有些小组件能固定保留。你这次想只留自己用到的那一项，还是先把屏幕收起来看全景？',
         [('保留那一项，想一边看一边对照数字', 'navigation_information_review'), ('收起来，先看画面本身', 'a')], 'REPLAY S4 CAM'),
    ]),
    ('给这场回放留多少', '使用本机剪辑和重播界面作选择。', [
        ('只留一段或存整场', '筑波这场 MX-5 的 AI 还没退出。你会剪下一段最想再看的，还是存整场？',
         [('剪一段，下次直接就能翻到喜欢的地方', 'game_recording'), ('存整场，想留住这一场怎么慢慢变化', 'y')], 'TRACKS CARS REPLAY AI'),
        ('Charlotte 回放的两种视角', 'Charlotte 椭圆回放已经打开。你会一直跟自己的 Street Stock，还是切到另一台车看看同一圈？',
         [('跟自己，想找出刚才记得的那一段', 'game_recording'), ('换台车，想看看这一圈还能怎么被看见', 'i')], 'TRACKS CARS REPLAY CAM'),
        ('Lime Rock 拍哪一帧', 'Vee Classic 的 Lime Rock 回放停在喜欢的一圈。你会从赛道镜头留张图，还是先换到车上试试画面？',
         [('留赛道镜头，想把周围环境一起留下', 'a'), ('换成车上，想用当时看到的角度做记录', 'game_recording')], 'CARS TRACKS CAM REPLAY'),
    ]),
    ('自订外观先做哪一步', '编辑游戏中现成的车手和车辆外观。', [
        ('Ray 的漆面配色取舍', 'Ray FF1600 的 Paint Shop 已经开着。你会沿用现成图案只换颜色，还是先找个很不一样的预置？',
         [('只换颜色，想保留熟悉的图案', 'a'), ('先换预置，今天想看看完全不同的一套', 'creative_edit_trial')], 'CARS PAINT'),
        ('两台 AI 车的区别', '名单里两台 MX-5 的外观太像。你想先改 AI 车的号码，还是给其中一台换涂装？',
         [('改号码，翻成绩单时也能认得出来', 'y'), ('换涂装，比赛画面里一眼就找得到', 'a')], 'ROSTER CARS'),
        ('整理旧名单还是直接去玩', '给 Vee 的 AI 车手刚配过头盔，已经有点晚了。你会再配好套装，还是先用这份名单去玩一场？',
         [('配好套装，想把这套外观完整存下来', 'f'), ('先去玩，想看看现有的车手在场上是什么样', 'pace_flexible')], 'AI CARS ROSTER'),
    ]),
    ('最想记住哪张基础图', '回顾本人玩过的基础会员组合。', [
        ('筑波和冈山日常', '筑波与冈山都玩过。现在想重回其中一场，你会选记得最清楚的画面，还是记得最清楚的圈速？',
         [('画面那场，光看地点就能想到那天怎么玩', 'a'), ('圈速那场，想知道自己现在还能不能做到', 't')], 'TRACKS TEST DELTA'),
        ('Charlotte 和 Lime Rock', 'Charlotte 椭圆的 Street Stock、Lime Rock 的 Vee 都试过。哪次更想拿出来先聊？',
         [('Charlotte，那一晚第一次认真玩了椭圆', 'i'), ('Lime Rock，记得自己在那张图的变化', 't')], 'TRACKS CARS TEST'),
        ('Oran Park 换过两种玩法', 'Oran Park 玩过独自试车，也跑过 AI。最想再打开的是自己逛场地的那次，还是和一组对手一起玩的那次？',
         [('自己逛那次，想把当时的几个发现再看一遍', 'i'), ('和 AI 那次，记得最后看结果的感觉', 'k')], 'TRACKS TEST AI AICONTENT'),
    ]),
    ('AI 赛季里记住了什么', '在已完成的虚拟赛历和名单间回顾取舍。', [
        ('赛季常见脸与场地图', 'MX-5 的 AI 赛季已经走过几站。现在最先记得的是重复见到的几位车手，还是每张地图不同的样子？',
         [('几位车手，名字反复出现就有印象', 'y'), ('几张地图，换一站就像换了次游戏', 'i')], 'AI ROSTER CARS'),
        ('重跑上一场的动机', '用 Re-run Last Race 把同一场 AI 跑过两次。最记得你当时想重跑的原因是什么？',
         [('想和第一次对照，看看哪些地方起了变化', 't'), ('舍不得这场这么快结束，还想再玩一次', 'a')], 'AI'),
        ('一季留下哪份物件', '有一季留下完整赛历，也存过其中一场回放。现在只翻一样，你会打开赛历页，还是那一场回放？',
         [('赛历，看看那一阵子先后去了哪些地方', 'y'), ('回放，对那一场的记忆最具体', 'game_recording')], 'AI REPLAY'),
    ]),
    ('认识自己的是哪份记录', '回顾现有时间和画面收集经历。', [
        ('成绩进步与分段有趣', '筑波的最佳圈和分段都查过。哪一种让你后来还会想打开这套计时？',
         [('最快圈能直接对照，容易知道有没有进步', 't'), ('各段各有差别，适合慢慢看哪里变了', 'navigation_information_review')], 'TRACKS TEST DELTA'),
        ('回放是自己或另一辆车', 'Charlotte 的一份回放里，你换镜头看过自己，也看过另一台车。哪段现在还想看？',
         [('看自己的，找到了一段当时没记清的经历', 'game_recording'), ('看另一台，换个角度以后很像一场新比赛', 'i')], 'TRACKS REPLAY CAM'),
        ('截图与同套涂装的成绩', '给 Ray 的配色存过图，也用它留过一份计时。现在更想翻的是那张图，还是那份成绩？',
         [('翻图，很喜欢那次做成的样子', 'a'), ('翻成绩，想到套涂装就会想起那回的结果', 'f')], 'CARS PAINT TEST DELTA'),
    ]),
    ('下次重新打开的第一件事', '只回顾已经亲历的 PC 本体功能及版本变化。', [
        ('回看新小地图最初能做什么', '新版的赛道小地图和参考车显示都试过。再开前，你更想看看自己留的小地图布局，还是找那辆参考车？',
         [('看小地图摆法，试过几种之后有一个顺眼的', 'a'), ('找参考车，想继续查同一条图上的变化', 't')], 'S3 S4 TEST'),
        ('想先去涂装室还是名单', '你在 Paint Shop 给自己配过车，也编过一份 AI 车手表。现在最想先回哪个页面？',
         [('涂装室，想看看还能配出什么样子', 'creative_edit_trial'), ('车手表，想再用熟悉的那些名字跑一场', 'y')], 'PAINT ROSTER'),
        ('语言换过后最想回的是哪页', '简中和英文启动器都用过。换了语言之后，你更愿意多翻 AI 赛季页，还是本机回放列表？',
         [('赛季页，自己安排下一次比什么更顺手', 'y'), ('回放列表，愿意花时间把以前玩过的翻出来', 'game_recording')], 'S3 AI REPLAY'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'IRACINGPC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'IRACING_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose,
                             interpretation_boundary='仅适用于本人 Windows 客户端已开放的会员基础内容或留存记录。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='iracingpc', title='iRacing（模拟赛车）', game_ids=['steam-266410'],
              scope='现行 Windows 正式基础会员内容，启动需联网；题面用 AI 单人、试车、适用 Time Attack、自带涂装和本机回放。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 简中可见 311 篇评测，显示英文原名和中文玩法说明。2026 第三季已正式实装启动器简中；局内不假定完整汉化。',
                               '只用标准会员基础内容、2026 第四季公开菜单和本人过去经历。排除付费 Vee 车壳、新版 Laguna Seca、线上约赛时段和 iRacing Arcade。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='iRacing · PC 基础会员体验', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
