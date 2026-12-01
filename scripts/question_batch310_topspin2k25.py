"""Original Windows questions for the standard TopSpin 2K25."""

from question_authoring import SIGNALS


def source(key, title, url, fact, limit, kind='official_support'):
    return dict(id=f'TS25_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam 简中 Windows 正式本体',
           'https://store.steampowered.com/app/1785650/TopSpin_2K25/?l=schinese',
           '发行方 Steam 名为《TOPSPIN 2K25》，Windows 有简中界面和字幕；可从本地表演赛进入。',
           '只问标准本体，未采用额外服饰或付费玩法。', 'official_store'),
    source('STATUS', '2K 当前在线服务日程',
           'https://support.2k.com/hc/en-us/articles/33058906107667-2K-Online-Services-Status',
           '官方表计划线上服务持续至 2027-12-31；结束后官方列 TopSpin Academy 和 Exhibition 为离线项目。',
           '计划日期可变；离线学院不保证线上奖励。'),
    source('MODES', '2K · Exhibition 和 TopSpin Academy',
           'https://support.2k.com/hc/en-us/articles/28112388505235-TopSpin-2K25-Game-Modes',
           '离线表演赛可选人物、场地、比赛设置，可本地四人；学院有麦肯罗旁白、文字和分项目标。',
           '学院练习与线上奖励分开，MyCAREER 需联机。'),
    source('ACADEMY', '2K · 基础、进阶、打法课程',
           'https://newsroom.2k.com/news/topspin-2k25-game-mode-details-revealed',
           '学院按基础、进阶、打法风格列课；离线表演可单人与 AI 单打、AI 搭档双打及同屏本地双打。',
           '只比较游戏内教程和赛事菜单，对现实训练无推导。', 'developer'),
    source('SCORE', '2K 本体计分方案说明',
           'https://support.2k.com/hc/en-us/articles/28116332217491-TopSpin-2K25-Scoring-Systems',
           '官方列出经典计分、10 分抢十、20/40 分激烈决胜局、赢球加分失误扣分和连分玩法。',
           '题干以表演赛当前已解锁格式为前提，分数为游戏规则，不承诺未经解锁即可用。'),
    source('MANUAL', '2K Windows 简体中文手册',
           'https://cdn.2k.com/topspin/topspin-2k25/manuals/pc/TopSpin2K25_Online_Manual_%28Simplified_Chinese%29_PC_%28For_HK%29.pdf',
           '官方简中 PC 手册含学院、表演赛、赛制选项及游戏节奏指示。',
           '只借用模式名称和游戏界面，不引用现实动作说明。', 'official_product'),
    source('COURTS', '2K · 已发布球场、地面效果和 Timing Meter',
           'https://newsroom-anz.2k.com/news/topspin-2k25-gameplay-showcase-and-full-list-of-tournaments-and-venues-revealed-including-all-four-grand-slamr-tournaments',
           '标准阵容包括温网、法网、美网、澳网和上海大师赛，有草地、红土、硬地及击球时机表。',
           '具体场地以本地表演赛已解锁项目为前提。', 'developer'),
    source('ROSTER', '2K · 本体首发可选球员',
           'https://newsroom-anz.2k.com/news/topspin-2k25-roster-revealed-bridging-past-present-and-future-of-tennis-icons',
           '标准球员包括费德勒、塞雷娜·威廉姆斯、阿加西、桑普拉斯、阿尔卡拉斯、梅德韦杰夫、高芙和格拉芙。',
           '不假定额外服装或 DLC，人物组合为玩家在游戏中自选。', 'developer'),
    source('LAUNCH', '2K · Windows 发布与户外场馆时段',
           'https://newsroom.2k.com/news/rally-on-in-topspinr-2k25-now-available-worldwide',
           '户外球场有三种时段，四大满贯及首发球员写入正式本体；可从游戏学具体控制。',
           '仅讨论虚拟昼夜画面。', 'developer'),
    source('LAVER', '2K 八月更新 · 柏林、旧金山表演赛场馆',
           'https://support.2k.com/hc/en-us/articles/32397414217619-TopSpin-2K25-Patch-Update-August-14-2024',
           '拉沃尔杯柏林与旧金山场地更新进表演赛；男线曾把赛事加入 MyCAREER。',
           '本体更新后的表演赛可用场馆；仅回顾曾玩的联网生涯。'),
    source('STAT', '2K 十二月更新 · 两分之间的统计',
           'https://support.2k.com/hc/en-us/articles/36285067828115-TopSpin-2K25-Patch-Update-December-9-2024',
           '比赛非进行回合间新显示制胜分、非受迫性失误、Ace 和最长多拍等统计。',
           '仅当题面所述展示出现时成立；不冒称可随时调用。'),
    source('CALENDAR', '2K 七月更新 · 生涯训练与精力提示',
           'https://support.2k.com/hc/en-us/articles/31140636748563-TopSpin-2K25-Patch-Update-July-15-2024',
           'MyCAREER 有 Serve Bullseye 和 Shot Selector 等训练，有报名时的角色精力警告。',
           '只回忆玩家历史，MyCAREER 不列为离线项目。'),
    source('DIFF', '2K 十月更新 · 已实装 AI 难度与历史赛历',
           'https://support.2k.com/hc/en-us/articles/33969946581011-TopSpin-2K25-Patch-Update-October-9-2024',
           '表演赛和生涯使用 AI 难度选项；生涯赛历、已实装赛事与三套自建球员服装可用。',
           '不问在线周目标或付费奖励。'),
    source('NAME', '中文媒体 PC 首发 · 上旋高手 2K25',
           'https://www.ithome.com/0/764/571.htm',
           '媒体将 Windows Steam 商品匹配为《上旋高手 2K25》。',
           '作为中文搜索别名，主标保留 Steam 官方名。', 'publisher_press'),
]


GROUPS = [
    ('先练哪门学院的课', '选择 2K25 提供的本地教程以及课目完成节奏。', [
        ('基础击球时机和打法课', '学院的击球时机课还差一个目标，打法课也能开。只玩十分钟，你先点哪门？',
         [('再做时机目标，想知道哪里没对上', 't'), ('开打法课，想看看球员还能怎么选', 'i')], 'MODES ACADEMY COURTS'),
        ('麦肯罗的旁白与任务提示', '麦肯罗学院课刚开，旁白和任务文字都来了。你会先听完解释，还是看完目标就开始试？',
         [('听完，想弄清楚这课具体要做什么', 'navigation_information_review'), ('看目标先试，边玩边找这课的感觉', 'creative_edit_trial')], 'MODES ACADEMY MANUAL'),
        ('进阶吊球课或表演赛', '刚做完学院基础课。你会接着开进阶吊球课，还是先开一场表演赛感受一下？',
         [('进阶课，想先学一项游戏操作', 't'), ('表演赛，想先看看整场玩起来怎样', 'f')], 'MODES ACADEMY'),
    ]),
    ('先把这一场定成单打还是双打', '以本地同屏和 AI 搭档两种实际结构作决定。', [
        ('一个人的球员选择', '准备玩一局表演赛。你会用费德勒开单打，还是拉一个 AI 搭档组成双打？',
         [('费德勒单打，每一分都能看到自己的选择', 't'), ('组双打，想看看和另一个球员同场的样子', 's')], 'ROSTER ACADEMY'),
        ('两位本地玩家对打或搭档', '朋友就在旁边，两只手柄都连好了。是互相打单打，还是组一队打 AI 双打？',
         [('单打，想知道两个人的打法会碰出什么', 'k'), ('搭档，想一起玩出一场完整的双打', 'g')], 'MODES ACADEMY'),
        ('第三位朋友来了', '本地已经有三人，表演赛能用 AI 填一个位置。你会马上开始三人加 AI，还是先轮着玩单打？',
         [('加 AI，三个人现在就一起进场', 'g'), ('轮着单打，每个人都能打一小局', 'y')], 'MODES ACADEMY'),
    ]),
    ('选赛制看今晚想玩多久', '游戏提供的不同计分形式承担真实时间和体验取舍。', [
        ('抢十和经典分局', '计分菜单已有抢十和经典分局。只想玩一小会儿，你会开哪种？',
         [('抢十，想早点打一场收尾', 'pace_flexible'), ('经典，还是想一局一局看比分变化', 'y')], 'MODES SCORE MANUAL'),
        ('长一点的决胜局', '今晚只想用一场定胜负。激烈决胜局的 20 分和 40 分都能选，你会留哪一个？',
         [('20 分，想快点看到结算', 'pace_flexible'), ('40 分，想看中途会怎么拉开', 'f')], 'MODES SCORE'),
        ('连分和加减分', '你们都解锁了连分制和赢球加分、失误扣分的模式。今晚先试哪一个？',
         [('连分制，想看看断分后比分会怎样', 'i'), ('加减分制，想一路看分数往哪边跳', 'navigation_information_review')], 'MODES SCORE'),
    ]),
    ('同一个对手换到哪里', '比较本人已解锁表演赛的不同具体场景。', [
        ('法网红土与温网草地', '同一场表演赛想再玩一回。你会留在法网红土，还是把同一对球员放去温网草地？',
         [('留法网，想比较这次和上次的表现', 't'), ('去温网，想看看换场地后整局什么样', 'i')], 'MODES COURTS'),
        ('上海与纽约的场景偏好', '上海大师赛和美网已经可选。今晚先在熟悉的上海开，还是去没仔细看过的纽约？',
         [('上海，进场就认得这一片的布置', 'a'), ('纽约，有个从没选过的场地想看看', 'i')], 'COURTS LAUNCH'),
        ('两座拉沃尔杯球馆', '表演赛已有拉沃尔杯柏林和旧金山。你想选常玩的那座对照成绩，还是先把另一座打开看看？',
         [('选常玩的，接着上次的组合对比', 't'), ('开另一座，今天想换换赛场的样子', 'a')], 'LAVER MODES'),
    ]),
    ('让哪两位球员见面', '使用可在本作标准名单里安排的跨年代或熟悉组合。', [
        ('阿加西与桑普拉斯', '已经选了阿加西，对手还没定。你会选桑普拉斯重现经典对阵，还是选阿尔卡拉斯打一场跨时代对决？',
         [('桑普拉斯，这组一看就有比赛味道', 'a'), ('阿尔卡拉斯，想知道两代球员碰面是什么样', 'i')], 'ROSTER LAUNCH'),
        ('同一位对手换一边', '上一局用阿尔卡拉斯对梅德韦杰夫。再打一局你会交换身份，还是留在原来的阿尔卡拉斯？',
         [('交换，想试试刚才对面那位在游戏里什么感觉', 'i'), ('沿用，想用同一个人看看能否更顺手', 't')], 'MODES ROSTER LAUNCH'),
        ('女单一个熟一个新', '女单表演准备好了。你会继续用塞雷娜，还是试没选过的格拉芙？',
         [('塞雷娜，想把熟悉的操作用得更稳定', 't'), ('格拉芙，想认识游戏里另一个年代的球员', 'i')], 'ROSTER MODES LAUNCH'),
    ]),
    ('比赛之间看哪一条反馈', '用游戏实际弹出来的画面提示选择注意点。', [
        ('最长多拍与制胜分', '一分结束后，屏幕滚出了最长多拍和制胜分。你更想留意哪一个？',
         [('最长多拍，想知道那次让人印象深的回合有多长', 'a'), ('制胜分，想知道最后比分是怎么来的', 'navigation_information_review')], 'STAT'),
        ('提示表与学院页二选一', '最近老觉得游戏里出手早了。你会再开表演赛留意时机表，还是折回学院把那门课做一遍？',
         [('再打一场，想在当场的提示里看出变化', 't'), ('回学院，想把提示单独看懂', 'navigation_information_review')], 'ACADEMY COURTS MODES'),
        ('名次没有变化但统计不同', '同一位对手连打两场，结果相同。下一场间歇里你会先留心统计有什么不同，还是直接选新场地？',
         [('看统计，结果一样也可能有不同过程', 'navigation_information_review'), ('换场地，这晚更想多体验一处球场', 'i')], 'STAT COURTS MODES'),
    ]),
    ('对照结果时保留哪项', '在支持难度、比赛环节和时段的小菜单里一次只换一项。', [
        ('固定 AI 难度或试高一档', '用高芙刚打完一轮表演赛。下一场你会保留 AI 难度做对照，还是调一档试试？',
         [('保留，想把两次的比赛放在一起看', 't'), ('调一档，对新的比赛结果有点好奇', 'k')], 'DIFF ROSTER MODES'),
        ('白天与夜赛的美网', '美网户外场到了选择时段的时候。你会留默认白天，还是专门挑夜场看看球场亮起来？',
         [('留白天，今天想尽快进比赛', 'pace_flexible'), ('选夜场，想留一场不同灯光的比赛', 'a')], 'COURTS LAUNCH MODES'),
        ('场地和球员只换一个', '费德勒这局已经打过。要对照下一局，你是留同一组球员换球场，还是留球场换对手？',
         [('换球场，想看同一组合放到另一种地面', 'i'), ('换对手，想看看同一球场能打出什么变化', 't')], 'ROSTER COURTS MODES'),
    ]),
    ('今晚最后一件事', '选择本地开新比赛、收尾或返回游戏教程。', [
        ('表演赛的最后一轮', '朋友还可以多留一小会儿。你们是换成短赛制再打一局，还是回到单人学院补那个老没完成的目标？',
         [('再打一局，趁今天两个人都在', 'g'), ('去学院，想把一直差一点的目标做完', 'f')], 'MODES SCORE ACADEMY'),
        ('双打里的位置换一回', '刚和 AI 搭档赢了一局双打。你会再开一次双打换个搭档，还是用同一球员回到单打？',
         [('换搭档，想玩出和刚才不一样的组合', 'i'), ('回单打，想试试只有自己时会怎样', 't')], 'ACADEMY ROSTER'),
        ('旧金山与学院风格课', '在旧金山打完表演赛，发现临时还有几分钟。你会再打一场，还是去学院看看和这局不一样的打法课？',
         [('再打一场，想把刚才的感觉多留一会儿', 'a'), ('去看打法课，想看看游戏还教了哪些打法', 'navigation_information_review')], 'LAVER ACADEMY MODES'),
    ]),
    ('想起这个球场时最先想到什么', '回顾已经解锁、实际玩过的本体场地。', [
        ('上海的两份记忆', '上海大师赛既单打也玩过双打。哪一次的画面现在还会想起来？',
         [('单打，记得比分一点一点走起来的感觉', 'f'), ('双打，记得四个球员一起出现的样子', 'g')], 'COURTS ACADEMY'),
        ('温网与法网留下的印象', '你玩过温网草地和法网红土。更想重开的是场地记忆强的那一场，还是比分最接近的那一场？',
         [('场地记忆强的，画面让我愿意回去', 'a'), ('比分接近的，想知道领先会不会交换', 'k')], 'COURTS MODES'),
        ('拉沃尔杯两馆的第一次', '柏林和旧金山都用本地表演赛进过。最想重温的是第一次看到的新场馆，还是上次换过不同对手的那一场？',
         [('回新场馆，想再看看当时没来得及看的角落', 'i'), ('回那场对手，想再试一次这个组合', 't')], 'LAVER MODES ROSTER'),
    ]),
    ('学院里什么变成了习惯', '从真实练过的课目回顾本人对游戏反馈的偏好。', [
        ('记得旁白还是屏幕目标', '麦肯罗学院打了好几课。过段时间回想，你会先想到教练那句解释，还是完成目标时跳出来的提示？',
         [('那句解释，后来想起操作前会想起它', 's'), ('目标提示，做到那里才发现自己弄懂了', 'f')], 'ACADEMY MODES MANUAL'),
        ('进阶目标与打法选课', '进阶课和打法课都学过。最想让自己再进一次的是做得更熟的技巧课，还是试过后会换球员的风格课？',
         [('技巧课，再做一回能感到自己的变化', 't'), ('风格课，它让我试了没用过的球员', 'i')], 'ACADEMY COURTS ROSTER'),
        ('教学或表演赛先说哪个', '第一次玩的时候你先上课再打表演赛。要说什么时候开始喜欢这款游戏，会选通过课程，还是打完第一场？',
         [('通过课程，终于明白屏幕提示在说什么', 'navigation_information_review'), ('打完第一场，整场交手让我想再玩', 'f')], 'ACADEMY MODES'),
    ]),
    ('哪种同屏比赛值得重开', '回顾本人已玩的离线对阵，不要求线上玩家。', [
        ('本地抢十或经典分局', '你和朋友打过抢十，也玩过经典分局。现在再约一局，你最愿意重开哪一种？',
         [('抢十，有一小会儿也能打完', 'pace_flexible'), ('经典，喜欢分成好几段慢慢打', 'y')], 'MODES SCORE'),
        ('老球员曾经换位', '你分别用阿加西和桑普拉斯打过同一组合。更想重开的是自己最顺手的一边，还是刚开始玩还不熟的那边？',
         [('最顺手的一边，想看看能不能保持那种发挥', 't'), ('还不熟的一边，回头想再认识一下他', 'i')], 'ROSTER LAUNCH MODES'),
        ('印象里的双打到底是什么', '有一场表演赛跟 AI 搭档打到很晚。回想时你记得更多的是两个人在同边，还是后来结算的结果？',
         [('记得搭档，一起追比分的画面更有意思', 'g'), ('记得结果，最后打完那一刻特别清楚', 'f')], 'MODES ACADEMY'),
    ]),
    ('留下一次最想再过的进度', '回顾存档历史或永久保留模式里的现有体验。', [
        ('不依赖生涯的本地回忆', '你在两档难度用过相同的表演赛阵容。现在先记得打熟之后的那场，还是第一场结果没猜到的时候？',
         [('熟起来那场，发现自己慢慢看懂游戏了', 't'), ('意外那场，当时比平时多想了一会儿', 'i')], 'MODES DIFF ROSTER'),
        ('曾开的 MyCAREER 月历', '如果你玩过联网生涯，回想有一月先训练又报了比赛。更记得完成训练目标，还是后来比赛一路走到哪儿？',
         [('完成训练目标，记得怎么把一项任务补完', 't'), ('后来的比赛，赛历上终于有一段完整进度', 'f')], 'MODES CALENDAR DIFF'),
        ('球员阵容改变后的进度', '你在旧金山拉沃尔杯球馆先玩单打，后来试了双打。同一个地方，哪个进度更想重来一次？',
         [('单打，想把当时差一点没做到的结果补回来', 'f'), ('双打，换了阵容之后场面更让人记得住', 'g')], 'MODES LAVER ACADEMY'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'TS25PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        boundary = '只回顾过去亲自玩过的联网生涯。' if number == 12 and index == 1 else '只用本人 PC 已开放的相应本体内容和选项。'
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'TS25_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)],
                             design_purpose=purpose, interpretation_boundary=boundary))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='topspin2k25pc', title='TOPSPIN 2K25', game_ids=['steam-1785650'],
              scope='Windows Steam 标准本体，离线 TopSpin Academy 与 Exhibition，少量联网 MyCAREER 玩家历史回顾。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['官方简中 Steam 名为 TOPSPIN 2K25，简中常用名上旋高手 2K25 可作搜索别名。',
                               '2K 计划在线服务至 2027 年 12 月 31 日。官方列本地表演赛和网球学院为服务结束后仍可用的模式；学院奖励需联网。',
                               '不依赖当前或未来在线赛程，唯一的生涯回顾是可以换开的替代题。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='TOPSPIN 2K25 · PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
