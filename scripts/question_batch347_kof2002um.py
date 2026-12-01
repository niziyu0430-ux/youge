"""Dedicated questions for the Steam version of KOF 2002 Unlimited Match."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/222440/?l=schinese'
SNK = 'https://game.snk-corp.co.jp/official/kof2002um'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/222440'
PLAY = 'https://www.youtube.com/watch?v=j1oNlYLRghs'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'KOF02UM_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · 222440 Windows UM', STEAM,
           'SNK 与 Code Mystics 的 Steam 版为 THE KING OF FIGHTERS 2002 UNLIMITED MATCH；简中评测过 50，游戏语言未列简中。',
           '是 2015 年上 Steam 的 UM，排除原机台 2002、改版和移植应用。', 'official_store'),
    source('CN', 'Steam 中文玩家实录 · 拳皇2002UM',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2962080887&l=schinese',
           '简中用户针对该 Steam 版本使用 02UM 和 KOF 2002um 的称呼；保留官方英文名供搜索。',
           '属于中文通称。第三方汉化、修改和宏攻略不作为答题内容。', 'firsthand'),
    source('ALIAS', '中文 PC 社区用名 · 拳皇2002终极之战', 'https://www.3h3.com/patch/203370.html',
           '中文页面把 Steam 的 KOF2002UM 写成“拳皇2002终极之战”。',
           '仅核实中文搜索别名，补丁不在题包范围内。', 'firsthand'),
    source('PC', 'SNK · Steam PC 发售新闻稿', 'https://game.snk-corp.co.jp/press/pdf/150228_01.pdf#page=1',
           '确认本体的 66 人阵容、50 个挑战、无尽、练习以及原版 UM 画面。',
           '只问 Windows 正式版已看到的内容。', 'publisher_press'),
    source('TEAM', 'Steam PC 实录 · 三人选队和出场表', PLAY,
           'PC 版 Team Play 可选三人并排列顺序，能用改编组合或预设队；实录包含两个京克隆、克隆实验室等场景。',
           '只问虚构角色与本机选择，不使用练习宏或改版玩法。', 'firsthand'),
    source('ROSTER', 'SNK · UM 选人扩展与历代 NESTS 人物', f'{SNK}/dr_neogeo/001.html',
           'UM 增加 NESTS 篇角色与原创无名；京、K’与无名的虚构身份和火焰表现有关。',
           '不把旧版无相对应的角色或继任者混进选人，练习只用已能选的角色。'),
    source('NAM', 'SNK · 无名的设定与手套', f'{SNK}/character/nameless/ex.html',
           '无名的专属手套、NESTS 身份和他在 UM 的描写由 SNK 公开说明。',
           '手套只当虚构角色识别，不作为实际制造或使用方法。'),
    source('ACH', 'Steam · UM 挑战及结算成就', ACHIEVEMENTS,
           'UM 有 Normal、Expert 各自完成成就、无尽 10/30/65 人、无名乱入、击败 Ω 卢卡尔及练习里的拉尔夫成就。',
           '不规定必出顺序、不写解锁捷径，只按个人已玩经历。', 'official_store'),
    source('TRAIN', 'Steam PC 第一手讨论 · 练习对象设定',
           'https://steamcommunity.com/app/222440/discussions/0/392184522705515689/',
           '本机练习菜单能在 Stand 和 Move 间切换；PC 实录和中文截图也有招式表和练习。',
           '描述菜单选项和游戏节奏；不提供输入指令、动作教程、宏和真实格斗方法。', 'firsthand'),
    source('MAX', 'SNK · UM MAX2 的提示和演出调整', f'{SNK}/dr_neogeo/002.html',
           '本作相对旧机台改变 MAX 计量用法；MAX2 在满足条件时血条发红，角色有专属演出。',
           '只谈游戏量表、屏幕效果和等待偏好；不写按键组合与现实动作。'),
    source('ART', 'SNK · UM 重做的选人、MAX2 特写和场地', f'{SNK}/dr_neogeo/003.html',
           '开发者确认新版选人、顺序画面、胜利画面和 MAX2 特写，代表场景有日本学校、柬埔寨遗迹、互动游乐园与克隆实验室。',
           '不把 PS2 版的三维实现、画廊等当 PC 功能。已知场景同 PC 实录核对。'),
    source('MUSIC', 'SNK · 2002 UM 专属配乐和结尾', 'https://www.snk-corp.co.jp/us/games/kof-portal/series/2002/',
           '官方确认 UM 更换 BGM，并加入队伍结束插画；PC 发行实录印证。',
           '按原版玩过的一段回想；不要求单独购买音轨。', 'official_product'),
    source('TRACKS', '原声发行方 · 2002 UM 曲目表', 'https://www.team-e.co.jp/kdsd-00266-267/',
           'UM 原声记录无名的 Ж’、NESTS 主题 Testament of Nests 等曲，不沿用旧版音轨标题。',
           '仅用于回想本体听过的配乐；不转录歌词或要求播放器。', 'publisher_press'),
    source('OPTIONS', 'Steam · 222440 正式 PC 画面配置更新',
           'https://steamcommunity.com/app/222440/allnews/',
           'PC 正式更新增加扫描线、垂直同步、其他显示器与全屏窗口等选项。',
           '只用 PC 设置界面，不依赖在线回看。'),
    source('DUO', 'PC 本地双人试玩 · 对局和选人', 'https://www.youtube.com/watch?v=2GICpRAriBU&t=980s',
           'PC 实录 16:20 起有本地对局，标注角色与合作约局；SNK PC 产品页确认支持 1–2 人。',
           '只按过去玩过的同屏两人对局，不承诺匹配供给。', 'firsthand'),
]


GROUPS = [
    ('第三个空位给谁', '用 UM 独有角色与组队比较试新和延续原组合。', [
        ('无名补空位或保留老队', '三人队还空一个位。你想塞进新认识的无名，还是把熟悉的第三人换回来？',
         [('放无名，想看看跟已经选好的两人搭不搭', 'creative_edit_trial'), ('放惯用角色，我想把以前那队再打顺一次', 't')], 'TEAM ROSTER NAM'),
        ('克隆京换谁', '菜单里看到 Kyo-1 和 Kyo-2。下把你先试一个克隆，还是继续用已经顺手的草薙京？',
         [('试一位克隆，想看看看着相近会差在哪', 'i'), ('继续草薙京，想把这一套再打一遍', 't')], 'TEAM ROSTER'),
        ('沿用预设队或把 NESTS 角色混进来', '准备打三人通关。你想保留一支预设队，还是把平时很少选的 NESTS 角色混进来？',
         [('用预设队，想看看他们自己的结尾', 'f'), ('自组一队，想试试以前没放一起的三个角色', 'creative_edit_trial')], 'TEAM ROSTER MUSIC'),
    ]),
    ('谁先上场', '利用原版顺序选择与队伍打法，观察尝试和熟练取舍。', [
        ('无名压轴还是开场', '无名已经进队。到了排顺序的画面，你让他第一个上，还是放最后？',
         [('先上，想趁每局开头都能试他的节奏', 'i'), ('压轴，让最熟的角色先把局面接起来', 'f')], 'TEAM ART NAM'),
        ('全是老角色换其中两位次序', '选了自己最常用的三位。你按老顺序开，还是把每次压轴的那位调到前面？',
         [('按老顺序，今天就想打得顺一点', 'p'), ('调到前面，想看看先后换了会不会不一样', 'creative_edit_trial')], 'TEAM ART'),
        ('让搭档先排或先定自己出场', '同屏再次组队对局，朋友想换开场人选。你先排好自己的顺序，还是先听他说换谁？',
         [('我先排，想按准备好的顺序打一次', 'f'), ('先听听，想知道他这回要试什么', 'r')], 'TEAM DUO'),
    ]),
    ('挑战先补还是试新的', '使用确实在 Steam 实装的普通与专家挑战，检验练习选择。', [
        ('普通未清与专家解锁', '普通挑战还有空格，专家已经能点开。你先补普通，还是去看专家的第一项？',
         [('补普通，想把手上这排做完再换', 'f'), ('看专家，想知道条件多了什么', 'i')], 'PC ACH'),
        ('某项专家卡着回练习', '专家的一项一直卡住。你再试一次，还是先去练习房，把对应角色的动作看清？',
         [('再试，刚才快接上的感觉还在', 't'), ('去练习，得先弄清屏幕上那下是怎么出来的', 'navigation_information_review')], 'PC ACH TRAIN'),
        ('挑战榜目标和小队关卡', '普通挑战刚清掉一项。接下来的时间，你继续选新挑战，还是转去打一次三人关卡？',
         [('继续挑战，想看看这组还在测我什么', 'i'), ('去打关卡，想看看组好的队伍走到第几场', 'f')], 'PC ACH TEAM'),
    ]),
    ('练习房先改哪项', '用训练对象与招式说明，比较读屏、整理和即时试手。', [
        ('立着的练习对象或移动对象', '练习里已经能把角色动作打出来。你把对方从站定改成移动，还是留站定练顺几遍？',
         [('改移动，想看看屏幕位置一变我还认不认得', 'i'), ('留站定，先把刚学的动作做顺', 't')], 'TRAIN PC'),
        ('无名看招式表或先试简单动作', '第一次把无名带进练习房。你先翻招式表，还是先按几下感觉他的节奏？',
         [('翻表，先认一认几个动作的名字', 'navigation_information_review'), ('先动起来，想看他跟惯用角色差多少', 't')], 'TRAIN CN NAM'),
        ('拉尔夫练熟或拿新角色过一轮', '在练习房试过拉尔夫之后，你接着练到看得出每次的差别，还是换克拉克也试一把？',
         [('继续拉尔夫，想弄清屏幕提示为何有时不同', 't'), ('换克拉克，想看看同队两人手感差在哪', 'i')], 'ACH TRAIN TEAM'),
    ]),
    ('无尽再跑怎样的一趟', '用单人无尽和真实的过关统计比较选人偏好及目标。', [
        ('无尽用惯用人或用转进来的无名', '今天想打一趟无尽。你选之前纪录最高的人，还是用练过但没拿来打过无尽的无名？',
         [('用惯用人，想和以前最多的场数比', 'game_recording'), ('试无名，今天想看看换人以后节奏会怎样', 'i')], 'PC ACH NAM'),
        ('十场之后休息或追三十', '无尽打到了十场，后面还有三十场的目标。你当天接着冲，还是留着改天再开一把？',
         [('接着打到这趟结束，还想看看今天能走多远', 't'), ('这把收手，愿意留到下次慢慢试', 'pace_flexible')], 'ACH PC'),
        ('被同一个人断掉后选什么菜单', '无尽又被同一位角色截断。你立刻再打，还是先把那个人选进练习房？',
         [('直接再开，想趁对局的节奏还在', 't'), ('进练习，想单独看清他和我站的位置', 'navigation_information_review')], 'PC TRAIN ACH'),
    ]),
    ('量表亮了之后怎么选', '由 UM 红血条、能量和动画反馈提出游戏内取舍。', [
        ('红血条后立刻看动画或留量表', '血条发红，MAX2 的量表条件也到了。你现在就试一次特写，还是留着量表等会儿再看？',
         [('先试，想看到这个角色的整段表现', 'a'), ('先留着，想等自己看清这轮怎么走', 'f')], 'MAX ART'),
        ('练习里看特写或保留一般输入', '下午只想试角色演出。你用练习先看无名的 MAX2，还是用平常动作感受他走动的节奏？',
         [('先看 MAX2，想看特写和舞台接起来是什么样', 'a'), ('先看平常动作，想知道整场会不会用得顺', 't')], 'MAX ART TRAIN NAM'),
        ('三人轮换时观察量表或专注下一位', '小队轮到第二位出场。你会先扫一眼 MAX 量表，还是把眼睛留在新出场角色身上？',
         [('看量表，想知道刚才还留下多少选择', 'management_status_review'), ('看人物，想先认清换人后这一轮的节奏', 't')], 'MAX ART TEAM'),
    ]),
    ('画面怎么摆顺眼', '采用 Steam PC 正式设置中的可逆外观和窗口选择。', [
        ('扫描线与学校背景', '想在日本学校背景再打几把。你会打开扫描线找街机感觉，还是留清楚的原画面？',
         [('加扫描线，我喜欢那层像街机的纹理', 'a'), ('留原画面，背景和人物轮廓更容易看', 'navigation_information_review')], 'OPTIONS ART'),
        ('全屏窗口和原有显示安排', 'PC 刚切过全屏窗口。下一场你就用新设置试一局，还是先换回平常用的样子？',
         [('用新设置，想看看一整场下来眼睛更习惯哪种', 'creative_edit_trial'), ('用平常设置，想固定画面把注意力放回对局', 'p')], 'OPTIONS'),
        ('把窗口拨给同屏朋友或原地保持', '带朋友同屏，另一块屏幕也能用。你先把游戏移过去，让两人都容易看，还是保留这一块打完再说？',
         [('先换屏幕，想和对方找双方都好看的位置', 'r'), ('留这一块，已经开了就先按目前的样子打一把', 'p')], 'OPTIONS DUO'),
    ]),
    ('下一局要自己打还是同屏', '用实际见过的三人剧情、单人无尽与 PC 本地双人安排下一把。', [
        ('从单人给同屏或先完队伍', '自己刚打完一场 Team Play，朋友到旁边了。你先打完这队，还是先和朋友开本地对局？',
         [('先打完队伍，想接着看这组走到哪', 'f'), ('先和朋友开一把，想看看他怎么选队', 'r')], 'TEAM DUO'),
        ('熟队连打或约好每局换人', '两人打完第一盘。你们再用这两队打一把，还是约好各换一位之前没用的人？',
         [('用原队，想立刻再试一次刚才的配合', 't'), ('各换一个，想看两队刚才的节奏会怎么变', 'creative_edit_trial')], 'TEAM DUO'),
        ('先定目标各选一局', '你今天想打三人队，朋友更想试无名的单人对局。就剩一盘时间，谁来选模式？',
         [('我选三人队，想把刚组完的阵容排进一局', 'f'), ('让朋友选，想看看他练的无名是什么样', 'r')], 'PC ROSTER DUO'),
    ]),
    ('最先想到的 UM 角色是谁', '回想最能代表 UM 阵容或单人结算的真实体验。', [
        ('无名出场与 Ω 卢卡尔', '哪个时刻更像你记忆里的 02 UM？无名第一次出场，还是三人通关遇到 Ω 卢卡尔？',
         [('无名出场，那只手套让我一下记住他', 'a'), ('遇到卢卡尔，终于把主力队带到了关尾', 'f')], 'ACH NAM TEAM'),
        ('挑克隆京或给自己留惯用三人', '回头看自己的选人习惯，你更愿意记下第一次用克隆京，还是那支一直打了很多把的队伍？',
         [('第一次用克隆，之前以为会和草薙京差不多', 'i'), ('常用队伍，三个人换到下一个时特别熟悉', 't')], 'TEAM ROSTER'),
        ('拉尔夫的显示和克拉克的样子', '回忆怒队时，最先想起的是拉尔夫那段很长的特效，还是克拉克上场的样子？',
         [('拉尔夫的特效，能记起屏幕从安静到突然亮起来', 'a'), ('克拉克上场，我会想到自己什么时候把他排上去', 'f')], 'ACH ART TEAM'),
    ]),
    ('哪张背景最抓眼', '回想 PC 版 UM 的学校、古迹、游乐园和克隆实验室。', [
        ('学校与柬埔寨遗迹', '只看背景，你更想做一张截图的是京队的学校，还是柬埔寨遗迹？',
         [('学校，想留住那种很日常的背景', 'a'), ('遗迹，想看清石头后面还有什么', 'i')], 'ART TEAM'),
        ('克隆实验室与游乐园', '克隆实验室和 Neo Geo World 游乐园，你更容易凭画面认出哪个？',
         [('实验室，最记得背景跟克隆角色连在一起', 'navigation_information_review'), ('游乐园，最记得后面东西多得一直想看', 'a')], 'ART TEAM'),
        ('MAX2 特写和胜场画面', '能留一帧当纪念，你更想留 UM 的 MAX2 人物特写，还是结算时出现的角色画像？',
         [('MAX2，那一瞬间最像我当时看到的这个人', 'a'), ('胜场画像，想起那一把最终怎么收下来的', 'game_recording')], 'ART PC'),
    ]),
    ('哪些声音还记得', '用官方原声曲表和同版目击画面回想音画，也接受不靠曲名。', [
        ('无名曲和 NESTS 曲', '无名的《Ж’》和《Testament of Nests》都听过。隔一阵再听，你认得哪首更快？',
         [('《Ж’》，想到第一次看到无名的场景', 'a'), ('《Testament of Nests》，想到自己打到那里时的紧张感', 't')], 'TRACKS MUSIC NAM'),
        ('主题和结束插画', '打一队走到结尾，你更记得开打时一直听见的队伍曲，还是最后那张插画？',
         [('队伍曲，几段旋律一来就想起这一队的人', 'a'), ('结束插画，看到三个人最终同框才有完一趟的感觉', 'f')], 'MUSIC TEAM'),
        ('记住舞台主题或爱排阵的变化', '和朋友聊到 02 UM，你最想提的是某张舞台的音乐，还是把惯用队的出场顺序调过来的那把？',
         [('舞台音乐，一响就知道回到自己熟的那张图', 'a'), ('换顺序那把，原来很熟的队伍玩起来突然不一样', 'creative_edit_trial')], 'MUSIC ART TEAM DUO'),
    ]),
    ('玩了很久后最想留下哪种成绩', '区分无尽人数、挑战勾选与本地实况记忆。', [
        ('无尽多打了十场或一项专家清掉', '这两件都做到过的话，你更想记录无尽的最高场数，还是终于清掉的那项专家挑战？',
         [('无尽场数，喜欢隔段时间还能对照', 'game_recording'), ('专家挑战，喜欢看着那个卡了很久的项目划掉', 'f')], 'ACH'),
        ('无名乱入与本地换阵容', '回想意外的一局，你更愿意讲单人突然遇到无名，还是朋友临开打换了不常用的一队？',
         [('遇到无名，记得屏幕突然出现那个名字', 'i'), ('朋友换队，喜欢一起猜这一局会怎么玩', 'r')], 'ACH DUO TEAM'),
        ('练习终于弄清一个提示或本地对手记住角色', '练习里终于看懂 MAX2 的提示，或朋友第一次认出你常用的角色，哪个你更愿意提？',
         [('看懂提示，原来好多次没注意血条已经变色了', 'navigation_information_review'), ('朋友认出角色，喜欢打久了有一起记得的东西', 'b')], 'MAX TRAIN DUO'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'KOF02UMPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'KOF02UM_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='以本人在 Steam Windows《拳皇2002 UM》玩过的角色与规则作答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='kof2002umpc', title='拳皇2002 UM', game_ids=['steam-222440'],
              scope='Steam Windows《拳皇2002 UM》。游戏内阵容、练习、挑战、无尽、像素画面与本地对局。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 官方名为 THE KING OF FIGHTERS 2002 UNLIMITED MATCH，中文通称为拳皇2002 UM、拳皇2002终极之战。简中评论超过 50；Steam 游戏未列简中支持。',
                               '使用 Windows 正式 UM 的 66 人阵容与 50 项挑战；排除原机台 2002、改版、PS2 画廊、本体外内容。',
                               '每次答 12 道专属及 4 道通用，最多再答 2 道；每道专属有两个独立替代。'],
              modes=[dict(id='default', label='拳皇2002 UM · Steam PC', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
