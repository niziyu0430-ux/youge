"""《装甲军团2》Windows 标准本体专属题。"""

from question_authoring import pack, source, three_situations


MANUAL = 'https://ftp.matrixgames.com/pub/PanzerCorps2/Panzer%20Corps%202%20manual%20EBOOK.pdf'
SOURCES = [
    source('PC2BASE_CN', 'Slitherine 的《装甲军团2》Steam 简中商品页',
           'https://store.steampowered.com/app/1072040/Panzer_Corps_2/?l=schinese', 'official_store',
           '本体题名、Windows、简中、场景与工坊。'),
    source('PC2BASE_SKIR', '发行商本体规格、战役和随机地图',
           'https://www6.slitherine.com/game/panzer-corps-2/pc', 'official_product',
           '2020 Windows 正式，战役分支、随机场景地图、编辑器、本地同机及在线合作。'),
    source('PC2BASE_PATH', 'Flashback Games 战役分支日志',
           'https://www6.slitherine.com/news/panzer-corps-2-dev-diary-10', 'developer',
           '欧洲与北非同战役树、历史与架空、东线西线、原生教学与编辑器。'),
    source('PC2BASE_NEW', 'PC2 标准手册的菜单、新战役和场景', MANUAL + '#page=13', 'official_product',
           '章节入口、新手难度、随机性、允许撤回次数、铁人和自订开局名单。'),
    source('PC2BASE_RANDOM', 'PC2 手册所示随机地图面板', MANUAL + '#page=14', 'official_product',
           '大小、地貌、随机生成、单人场景和高级选项。'),
    source('PC2BASE_SAVE', 'PC2 实际主菜单与官方存档说明', MANUAL + '#page=10', 'official_product',
           '新建、教程、载入自动和手动存档、单机同屏和编辑器。'),
    source('PC2BASE_HERO', 'PC2 正式手册的英雄管理和撤销', MANUAL + '#page=23', 'official_product',
           '英雄头像、队伍调任、勋奖记录和事前选择的撤销量。'),
    source('PC2BASE_PAINT', '游戏主创关于英雄、标记和自订涂装',
           'https://www6.slitherine.com/news/panzer-corps-2-dev-diary-522-10-18', 'developer',
           '自订颜色图案、识别标记、英雄转任及长期成长。'),
    source('PC2BASE_FAV', 'Slitherine 1.02.00 已发布更新',
           'https://forum.slitherine.com/viewtopic.php?p=933466', 'official_release',
           '可收藏涂装，对同类别模型应用统一涂装，采用已发行基本机制。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('open', '在装甲军团2的开局菜单决定今天玩多长的一局。', (
        ('刚打开装甲军团2。先走六角格教程，还是直接开一段本体战役？', '先把教程的操作走通|直接开战役，边玩边熟悉', 't w', 'PC2BASE_SAVE PC2BASE_PATH'),
        ('今晚只够开一张图。玩自带的勒热夫场景，还是从随机菜单生成一张？', '玩自带场景，看既定开场|现场生成一张不知道的图', 's w', 'PC2BASE_NEW PC2BASE_RANDOM'),
        ('载入页放着一盘没结束的随机图。先续那盘，还是接着看长战役的分支？', '把随机图接着玩完|回本体战役看下一章', 'q s', 'PC2BASE_SAVE PC2BASE_PATH'),
    )),
    ('options', '根据明确的游戏规则选择确定性、可撤回性和压力。', (
        ('开局能设撤回次数。你愿意留几次试错，还是进铁人模式接受每一步？', '留几次撤回，试试不同走法|选铁人，一步走完就接下去', 't k', 'PC2BASE_NEW PC2BASE_HERO'),
        ('高级设置里能改随机性。你想让反馈稳定一点，还是保留掷骰的意外？', '把随机性调低，方便比较|保留起伏，看看会遇到什么', 'p w', 'PC2BASE_NEW'),
        ('第一次接触本体战役，你会先选舒服的一档，还是用高一档试自己的手感？', '选熟悉的难度，顺着玩|试一档要多琢磨的难度', 'h k', 'PC2BASE_NEW'),
    )),
    ('route', '用本体独有的东、西和欧非分支选择故事路线。', (
        ('战役的欧非分支开了。接着看欧洲地图，还是带熟面孔去北非？', '留在欧洲看这条线|转去北非看下一段', 's w', 'PC2BASE_PATH PC2BASE_SKIR'),
        ('开第二周目，你会走上次漏掉的历史线，还是直接挑一条架空分支？', '把漏掉的史实分支补上|换条架空线看会怎样', 'c i', 'PC2BASE_PATH PC2BASE_SKIR'),
        ('本体时间线能往不同方向走。你今天想沿上一档接着玩，还是重开看看另一侧的章节？', '接上熟悉队伍的进度|重开，做一次不同的路线选择', 'g w', 'PC2BASE_PATH PC2BASE_SAVE'),
    )),
    ('saves', '在六角格的试错和存档管理里做选择。', (
        ('刚在六角格上点错一步，还能撤回。你会用掉一次，还是接着玩下去？', '用一次撤回重新想想|留下这一步接着玩', 'p f', 'PC2BASE_HERO PC2BASE_NEW'),
        ('进入战役的下一张图前，你会另存一格，还是用现有记录一路接过去？', '另留一个好回来的存档|用当前的存档接下一图', 'y f', 'PC2BASE_SAVE PC2BASE_PATH'),
        ('读档页同时有自己的旧存档和新自动存档。你是回到分支前，还是从最近的回合续？', '回到分支前，重看看那个选择|从最近保存的地方继续', 'p q', 'PC2BASE_SAVE PC2BASE_PATH'),
    )),
    ('crew', '在英雄和核心名单的具体游戏菜单作偏好取舍。', (
        ('刚拿到一个英雄。你愿意先读他的说明，还是赶紧挂到一路带着的那队？', '读完说明再决定放哪儿|先给一路跟着我的那队', 'p g', 'PC2BASE_HERO PC2BASE_PAINT'),
        ('新战役能自选核心名单。你从空白搭一套，还是带默认名单开局？', '自己从头选一套名单|直接带默认那套进去', 'b h', 'PC2BASE_NEW PC2BASE_SKIR'),
        ('换到下一张图时，旧英雄还能调任。你让他留在熟队，还是看看不同组合？', '跟着从前那支队伍|调整一下看看新组合', 'g b', 'PC2BASE_HERO PC2BASE_PAINT'),
    )),
    ('paint', '根据确实可用的外观安排，表达辨识与个人审美。', (
        ('几支核心队伍棋子看着很像。你给它们换不同涂装，还是看列表名字来分？', '给几个容易混的换个颜色|留着原来的涂装，按列表认', 'a y', 'PC2BASE_PAINT PC2BASE_HERO'),
        ('涂装页有一款顺眼的。你给整个类别都套上，还是只留给自己常点的那一队？', '同类别都换成这一款|只给那一队换', 'y a', 'PC2BASE_FAV PC2BASE_PAINT'),
        ('看到一款喜欢的涂装又拿不定主意，你先加收藏，还是现在就换上看实图？', '先收进收藏，之后再挑|现在换上，看看格子里的样子', 'c a', 'PC2BASE_FAV PC2BASE_PAINT'),
    )),
    ('generate', '在随机地图、编辑器和既有场景中决定地图体验。', (
        ('随机地图到了选地形。你想指定岛屿，还是让它连地形一起随机？', '指定岛屿，能玩想看的地形|交给随机，看会出什么', 'y w', 'PC2BASE_RANDOM'),
        ('长战役刚换一章。今晚想留给整章，还是先开一张较小的随机图？', '沿战役接着玩|开张小随机图，今晚收尾', 's q', 'PC2BASE_PATH PC2BASE_RANDOM'),
        ('想做一张小场景。你会先在编辑器排好地形，还是先玩个现成地图找灵感？', '从空地图摆地形和起点|先玩一张现成的，看看哪里好玩', 'i w', 'PC2BASE_SKIR PC2BASE_SAVE'),
    )),
    ('company', '根据本体的多种开局选一个今天适合的目标。', (
        ('想换换口味，但原战役快到分流处。你现在去玩独立场景，还是先走到分支？', '开一个独立场景换一换|把当前战役推到分流点', 'i q', 'PC2BASE_NEW PC2BASE_PATH'),
        ('朋友今晚坐在你旁边。他想轮流同机玩，你有一盘没收尾。你先开哪局？', '跟朋友开一盘轮流操作|接着自己的地图走完', 'o q', 'PC2BASE_SAVE PC2BASE_SKIR'),
        ('尝试过普通场景，有人邀请一起打电脑。今晚你去同局合作，还是先试自己的随机地图？', '和朋友一起进同一局|先生成张自己的地图', 'o i', 'PC2BASE_SKIR PC2BASE_RANDOM'),
    )),
    ('long', '回想战役路线、具象地图或老名单留下了哪段记忆。', (
        ('回想从欧洲到北非那段，记得更清的是同一批角色，还是整个棋盘换了景？', '认识了很久的那些核心队伍|地图一下变成另一种样子', 'g a', 'PC2BASE_PATH PC2BASE_SKIR'),
        ('二周目和首轮的最大差别，你会说是走出一条新路线，还是手上的核心队不一样？', '走到了第一遍没见过的章节|看到另一套核心队慢慢固定', 'w b', 'PC2BASE_PATH PC2BASE_NEW'),
        ('说起独立场景，你先记得的是一张图能自己结束，还是它给你的视角和本体战役不同？', '玩一张图就能有完整一局|在不同的立场看同一段题材', 'q r', 'PC2BASE_NEW'),
    )),
    ('identity', '回看核心成长和外观最直接的反馈。', (
        ('回老战役时，你会为什么打开单位详情？', '确认陪了一路的英雄在哪支队|重看看换过的那套涂装', 'g a', 'PC2BASE_HERO PC2BASE_PAINT'),
        ('回想自选开局名单，最有意思的是一手组起来，还是后来终于找到常用的几位英雄？', '从空白排成自己的名单|带熟了的英雄有了归属', 'b g', 'PC2BASE_NEW PC2BASE_HERO'),
        ('月底再开存档，第一眼认出老队伍是因为它穿的颜色，还是因为原来的英雄还在？', '熟悉的涂装一眼认得出|英雄还跟着老队', 'a s', 'PC2BASE_PAINT PC2BASE_HERO'),
    )),
    ('choice', '回想自订难度、存档和反馈对体验的影响。', (
        ('把随机性压低后，你喜欢的是容易复盘，还是开始怀念偶尔冒出的意外？', '同样的局面好对照|我更喜欢不好预料的意外', 'p w', 'PC2BASE_NEW PC2BASE_HERO'),
        ('重玩某张图后，最有成就感的是终于熟悉了节奏，还是走出了另一种结果？', '同一张图玩熟了，节奏顺|第二次得到另一种结果', 't i', 'PC2BASE_NEW PC2BASE_SAVE'),
        ('最后一次用掉撤回，你记得更牢的是终于看懂格子里的反馈，还是后来把那一局打完？', '发现刚才那一步为何不对|沿着修正的进度做到了收尾', 'p q', 'PC2BASE_HERO'),
    )),
    ('return', '用本体中实际吸引复玩的部分区分偏好。', (
        ('最想再开装甲军团2时，你想的是未走过的战役一线，还是还有新地图能随机出来？', '补上另一边的本体战役|再生成一张没见过的图', 's w', 'PC2BASE_PATH PC2BASE_RANDOM'),
        ('回看在别人的场景里玩的那局，你记的是地图做得巧，还是愿意自己也搭一张？', '记得有几个地形做得好|想再去自己做个场景', 'a i', 'PC2BASE_SKIR PC2BASE_SAVE'),
        ('给朋友讲你的本体存档，你更想给他看熟悉的几路核心，还是游戏能从同一处走出不同线？', '给他看带了很久的那几队|给他看战役的分流', 'g w', 'PC2BASE_SKIR PC2BASE_PATH'),
    )),
]


PACKS = [pack(
    'panzercorpstwo', '装甲军团2', ['steam-1072040'],
    'Flashback Games Windows 标准本体的战役分支、六角格界面、养成与随机地图。',
    [three_situations(index, key, purpose, *variants)
     for index, (key, purpose, variants) in enumerate(SCENES, 1)],
    notes=('不依赖豪华版、付费外传和多人活动。', '每题位均有普通单人本体体验。'))]
PACKS[0]['sources'] = SOURCES
