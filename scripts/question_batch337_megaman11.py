"""Original Mega Man 11 Windows Steam base-game questionnaire."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/742300/Mega_Man_11/?l=schinese'
LAUNCH = 'https://news.capcomusa.com/mega_man/blog/2018/10/02/ready-mega-man-11-is-out-now'
PC_GUIDE = 'https://gamefaqs.gamespot.com/pc/228479-mega-man-11/faqs/76555'
PLAY = 'https://www.youtube.com/watch?v=SKxReF8Ci8I'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'MM11_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam 简中 · Mega Man 11 Windows 正式本体', STEAM,
           '2018-10-02 发行，Windows 单人平台动作，支持简中。正式商店名 Mega Man 11，简体中文评测数已超过 50。',
           '题库仅用独立正传第十一作，排除《洛克人》合集、X 系列、本体以外的原声和额外乐曲。', 'official_store'),
    source('CNAME', '国家新闻出版署 · 洛克人11 客户端名称',
           'https://www.nppa.gov.cn/bsfw/jggs/cxjg/202404/t20240408_841646.html',
           '大陆客户端公开登记用名为“洛克人11”；Capcom Steam 商店保留英文 Mega Man 11。',
           '只使用中文游戏名作检索和显示，不用审批日期代替 Steam 发售日期。', 'official_product'),
    source('STAGES', 'Capcom 正式发售 · 八位机器人大师与关卡', LAUNCH,
           '八位头目对应本体关卡，包含砖块场景的 Block Man 与冰冻博物馆的 Tundra Man；可自由选定起点。',
           '不列固定推荐顺序；表述为独立可玩关卡。'),
    source('GEARS', 'Capcom 上市说明 · 双齿轮',
           'https://news.capcomusa.com/mega_man/blog/2018/05/29/gear-up-for-mega-man-11-available-october-2nd',
           '速度齿轮让游戏动作变慢，力量齿轮增强当前能力，使用太久会过热；可关闭并等量表回落。',
           '题面只用夸张的卡通游戏机制，不要求现实操作，也不要求低血量启动两种齿轮。'),
    source('FORMS', 'Capcom 上市说明 · 特殊能力与外观',
           'https://news.capcomusa.com/mega_man/blog/2018/05/29/gear-up-for-mega-man-11-available-october-2nd',
           '打完一位首领可获得其能力；装备后机体外观也改变，有游戏内切换能力菜单。',
           '不假设某个敌人的唯一正确解法。按玩家实际解锁能力作答。'),
    source('LAB', 'Capcom 上市说明 · 莱特博士实验室', LAUNCH,
           '玩家用关卡螺丝在实验室找莱特博士、Roll、Auto 换 E 罐、额外生命和升级。',
           '只写游戏资源与已开放的货架选择，不写快速攒螺丝办法。'),
    source('SUPPORT', 'PC 正式关卡攻略 · Rush 与实验室物件', PC_GUIDE,
           'Rush Coil 接近高平台，解锁后 Rush Jet 可飞过部分横向空隙；实验室有 E 罐、额外生命与自动蓄力配件。',
           '以攻略的道具和本体可见段落作佐证，题面不用任何特殊按法、解锁条件或跳过方式。', 'firsthand'),
    source('BLOCK', 'Capcom 制作人演示 · 方块关卡', 'https://blog.playstation.com/archive/2018/10/02/expert-tips-for-conquering-mega-man-11s-opening-block-man-stage',
           'Block Man 关有落下的砖块、推进的墙及塔形中间头目；关尾还会变成大号砖块形态。',
           '仅使用和完整 PC 正式版相同的场景，不需要主机试玩。', 'publisher_press'),
    source('PARK', 'Capcom 官方演示 · Bounce Man 的弹跳乐园',
           'https://www.youtube.com/watch?v=ksIKe5EAlGs',
           'Bounce Man 关是彩色游乐园，有弹跳球和弹簧跳跃；正式实录 32:58 可核同一关。',
           '不会将预告片提供的主机试玩教程列为 Windows 本体内容。', 'publisher_press'),
    source('TUNDRA', 'Capcom 关卡介绍 · Tundra Man 冰封博物馆',
           'https://news.capcomusa.com/lets/browse/tundra-man-skates-into-mega-man-11',
           '冻原头目在冰封博物馆登场；关卡冰面会滑，存在机械乳齿象展品，Tundra Storm 的范围随力量齿轮改变。',
           '只问本次游玩的动作和关卡记忆，不加现实冰面、工具或动物操作。'),
    source('ROUTE', '完整本体实录 · 八关与齿轮要塞', PLAY,
           '全流程含 07:46 Block Man、15:23 Acid Man、23:58 Impact Man、32:58 Bounce Man、46:47 Fuse Man、53:05 Tundra Man、58:31 Torch Man、1:03:34 Blast Man、1:12:52 起 Gear Fortress 以及 1:34:05 威利结局。',
           '只核对 Steam 同版本关卡和 2D 玩法；按本人到过的关或存档回答。', 'firsthand'),
    source('DIFFICULTY', 'Capcom 正式发售 · 四种难度', LAUNCH,
           '新手（Newcomer）、休闲（Casual）、普通（Normal）、超级英雄（Superhero）有不同的容错设置，休闲较普通检查点多。',
           '选项按开新档时选择难度，不声称能在现有存档中途切换。'),
    source('CHALLENGES', 'Capcom 上市说明 · 挑战关与游戏规则', LAUNCH,
           '本体有计时、气球挑战、节制使用普通炮的 Buster Breakdown 和不直接依附于原关卡的 Playground 小挑战。',
           '不承诺线上排行榜持续可用；选择题只要求游戏内的挑战规则。'),
    source('AWARDS', 'PC 正式挑战攻略 · 挑战评分和解锁', PC_GUIDE,
           '挑战分支包含 Time Attack、少跳、气球、按场景解锁的 Playground 小挑战及其不同勋章。',
           '不问玩家没解锁的指定任务，不写达成分数或解题序列。', 'firsthand'),
    source('STORY', 'Capcom 上市说明 · 威利与莱特的往事', LAUNCH,
           '威利在研究时期提出双齿轮，莱特与他意见不同；威利在现在改造八位机器人，洛克人让莱特给自己装原型。',
           '只用本作开场与正式流程结尾；不拼接其他系列剧情。'),
    source('GALLERY', 'Steam 本体 · 概念画与已解锁图鉴', STEAM,
           'Capcom 在本体页面列有画廊；Steam 官方成就另确认随游戏打开已解锁的图鉴档案。',
           '以本体概念图或角色图鉴为准，不假定能从画廊播放任意动画。', 'official_store'),
]


GROUPS = [
    ('把哪关放在前面', '用本体自由选关和三组独立的真实关卡决定路线。', [
        ('落砖关和冰封博物馆', '新档里能自由选关。你会先去方块人的落砖场地，还是冻原人的冰封博物馆？',
         [('去方块人关，想先把规则看得见的砖块跳顺', 't'), ('去冰封博物馆，想先看看冰面左右怎么滑', 'i')], 'STAGES BLOCK TUNDRA'),
        ('弹跳乐园和电力关', '弹跳人和 Fuse Man 都还没打。下一关想进弹跳乐园，还是先看看电力关？',
         [('去弹跳乐园，想先试会反弹的彩球', 'a'), ('去电力关，想看看地形和电流要怎么配合', 'i')], 'STAGES PARK ROUTE'),
        ('先打火炬人或回头打落下的一关', '火炬人关还没试，冲击人关却只差最后一段。今天先开哪一关？',
         [('去火炬人关，想趁这次还没摸清它先看看', 'i'), ('回冲击人关，趁自己还记得上次卡在哪儿', 'f')], 'STAGES ROUTE'),
    ]),
    ('什么时候用齿轮', '检查玩家何时想停下来理清变化，何时愿意用新能力试。', [
        ('落砖前用减速或留到下一段', '方块人关又开始落砖。你会开速度齿轮看清落点，还是留到后面再用？',
         [('现在开，想先看明白砖块是什么顺序落的', 'navigation_information_review'), ('先留着，想用正常速度把眼前这一段接起来', 't')], 'BLOCK GEARS'),
        ('弹跳连过或慢下来改落点', '弹跳乐园里还得跳过好几颗弹力球。你会按原来的速度接下去，还是先开速度齿轮找落点？',
         [('照原速跳，想把反弹的节奏一口气接下去', 't'), ('开速度齿轮，想仔细认清下一球离自己多远', 'navigation_information_review')], 'PARK ROUTE GEARS'),
        ('冰旋风的两个版本', '已经拿到 Tundra Storm。第一次拿它重打旧关，你先看普通冰旋风，还是直接试力量齿轮版？',
         [('先看普通版，自己想知道原本能覆盖哪一片', 'navigation_information_review'), ('试力量齿轮版，想看看整块屏幕变成什么样', 'i')], 'TUNDRA FORMS GEARS'),
    ]),
    ('刚拿到一个能力要怎么用', '将特殊能力、洛克人外观和本体关卡关联，避免指定唯一克制。', [
        ('取得落砖能力后继续还是重打', '拿到方块人的能力了。你会马上换一个没打过的关，还是找熟悉的关试一次？',
         [('进新关，想看看哪里会临时想到用它', 'i'), ('进熟关，想拿同一个画面对照装备前后', 'navigation_information_review')], 'FORMS BLOCK ROUTE'),
        ('看反弹路线或改用熟悉的基础形态', '弹跳人的能力已经装备。进下一关，你会先试球会往哪弹，还是先换成熟悉的基础形态？',
         [('先试球，想看看屏幕有墙时弹回来是什么样', 'creative_edit_trial'), ('先换回去，想用熟悉动作把新场地跑一遍', 'p')], 'FORMS PARK ROUTE'),
        ('配色还是能力手感', '刚打完两位头目，有几种机体外观。再选装备时，你先试一套喜欢的样子，还是先拿自己会用的能力？',
         [('试喜欢的外观，想看看它动起来有什么区别', 'creative_edit_trial'), ('拿会用的能力，想靠熟悉的手感把下一段接起来', 'p')], 'FORMS STAGES'),
    ]),
    ('螺丝到手怎么花', '让实验室的即时支援和长期升级成为可信的不同选项。', [
        ('E 罐或一条命', '进实验室时，螺丝只够买你想要的其中一件。你先拿 E 罐，还是多带一条命？',
         [('拿 E 罐，想在打得最顺的一趟里补一回', 'b'), ('多带条命，想给自己留一次重新来的机会', 't')], 'LAB SUPPORT'),
        ('自动蓄力或保留螺丝', '实验室已经摆出自动蓄力配件。你会买来试，还是先存着螺丝留给后面？',
         [('买来试，想知道少管一件事以后会不会更顺手', 'creative_edit_trial'), ('继续存，等碰到具体卡住的地方再花', 'y')], 'LAB SUPPORT'),
        ('先翻现货还是去下一关', '打完方块人，身上多了不少螺丝。你是先回实验室翻货架，还是直接选下个头目？',
         [('翻货架，想让轮到自己卡住时已经有几样好用的', 'y'), ('选下个头目，想先看看我缺的到底是什么', 'i')], 'LAB BLOCK'),
    ]),
    ('有没有用上 Rush', '用机械狗两种本体形态和三处明确关卡场景区分平台玩法。', [
        ('方块关高处能量罐', '方块关里看见高处的 E 罐。你会叫 Rush 弹上去取，还是先沿原路线走？',
         [('叫 Rush，想把已经看见的补给收入手', 'f'), ('先沿路走，今天更想把关打到最后', 'pace_flexible')], 'SUPPORT BLOCK'),
        ('弹跳乐园的上行段', '乐园里一段爬高老是没接好。你有 Rush 弹簧，准备借它试一次，还是继续用原来的弹跳球？',
         [('借 Rush，想试试换个起跳点能不能接上', 'i'), ('跳弹力球，想把这个地方本来的节奏练顺', 't')], 'SUPPORT PARK ROUTE'),
        ('解锁 Rush Jet 后的横向空隙', 'Rush Jet 已解锁，又看见一道横向大空隙。你想试飞过去，还是逐个平台跳？',
         [('试飞一下，想看看能不能换条舒服的走法', 'creative_edit_trial'), ('按原来的平台跳，想把每个落脚点记牢', 't')], 'SUPPORT'),
    ]),
    ('另开存档时选怎样的容错', '四档原版难度与实际学习目标配对。', [
        ('普通或休闲重看关卡', '普通档已经走过几关。想另开一档重看关卡时，你会留普通难度，还是开检查点多些的休闲？',
         [('留普通，这次想看自己在同样条件下稳了多少', 't'), ('开休闲，想把以前顾不上看的关卡景走一遍', 'a')], 'DIFFICULTY STAGES'),
        ('新手或休闲过冰面', '重新开档练冰面时，你想用跌落容错高的新手，还是先试休闲？',
         [('新手，想专门体会空中的跳和落地后的滑', 'navigation_information_review'), ('休闲，我想保留一点每次落地都要认真的感觉', 't')], 'DIFFICULTY TUNDRA'),
        ('普通或超级英雄再跑一遍', '本体已经通关。再开一档会留普通，把关卡走得更顺，还是试超级英雄难度？',
         [('普通，想拿熟悉的设置复盘自己最爱的一段', 'f'), ('超级英雄，想看看关卡的变化会让我改掉哪些习惯', 'i')], 'DIFFICULTY ROUTE'),
    ]),
    ('挑战菜单里换点什么', '三个真挑战规则对应不同选法，以本地游玩结果为准。', [
        ('同一张图的计时和气球', '常打的那关开了计时和气球挑战。现在只够玩一局，你想选哪个？',
         [('计时，想知道熟关能不能打得再顺一点', 't'), ('气球，想看同一套地形换个任务后会怎样', 'i')], 'CHALLENGES AWARDS'),
        ('少跳或少开炮', '同一关的少跳和少用普通炮挑战都开了。你更想先试哪种规则？',
         [('少跳，想重新找一次自己平时随手跨过去的地方', 'navigation_information_review'), ('少用普通炮，想试试哪些动作原来可以省下', 'creative_edit_trial')], 'CHALLENGES AWARDS'),
        ('挑战拿到银牌后要不要留在本关', '一项挑战拿了银牌，Playground 也已经开了。你想补这关成绩，还是先去看小游戏？',
         [('还留在这关，想把刚才几处小失误接好', 'f'), ('开 Playground，想看看跳出这一关还能比什么', 'i')], 'CHALLENGES AWARDS'),
    ]),
    ('剧情或要塞推进到哪儿', '用威利改写八位机器人和原版齿轮要塞的真实进度做取舍。', [
        ('八关之后先补道具或直进要塞', '八位头目都打完了，齿轮要塞刚打开。你先回实验室补一轮道具，还是直接进要塞看看？',
         [('回实验室，我想先把最后几关要用的东西配好', 'y'), ('进要塞，先看看这次威利把什么放在了开头', 'i')], 'STORY ROUTE LAB'),
        ('要塞第二段或独立挑战', '齿轮要塞第一关已经过了。今天剩的时间，你会接第二关，还是退回菜单打个短挑战？',
         [('接第二关，想顺着刚才的进度往里看', 'f'), ('回挑战，想先玩一局能马上看到成绩的', 'pace_flexible')], 'ROUTE CHALLENGES'),
        ('回看开场或看本体设定图', '通关以后想回味剧情。你会用新档回看威利和莱特的开场，还是先翻已经解锁的概念图？',
         [('回看开场，想重新看两个人怎么谈双齿轮', 'a'), ('翻概念图，想看看角色在画进关卡前还有什么样子', 'navigation_information_review')], 'STORY GALLERY ROUTE'),
    ]),
    ('对哪一幕留得住', '从已打关卡确切的风景、平台段和头目呈现回忆游戏。', [
        ('方块人化身或冰场登台', '方块人变大那幕和冻原人在冰场登场那幕都见过。你先想起哪一段？',
         [('方块人，记得整个画面被大身形占满的感觉', 'a'), ('冻原人，记得一进场滑冰动作就跟着灯光出来', 'game_recording')], 'BLOCK TUNDRA ROUTE'),
        ('弹跳球颜色或跳跃的手感', '弹跳乐园最容易让你想起来的是一屏彩色球，还是好不容易接上的一串反弹？',
         [('彩色球，画面一亮我就知道是哪一关', 'a'), ('一串反弹，最想再玩一次的是接起来的手感', 't')], 'PARK ROUTE'),
        ('博物馆标本或滑冰', '回想冰封博物馆，先浮出来的是那副机械象骨架，还是洛克人在冰上打滑的样子？',
         [('机械骨架，记得看到它时才真有在逛展馆的感觉', 'a'), ('冰上打滑，记得自己后来在哪儿开始踩得稳', 't')], 'TUNDRA ROUTE'),
    ]),
    ('齿轮和关卡哪一次合拍', '回想不同平台段里真实齿轮与 Rush 体验，判断兴趣而非技术。', [
        ('同一关的慢速与复原', '在方块人关试过速度齿轮。后来最记得的是砖块一下变慢，还是关掉之后照原速也接过去了？',
         [('一下变慢，从那一刻才看清它们怎么落', 'navigation_information_review'), ('照原速也接过去，终于能把那一大段玩顺', 't')], 'BLOCK GEARS'),
        ('大冰旋风或保留原动作', '装上冻原人的能力后再想这关，更先记起力量齿轮填满屏幕的冰旋风，还是他登场转身的动作？',
         [('满屏的冰旋风，想看其他能力加强时又会变成什么样', 'i'), ('他转身的动作，我到现在先能想起那次登场', 'a')], 'TUNDRA GEARS FORMS'),
        ('第一次看 Rush 弹起或飞过空隙', '在本作试过 Rush 两种形态。你最记得弹到高台那回，还是飞过屏幕那回？',
         [('弹上高台，记得跳到原来够不着的地方', 'i'), ('飞过去，记得一眼能看到整段平台从下面掠过', 'a')], 'SUPPORT'),
    ]),
    ('完成之后最想留一项记录', '用本人拿过的挑战结果或真图鉴反映复玩重点。', [
        ('气球成绩与平常计时', '同张图玩过普通计时和气球挑战。哪一局的分数或时间更值得自己留着？',
         [('普通计时，我记得在哪串动作里找回了时间', 'game_recording'), ('气球挑战，好玩在熟关突然要留意另一套东西', 'i')], 'CHALLENGES AWARDS'),
        ('多个铜牌还是够得着的金牌', '挑战里已经有好几块铜牌，也有一关离金牌很近。回看时你更愿意点开哪类？',
         [('点多块铜牌，想顺着看看自己试过哪些不一样的规则', 'i'), ('点离金牌近的那关，想记起还缺的是哪一段', 'f')], 'CHALLENGES AWARDS'),
        ('挑战结果或角色图鉴', '只想开游戏看一眼以前留下的东西。你会翻挑战结果，还是去图鉴找喜欢的角色？',
         [('翻挑战结果，想看看最后留下的最好成绩', 'game_recording'), ('翻角色图鉴，想再看看当时设计里容易错过的细节', 'a')], 'CHALLENGES AWARDS GALLERY'),
    ]),
    ('回想剧情里在意的人', '从故事、角色画廊和关卡回忆区分不同的游玩关注点。', [
        ('起因或威利要塞结尾', '本体剧情里，博士们最初争论双齿轮和威利要塞的结局，你更常想起哪一段？',
         [('最初争论，知道两人原来在同一处做研究让我挺在意', 'a'), ('要塞结局，接着打完所有关才看到，印象更牢', 'f')], 'STORY ROUTE'),
        ('实验室伙伴或路上的机械狗', '说到这作哪位同伴让你记得最清楚，你会讲实验室的 Roll 和 Auto，还是路上叫出来的 Rush？',
         [('实验室那两位，回去买东西时说过的话我还记得', 'a'), ('Rush，记得我第一次站在它弹簧上真正跳起来', 't')], 'LAB SUPPORT STEAM'),
        ('做调查的滑冰角色或主角的外观', '更想翻一份角色资料时，你会选会滑冰的冻原人，还是装备能力时的洛克人？',
         [('冻原人，想看看一个调查机器人怎样会迷上滑冰', 'a'), ('洛克人，想对照每种装备带来的造型细节', 'creative_edit_trial')], 'TUNDRA FORMS GALLERY'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'MEGAMAN11PC{number:02d}'
    variants = []
    for index, (key, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{key}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'MM11_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=text, signal=SIGNALS.get(signal, signal))
                                      for i, (text, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 Windows 独立正式本体玩过的关卡、能力及挑战回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='megaman11pc', title='洛克人11（Mega Man 11）', game_ids=['steam-742300'],
              scope='2018 Steam 原生 Windows 本体：八关、齿轮要塞、莱特实验室、Rush、四档难度、本地挑战及图鉴。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 商店正式名称 Mega Man 11。主管部门记录“洛克人11”，用于中文显示与搜索。',
                               '只用卡普空独立正传第十一作，不使用合集、其他系列、主机试玩专属项目或付费原声。挑战题不依赖现时线上排行。',
                               '只问卡通游戏关卡、装备菜单、画廊和剧情。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='洛克人11 · Steam PC 正式本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
