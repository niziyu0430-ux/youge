"""Dedicated questionnaire for the Steam Free Edition of DISSIDIA FINAL FANTASY NT."""

from question_authoring import SIGNALS


STORE = 'https://store.steampowered.com/app/921590/DISSIDIA_FINAL_FANTASY_NT_Free_Edition/?l=schinese'
JP = 'https://www.jp.square-enix.com/dffnt'
BLOG = 'https://blog.jp.square-enix.com/dffnt/information'
PC = 'https://www.youtube.com/watch?v=YrzkoV2feCo'


def source(key, title, url, fact, limit, kind='official_product'):
    return dict(id=f'DISSIDIAFREE_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STORE', 'Steam · NT 免费版条目、角色轮换及语言', STORE,
           'Windows 免费版可用 4 名预选本体角色参加线上和离线对局，角色每周换；繁中界面和字幕与英日配音，简中页面有 482 篇简中评测。',
           '同一 App 下也售卖标准版和豪华版；语言不含简体中文。评测计数按 Steam 页面所示，无法拆分同 App 的不同购买版本。', 'official_store'),
    source('FREE', 'Square Enix · Steam 与 PS4 Free Edition', f'{JP}/fe/',
           '免费型独立入口提供三对三，定期轮换免费角色；故事模式不开放，部分栏目规格有别于标准版。',
           '只问 Windows 免费版实际开放的栏目；不使用付费内容、PS Plus、存档转移或历史联网保证。'),
    source('LAUNCH', '官方 FINAL FANTASY · Steam 免费版发布画面',
           'https://www.youtube.com/watch?v=a28PbWtj-9w',
           '2019 年免费版 Steam 发布片展示幻想人物、三对三、历代场地与动画特效。',
           '宣传片用于核对画面与发行，不能单独证明某角色本周免费或某菜单在免费版开放。', 'publisher_press'),
    source('RECORD', 'rendermax · 免费 Steam 版教学与离线练习实录', PC,
           '2019 年 Windows 原生免费版实录明确进入 Tutorial 和 Sparring，展示教程文字、单局设置和游戏中界面。',
           '只用实际进入的菜单；早期店铺范围及轮换名单不能外推到现在。', 'firsthand'),
    source('PCPLAY', 'SergiuHellDragoonHQ · Steam 免费版亲玩',
           'https://www.youtube.com/watch?v=EP_N_WlGGkc',
           '2021 年 PC 免费版实录展示多人阵容画面、对局 HUD 与赛场呈现。',
           '用于回看个人实际经历，不能确认各区在线、免费项目当前的缓存行为或定期内容。', 'firsthand'),
    source('RULES', 'Square Enix · NT 队伍界面、角色类型及召唤动画', f'{JP}/system/',
           '本作三对三状态栏包含队伍生命量表和个人数值，四个定位、勇气值与 HP 分开，还有目标线及全队召唤量表。',
           '只问画面阅读和个人偏好，不写输入步骤；完整玩法页不能作为免费模式可用性的证据。'),
    source('INTERVIEW', 'Square Enix · PC 免费版制作访谈',
           'https://www.square-enix-games.com/en_GB/news/dissidia-final-fantasy-nt-interview',
           '访谈专谈 Steam 免费版，举例 Cloud 为 Vanguard、Lightning 为 Assassin，并说明 Golbez 的黑龙是本作角色视觉特征。',
           '角色示例需曾赶上免费轮换；不写制作人给出的操作技巧。', 'developer'),
    source('ROTATE', 'Square Enix · 2020 年 2 月 Steam 免费轮换档案', f'{BLOG}/',
           '2 月 13 日轮换有加兰德、史克尔、哥尔贝扎、巴兹；2 月 20 日轮换有弗利奥尼尔、吉坦、蒂娜、艾克斯迪斯；2 月 27 日有暗黑之云、库加、凯夫卡、梵。',
           '只在题材中将当时同时可选的人物搭配；不把日期或轮换当成答题知识，也不预告当前名单。', 'developer'),
    source('SPA', 'Steam NT 亲玩记录 · 免费版离线对局说明',
           'https://steamcommunity.com/app/921590/discussions/0/3806156942403359810/',
           '2023 年报告明确免费版能玩离线对局；选了当前无权使用的人物可能弹出商店。',
           '不把锁定角色当成免费可选角色，不要求访问商店。', 'firsthand'),
    source('SPARRING', 'Steam 亲玩者 · Sparring 允许对 CPU 单挑',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2868274836',
           'Steam 原生 PC 亲玩记录确认本地离线 Sparring 可与 CPU 做 1v1；传统 3v3 仍存在。',
           '仅用离线配置，不包含指南的线上社区部分、Steam 区服设定或通讯。', 'firsthand'),
    source('SETUP', 'Prima 官方攻略 · Sparring 的本地阵容和人数',
           'https://primagames.com/eguides/dissidia-final-fantasy-nt-eguide/one-player-modes/sparring-gauntlet-modes',
           'Sparring 可选队友、对手和各队人数，免费 Steam 版的进入权限另有 PC 实录与 Steam 商店确认。',
           '仅采用该页的 Sparring 部分，不能把 Gauntlet 当成免费版模式。'),
    source('CPU', '亲玩者 · NT 离线设置选场和电脑难度',
           'https://gamefaqs.gamespot.com/boards/210982-dissidia-final-fantasy-nt/77149953',
           '实玩者说明在 Sparring 可选场地、CPU 人数和电脑难度。',
           '按 PC 免费实录与同模式的设定交叉核对。题面只要求自己见过的选项。', 'firsthand'),
    source('EXCLUDE', 'Steam 免费版亲玩 · 未开放的项目',
           'https://steamcommunity.com/app/921590/discussions/0/4327475551420077372/?l=english',
           '2024 年免费版玩家说明无法进入 Gauntlet 连战、故事或开宝箱。',
           '早期平台记录、Steam 成就标签可能与免费实际权限混淆；题库排除上述栏目。', 'firsthand'),
    source('ARENAS', 'Steam NT 亲玩 · 米德加与拉巴纳斯塔等场景',
           'https://steamcommunity.com/app/921590/reviews/?browsefilter=toprated',
           'PC 玩家确认米德加和拉巴纳斯塔出现在 NT，角色交会时会播放系列场地曲和改编。',
           '从亲玩记录使用场地和音画。长篇评价也涉及付费版，不能证明免费项目。', 'firsthand'),
    source('ISLAND', 'NT 亲玩 · 米德加、亚历山德里亚、比塞德岛',
           'https://as.com/meristation/2018/02/05/analisis/1517814000_172890.html',
           '亲玩者记录 FFVII 米德加、FFIX 亚历山德里亚城下町、FFX 比塞德岛和场地变化，核对同 NT 舞台的原版归属。',
           '题中只在本人确认免费 Sparring 已进过该舞台时适用，不引用付费模式。', 'firsthand'),
    source('HUD', 'NT 玩家演示 · 小地图与目标提示',
           'https://www.youtube.com/watch?v=v8b7Y-KHqME',
           '16:48 演示 NT 小地图 UI；整段演示也有勇气与 HP、目标提示线及队伍状态。与 Windows 免费实录对照。',
           '仅讨论看哪块 UI 和如何回忆画面，不提供最优路线、操作招式及线上攻略。', 'firsthand'),
    source('SETTINGS', 'Steam Windows 首发亲玩 · 显示、键鼠与手柄',
           'https://www.reddit.com/r/dissidia/comments/b0am1g/dissidia_nt_pc_version_thread_tech_support_and/',
           '首发亲玩记载 Windows 版有分辨率、画质等设置及键鼠、手柄输入。',
           '仅用常见可访问的原生设置，不要求安装第三方修正、驱动或特定型号，不承诺固定帧率。', 'firsthand'),
    source('SERVICE', 'Square Enix · 2021 街机服务公告',
           'https://blog.jp.square-enix.com/dissidiaff-info/2020/12/003576.html',
           '2021 年 4 月终止的是日本街机 NESYS，官方公告当时明确 Steam NT 及免费版不在此关闭范围。',
           '不作为当前联机状态保证。题目以本地菜单与以往本人实际体验的轮换、对局为准。', 'official_support'),
]


GROUPS = [
    ('这期四人先选谁', '用真正同时开放的轮换人物和角色跨度问优先选择。', [
        ('吉坦和蒂娜同周', '记得吉坦和蒂娜同时免费的那期吗？只打一局，你先选谁？',
         [('吉坦，我想先听他在这一作里怎么说话', 'r'), ('蒂娜，想看看她在三对三里是什么样', 'i')], 'ROTATE FREE'),
        ('史克尔和巴兹同周', '免费轮到史克尔和巴兹的那期，你先留给熟面孔，还是试另一位？',
         [('选史克尔，就想用以前玩系列时喜欢的人', 'r'), ('选巴兹，看看这个少选的人上场是什么样', 'i')], 'ROTATE FREE'),
        ('库加和凯夫卡同周', '库加和凯夫卡都在免费名单时，你先试哪位反派？',
         [('库加，想看他在这个画面里还保不保留原来的气质', 'a'), ('凯夫卡，想知道他在这作的表现有多不一样', 'i')], 'ROTATE FREE LAUNCH'),
    ]),
    ('第一节先看哪件事', '跟游戏的实装教学或同一环境中的亲试比较。', [
        ('勇气和 HP 的课', '刚进教程，勇气值和 HP 老弄混。你把这段再看一遍，还是去 Sparring 看它们在一整局里怎么变？',
         [('重看那段，先分清两个数字各是干什么的', 'navigation_information_review'), ('打一局，想用自己的经历记住两者的区别', 't')], 'RECORD RULES'),
        ('教学有字还是自己动', '教程弹出第一段说明时，你读完再继续，还是看到演示就跟着试？',
         [('读完，免得刚开始就漏掉屏幕提示', 'navigation_information_review'), ('直接试，真动一次更容易记住', 't')], 'RECORD'),
        ('从目标提示回到三对三', '对局里一时看不懂谁在盯着谁。下局前，你回教程认目标线，还是再开一局看哪条线跟着你？',
         [('回教程，我想先认清线和标记各指谁', 'navigation_information_review'), ('再打一局，想看这些线在屏幕上怎么变', 't')], 'RECORD RULES HUD'),
    ]),
    ('练习房把条件留到哪', '离线单局确有可选人数、场地以及 CPU 难度。', [
        ('一对一和三对三', '只够在 Sparring 打一局。你选和 CPU 一对一，还是开一场完整的三对三？',
         [('一对一，我想先体会一个角色的游戏节奏', 't'), ('三对三，我想看几个人同时登场是什么样', 'i')], 'SPARRING RECORD SETUP'),
        ('同一人物换 CPU 档', '昨晚用同一角色打过一局。今天你调低 CPU 难度看看画面，还是留原档和上次比？',
         [('调低，想留点时间看看人和场地的细节', 'pace_flexible'), ('留原档，想知道自己是不是比昨天顺一点', 'f')], 'CPU RECORD'),
        ('电脑队友先定哪边', '开三对三前，CPU 的几格可以改。你先排自己想看的队友，还是接受已有阵容直接开始？',
         [('先排队友，想把平时很少同框的人凑起来', 'creative_edit_trial'), ('直接开始，想看看现成这组会是什么感觉', 'i')], 'RECORD SETUP RULES'),
    ]),
    ('下一把换到哪张图', '只采用已能在本地场地列表遇见的系列场景。', [
        ('米德加和比塞德岛', '练习选图时，你想去米德加的工业城区，还是去比塞德岛海边？',
         [('米德加，想看看原作印象里的大管道在这里什么样', 'a'), ('比塞德，想换一张开阔、颜色亮一点的图', 'pace_flexible')], 'ARENAS ISLAND CPU'),
        ('亚历山德里亚或新场地', '亚历山德里亚城下町已经玩过。下一局留这张，还是从列表挑一张没去过的？',
         [('留这张，想把刚才没留意的街景再看一遍', 'a'), ('换张新的，看看别代作品的场景搬进来是什么样', 'i')], 'ISLAND CPU'),
        ('拉巴纳斯塔与同图换人', '打完拉巴纳斯塔一局。你还在这张图换个免费角色，还是保留原角色换场？',
         [('留在拉巴纳斯塔，换个人看看同一张图的感受', 'creative_edit_trial'), ('保留这个人，想看看另一张图让节奏怎么变', 'w')], 'ARENAS CPU STORE'),
    ]),
    ('画面一忙先看什么', '练习中的屏幕阅读选择，技能发挥和比赛表现不参与推断。', [
        ('小地图和主画面', '三对三一散开，你会先扫小地图找两名队友，还是先在主画面把自己认回来？',
         [('先看小地图，知道大家在哪我才接得上', 'navigation_information_review'), ('先看自己，想从眼前的画面重新找回节奏', 't')], 'RULES HUD PCPLAY'),
        ('队伍亮格和个人数字', '准备再打一局。你想专门看队伍生命格怎么变，还是弄清自己那块勇气值？',
         [('看队伍，想知道三个人的结果怎样连到一起', 'navigation_information_review'), ('看自己的数字，把老看错的那块先认准', 't')], 'RULES HUD'),
        ('时间和召唤条', '练习打到中段。你通常先瞄剩余时间，还是先看召唤条走到哪？',
         [('看时间，想知道现在离这局结束还有多久', 'management_status_review'), ('看召唤条，想知道刚才那段动画是不是快来了', 'i')], 'HUD RULES PCPLAY'),
    ]),
    ('开练前先改一处', '用 PC 原版菜单和双语音的独立选择。', [
        ('先改分辨率还是先看教程', '教程的字看着费劲。你先去改分辨率看会不会清楚些，还是在练习里跟着提示动一遍？',
         [('先改分辨率，能读清提示我才想继续', 'navigation_information_review'), ('先去练习，想亲手试过再看哪里还不懂', 't')], 'SETTINGS RECORD'),
        ('键鼠还是手柄', '第一次进免费版教程时，键鼠和手柄都在手边。你先拿哪套？',
         [('键鼠，我想沿用自己玩 PC 的习惯', 't'), ('手柄，想试试这一作的移动和镜头感觉', 'i')], 'SETTINGS RECORD'),
        ('英日角色语音', '还能打一场练习。你换日语听人物开口，还是留英语，方便自己一边玩一边听？',
         [('换日语，想听熟悉角色在这作里的语气', 'a'), ('留英语，想听清我平时能跟上的几句', 'navigation_information_review')], 'STORE LAUNCH PCPLAY'),
    ]),
    ('名单还剩哪位没碰过', '同样都是免费阵容真实选择，问题分别关心可用、定位和组队搭配。', [
        ('换周后重挑主用人', '免费名单一换，常玩的那位不在了。你先找个同定位的人，还是就挑个完全没试过的类型？',
         [('先找同定位，想保住上周才练出的节奏', 't'), ('试新类型，趁这一期看看差别', 'i')], 'FREE STORE RULES'),
        ('四人中认图标或认原作', '新一期的四个人都能用。你是按定位图标挑，还是按记得的系列角色挑？',
         [('先看定位，我想知道这次能体验哪种感觉', 'navigation_information_review'), ('先看角色，认出原作的人就想先点他', 'r')], 'FREE ROTATE INTERVIEW'),
        ('另一格放谁', '练习房排阵容时，自己已经选好了。你让两位 CPU 来自喜欢的两代作品，还是搭成三个不同定位？',
         [('选两代角色，想看看他们第一次站一队的画面', 'r'), ('换不同定位，想看同场会出现哪些不同风格', 'creative_edit_trial')], 'SETUP RULES RECORD FREE'),
    ]),
    ('一局结束留什么给下一次', '真实可回到同一练习配置、数据或教程，关注下一步取舍。', [
        ('再试熟人或补轮换里没玩过的人', '四名免费角色还差一位没用过。只够打最后一局，你拿上局顺手的人再来，还是把最后一位试了？',
         [('用上局的人，想确认刚才顺手是不是巧合', 'f'), ('试最后一位，想趁轮换之前知道他玩起来是什么样', 'i')], 'STORE FREE RECORD'),
        ('结算或教程记笔记', '打完三对三，只想多留一分钟。你多看一会儿结算，还是回教程找刚才没认出的提示？',
         [('多看结算，我想记一下这局最后是怎么收的', 'game_recording'), ('回教程，那条提示我下回想一眼认出来', 'navigation_information_review')], 'RECORD PCPLAY RULES'),
        ('存截图或今天就停', '碰上免费轮换里的新角色，头像和队伍画面都换了。你截一张留着，还是收掉窗口等下次再玩？',
         [('截一张，有几个人很少看到站在一起', 'game_recording'), ('今天就停，这一局看够了，想下回再慢慢挑', 'pace_flexible')], 'STORE FREE PCPLAY'),
    ]),
    ('什么让角色留在脑子里', '回看曾在免费队伍中出现的人物和视觉设计。', [
        ('哥尔贝扎黑龙或原作人物', '记得轮到哥尔贝扎那期吗？你最容易认出的是他身边的黑龙，还是史克尔又出现在队里？',
         [('黑龙，看到黑影就一下想起玩的是 NT', 'a'), ('史克尔，跟着自己喜欢的人换一作还有熟悉感', 'r')], 'ROTATE INTERVIEW'),
        ('弗利奥尼尔与吉坦', '弗利奥尼尔和吉坦同一周站在人物表上，你后来更常想起哪种感觉？',
         [('弗利奥尼尔，原作走到这里有种重新见面的感觉', 'r'), ('吉坦，喜欢画风差很多的人在一个场地里出现', 'i')], 'ROTATE LAUNCH'),
        ('同一张表的反派与主角', '凯夫卡和梵一起可选的那期，你更想记住熟人的归来，还是没想到会凑上的组合？',
         [('熟人，先想起的是以前玩他的那代作品', 'r'), ('组合，第一次把几代的人放一起才觉得新鲜', 'i')], 'ROTATE FREE'),
    ]),
    ('只留一段音画', '用本人玩过的舞台、配音与召唤构图回顾感受。', [
        ('两张地图的印象', '米德加的管道和比塞德岛的海岸，哪一张更像你记住的 NT？',
         [('米德加，原作的东西被挤进一场对局，就是那种感觉', 'r'), ('比塞德岛，最喜欢在亮蓝的海边看人跑动', 'a')], 'ARENAS ISLAND'),
        ('角色声音和地图改编', '离开游戏后，你更容易哼起赛场的改编曲，还是想起人物的一句配音？',
         [('改编曲，我常靠几句旋律记住一张图', 'a'), ('那句配音，我先想起的是当时喜欢用谁', 'r')], 'ARENAS STORE LAUNCH'),
        ('召唤登场和六个人亮相', '只留一个画面，你选召唤兽登场，还是六个人第一次列队进场？',
         [('召唤登场，喜欢那一刻画面突然变了', 'a'), ('六个人亮相，记得哪些熟面孔碰在了一起', 'r')], 'LAUNCH FREE RULES PCPLAY'),
    ]),
    ('从分不清到看懂的瞬间', '结合真实界面问个人记忆，不用对局能力替代偏好。', [
        ('记住那条线或认出两个数值', '第一次看懂三对三界面，最有印象的是认出目标线，还是终于把勇气值和 HP 分开？',
         [('目标线，看清楚后画面里的关系突然接上了', 'navigation_information_review'), ('勇气和 HP，自己玩到第一次能跟上数字变化', 't')], 'HUD RULES RECORD'),
        ('小地图比片段更好记', '回想一局队友散开的场面，你记得小地图上的位置多一点，还是主画面里的那次相遇？',
         [('小地图，我会记住大家最后从哪边走到一起', 'navigation_information_review'), ('主画面，想起某两个人在同一个镜头里靠近', 'r')], 'HUD RULES'),
        ('从一对一到三对三', '离线练习时更让你有印象的是一对一把画面看清了，还是第一次三对三追上了全场节奏？',
         [('一对一，喜欢慢慢把一个角色的画面看清楚', 't'), ('三对三，喜欢本来眼花后来能跟上六个人', 'f')], 'SPARRING RECORD RULES'),
    ]),
    ('还想回去玩的理由', '区分轮换惊喜、熟悉感与单局记录的历史体验。', [
        ('打开角色表和打开老场地', '以前重新打开免费版，最让你想多玩一局的是换了四人名单，还是又来到熟悉的老场地？',
         [('看谁免费，喜欢每次点进名单都有事可发现', 'i'), ('重回熟场地，喜欢在熟地方随便打一局的感觉', 'pace_flexible')], 'FREE STORE ARENAS'),
        ('练成一次与喜欢一位', '回忆自己的练习局，你会留下一次终于看懂整个结算的截图，还是常用人物在队伍里的那张？',
         [('结算，记得那一次我能说清自己看懂了什么', 'game_recording'), ('人物截图，记得每次看到他上场都挺开心', 'r')], 'RECORD PCPLAY'),
        ('原作地标和新的同框', '跟另一个系列玩家聊 NT，你最想讲某个老地标还原得怎么样，还是两位原本八竿子打不着的人怎么同队？',
         [('讲地标，熟悉的地方换了个角度还认得出来', 'w'), ('讲同队，想看看对方会认出哪两个角色', 'r')], 'ARENAS LAUNCH FREE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'DISSIDIAFREEPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'DISSIDIAFREE_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)],
            design_purpose=purpose,
            interpretation_boundary='以本人在 Steam 免费版实际体验过的角色、对局或设置为准。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id='dissidiantfreepc', title='最终幻想：纷争 NT 免费版', game_ids=['steam-921590'],
    scope='Windows Steam Free Edition 曾实际体验过的每期免费阵容、教学、离线 Sparring、场地、配音和界面。',
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        'Steam 商店用 DISSIDIA FINAL FANTASY NT Free Edition，中文社区通称最终幻想：纷争 NT、最终幻想纷争NT；简体页面有 482 篇简中评测。本体含繁中界面和字幕。',
        '四人从本体名单轮换，题目用本人碰到过的免费名单；阵容不等于标准版可恒用的 28 人。免费版离线只取教学和 Sparring，避开需付费的剧情、连战、宝箱、DLC 等，也不依赖当前联机。',
        '每次 12 道专属和 4 道通用，最多加两道；每个专属位置都有两个替换。',
    ],
    modes=[dict(id='default', label='最终幻想：纷争 NT · Steam 免费版', initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
